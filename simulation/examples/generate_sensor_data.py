#!/usr/bin/env python3
"""Generate clearly labeled, fictional sensor-like data for RPP-1A.

This program does not connect to hardware and does not model real physical-system
behavior. It uses only Python's standard library.
"""

from __future__ import annotations

import argparse
import csv
import random
from datetime import datetime, timedelta, timezone
from pathlib import Path

REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_OUTPUT = Path("data/generated/sensor_readings.csv")

FIELDNAMES = [
    "timestamp_utc",
    "source",
    "data_status",
    "temperature_c",
    "humidity_percent",
    "pressure_hpa",
]


def build_reading(
    sample_index: int,
    start_time: datetime,
    rng: random.Random,
    interval_seconds: int,
) -> dict[str, str]:
    """Build one fictional reading with an explicit simulated-data label."""
    sample_time = start_time + timedelta(seconds=sample_index * interval_seconds)
    return {
        "timestamp_utc": sample_time.isoformat(),
        "source": "synthetic_generator",
        "data_status": "SIMULATED",
        "temperature_c": f"{rng.uniform(18.0, 30.0):.2f}",
        "humidity_percent": f"{rng.uniform(30.0, 75.0):.2f}",
        "pressure_hpa": f"{rng.uniform(980.0, 1030.0):.2f}",
    }


def parse_arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generate fictional RPP-1A sensor-like readings (SIMULATED only)."
    )
    parser.add_argument(
        "--count",
        type=int,
        default=10,
        help="number of fictional records to write (default: 10)",
    )
    parser.add_argument(
        "--interval",
        type=int,
        default=1,
        help="seconds between generated sample timestamps (default: 1; no waiting occurs)",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=None,
        help="optional random seed for repeatable measurement values",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT,
        help="CSV output path; relative paths are resolved from the repository root",
    )
    args = parser.parse_args()

    if args.count <= 0:
        parser.error("--count must be greater than zero")
    if args.interval <= 0:
        parser.error("--interval must be greater than zero")

    return args


def main() -> int:
    args = parse_arguments()
    rng = random.Random(args.seed)
    output_path = args.output
    if not output_path.is_absolute():
        output_path = REPOSITORY_ROOT / output_path

    output_path.parent.mkdir(parents=True, exist_ok=True)
    start_time = datetime.now(timezone.utc).replace(microsecond=0)

    with output_path.open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=FIELDNAMES)
        writer.writeheader()
        for sample_index in range(args.count):
            writer.writerow(
                build_reading(sample_index, start_time, rng, args.interval)
            )

    print("RPP-1A synthetic sensor-data example completed.")
    print("IMPORTANT: all records are fictional and labeled SIMULATED.")
    print(f"Records written: {args.count}")
    print(f"Output file: {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
