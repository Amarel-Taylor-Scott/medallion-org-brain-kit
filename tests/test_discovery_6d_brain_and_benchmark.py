"""Unit tests for Teleion Discovery Engine, 6D Uncertainty Tensor, Competing Assertions & 100-Org Benchmark."""

from __future__ import annotations

import ast
import unittest
from pathlib import Path

from org_brain_kit.discovery_and_6d_brain import (
    DiscoveryTaskPool,
    authorize_agent_action,
    build_unknown_assertion,
    disambiguate_pa_registration_tokens,
    load_discovery_6d_grid,
    preserve_competing_assertions,
    run_synthetic_org_benchmark,
    score_6d_assertion,
)

REPO_ROOT = Path(__file__).resolve().parents[1]
ALLOWED_AST_SCALARS = {0, 1, -1, 0.0, 1.0}


class DiscoveryAnd6DBrainTests(unittest.TestCase):
    def test_unknown_state_is_not_zero_and_6d_decays_relevance_not_authority(self) -> None:
        grid = load_discovery_6d_grid()
        unk = build_unknown_assertion("org_ko_hvac", "accounting_software", grid)
        self.assertEqual(unk["epistemic_state"], "UNKNOWN_UNOBSERVED")
        self.assertIsNone(unk["value"])
        self.assertEqual(unk["uncertainty_interval_0_100"], [0.0, 100.0])

        old_contract = score_6d_assertion(
            "org_ko_hvac",
            "install_rate",
            "$6,800_2021_rate",
            "signed_executed_contract",
            age_days=1825.0,
            corroborating_source_count=2,
            entity_disambiguated=True,
            grid=grid,
        )
        dims = old_contract["dimensions_0_100"]
        self.assertGreater(dims["source_authority"], 90.0)
        self.assertLess(dims["operational_relevance"], 20.0)

    def test_competing_addresses_preserved_without_overwrite(self) -> None:
        grid = load_discovery_6d_grid()
        a1 = score_6d_assertion("org_1", "address", "100 Main St, Kingston PA", "public_company_website", 10.0, 1, True, role_hypothesis="operating_location", grid=grid)
        a2 = score_6d_assertion("org_1", "address", "22 State St, Harrisburg PA", "state_or_municipal_registry", 30.0, 1, True, role_hypothesis="registered_office", grid=grid)
        a3 = score_6d_assertion("org_1", "address", "PO Box 881, Wilkes-Barre PA", "finalized_paid_invoice", 5.0, 1, True, role_hypothesis="billing_remittance", grid=grid)
        b = preserve_competing_assertions(None, a1)
        b = preserve_competing_assertions(b, a2)
        b = preserve_competing_assertions(b, a3)
        self.assertTrue(b["has_competing_assertions"])
        self.assertEqual(len(b["assertions"]), 3)

    def test_analog_knowledge_deterministic_security_boundary(self) -> None:
        denied = authorize_agent_action("tenant_a", "tenant_a", ["invoices:read"], "bank:transfer", 99.5)
        self.assertFalse(denied["authorized"])
        self.assertEqual(denied["decision"], "DENY_MISSING_SCOPE")
        mismatch = authorize_agent_action("tenant_a", "tenant_b", ["bank:transfer"], "bank:transfer", 99.9)
        self.assertFalse(mismatch["authorized"])
        allowed = authorize_agent_action("tenant_a", "tenant_a", ["invoices:read"], "invoices:read", 55.0)
        self.assertTrue(allowed["authorized"])

    def test_pa_hic_vs_zip_disambiguation_and_recursive_voi_pool(self) -> None:
        tokens = disambiguate_pa_registration_tokens("Kingston, PA 18704 | License PA169105 | Warminster PA037522")
        self.assertEqual(tokens["verified_pa_hic_registrations"], ["PA037522", "PA169105"])
        self.assertEqual(tokens["disambiguated_pa_zip_codes"], ["PA 18704"])

        pool = DiscoveryTaskPool()
        stats = pool.compositional_space_stats()
        self.assertEqual(stats["question_families"], 12)
        self.assertEqual(stats["compositional_procedure_space"], 1440000)

        tasks = pool.build_pool_for_twin(
            "hvac_contractor",
            "QuickBooks",
            ["synchrony_or_wells_fargo_financing", "mitsubishi_or_oem_dealer", "missing_homepage_state_license"],
            {"accounting_and_dispatch_stack": 92.0},
        )
        self.assertGreater(len(tasks), 12)
        t0 = pool.transition_task(tasks[0], "dispatch_task", "grokbot_authorized_agent")
        t1 = pool.transition_task(t0, "channel_inaccessible", "grokbot_authorized_agent")
        t2 = pool.transition_task(t1, "dispatch_alternate_channel", "openai_skydive_computer_use")
        t3 = pool.transition_task(t2, "record_evidence", "openai_skydive_computer_use")
        self.assertEqual(t3["status"], "RESOLVED")

    def test_100_org_7_method_benchmark_monotonic_gain_and_brier_calibration(self) -> None:
        bench = run_synthetic_org_benchmark()
        self.assertEqual(bench["organization_count"], 100)
        m = bench["methods"]
        self.assertGreater(
            m["full_teleion_6d_analog_brain"]["owner_task_accuracy_pct"],
            m["adaptive_voi_discovery"]["owner_task_accuracy_pct"],
        )
        self.assertGreater(
            m["adaptive_voi_discovery"]["owner_task_accuracy_pct"],
            m["flat_vector_rag"]["owner_task_accuracy_pct"],
        )
        self.assertLess(
            m["full_teleion_6d_analog_brain"]["brier_calibration_error"],
            m["flat_vector_rag"]["brier_calibration_error"],
        )
        self.assertEqual(m["full_teleion_6d_analog_brain"]["competing_address_preservation_pct"], 100.0)

    def test_rule01_zero_magic_literals_on_discovery_and_6d_brain(self) -> None:
        p = REPO_ROOT / "org_brain_kit" / "discovery_and_6d_brain.py"
        tree = ast.parse(p.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)) and not isinstance(node.value, bool):
                self.assertIn(node.value, ALLOWED_AST_SCALARS, f"Magic literal {node.value} at line {node.lineno}")


if __name__ == "__main__":
    unittest.main()
