<div align="center">
  <h1>RPP-1</h1>
  <h3>ROCKET PROTOTYPE PROJECT</h3>
  <p><strong>SWEEPS Aerospace Technologies</strong></p>
  <p><em>Explore. Simulate. Measure. Learn.</em></p>
  <p>
    <img alt="Project stage" src="https://img.shields.io/badge/STAGE-Concept%20%26%20Research-245b8f?style=for-the-badge" />
    <img alt="Focus" src="https://img.shields.io/badge/FOCUS-Experimental%20Learning-387a65?style=for-the-badge" />
    <img alt="Primary language" src="https://img.shields.io/badge/PYTHON-First%20Examples-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  </p>
  <p>
    <a href="README.pt-BR.md">Leia em português</a>
    &nbsp;•&nbsp;
    <a href="#getting-started">Getting started</a>
    &nbsp;•&nbsp;
    <a href="#documentation-map">Documentation</a>
  </p>
</div>

---

> **A learning and research workspace — not an operational vehicle.**
>
> RPP-1 is a concept-stage experimental technology project. This repository organizes learning material, software examples, synthetic data, research notes and controlled bench-study records. Illustrations and simulations are not evidence of a built prototype, a real flight, or validated aerospace technology.

## The project at a glance

The **RPP-1 — Rocket Prototype Project** is an experimental laboratory initiative organized by **SWEEPS Aerospace Technologies**. A rocket-shaped concept provides a reference context for studying how software, embedded computing, sensors, data collection and image analysis can be explored as separate, documented learning activities.

The immediate goal is deliberately modest: establish good engineering habits, learn the software fundamentals, generate clearly labeled synthetic data, and build a reliable record of what is known, proposed, tested or still uncertain.

<table>
  <tr>
    <td width="50%" valign="top">
      <strong>🔬 What we are exploring</strong><br />
      Simulation, sensor-data handling, embedded systems, telemetry concepts, computer vision and experiment documentation.
    </td>
    <td width="50%" valign="top">
      <strong>🧭 How we work</strong><br />
      Start small, keep experiments controlled, record evidence, and separate ideas from verified results.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <strong>💻 First implementation</strong><br />
      A Python program that generates fictional sensor-like readings and saves them to a local CSV file.
    </td>
    <td width="50%" valign="top">
      <strong>📚 Learning-first approach</strong><br />
      Beginner-friendly examples and documentation, with no hardware purchase required to get started.
    </td>
  </tr>
</table>

## Project status

The status labels below are used throughout the documentation so that plans are never mistaken for completed engineering work.

| Label | Meaning |
|---|---|
| <img alt="Confirmed" src="https://img.shields.io/badge/CONFIRMED-2e7d5b?style=flat-square" /> | Explicitly established project information or a decision from the project owner. |
| <img alt="Proposed" src="https://img.shields.io/badge/PROPOSED-356c9a?style=flat-square" /> | An idea or architecture option that still needs evaluation. |
| <img alt="Under study" src="https://img.shields.io/badge/UNDER%20STUDY-9a762b?style=flat-square" /> | A topic being researched; no final selection has been made. |
| <img alt="Implemented" src="https://img.shields.io/badge/IMPLEMENTED-387a65?style=flat-square" /> | Code or a resource that exists and has been checked. |
| <img alt="Pending" src="https://img.shields.io/badge/PENDING%20CONFIRMATION-8b5b72?style=flat-square" /> | Information is incomplete, conflicting or not yet validated. |

### Current baseline

- **Confirmed:** RPP-1 is a concept-stage research and learning project organized by SWEEPS Aerospace Technologies.
- **Implemented:** the Python synthetic sensor-data generator, a sample CSV file and basic automated tests are present in this repository.
- **Proposed / under study:** embedded computing, sensor categories, local data storage, telemetry options and image-processing experiments.
- **Pending confirmation:** physical component inventory, final concept dimensions, specific hardware selections, any physical bench setup, and the availability of a virtual laboratory.

No physical hardware purchase, physical sensor test, flight test, operational capability or transfer of technology to another product is claimed here.

## Research areas

| Area | Learning questions |
|---|---|
| **Computational simulation** | How can we create controlled scenarios and synthetic data for software exercises? |
| **Embedded systems** | How do microcontrollers, firmware and peripherals fit into a measurement system? |
| **Sensors and instrumentation** | What information can sensor categories provide, and how should readings be recorded? |
| **Telemetry and data** | How can data be timestamped, stored, transferred and checked for quality? |
| **Computer vision** | How can local images be organized, processed and analyzed responsibly? |
| **Experiment interfaces** | How can results and observations be made easy to review? |
| **Technical documentation** | How can decisions, uncertainties, test plans and observations remain traceable? |

## A proposed data workflow

The diagram is a **conceptual learning architecture**. Only the synthetic-data example currently exists; the other modules are study areas, not integrated features.

```mermaid
flowchart LR
    A[Simulated data<br/>implemented example] --> B[Collection and formatting<br/>learning area]
    B --> C[Local CSV / JSON records<br/>basic example]
    C --> D[Computer-based review<br/>planned]
    E[Physical sensors<br/>proposed] -. future study .-> B
    F[Telemetry link<br/>under study] -. future study .-> D
    G[Local images<br/>future exercises] --> H[Image-processing study<br/>planned]
    H --> D
```

A possible future data path is:

**Data source → collection software → local record or communication layer → computer → visualization and analysis.**

This is an architectural hypothesis for learning and must be revised as real requirements and evidence become available.

## Repository map

```text
sweeps-rpp1/
├── README.md                         # Project introduction (English)
├── README.pt-BR.md                   # Beginner getting-started guide (Portuguese)
├── docs/
│   ├── 01-project-overview/           # Purpose, context and glossary
│   ├── 02-requirements/               # Scope and status register
│   ├── 03-system-architecture/        # Conceptual data architecture
│   ├── 04-hardware/                   # Hardware study and component register
│   ├── 05-embedded-software/          # Firmware learning path
│   ├── 06-simulation/                 # Simulation plan
│   ├── 07-telemetry-and-data/         # Data formats and telemetry concepts
│   ├── 08-computer-vision/            # Local-image learning plan
│   ├── 09-testing/                    # Verification notes
│   ├── 10-decisions-and-risks/        # Open decisions and risk notes
│   └── 11-roadmap/                    # Learning and development phases
├── simulation/
│   └── examples/                      # Small runnable simulation examples
├── embedded/                          # Embedded-systems study area
├── computer-vision/                   # Image-processing study area
├── telemetry/                         # Data-transfer study area
├── data/
│   ├── examples/                      # Tracked, clearly labeled sample data
│   └── generated/                     # Local generated files (ignored by Git)
├── experiments/
│   └── templates/                     # Reusable experiment records
├── assets/
│   └── concept-art/                   # Historical concept references only
└── tests/                             # Basic automated tests
```

Directories that do not yet contain an implementation include a short note describing their intended purpose. Generated local data is excluded from version control by `.gitignore`.

## Getting started

### 1. Requirements

- Python **3.10 or later**.
- Git (optional, if you want to clone and manage your own copy).
- No physical hardware, paid service or third-party Python package is required for the first example.

### 2. Get the project

Clone the repository:

```bash
git clone https://github.com/eliabedasilvasantos/sweeps-rpp1.git
cd sweeps-rpp1
```

Or use **Code → Download ZIP** on GitHub and extract the files.

### 3. Run the synthetic sensor-data example

From the repository root:

```bash
python simulation/examples/generate_sensor_data.py
```

The program writes a CSV file to:

```text
data/generated/sensor_readings.csv
```

To choose the number of records and make the random values repeatable:

```bash
python simulation/examples/generate_sensor_data.py --count 5 --seed 42
```

To choose a different output path:

```bash
python simulation/examples/generate_sensor_data.py --count 5 --interval 2 --output data/generated/my_readings.csv
```

The `--interval` option changes the timestamps between records; the script does not wait between samples. Relative output paths are resolved from the repository root.

### 4. Run the tests

The test suite uses Python's built-in `unittest` module:

```bash
python -m unittest discover -s tests -v
```

### Example data fields

| Field | Description |
|---|---|
| `timestamp_utc` | Synthetic sample timestamp in UTC. |
| `source` | Origin label: `synthetic_generator`. |
| `data_status` | Always `SIMULATED` for this example. |
| `temperature_c` | Fictional temperature-like value. |
| `humidity_percent` | Fictional humidity-like value. |
| `pressure_hpa` | Fictional pressure-like value. |

> **Data integrity:** these values are randomly generated for programming practice. They are not physical measurements, calibration values, environmental records or evidence of real-world performance.

## Documentation guide

| Start here | What you will find |
|---|---|
| [Project overview](docs/01-project-overview/PROJECT_OVERVIEW.md) | Project purpose, scope, learning environments and boundaries. |
| [Glossary](docs/01-project-overview/GLOSSARY.md) | Beginner-friendly explanations of technical terms. |
| [Scope and status](docs/02-requirements/SCOPE_AND_STATUS.md) | Confirmed, proposed, under-study and pending items. |
| [System architecture](docs/03-system-architecture/SYSTEM_ARCHITECTURE.md) | Conceptual modules and data flow. |
| [Hardware register](docs/04-hardware/HARDWARE_REGISTER.md) | Candidate component categories and open questions. |
| [Firmware study](docs/05-embedded-software/FIRMWARE_STUDY.md) | An introductory path for embedded software. |
| [Simulation plan](docs/06-simulation/SIMULATION_PLAN.md) | What simulations can and cannot demonstrate. |
| [Telemetry and data](docs/07-telemetry-and-data/DATA_FORMAT.md) | Data structure, timestamps and simulated-vs-real labeling. |
| [Computer vision plan](docs/08-computer-vision/VISION_PLAN.md) | Introductory local-image experiments. |
| [Initial verification](docs/09-testing/INITIAL_VERIFICATION.md) | Checks actually performed on the first example. |
| [Decision log](docs/10-decisions-and-risks/DECISION_LOG.md) | Unresolved decisions and traceability notes. |
| [Roadmap](docs/11-roadmap/ROADMAP.md) | Suggested phases, prerequisites and completion criteria. |
| [Experiment templates](experiments/templates/) | Reusable records for plans, bench tests and observations. |

## Roadmap

The roadmap is learning-oriented. It does not assign delivery dates or imply that a later phase has started.

1. **Organize and learn** — understand the repository, Python basics, files and version control.
2. **Build the virtual baseline** — generate synthetic data, record it and learn to inspect it.
3. **Study a bench setup** — research individual components and their documentation before any purchase or connection.
4. **Explore data integration** — study sensor reading formats, timestamps, storage and communication concepts.
5. **Explore computer vision** — use local sample images for introductory processing exercises.
6. **Review the evidence** — document what worked, limitations, open questions and sensible next steps.

See the [detailed roadmap](docs/11-roadmap/ROADMAP.md) for prerequisites and completion criteria.

## Engineering principles

- **Evidence before claims.** A concept drawing is not a validated engineering drawing; a simulation is not a physical test.
- **Label data honestly.** Synthetic readings must remain clearly marked as `SIMULATED`.
- **Keep decisions traceable.** Record the reason, evidence and status of important changes.
- **Start with small experiments.** Prefer simple, reproducible exercises over unnecessary tooling.
- **Separate learning modules.** Simulation, embedded systems, telemetry and image processing can be studied independently.
- **Protect project information.** Never commit passwords, tokens, API keys, private personal data or other secrets.

## Scope and safety boundaries

This repository is limited to research organization, beginner programming, synthetic sensor-like data, general sensor studies, non-flight software exercises, local image-processing learning and controlled bench-study documentation.

It intentionally does not provide propulsion, energetic-material, weaponization, rocket-guidance, flight-control or operational launch/flight instructions. It does not claim an operational rocket, a flight-ready system or validated aerospace capability. Physical component selection and any future bench activity require independent review of electrical compatibility, power, interfaces and appropriate safety controls.

## Concept-art references

Five historical source images were reviewed and cataloged in [`assets/concept-art/`](assets/concept-art/). Their binary files are not included in the current Git tree because the available upload integration accepts text files only; the local project archive contains the original images. Some source artwork contains earlier branding, naming and unverified annotations such as dimensions or component examples. These references must not be treated as approved specifications, construction drawings, proof of hardware or test evidence. See the [asset register](assets/concept-art/README.md).

---

<div align="center">
  <strong>SWEEPS Aerospace Technologies</strong><br />
  <sub>RPP-1 · Experimental research, engineering practice and learning</sub><br />
  <sub>Built around curiosity. Documented around evidence.</sub>
</div>
