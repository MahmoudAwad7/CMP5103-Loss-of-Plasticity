"""Check that the main plotter accepts only complete, matched native runs."""

import json
from pathlib import Path
import runpy

import pytest


PLOTTER = Path(__file__).resolve().parents[1] / "results" / "plot_results.py"


def write_json(path, value):
    path.write_text(json.dumps(value), encoding="utf-8")


@pytest.fixture
def native_study(tmp_path, monkeypatch):
    load_study = runpy.run_path(str(PLOTTER))["load_study"]
    # Use a two-task native log to exercise the real reader without training.
    for key, value in {"PROJECT": tmp_path, "TASKS": 2, "EXAMPLES": 4, "LOG_EVERY": 2, "UPDATES": 8}.items():
        monkeypatch.setitem(load_study.__globals__, key, value)

    configs = tmp_path / "repro" / "configs"
    configs.mkdir(parents=True)
    runs = tmp_path / "relocated"
    for seed in (1, 2, 3):
        for method in ("bp", "cbp"):
            relative = Path(f"seed{seed}") / method
            pinned = {
                "method": method,
                "purpose": "planned_reproduction",
                "num_tasks": 2,
                "examples_per_task": 4,
                "ordering_seed": seed,
                "output_dir": (Path("runs/retrained") / relative).as_posix(),
            }
            write_json(configs / f"seed{seed}-{method}.json", pinned)
            directory = runs / relative
            directory.mkdir(parents=True)
            write_json(directory / "run.json", {
                "config": {**pinned, "output_dir": str(directory)},
                "data_source": "mnist-train",
                "data_fingerprint": "shared-dataset",
                "utility_variant": "contribution",
            })
            write_json(directory / "summary.json", {
                "method": method,
                "purpose": "planned_reproduction",
                "data_source": "mnist-train",
                "finished": True,
                "completed_updates": 8,
                "configured_updates": 8,
                "invocation_updates": 2,
                "total_pre_update_accuracy": 0.5,
            })
            with (directory / "metrics.jsonl").open("w", encoding="utf-8") as log:
                for task in range(2):
                    for kind, step, examples in (("window", 2, 2), ("window", 4, 2), ("task", 4, 4)):
                        log.write(json.dumps({
                            "type": kind,
                            "task_index": task,
                            "step": task * 4 + step,
                            "examples": examples,
                            "correct": examples // 2,
                            "pre_update_accuracy": 0.5,
                            "mean_pre_update_loss": 1.0,
                        }) + "\n")
    return load_study, runs


def test_analysis_loads_complete_resumed_runs_without_receipts(native_study):
    load_study, runs = native_study
    assert load_study(runs) == {seed: {"bp": [50.0, 50.0], "cbp": [50.0, 50.0]} for seed in (1, 2, 3)}


@pytest.mark.parametrize("changed,match", [
    ("config", "pinned configuration"),
    ("summary", "incomplete"),
    ("metrics", "Missing or incomplete metric"),
    ("data", "same MNIST training data"),
])
def test_analysis_rejects_inconsistent_native_runs(native_study, changed, match):
    load_study, runs = native_study
    directory = runs / "seed2" / "cbp"
    if changed == "summary":
        path = directory / "summary.json"
        summary = json.loads(path.read_bytes())
        summary["finished"] = False
        write_json(path, summary)
    elif changed == "metrics":
        path = directory / "metrics.jsonl"
        path.write_bytes(b"".join(path.read_bytes().splitlines(keepends=True)[:-1]))
    else:
        path = directory / "run.json"
        run = json.loads(path.read_bytes())
        if changed == "config":
            run["config"]["ordering_seed"] = 3
        else:
            run["data_fingerprint"] = "different-dataset"
        write_json(path, run)
    with pytest.raises(ValueError, match=match):
        load_study(runs)
