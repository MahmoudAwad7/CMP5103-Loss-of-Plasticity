"""Reproducible batch-one digit streams; no research-method implementation.

MNIST loading is opt-in and never downloads by default. Synthetic digits are
only a fixture for infrastructure tests and compute smoke tests, not MNIST.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass, field
import hashlib
from pathlib import Path
from typing import Any

import torch
from torch import Tensor


def _integer(name: str, value: Any, *, minimum: int = 0) -> int:  # to check validate value 
    if isinstance(value, bool) or not isinstance(value, int) or value < minimum:
        raise ValueError(f"{name} must be an integer >= {minimum}")
    return value


def _seed(name: str, value: Any) -> int:  # validate the seed value
    value = _integer(name, value)
    if value >= 2**63:
        raise ValueError(f"{name} must be smaller than 2**63")
    return value


def _task_seed(namespace: str, seed: int, task_index: int) -> int:
    """Stable domain separation; never use Python's process-randomized hash."""
    message = f"p13-stream-v1:{namespace}:{seed}:{task_index}".encode("ascii")
    return int.from_bytes(hashlib.sha256(message).digest()[:8], "little") % 2**63


@dataclass(frozen=True)
class DigitData: # store the original images & labels
    """Owns copies of the canonical tensors. Treat the exposed tensors as read-only."""

    images: Tensor
    labels: Tensor
    source: str = "provided"
    fingerprint: str = field(init=False)

    def __post_init__(self) -> None:
        images, labels = self.images, self.labels
        if not isinstance(images, Tensor) or not isinstance(labels, Tensor):
            raise ValueError("images and labels must be torch tensors")
        if images.device.type != "cpu" or labels.device.type != "cpu":
            raise ValueError("canonical digit data must be on CPU")
        if images.dtype != torch.float32:
            raise ValueError("images must be float32 normalized to [0, 1]")
        if labels.dtype != torch.int64:
            raise ValueError("labels must be int64")
        if images.ndim != 2 or images.shape[1] != 784: # 784 features (28 * 28)
            raise ValueError("images must have shape [N, 784]")
        if images.shape[0] < 1 or labels.shape != (images.shape[0],):
            raise ValueError("labels must have shape [N] matching nonempty images")
        if not isinstance(self.source, str) or not self.source:
            raise ValueError("source must be a nonempty string")
        if not torch.isfinite(images).all():
            raise ValueError("images must contain only finite values")
        if (images < 0).any() or (images > 1).any():
            raise ValueError("images must be normalized to [0, 1]")
        if (labels < 0).any() or (labels > 9).any(): # 0-9 
            raise ValueError("digit labels must be in [0, 9]")

        images = images.detach().clone().contiguous()
        labels = labels.detach().clone().contiguous()
        digest = hashlib.sha256()
        digest.update(f"p13-digits-v1:{images.shape[0]}:784:float32:int64".encode("ascii"))
        # numpy() supplies a buffer view; this does not duplicate every task.
        digest.update(memoryview(images.numpy()).cast("B"))
        digest.update(memoryview(labels.numpy()).cast("B"))
        object.__setattr__(self, "images", images)
        object.__setattr__(self, "labels", labels)
        object.__setattr__(self, "fingerprint", digest.hexdigest())


def load_mnist(root: str | Path, download: bool = False) -> DigitData:
    """Load torchvision's standard training split, normalizing exactly once.

    ``download=True`` must be supplied explicitly to allow network acquisition.
    The held-out test split is not substituted for the online training stream.
    """
    if not isinstance(download, bool):
        raise ValueError("download must be an explicit boolean")
    from torchvision.datasets import MNIST

    try:
        dataset = MNIST(root=str(Path(root).expanduser()), train=True, download=download)   # # load MNIST training dataset (60,000 images)
    except RuntimeError as exc:
        if not download:
            raise FileNotFoundError(
                f"MNIST training data could not be loaded from {root!s}. "
                "Downloading is disabled; use the explicit data-download option "
                "only when acquisition is intended."
            ) from exc
        raise
    images = dataset.data.reshape(-1, 784).to(dtype=torch.float32).div(255.0) # flatten images [60000, 784] and normalize by dividing by 255
    labels = dataset.targets.to(dtype=torch.int64)
    return DigitData(images, labels, source="mnist-train")


def synthetic_digits(size: int = 256, seed: int = 0) -> DigitData:
    """Generate explicitly synthetic fixtures without touching global RNG state."""
    size = _integer("size", size, minimum=1)
    seed = _seed("seed", seed)
    generator = torch.Generator(device="cpu").manual_seed(seed)
    images = torch.randint(0, 256, (size, 784), generator=generator, dtype=torch.int64)
    images = images.to(dtype=torch.float32).div(255.0)
    labels = torch.randint(0, 10, (size,), generator=generator, dtype=torch.int64)
    return DigitData(images, labels, source="synthetic-smoke")


@dataclass(frozen=True)
class TaskSpec: # store the pixel order
    task_index: int
    pixel_order: Tensor
    sample_order: Tensor


@dataclass(frozen=True)
class OnlineExample: # store one training example
    task_index: int
    offset: int
    sample_index: int
    x: Tensor
    y: Tensor


class PermutedMNISTStream:
    """A seekable, paired experimental stream with one example per logical step.

    Permutation/order generators are local and independent. Deriving their
    seeds from task IDs makes exact resume possible without replaying tasks.
    Only one task's ordering is cached, and canonical images are never changed.
    """

    schema_version = 1

    def __init__(
        self,
        data: DigitData,
        num_tasks: int,
        examples_per_task: int,
        permutation_seed: int,
        ordering_seed: int,
    ) -> None:
        if not isinstance(data, DigitData):
            raise ValueError("data must be DigitData")
        self.data = data
        self.num_tasks = _integer("num_tasks", num_tasks, minimum=1) # No. of tasks = 150 --> examples per task = 60,000
        self.examples_per_task = _integer("examples_per_task", examples_per_task, minimum=1)
        if self.examples_per_task > len(data.labels):
            raise ValueError("examples_per_task cannot exceed the canonical dataset size")
        self.permutation_seed = _seed("permutation_seed", permutation_seed) # use the same permutation for BP and CBP
        self.ordering_seed = _seed("ordering_seed", ordering_seed)          #              ordering seeds
        self._completed_steps = 0
        self._cached_spec: TaskSpec | None = None # only the current task

    @property
    def task_index(self) -> int:
        return self._completed_steps // self.examples_per_task

    @property
    def offset(self) -> int:
        return self._completed_steps % self.examples_per_task

    @property
    def completed_steps(self) -> int:
        return self._completed_steps

    @property
    def total_steps(self) -> int:
        return self.num_tasks * self.examples_per_task # 150 * 60,000 = 9,000,000

    def _make_spec(self, task_index: int) -> TaskSpec:
        pixel_generator = torch.Generator(device="cpu").manual_seed(
            _task_seed("pixels", self.permutation_seed, task_index)
        )
        order_generator = torch.Generator(device="cpu").manual_seed(
            _task_seed("examples", self.ordering_seed, task_index)
        )
        return TaskSpec(
            task_index,
            torch.randperm(784, generator=pixel_generator),
            torch.randperm(len(self.data.labels), generator=order_generator)[: self.examples_per_task],
        )

    def task_spec(self, task_index: int) -> TaskSpec:
        """Return a defensive copy suitable for inspection/stream pairing tests."""
        task_index = _integer("task_index", task_index)
        if task_index >= self.num_tasks:
            raise ValueError("task_index is outside the configured experiment")
        spec = self._cached_spec
        if spec is None or spec.task_index != task_index:
            spec = self._make_spec(task_index)
        return TaskSpec(spec.task_index, spec.pixel_order.clone(), spec.sample_order.clone())

    def next_example(self) -> OnlineExample:
        task_index, offset = divmod(self._completed_steps, self.examples_per_task)
        if task_index == self.num_tasks:
            raise StopIteration
        spec = self._cached_spec
        if spec is None:
            spec = self._make_spec(task_index)
            self._cached_spec = spec
        sample_index = int(spec.sample_order[offset])
        x = self.data.images[sample_index].index_select(0, spec.pixel_order).unsqueeze(0)
        y = self.data.labels[sample_index].reshape(1).clone()
        result = OnlineExample(task_index, offset, sample_index, x, y)
        self._completed_steps += 1
        if offset + 1 == self.examples_per_task:
            self._cached_spec = None
        return result

    def __iter__(self) -> PermutedMNISTStream:
        return self

    def __next__(self) -> OnlineExample:
        return self.next_example()

    def state_dict(self) -> dict[str, int | str]:
        """Safe primitive metadata; task/order generators are reconstructed."""
        return {
            "schema_version": self.schema_version,
            "data_fingerprint": self.data.fingerprint,
            "data_source": self.data.source,
            "num_tasks": self.num_tasks,
            "examples_per_task": self.examples_per_task,
            "permutation_seed": self.permutation_seed,
            "ordering_seed": self.ordering_seed,
            "task_index": self.task_index,
            "offset": self.offset,
        }

    def load_state_dict(self, state: Mapping[str, Any]) -> None:
        expected = self.state_dict()
        if not isinstance(state, Mapping) or set(state) != set(expected):
            raise ValueError("stream checkpoint has an incompatible schema")
        for key in (
            "schema_version", "num_tasks", "examples_per_task", "permutation_seed",
            "ordering_seed", "task_index", "offset",
        ):
            _integer(f"checkpoint {key}", state[key])
        for key in ("data_fingerprint", "data_source"):
            if not isinstance(state[key], str):
                raise ValueError(f"checkpoint {key} must be a string")
        for key in expected.keys() - {"task_index", "offset"}:
            if state[key] != expected[key]:
                raise ValueError(f"stream checkpoint does not match {key}")
        task_index, offset = state["task_index"], state["offset"]
        if task_index > self.num_tasks or offset >= self.examples_per_task:
            raise ValueError("stream checkpoint cursor is outside the experiment")
        if task_index == self.num_tasks and offset != 0:
            raise ValueError("completed stream checkpoint must have offset zero")
        self._completed_steps = task_index * self.examples_per_task + offset
        self._cached_spec = None
