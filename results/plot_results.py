"""Summarize the six completed Permuted MNIST runs and render their results."""

import argparse
import csv
import json
import math
from pathlib import Path
from statistics import fmean, stdev


PROJECT = Path(__file__).resolve().parents[1]
METHODS = ("bp", "cbp")
SEEDS = (1, 2, 3)
TASKS = 150
EXAMPLES = 60_000
LOG_EVERY = 1_000
UPDATES = TASKS * EXAMPLES
METRICS = (
    "first_10_tasks_mean_percent",
    "last_10_tasks_mean_percent",
    "overall_percent",
    "last_10_minus_first_10_percentage_points",
)


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def check(condition, message):
    if not condition:
        raise ValueError(message)


def close(a, b):
    return math.isclose(a, b, rel_tol=0, abs_tol=1e-9)


def checked_output(runs, output):
    output = output.resolve()
    check(not output.is_relative_to(runs.resolve()), "Analysis output must be outside the input runs directory")
    for name in ("figures", "tables"):
        path = output / name
        check(not path.exists() and not path.is_symlink(), f"Choose a fresh analysis output. Already exists: {path}")
    return output


def read_record(stream, kind, task, step, count):
    line = stream.readline()
    check(line.endswith("\n"), f"Missing or incomplete metric at update {step}")
    row = json.loads(line)
    check((row["type"], row["task_index"], row["step"], row["examples"])
          == (kind, task, step, count), f"Unexpected {kind} coordinates at update {step}")
    correct = row["correct"]
    check(type(correct) is int and 0 <= correct <= count
          and close(row["pre_update_accuracy"], correct / count), f"Invalid accuracy at update {step}")
    loss = row["mean_pre_update_loss"]
    check(math.isfinite(loss) and loss >= 0, f"Invalid loss at update {step}")
    return correct


def task_counts(path):
    """Check each task total against the 60 disjoint windows in its log."""
    counts = []
    with path.open(encoding="utf-8") as stream:
        for task in range(TASKS):
            start = task * EXAMPLES
            window_correct = 0
            for end in range(LOG_EVERY, EXAMPLES + 1, LOG_EVERY):
                window_correct += read_record(stream, "window", task, start + end, LOG_EVERY)
            correct = read_record(stream, "task", task, start + EXAMPLES, EXAMPLES)
            check(correct == window_correct, f"Window totals disagree for task {task + 1} in {path}")
            counts.append(correct)
        check(not stream.readline(), f"Unexpected records after task {TASKS} in {path}")
    return counts


def load_run(directory, pinned):
    metadata = read_json(directory / "run.json")
    config = metadata["config"]
    settings = {key: value for key, value in config.items() if key != "output_dir"}
    expected = {key: value for key, value in pinned.items() if key != "output_dir"}
    check(settings == expected, f"Run differs from the pinned configuration: {directory}")
    fingerprint = metadata.get("data_fingerprint")
    check(metadata["data_source"] == "mnist-train" and isinstance(fingerprint, str) and fingerprint,
          f"Missing MNIST training data identity at {directory}")
    method = pinned["method"]
    if method == "cbp":
        check(metadata.get("utility_variant") == "contribution", f"Unexpected CBP utility at {directory}")

    summary = read_json(directory / "summary.json")
    check(summary["method"] == method and summary["finished"] is True
          and summary["data_source"] == metadata["data_source"] and summary["purpose"] == pinned["purpose"]
          and summary["completed_updates"] == summary["configured_updates"] == UPDATES,
          f"Run is incomplete or summary disagrees with its configuration: {directory}")
    counts = task_counts(directory / "metrics.jsonl")
    check(close(summary["total_pre_update_accuracy"], sum(counts) / UPDATES),
          f"Summary accuracy disagrees with the task log: {directory}")
    return [100 * count / EXAMPLES for count in counts], fingerprint


def load_study(runs):
    study = {}
    fingerprints = set()
    for seed in SEEDS:
        study[seed] = {}
        for method in METHODS:
            pinned = read_json(PROJECT / "repro" / "configs" / f"seed{seed}-{method}.json")
            relative_dir = Path(pinned["output_dir"]).relative_to("runs/retrained")
            accuracy, fingerprint = load_run(runs / relative_dir, pinned)
            study[seed][method] = accuracy
            fingerprints.add(fingerprint)
    check(len(fingerprints) == 1, "The six runs must use the same MNIST training data")
    return study


def seed_summary(accuracy):
    early = fmean(accuracy[:10])
    late = fmean(accuracy[-10:])
    return dict(zip(METRICS, (early, late, fmean(accuracy), late - early), strict=True))


def stats(values):
    return {"mean": fmean(values), "sample_sd": stdev(values), "n": len(values)}


def contrast(bp, cbp):
    return {key: cbp[key] - bp[key] for key in bp}


def analyze(study):
    summaries = {}
    for seed in SEEDS:
        bp, cbp = (seed_summary(study[seed][method]) for method in METHODS)
        summaries[seed] = {"bp": bp, "cbp": cbp, "cbp_minus_bp": contrast(bp, cbp)}
    across = {}
    for group in ("bp", "cbp", "cbp_minus_bp"):
        across[group] = {}
        for key in METRICS:
            across[group][key] = stats([summaries[seed][group][key] for seed in SEEDS])

    task_rows = []
    for index in range(TASKS):
        bp = [study[seed]["bp"][index] for seed in SEEDS]
        cbp = [study[seed]["cbp"][index] for seed in SEEDS]
        paired = [c - b for b, c in zip(bp, cbp, strict=True)]
        task_rows.append({"task": index + 1, "bp_percent": stats(bp), "cbp_percent": stats(cbp),
                          "paired_cbp_minus_bp_percentage_points": stats(paired)})
    return summaries, across, task_rows


def write_table(path, header, rows):
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(header)
        for row in rows:
            writer.writerow([f"{value:.10f}" if isinstance(value, float) else value for value in row])


def unit_for(group, metric):
    if group == "cbp_minus_bp" or metric == METRICS[-1]:
        return "percentage points"
    return "percent"


def save_tables(directory, study, summaries, across, tasks):
    directory.mkdir(parents=True)
    groups = ("bp", "cbp", "cbp_minus_bp")
    write_table(directory / "summary_by_seed.csv", ("seed", "series", "metric", "unit", "value"),
                ((seed, group, key, unit_for(group, key), value)
                 for seed in SEEDS for group in groups for key, value in summaries[seed][group].items()))
    write_table(directory / "summary_across_seeds.csv", ("series", "metric", "unit", "mean", "sample_sd", "n"),
                ((group, key, unit_for(group, key), values["mean"], values["sample_sd"], values["n"])
                 for group, metrics in across.items() for key, values in metrics.items()))
    columns = ("bp_percent", "cbp_percent", "paired_cbp_minus_bp_percentage_points")
    write_table(directory / "accuracy_by_task.csv",
                ("task", *(f"{method}_seed_{seed}_percent" for seed in SEEDS for method in METHODS),
                 *(f"{key}_{stat}" for key in columns for stat in ("mean", "sample_sd"))),
                ((row["task"], *(study[seed][method][index] for seed in SEEDS for method in METHODS),
                  *(row[key][stat] for key in columns for stat in ("mean", "sample_sd")))
                 for index, row in enumerate(tasks)))


def save_figures(directory, study, tasks):
    import matplotlib

    matplotlib.use("Agg")
    from matplotlib import pyplot as plt
    from matplotlib.ticker import MultipleLocator

    directory.mkdir(parents=True)
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.spines.top": False,
                         "axes.spines.right": False, "axes.edgecolor": "#566373",
                         "axes.labelcolor": "#16283b", "xtick.color": "#334155", "ytick.color": "#334155",
                         "svg.hashsalt": "p13-permuted-mnist-results", "svg.fonttype": "path"})
    x = list(range(1, TASKS + 1))
    styles = {"bp": ("#a84c13", "--"), "cbp": ("#005e85", "-")}
    means = {method: [row[f"{method}_percent"]["mean"] for row in tasks] for method in METHODS}
    deviations = {method: [row[f"{method}_percent"]["sample_sd"] for row in tasks] for method in METHODS}
    values = [value for seed in study.values() for trajectory in seed.values() for value in trajectory]
    for method in METHODS:
        values.extend(mean + sign * sd for mean, sd in zip(means[method], deviations[method], strict=True)
                      for sign in (-1, 1))
    limits = (math.floor(min(values)) - 0.1, math.ceil(max(values)) + 0.1)

    def plot(accuracy, title, subtitle, name, spread=None):
        fig, ax = plt.subplots(figsize=(7.4, 4.1), facecolor="white")
        fig.subplots_adjust(left=0.115, bottom=0.15, top=0.81, right=0.974)
        fig.text(0.115, 0.94, title, color="#16283b", fontsize=16, fontweight="bold", va="top")
        fig.text(0.115, 0.865, subtitle, color="#475569", fontsize=10, va="top")
        ax.set_axisbelow(True)
        ax.grid(axis="y", color="#dbe4ec", linewidth=0.8)
        for method in METHODS:
            color, line = styles[method]
            points = accuracy[method]
            if spread is not None:
                low = [mean - sd for mean, sd in zip(points, spread[method], strict=True)]
                high = [mean + sd for mean, sd in zip(points, spread[method], strict=True)]
                ax.fill_between(x, low, high, color=color, alpha=0.16, linewidth=0)
            ax.plot(x, points, color=color, linestyle=line, linewidth=1.75, label=method.upper())
        ax.set(xlabel="Task", ylabel="Pre-update accuracy (%)", xlim=(1, TASKS), ylim=limits)
        ax.set_xticks([1, 25, 50, 75, 100, 125, 150])
        ax.yaxis.set_major_locator(MultipleLocator(2))
        ax.tick_params(length=3)
        ax.legend(loc="lower left", ncols=2, frameon=False, handlelength=2.7)
        fig.savefig(directory / f"{name}.png", dpi=320, metadata={"Software": "P13 results script"})
        fig.savefig(directory / f"{name}.svg", metadata={"Date": None})
        plt.close(fig)

    plot(means, "Online accuracy across 150 tasks", "Three paired seeds · mean ± 1 sample SD at each task",
         "accuracy_across_seeds", deviations)
    for seed in SEEDS:
        plot(study[seed], f"Online accuracy · Seed {seed}", "Paired initialization and task stream",
             f"accuracy_seed_{seed}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runs", type=Path, default=PROJECT / "runs" / "retrained", help="directory containing the six completed runs")
    parser.add_argument("--output", type=Path, default=PROJECT / "tmp" / "p13-fresh-plots" / "main", help="figure and CSV destination")
    args = parser.parse_args()
    output = checked_output(args.runs, args.output)
    study = load_study(args.runs)
    summaries, across, tasks = analyze(study)
    save_figures(output / "figures", study, tasks)
    save_tables(output / "tables", study, summaries, across, tasks)
    print("Analyzed six completed runs, 900 task records, and 54,000 metric windows.")
    print(f"Wrote four figures in PNG and SVG and three CSV tables to {output}")


if __name__ == "__main__":
    main()
