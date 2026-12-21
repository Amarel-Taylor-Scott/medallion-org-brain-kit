"""Unit tests and Rule 01/02 + zero-implicit-FSM gates for Skeletal Entity Clone & 3.77M Question Lattice."""

from __future__ import annotations

import ast
from pathlib import Path
import unittest

from org_brain_kit import (
    ExplicitTransitionError,
    ExplicitTransitionTable,
    ParametricQuestionLattice,
    apply_ingestion_and_question_cycle,
    build_skeletal_entity_clone,
    load_skeletal_clone_grid,
)

REPO_ROOT = Path(__file__).resolve().parents[1]
ALLOWED_AST_SCALARS = {0, 1, -1, 0.0, 1.0}


class SkeletalCloneAndQuestionLatticeTests(unittest.TestCase):
    def test_parametric_lattice_exceeds_three_million_cells(self) -> None:
        grid = load_skeletal_clone_grid()
        lat = ParametricQuestionLattice(grid)
        cap = lat.total_capacity()
        self.assertEqual(cap["total_parametric_question_cells"], 3773952)

    def test_explicit_transition_table_rejects_undeclared_jumps(self) -> None:
        grid = load_skeletal_clone_grid()
        fsm = ExplicitTransitionTable(grid)
        with self.assertRaises(ExplicitTransitionError):
            fsm.step("UNINITIALIZED", "apply_probe_answers", 85.0, 1)

    def test_end_to_end_pa_hvac_osint_scrape_metadata_and_grokbot_calibration(self) -> None:
        grid = load_skeletal_clone_grid()
        html = "<html><footer>Registered Home Improvement Contractor PA088412 | EPA Section 608 Certified | wp-content</footer></html>"
        clone = build_skeletal_entity_clone(
            clone_id="trial_pa_hvac_01",
            archetype_id="trade_hvac_heating_cooling",
            jurisdiction_id="US-PA",
            onboarding_mode="scrape_osint",
            public_html=html,
            public_headers={"x-powered-by": "PHP/8.3"},
            grid=grid,
        )
        self.assertEqual(clone["lifecycle_state"], "SKELETAL_OSINT_SCRAPED")
        self.assertIn("pa_hic_registration", clone["surface_signals"]["detected_regulatory_signals"])
        self.assertIn("wordpress", clone["surface_signals"]["detected_web_stack"])
        self.assertFalse(clone["meets_usable_floor"])

        calibrated = apply_ingestion_and_question_cycle(
            clone,
            ingestion_items=[
                {"upload_mode": "metadata_manifest_only", "target_slot_id": "accounting_ledger_system", "summary_or_filename": "QBO_Chart_of_Accounts_2026_manifest.json"},
                {"upload_mode": "full_document", "target_slot_id": "insurance_and_bonding", "summary_or_filename": "GL_WorkersComp_COI_2026.pdf"},
            ],
            answered_slots={
                "entity_incorporation": "Pennsylvania S-Corp incorporated 2014",
                "accounting_ledger_system": "QuickBooks Online Plus synced nightly",
                "dispatch_and_scheduling": "Grokbot SMS dispatch + shared Google Calendar",
                "estimating_and_quoting": "Good-Better-Best flat-rate workbook",
                "permits_and_inspections": "Township mechanical permits logged per job folder",
                "invoicing_and_receivables": "50% equipment deposit, balance on commissioning",
                "inventory_and_materials": "Truck stock + supply-house PO number per job",
                "change_orders_and_scope": "Signed SMS/email photo addendum before install",
                "payroll_and_prevailing_wage": "Gusto weekly payroll + PA prevailing wage tags",
            },
            channel="grokbot_background_agent",
            grid=grid,
        )
        self.assertEqual(calibrated["lifecycle_state"], "CALIBRATED_CONTINUOUS_SYNC")
        self.assertTrue(calibrated["meets_usable_floor"])
        self.assertGreaterEqual(calibrated["mean_confidence_0_100"], 70.0)
        self.assertEqual(len(calibrated["clone_jcs_sha256"]), 64)

    def test_rule01_zero_magic_literals_on_skeletal_clone_engine(self) -> None:
        p = REPO_ROOT / "org_brain_kit" / "skeletal_clone_engine.py"
        tree = ast.parse(p.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)) and not isinstance(node.value, bool):
                self.assertIn(node.value, ALLOWED_AST_SCALARS, f"Magic literal {node.value} at line {node.lineno}")
