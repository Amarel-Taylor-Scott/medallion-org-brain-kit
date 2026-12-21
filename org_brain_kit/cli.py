"""CLI entrypoint for medallion-org-brain-kit."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from org_brain_kit.computer_use_medallion import (
    load_medallion_grid,
    promote_computer_use_episodes,
    verify_promotion_receipt,
)
from org_brain_kit.discovery_and_6d_brain import DiscoveryTaskPool, load_discovery_6d_grid, run_synthetic_org_benchmark
from org_brain_kit.medallion import extract_medallion_sqlite, simulate_recurring_growth
from org_brain_kit.skeletal_clone_engine import ParametricQuestionLattice, build_skeletal_entity_clone, load_skeletal_clone_grid


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Bronze->Silver->Gold Org Brain Knowledge Medallion, Computer-Use 0-100 analog promotion pipeline, and seeded simulator."
    )
    parser.add_argument("--docs-dir", default="examples/demo_docs")
    parser.add_argument("--sqlite-out", default="/tmp/medallion_demo.sqlite")
    parser.add_argument("--grid", default=None, help="Optional path to medallion_sim_grid.json")
    parser.add_argument(
        "--promote-episodes-json",
        default=None,
        help="Path to JSON file containing Computer-Use screen episodes for Bronze->Silver->Gold 0-100 promotion.",
    )
    parser.add_argument(
        "--regime",
        default=None,
        help="Promotion grid regime (default 70/100 Gold floor, strict_gold 80/100, fast_triage 60/100).",
    )
    parser.add_argument(
        "--gold-floor",
        type=float,
        default=None,
        help="Optional 0-100 Gold usable confidence floor override.",
    )
    parser.add_argument(
        "--verify-receipt",
        default=None,
        help="Verify an RFC 8785 JCS promotion receipt JSON file.",
    )
    parser.add_argument("--question-lattice-stats", action="store_true", help="Emit 6-axis parametric question lattice capacity and skeletal clone preview.")
    parser.add_argument("--run-100-org-benchmark", action="store_true", help="Run non-cheating 100-organization synthetic reconstruction & 7-method ablation benchmark.")
    args = parser.parse_args()

    grid = load_medallion_grid(args.grid)
    indent = int(grid["computer_use_medallion"]["json_indent"])

    if args.run_100_org_benchmark:
        dgrid = load_discovery_6d_grid()
        pool = DiscoveryTaskPool(dgrid)
        bench = run_synthetic_org_benchmark(dgrid)
        print(json.dumps({"compositional_discovery_space": pool.compositional_space_stats(), "benchmark": bench}, indent=indent))
        return 0

    if args.question_lattice_stats:
        sgrid = load_skeletal_clone_grid()
        lat = ParametricQuestionLattice(sgrid)
        demo = build_skeletal_entity_clone("demo_pa_hvac", "trade_hvac_heating_cooling", "US-PA", "scrape_osint", "<p>PA123456 wp-content servicetitan</p>", {"server": "cloudflare"}, sgrid)
        print(json.dumps({"lattice_capacity": lat.total_capacity(), "skeletal_clone_preview": {"clone_id": demo["clone_id"], "lifecycle_state": demo["lifecycle_state"], "mean_confidence_0_100": demo["mean_confidence_0_100"], "top_explicit_question": demo["queued_questions"]["explicit_questions"][0]}}, indent=indent))
        return 0

    if args.verify_receipt:
        receipt = json.loads(Path(args.verify_receipt).read_text(encoding="utf-8"))
        ok = verify_promotion_receipt(receipt, grid=grid)
        print(
            json.dumps(
                {
                    "valid": ok,
                    "receipt_sha256": receipt.get("receipt_sha256") if isinstance(receipt, dict) else None,
                },
                indent=indent,
            )
        )
        return 0 if ok else 1

    if args.promote_episodes_json:
        raw = json.loads(Path(args.promote_episodes_json).read_text(encoding="utf-8"))
        episodes = raw.get("episodes", []) if isinstance(raw, dict) else raw
        receipt = promote_computer_use_episodes(
            episodes,
            sqlite_out=args.sqlite_out,
            grid=grid,
            regime=args.regime,
            gold_floor_override=args.gold_floor,
        )
        print(json.dumps(receipt, indent=indent))
        return 0

    med = extract_medallion_sqlite(Path(args.docs_dir), Path(args.sqlite_out), grid)
    sim = simulate_recurring_growth([8.0, 18.0, 32.0], arpu_usd=49.0, monthly_churn=0.055, grid=grid)
    print(json.dumps({"medallion": med, "simulation": sim}, indent=indent))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
