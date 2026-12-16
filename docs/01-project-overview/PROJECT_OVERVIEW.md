# RPP-1A — Project Overview

## Identity

- **Project:** RPP-1A — Rocket Project Prototype A
- **Program context:** RPP-1 program, with three versions: RPP-1A, RPP-1B and RPP-1C
- **Repository scope:** RPP-1A only
- **Repository policy:** public code, simulation logic, RPP-1A electronics firmware source as developed, and technical documentation
- **Stage:** research and development; implementation status is tracked per module
- **Documentation:** English primary README and Portuguese guide

## Purpose

RPP-1A is the first development version of an experimental engineering program. It focuses on developing a computational simulation foundation, creating a physical experimental prototype with its electronics, and investigating AI-based comparison of computational results against physical measurements.

The RPP-1A repository is the public workspace for the code and development logic of this version. It is not the repository for the internal code or logic of RPP-1B or RPP-1C.

## Development stages

### 1. Computational simulation

Develop algorithms and computational models, document their assumptions and inputs, create reproducible scenarios, and produce traceable outputs.

### 2. Physical prototyping and electronics

Develop the experimental hardware and its electronics. The repository is intended to contain the software and firmware used to program all electronic subsystems of RPP-1A, along with acquisition, storage and diagnostic code as these elements are implemented.

### 3. AI-based analysis and comparison

Compare simulated outputs with measured data from controlled physical experiments. Begin with data quality checks and transparent statistical methods; evaluate machine learning and deep learning when sufficient representative data is available.

## Program versions and repository boundary

| Version | General role | Included here? |
|---|---|---|
| RPP-1A | Initial technology demonstrator and software/electronics research foundation | Yes — this repository |
| RPP-1B | Subsequent experimental research version | No — internal code and logic are not public here |
| RPP-1C | Later advanced research version | No — internal code and logic are not public here |

This document intentionally does not specify the technical architecture or implementation of RPP-1B or RPP-1C.

## Current software baseline

The current implementation consists of a Python synthetic sensor-like data generator, a sample CSV file, and basic automated tests. These elements provide a starting point for data-handling exercises; they are not a complete computational model of a physical system.

No physical prototype, complete electronic subsystem, RPP-1A firmware integration, experimental measurement campaign, trained AI model or simulation-to-experiment validation has been confirmed as completed in this repository.

## Virtual and physical work

**Computational work:** simulation algorithms, software modules, generated datasets, data schemas, reproducible analysis, documentation and tests.

**Physical experimental work:** future component-level bench validation, electronics, firmware, instrumentation and measurement acquisition. Exact components, interfaces, electrical requirements and test procedures must be reviewed and confirmed before implementation.

## Evidence and status

Use the status register in `../02-requirements/SCOPE_AND_STATUS.md`. A conceptual diagram is not an implemented system. Synthetic data is not a physical measurement. A model comparison is not a validation result unless datasets, methodology, metrics and limitations are documented.

## Scope boundaries

This repository supports software engineering, computational modeling, experimental instrumentation, data acquisition and analysis for controlled research. It does not provide propulsion, energetic-material, weaponization, guidance, flight-control or operational launch/flight instructions. No flight-ready or operational capability is claimed.
