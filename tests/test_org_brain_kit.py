"""Unit tests for medallion-org-brain-kit."""
from __future__ import annotations

import io
import json
import sqlite3
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from org_brain_kit import cli
from org_brain_kit.medallion import extract_medallion_sqlite, scrub_text, simulate_recurring_growth

REPO_ROOT = Path(__file__).resolve().parents[1]


class MedallionOrgBrainKitTests(unittest.TestCase):
    def setUp(self) -> None:
        self.grid = json.loads((REPO_ROOT / "config" / "medallion_sim_grid.json").read_text(encoding="utf-8"))

    def test_scrubbing_and_medallion_extraction(self) -> None:
        cleaned = scrub_text("Contact test@example.com with Bearer secret1234567890 " + chr(8212) + " ghp_1234567890abcdef1234")
        self.assertNotIn("test@example.com", cleaned)
        self.assertNotIn("secret1234567890", cleaned)
        self.assertNotIn(chr(8212), cleaned)
        with tempfile.TemporaryDirectory() as td:
            db_path = Path(td) / "m.sqlite"
            res = extract_medallion_sqlite(REPO_ROOT / "examples" / "demo_docs", db_path, self.grid)
            self.assertEqual(res["atoms_count"], 2)
            conn = sqlite3.connect(str(db_path))
            try:
                rows = conn.execute(
                    "SELECT atom_type, title FROM silver_atoms_fts WHERE silver_atoms_fts MATCH 'guardrail'"
                ).fetchall()
                self.assertEqual(len(rows), 1)
                self.assertEqual(rows[0][0], "lesson_and_anti_regression")
            finally:
                conn.close()

    def test_seeded_monte_carlo_reproducible(self) -> None:
        a = simulate_recurring_growth([10.0, 20.0, 35.0], 49.0, 0.05, self.grid)
        b = simulate_recurring_growth([10.0, 20.0, 35.0], 49.0, 0.05, self.grid)
        self.assertEqual(a, b)
        self.assertEqual(a["evidence_label"], "modeled_simulation")
        self.assertLessEqual(a["end_mrr_p10_usd"], a["end_mrr_p50_usd"])
        self.assertLessEqual(a["end_mrr_p50_usd"], a["end_mrr_p90_usd"])

    def test_cli_outputs_medallion_and_simulation_json(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            buf = io.StringIO()
            argv = [
                "medallion-org-brain",
                "--docs-dir",
                str(REPO_ROOT / "examples" / "demo_docs"),
                "--sqlite-out",
                str(Path(td) / "cli_demo.sqlite"),
                "--grid",
                str(REPO_ROOT / "config" / "medallion_sim_grid.json"),
            ]
            with patch.object(sys, "argv", argv), redirect_stdout(buf):
                rc = cli.main()
            self.assertEqual(rc, 0)
            payload = json.loads(buf.getvalue())
            self.assertEqual(payload["medallion"]["atoms_count"], 2)
            self.assertEqual(payload["simulation"]["evidence_label"], "modeled_simulation")

    def test_discovery_artifacts_and_ascii_hygiene(self) -> None:
        required = ["README.md", "SKILL.md", "ATTRIBUTION_AND_PRIOR_ART.md", "llms.txt", "LICENSE"]
        for rel in required:
            path = REPO_ROOT / rel
            self.assertTrue(path.is_file(), f"Missing required artifact: {rel}")
            content = path.read_text(encoding="utf-8")
            self.assertNotIn(chr(8212), content, f"Em-dash found in {rel}")


if __name__ == "__main__":
    unittest.main()
