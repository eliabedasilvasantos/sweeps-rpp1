# Simulation Plan

**Initial status:** a small synthetic-data generator is implemented. No physical model or flight simulation is included.

## Initial learning goals

- generate fictional sensor-like values;
- mark every record as simulated;
- attach a timestamp and source label;
- save records in CSV or JSON;
- inspect the file with a text editor or spreadsheet application;
- learn how missing values and read errors could be represented in a future exercise;
- create a basic local chart only when it adds learning value.

## What simulation can help with

A software-only exercise can check file formats, parsing, data labeling, basic program flow and some error-handling behavior. Synthetic datasets can help a beginner understand how records move through a program.

## What simulation cannot demonstrate

Synthetic values do not prove that a sensor is accurate, that hardware is electrically compatible, that wireless communication works, that a physical structure is safe, or that a real system will behave in the same way. A generated CSV is not a real telemetry log. A visual render is not a photograph of a built prototype.

## First example

Run `simulation/examples/generate_sensor_data.py`. It uses Python's standard library and writes a CSV file under `data/generated/` by default. See the main README for commands and `docs/09-testing/INITIAL_VERIFICATION.md` for the exact checks performed.

## Future exercises (not implemented)

- define a documented JSON record structure;
- simulate missing readings and parse errors as software test cases;
- inspect record counts and timestamps;
- compare two synthetic datasets;
- create a simple local visualization after the data workflow is understood.

All scenarios must remain clearly synthetic and limited to software/data learning. No propulsion, guidance or flight-control simulation is part of this plan.
