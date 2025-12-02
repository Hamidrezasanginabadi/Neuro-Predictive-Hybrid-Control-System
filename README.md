
# Hybrid Deep Learning & Optimal Control for Inverted Pendulum

This repository showcases an end–to–end **engineering project** that combines:

- ⚙️ *Classical Control*: LQR & MPC for inverted pendulum stabilisation  
- 🤖 *Deep Learning*: LSTM–based time–series forecasting of disturbance / reference  
- 🧪 *Simulation Environment*: Custom pendulum environment in Python + hooks to MATLAB/Simulink  
- 📊 *Reporting*: Plots and key performance indicators (overshoot, settling time, RMSE, etc.)

The goal is to demonstrate **multi–disciplinary skills** in:

- Control engineering (state–space, optimal control, constraints)
- Numerical simulation (discrete–time models, integration)
- Machine learning / deep learning (PyTorch–style API, LSTM)
- Clean software engineering (modular structure, reproducible pipeline)

---

## Project Structure

```text
Hamid_SuperProject/
├─ README.md                 # You are here
├─ requirements.txt          # Python dependencies
├─ src/
│  ├─ data/
│  │  └─ dataset_loader.py   # Loading & preprocessing time–series data
│  ├─ models/
│  │  └─ lstm_forecaster.py  # LSTM model for disturbance / reference prediction
│  ├─ control/
│  │  ├─ lqr_controller.m    # MATLAB/Octave: LQR design for inverted pendulum
│  │  └─ mpc_controller.m    # MATLAB: basic MPC setup
│  └─ simulation/
│     ├─ pendulum_env.py     # Inverted pendulum dynamics
│     └─ run_hybrid_loop.py  # Closed–loop sim: Forecast + Control
└─ reports/
   └─ project_overview.md    # High–level explanation & results (to be extended)
```

---

## How to Run (Python Part)

```bash
# 1. Create and activate virtual environment (optional)
python -m venv .venv
source .venv/bin/activate  # on Windows: .venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run a simple simulation with a random disturbance
python -m src.simulation.run_hybrid_loop
```

The Python side focuses on:

- numerical simulation of the inverted pendulum
- plugging in an LSTM forecaster (once trained)
- computing performance metrics

---

## How to Use the MATLAB Controllers

1. Open `src/control/lqr_controller.m` in MATLAB or Octave.  
2. Run the script to:
   - define the linearised state–space model of the inverted pendulum
   - compute the LQR gain `K`
   - optionally simulate a step response

3. Open `src/control/mpc_controller.m` to see a basic formulation of MPC for the same model.

You can either:

- run the controllers directly in MATLAB, or  
- export gains to be used in the Python environment.

---

## Skills Demonstrated (for Recruiters / Professors)

- **Mathematical modelling** of dynamical systems (inverted pendulum)
- **Optimal control** (LQR) and **constrained control** (MPC)
- **Time–series deep learning** (LSTM for prediction)
- **Code organisation**: clear modules, re–usable components
- **Reproducibility** via `requirements.txt` and simple CLI commands

This project is ideal as a **portfolio piece** for:

- Control / automation / robotics positions  
- Data science / ML roles with a flavour of engineering  
- Academic applications (MSc / PhD) in control, power systems, robotics, or mechatronics

---

## Next Steps / Possible Extensions

- Add a **reinforcement learning** agent (e.g. DDPG / PPO) and compare to LQR/MPC  
- Implement **non–linear model** of the pendulum (large angles)  
- Add Jupyter notebooks for:
  - data exploration
  - LSTM training curves
  - controller performance comparison

Feel free to clone, extend, and adapt this structure for your own CV / JobVision profile.
