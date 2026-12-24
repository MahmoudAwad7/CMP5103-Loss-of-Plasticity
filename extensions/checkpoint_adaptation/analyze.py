"""Summarize and plot the common-SGD checkpoint adaptation experiment."""

import argparse
import csv
import json
import math
from pathlib import Path
from statistics import fmean, stdev


HERE = Path(__file__).resolve().parent
SEEDS = (1, 2, 3)
PROBES = (150, 151, 152)
CONDITIONS = ("bp_history", "cbp_history", "fresh")
STEPS = (0, 1_000, 5_000, 10_000, 20_000)
TEST_EXAMPLES = 10_000
BRANCH_KEYS = tuple((seed, probe, condition) for seed in SEEDS for probe in PROBES for condition in CONDITIONS)
CONTRASTS = (
    ("cbp_history_minus_bp_history", "cbp_history", "bp_history"),
    ("cbp_history_minus_fresh", "cbp_history", "fresh"),
    ("bp_history_minus_fresh", "bp_history", "fresh"),
)
ENDPOINTS = (
    "normalized_accuracy_auc_percent",
    "starting_accuracy_percent",
    "final_accuracy_percent",
    "accuracy_gain_percentage_points",
    "starting_cross_entropy",
    "final_cross_entropy",
)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def read_jsonl(path):
    with path.open(encoding="utf-8") as stream:
        for line_number, line in enumerate(stream, start=1):
            require(line.endswith("\n"), f"Incomplete record in {path.name}:{line_number}")
            yield json.loads(line)


def valid_digest(value):
    return isinstance(value, str) and len(value) == 64 and all(c in "0123456789abcdef" for c in value)


def nonnegative_number(value):
    return type(value) in (int, float) and math.isfinite(value) and value >= 0


def checked_output(run, output):
    output = output.resolve()
    require(not output.is_relative_to(run.resolve()), "Analysis output must be outside the input probe-run directory")
    for name in ("figures", "tables", "summary.json"):
        path = output / name
        require(not path.exists() and not path.is_symlink(), f"Choose a fresh analysis output. Already exists: {path}")
    return output


def branch_key(row):
    seed, probe, condition = row["seed"], row["task_index"], row["condition"]
    key = seed, probe, condition
    require(type(seed) is int and type(probe) is int and key in BRANCH_KEYS, f"Unexpected branch {key}")
    return key


def load_run(run):
    """Read a completed probe's native logs and run summary."""
    summary = read_json(run / "summary.json")
    require(summary["finished_branches"] == len(BRANCH_KEYS)
            and summary["training_updates"] == len(BRANCH_KEYS) * STEPS[-1]
            and summary["evaluation_examples"] == len(BRANCH_KEYS) * len(STEPS) * TEST_EXAMPLES
            and nonnegative_number(summary["elapsed_s"]) and summary["elapsed_s"] > 0,
            "Run summary does not describe a complete probe")

    branches = {}
    for row in read_jsonl(run / "branches.jsonl"):
        key = branch_key(row)
        require(key not in branches and row["training_updates"] == STEPS[-1], f"Duplicate or incomplete branch {key}")
        start, end = row["start_model_sha256"], row["end_model_sha256"]
        require(valid_digest(start) and valid_digest(end) and start != end,
                f"Invalid model hashes for {key}")
        for field in ("pixel_order_sha256", "sample_order_sha256"):
            require(valid_digest(row[field]), f"Invalid {field} for {key}")
        require(nonnegative_number(row["training_seconds"]) and row["training_seconds"] > 0
                and nonnegative_number(row["evaluation_seconds"])
                and nonnegative_number(row["branch_seconds"]) and row["branch_seconds"] >= row["training_seconds"],
                f"Invalid timing for {key}")
        branches[key] = row
    require(set(branches) == set(BRANCH_KEYS), "Branch log does not contain the complete design")
    require(len({row["end_model_sha256"] for row in branches.values()}) == len(BRANCH_KEYS),
            "The completed branches do not have distinct model states")
    pixel_maps = set()
    for seed in SEEDS:
        for probe in PROBES:
            group = [branches[seed, probe, condition] for condition in CONDITIONS]
            for field in ("pixel_order_sha256", "sample_order_sha256"):
                require(len({row[field] for row in group}) == 1,
                        f"Starting conditions did not share {field} for seed {seed}, task {probe}")
            pixel_maps.add(group[0]["pixel_order_sha256"])
    require(len(pixel_maps) == len(SEEDS) * len(PROBES), "Probe pixel permutations are repeated")

    all_starts = set()
    for seed in SEEDS:
        for condition in CONDITIONS:
            hashes = {branches[seed, probe, condition]["start_model_sha256"] for probe in PROBES}
            require(len(hashes) == 1, f"Starting model changed between probes for seed {seed} {condition}")
            all_starts.update(hashes)
    require(len(all_starts) == len(SEEDS) * len(CONDITIONS), "Distinct starting conditions share a model state")

    evaluations = {key: {} for key in BRANCH_KEYS}
    for row in read_jsonl(run / "metrics.jsonl"):
        key = branch_key(row)
        update = row["update"]
        require(type(update) is int and update in STEPS and update not in evaluations[key],
                f"Duplicate or unexpected evaluation for {key} at {update}")
        count, correct, accuracy = row["test_examples"], row["correct"], row["accuracy"]
        require(type(count) is int and count == TEST_EXAMPLES and type(correct) is int and 0 <= correct <= count
                and nonnegative_number(accuracy) and math.isclose(accuracy, correct / count, rel_tol=0, abs_tol=1e-12)
                and nonnegative_number(row["cross_entropy"]) and nonnegative_number(row["training_elapsed_s"]),
                f"Invalid evaluation for {key} at {update}")
        evaluations[key][update] = {"examples": count, "correct": correct, "cross_entropy": row["cross_entropy"],
                                    "training_elapsed_s": row["training_elapsed_s"]}

    grid = {}
    for key, records in evaluations.items():
        require(set(records) == set(STEPS), f"Missing evaluation checkpoints for {key}")
        points = [records[update] for update in STEPS]
        training_times = [row["training_elapsed_s"] for row in points]
        require(training_times == sorted(training_times)
                and math.isclose(training_times[-1], branches[key]["training_seconds"], rel_tol=0, abs_tol=1e-9),
                f"Unexpected training time in {key}")
        grid[key] = points
    for field in ("training_seconds", "evaluation_seconds"):
        branch_total = sum(row[field] for row in branches.values())
        require(math.isclose(branch_total, summary[field], rel_tol=0, abs_tol=1e-6), f"Wrong total {field}")
    source = {"run_wall_seconds": summary["elapsed_s"], "total_training_seconds": summary["training_seconds"],
              "total_evaluation_seconds": summary["evaluation_seconds"]}
    return grid, source


def stats(values):
    return {"mean": fmean(values), "sample_sd": stdev(values), "n": len(values)}


def normalized_auc(accuracy):
    """Integrate a piecewise-linear accuracy curve over the SGD update budget."""
    area = 0.0
    for i in range(1, len(STEPS)):
        area += (STEPS[i] - STEPS[i - 1]) * (accuracy[i - 1] + accuracy[i]) / 2
    return area / (STEPS[-1] - STEPS[0])


def branch_summary(points):
    accuracy = [100 * p["correct"] / p["examples"] for p in points]
    return {
        "normalized_accuracy_auc_percent": normalized_auc(accuracy),
        "starting_accuracy_percent": accuracy[0],
        "final_accuracy_percent": accuracy[-1],
        "accuracy_gain_percentage_points": accuracy[-1] - accuracy[0],
        "starting_cross_entropy": points[0]["cross_entropy"],
        "final_cross_entropy": points[-1]["cross_entropy"],
    }


def summarize(grid):
    """Pair within each probe, average probes within a seed, then summarize seeds."""
    by_probe = {}
    for seed in SEEDS:
        for probe in PROBES:
            groups = {condition: branch_summary(grid[seed, probe, condition]) for condition in CONDITIONS}
            for label, left, right in CONTRASTS:
                groups[label] = {metric: groups[left][metric] - groups[right][metric] for metric in ENDPOINTS}
            by_probe[seed, probe] = groups

    by_seed = {}
    for seed in SEEDS:
        by_seed[seed] = {}
        for group in by_probe[seed, PROBES[0]]:
            by_seed[seed][group] = {
                metric: fmean(by_probe[seed, probe][group][metric] for probe in PROBES) for metric in ENDPOINTS
            }

    across_seeds = {}
    for group in by_seed[SEEDS[0]]:
        across_seeds[group] = {}
        for metric in ENDPOINTS:
            across_seeds[group][metric] = stats([by_seed[seed][group][metric] for seed in SEEDS])
    return by_probe, by_seed, across_seeds


def seed_curves(grid, seed):
    curves = {}
    for condition in CONDITIONS:
        accuracy = []
        losses = []
        branches = [grid[seed, probe, condition] for probe in PROBES]
        for evaluations in zip(*branches, strict=True):
            accuracy.append(fmean(100 * row["correct"] / row["examples"] for row in evaluations))
            losses.append(fmean(row["cross_entropy"] for row in evaluations))
        curves[condition] = {"accuracy_percent": accuracy, "cross_entropy": losses}
    return curves


def curve_statistics(by_seed):
    curves = {}
    for condition in CONDITIONS:
        curves[condition] = {}
        for metric in ("accuracy_percent", "cross_entropy"):
            trajectories = [by_seed[seed][condition][metric] for seed in SEEDS]
            curves[condition][metric] = [stats(values) for values in zip(*trajectories, strict=True)]
    return curves


def write_csv(path, header, rows):
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(header)
        for row in rows:
            writer.writerow([f"{value:.10f}" if isinstance(value, float) else value for value in row])


def metric_unit(group, metric):
    if metric.endswith("cross_entropy"):
        return "nats per example"
    if group not in CONDITIONS or metric == "accuracy_gain_percentage_points":
        return "percentage points"
    return "percent"


def save_tables(directory, grid, by_probe, by_seed, across_seeds, curves):
    directory.mkdir(parents=True)
    write_csv(directory / "evaluations.csv",
              ("seed", "task_index", "starting_condition", "updates", "correct", "examples",
               "accuracy_percent", "cross_entropy", "training_elapsed_s"),
              ((seed, probe, condition, updates, p["correct"], p["examples"],
                100 * p["correct"] / p["examples"], p["cross_entropy"], p["training_elapsed_s"])
               for (seed, probe, condition), points in grid.items()
               for updates, p in zip(STEPS, points, strict=True)))

    for filename, wanted in (("branch_summary.csv", CONDITIONS),
                             ("paired_by_probe.csv", tuple(label for label, _, _ in CONTRASTS))):
        write_csv(directory / filename, ("seed", "task_index", "series", "metric", "unit", "value"),
                  ((seed, probe, group, metric, metric_unit(group, metric), endpoints[metric])
                   for (seed, probe), groups in by_probe.items()
                   for group, endpoints in groups.items() if group in wanted for metric in ENDPOINTS))

    write_csv(directory / "by_seed.csv", ("seed", "series", "metric", "unit", "value"),
              ((seed, group, metric, metric_unit(group, metric), endpoints[metric])
               for seed, groups in by_seed.items() for group, endpoints in groups.items()
               for metric in ENDPOINTS))
    write_csv(directory / "across_seeds.csv", ("series", "metric", "unit", "mean", "sample_sd", "n_seeds"),
              ((group, metric, metric_unit(group, metric), s["mean"], s["sample_sd"], s["n"])
               for group, endpoints in across_seeds.items() for metric, s in endpoints.items()))
    write_csv(directory / "learning_curve.csv",
              ("starting_condition", "metric", "updates", "mean", "sample_sd", "n_seeds"),
              ((condition, metric, updates, s["mean"], s["sample_sd"], s["n"])
               for condition, endpoints in curves.items() for metric, points in endpoints.items()
               for updates, s in zip(STEPS, points, strict=True)))


def save_figures(directory, seed_values, across):
    import matplotlib

    matplotlib.use("Agg")
    from matplotlib import pyplot as plt

    directory.mkdir(parents=True)
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.spines.top": False,
                         "axes.spines.right": False, "axes.edgecolor": "#566373", "axes.labelcolor": "#16283b",
                         "xtick.color": "#334155", "ytick.color": "#334155",
                         "svg.hashsalt": "p13-common-sgd-checkpoint-probe", "svg.fonttype": "path"})
    styles = {
        "bp_history": ("BP history", "#a84c13", "--", "s"),
        "cbp_history": ("CBP history", "#005e85", "-", "o"),
        "fresh": ("Fresh", "#4d5565", ":", "^"),
    }
    metrics = {"accuracy_percent": "Held-out accuracy (%)", "cross_entropy": "Held-out cross-entropy"}
    limits = {"accuracy_percent": (0, 100)}
    loss_ceiling = max(value for seed in seed_values.values() for condition in CONDITIONS
                       for value in seed[condition]["cross_entropy"])
    for condition in CONDITIONS:
        for point in across[condition]["cross_entropy"]:
            loss_ceiling = max(loss_ceiling, point["mean"] + point["sample_sd"])
    limits["cross_entropy"] = (0, loss_ceiling * 1.07)

    def draw(central, title, subtitle, filename, spreads=None):
        fig, axes = plt.subplots(1, 2, figsize=(9.2, 4.35), facecolor="white")
        fig.subplots_adjust(left=0.08, right=0.98, bottom=0.15, top=0.72, wspace=0.29)
        fig.text(0.08, 0.94, title, color="#16283b", fontsize=16, fontweight="bold", va="top")
        fig.text(0.08, 0.865, subtitle, color="#475569", fontsize=10, va="top")
        for ax, (metric, ylabel) in zip(axes, metrics.items(), strict=True):
            ax.set_axisbelow(True)
            ax.grid(axis="y", color="#dbe4ec", linewidth=0.8)
            for condition in CONDITIONS:
                label, color, line, marker = styles[condition]
                curve = central[condition][metric]
                if spreads is not None:
                    sd = spreads[condition][metric]
                    low = [mean - s for mean, s in zip(curve, sd, strict=True)]
                    high = [mean + s for mean, s in zip(curve, sd, strict=True)]
                    ax.fill_between(STEPS, low, high, color=color, alpha=0.15, linewidth=0)
                ax.plot(STEPS, curve, color=color, linestyle=line, marker=marker, markersize=4.7,
                        linewidth=1.65, label=label)
            ax.set(xlabel="Probe SGD updates", ylabel=ylabel, xlim=(-450, STEPS[-1] + 450), ylim=limits[metric])
            ax.set_xticks(STEPS, labels=("0", "1k", "5k", "10k", "20k"))
            ax.tick_params(length=3)
        handles, labels = axes[0].get_legend_handles_labels()
        fig.legend(handles, labels, loc="lower left", bbox_to_anchor=(0.077, 0.734), ncols=3,
                   frameon=False, handlelength=2.55, borderaxespad=0)
        fig.savefig(directory / f"{filename}.png", dpi=320, metadata={"Software": "P13 checkpoint adaptation"})
        fig.savefig(directory / f"{filename}.svg", metadata={"Date": None})
        plt.close(fig)

    central = {c: {metric: [p["mean"] for p in across[c][metric]] for metric in metrics} for c in CONDITIONS}
    spreads = {c: {metric: [p["sample_sd"] for p in across[c][metric]] for metric in metrics} for c in CONDITIONS}
    draw(central, "Checkpoint adaptation under common SGD",
         "Three probe permutations per seed · mean ± 1 sample SD across three seeds", "adaptation_across_seeds", spreads)
    for seed in SEEDS:
        draw(seed_values[seed], f"Checkpoint adaptation · Seed {seed}",
             "Mean over three unseen permutations · matched SGD examples within each probe", f"adaptation_seed_{seed}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", type=Path, required=True, help="completed probe-run directory")
    parser.add_argument("--output", type=Path, default=HERE.parents[1] / "tmp" / "p13-fresh-plots" / "extension", help="destination for analysis artifacts")
    args = parser.parse_args()
    output = checked_output(args.run, args.output)
    grid, source = load_run(args.run)
    by_probe, by_seed, across = summarize(grid)
    seed_values = {seed: seed_curves(grid, seed) for seed in SEEDS}
    curves = curve_statistics(seed_values)
    save_figures(output / "figures", seed_values, curves)
    save_tables(output / "tables", grid, by_probe, by_seed, across, curves)
    summary = {
        "schema_version": 1,
        "source": source,
        "branches": len(grid),
        "zero_based_probe_task_indices": list(PROBES),
        "evaluation_checkpoints": list(STEPS),
        "held_out_examples_per_evaluation": TEST_EXAMPLES,
        "primary": {"series": CONTRASTS[0][0], "metric": ENDPOINTS[0], "unit": "percentage points"},
        "by_seed": by_seed,
        "across_seeds": across,
        "learning_curves_across_seeds": curves,
    }
    with (output / "summary.json").open("x", encoding="utf-8", newline="\n") as stream:
        json.dump(summary, stream, indent=2, allow_nan=False)
        stream.write("\n")
    primary = across[CONTRASTS[0][0]][ENDPOINTS[0]]
    print(f"Validated {len(grid)} branches and {len(grid) * len(STEPS)} held-out evaluations.")
    print(f"Primary paired AUC difference: {primary['mean']:+.4f} pp, SD {primary['sample_sd']:.4f}, n={primary['n']} seeds")
    print(f"Wrote figures and tables to {output}")


if __name__ == "__main__":
    main()
