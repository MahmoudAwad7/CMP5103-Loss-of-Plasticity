"""Tiny CPU integration checks for BP, CBP, and exact continuation."""

from dataclasses import asdict, replace
import json

import pytest
import torch

from p13.cbp import CBP
from p13.config import ExperimentConfig
from p13.data import DigitData, synthetic_digits
from p13.runner import Experiment, resume_experiment
from p13.storage import CheckpointError, atomic_save_checkpoint, load_checkpoint


def _config(path):
    return ExperimentConfig(
        width=8,
        num_tasks=3,
        examples_per_task=5,
        synthetic_size=16,
        synthetic_seed=60,
        log_every=4,
        checkpoint_every=6,
        cpu_threads=1,
        output_dir=str(path),
    )


def _assert_tree_equal(actual, expected):
    if isinstance(expected, torch.Tensor):
        assert isinstance(actual, torch.Tensor)
        torch.testing.assert_close(actual, expected, rtol=0, atol=0)
    elif isinstance(expected, dict):
        assert actual.keys() == expected.keys()
        for key in expected:
            _assert_tree_equal(actual[key], expected[key])
    elif isinstance(expected, (list, tuple)):
        assert type(actual) is type(expected)
        assert len(actual) == len(expected)
        for left, right in zip(actual, expected):
            _assert_tree_equal(left, right)
    else:
        assert actual == expected


@pytest.mark.parametrize("stop_after", [3, 5, 7, 10, 15])
def test_checkpoint_resume_matches_uninterrupted_at_partial_and_task_boundaries(
    tmp_path, stop_after
):
    data = synthetic_digits(size=16, seed=60)
    full_path = tmp_path / "full"
    split_path = tmp_path / "split"
    full_config = _config(full_path)
    split_config = replace(full_config, output_dir=str(split_path))
    full = Experiment(full_config, data, full_path)
    split = Experiment(split_config, data, split_path)
    # BP does not consume this dedicated method generator. Advancing it in both
    # runs verifies the generic checkpoint persists its actual state, rather
    # than merely reconstructing its initial seed.
    torch.rand(4, generator=full.method_rng)
    torch.rand(4, generator=split.method_rng)
    full.run(full_config.total_updates)
    split.run(stop_after)
    checkpoint = split_path / "checkpoint.pt"
    committed_records = split.logger.state_dict()
    metrics = split_path / "metrics.jsonl"
    # Simulate valid and torn events written after the last committed snapshot.
    with metrics.open("a", encoding="utf-8") as handle:
        handle.write('{"step":999,"type":"uncommitted"}\n')
        handle.write('{"torn":')
    restored = resume_experiment(checkpoint, data=data)
    assert restored.logger.state_dict() == committed_records
    assert "uncommitted" not in metrics.read_text(encoding="utf-8")
    assert "torn" not in metrics.read_text(encoding="utf-8")
    assert restored.progress.step == stop_after
    assert restored.stream.offset == stop_after % full_config.examples_per_task
    if stop_after in (5, 10, 15):
        assert restored.progress.task_seen == 0
        assert restored.progress.window_seen == 0
    elif stop_after == 3:
        assert restored.progress.task_seen == 3
        assert restored.progress.window_seen == 3
    restored.run(full_config.total_updates - stop_after or 1)
    _assert_tree_equal(restored.model.state_dict(), full.model.state_dict())
    _assert_tree_equal(restored.method.state_dict(), full.method.state_dict())
    _assert_tree_equal(restored.stream.state_dict(), full.stream.state_dict())
    _assert_tree_equal(restored.method_rng.get_state(), full.method_rng.get_state())
    assert asdict(restored.progress) == asdict(full.progress)
    assert restored.logger.state_dict() == full.logger.state_dict()
    assert metrics.read_bytes() == (full_path / "metrics.jsonl").read_bytes()
    records = [json.loads(line) for line in metrics.read_text(encoding="utf-8").splitlines()]
    assert [row["task_index"] for row in records if row["type"] == "task"] == [0, 1, 2]
    assert restored.progress.step == full_config.total_updates
    final_summary = json.loads((split_path / "summary.json").read_text(encoding="utf-8"))
    assert final_summary["finished"] is True


def test_resume_rejects_different_data_and_preserves_committed_log(tmp_path):
    data = synthetic_digits(size=16, seed=60)
    config = _config(tmp_path / "run")
    experiment = Experiment(config, data, config.output_dir)
    experiment.run(5)
    metrics = experiment.run_dir / "metrics.jsonl"
    committed = metrics.read_bytes()
    changed_labels = data.labels.clone()
    changed_labels[0] = (changed_labels[0] + 1) % 10
    different_data = DigitData(data.images, changed_labels, source=data.source)
    with pytest.raises(ValueError, match="data_fingerprint"):
        resume_experiment(experiment.run_dir / "checkpoint.pt", data=different_data)
    assert metrics.read_bytes() == committed


def test_restore_rejects_configuration_change_before_new_output(tmp_path):
    data = synthetic_digits(size=16, seed=60)
    config = _config(tmp_path / "run")
    experiment = Experiment(config, data, config.output_dir)
    experiment.run(3)
    state = load_checkpoint(experiment.run_dir / "checkpoint.pt")
    other_path = tmp_path / "unexpected"
    with pytest.raises(ValueError, match="configuration does not match"):
        Experiment(replace(config, width=9), data, other_path, resume_state=state)
    assert not other_path.exists()


def test_resume_does_not_require_a_source_digest(tmp_path):
    data = synthetic_digits(size=16, seed=60)
    config = _config(tmp_path / "run")
    experiment = Experiment(config, data, config.output_dir)
    experiment.run(3)
    checkpoint = experiment.run_dir / "checkpoint.pt"
    state = load_checkpoint(checkpoint)
    assert "source_sha256" not in state["environment"]
    assert resume_experiment(checkpoint, data=data).progress.step == 3

    state["environment"]["source_sha256"] = "legacy-metadata"
    atomic_save_checkpoint(state, checkpoint)
    assert resume_experiment(checkpoint, data=data).progress.step == 3

    state["environment"]["torch"] = "incompatible-version"
    atomic_save_checkpoint(state, checkpoint)
    with pytest.raises(ValueError, match="matching environment: torch"):
        resume_experiment(checkpoint, data=data)


def test_resume_rejects_rng_state_without_rewriting_existing_log(tmp_path):
    data = synthetic_digits(size=16, seed=60)
    config = _config(tmp_path / "run")
    experiment = Experiment(config, data, config.output_dir)
    experiment.run(3)
    checkpoint = experiment.run_dir / "checkpoint.pt"
    state = load_checkpoint(checkpoint)
    state["rng"]["format_version"] = 99
    atomic_save_checkpoint(state, checkpoint)

    metrics = experiment.run_dir / "metrics.jsonl"
    # An aborted resume must preserve even events after the committed snapshot;
    # rollback should happen only once the checkpoint is accepted.
    with metrics.open("a", encoding="utf-8") as handle:
        handle.write('{"step":4,"type":"post_checkpoint"}\n')
    before = metrics.read_bytes()
    with pytest.raises(CheckpointError, match="RNG snapshot format_version"):
        resume_experiment(checkpoint, data=data)
    assert metrics.read_bytes() == before


def test_fresh_run_does_not_overwrite_existing_directory(tmp_path):
    data = synthetic_digits(size=16, seed=60)
    config = _config(tmp_path / "run")
    experiment = Experiment(config, data, config.output_dir)
    experiment.run(3)
    metadata = (experiment.run_dir / "run.json").read_bytes()
    metrics = (experiment.run_dir / "metrics.jsonl").read_bytes()
    with pytest.raises(FileExistsError):
        Experiment(config, data, config.output_dir)
    assert (experiment.run_dir / "run.json").read_bytes() == metadata
    assert (experiment.run_dir / "metrics.jsonl").read_bytes() == metrics


def _cbp_config(path):
    return replace(
        _config(path), method="cbp", cbp_maturity_threshold=0, cbp_replacement_rate=0.125
    )


@pytest.mark.parametrize("stop_after", [3, 5], ids=["partial-window", "task-boundary"])
def test_cbp_resume_matches_uninterrupted_with_replacements(tmp_path, stop_after):
    data = synthetic_digits(size=16, seed=60)
    full_config = _cbp_config(tmp_path / "full-cbp")
    split_config = _cbp_config(tmp_path / "split-cbp")
    full = Experiment(full_config, data, full_config.output_dir)
    split = Experiment(split_config, data, split_config.output_dir)
    assert isinstance(split.method, CBP)
    initial_generator_state = split.method_rng.get_state()

    full.run(full_config.total_updates)
    split.run(stop_after)
    assert not torch.equal(split.method_rng.get_state(), initial_generator_state)
    assert any(torch.any(ages == 0).item() for ages in split.method.ages)

    restored = resume_experiment(split.run_dir / "checkpoint.pt", data=data)
    _assert_tree_equal(restored.method.state_dict(), split.method.state_dict())
    assert restored.progress.step == stop_after
    assert restored.stream.offset == stop_after % split_config.examples_per_task

    restored.run(split_config.total_updates - stop_after)
    _assert_tree_equal(restored.model.state_dict(), full.model.state_dict())
    _assert_tree_equal(restored.method.state_dict(), full.method.state_dict())
    _assert_tree_equal(restored.method_rng.get_state(), full.method_rng.get_state())
    _assert_tree_equal(restored.stream.state_dict(), full.stream.state_dict())
    assert asdict(restored.progress) == asdict(full.progress)
    split_log = (restored.run_dir / "metrics.jsonl").read_bytes()
    assert split_log == (full.run_dir / "metrics.jsonl").read_bytes()


def test_cbp_cli_runs_and_resumes_with_explicit_limits(tmp_path, monkeypatch, capsys):
    from p13 import train

    run_dir = tmp_path / "cbp-cli"
    config = _cbp_config(run_dir)
    path = tmp_path / "cbp.json"
    path.write_text(json.dumps(config.to_dict()), encoding="utf-8")

    monkeypatch.setattr("sys.argv", ["p13.train", "--config", str(path), "--max-steps", "2"])
    train.main()
    first_summary = json.loads(capsys.readouterr().out)
    assert first_summary["method"] == "cbp"
    assert first_summary["completed_updates"] == 2
    assert first_summary["finished"] is False

    checkpoint = run_dir / "checkpoint.pt"
    monkeypatch.setattr("sys.argv", ["p13.train", "--resume", str(checkpoint), "--max-steps", "3"])
    train.main()
    resumed_summary = json.loads(capsys.readouterr().out)
    assert resumed_summary["method"] == "cbp"
    assert resumed_summary["invocation_updates"] == 3
    assert resumed_summary["completed_updates"] == 5
    assert resumed_summary["finished"] is False
    assert load_checkpoint(checkpoint)["stream"]["task_index"] == 1


@pytest.mark.parametrize("mode", ["config", "resume"])
@pytest.mark.parametrize("max_steps", [0, -1])
def test_invalid_cli_limit_fails_before_data_resume_or_output(
    tmp_path, monkeypatch, mode, max_steps
):
    from p13 import train

    config = _config(tmp_path / "invalid-limit-run")
    config_path = tmp_path / "config.json"
    config_path.write_text(json.dumps(config.to_dict()), encoding="utf-8")

    def forbidden_mutating_setup(*args, **kwargs):
        pytest.fail("invalid limits must fail before loading data or resuming logs")

    monkeypatch.setattr(train, "load_data", forbidden_mutating_setup)
    monkeypatch.setattr(train, "resume_experiment", forbidden_mutating_setup)
    source_path = config_path if mode == "config" else tmp_path / "checkpoint.pt"
    monkeypatch.setattr(
        "sys.argv",
        ["p13.train", f"--{mode}", str(source_path), "--max-steps", str(max_steps)],
    )
    with pytest.raises(SystemExit) as exit_info:
        train.main()
    assert exit_info.value.code == 2
    assert not (tmp_path / "invalid-limit-run").exists()
