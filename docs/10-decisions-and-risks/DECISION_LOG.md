# RPP-1A Decisions, Open Questions and Risks

## Baseline decisions

| ID | Decision / observation | Status |
|---|---|---|
| D-001 | The repository project identity is RPP-1A — Rocket Project Prototype A | Confirmed |
| D-002 | The broader program contains three versions: RPP-1A, RPP-1B and RPP-1C | Confirmed |
| D-003 | This public repository is limited to RPP-1A | Confirmed |
| D-004 | RPP-1A source code, simulation logic, electronics firmware as developed and technical documentation are intended to be public here | Confirmed |
| D-005 | Internal code and logic for RPP-1B and RPP-1C are not included in this repository | Confirmed |
| D-006 | Begin with the existing Python synthetic-data example and standard-library dependencies | Implemented |
| D-007 | Clearly label synthetic data and distinguish it from experimental measurements | Confirmed |
| D-008 | Document only implementation and tests supported by repository evidence | Confirmed |

## Pending technical decisions

| ID | Question | Why it matters |
|---|---|---|
| P-001 | Which computational models and variables will be prioritized? | Defines the first simulation modules and validation criteria |
| P-002 | Which exact electronics components will be selected for RPP-1A? | Required before firmware interfaces and bench procedures can be finalized |
| P-003 | Which microcontroller board and firmware framework will be used? | Determines toolchain, drivers and code organization |
| P-004 | What is the approved physical prototype scope and which measurements are required? | Establishes the experimental data plan |
| P-005 | What data schema will align simulation outputs and measured records? | Essential for meaningful comparison |
| P-006 | Which statistical baselines and error metrics will be used before ML/DL? | Prevents unnecessary complexity and unsupported AI claims |
| P-007 | Will the available dataset justify machine-learning or deep-learning methods? | ML/DL suitability depends on data quantity, quality and representativeness |
| P-008 | Which public code license, if any, should be applied to RPP-1A? | Public visibility alone does not grant reuse rights |

## Risk register

| Risk | Why it matters | Initial treatment |
|---|---|---|
| Planned features mistaken for completed work | Misrepresents project maturity | Maintain status labels and verification records |
| Synthetic data mistaken for experimental measurements | Invalidates analysis and public claims | Keep source and `SIMULATED` labels explicit |
| Incompatible data compared | Produces misleading model conclusions | Align variables, units, conditions and time bases |
| Hardware selected before compatibility review | Could cause unsafe or unreliable bench work | Confirm exact parts and review official documentation before integration |
| AI applied before enough data exists | Can produce overfitted or meaningless results | Establish simple statistical baselines and dataset criteria first |
| Scope expands too quickly | Makes milestones difficult to verify | Develop one documented module at a time |
| RPP-1A and later versions become mixed | Risks disclosing material outside the public scope | Keep this repository strictly limited to RPP-1A |
| Public code reused without clear terms | Creates uncertainty about permissions | Select and add a suitable license before inviting reuse |

## Change control

When a decision changes, record its date, reason, evidence, affected files and verification needed. Do not silently replace historical facts or claim that a proposed choice has been approved.
