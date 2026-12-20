import json
import tempfile
import unittest
from pathlib import Path

from org_brain_kit.medallion import extract_medallion_sqlite, scrub_text, simulate_recurring_growth


class MedallionOrgBrainKitTests(unittest.TestCase):
    def setUp(self) -> None:
        self.grid = json.loads(Path("config/medallion_sim_grid.json").read_text(encoding="utf-8"))

    def test_scrubbing_and_medallion_extraction(self) -> None:
        cleaned = scrub_text("Contact test@example.com with Bearer secret1234567890 " + chr(8212) + " ghp_1234567890abcdef1234")
        self.assertNotIn("test@example.com", cleaned)
        self.assertNotIn("secret1234567890", cleaned)
        self.assertNotIn(chr(8212), cleaned)
        with tempfile.TemporaryDirectory() as td:
            res = extract_medallion_sqlite(Path("examples/demo_docs"), Path(td) / "m.sqlite", self.grid)
            self.assertEqual(res["atoms_count"], 2)

    def test_seeded_monte_carlo_reproducible(self) -> None:
        a = simulate_recurring_growth([10.0, 20.0, 35.0], 49.0, 0.05, self.grid)
        b = simulate_recurring_growth([10.0, 20.0, 35.0], 49.0, 0.05, self.grid)
        self.assertEqual(a, b)
        self.assertLessEqual(a["end_mrr_p10_usd"], a["end_mrr_p50_usd"])
        self.assertLessEqual(a["end_mrr_p50_usd"], a["end_mrr_p90_usd"])


if __name__ == "__main__":
    unittest.main()
