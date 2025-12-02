
"""dataset_loader.py

Utility functions to load and preprocess time–series data for the inverted
pendulum project. In a real project you would replace the dummy generator
below with actual CSV / sensor / simulation logs.
"""

from __future__ import annotations
import numpy as np


def generate_dummy_disturbance(n_steps: int = 1000, seed: int | None = 42) -> np.ndarray:
    """Generate a simple random disturbance signal.

    Parameters
    ----------
    n_steps:
        Length of time–series.
    seed:
        Random seed for reproducibility.

    Returns
    -------
    np.ndarray of shape (n_steps,)
    """
    rng = np.random.default_rng(seed)
    # Low–frequency random walk–like disturbance
    noise = rng.normal(scale=0.1, size=n_steps)
    disturbance = np.cumsum(noise)
    return disturbance
