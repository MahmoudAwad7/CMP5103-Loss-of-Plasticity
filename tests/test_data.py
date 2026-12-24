"""Data-plumbing checks only. These tests contain no CBP method logic."""

from dataclasses import replace
import copy

import pytest
import torch

from p13.data import DigitData, PermutedMNISTStream, load_mnist, synthetic_digits


def stream(data=None, **overrides):
    if data is None:
        data = synthetic_digits(size=12, seed=17)
    kwargs = dict(num_tasks=3, examples_per_task=7, permutation_seed=101, ordering_seed=202)
    kwargs.update(overrides)
    return PermutedMNISTStream(data, **kwargs)


def assert_same_example(left, right):
    assert (left.task_index, left.offset, left.sample_index) == (
        right.task_index, right.offset, right.sample_index
    )
    assert torch.equal(left.x, right.x)
    assert torch.equal(left.y, right.y)


def test_permutations_are_fixed_bijections_and_task_specific():
    s = stream()
    first = s.task_spec(0)
    again = s.task_spec(0)
    second = s.task_spec(1)
    assert torch.equal(first.pixel_order.sort().values, torch.arange(784))
    assert len(first.sample_order.unique()) == s.examples_per_task
    assert torch.equal(first.pixel_order, again.pixel_order)
    assert torch.equal(first.sample_order, again.sample_order)
    assert not torch.equal(first.pixel_order, second.pixel_order)
    assert not torch.equal(first.sample_order, second.sample_order)
    # Inspection cannot mutate the stream's cached order.
    s.next_example()
    exposed = s.task_spec(0)
    exposed.pixel_order.fill_(0)
    assert torch.equal(s.task_spec(0).pixel_order, first.pixel_order)


def test_example_permutation_preserves_labels_and_canonical_data():
    data = synthetic_digits(size=12, seed=17)
    images_before, labels_before = data.images.clone(), data.labels.clone()
    s = stream(data)
    spec = s.task_spec(0)
    for offset in range(s.examples_per_task):
        example = s.next_example()
        index = int(spec.sample_order[offset])
        assert example.x.shape == (1, 784)
        assert example.y.shape == (1,)
        assert torch.equal(example.x[0], data.images[index][spec.pixel_order])
        assert int(example.y[0]) == int(data.labels[index])
        assert torch.equal(example.x[0].sort().values, data.images[index].sort().values)
    assert torch.equal(data.images, images_before)
    assert torch.equal(data.labels, labels_before)


def test_paired_streams_ignore_method_rng_consumption():
    bp, future_student_method = stream(), stream()
    private_rng = torch.Generator().manual_seed(999)
    for _ in range(bp.total_steps):
        a = bp.next_example()
        torch.rand(31, generator=private_rng)
        torch.rand(7)  # unrelated model/global RNG usage must not affect data
        b = future_student_method.next_example()
        assert_same_example(a, b)


def test_local_generators_do_not_change_global_torch_rng():
    torch.manual_seed(441)
    before = torch.get_rng_state().clone()
    s = stream()
    s.task_spec(2)
    s.next_example()
    assert torch.equal(before, torch.get_rng_state())


def test_pixel_and_sample_generators_are_independent():
    base = stream().task_spec(1)
    changed_pixels = stream(permutation_seed=999).task_spec(1)
    changed_order = stream(ordering_seed=999).task_spec(1)
    assert torch.equal(base.sample_order, changed_pixels.sample_order)
    assert not torch.equal(base.pixel_order, changed_pixels.pixel_order)
    assert torch.equal(base.pixel_order, changed_order.pixel_order)
    assert not torch.equal(base.sample_order, changed_order.sample_order)


@pytest.mark.parametrize("consumed", [0, 1, 6, 7, 8, 20, 21])
def test_checkpoint_resumes_exact_next_example_at_every_boundary(consumed):
    uninterrupted = stream()
    for _ in range(consumed):
        uninterrupted.next_example()
    state = copy.deepcopy(uninterrupted.state_dict())
    resumed = stream()
    resumed.load_state_dict(state)
    assert resumed.completed_steps == consumed
    assert resumed.state_dict() == uninterrupted.state_dict()
    for _ in range(uninterrupted.total_steps - consumed):
        assert_same_example(uninterrupted.next_example(), resumed.next_example())
    assert resumed.completed_steps == resumed.total_steps
    assert resumed.task_index == resumed.num_tasks
    assert resumed.offset == 0
    with pytest.raises(StopIteration):
        resumed.next_example()


def test_checkpoint_rejects_different_data_or_experiment():
    s = stream()
    state = s.state_dict()
    altered_images = s.data.images.clone()
    altered_images[0, 0] = 1 - altered_images[0, 0]
    altered = replace(s.data, images=altered_images)
    with pytest.raises(ValueError, match="fingerprint"):
        stream(altered).load_state_dict(state)
    with pytest.raises(ValueError, match="ordering_seed"):
        stream(ordering_seed=303).load_state_dict(state)
    with pytest.raises(ValueError, match="num_tasks"):
        stream(num_tasks=4).load_state_dict(state)


@pytest.mark.parametrize("changes", [
    {"task_index": -1}, {"task_index": 4}, {"offset": 7},
    {"task_index": 3, "offset": 1}, {"offset": True}, {"schema_version": 2},
])
def test_checkpoint_rejects_invalid_cursor_or_schema(changes):
    s = stream()
    state = {**s.state_dict(), **changes}
    with pytest.raises(ValueError):
        s.load_state_dict(state)


@pytest.mark.parametrize("changes", [
    {"num_tasks": 0}, {"examples_per_task": 0}, {"examples_per_task": 13},
    {"permutation_seed": -1}, {"ordering_seed": 2**63}, {"num_tasks": True},
])
def test_invalid_stream_configuration_fails(changes):
    with pytest.raises(ValueError):
        stream(**changes)


def test_digit_data_validates_and_copies_constructor_inputs():
    images = torch.zeros(2, 784)
    labels = torch.tensor([0, 1])
    data = DigitData(images, labels)
    images[0].fill_(1)
    labels[0] = 9
    assert torch.count_nonzero(data.images) == 0
    assert data.labels.tolist() == [0, 1]
    assert len(data.fingerprint) == 64
    assert synthetic_digits(2).source == "synthetic-smoke"
    with pytest.raises(ValueError):
        DigitData(torch.zeros(2, 28, 28), data.labels)
    with pytest.raises(ValueError):
        DigitData(torch.full((2, 784), 2.0), data.labels)
    with pytest.raises(ValueError):
        DigitData(data.images, torch.tensor([0, 10]))
    with pytest.raises(ValueError):
        DigitData(data.images.double(), data.labels)


def test_mnist_loader_uses_training_split_and_explicit_download_flag(monkeypatch, tmp_path):
    from torchvision import datasets

    calls = []

    class FakeMNIST:
        def __init__(self, **kwargs):
            calls.append(kwargs)
            self.data = torch.stack([
                torch.zeros(28, 28, dtype=torch.uint8),
                torch.full((28, 28), 255, dtype=torch.uint8),
            ])
            self.targets = torch.tensor([2, 8])

    monkeypatch.setattr(datasets, "MNIST", FakeMNIST)
    data = load_mnist(tmp_path)
    assert calls == [{"root": str(tmp_path), "train": True, "download": False}]
    assert data.source == "mnist-train"
    assert data.images.dtype == torch.float32
    assert data.images.shape == (2, 784)
    assert data.images[0].sum() == 0
    assert data.images[1].min() == 1
    assert data.labels.tolist() == [2, 8]
    load_mnist(tmp_path, download=True)
    assert calls[-1]["download"] is True


def test_missing_mnist_does_not_trigger_an_implicit_download(monkeypatch, tmp_path):
    from torchvision import datasets

    def missing(**kwargs):
        assert kwargs["download"] is False
        raise RuntimeError("fixture has no data")

    monkeypatch.setattr(datasets, "MNIST", missing)
    with pytest.raises(FileNotFoundError, match="Downloading is disabled"):
        load_mnist(tmp_path)
