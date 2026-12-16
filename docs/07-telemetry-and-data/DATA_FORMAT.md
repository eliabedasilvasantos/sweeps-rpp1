# RPP-1A Data Format, Acquisition and Provenance

## Data principles

1. Identify the source of every record.
2. Include a timestamp and state the timezone.
3. Label artificial datasets explicitly as `SIMULATED`.
4. Keep simulated and experimentally measured records separate.
5. Record units in field names or a data dictionary.
6. Document missing values and errors rather than silently replacing them.
7. Record relevant software/firmware versions and experiment identifiers when available.
8. Do not place secrets, personal or sensitive information in sample files.

## Initial CSV example

The current Python example writes these columns:

| Field | Meaning |
|---|---|
| `timestamp_utc` | Synthetic sample timestamp in UTC |
| `source` | Origin label; currently `synthetic_generator` |
| `data_status` | Origin classification; currently `SIMULATED` |
| `temperature_c` | Fictional temperature-like value |
| `humidity_percent` | Fictional humidity-like value |
| `pressure_hpa` | Fictional pressure-like value |

The values are arbitrary teaching data. They are not sensor specifications, environmental limits or physical measurements.

## Future comparison datasets

A future dataset may include:
- experiment or simulation-run identifier;
- data source and origin classification;
- measurement or simulation timestamp;
- variable name and unit;
- device or software/firmware version, when applicable;
- processing history and quality flags;
- documented experiment conditions and limitations.

Add fields only when their meaning and origin are defined. Never invent device identifiers, calibration states or experimental conditions.

## Data alignment for analysis

Before comparing simulated and measured data, confirm that the variables represent the same quantity, use compatible units, and correspond to comparable conditions and time bases. Record transformations explicitly and preserve the original data.

## JSON illustration

```json
{
  "timestamp_utc": "2026-12-15T19:00:00+00:00",
  "source": "synthetic_generator",
  "data_status": "SIMULATED",
  "measurements": {
    "temperature_c": 23.4,
    "humidity_percent": 52.1,
    "pressure_hpa": 1012.8
  }
}
```

This is an illustrative synthetic record, not data collected from physical hardware.
