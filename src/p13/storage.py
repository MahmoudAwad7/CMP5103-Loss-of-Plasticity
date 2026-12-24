"""Atomic checkpoints, RNG snapshots, and checkpoint-consistent JSONL logs."""

from __future__ import annotations

import copy
import json
import os
from pathlib import Path
import random
import tempfile
from typing import Any, BinaryIO, Callable

import torch

try:
    import numpy as np
except ImportError:  # NumPy is optional for this module's own functionality.
    np = None


class CheckpointError(RuntimeError): # custom error for checkpoint problems
    """A checkpoint could not be safely saved, loaded or interpreted."""


def capture_rng_state() -> dict[str, Any]: # save the current random generator
    """Save global RNG state without initializing CUDA."""
    state: dict[str, Any] = {
        "format_version": 1,
        "python": random.getstate(), # save Python and PyTorch CPU
        "torch_cpu": torch.get_rng_state().clone(),
        "torch_cuda": [],
    }
    if torch.cuda.is_initialized():
        state["torch_cuda"] = [value.clone() for value in torch.cuda.get_rng_state_all()]
    if np is not None:
        name, keys, position, has_gauss, cached_gaussian = np.random.get_state()
        state["numpy"] = {
            "name": str(name),
            "keys": keys.tolist(),
            "position": int(position),
            "has_gauss": int(has_gauss),
            "cached_gaussian": float(cached_gaussian),
        }
    return state


def restore_rng_state(state: dict[str, Any]) -> None:
    """Restore global RNG state on a compatible device setup."""
    if not isinstance(state, dict) or state.get("format_version") != 1:
        raise CheckpointError("Unsupported or missing RNG snapshot format_version")
    if "python" not in state or not isinstance(state.get("torch_cpu"), torch.Tensor):
        raise CheckpointError("RNG snapshot is missing Python or PyTorch CPU state")
    cuda_states = state.get("torch_cuda", [])
    if not isinstance(cuda_states, list):
        raise CheckpointError("RNG snapshot has invalid CUDA state")
    for device_state in cuda_states:
        if not isinstance(device_state, torch.Tensor):
            raise CheckpointError("RNG snapshot has invalid CUDA state")
    if cuda_states and (
        not torch.cuda.is_available() or len(cuda_states) != torch.cuda.device_count()
    ):
        raise CheckpointError("Saved CUDA RNG state requires the same available device count")
    if "numpy" in state and np is None:
        raise CheckpointError("Saved NumPy RNG state requires NumPy to be installed")
    try:
        random.setstate(state["python"])
        torch.set_rng_state(state["torch_cpu"].cpu())
        if cuda_states:
            torch.cuda.set_rng_state_all([value.cpu() for value in cuda_states])
        if "numpy" in state:
            saved = state["numpy"]
            np.random.set_state(
                (
                    saved["name"],
                    np.asarray(saved["keys"], dtype=np.uint32),
                    saved["position"],
                    saved["has_gauss"],
                    saved["cached_gaussian"],
                )
            )
    except (KeyError, TypeError, ValueError, RuntimeError) as exc:
        raise CheckpointError(f"Invalid RNG snapshot: {exc}") from exc


def _atomic_write(path: Path, writer: Callable[[BinaryIO], Any]) -> None:
    """Flush a temporary file beside the destination before replacing it."""
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary: Path | None = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="wb", prefix=f".{path.name}.", suffix=".tmp", dir=path.parent, delete=False
        ) as handle:
            temporary = Path(handle.name)
            writer(handle)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temporary, path)
        temporary = None
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


def atomic_save_checkpoint(payload: dict[str, Any], path: str | Path) -> None:
    """Atomically save a caller-defined mapping; never pickle a model object."""
    if not isinstance(payload, dict) or not all(isinstance(key, str) for key in payload):
        raise CheckpointError("Checkpoint payload must be a dictionary with string keys")
    destination = Path(path)
    try:
        _atomic_write(destination, lambda handle: torch.save(payload, handle))
    except Exception as exc:
        raise CheckpointError(f"Could not save checkpoint {destination}: {exc}") from exc


def load_checkpoint(path: str | Path) -> dict[str, Any]:
    """Load tensor/plain-value state on CPU with PyTorch's restricted loader.

    The caller must still validate its experiment schema, configuration and data
    identity before applying the state. Use checkpoints from trusted provenance.
    """
    source = Path(path)
    try:
        payload = torch.load(source, map_location="cpu", weights_only=True)
    except Exception as exc:
        raise CheckpointError(f"Could not load checkpoint {source}: {exc}") from exc
    if not isinstance(payload, dict) or not all(isinstance(key, str) for key in payload):
        raise CheckpointError(f"Invalid checkpoint {source}: expected a dictionary with string keys")
    return payload


def _encode_record(record: dict[str, Any]) -> tuple[str, dict[str, Any]]:
    if not isinstance(record, dict) or not all(isinstance(key, str) for key in record):
        raise ValueError("Log records must be dictionaries with string keys")
    try:
        encoded = json.dumps(record, ensure_ascii=False, sort_keys=True, allow_nan=False)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"Log records must contain finite JSON-compatible values: {exc}") from exc
    record_copy = json.loads(encoded)
    return encoded, record_copy


class JsonlLogger:
    """Append metric records and restore the last committed log on resume."""

    def __init__(self, path: str | Path, *, resume: bool = False) -> None:
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self._records: list[dict[str, Any]] = []
        self._ready = not resume
        if not resume:
            with self.path.open("x", encoding="utf-8", newline="\n"):
                pass

    def log(self, record: dict[str, Any]) -> None:
        if not self._ready:
            raise RuntimeError("Restore logger checkpoint state before logging in resume mode")
        encoded, record_copy = _encode_record(record)
        with self.path.open("a", encoding="utf-8", newline="\n") as handle:
            handle.write(encoded + "\n")
            handle.flush()
        self._records.append(record_copy)

    def state_dict(self) -> dict[str, Any]:
        if not self._ready:
            raise RuntimeError("Logger checkpoint state has not been restored")
        return {"records": copy.deepcopy(self._records)}

    def load_state_dict(self, state: dict[str, Any]) -> None:
        if not isinstance(state, dict) or not isinstance(state.get("records"), list):
            raise ValueError("Logger checkpoint state must contain a records list")
        lines = []
        records = []
        for record in state["records"]:
            encoded, record_copy = _encode_record(record)
            lines.append(encoded + "\n")
            records.append(record_copy)
        content = "".join(lines).encode("utf-8")
        _atomic_write(self.path, lambda handle: handle.write(content))
        self._records = records
        self._ready = True
