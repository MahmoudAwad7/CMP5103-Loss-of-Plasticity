"""Standard online SGD baseline, with pre-update prediction scoring only."""

# SGD: ordinary gradient-based parameter updates
# Online: one example at a time, no mini-batches
# Pre-update scoring: measure prediction before each update

from __future__ import annotations

from dataclasses import dataclass
import math
from typing import Any

import torch
from torch import nn
from torch.nn import functional as F


@dataclass(frozen=True)
class StepResult:
    loss: float    
    correct: int    # 0 or 1, whether the prediction was correct
    prediction: int # to store loss & prediction for each example


class BPMethod:
    """One cross-entropy SGD update per example."""

    def __init__(self, model: nn.Module, learning_rate: float) -> None:   # model is the NN using (BP or CBP), & LR
        if (   # checking the LR
            isinstance(learning_rate, bool)      
            or not isinstance(learning_rate, (float, int))
            or not math.isfinite(learning_rate)
            or learning_rate <= 0
        ):
            raise ValueError("learning_rate must be finite and positive")
        self.model = model # store the model 
        self.learning_rate = float(learning_rate) # store the LR 
        self.optimizer = torch.optim.SGD(
            model.parameters(), lr=self.learning_rate, momentum=0, weight_decay=0 
        ) # SGD update the parameters so wnew = wold - learning_rate * gradient 

    def _forward(self, x: torch.Tensor) -> torch.Tensor: # to pass the input through the model and return the logits
        return self.model(x)

    def step(self, x: torch.Tensor, y: torch.Tensor) -> StepResult:  # repeating these steps for each example 1. x: input image & y: Correct label
        if x.ndim != 2 or x.shape[0] != 1:  # [1, 784]
            raise ValueError("online SGD requires x with batch size exactly one")
        if y.ndim != 1 or y.shape[0] != 1 or y.dtype != torch.long: # [1] and type long
            raise ValueError("online SGD requires one torch.long target")
        self.model.train() # 2.enable training mode 
        self.optimizer.zero_grad(set_to_none=True) # 3. clear the gradients after update 
        logits = self._forward(x) # 4. calculate logits by call NN in model.py
        if logits.ndim != 2 or logits.shape[0] != 1 or logits.shape[1] < 2: # [1, 10] and at least 2 classes, here we have 10
            raise ValueError("model must return one vector of class logits")
        loss = F.cross_entropy(logits, y) # 5. Calculate loss usnig equation loss = -log(softmax(logits)[y]) 
        loss_value = float(loss.detach().item()) # extract the numrical loss 
        if not math.isfinite(loss_value): # check loss
            raise FloatingPointError("non-finite BP loss; no optimizer update performed")
        # Score the prediction before the update.
        prediction = int(logits.detach().argmax(dim=1).item()) # 6. calculate prediction by max(logits) 
        target = int(y.item()) # extract the target label
        correct = int(prediction == target) # check if prediction is correct 0/1
        loss.backward() # 7. calculate the gradients of loss w.r.t model parameters
        self.optimizer.step() # 8. upadate the parameters SGD
        return StepResult(loss=loss_value, correct=correct, prediction=prediction) 

    def state_dict(self) -> dict[str, Any]:
        """Model weights are saved by the caller; this is method/optimizer state."""
        return {"method": "bp", "optimizer": self.optimizer.state_dict()} # save the method name & optimizer state

    def load_state_dict(self, state: dict[str, Any]) -> None: # load the saved BP state
        if not isinstance(state, dict) or state.get("method") != "bp":  # check if the saved state belongs to BP
            raise ValueError("checkpoint does not contain BP method state")
        self._load_optimizer(state.get("optimizer")) 

    def _load_optimizer(self, optimizer_state: dict[str, Any] | None) -> None:
        if not isinstance(optimizer_state, dict):
            raise ValueError("checkpoint is missing the BP optimizer state")
        self.optimizer.load_state_dict(optimizer_state)  # load the saved optimizer state
        for group in self.optimizer.param_groups:
            if ( # ordinary SGD
                group.get("momentum", 0) != 0
                or group.get("weight_decay", 0) != 0
                or group.get("nesterov", False)
            ):
                raise ValueError("checkpoint is incompatible with plain online SGD")
            learning_rate = group["lr"]
            if not math.isfinite(learning_rate) or learning_rate <= 0:
                raise ValueError("checkpoint is incompatible with plain online SGD")
        self.learning_rate = float(self.optimizer.param_groups[0]["lr"])
