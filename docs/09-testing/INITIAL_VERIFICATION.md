# RPP-1A Initial Software Verification Record

**Verification date:** 2026-12-15  
**Python interpreter:** 3.13.5  
**Scope:** Python synthetic-data example only. No physical electronics or prototype was tested.

## Checks recorded during repository preparation

| Check | Result | Evidence |
|---|---|---|
| Python syntax compilation | Passed | `python -m py_compile simulation/examples/generate_sensor_data.py` completed without error |
| Example execution | Passed | Program generated a CSV file in a temporary output location |
| CSV structure | Passed | Header and requested row count were read back using Python's CSV parser |
| Synthetic-data labels | Passed | Every generated row contained `data_status=SIMULATED` and `source=synthetic_generator` |
| Output path handling | Passed | Relative output path was resolved from repository root and parent directory was created |
| Sample CSV generation | Passed | Five-row sample generated using random seed `42` |
| Automated unit tests | Passed | `python -m unittest discover -s tests -v` — 2 tests passed |

## Not tested

- Any RPP-1A physical electronics or microcontroller board;
- sensors, power, protection or storage devices;
- firmware on physical hardware;
- physical prototype or bench integration;
- experimental measurement collection;
- a computational model intended to represent physical performance;
- an AI/ML/DL model or simulation-to-measurement comparison.

## Re-running the basic verification

From the repository root:

```bash
python -m py_compile simulation/examples/generate_sensor_data.py
python -m unittest discover -s tests -v
python simulation/examples/generate_sensor_data.py --count 4 --seed 7 --output data/generated/verification.csv
```

Open the resulting CSV and confirm that it contains four data rows and that every row is labeled `SIMULATED`.

This record describes only the checks listed above. It must not be interpreted as verification of a physical prototype or complete RPP-1A system.
