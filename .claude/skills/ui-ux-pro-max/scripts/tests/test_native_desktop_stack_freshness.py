#!/usr/bin/env python3
"""Freshness contracts for the PySide6 desktop stack."""

import csv
import sys
import unittest
from pathlib import Path
from urllib.parse import urlsplit

SCRIPTS_DIR = Path(__file__).resolve().parents[1]
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from core import (DATA_DIR, STACK_CONFIG, STACK_CURRENT_APPLICABILITY,
                  search_stack)  # noqa: E402
from validate_data import STACK_OFFICIAL_HOSTS  # noqa: E402

STACKS = {"pyside6-qss"}


def _rows(stack):
    path = DATA_DIR / STACK_CONFIG[stack]["file"]
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


class TestNativeDesktopStackFreshness(unittest.TestCase):
    def test_rows_have_final_freshness_metadata(self):
        for stack in STACKS:
            for row in _rows(stack):
                with self.subTest(stack=stack, row=row["No"]):
                    expected = "active"
                    self.assertEqual(row["Status"], expected)
                    self.assertTrue(row["Applies To"].startswith(
                        STACK_CURRENT_APPLICABILITY[stack]))
                    self.assertRegex(row["Verified At"], r"^\d{4}-\d{2}-\d{2}$")
                    self.assertNotIn("legacy", row["Applies To"])

    def test_high_impact_rows_use_official_sources(self):
        for stack in STACKS:
            for row in _rows(stack):
                if row["Severity"] not in {"Critical", "High"}:
                    continue
                with self.subTest(stack=stack, row=row["No"]):
                    parsed = urlsplit(row["Docs URL"])
                    self.assertEqual(parsed.scheme, "https")
                    self.assertIn(parsed.hostname, STACK_OFFICIAL_HOSTS[stack])


if __name__ == "__main__":
    unittest.main()
