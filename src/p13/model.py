"""Ordinary feed-forward classification model; no CBP logic lives here."""

# Feed-forward: Information from input to hidden layers to output 
# Classification: digits from 0 to 9
# No CBP logic only we will defines the Neural Ntework, BP and CBP use the same architecture

from __future__ import annotations

import torch
from torch import nn  # Neural Network


def _positive_integer(value: int, name: str) -> None:
    if isinstance(value, bool) or not isinstance(value, int) or value <= 0:    # reject Boolean values * non-integer values *  zero and negative values
        raise ValueError(f"{name} must be a positive integer")


class OnlineMLP(nn.Module): # online its one example at a time
    """Three hidden ReLU layers followed by an unnormalized class-logit head."""

    def __init__(
        self, width: int, input_size: int = 784, num_classes: int = 10  # No. of neurons , # Input size = 28*28 = 784, No. of classes = 10 (digits from 0 to 9)
    ) -> None:
        super().__init__() # access to the parent class
        _positive_integer(width, "width")
        _positive_integer(input_size, "input_size")
        _positive_integer(num_classes, "num_classes")
        if num_classes < 2:   # because our model design for classification 
            raise ValueError("num_classes must be at least two")
        self.width = width
        self.input_size = input_size
        self.num_classes = num_classes
        first_hidden = nn.Linear(input_size, width)     # 784 --> 100 So we have 78,400 weights + 100 biases
        second_hidden = nn.Linear(width, width)         # 100 --> 100            10,000 weights + 100 biases
        third_hidden = nn.Linear(width, width)          # 100 --> 100            10,000 weights + 100 biases
        classifier = nn.Linear(width, num_classes)      # 100 --> 10             1,000 weights  + 10 biases  total 99,710
        self.layers = nn.Sequential(
            first_hidden,
            nn.ReLU(),
            second_hidden,
            nn.ReLU(),
            third_hidden,
            nn.ReLU(),
            classifier,  # after classifier we don't need ReLU because we need the real number 
        )
        for layer in (first_hidden, second_hidden, third_hidden):
            nn.init.kaiming_uniform_(layer.weight, nonlinearity="relu")
            nn.init.zeros_(layer.bias)
        nn.init.kaiming_uniform_(classifier.weight, nonlinearity="linear")
        nn.init.zeros_(classifier.bias)

    def _check_input(self, x: torch.Tensor) -> None:
        if x.ndim != 2 or x.shape[1] != self.input_size:           # returns the number of dimensions (batch size, input features, 1 = 784) and shape[1] = 784
            raise ValueError(f"expected [batch, {self.input_size}] input")

    def forward(self, x: torch.Tensor) -> torch.Tensor:     # just recieves the input and pass it through the layers and return the output
        self._check_input(x)
        return self.layers(x)

    def forward_with_hidden(self, x: torch.Tensor) -> tuple[torch.Tensor, list[torch.Tensor]]:  # final output logits, hidden layer activations
        self._check_input(x)
        hidden = []  # to store the three hidden layer activations
        for layer in self.layers:
            x = layer(x)
            if isinstance(layer, nn.ReLU):
                hidden.append(x.detach())  # detach to calculate neuron utility 
        return x, hidden


def build_model(width: int, seed: int) -> OnlineMLP:
    """Build the model on CPU and restore the caller's RNG state afterward."""
    if isinstance(seed, bool) or not isinstance(seed, int) or not 0 <= seed < 2**63: # to create fixed seed and use it in BP & CPB 
        raise ValueError("seed must be an integer in [0, 2**63)")
    with torch.random.fork_rng(devices=[]):
        local_generator = torch.Generator(device="cpu").manual_seed(seed) # create a generator number in cpu 
        torch.set_rng_state(local_generator.get_state())
        return OnlineMLP(width=width)
