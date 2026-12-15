# Decisions, Open Questions and Risks

## Baseline decisions

| ID | Decision / observation | Status | Source |
|---|---|---|---|
| D-001 | Use the project name “RPP-1 — Rocket Prototype Project” in this repository | Confirmed for repository baseline | Current project brief |
| D-002 | Use “SWEEPS Aerospace Technologies” as the organization label | Confirmed for repository baseline | Current project brief |
| D-003 | Make the repository public and use `main` as the main branch | Confirmed configuration; repository creation still pending | Owner-approved updated direction |
| D-004 | Use English as the primary documentation language and provide a Portuguese getting-started guide | Confirmed configuration | Owner-approved repository setup |
| D-005 | Begin with Python synthetic data and standard-library dependencies | Implemented in initial example | Prepared code and verification record |
| D-006 | Retain earlier images as historical concept art, not validated technical drawings | Confirmed documentation treatment | Project library image references |

## Pending confirmations

| ID | Question | Why it matters | Current evidence |
|---|---|---|---|
| P-001 | Is the official expansion “Rocket Prototype Project”? | Earlier blueprint uses “Remote Payload Platform – v1.0” | Current brief says Rocket Prototype Project; blueprint differs |
| P-002 | Should the SWEEPS identity replace all prior Echelon Starlance marks in future artwork? | Keeps project ownership and documents consistent | Older images display Echelon Starlance |
| P-003 | Is the concept length 1.05 m or a range of 1.05–1.20 m? | Earlier visuals differ | Blueprint versus other visual references |
| P-004 | Is 65 mm still only a concept dimension? | Avoid treating drawing annotations as final dimensions | Visual references only |
| P-005 | Has any component been purchased? If so, which model and quantity? | Needed for a truthful inventory | No purchase evidence located |
| P-006 | Is ESP32-S3 selected or only a candidate? | Drives firmware/tooling research | Appears in concept art and current brief as a study platform |
| P-007 | Is an infrared thermal sensor part of the initial scope? | Avoids unnecessary cost and complexity | Current brief says “if confirmed” |
| P-008 | Does a virtual lab or dashboard already exist elsewhere? | Avoids duplicate work | Not located in available files |
| P-009 | Are there a full textual dossier or technical manual not yet added to the Library? | Could contain higher-confidence requirements | Not located in searched materials |

## Source conflicts and caveats

- Earlier concept images show an Echelon Starlance identity; the current brief specifies SWEEPS Aerospace Technologies.
- A blueprint uses “Remote Payload Platform – v1.0”; current instructions use “Rocket Prototype Project.”
- One drawing shows approximately 1.05 m length; other graphics show a range around 1.05–1.20 m. A diameter of 65 mm also appears in the concept graphics. Neither dimension is confirmed as final.
- Some artwork displays mass, payload, range, structural and component annotations. These figures are unverified visual annotations and are excluded from this repository's approved specifications.
- The available visual assets do not prove that any illustrated component was purchased, installed or tested.

## Risk register

| Risk | Why it matters | Initial treatment |
|---|---|---|
| Concept art mistaken for engineering documentation | Could create false confidence about dimensions or component status | Label assets as concept art and cite their source names |
| Simulated data mistaken for real measurements | Would invalidate analysis | Explicit `SIMULATED` status and source fields |
| Hardware selected before compatibility review | Could cause damage or unsafe bench conditions | Do not publish wiring or procurement instructions until exact parts are confirmed and reviewed |
| Scope grows too quickly | Difficult for a beginner to finish useful work | Prioritize Python, file formats and one experiment at a time |
| Historical names conflict | Confuses ownership and project identity | Preserve original artwork; use current approved identity in new documents |
