"""CLI tests using only synthetic inputs and Python's standard library."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).with_name("validate_keywords.py")


class ValidateKeywordsTests(unittest.TestCase):
    def run_csv(self, value, *extra):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "keywords.csv"
            path.write_bytes(value.encode("utf-8"))
            return subprocess.run(
                [sys.executable, str(SCRIPT), str(path), "--site", "myapp", *extra],
                text=True, capture_output=True, check=False,
            )

    def test_bom_quoted_keyword_and_blank_optional_metrics(self):
        result = self.run_csv('\ufeffsite,keyword,volume\r\nmyapp,"plants, indoor",\r\n')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("1 keyword row(s)", result.stdout)

    def test_multiple_sites(self):
        result = self.run_csv("site,keyword\nmyapp,plants\nother,flowers\n", "--site", "other")
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_unknown_site_and_expected_site_missing(self):
        result = self.run_csv("site,keyword\nwrong,plants\n", "--site", "other")
        self.assertEqual(result.returncode, 1)
        self.assertIn("unknown site 'wrong'", result.stderr)
        self.assertIn("expected site 'other'", result.stderr)

    def test_missing_required_header(self):
        result = self.run_csv("keyword\nplants\n")
        self.assertEqual(result.returncode, 1)
        self.assertIn("Missing required columns: site", result.stderr)

    def test_duplicate_header(self):
        result = self.run_csv("site,keyword,keyword\nmyapp,plants,flowers\n")
        self.assertEqual(result.returncode, 1)
        self.assertIn("unique", result.stderr)

    def test_blank_keyword_and_ragged_row(self):
        result = self.run_csv("site,keyword\nmyapp, \nmyapp,plants,unexpected\n")
        self.assertEqual(result.returncode, 1)
        self.assertIn("Line 2: keyword is blank", result.stderr)
        self.assertIn("Line 3: expected 2 columns, got 3", result.stderr)

    def test_header_only(self):
        result = self.run_csv("site,keyword\n")
        self.assertEqual(result.returncode, 1)
        self.assertIn("No keyword rows found", result.stderr)

    def test_malformed_csv(self):
        result = self.run_csv('site,keyword\nmyapp,"unfinished\n')
        self.assertEqual(result.returncode, 1)
        self.assertIn("Could not read CSV", result.stderr)


if __name__ == "__main__":
    unittest.main()
