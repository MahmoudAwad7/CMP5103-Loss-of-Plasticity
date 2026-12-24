"""Load completed main runs and prepare matched probe inputs."""

import hashlib
import importlib.metadata
import json
from pathlib import Path
import platform

import torch
from torchvision.datasets import MNIST

from p13.data import DigitData, PermutedMNISTStream, load_mnist
from p13.model import build_model
from p13.storage import load_checkpoint


HISTORY_TASKS = 150
TASK_EXAMPLES = 60_000
HISTORY_UPDATES = HISTORY_TASKS * TASK_EXAMPLES
PROBE_TASKS = (150, 151, 152)
PROBE_UPDATES = 20_000
WIDTH = 100
SEED_KEYS = ("initialization_seed", "permutation_seed", "ordering_seed", "method_seed")
BUNDLES = {seed: dict(zip(SEED_KEYS, (1100 + seed, 2200 + seed, 3300 + seed, 4400 + seed)))
           for seed in (1, 2, 3)}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def tensor_sha256(tensor):
    return hashlib.sha256(tensor.detach().cpu().contiguous().numpy().tobytes()).hexdigest()


def model_sha256(state):
    digest = hashlib.sha256()
    for name, tensor in sorted(state.items()):
        header = [name, str(tensor.dtype), list(tensor.shape), tensor_sha256(tensor)]
        digest.update(json.dumps(header, separators=(",", ":")).encode("utf-8"))
    return digest.hexdigest()


def exact_image_overlap(raw):
    """Find byte-identical images across official splits using raw pixel bytes."""
    train_matches = {}
    with (raw / "train-images-idx3-ubyte").open("rb") as train:
        train.seek(16)
        for index in range(TASK_EXAMPLES):
            train_matches.setdefault(train.read(784), []).append(index)
    overlap = []
    with (raw / "t10k-images-idx3-ubyte").open("rb") as test:
        test.seek(16)
        for index in range(10_000):
            matches = train_matches.get(test.read(784))
            if matches:
                overlap.append({"test_index": index, "training_indices": matches})
    return overlap


def load_splits(data_root):
    raw = data_root / "MNIST" / "raw"
    train = load_mnist(data_root, download=False)
    dataset = MNIST(root=str(data_root), train=False, download=False)
    test = DigitData(dataset.data.reshape(-1, 784).to(torch.float32).div(255.0),
                     dataset.targets.to(torch.int64), source="mnist-test")
    require(train.source == "mnist-train" and len(train.labels) == TASK_EXAMPLES
            and len(test.labels) == 10_000 and train.fingerprint != test.fingerprint,
            "Expected separate standard MNIST splits")
    for split in (train, test):
        require(set(split.labels.tolist()) == set(range(10)), f"Missing classes in {split.source}")
    return train, test, exact_image_overlap(raw)


def trained_start(run_dir, config, train, fresh, runtime):
    run = read_json(run_dir / "run.json")
    summary = read_json(run_dir / "summary.json")
    checkpoint = load_checkpoint(run_dir / "checkpoint.pt")

    recorded = run["config"]
    require(recorded == {**config, "output_dir": recorded["output_dir"]}
            and checkpoint["config"] == recorded and checkpoint["schema_version"] == 1,
            f"Unexpected main-run configuration: {run_dir}")
    for name, version in runtime.items():
        require(run["environment"].get(name) == checkpoint["environment"].get(name) == version,
                f"Main-run software or thread count differs for {name}: {run_dir}")

    stream = PermutedMNISTStream(train, HISTORY_TASKS, TASK_EXAMPLES,
                                 config["permutation_seed"], config["ordering_seed"])
    stream.load_state_dict(checkpoint["stream"])
    require(run["data_source"] == train.source and run["data_fingerprint"] == train.fingerprint
            and stream.completed_steps == HISTORY_UPDATES, f"Unexpected main-run stream: {run_dir}")
    method = config["method"]
    if method == "cbp":
        require(run.get("utility_variant") == "contribution", f"Unexpected CBP utility: {run_dir}")
    progress = checkpoint["progress"]
    require(summary["finished"] is True and summary["method"] == checkpoint["method"]["method"] == method
            and summary["completed_updates"] == summary["configured_updates"] == progress["step"] == HISTORY_UPDATES
            and progress["task_seen"] == progress["window_seen"] == 0
            and type(progress["total_correct"]) is int and 0 <= progress["total_correct"] <= HISTORY_UPDATES
            and summary["total_pre_update_accuracy"] == progress["total_correct"] / HISTORY_UPDATES,
            f"Main-run final state did not complete: {run_dir}")

    state = checkpoint["model"]
    require(set(state) == set(fresh), f"Unexpected model parameters: {run_dir}")
    for name, tensor in state.items():
        require(isinstance(tensor, torch.Tensor) and tensor.shape == fresh[name].shape
                and tensor.dtype == fresh[name].dtype and tensor.device.type == "cpu"
                and torch.isfinite(tensor).all().item(), f"Unexpected or nonfinite parameter {name}: {run_dir}")
    return state


def collect_probes(train, image_overlap):
    known_pixels = torch.arange(784)
    old_permutations = set()
    duplicate_training_indices = {index for match in image_overlap
                                  for index in match["training_indices"]}
    probes = []
    for seed, bundle in BUNDLES.items():
        stream = PermutedMNISTStream(train, HISTORY_TASKS + len(PROBE_TASKS), TASK_EXAMPLES,
                                    bundle["permutation_seed"], bundle["ordering_seed"])
        for index in range(HISTORY_TASKS):
            old_permutations.add(tensor_sha256(stream.task_spec(index).pixel_order))
        for index in PROBE_TASKS:
            task = stream.task_spec(index)
            order = task.sample_order[:PROBE_UPDATES].clone()
            indices = set(order.tolist())
            require(torch.equal(task.pixel_order.sort().values, known_pixels)
                    and len(indices) == PROBE_UPDATES and min(indices) >= 0 and max(indices) < len(train.labels)
                    and not indices.intersection(duplicate_training_indices),
                    f"Invalid permutation or overlapping training examples for seed {seed}, task index {index}")
            probes.append({"seed": seed, "task_index": index, "pixel_order": task.pixel_order,
                           "sample_order": order, "pixel_order_sha256": tensor_sha256(task.pixel_order),
                           "sample_order_sha256": tensor_sha256(order)})
    new_permutations = {probe["pixel_order_sha256"] for probe in probes}
    require(len(old_permutations) == HISTORY_TASKS * len(BUNDLES)
            and len(new_permutations) == len(probes) and not new_permutations.intersection(old_permutations),
            "Historical or probe pixel permutations are duplicated")
    return probes


def load_inputs(project_root, runs_root):
    train, test, overlap = load_splits(project_root / "data")
    runtime = {"python": platform.python_version(), "torch": str(torch.__version__),
               "torchvision": importlib.metadata.version("torchvision"),
               "numpy": importlib.metadata.version("numpy"), "cpu_threads": torch.get_num_threads()}

    states = {}
    for seed, bundle in BUNDLES.items():
        fresh = build_model(WIDTH, bundle["initialization_seed"]).state_dict()
        repeated = build_model(WIDTH, bundle["initialization_seed"]).state_dict()
        require(model_sha256(fresh) == model_sha256(repeated), f"Initialization is unstable for seed {seed}")
        states[seed] = {"fresh": fresh}
        configs = []
        for method in ("bp", "cbp"):
            config = read_json(project_root / "repro" / "configs" / f"seed{seed}-{method}.json")
            require(all(config[key] == value for key, value in bundle.items()),
                    f"Unexpected pinned seed bundle: {seed} {method}")
            run_dir = runs_root / Path(config["output_dir"]).relative_to("runs/retrained")
            states[seed][f"{method}_history"] = trained_start(run_dir, config, train, fresh, runtime)
            configs.append({key: value for key, value in config.items() if key not in ("method", "output_dir")})
        require(configs[0] == configs[1], f"Main runs are not paired for seed {seed}")
    return train, test, states, collect_probes(train, overlap)
