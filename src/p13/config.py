"""Strict, dependency-free JSON configuration for the online protocol."""

from __future__ import annotations

from dataclasses import asdict, dataclass, fields
import json
import math
from pathlib import Path
from typing import Any


DEFAULT_UTILITY_DECAY = 0.99
DEFAULT_MATURITY_THRESHOLD = 100
DEFAULT_REPLACEMENT_RATE = 1e-6


def validate_cbp_settings(width: int, decay: float, maturity: int, rate: float) -> None:
    if isinstance(decay, bool) or not isinstance(decay, (int, float)) or not 0 <= decay < 1:
        raise ValueError("CBP utility decay must be in [0, 1)")
    if type(maturity) is not int or maturity < 0:
        raise ValueError("CBP maturity threshold must be a nonnegative integer")
    if isinstance(rate, bool) or not isinstance(rate, (int, float)) or not 0 <= rate <= 1:
        raise ValueError("CBP replacement rate must be in [0, 1]")
    if width * rate > 1:
        raise ValueError("CBP replacement rate times width must be at most one")


@dataclass(frozen=True)
class ExperimentConfig:
    method: str = "bp"
    width: int = 100
    learning_rate: float = 0.003
    num_tasks: int = 2
    examples_per_task: int = 32
    batch_size: int = 1
    initialization_seed: int = 11
    permutation_seed: int = 22
    ordering_seed: int = 33
    method_seed: int = 44
    source: str = "synthetic"
    synthetic_size: int = 128
    synthetic_seed: int = 55
    data_root: str = "data"
    device: str = "cpu"
    cpu_threads: int = 1
    log_every: int = 16
    checkpoint_every: int = 32
    output_dir: str = "runs/smoke-bp"
    purpose: str = "infrastructure_smoke"
    cbp_utility_decay: float = DEFAULT_UTILITY_DECAY
    cbp_maturity_threshold: int = DEFAULT_MATURITY_THRESHOLD
    cbp_replacement_rate: float = DEFAULT_REPLACEMENT_RATE

    def __post_init__(self) -> None:
        if self.method not in {"bp", "cbp"}:
            raise ValueError("method must be bp or cbp")
        if self.source not in {"mnist", "synthetic"}:
            raise ValueError("source must be mnist or synthetic")
        if self.device not in {"cpu", "cuda"}:
            raise ValueError("device must explicitly be cpu or cuda; no automatic GPU selection")
        if self.purpose not in {"infrastructure_smoke", "bp_timing", "planned_reproduction"}:
            raise ValueError("unknown run purpose")
        positive_counts = (
            "width", "num_tasks", "examples_per_task", "synthetic_size",
            "cpu_threads", "log_every", "checkpoint_every",
        )
        for name in positive_counts:
            value = getattr(self, name)
            if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
                raise ValueError(f"{name} must be a positive integer")
        if type(self.batch_size) is not int or self.batch_size != 1:
            raise ValueError("the scientific online protocol requires batch_size=1")
        seed_fields = (
            "initialization_seed", "permutation_seed", "ordering_seed", "method_seed", "synthetic_seed",
        )
        for name in seed_fields:
            seed = getattr(self, name)
            if type(seed) is not int or not 0 <= seed < 2**63:
                raise ValueError(f"{name} must be an integer in [0, 2**63)")
        rate = self.learning_rate
        if (
            isinstance(rate, bool) or not isinstance(rate, (int, float))
            or not math.isfinite(rate) or rate <= 0
        ):
            raise ValueError("learning_rate must be finite and positive")
        for name in ("data_root", "output_dir"):
            path = getattr(self, name)
            if not isinstance(path, str) or not path.strip():
                raise ValueError(f"{name} must be a nonempty path string")
        if self.source == "synthetic" and self.examples_per_task > self.synthetic_size:
            raise ValueError("examples_per_task cannot exceed the synthetic training pool")
        if self.source == "mnist" and self.examples_per_task > 60_000:
            raise ValueError("a task is one pass without replacement through at most 60,000 images")
        if self.method == "cbp":
            validate_cbp_settings(
                self.width, self.cbp_utility_decay, self.cbp_maturity_threshold, self.cbp_replacement_rate
            )

    @property
    def total_updates(self) -> int:
        return self.num_tasks * self.examples_per_task

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, value: dict[str, Any]) -> ExperimentConfig:
        if not isinstance(value, dict):
            raise ValueError("configuration must be a JSON object")
        unknown = set(value) - {field.name for field in fields(cls)}
        if unknown:
            raise ValueError(f"unknown configuration keys: {sorted(unknown)}")
        return cls(**value)

    @classmethod
    def read(cls, path: str | Path) -> ExperimentConfig:
        config_text = Path(path).read_text(encoding="utf-8")
        return cls.from_dict(json.loads(config_text))

