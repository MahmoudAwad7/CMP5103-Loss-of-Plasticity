"""Bounded CPU-only ordinary-BP throughput measurement, never a CBP estimate."""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import statistics
import time

import torch

from .baseline import BPMethod
from .data import PermutedMNISTStream, load_mnist, synthetic_digits
from .model import build_model
from .runner import environment


def run_updates(method: BPMethod, stream: PermutedMNISTStream, count: int) -> None:
    for _ in range(count):
        example = stream.next_example()
        method.step(example.x, example.y)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", choices=("synthetic", "mnist"), default="synthetic")
    parser.add_argument("--data-root", default="data")
    parser.add_argument("--download", action="store_true")
    parser.add_argument("--widths", nargs="+", type=int, default=[100])
    parser.add_argument("--threads", nargs="+", type=int, default=[1])
    parser.add_argument("--steps", type=int, default=500)
    parser.add_argument("--warmup", type=int, default=50)
    parser.add_argument("--repeats", type=int, default=3)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    if not (1 <= args.steps <= 10_000 and 1 <= args.warmup <= 1_000 and 1 <= args.repeats <= 5):
        parser.error("bounded benchmark requires steps 1..10000, warmup 1..1000 and repeats 1..5")
    if len(args.widths) > 4 or len(args.threads) > 4 or any(not 1 <= w <= 2000 for w in args.widths) or any(not 1 <= n <= 8 for n in args.threads):
        parser.error("use at most four widths 1..2000 and four CPU thread counts 1..8")
    total = (args.steps + args.warmup) * args.repeats * len(args.widths) * len(args.threads)
    if total > 50_000:
        parser.error("benchmark budget exceeds 50,000 total BP updates")
    if args.source == "synthetic" and args.download:
        parser.error("synthetic fixtures require no download")
    destination = Path(args.output)
    if destination.exists():
        parser.error("benchmark output exists; choose a new file")
    torch.set_num_threads(1)
    torch.use_deterministic_algorithms(True)
    if args.source == "mnist":
        data = load_mnist(args.data_root, download=args.download)
    else:
        data = synthetic_digits(4096, seed=2026)
    records = []
    summaries = []
    for threads in args.threads:
        torch.set_num_threads(threads)
        for width in args.widths:
            repeat_rates = []
            for repeat in range(args.repeats):
                seed = 100 + repeat
                model = build_model(width, seed)  # CPU explicitly; never .cuda().
                method = BPMethod(model, learning_rate=0.003)
                examples_per_task = len(data.labels)
                updates = args.warmup + args.steps
                tasks = (updates + examples_per_task - 1) // examples_per_task
                stream = PermutedMNISTStream(data, tasks, examples_per_task, 200 + repeat, 300 + repeat)
                run_updates(method, stream, args.warmup)
                started = time.perf_counter()
                run_updates(method, stream, args.steps)
                seconds = time.perf_counter() - started
                record = {
                    "width": width, "cpu_threads": threads, "repeat": repeat,
                    "initialization_seed": seed, "warmup_updates": args.warmup,
                    "timed_updates": args.steps, "seconds": seconds,
                    "updates_per_second": args.steps / seconds,
                    "parameter_count": sum(p.numel() for p in model.parameters()),
                }
                records.append(record)
                repeat_rates.append(record["updates_per_second"])
                print(json.dumps(record), flush=True)
            summaries.append({
                "width": width, "cpu_threads": threads,
                "median_updates_per_second": statistics.median(repeat_rates),
                "min_updates_per_second": min(repeat_rates),
                "max_updates_per_second": max(repeat_rates),
            })
    payload = {
        "schema_version": 1, "method": "ordinary_bp_only", "device": "cpu",
        "data_source": data.source, "data_fingerprint": data.fingerprint,
        "environment": environment(), "logical_cpu_count": os.cpu_count(),
        "created_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "total_optimizer_updates_including_warmup": total,
        "learning_rate": 0.003, "batch_size": 1,
        "timing_includes": "example indexing/permutation, pre-update metric extraction, forward/backward and SGD",
        "timing_excludes": "data load/hash, model/optimizer creation, warmup, checkpoint/log I/O; initial task permutation is warmed",
        "limitations": "Short warm CPU BP timing. Sustained throughput, accuracy and CBP runtime were not evaluated.",
        "records": records, "summary": summaries,
    }
    destination.parent.mkdir(parents=True, exist_ok=True)
    with destination.open("x", encoding="utf-8") as handle:
        json.dump(payload, handle, indent=2, allow_nan=False)
    print(f"Saved BP-only CPU measurements to {destination}")


if __name__ == "__main__":
    main()
