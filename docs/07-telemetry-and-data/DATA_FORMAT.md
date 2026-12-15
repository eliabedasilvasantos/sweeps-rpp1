# Telemetry and Data Format

## Data principles

1. Identify the source of every record.
2. Include a timestamp and state which timezone it uses.
3. Label synthetic data explicitly as `SIMULATED`.
4. Keep physical readings separate from synthetic examples.
5. Record units in field names or a data dictionary.
6. Document missing values and errors rather than silently replacing them.
7. Do not place personal or sensitive information in sample files.

## Initial CSV format

The first example uses these columns:

| Field | Meaning | Example |
|---|---|---|
| `timestamp_utc` | ISO 8601 sample time in UTC | `2026-12-15T19:00:00+00:00` |
| `source` | Program or device label | `synthetic_generator` |
| `data_status` | Origin classification | `SIMULATED` |
| `temperature_c` | Fictional temperature value in degrees Celsius | `23.4` |
| `humidity_percent` | Fictional relative-humidity percentage | `52.1` |
| `pressure_hpa` | Fictional pressure value in hectopascals | `1012.8` |

The example ranges are arbitrary teaching values, not sensor specifications, environmental limits or vehicle requirements.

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

This is a format illustration, not a record from physical hardware.

## Possible future fields

A future dataset might include an experiment ID, device identifier, reading sequence, quality flag, error code or software version. Add fields only when their meaning and source are understood. Never invent device IDs or calibration states.
