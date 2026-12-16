# RPP-1A — Rocket Project Prototype A

<p align="center">
  <strong>Software · Simulation · Embedded Systems · AI-based Analysis</strong><br />
  <em>Model. Build. Measure. Compare.</em>
</p>

<p align="center">
  <img alt="Project stage" src="https://img.shields.io/badge/STAGE-Research%20%26%20Development-245b8f?style=for-the-badge" />
  <img alt="Repository scope" src="https://img.shields.io/badge/SCOPE-RPP--1A%20Only-387a65?style=for-the-badge" />
  <img alt="Primary language" src="https://img.shields.io/badge/PYTHON-Initial%20Examples-3776AB?style=for-the-badge&logo=python&logoColor=white" />
</p>

<p align="center">
  <a href="README.pt-BR.md">Leia em português</a>
  &nbsp;•&nbsp;
  <a href="#development-method">Development method</a>
  &nbsp;•&nbsp;
  <a href="#repository-map">Repository map</a>
  &nbsp;•&nbsp;
  <a href="#getting-started">Getting started</a>
</p>

---

> **This repository is exclusively for RPP-1A.** It contains the public software, simulation logic, electronics firmware source as it is developed, and technical documentation for this version. It does not contain the internal code or logic of RPP-1B or RPP-1C.

## Project overview

**RPP-1A (Rocket Project Prototype A)** is the first development version of the RPP-1 program. It is an experimental engineering effort focused on the relationship between computational simulation, physical prototyping, electronics, embedded software, data acquisition and AI-based analysis.

The central research idea is to develop computational models, build an experimental physical prototype with its electronic systems, and then investigate how measured data can be compared with simulation outputs. Machine learning and deep learning may support the analysis when the amount and quality of experimental data make them appropriate.

The project is organized into three versions:

| Version | Role | Repository policy |
|---|---|---|
| **RPP-1A** | Initial technology demonstrator and experimental software/electronics foundation | Public code, simulation logic and documentation are maintained here |
| **RPP-1B** | Subsequent experimental research version | Internal code and logic are not part of this public repository |
| **RPP-1C** | Later advanced research version | Internal code and logic are not part of this public repository |

This repository covers **RPP-1A only**. References to later versions provide program context; they do not disclose their designs or implementation.

## Development method

RPP-1A is planned around three connected stages.

### 01 — Computational simulation

Develop algorithms and mathematical/computational models for controlled simulation scenarios.

Planned work:
- Establish the software structure for simulation modules.
- Define model assumptions, inputs, outputs and units.
- Implement and document simulation algorithms.
- Generate traceable datasets for analysis.
- Record software versions, parameters and limitations.

### 02 — Physical prototyping and electronics

Develop the experimental physical prototype and the electronic/software infrastructure associated with RPP-1A.

Planned work:
- Develop the electronics architecture and instrumentation.
- Program the electronic subsystems and selected microcontrollers.
- Write and document the RPP-1A firmware.
- Implement sensor-data acquisition, timestamps, storage and diagnostic records.
- Integrate hardware and software only after component compatibility and bench procedures have been reviewed.

The repository is intended to include the source code used to program **all RPP-1A electronics** as that firmware is developed and validated. At present, the repository does not claim that the electronics or physical prototype are complete.

### 03 — AI-based analysis and comparison

Investigate methods for comparing computational outputs with measurements collected during physical experiments.

Planned work:
- Preserve the provenance of simulated and measured datasets.
- Align comparable variables, units, timestamps and test conditions.
- Establish basic statistical comparisons and error metrics.
- Evaluate machine-learning and deep-learning methods when supported by sufficient, representative data.
- Document model assumptions, evaluation methodology and limitations.

AI is an analysis tool in this stage, not a substitute for experimental evidence. No trained or validated RPP-1A deep-learning model is claimed at this time.

## Current repository status

The repository is an active development workspace. Status labels are used to separate implemented work from plans.

| Status | Meaning |
|---|---|
| **Confirmed** | An approved project direction or repository decision |
| **Proposed** | A planned feature or approach that still needs implementation or review |
| **Under study** | A topic being researched; no final technical selection has been made |
| **Implemented** | Code or documentation currently present in the repository |
| **Verified** | A specific check has been run and its result recorded |
| **Pending confirmation** | Information or a decision is still missing |

### Implemented and verified

- A Python example that generates fictional sensor-like readings.
- CSV output with explicit `SIMULATED` and `synthetic_generator` labels.
- A sample synthetic CSV dataset.
- Basic automated tests for the data generator.

### Planned or under study

- The RPP-1A computational simulation algorithms and models.
- The physical prototype and its approved electronics architecture.
- Firmware and software for all RPP-1A electronic subsystems.
- Instrumentation and experimental data acquisition.
- A data pipeline for traceable comparison of simulated and measured records.
- Machine-learning and deep-learning analysis after suitable experimental datasets exist.

The current Python generator is a software/data exercise. Its fictional values are not physical measurements and do not represent a validated physical model.

## Repository map

```text
rpp-1a/
├── README.md
├── README.pt-BR.md
├── docs/
│   ├── 01-project-overview/
│   ├── 02-requirements/
│   ├── 03-system-architecture/
│   ├── 04-hardware/
│   ├── 05-embedded-software/
│   ├── 06-simulation/
│   ├── 07-telemetry-and-data/
│   ├── 08-computer-vision/
│   ├── 09-testing/
│   ├── 10-decisions-and-risks/
│   ├── 11-roadmap/
│   └── 12-ai-analysis/
├── simulation/
│   └── examples/
├── embedded/
├── telemetry/
├── computer-vision/
├── data/
│   ├── examples/
│   └── generated/
├── experiments/
│   └── templates/
├── assets/
└── tests/
```

Directories reserved for future work are not evidence that a feature has already been implemented.

## Getting started

### Requirements

- Python 3.10 or later.
- Git (optional, for cloning and version control).
- No physical hardware or third-party Python package is required for the initial example.

### Clone the repository

The repository URL currently in use is:

```bash
git clone https://github.com/eliabedasilvasantos/sweeps-rpp1.git
cd sweeps-rpp1
```

### Run the synthetic-data example

```bash
python simulation/examples/generate_sensor_data.py
```

By default, the program creates:

```text
data/generated/sensor_readings.csv
```

Generate five repeatable records:

```bash
python simulation/examples/generate_sensor_data.py --count 5 --seed 42
```

Choose a different output path:

```bash
python simulation/examples/generate_sensor_data.py --count 5 --interval 2 --output data/generated/my_readings.csv
```

The interval changes the timestamps between generated records; the script does not wait between samples.

### Run the tests

```bash
python -m unittest discover -s tests -v
```

### Synthetic data fields

| Field | Meaning |
|---|---|
| `timestamp_utc` | Synthetic sample timestamp in UTC |
| `source` | Data origin; currently `synthetic_generator` |
| `data_status` | Origin classification; currently `SIMULATED` |
| `temperature_c` | Fictional temperature-like value |
| `humidity_percent` | Fictional humidity-like value |
| `pressure_hpa` | Fictional pressure-like value |

These values are generated for software exercises. They are not readings from physical sensors, calibration data or experimental results.

## Documentation

| Document | Purpose |
|---|---|
| [Project overview](docs/01-project-overview/PROJECT_OVERVIEW.md) | RPP-1A purpose, boundaries and version policy |
| [Glossary](docs/01-project-overview/GLOSSARY.md) | Technical terms |
| [Scope and status](docs/02-requirements/SCOPE_AND_STATUS.md) | Confirmed, proposed and implemented items |
| [System architecture](docs/03-system-architecture/SYSTEM_ARCHITECTURE.md) | Conceptual software and data architecture |
| [Hardware register](docs/04-hardware/HARDWARE_REGISTER.md) | Candidate component categories and open questions |
| [Firmware study](docs/05-embedded-software/FIRMWARE_STUDY.md) | Embedded software and electronics firmware plan |
| [Simulation plan](docs/06-simulation/SIMULATION_PLAN.md) | Computational simulation development |
| [Data format](docs/07-telemetry-and-data/DATA_FORMAT.md) | Provenance, timestamps and simulated/measured data |
| [Computer vision plan](docs/08-computer-vision/VISION_PLAN.md) | Offline image-processing study |
| [Initial verification](docs/09-testing/INITIAL_VERIFICATION.md) | Checks actually performed |
| [Decision log](docs/10-decisions-and-risks/DECISION_LOG.md) | Decisions, pending items and risks |
| [Roadmap](docs/11-roadmap/ROADMAP.md) | Development sequence and completion criteria |
| [AI analysis plan](docs/12-ai-analysis/AI_ANALYSIS_PLAN.md) | Comparison of simulation and experimental data |

## Engineering principles

- **Evidence before claims:** a plan, diagram or simulation is not a physical test.
- **Traceable data:** every dataset must identify its source, status, units and relevant conditions.
- **Reproducibility:** record software versions, parameters, assumptions and outputs.
- **Incremental implementation:** build and verify one module at a time.
- **Separation of versions:** this repository contains RPP-1A public materials only.
- **Security:** never commit passwords, API keys, tokens, private personal information or other secrets.

## Scope and safety boundaries

This repository covers software development, computational simulation, general instrumentation and data handling, electronics firmware for controlled bench experiments, and analysis of experimental datasets.

It does not provide propulsion, energetic-material, weaponization, guidance, flight-control or operational launch/flight instructions. No operational vehicle, flight-ready system or validated aerospace capability is claimed.

## Public availability and reuse

The RPP-1A repository is publicly accessible and is intended to document the RPP-1A code and development logic. A formal reuse license must be selected and added before third parties assume that the code may be redistributed or incorporated into other projects. Public visibility alone does not grant those permissions.

---

<p align="center">
  <strong>RPP-1A — Rocket Project Prototype A</strong><br />
  <em>Model. Build. Measure. Compare.</em>
</p>
