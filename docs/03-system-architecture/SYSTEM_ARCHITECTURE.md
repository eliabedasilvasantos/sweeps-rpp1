# RPP-1A System Architecture (Proposed)

**Status:** conceptual architecture. The current implemented software example is a Python synthetic-data generator. No complete simulation model, physical electronics integration or AI validation pipeline is currently claimed.

## Development workflow

The RPP-1A development method connects three stages: computational simulation, physical prototyping and AI-based analysis. The diagram below is a target workflow, not a statement that all modules already exist.

```mermaid
flowchart TD
    A[Simulation algorithms and models] --> B[Simulation runs and outputs]
    B --> C[Versioned simulated datasets]
    D[Physical prototype and electronics] --> E[Embedded firmware and instrumentation]
    E --> F[Experimental data acquisition]
    F --> G[Versioned measured datasets]
    C --> H[Data checks and alignment]
    G --> H
    H --> I[Statistical comparison and error analysis]
    I --> J[Machine-learning / deep-learning evaluation]
    J --> K[Documented findings and model review]
    K -. model revision, when justified .-> A
```

Dashed feedback represents a possible research iteration. It does not imply autonomous control of physical hardware.

## Conceptual modules

| Module | Role | Current state |
|---|---|---|
| Simulation algorithms | Define and execute documented computational models | Proposed |
| Simulation runner | Manage parameters, scenarios and outputs | Proposed |
| Synthetic data generator | Create fictional sensor-like values for software practice | Implemented in Python |
| Physical prototype | Provide an experimental platform for controlled measurements | Proposed |
| Electronics and instrumentation | Read and record selected measurements | Candidate study only |
| RPP-1A firmware | Program the electronic subsystems and manage approved data acquisition | Planned; no complete firmware set present |
| Data storage | Keep simulated and measured records traceable | CSV synthetic example implemented; physical data workflow proposed |
| Data alignment | Match comparable variables, units and experiment conditions | Proposed |
| Statistical comparison | Establish transparent baseline metrics | Proposed |
| ML/DL analysis | Explore patterns and relationships in suitable datasets | Research stage; no model trained or validated |
| Reporting and visualization | Present parameters, data quality, comparisons and limitations | Proposed |

## Data provenance

Every record must identify whether it is simulated or experimentally measured. Minimum metadata should include:
- timestamp and timezone;
- source or generating process;
- data status (`SIMULATED` or a clearly defined measured status);
- field names and units;
- software/firmware version where applicable;
- experiment or run identifier when defined;
- relevant assumptions and limitations.

Do not combine synthetic and measured data without explicit labels and separate source records.

## Architecture principles

1. Keep simulation models separate from data-generation utilities and analysis tools.
2. Record model assumptions, input parameters and software versions for each run.
3. Preserve the raw source data; store processed data as a separate derived artifact.
4. Use simple, documented interfaces between software modules.
5. Treat physical hardware interfaces and power requirements as unselected until reviewed.
6. Keep analysis outputs reproducible and include limitations.
7. Do not infer physical performance from synthetic data or visualization.
8. Keep any AI agent or automated analysis workflow bounded, observable and subject to human review; it must not control physical vehicle behavior.

## Iteration and model improvement

A comparison may reveal differences between model outputs and measured data. Those differences should first be investigated through data quality, assumptions, units, timing, sensor limitations and experimental conditions. Model changes must be documented and evaluated on data not used to tune the model whenever practical. Deep learning is not automatically appropriate; it requires adequate representative data and a defensible evaluation design.
