# Simulation and experimental engineering

Use self-authored offline simulations, authorized educational environments, recorded measurements or documented test interfaces. Choose the simplest environment that represents the intended benign experiment. Examples: a bouncing ball, animated UI, camera shake in a prerecorded clip, a virtual spring-mass visualization, or a simulated conveyor. Use simulation for observation and measurement of general non-weapon behavior; do not adapt it to weapon stabilization, targeting or recoil correction, or to automated inputs in third-party protected games.

## Experiment design
Define a hypothesis, input sequence, units, initial conditions, time step, baseline and acceptance criterion. Keep random seeds and configuration reproducible. Record state versus time and distinguish measurement from inference. Compare repeated runs and note sampling artifacts and uncertainty. Use passive offline plots or a simulator's built-in debug UI to inspect behavior. For benign hardware-in-the-loop work, use a standalone test fixture with bounded nonhazardous inputs/outputs and explicit supervision. Do not use simulation as a reason to disregard the real deployment objective.

## Games and app compatibility
Use owned local test builds for game state, physics and input diagnostics. Supported modding or testing interfaces may be used within their actual scope. For Android emulator QA, configure documented virtual device profiles, screen sizes, OS versions and input types. Record profile and observed app behavior; do not spoof device identity to bypass integrity checks or restrictions.
