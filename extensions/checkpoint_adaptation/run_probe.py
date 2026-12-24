"""Run the fixed checkpoint adaptation protocol with ordinary BP in every branch."""

import argparse
import json
import math
import os
from pathlib import Path
import time


HERE = Path(__file__).resolve().parent
PROJECT = HERE.parents[1]
CONDITIONS = ("bp_history", "cbp_history", "fresh")
WIDTH = 100
LR = 0.003
EVALUATION_UPDATES = (0, 1_000, 5_000, 10_000, 20_000)
TEST_COUNT = 10_000
TEST_BATCH = 256
EXPECTED_BRANCHES = 27


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def write_json(path, record):
    with path.open("x", encoding="utf-8") as stream:
        json.dump(record, stream, indent=2, allow_nan=False)
        stream.write("\n")


def write_row(stream, row):
    stream.write(json.dumps(row, allow_nan=False) + "\n")
    stream.flush()


def new_branch(initialization_seed, weights):
    from p13.baseline import BPMethod
    from p13.model import build_model

    model = build_model(WIDTH, initialization_seed)
    model.load_state_dict(weights)
    method = BPMethod(model, LR)
    optimizer = method.optimizer.state_dict()
    group = optimizer["param_groups"][0]
    require(not optimizer["state"] and group["lr"] == LR
            and group["momentum"] == group["weight_decay"] == 0,
            "The probe optimizer is not fresh, plain SGD")
    return method


def evaluate(model, images, labels, batch_size=TEST_BATCH):
    import torch
    from torch.nn.functional import cross_entropy

    correct = 0
    loss = 0.0
    was_training = model.training
    model.eval()
    with torch.inference_mode():
        for start in range(0, len(labels), batch_size):
            subset = slice(start, start + batch_size)
            logits = model(images[subset])
            target = labels[subset]
            correct += int(logits.argmax(dim=1).eq(target).sum().item())
            loss += float(cross_entropy(logits, target, reduction="sum").item())
    model.train(was_training)
    mean_loss = loss / len(labels)
    require(0 <= correct <= len(labels) and math.isfinite(mean_loss) and mean_loss >= 0,
            "Non-finite or invalid held-out metrics")
    return {"test_examples": len(labels), "correct": correct, "accuracy": correct / len(labels),
            "cross_entropy": mean_loss}


def online_step(method, train, pixel_order, sample_index):
    x = train.images[sample_index].index_select(0, pixel_order).unsqueeze(0)
    y = train.labels[sample_index].reshape(1).clone()
    return method.step(x, y)


def focused_checks():
    """Exercise an update and exact metric accounting with no scientific data."""
    import torch
    from torch.nn.functional import cross_entropy
    from p13.data import synthetic_digits
    from p13.model import build_model
    from inputs import model_sha256

    initialization_seed = 1101
    source = build_model(WIDTH, initialization_seed).state_dict()
    digest = model_sha256(source)
    left = new_branch(initialization_seed, source)
    right = new_branch(initialization_seed, source)
    require(left.model is not right.model and left.optimizer is not right.optimizer,
            "The focused branches share live objects")
    train = synthetic_digits(8, seed=9701)
    test = synthetic_digits(7, seed=9702)
    permutation = torch.arange(783, -1, -1)
    test_images = test.images.index_select(1, permutation)
    before = model_sha256(left.model.state_dict())
    step = online_step(left, train, permutation, 0)
    require(math.isfinite(step.loss) and model_sha256(left.model.state_dict()) != before,
            "The focused SGD step did not update its branch")
    require(model_sha256(source) == model_sha256(right.model.state_dict()) == digest == before,
            "A probe branch modified a shared starting state")
    with torch.inference_mode():
        logits = left.model(test_images)
        expected_correct = int(logits.argmax(dim=1).eq(test.labels).sum().item())
        expected_loss = cross_entropy(logits, test.labels).item()
    after_step = model_sha256(left.model.state_dict())
    score = evaluate(left.model, test_images, test.labels, batch_size=3)
    require(score["correct"] == expected_correct and score["test_examples"] == len(test.labels)
            and math.isclose(score["cross_entropy"], expected_loss, abs_tol=1e-6),
            "The focused batched evaluation disagrees with direct evaluation")
    require(left.model.training and model_sha256(left.model.state_dict()) == after_step,
            "Evaluation changed the model or left it out of training mode")


def fit_branch(method, train, test, test_images, probe, key, log):
    train_seconds = 0.0
    eval_seconds = 0.0
    last_update = 0
    sample_order = probe["sample_order"].tolist()
    require(len(sample_order) == EVALUATION_UPDATES[-1] and len(test.labels) == TEST_COUNT,
            "Unexpected probe sample counts")
    for update in EVALUATION_UPDATES:
        began = time.perf_counter()
        for sample_index in sample_order[last_update:update]:
            step = online_step(method, train, probe["pixel_order"], sample_index)
            require(math.isfinite(step.loss), "Training produced a non-finite loss")
        train_seconds += time.perf_counter() - began
        began = time.perf_counter()
        score = evaluate(method.model, test_images, test.labels)
        eval_seconds += time.perf_counter() - began
        write_row(log, {**key, "update": update, **score, "training_elapsed_s": train_seconds})
        last_update = update
    return train_seconds, eval_seconds


def run(output, inputs, started):
    import torch
    from inputs import BUNDLES, model_sha256

    output.mkdir(parents=True, exist_ok=False)
    train, test, states, probes = inputs
    require(len(probes) * len(CONDITIONS) == EXPECTED_BRANCHES, "Wrong number of probes")
    expected_start = {seed: {name: model_sha256(state) for name, state in collection.items()}
                      for seed, collection in states.items()}
    counts = {"finished_branches": 0, "training_updates": 0, "evaluation_examples": 0}
    timing = {"training_seconds": 0.0, "evaluation_seconds": 0.0}
    with (output / "metrics.jsonl").open("x", encoding="utf-8") as metrics, (
        output / "branches.jsonl"
    ).open("x", encoding="utf-8") as branches:
        for probe in probes:
            seed = probe["seed"]
            task = probe["task_index"]
            test_images = test.images.index_select(1, probe["pixel_order"])
            for condition in CONDITIONS:
                began = time.perf_counter()
                key = {"seed": seed, "task_index": task, "condition": condition}
                state = states[seed][condition]
                initialization_seed = BUNDLES[seed]["initialization_seed"]
                method = new_branch(initialization_seed, state)
                start_hash = model_sha256(method.model.state_dict())
                require(start_hash == expected_start[seed][condition], f"Wrong branch starting weights: {key}")
                training_s, evaluation_s = fit_branch(method, train, test, test_images, probe, key, metrics)
                end_hash = model_sha256(method.model.state_dict())
                require(end_hash != start_hash and model_sha256(state) == start_hash,
                        f"A branch did not update or modified the starting state: {key}")
                require(all(torch.isfinite(tensor).all().item() for tensor in method.model.state_dict().values()),
                        f"Non-finite final weights: {key}")
                write_row(branches, {**key, "start_model_sha256": start_hash, "end_model_sha256": end_hash,
                                    "pixel_order_sha256": probe["pixel_order_sha256"],
                                    "sample_order_sha256": probe["sample_order_sha256"],
                                    "training_updates": EVALUATION_UPDATES[-1], "training_seconds": training_s,
                                    "evaluation_seconds": evaluation_s, "branch_seconds": time.perf_counter() - began})
                counts["finished_branches"] += 1
                counts["training_updates"] += EVALUATION_UPDATES[-1]
                counts["evaluation_examples"] += len(EVALUATION_UPDATES) * len(test.labels)
                timing["training_seconds"] += training_s
                timing["evaluation_seconds"] += evaluation_s
                print(f"Completed branch {counts['finished_branches']}/{EXPECTED_BRANCHES} "
                      f"(seed {seed}, task index {task}, {condition}).", flush=True)
    require(counts == {"finished_branches": 27, "training_updates": 540_000, "evaluation_examples": 1_350_000},
            "The completed probe counts do not match the protocol")
    write_json(output / "summary.json", {
        **counts, **timing, "elapsed_s": time.perf_counter() - started,
        "training_updates_per_second": counts["training_updates"] / timing["training_seconds"],
    })


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runs", type=Path, default=PROJECT / "runs" / "retrained")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--output", type=Path)
    mode.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    started = time.perf_counter()
    for name in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
        os.environ[name] = "1"

    import torch
    from inputs import load_inputs

    torch.set_num_threads(1)
    focused_checks()
    inputs = load_inputs(PROJECT, runs_root=args.runs.resolve())
    print("Focused SGD/evaluation checks and six-checkpoint/probe validation passed.", flush=True)
    if not args.check_only:
        run(args.output.resolve(), inputs, started)


if __name__ == "__main__":
    main()
