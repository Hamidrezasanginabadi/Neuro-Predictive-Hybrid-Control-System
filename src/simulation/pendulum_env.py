
"""pendulum_env.py

Very simple discrete–time inverted pendulum model (cart–pole style).

This is deliberately simplified for portfolio purposes. The goal is to show:
- state representation
- step() API
- integration with controllers
"""

from __future__ import annotations
import numpy as np
from dataclasses import dataclass


@dataclass
class PendulumState:
    x: float      # cart position
    x_dot: float  # cart velocity
    theta: float  # pole angle (rad, 0 = upright)
    theta_dot: float  # pole angular velocity


class InvertedPendulumEnv:
    def __init__(self, dt: float = 0.02):
        self.dt = dt
        self.g = 9.81
        self.M = 1.0   # cart mass
        self.m = 0.1   # pole mass
        self.l = 0.5   # pole length
        self.state = PendulumState(0.0, 0.0, 0.05, 0.0)  # slightly perturbed

    def reset(self) -> PendulumState:
        self.state = PendulumState(0.0, 0.0, 0.05, 0.0)
        return self.state

    def step(self, u: float) -> PendulumState:
        """Advance the dynamics using a crude Euler integration."""
        s = self.state
        dt = self.dt

        # Very simplified linearised dynamics around upright
        theta_ddot = (self.g / self.l) * s.theta + u
        theta_dot = s.theta_dot + theta_ddot * dt
        theta = s.theta + theta_dot * dt

        x_ddot = u
        x_dot = s.x_dot + x_ddot * dt
        x = s.x + x_dot * dt

        self.state = PendulumState(x, x_dot, theta, theta_dot)
        return self.state
