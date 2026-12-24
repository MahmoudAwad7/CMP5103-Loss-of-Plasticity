"""Generic online experiment loop and complete BP checkpoint/resume plumbing."""

from __future__ import annotations

from dataclasses import asdict, dataclass
import importlib.metadata
import json
import platform
from pathlib import Path
import time
from typing import Any

import torch

from .baseline import BPMethod, StepResult
from .cbp import CBP
from .config import ExperimentConfig
from .data import DigitData, PermutedMNISTStream, load_mnist, synthetic_digits
from .model import build_model
from .storage import (
    JsonlLogger,
    atomic_save_checkpoint,
    capture_rng_state,
    load_checkpoint,
    restore_rng_state,
)


def environment() -> dict[str, Any]: # record the execution environment
    return {
        "python": platform.python_version(),
        "platform": platform.platform(),
        "processor": platform.processor(),
        "torch": str(torch.__version__),    
        "torchvision": importlib.metadata.version("torchvision"),
        "numpy": importlib.metadata.version("numpy"),
        "cpu_threads": torch.get_num_threads(),
    }


def load_data(config: ExperimentConfig, *, download: bool = False) -> DigitData: # load the MNIST 
    if config.source == "synthetic":
        if download:
            raise ValueError("synthetic smoke fixtures do not need a download")
        return synthetic_digits(config.synthetic_size, config.synthetic_seed)
    return load_mnist(config.data_root, download=download)


@dataclass
class Progress: # track accuracy and loss
    step: int = 0
    total_correct: int = 0
    total_loss: float = 0.0
    task_seen: int = 0
    task_correct: int = 0
    task_loss: float = 0.0
    window_seen: int = 0
    window_correct: int = 0
    window_loss: float = 0.0


class Experiment:
    """Run one online experiment and save its progress."""

    schema_version = 1

    def __init__(
        self,
        config: ExperimentConfig,
        data: DigitData,
        run_dir: str | Path,
        *,
        resume_state: dict[str, Any] | None = None,
    ) -> None:
        self.config = config
        self.run_dir = Path(run_dir)
        if config.device == "cuda" and not torch.cuda.is_available():
            raise RuntimeError("CUDA was explicitly requested but is unavailable")
        torch.set_num_threads(config.cpu_threads)
        torch.use_deterministic_algorithms(True) # use deterministic algorithms
        self.model = build_model(config.width, config.initialization_seed).to(config.device) # initialize,  CPU or GPU
        self.method_rng = torch.Generator(device="cpu").manual_seed(config.method_seed)
        if config.method == "cbp": # select (BP or CBP)
            self.method = CBP(
                self.model, config.learning_rate, self.method_rng,
                utility_decay=config.cbp_utility_decay,
                maturity_threshold=config.cbp_maturity_threshold,
                replacement_rate=config.cbp_replacement_rate,
            )
        else:
            self.method = BPMethod(self.model, config.learning_rate)
        self.stream = PermutedMNISTStream(
            data, config.num_tasks, config.examples_per_task,
            config.permutation_seed, config.ordering_seed,
        )
        self.progress = Progress()
        self.loop_seconds = 0.0
        self.runtime = environment()
        if resume_state is not None:
            self._restore(resume_state)
            return

        self.run_dir.mkdir(parents=True, exist_ok=False)
        self.logger = JsonlLogger(self.run_dir / "metrics.jsonl")
        metadata = {
            "config": config.to_dict(),
            "environment": self.runtime,
            "data_source": data.source,
            "data_fingerprint": data.fingerprint,
            "created_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "cbp_implemented": True,
        }
        if config.method == "cbp":
            metadata["utility_variant"] = self.method.utility_variant
        (self.run_dir / "run.json").write_text(json.dumps(metadata, indent=2), encoding="utf-8")

    def _restore(self, state: dict[str, Any]) -> None: # # validate and restore
        if state.get("schema_version") != self.schema_version:
            raise ValueError("unsupported experiment checkpoint schema")
        if ExperimentConfig.from_dict(state.get("config")) != self.config:
            raise ValueError("checkpoint configuration does not match")
        saved_environment = state.get("environment", {})
        for key in ("python", "torch", "torchvision", "numpy", "cpu_threads"):
            if saved_environment.get(key) != self.runtime.get(key):
                raise ValueError(f"exact resume requires matching environment: {key}")
        self.stream.load_state_dict(state["stream"])
        progress = Progress(**state["progress"])
        if progress.step != self.stream.completed_steps or progress.task_seen != self.stream.offset:
            raise ValueError("checkpoint metric counts disagree with stream cursor")
        if not 0 <= progress.total_correct <= progress.step:
            raise ValueError("invalid checkpoint accuracy counters")
        if not 0 <= progress.task_correct <= progress.task_seen:
            raise ValueError("invalid checkpoint accuracy counters")
        if not (0 <= progress.window_correct <= progress.window_seen <= progress.task_seen):
            raise ValueError("invalid checkpoint window counters")
        self.model.load_state_dict(state["model"])
        method_state = state["method"]
        saved_rng = state["method_rng"].cpu()
        if self.config.method == "cbp":
            if not isinstance(method_state, dict):
                raise ValueError("invalid CBP method state")
            cbp_rng = method_state.get("generator_state")
            if not isinstance(cbp_rng, torch.Tensor) or not torch.equal(cbp_rng.cpu(), saved_rng):
                raise ValueError("checkpoint CBP generator state does not match experiment RNG state")
        self.method.load_state_dict(method_state)
        if self.config.method == "bp":
            self.method_rng.set_state(saved_rng)
        self.progress = progress
        self.loop_seconds = float(state["loop_seconds"])
        # Restore RNG before rewriting the log.
        restore_rng_state(state["rng"])
        self.logger = JsonlLogger(self.run_dir / "metrics.jsonl", resume=True)
        self.logger.load_state_dict(state["logger"])

    def snapshot(self, *, loop_seconds: float | None = None) -> dict[str, Any]: # collect all information
        return {
            "schema_version": self.schema_version,
            "config": self.config.to_dict(),
            "environment": self.runtime,
            "model": self.model.state_dict(),
            "method": self.method.state_dict(),
            "method_rng": self.method_rng.get_state(),
            "stream": self.stream.state_dict(),
            "progress": asdict(self.progress),
            "logger": self.logger.state_dict(),
            "rng": capture_rng_state(),
            "loop_seconds": self.loop_seconds if loop_seconds is None else loop_seconds,
        }

    def save(self, *, loop_seconds: float | None = None) -> None:
        atomic_save_checkpoint(self.snapshot(loop_seconds=loop_seconds), self.run_dir / "checkpoint.pt")

    def _record(self, kind: str, task_index: int, seen: int, correct: int, loss: float) -> None:
        self.logger.log({
            "type": kind,
            "step": self.progress.step,
            "task_index": task_index,
            "examples": seen,
            "correct": correct,
            "pre_update_accuracy": correct / seen, # accuracy = correct / total examples seen
            "mean_pre_update_loss": loss / seen,   # mean loss = total loss / total examples seen
        })

    def _update_metrics(self, result: StepResult, task_index: int) -> None:
        progress = self.progress
        progress.step += 1
        progress.total_correct += result.correct
        progress.total_loss += result.loss
        progress.task_seen += 1
        progress.task_correct += result.correct
        progress.task_loss += result.loss
        progress.window_seen += 1
        progress.window_correct += result.correct
        progress.window_loss += result.loss

        task_finished = progress.task_seen == self.config.examples_per_task
        window_finished = progress.window_seen == self.config.log_every
        if window_finished or task_finished:
            self._record("window", task_index, progress.window_seen, progress.window_correct, progress.window_loss)
            progress.window_seen = 0
            progress.window_correct = 0
            progress.window_loss = 0.0
        if task_finished:
            self._record("task", task_index, progress.task_seen, progress.task_correct, progress.task_loss)
            progress.task_seen = 0
            progress.task_correct = 0
            progress.task_loss = 0.0

    def run(self, max_steps: int) -> dict[str, Any]:
        """Run up to max_steps additional updates and save even a partial window."""
        if type(max_steps) is not int or max_steps <= 0:
            raise ValueError("max_steps must be a positive integer")
        start_step = self.progress.step
        remaining_steps = self.stream.total_steps - start_step
        started = time.perf_counter()
        for _ in range(min(max_steps, remaining_steps)):
            example = self.stream.next_example()         # 1. get the next permuted image and its label
            image = example.x.to(self.config.device)     # 2. move the input and label to the selected device
            label = example.y.to(self.config.device)
            result = self.method.step(image, label)      # 3. perform one training step using BP or CBP
            self._update_metrics(result, example.task_index) # 4. update the training metrics using the pre-update prediction
            if self.progress.step % self.config.checkpoint_every == 0:
                self.save(loop_seconds=self.loop_seconds + time.perf_counter() - started)
        seconds = time.perf_counter() - started
        self.loop_seconds += seconds
        self.save()
        completed_updates = self.progress.step
        invocation_updates = completed_updates - start_step
        summary = {
            "method": self.config.method,
            "data_source": self.stream.data.source,
            "purpose": self.config.purpose,
            "completed_updates": completed_updates,
            "configured_updates": self.stream.total_steps,
            "finished": completed_updates == self.stream.total_steps,
            "invocation_updates": invocation_updates,
            "invocation_loop_seconds": seconds,
            "invocation_updates_per_second": invocation_updates / seconds if seconds else None,
            "total_pre_update_accuracy": self.progress.total_correct / completed_updates if completed_updates else None,
            "loop_seconds_excludes": "data/model setup and final checkpoint; includes periodic checkpoints",
            "checkpoint": str(self.run_dir / "checkpoint.pt"),
        }
        (self.run_dir / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
        return summary


def resume_experiment(path: str | Path, data: DigitData | None = None) -> Experiment:
    path = Path(path)
    state = load_checkpoint(path)
    config = ExperimentConfig.from_dict(state["config"])
    if data is None:
        data = load_data(config)
    return Experiment(config, data, path.parent, resume_state=state)

