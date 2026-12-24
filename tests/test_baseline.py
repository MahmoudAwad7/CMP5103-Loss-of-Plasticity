"""Checks for the permitted standard BP baseline, not the student CBP core."""

import copy

import pytest
import torch
from torch import nn
from torch.nn import functional as F

from p13.baseline import BPMethod
from p13.model import OnlineMLP, build_model


def test_three_hidden_layers_width_and_initial_biases():
    model = build_model(width=7, seed=12)
    linears = [layer for layer in model.modules() if isinstance(layer, nn.Linear)]
    relus = [layer for layer in model.modules() if isinstance(layer, nn.ReLU)]
    assert [(layer.in_features, layer.out_features) for layer in linears] == [
        (784, 7), (7, 7), (7, 7), (7, 10)
    ]
    assert len(relus) == 3
    assert sum(parameter.numel() for parameter in model.parameters()) == 2*7**2 + 797*7 + 10
    assert all(torch.count_nonzero(layer.bias).item() == 0 for layer in linears)
    assert model(torch.zeros(1, 784)).shape == (1, 10)


def test_build_model_is_seeded_and_does_not_consume_global_rng():
    before = torch.get_rng_state().clone()
    first = build_model(width=5, seed=13)
    assert torch.equal(torch.get_rng_state(), before)
    second = build_model(width=5, seed=13)
    other = build_model(width=5, seed=14)
    assert all(torch.equal(a, b) for a, b in zip(first.parameters(), second.parameters()))
    assert any(not torch.equal(a, b) for a, b in zip(first.parameters(), other.parameters()))


class TrainableLogits(nn.Module):
    def __init__(self):
        super().__init__()
        self.logits = nn.Parameter(torch.tensor([0.1, -0.1]))

    def forward(self, x):
        return self.logits.unsqueeze(0).expand(x.shape[0], -1)


def test_accuracy_is_pre_update_even_when_learning_flips_prediction():
    model = TrainableLogits()
    method = BPMethod(model, learning_rate=1.0)
    x = torch.zeros(1, 784)
    y = torch.tensor([1], dtype=torch.long)
    initial_loss = F.cross_entropy(model(x), y).item()
    result = method.step(x, y)
    assert result.prediction == 0
    assert result.correct == 0
    assert result.loss == pytest.approx(initial_loss)
    assert model(x).argmax(dim=1).item() == 1


@pytest.mark.parametrize("batch", [0, 2])
def test_temporal_minibatches_are_rejected(batch):
    method = BPMethod(build_model(width=4, seed=1), learning_rate=0.003)
    with pytest.raises(ValueError, match="batch size exactly one"):
        method.step(torch.zeros(batch, 784), torch.zeros(batch, dtype=torch.long))


def test_wrong_target_shape_or_dtype_is_rejected():
    method = BPMethod(build_model(width=4, seed=1), learning_rate=0.003)
    for target in [torch.tensor(1), torch.tensor([1.0]), torch.tensor([1, 2])]:
        with pytest.raises(ValueError, match="torch.long target"):
            method.step(torch.zeros(1, 784), target)


def test_model_and_optimizer_roundtrip_preserve_next_update():
    model = build_model(width=4, seed=2)
    method = BPMethod(model, learning_rate=0.01)
    x = torch.linspace(0, 1, 784).reshape(1, 784)
    y = torch.tensor([3])
    method.step(x, y)
    model_state = copy.deepcopy(model.state_dict())
    method_state = copy.deepcopy(method.state_dict())
    restored_model = build_model(width=4, seed=55)
    restored_model.load_state_dict(model_state)
    restored_method = BPMethod(restored_model, learning_rate=0.5)
    restored_method.load_state_dict(method_state)
    assert restored_method.learning_rate == 0.01
    expected = method.step(x, y)
    actual = restored_method.step(x, y)
    assert actual == expected
    for a, b in zip(model.parameters(), restored_model.parameters()):
        torch.testing.assert_close(a, b, rtol=0, atol=0)


@pytest.mark.parametrize("width", [0, -1, True, 1.5])
def test_invalid_width_is_rejected(width):
    with pytest.raises(ValueError, match="positive integer"):
        OnlineMLP(width=width)


@pytest.mark.parametrize("learning_rate", [0, -0.1, float("nan"), float("inf"), True])
def test_invalid_learning_rate_is_rejected(learning_rate):
    with pytest.raises(ValueError, match="finite and positive"):
        BPMethod(build_model(width=4, seed=1), learning_rate=learning_rate)
