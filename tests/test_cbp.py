"""Small, deterministic CPU checks for Continual Backpropagation."""

from copy import deepcopy
import math

import pytest
import torch

from p13.baseline import BPMethod
from p13.cbp import CBP
from p13.model import build_model
from p13.storage import atomic_save_checkpoint, load_checkpoint


def make_method(model, *, seed=27, **settings):
    generator = torch.Generator(device="cpu").manual_seed(seed)
    return CBP(model, learning_rate=0.05, generator=generator, **settings)


def test_contribution_uses_forward_activations_and_updated_outgoing_weights():
    model = build_model(width=2, seed=11)
    first, second, third, head = model.layers[0], model.layers[2], model.layers[4], model.layers[6]
    with torch.no_grad():
        first.weight.zero_()
        first.weight[:, 0] = torch.tensor([1.0, -2.0])
        second.weight.copy_(torch.tensor([[1.0, -3.0], [2.0, 4.0]]))
        third.weight.copy_(torch.tensor([[2.0, 0.0], [-1.0, 2.0]]))
        head.weight.zero_()
        head.weight[:2].copy_(torch.tensor([[1.0, -1.0], [-1.0, 1.0]]))

    reference_model = deepcopy(model)
    bp = BPMethod(reference_model, learning_rate=0.05)
    cbp = make_method(model, utility_decay=0.5, replacement_rate=0.0)
    for utility in cbp.utilities:
        utility.copy_(torch.tensor([3.0, 5.0]))
    image = torch.zeros(1, 784)
    image[0, 0] = 1.0
    label = torch.tensor([0])

    old_head_weights = reference_model.layers[6].weight.detach().clone()
    expected_result = bp.step(image, label)
    assert not torch.equal(reference_model.layers[6].weight, old_head_weights)
    assert cbp.step(image, label) == expected_result
    assert expected_result.prediction == 1
    assert expected_result.correct == 0

    activations_before_sgd = ([1.0, 0.0], [1.0, 2.0], [2.0, 3.0])
    for layer_index, activation in enumerate(activations_before_sgd):
        weights = reference_model.layers[2 * layer_index + 2].weight.detach()
        contribution = torch.tensor(activation) * weights.abs().sum(dim=0)
        expected = 0.5 * (torch.tensor([3.0, 5.0]) + contribution)
        torch.testing.assert_close(cbp.utilities[layer_index], expected, rtol=0, atol=0)
        assert cbp.ages[layer_index].tolist() == [1, 1]


def test_maturity_and_replacement_credit_use_strict_boundaries():
    model = build_model(width=2, seed=11)
    cbp = make_method(model, maturity_threshold=2, replacement_rate=0.5)
    image = torch.zeros(1, 784)
    label = torch.tensor([0])
    random_state = cbp.generator.get_state().clone()

    for age, credit in [(1, 0.0), (2, 0.0), (3, 1.0)]:
        cbp.step(image, label)
        assert [ages.tolist() for ages in cbp.ages] == [[age, age]] * 3
        assert cbp.replacement_credit == [credit] * 3
        assert torch.equal(cbp.generator.get_state(), random_state)

    cbp.step(image, label)
    assert [ages.tolist() for ages in cbp.ages] == [[0, 4]] * 3
    assert cbp.replacement_credit == [1.0] * 3
    assert not torch.equal(cbp.generator.get_state(), random_state)


def test_replacement_chooses_lowest_utility_eligible_units_and_resets_connections():
    model = build_model(width=3, seed=11)
    first, second, third = model.layers[0], model.layers[2], model.layers[4]
    with torch.no_grad():
        for layer in (first, second, third):
            layer.bias.fill_(-1.0)
    cbp = make_method(
        model, utility_decay=0.5, maturity_threshold=1, replacement_rate=0.25
    )
    cbp.ages[0].copy_(torch.tensor([0, 2, 6]))
    cbp.ages[1].copy_(torch.tensor([4, 0, 4]))
    cbp.utilities[0].copy_(torch.tensor([0.0, 8.0, 2.0]))
    cbp.utilities[1].copy_(torch.tensor([2.0, 0.0, 8.0]))
    cbp.replacement_credit[0] = 0.75
    cbp.replacement_credit[1] = 0.75
    before = deepcopy(model.state_dict())
    global_rng = torch.get_rng_state().clone()

    cbp.step(torch.zeros(1, 784), torch.tensor([0]))

    assert [ages.tolist() for ages in cbp.ages] == [[1, 3, 0], [0, 1, 5], [1, 1, 1]]
    assert cbp.replacement_credit == [0.25, 0.25, 0.0]
    assert cbp.utilities[0].tolist() == [0.0, 4.0, 0.0]
    assert cbp.utilities[1].tolist() == [0.0, 0.0, 4.0]
    assert first.bias.tolist() == [-1.0, -1.0, 0.0]
    assert second.bias.tolist() == [0.0, -1.0, -1.0]
    assert torch.equal(first.weight[:2], before["layers.0.weight"][:2])
    assert not torch.equal(first.weight[2], before["layers.0.weight"][2])
    assert first.weight[2].abs().max().item() <= math.sqrt(6.0 / 784)
    assert torch.equal(second.weight[1:, :2], before["layers.2.weight"][1:, :2])
    assert not torch.equal(second.weight[0, :2], before["layers.2.weight"][0, :2])
    assert second.weight[:, 2].tolist() == [0.0, 0.0, 0.0]
    assert third.weight[:, 0].tolist() == [0.0, 0.0, 0.0]
    assert torch.equal(third.weight[:, 1:], before["layers.4.weight"][:, 1:])
    assert torch.equal(torch.get_rng_state(), global_rng)


def test_zero_replacement_matches_bp_exactly():
    model = build_model(width=4, seed=11)
    reference_model = deepcopy(model)
    cbp = make_method(model, maturity_threshold=0, replacement_rate=0.0)
    bp = BPMethod(reference_model, learning_rate=0.05)
    generator = torch.Generator().manual_seed(55)
    random_state = cbp.generator.get_state().clone()

    for target in range(5):
        image = torch.rand(1, 784, generator=generator)
        label = torch.tensor([target])
        assert cbp.step(image, label) == bp.step(image, label)
        for actual, expected in zip(model.parameters(), reference_model.parameters()):
            assert torch.equal(actual, expected)

    assert cbp.replacement_credit == [0.0] * 3
    assert torch.equal(cbp.generator.get_state(), random_state)


def test_checkpoint_recovers_next_renewals_and_method_state(tmp_path):
    model = build_model(width=3, seed=11)
    settings = {"maturity_threshold": 1, "replacement_rate": 0.25}
    cbp = make_method(model, **settings)
    initial_rng = cbp.generator.get_state().clone()
    image = torch.linspace(0, 1, 784).reshape(1, -1)
    for target in range(3):
        cbp.step(image, torch.tensor([target]))
    assert cbp.replacement_credit == [0.5] * 3
    assert not torch.equal(cbp.generator.get_state(), initial_rng)

    path = tmp_path / "cbp.pt"
    atomic_save_checkpoint({"model": model.state_dict(), "method": cbp.state_dict()}, path)
    checkpoint = load_checkpoint(path)
    restored_model = build_model(width=3, seed=12)
    restored = make_method(restored_model, seed=28, **settings)
    restored_model.load_state_dict(checkpoint["model"])
    restored.load_state_dict(checkpoint["method"])
    for target in range(3, 8):
        label = torch.tensor([target])
        assert restored.step(image, label) == cbp.step(image, label)

    for name, value in model.state_dict().items():
        assert torch.equal(restored_model.state_dict()[name], value)
    for actual, expected in zip(restored.ages, cbp.ages):
        assert torch.equal(actual, expected)
    for actual, expected in zip(restored.utilities, cbp.utilities):
        assert torch.equal(actual, expected)
    assert restored.replacement_credit == cbp.replacement_credit
    assert restored.optimizer.state_dict() == cbp.optimizer.state_dict()
    assert torch.equal(restored.generator.get_state(), cbp.generator.get_state())


def test_checkpoint_rejects_different_renewal_settings():
    cbp = make_method(build_model(width=2, seed=11), maturity_threshold=2)
    restored = make_method(build_model(width=2, seed=11), maturity_threshold=3)
    with pytest.raises(ValueError):
        restored.load_state_dict(cbp.state_dict())
