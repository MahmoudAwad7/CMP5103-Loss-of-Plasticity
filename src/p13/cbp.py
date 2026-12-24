"""Continual Backpropagation with Equation 1 contribution utility."""

from __future__ import annotations

from typing import Any

import torch
from torch import nn

from .baseline import BPMethod, StepResult
from .config import (
    DEFAULT_MATURITY_THRESHOLD,
    DEFAULT_REPLACEMENT_RATE,
    DEFAULT_UTILITY_DECAY,
    validate_cbp_settings,
)
from .model import OnlineMLP


class CBP(BPMethod): # CBP inherits the ordinary BP method
    """Online SGD followed by selective renewal of hidden units."""

    schema_version = 1 # version of CBP checkpoint 
    utility_variant = "contribution"

    def __init__(
        self,
        model: OnlineMLP,            # NN
        learning_rate: float,        # SGD learning rate
        generator: torch.Generator,  # random generator for neuron replacement
        *,                           
        utility_decay: float = DEFAULT_UTILITY_DECAY,           # controls utility history 
        maturity_threshold: int = DEFAULT_MATURITY_THRESHOLD,   # minimum age for replacement 
        replacement_rate: float = DEFAULT_REPLACEMENT_RATE,     # controls replacement 
    ) -> None:
        validate_cbp_settings(model.width, utility_decay, maturity_threshold, replacement_rate) # check the CBP using config.py
        if generator.device.type != "cpu":
            raise ValueError("CBP requires a CPU generator for renewal")
        super().__init__(model, learning_rate) # call the parent class to initialize
        self.generator = generator             # cpu random gen.
        self.utility_decay = float(utility_decay)        # 0.99
        self.maturity_threshold = maturity_threshold     # 100
        self.replacement_rate = float(replacement_rate)  # 1e-6
        self.linear_layers = [layer for layer in model.layers if isinstance(layer, nn.Linear)] # store only the 4 linear layers without ReLU
        self._hidden: list[torch.Tensor] = [] # hidden activations (3)
        self.utilities = []                   # utility of each unit
        self.ages = []                        # age of each unit
        self.replacement_credit = []          # credit for replacement
        for layer in self.linear_layers[:-1]: # initialize all hidden layers except classifier 
            self.utilities.append(layer.weight.new_zeros(layer.out_features)) # output features = 100, for 3 hiddden = 3*100 = 300
            self.ages.append(layer.weight.new_zeros(layer.out_features, dtype=torch.long))  # 3*100 = 300
            self.replacement_credit.append(0.0) # 1+1+1 = 3

    def _forward(self, x: torch.Tensor) -> torch.Tensor:
        logits, self._hidden = self.model.forward_with_hidden(x) # calculate logits and store hidden activations
        return logits

    def step(self, x: torch.Tensor, y: torch.Tensor) -> StepResult:
        try:
            result = super().step(x, y) # call the parent class 8 steps of BP 
            self._update_and_renew()    # steps for CPB (utility & age & replace)
        finally:
            self._hidden = [] # clear activations
        return result

    @torch.no_grad()  # no gradient calculation for utility and replacement
    def _update_and_renew(self) -> None:
        selected_units = []  # layer index, neuron index
        for index, activation in enumerate(self._hidden):
            # The activation is from the prediction; the weights are post-SGD.
            outgoing = self.linear_layers[index + 1].weight    # outgoing from the next layer           
            contribution = activation[0].abs() * outgoing.abs().sum(dim=0) # contribution = |activation| * sum(|outgoing weights|)
            utility = self.utilities[index] # previous utility 
            utility.mul_(self.utility_decay).add_(contribution, alpha=1 - self.utility_decay) # utility = decay * previous_utility + (1 - decay) * contribution
            age = self.ages[index] # previous age
            age.add_(1) # increase age by 1

            eligible = age > self.maturity_threshold # age > 100, eligible for replacement
            eligible_count = int(eligible.sum().item()) # count 
            self.replacement_credit[index] += self.replacement_rate * eligible_count # credit += replacement rate * No. eligible neurons
            if eligible_count and self.replacement_credit[index] > 1:                # if eligible & credit > 1
                eligible_units = torch.where(eligible)[0]  # eligible units
                lowest = utility[eligible_units].argmin()  # get lowest utility 
                unit = int(eligible_units[lowest].item())  # neuron index
                selected_units.append((index, unit))      
                self.replacement_credit[index] -= 1        # reset the credit 

        for index, unit in selected_units:
            layer = self.linear_layers[index] # get layer for the selected neuron 
            new_weights = torch.empty((1, layer.in_features), dtype=layer.weight.dtype, device="cpu") # create new incoming weights [1, 784] or [1, 100]
            nn.init.kaiming_uniform_(new_weights, nonlinearity="relu", generator=self.generator) # Kaiming uniform for ReLU
            layer.weight[unit].copy_(new_weights[0])
            layer.bias[unit] = 0
            self.utilities[index][unit] = 0
            self.ages[index][unit] = 0

        # Zeroing takes priority for connections shared by two renewed units.
        for index, unit in selected_units:
            self.linear_layers[index + 1].weight[:, unit] = 0 # outgoing weights = 0

    def state_dict(self) -> dict[str, Any]: # save the CBP state
        return {
            "method": "cbp", 
            "schema_version": self.schema_version,
            "utility_variant": self.utility_variant,
            "optimizer": self.optimizer.state_dict(), # 
            "utility_decay": self.utility_decay,
            "maturity_threshold": self.maturity_threshold,
            "replacement_rate": self.replacement_rate,
            "utilities": [values.clone() for values in self.utilities],
            "ages": [values.clone() for values in self.ages],
            "replacement_credit": self.replacement_credit.copy(),
            "generator_state": self.generator.get_state(),
        }

    def load_state_dict(self, state: dict[str, Any]) -> None: # load the saved CBP state
        if not isinstance(state, dict) or state.get("method") != "cbp":
            raise ValueError("checkpoint does not contain CBP method state")
        if state.get("schema_version") != self.schema_version:
            raise ValueError("unsupported CBP checkpoint schema")
        for name in ("utility_variant", "utility_decay", "maturity_threshold", "replacement_rate"):
            if state.get(name) != getattr(self, name):
                raise ValueError(f"checkpoint does not match CBP setting: {name}")
        utilities = self._restore_layers(state.get("utilities"), self.utilities, "utilities")
        ages = self._restore_layers(state.get("ages"), self.ages, "ages")

        credit = state.get("replacement_credit")
        if not isinstance(credit, list) or len(credit) != len(self.replacement_credit):
            raise ValueError("invalid CBP replacement credit")
        for value in credit:
            if isinstance(value, bool) or not isinstance(value, (int, float)) or not 0 <= value <= 1:
                raise ValueError("invalid CBP replacement credit")

        generator_state = state.get("generator_state")
        if not isinstance(generator_state, torch.Tensor):
            raise ValueError("invalid CBP generator state")
        self._load_optimizer(state.get("optimizer"))
        self.generator.set_state(generator_state.cpu())
        self.utilities = utilities
        self.ages = ages
        self.replacement_credit = credit.copy()

    def _restore_layers( # restore the saved utilities & ages for each hidden layer
        self, saved: Any, current: list[torch.Tensor], name: str
    ) -> list[torch.Tensor]:
        if not isinstance(saved, list) or len(saved) != len(current):
            raise ValueError(f"invalid CBP {name}")
        restored = []
        for values, expected in zip(saved, current):
            if not isinstance(values, torch.Tensor) or values.shape != expected.shape or values.dtype != expected.dtype:
                raise ValueError(f"invalid CBP {name}")
            if not torch.isfinite(values).all().item() or (values < 0).any().item():
                raise ValueError(f"invalid CBP {name}")
            restored.append(values.to(expected.device).clone())
        return restored

