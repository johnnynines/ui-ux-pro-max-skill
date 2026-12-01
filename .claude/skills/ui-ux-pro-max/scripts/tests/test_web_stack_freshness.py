#!/usr/bin/env python3
"""Freshness and generation-isolation contracts for web stack guidance."""

import csv
import sys
import unittest
from pathlib import Path
from urllib.parse import urlsplit

SCRIPTS_DIR = Path(__file__).resolve().parents[1]
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from core import DATA_DIR, STACK_CONFIG, WEB_STACKS, search_stack  # noqa: E402
from validate_data import STACK_OFFICIAL_HOSTS  # noqa: E402

CURRENT_APPLICABILITY = {
    "vue": "vue 3.5.x",
    "html-tailwind": "html-tailwind 4.3",
    "shadcn": "shadcn cli 4",
    "nuxtjs": "nuxtjs 4.5",
    "nuxt-ui": "nuxt-ui 4.12.0",
}


def _rows(stack):
    path = DATA_DIR / STACK_CONFIG[stack]["file"]
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


class TestWebStackFreshness(unittest.TestCase):
    def test_web_rows_have_explicit_freshness_metadata(self):
        for stack in WEB_STACKS:
            for row in _rows(stack):
                with self.subTest(stack=stack, row=row["No"]):
                    self.assertIn(row["Status"], {"active", "deprecated"})
                    self.assertTrue(row["Applies To"].startswith(stack))
                    self.assertRegex(row["Verified At"], r"^\d{4}-\d{2}-\d{2}$")
                    self.assertEqual(
                        "legacy" in row["Applies To"].casefold(),
                        row["Status"] == "deprecated",
                    )

    def test_high_impact_rows_use_official_sources(self):
        for stack in WEB_STACKS:
            for row in _rows(stack):
                if row["Severity"] not in {"Critical", "High"}:
                    continue
                with self.subTest(stack=stack, row=row["No"]):
                    parsed = urlsplit(row["Docs URL"])
                    self.assertEqual(parsed.scheme, "https")
                    self.assertIn(parsed.hostname, STACK_OFFICIAL_HOSTS[stack])

    def test_active_rows_use_the_verified_current_applicability(self):
        for stack, applicability in CURRENT_APPLICABILITY.items():
            for row in _rows(stack):
                if row["Status"] != "active":
                    continue
                with self.subTest(stack=stack, row=row["No"]):
                    self.assertTrue(row["Applies To"].startswith(applicability))


    def test_explicit_old_major_uses_only_curated_legacy_rows(self):
        cases = {
            "html-tailwind": "Tailwind 3 JIT content configuration",
            "nuxtjs": "Nuxt 3 app config runtime config migration",
        }
        for stack, query in cases.items():
            with self.subTest(stack=stack):
                result = search_stack(query, stack)
                self.assertGreater(result["count"], 0)
                self.assertEqual(
                    {row["Status"] for row in result["results"]}, {"deprecated"}
                )


    def test_shadcn_named_base_excludes_incompatible_composition_apis(self):
        result = search_stack("shadcn Base UI asChild composition", "shadcn")
        self.assertGreater(result["count"], 0)
        self.assertEqual(result["results"][0]["Guideline"],
                         "Use render for Base UI composition")
        self.assertTrue(all("base=radix" not in row["Applies To"]
                            for row in result["results"]))

    def test_common_old_major_syntaxes_select_legacy_guidance(self):
        cases = {
            "html-tailwind": "tailwindcss@3 JIT",
            "nuxtjs": "nuxt@3 app config",
        }
        for stack, query in cases.items():
            with self.subTest(stack=stack, query=query):
                result = search_stack(query, stack)
                self.assertGreater(result["count"], 0)
                self.assertEqual(
                    {row["Status"] for row in result["results"]}, {"deprecated"}
                )



    def test_current_high_drift_queries_return_current_contracts(self):
        cases = {
            ("html-tailwind", "Tailwind 4 CSS-first source detection"): "source",
        }
        for (stack, query), expected in cases.items():
            with self.subTest(stack=stack):
                result = search_stack(query, stack, max_results=1)
                self.assertEqual(result["count"], 1)
                row = result["results"][0]
                self.assertEqual(row["Status"], "active")
                self.assertIn(expected, row["Guideline"].casefold())


    def test_stale_apis_are_not_recommended_by_active_rows(self):
        forbidden = {
            "html-tailwind": (
                "content: [", "mode: 'jit'", "@tailwindcss/aspect-ratio",
                "tailwindcss-container-queries",
            ),
            "nuxt-ui": ("#cell-status", "sortable: true", "v-model:content"),
        }
        for stack, tokens in forbidden.items():
            for row in _rows(stack):
                if row["Status"] != "active":
                    continue
                recommended = " ".join(
                    row[field] for field in ("Guideline", "Do", "Code Good")
                ).casefold()
                for token in tokens:
                    with self.subTest(stack=stack, row=row["No"], token=token):
                        self.assertNotIn(token, recommended)



if __name__ == "__main__":
    unittest.main()
