# System Architecture (Proposed)

**Status:** architecture study; only the software-only synthetic data generator is implemented.

## Conceptual data path

```mermaid
flowchart TD
    A[Simulated readings - implemented] --> B[Data collection and formatting]
    B --> C[CSV or JSON record]
    C --> D[Computer-based review and analysis]

    E[Physical sensors - future study] -. proposed .-> F[Embedded collection - future study]
    F -. proposed .-> G[Local storage or optional communication]
    G -. proposed .-> D

    H[Local image files] -. future exercise .-> I[Image-processing experiment]
    I -. future .-> D
```

Dashed links represent planned or hypothetical modules. They are not evidence of a physical connection or completed integration.

## Module descriptions

| Module | Role | Current state |
|---|---|---|
| Synthetic data source | Creates fictional sample readings | Implemented in Python |
| Data formatting | Gives each sample a timestamp, source and status label | Implemented for CSV output |
| Physical sensor collection | Would read selected bench sensors | Proposed; no hardware confirmed |
| Embedded processing | Would run collection firmware on a microcontroller | Proposed; no firmware available |
| Local storage on device | Possible future storage option | Proposed; component/interface pending |
| Telemetry link | Possible future transfer of records | Under study; no radio selected |
| Computer-side analysis | Inspecting records with local tools | Basic CSV output exists; no dashboard implemented |
| Image processing | Learning from local image files | Planned; no RPP-1 vision system implemented |

## Data provenance

Every record should identify its source and whether it is simulated or physical. Synthetic data must never be mixed with physical readings without explicit labels and separate records. A future physical workflow must document the device, test conditions, calibration or reference method where applicable, and limitations.

## Design principles for this stage

1. Start with software-only data before connecting any hardware.
2. Keep interfaces simple and documented.
3. Make the origin of each record explicit.
4. Prefer local files and standard formats for early exercises.
5. Treat all hardware interfaces and power arrangements as unselected until reviewed.
6. Do not infer physical performance from simulated output or concept artwork.
