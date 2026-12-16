# RPP-1A Computational Simulation Plan

**Status:** initial synthetic-data generator implemented. The project's computational models and simulation algorithms remain under development. This document does not claim a validated physical model.

## Objective

Establish a reproducible software foundation for computational simulations related to the RPP-1A research scope. Each model must make its assumptions, inputs, outputs, units and limitations explicit.

## Planned development activities

- Define the purpose and boundaries of each simulation.
- Document mathematical assumptions and model inputs.
- Separate model logic from visualization and data-export code.
- Create repeatable software test cases.
- Record parameters, software versions and generated outputs.
- Label synthetic datasets and preserve their provenance.
- Prepare outputs for later comparison with compatible experimental measurements.

## Initial repository example

Run `simulation/examples/generate_sensor_data.py`. It creates fictional sensor-like values and writes them to CSV under `data/generated/`. This is a software exercise, not a physical simulation model or a measurement from hardware.

See the main README for run instructions and `docs/09-testing/INITIAL_VERIFICATION.md` for the checks performed.

## Simulation and experimental comparison

A future comparison should only use data with clearly defined variables, units, timestamps, conditions and sources. Statistical baselines and error analysis should be established before investigating more complex ML/DL methods.

## What simulation can and cannot establish

A computational model can help investigate documented assumptions and software behavior. It cannot independently prove that a physical prototype is accurate, safe or behaves identically to the model. Visualizations and generated datasets must not be presented as physical test evidence.

## Scope boundary

This plan covers computational modeling, software testing and analysis for controlled research. It does not define propulsion, guidance, flight-control or operational flight simulations.
