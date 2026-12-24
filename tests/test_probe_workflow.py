"""Check that adaptation analysis reads and validates the native probe outputs."""

import json
from pathlib import Path
import runpy

import pytest


ANALYZER = Path(__file__).resolve().parents[1] / "extensions/checkpoint_adaptation/analyze.py"


@pytest.fixture
def native_probe(tmp_path):
    probe = runpy.run_path(str(ANALYZER))
    branches = []
    metrics = []
    steps = probe["STEPS"]
    for branch, (seed, task, condition) in enumerate(probe["BRANCH_KEYS"]):
        key = {"seed": seed, "task_index": task, "condition": condition}
        group = seed * 3 + probe["CONDITIONS"].index(condition)
        mapping = seed * 1000 + task
        branches.append({
            **key, "start_model_sha256": f"{group:064x}", "end_model_sha256": f"{100 + branch:064x}",
            "pixel_order_sha256": f"{mapping:064x}", "sample_order_sha256": f"{mapping + 1:064x}",
            "training_updates": steps[-1], "training_seconds": 4.0,
            "evaluation_seconds": 1.0, "branch_seconds": 6.0,
        })
        for i, update in enumerate(steps):
            metrics.append({
                **key, "update": update, "test_examples": 10_000,
                "correct": 5000 + i * 1000, "accuracy": (5000 + i * 1000) / 10_000,
                "cross_entropy": 1.0, "training_elapsed_s": float(i),
            })
    summary = {
        "finished_branches": len(branches), "training_updates": len(branches) * steps[-1],
        "evaluation_examples": len(metrics) * 10_000, "elapsed_s": 200.0,
        "training_seconds": len(branches) * 4.0, "evaluation_seconds": len(branches),
    }
    for name, rows in (("branches", branches), ("metrics", metrics)):
        (tmp_path / f"{name}.jsonl").write_text("".join(json.dumps(row) + "\n" for row in rows), encoding="utf-8")
    (tmp_path / "summary.json").write_text(json.dumps(summary), encoding="utf-8")
    return tmp_path, probe


def test_adaptation_analysis_reads_native_logs_without_manifest(native_probe):
    run, probe = native_probe
    grid, timing = probe["load_run"](run)
    assert len(grid) == 27
    assert grid[1, 150, "fresh"][-1]["correct"] == 9000
    assert timing["total_training_seconds"] == 108.0
    _, _, across = probe["summarize"](grid)
    assert across["cbp_history_minus_bp_history"]["normalized_accuracy_auc_percent"]["mean"] == 0


def test_adaptation_analysis_rejects_unmatched_probe_inputs(native_probe):
    run, probe = native_probe
    path = run / "branches.jsonl"
    rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]
    rows[0]["sample_order_sha256"] = "b" * 64
    path.write_text("".join(json.dumps(row) + "\n" for row in rows), encoding="utf-8")
    with pytest.raises(ValueError, match="did not share sample_order_sha256"):
        probe["load_run"](run)
