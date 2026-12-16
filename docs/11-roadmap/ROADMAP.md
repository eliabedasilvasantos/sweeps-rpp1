# RPP-1A Development Roadmap

No calendar dates are assigned. The stages below describe a planned sequence, not delivery commitments. Update status only when evidence supports the change.

## Stage 1 — Computational simulation

- **Objective:** establish and develop the RPP-1A simulation software foundation.
- **Planned deliverables:** model specifications, documented assumptions, simulation algorithms, repeatable scenarios, synthetic datasets and software tests.
- **Prerequisites:** defined research questions, variable definitions and units.
- **Completion evidence:** documented models, reproducible outputs, test records and explicit limitations.
- **Current baseline:** a basic synthetic sensor-like data generator exists; it is not a validated physical model.

## Stage 2 — Physical prototyping and electronics

- **Objective:** develop the experimental physical prototype and its electronics/software infrastructure within the approved RPP-1A scope.
- **Planned deliverables:** reviewed electronics register, system documentation, firmware source for electronic subsystems, data-acquisition software and controlled bench records.
- **Prerequisites:** confirmed components, official datasheets, verified compatibility and reviewed bench procedures.
- **Completion evidence:** exact hardware identification, versioned firmware, documented build environment, repeatable bench tests and traceable measurement records.
- **Current baseline:** no completed physical prototype, complete electronics integration or physical measurement campaign is confirmed.

## Stage 3 — AI-based analysis and comparison

- **Objective:** compare simulation outputs with suitable measurements and investigate whether ML/DL adds value.
- **Planned deliverables:** data-alignment process, quality checks, statistical baselines, comparison metrics and, if justified, evaluated ML/DL experiments.
- **Prerequisites:** compatible and traceable simulated and measured datasets, documented conditions and adequate data quality.
- **Completion evidence:** reproducible evaluation, suitable holdout data where practical, recorded metrics, limitations and review of conclusions.
- **Current baseline:** no trained or validated RPP-1A AI model and no simulation-to-experiment validation result is claimed.

## Cross-stage engineering practices

- Keep source code under version control.
- Document assumptions, inputs, outputs and limitations.
- Label synthetic and measured records distinctly.
- Preserve raw data and document transformations.
- Add tests alongside implementation.
- Record decisions and changes.
- Keep all public files within the RPP-1A repository scope.
