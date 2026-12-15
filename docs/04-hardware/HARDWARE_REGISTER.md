# Hardware Register — Research Only

**No physical parts are confirmed as purchased, assembled or tested.** The entries below are study candidates based on the current project brief and earlier visual references. They do not constitute a bill of materials ready for procurement or assembly.

## Initial candidate register

| Component category | Qty. | Function / data | Status | Model / supplier | Cost |
|---|---:|---|---|---|---|
| ESP32-S3 development board | TBD | Microcontroller platform for embedded learning and data collection exercises | Proposed | Not selected | To estimate |
| IMU | TBD | Inertial measurements such as acceleration and angular rate, depending on device | Proposed | Not selected | To estimate |
| Barometer | TBD | Atmospheric-pressure readings | Proposed | Not selected | To estimate |
| GNSS receiver | TBD | Satellite-derived position/time data, subject to device and reception conditions | Proposed | Not selected | To estimate |
| Temperature sensor | TBD | Temperature readings | Proposed | Not selected | To estimate |
| Infrared thermal sensor | TBD | Non-contact thermal measurements, if confirmed in scope | Pending confirmation | Not selected | To estimate |
| microSD storage module / interface | TBD | Removable local storage, if required by the chosen board | Proposed | Not selected | To estimate |
| LoRa radio module | TBD | Possible low-data-rate wireless communication study | Under study | Not selected | To estimate |
| Camera | TBD | Image capture for local computer-vision exercises | Proposed | Not selected | To estimate |
| Power and protection components | TBD | Provide suitable, reviewed electrical power and protection for bench work | Pending design | Not selected | To estimate |
| External computer | 1 available? | Development, logging review and image-processing host | Proposed / availability pending | User inventory not confirmed | To estimate |

No specific model, vendor, quantity, price, runtime, range or electrical rating is approved by this table. “To estimate” means that no sourced estimate has been entered.

## Component study cards

### ESP32-S3 development board

- **Function:** beginner embedded-computing platform for controlled data-collection exercises.
- **Data:** receives digital measurements from compatible peripherals and can provide serial or other supported communication.
- **Possible architecture relationship:** sensor interfaces → microcontroller firmware → local record or computer link. Exact interfaces are board-dependent and not selected here.
- **Alternatives to research:** other supported microcontroller boards, selected only after comparing learning goals, documentation and peripheral requirements.
- **Status:** proposed; no board is confirmed purchased.
- **Dependencies / questions:** exact board variant, pin availability, power requirements, USB interface, software environment and compatibility with intended sensors.
- **Selection criteria:** official documentation, beginner support, availability, interface needs, power considerations and maintainability.
- **Safe bench-validation idea:** after a board is selected, run a vendor-supported basic diagnostic example and record board identity and observed serial output. This is not a vehicle test.

The ESP32-S3 is a microcontroller-based system-on-chip, not a general-purpose desktop computer. Image-processing and AI workloads may require an external computer or another device depending on model size and performance requirements.

### IMU

- **Function:** measure inertial quantities such as acceleration and angular rate; exact channels depend on the selected part.
- **Data:** digital sensor readings and device status.
- **Possible architecture relationship:** compatible sensor interface → microcontroller → timestamped record.
- **Alternatives to research:** modules with different measurement ranges, noise characteristics, interface options and documentation quality.
- **Status:** proposed.
- **Dependencies / questions:** exact part, interface, driver support, measurement units and reference method.
- **Selection criteria:** documented performance, library maturity, interface compatibility and availability of a clear datasheet.
- **Safe bench-validation idea:** read stationary sample output on a development board and compare qualitative behavior with the manufacturer's documentation; document setup and limitations.

### Barometer

- **Function:** measure atmospheric pressure.
- **Data:** pressure readings and possibly device temperature, depending on the part.
- **Possible architecture relationship:** sensor interface → data collector → CSV/JSON record.
- **Alternatives to research:** pressure sensors with clear datasheets and suitable interface/library support.
- **Status:** proposed.
- **Dependencies / questions:** selected range, resolution, environmental limits, mounting and reference instrument.
- **Selection criteria:** datasheet clarity, repeatability information, compatible interface and learning value.
- **Safe bench-validation idea:** record stable room-condition samples and compare against a suitable independent reference, noting that this is an educational observation rather than calibration.

### GNSS receiver

- **Function:** receive satellite navigation signals and provide supported positioning/time information.
- **Data:** receiver outputs such as position, time and status, subject to receiver capability and reception conditions.
- **Possible architecture relationship:** receiver output → parser → timestamped record on a host or microcontroller.
- **Alternatives to research:** receiver modules with documented protocols, appropriate interfaces and readily available examples.
- **Status:** proposed.
- **Dependencies / questions:** exact receiver, antenna arrangement, supported constellations, output protocol and test environment.
- **Selection criteria:** documentation, interface compatibility, status reporting, power needs and lawful, safe test context.
- **Safe bench-validation idea:** inspect documented example output in a suitable stationary environment; do not treat a location fix as proof of system performance.

### Temperature sensor

- **Function:** measure temperature at the location and under the conditions specified by the selected device.
- **Data:** temperature reading and possible status/error information.
- **Possible architecture relationship:** sensor → data collector → local record.
- **Alternatives to research:** digital or analog temperature sensors with suitable documentation.
- **Status:** proposed.
- **Dependencies / questions:** measurement range, accuracy statement, interface, placement and independent reference.
- **Selection criteria:** clear datasheet, accessible interface and fit with the bench-study objective.
- **Safe bench-validation idea:** compare readings in stable room conditions with a suitable reference thermometer and record differences without claiming calibration.

### Infrared thermal sensor

- **Function:** possible non-contact thermal observation.
- **Data:** temperature-related readings or an array of values, depending on sensor type.
- **Possible architecture relationship:** sensor output → host processing → visualization.
- **Alternatives to research:** single-point infrared sensors versus thermal-array devices; selection depends on the learning goal.
- **Status:** pending confirmation; not part of the confirmed minimum scope.
- **Dependencies / questions:** whether it belongs in the project, resolution, field of view, emissivity assumptions, interface and cost.
- **Selection criteria:** learning objective, output format, documentation, data quality and complexity.
- **Safe bench-validation idea:** if approved and acquired, compare qualitative readings of stable, ordinary objects under documented conditions; avoid hazardous heat sources.

### microSD storage

- **Function:** possible local storage for records where the selected platform supports it.
- **Data:** files containing readings or experiment logs.
- **Possible architecture relationship:** data collector → storage interface → file on removable media.
- **Alternatives to research:** host-computer logging or onboard storage supported by the selected board.
- **Status:** proposed.
- **Dependencies / questions:** board support, file-system handling, write reliability and safe power-loss behavior.
- **Selection criteria:** simplicity, documented support and suitable data-retention workflow.
- **Safe bench-validation idea:** write and read a harmless test file on a bench system and compare record counts and file integrity.

### LoRa communication

- **Function:** possible wireless telemetry study for small data records.
- **Data:** packets containing selected status or measurement fields.
- **Possible architecture relationship:** local record → communication endpoint → receiving computer/interface.
- **Alternatives to research:** wired serial connection or other communication options better suited to the educational scope.
- **Status:** under study; not selected.
- **Dependencies / questions:** legal and regional radio requirements, frequency band, module compatibility, antenna, data rate, security and test environment.
- **Selection criteria:** official documentation, compliance review, learning value and compatibility.
- **Safe bench-validation idea:** begin with a wired, local data exchange exercise. Any radio test requires a separate compliance and safety review first.

### Camera

- **Function:** capture local images for introductory image-processing exercises.
- **Data:** still-image files or video files, depending on the selected device.
- **Possible architecture relationship:** image file → external computer → offline processing and annotation.
- **Alternatives to research:** existing computer webcam, offline sample images or a simple camera module.
- **Status:** proposed.
- **Dependencies / questions:** image format, storage, lighting, resolution and whether a new device is necessary.
- **Selection criteria:** availability, ease of file transfer, image quality adequate for learning and licensing of sample media.
- **Safe bench-validation idea:** capture an ordinary stationary subject in a controlled indoor setting and confirm that the resulting file can be opened.

### Power and electrical protection

- **Function:** provide suitable power and protect the selected bench setup.
- **Data:** electrical characteristics are design inputs, not sensor data.
- **Possible architecture relationship:** reviewed supply and protection → individual bench components.
- **Alternatives to research:** only options supported by the selected board and component documentation.
- **Status:** pending design.
- **Dependencies / questions:** actual board and sensor specifications, current requirements, connector, protection and supervision.
- **Selection criteria:** manufacturer documentation, electrical compatibility and safe lab practice.
- **Safe bench-validation idea:** have the supply and wiring reviewed against the chosen components' official documentation before powering the bench setup.

### External computer

- **Function:** development host, file review, data analysis and local image-processing experiments.
- **Data:** source code, CSV/JSON records and local image files.
- **Possible architecture relationship:** receives exported records and supports offline analysis.
- **Alternatives to research:** existing computer versus a separate computer only if a demonstrated need appears.
- **Status:** proposed; the owner's available equipment has not been inventoried.
- **Dependencies / questions:** operating system, storage, installed Python and available resources.
- **Selection criteria:** use existing equipment first, keep software requirements modest and document the environment.
- **Safe bench-validation idea:** run the Python example and open the generated CSV locally.

## Historical visual references

Earlier drawings display example component labels and unverified performance annotations. These remain concept art only; they are not a procurement list, engineering specification, assembly instruction or evidence of a completed test. Original files are preserved in `assets/concept-art/`.
