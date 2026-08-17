# Trajectory Modeling and Monte Carlo Analysis

## Overview

This project uses Python to model projectile trajectories and evaluate how uncertainty in launch and aerodynamic parameters affects flight performance. It combines analytical projectile-motion equations, numerical integration, Monte Carlo simulation, statistical analysis, and data visualization.

The model evaluates projectile range, maximum altitude, and flight time under both idealized and aerodynamic-drag conditions.

## Features

- Models two-dimensional projectile motion under gravity.
- Models quadratic aerodynamic drag using numerical integration.
- Performs 1,000-run Monte Carlo simulations.
- Introduces uncertainty in initial velocity, launch angle, and drag coefficient.
- Calculates range, maximum altitude, and flight time.
- Measures range dispersion using standard deviation.
- Generates 90% trajectory uncertainty bounds.
- Evaluates parameter sensitivity using correlation analysis.
- Visualizes trajectory behavior, performance distributions, uncertainty, and sensitivity.
- Uses a fixed random seed for reproducible Monte Carlo results.

## Model Parameters

The nominal simulation uses:

- Initial velocity: **20 m/s**
- Launch angle: **45 degrees**
- Gravitational acceleration: **9.81 m/s²**
- Projectile mass: **1.0 kg**
- Drag coefficient: **0.47**
- Air density: **1.225 kg/m³**
- Cross-sectional area: **0.01 m²**
- Numerical integration time step: **0.01 s**

Monte Carlo uncertainty is modeled using normal distributions centered on the nominal conditions.

## Methods

The idealized model uses the standard equations of projectile motion under constant gravitational acceleration.

For the aerodynamic model, quadratic drag is calculated using:

**Fd = 1/2 rho Cd A v²**

The aerodynamic equations of motion are numerically integrated using a 0.01-second time step.

The Monte Carlo analysis generates 1,000 randomized launch conditions. The resulting trajectories are analyzed for range, maximum altitude, flight time, dispersion, and sensitivity to uncertain input parameters.

A fixed random seed is used so the Monte Carlo results can be reproduced.

## Results

The nominal no-drag trajectory produced:

- Maximum altitude: **10.19 m**
- Range: **39.60 m**
- Flight time: **2.90 s**

For 1,000 Monte Carlo simulations without aerodynamic drag, the model produced an average range of **40.03 m** with a standard deviation of **4.10 m**. Simulated ranges varied from **27.90 m to 55.95 m**.

The Monte Carlo model including aerodynamic drag produced:

- Average range: **37.22 m**
- Average maximum altitude: **9.73 m**
- Average flight time: **2.82 s**
- Range standard deviation: **3.31 m**
- Observed range across simulations: **27.74–47.60 m**

Aerodynamic drag reduced average range and maximum altitude compared with the idealized model.

### Sensitivity Analysis

For the aerodynamic Monte Carlo model, correlations between uncertain input parameters and range were:

- Initial velocity: **0.997**
- Launch angle: **-0.033**
- Drag coefficient: **-0.043**

Under the modeled uncertainty conditions, initial velocity was the dominant contributor to range variation. Small variations in launch angle around 45 degrees and drag coefficient had substantially weaker linear relationships with range.

These results apply to the parameter distributions and assumptions used in this model and should not be interpreted as showing that launch angle or aerodynamic drag are generally unimportant to projectile performance.

## Visualizations

The program generates plots including:

- Nominal projectile trajectory
- Monte Carlo range distribution
- Range sensitivity to initial velocity
- Range sensitivity to launch angle
- 90% trajectory uncertainty bounds
- Parameter sensitivity comparison

## Technologies

- Python
- NumPy
- Matplotlib
- Python `math`, `random`, and `statistics` modules

## Running the Project

Install the required third-party packages:

```bash
pip install numpy matplotlib
```

Then run:

```bash
python resumeproject1.py
```

The simulation prints performance statistics to the console and displays the analysis plots.

## Limitations

This is a simplified trajectory model intended for simulation and uncertainty-analysis practice. It assumes constant gravitational acceleration and atmospheric density and does not model factors such as wind, changing atmospheric conditions, lift, projectile rotation, or three-dimensional motion.
