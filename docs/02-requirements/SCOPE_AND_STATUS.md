# RPP-1A Scope and Status Register

## Status vocabulary

- **Confirmed:** explicitly established project direction or repository decision.
- **Proposed:** a planned feature that still needs implementation or review.
- **Under study:** a topic being researched without a final decision.
- **Implemented:** code or documentation that exists in the repository.
- **Verified:** a specific check has been executed and its result recorded.
- **Pending confirmation:** information or a decision is incomplete.

## Project and repository status

| Item | Status | Evidence / note |
|---|---|---|
| RPP-1 program has three versions: RPP-1A, RPP-1B and RPP-1C | Confirmed | Current project definition |
| This public repository is exclusively for RPP-1A | Confirmed | Repository scope decision |
| RPP-1A code, simulation logic and technical documentation are intended to be public | Confirmed | Current repository direction |
| RPP-1A electronics programming code and firmware are intended to be included as developed | Confirmed | Current repository direction; firmware not yet present |
| RPP-1B and RPP-1C internal code and logic are not included here | Confirmed | Version separation decision |
| Public GitHub repository exists | Implemented | Current repository is public |
| Python synthetic sensor-like data generator | Implemented | `simulation/examples/generate_sensor_data.py` |
| Sample CSV with `SIMULATED` labels | Implemented | `data/examples/simulated_sensor_readings.csv` |
| Basic automated tests for the generator | Verified | See `../09-testing/INITIAL_VERIFICATION.md` |
| RPP-1A simulation algorithms/models | Proposed | Planned development stage 1 |
| Physical experimental prototype | Proposed | Planned development stage 2 |
| Complete RPP-1A electronics/firmware | Proposed | Planned development stage 2; no full firmware set confirmed |
| Experimental physical measurements | Pending | No physical measurement dataset confirmed |
| AI/ML/DL comparison of simulated and measured results | Proposed | Planned development stage 3; no trained/validated model confirmed |

## Development scope

| Area | Current state | Next evidence needed |
|---|---|---|
| Simulation software | Initial synthetic-data example implemented; physical/computational models not yet documented as validated | Model specification, assumptions, test cases and reproducible outputs |
| Electronics and embedded software | Study notes and candidate component register exist | Confirmed components, reviewed interfaces and verified bench firmware |
| Physical prototype | Not confirmed as built or tested | Approved design records and controlled experiment documentation |
| Data acquisition | Synthetic CSV example implemented | Verified device data path and explicit measurement provenance |
| AI-based analysis | Research plan | Suitable paired datasets, baselines, evaluation metrics and documented limitations |
| Computer vision | Study area only | Defined task, lawful/licensed sample data and evaluation plan |

## Hardware candidates and open decisions

The hardware register in `../04-hardware/HARDWARE_REGISTER.md` is a research document, not a purchase list or approved bill of materials. Candidate categories and their compatibility remain subject to confirmation. No purchase, assembly or physical test should be inferred from a candidate entry.

## Data and validation principles

- Synthetic records must remain labeled `SIMULATED`.
- Physical measurements must identify the actual source and experimental conditions.
- Simulated and measured datasets must not be mixed without explicit provenance.
- Compare only variables with compatible definitions and units.
- Record missing data, uncertainty, sensor limitations and processing steps.
- Do not claim model accuracy, physical performance or validation without reproducible evidence.

## Scope boundaries

The RPP-1A repository covers software, computational simulation, electronics firmware for controlled bench experiments, instrumentation, data processing and research analysis. It excludes propulsion, energetic materials, weaponization, guidance, flight-control implementation and operational flight procedures.
