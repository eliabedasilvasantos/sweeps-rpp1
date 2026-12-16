"""Small tests for the RPP-1A synthetic sensor-data example."""

import csv
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
SCRIPT = REPOSITORY_ROOT / "simulation" / "examples" / "generate_sensor_data.py"


class SensorSimulatorTests(unittest.TestCase):
    def test_generates_requested_number_of_labeled_rows(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            output = Path(temporary_directory) / "readings.csv"
            result = subprocess.run(
                [
                    sys.executable,
                    str(SCRIPT),
                    "--count",
                    "3",
                    "--seed",
                    "10",
                    "--output",
                    str(output),
                ],
                cwd=REPOSITORY_ROOT,
                check=False,
                capture_output=True,
                text=True,
            )

            self.assertEqual(result.returncode, 0, msg=result.stderr)
            self.assertTrue(output.is_file())

            with output.open(newline="", encoding="utf-8") as csv_file:
                rows = list(csv.DictReader(csv_file))

            self.assertEqual(len(rows), 3)
            self.assertTrue(all(row["data_status"] == "SIMULATED" for row in rows))
            self.assertTrue(all(row["source"] == "synthetic_generator" for row in rows))

    def test_rejects_zero_rows(self):
        result = subprocess.run(
            [sys.executable, str(SCRIPT), "--count", "0"],
            cwd=REPOSITORY_ROOT,
            check=False,
            capture_output=True,
            text=True,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("must be greater than zero", result.stderr)


if __name__ == "__main__":
    unittest.main()
