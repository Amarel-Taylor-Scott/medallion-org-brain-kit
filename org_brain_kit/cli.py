"""CLI entrypoint for medallion-org-brain-kit."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from org_brain_kit.medallion import extract_medallion_sqlite, simulate_recurring_growth


def main() -> int:
    parser = argparse.ArgumentParser(description="Extract Bronze->Silver FTS5 Knowledge Atoms and run Monte Carlo SaaS simulations.")
    parser.add_argument("--docs-dir", default="examples/demo_docs")
    parser.add_argument("--sqlite-out", default="/tmp/medallion_demo.sqlite")
    parser.add_argument("--grid", default="config/medallion_sim_grid.json")
    args = parser.parse_args()

    grid = json.loads(Path(args.grid).read_text(encoding="utf-8"))
    med = extract_medallion_sqlite(Path(args.docs_dir), Path(args.sqlite_out), grid)
    sim = simulate_recurring_growth([8.0, 18.0, 32.0], arpu_usd=49.0, monthly_churn=0.055, grid=grid)
    print(json.dumps({"medallion": med, "simulation": sim}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
