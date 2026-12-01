#!/usr/bin/env python3
"""The search tool serves only the stacks the two UI agents use."""

import subprocess
import sys
import unittest
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SCRIPTS_DIR))

import core  # noqa: E402

KEPT = {"html-tailwind", "vue", "nuxtjs", "nuxt-ui", "shadcn", "pyside6-qss"}


def run_search(*args):
    return subprocess.run(
        [sys.executable, str(SCRIPTS_DIR / "search.py"), *args],
        capture_output=True, text=True, encoding="utf-8", errors="replace",
        cwd=SCRIPTS_DIR, check=False,
    )


class TestKeptStacks(unittest.TestCase):
    def test_stack_config_is_kept_set(self):
        self.assertEqual(set(core.STACK_CONFIG), KEPT)

    def test_every_stack_file_exists(self):
        for stack, cfg in core.STACK_CONFIG.items():
            with self.subTest(stack=stack):
                self.assertTrue((core.DATA_DIR / cfg["file"]).is_file())

    def test_removed_stack_errors_cleanly(self):
        proc = run_search("x", "--stack", "wpf")
        self.assertNotEqual(proc.returncode, 0)
        self.assertIn("nuxt-ui", proc.stderr)
        self.assertNotIn("Traceback", proc.stdout + proc.stderr)

    def test_nuxt_ui_stack_returns_rows(self):
        proc = run_search("button", "--stack", "nuxt-ui")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertTrue(proc.stdout.strip())


if __name__ == "__main__":
    unittest.main()
