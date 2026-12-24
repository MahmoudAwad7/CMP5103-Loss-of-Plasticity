"""Small CPU checks for generic persistence; no dataset or research method."""

import json
import random

import pytest
import torch

from p13 import storage
from p13.storage import (
    CheckpointError,
    JsonlLogger,
    atomic_save_checkpoint,
    capture_rng_state,
    load_checkpoint,
    restore_rng_state,
)


def test_checkpoint_round_trip_is_restricted_loader_compatible(tmp_path):
    path = tmp_path / "checkpoint.pt"
    payload = {
        "schema_version": 1,
        "step": 7,
        "weights": torch.arange(6, dtype=torch.float32).reshape(2, 3),
        "optimizer": {"state": {}, "param_groups": [{"lr": 0.003}]},
        "rng": capture_rng_state(),
    }
    atomic_save_checkpoint(payload, path)
    restored = load_checkpoint(path)
    assert restored["schema_version"] == 1
    assert restored["step"] == 7
    assert torch.equal(restored["weights"], payload["weights"])
    assert restored["optimizer"] == payload["optimizer"]
    assert restored["weights"].device.type == "cpu"
    assert torch.equal(restored["rng"]["torch_cpu"], payload["rng"]["torch_cpu"])


def test_failed_save_preserves_previous_checkpoint_and_cleans_temp(tmp_path, monkeypatch):
    path = tmp_path / "checkpoint.pt"
    atomic_save_checkpoint({"step": 1}, path)
    previous_bytes = path.read_bytes()

    def fail_after_partial_write(payload, handle):
        handle.write(b"partial")
        raise OSError("simulated interrupted write")

    with monkeypatch.context() as patch:
        patch.setattr(storage.torch, "save", fail_after_partial_write)
        with pytest.raises(CheckpointError, match="Could not save checkpoint"):
            atomic_save_checkpoint({"step": 2}, path)
    assert path.read_bytes() == previous_bytes
    assert load_checkpoint(path) == {"step": 1}
    assert list(tmp_path.iterdir()) == [path]


@pytest.mark.parametrize("content", [b"not a checkpoint", b"PK\x03\x04"])
def test_invalid_or_truncated_checkpoint_fails_clearly(tmp_path, content):
    path = tmp_path / "broken.pt"
    path.write_bytes(content)
    with pytest.raises(CheckpointError, match="Could not load checkpoint"):
        load_checkpoint(path)


def test_non_mapping_checkpoint_is_rejected(tmp_path):
    path = tmp_path / "wrong.pt"
    torch.save([1, 2], path)
    with pytest.raises(CheckpointError, match="expected a dictionary"):
        load_checkpoint(path)


def test_rng_round_trip_repeats_future_draws():
    original = capture_rng_state()
    try:
        random.seed(413)
        torch.manual_seed(79)
        if storage.np is not None:
            storage.np.random.seed(271)
        snapshot = capture_rng_state()
        expected_python = [random.random() for _ in range(3)]
        expected_torch = torch.rand(5)
        expected_numpy = storage.np.random.random(4) if storage.np is not None else None
        random.random()
        torch.rand(9)
        restore_rng_state(snapshot)
        assert [random.random() for _ in range(3)] == expected_python
        assert torch.equal(torch.rand(5), expected_torch)
        if storage.np is not None:
            assert storage.np.array_equal(storage.np.random.random(4), expected_numpy)
    finally:
        restore_rng_state(original)


def test_invalid_rng_version_is_rejected():
    with pytest.raises(CheckpointError, match="format_version"):
        restore_rng_state({"format_version": 99})


def test_rng_capture_does_not_initialize_available_cuda(monkeypatch):
    monkeypatch.setattr(torch.cuda, "is_available", lambda: True)
    monkeypatch.setattr(torch.cuda, "is_initialized", lambda: False)

    def forbidden_cuda_state_call():
        raise AssertionError("CPU RNG capture must not initialize CUDA")

    monkeypatch.setattr(torch.cuda, "get_rng_state_all", forbidden_cuda_state_call)
    snapshot = capture_rng_state()
    assert snapshot["torch_cuda"] == []


def test_logger_restore_rolls_back_post_checkpoint_and_partial_lines(tmp_path):
    path = tmp_path / "metrics.jsonl"
    logger = JsonlLogger(path)
    logger.log({"kind": "window", "step": 10, "accuracy": 0.5})
    committed = logger.state_dict()
    logger.log({"kind": "window", "step": 20, "accuracy": 0.75})
    with path.open("a", encoding="utf-8") as handle:
        handle.write('{"step":')

    resumed = JsonlLogger(path, resume=True)
    with pytest.raises(RuntimeError, match="Restore logger"):
        resumed.log({"step": 30})
    resumed.load_state_dict(committed)
    assert [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()] == committed["records"]
    resumed.log({"kind": "window", "step": 20, "accuracy": 0.75})
    assert len(resumed.state_dict()["records"]) == 2


def test_logger_restore_recreates_missing_file(tmp_path):
    path = tmp_path / "missing.jsonl"
    logger = JsonlLogger(path, resume=True)
    logger.load_state_dict({"records": [{"step": 1, "count": 3}]})
    assert json.loads(path.read_text(encoding="utf-8")) == {"step": 1, "count": 3}


def test_fresh_logger_never_overwrites_existing_file(tmp_path):
    path = tmp_path / "metrics.jsonl"
    path.write_text("existing\n", encoding="utf-8")
    with pytest.raises(FileExistsError):
        JsonlLogger(path)
    assert path.read_text(encoding="utf-8") == "existing\n"


def test_logger_rejects_non_finite_values_without_appending(tmp_path):
    path = tmp_path / "metrics.jsonl"
    logger = JsonlLogger(path)
    with pytest.raises(ValueError, match="finite JSON"):
        logger.log({"loss": float("nan")})
    assert logger.state_dict() == {"records": []}
    assert path.read_text(encoding="utf-8") == ""


def test_logger_checkpoint_containers_are_detached(tmp_path):
    logger = JsonlLogger(tmp_path / "metrics.jsonl")
    record = {"step": 1, "metadata": {"label": "original"}}
    logger.log(record)
    record["metadata"]["label"] = "changed"
    snapshot = logger.state_dict()
    snapshot["records"][0]["metadata"]["label"] = "also changed"
    assert logger.state_dict()["records"][0]["metadata"]["label"] == "original"
