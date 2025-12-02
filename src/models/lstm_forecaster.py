
"""lstm_forecaster.py

Minimal LSTM forecaster interface (skeleton).

This is intentionally lightweight to be used as a *portfolio* component.
You can later plug in PyTorch / TensorFlow depending on your environment.
"""

from __future__ import annotations
from dataclasses import dataclass
import numpy as np


@dataclass
class LSTMFakeModel:
    """A placeholder LSTM–like forecaster.

    For portfolio purposes we keep the implementation simple and framework–free.
    You can later replace this with a real PyTorch implementation.
    """

    window: int = 20

    def fit(self, series: np.ndarray) -> None:
        """'Fit' model on series (dummy: store moving–average baseline)."""
        self.mean_ = float(series.mean())

    def predict(self, horizon: int = 10) -> np.ndarray:
        """Return a flat forecast equal to the learned mean."""
        return np.full(shape=(horizon,), fill_value=self.mean_, dtype=float)
