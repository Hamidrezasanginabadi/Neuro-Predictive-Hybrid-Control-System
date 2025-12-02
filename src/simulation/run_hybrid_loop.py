
"""run_hybrid_loop.py

Glue script that:
- creates an inverted pendulum environment
- applies a very simple 'controller'
- logs and plots the response

You can later:
- replace the simple controller with LQR/MPC gains from MATLAB
- add an LSTM forecaster for disturbances
"""

from __future__ import annotations
import matplotlib.pyplot as plt
import numpy as np

from src.simulation.pendulum_env import InvertedPendulumEnv


def simple_pd(theta: float, theta_dot: float,
              Kp: float = -50.0, Kd: float = -5.0) -> float:
    """Very rough PD controller on pole angle."""
    return Kp * theta + Kd * theta_dot


def main():
    env = InvertedPendulumEnv(dt=0.02)
    n_steps = 500

    thetas = []
    xs = []

    s = env.reset()
    for _ in range(n_steps):
        u = simple_pd(s.theta, s.theta_dot)
        s = env.step(u)
        thetas.append(s.theta)
        xs.append(s.x)

    t = np.arange(n_steps) * env.dt

    plt.figure()
    plt.plot(t, thetas, label="theta (rad)")
    plt.xlabel("Time [s]")
    plt.ylabel("Angle [rad]")
    plt.title("Inverted Pendulum – Simple PD Controller")
    plt.legend()
        # Do not specify GUI backend; rely on default
    plt.savefig("pendulum_response.png", dpi=150)


if __name__ == "__main__":
    main()
