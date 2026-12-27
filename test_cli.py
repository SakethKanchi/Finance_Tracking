import csv
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent


class FinanceCliTest(unittest.TestCase):
    def test_add_view_filter_and_summary(self):
        with tempfile.TemporaryDirectory() as directory:
            data_file = Path(directory) / "finance_data.csv"
            shutil.copyfile(ROOT / data_file.name, data_file)
            with data_file.open(newline="") as file:
                original_rows = list(csv.reader(file))

            result = subprocess.run(
                [sys.executable, str(ROOT / "main.py")],
                cwd=directory,
                env={**os.environ, "TERM": "dumb"},
                input="1\n26-12-2099\n12.50\nI\nTest income\n\n"
                      "2\n1\nN\n\n2\n2\n26-12-2099\n26-12-2099\nN\n\n2\n3\n\n3\n",
                capture_output=True, text=True, check=True, timeout=10,
            )
            with data_file.open(newline="") as file:
                rows = list(csv.reader(file))
            self.assertEqual(rows, original_rows + [["26-12-2099", "12.5", "Income", "Test income"]])
            all_rows, filtered = result.stdout.split("Transactions from 26-12-2099 to 26-12-2099")
            self.assertIn("All Transactions", all_rows)
            self.assertIn("Test income", all_rows)
            self.assertIn("Test income", filtered)
            self.assertNotIn(rows[1][3], filtered)
            self.assertIn("Total Income: $12.50", filtered)
            self.assertIn("Monthly Summary", filtered)
            self.assertRegex(filtered, r"2099-12\s*│\s*12\.50\s*│\s*0\.00\s*│\s*12\.50")
