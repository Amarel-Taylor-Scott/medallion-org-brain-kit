---
name: medallion-org-brain-kit
description: Pure-stdlib Bronze -> Silver -> Gold SQLite FTS5 Org Brain Knowledge Medallion with automatic secret/PII scrubbing, explicit epistemic provenance tagging, and seeded correlated-risk Monte Carlo growth simulation.
---

# medallion-org-brain-kit

Use this skill when distilling local Markdown notes, playbooks, and engineering postmortems into secret-scrubbed SQLite FTS5 Context Signals / Knowledge Atoms (`Bronze -> Silver -> Gold`), running seeded correlated-risk Monte Carlo recurring revenue simulations, or verifying Remote OAuth 2.1 MCP Org Brain plugin endpoints.

## Scope and Guarantees

- Pure Python 3.10+ standard library only (`sqlite3`, `hashlib`, `random`, `re`, `json`, `argparse`): zero third-party runtime dependencies and zero local LLM daemons.
- Automatic secret and PII firewall (`scrub_text`) strips Bearer tokens, `ghp_*` / `sk-*` tokens, email addresses, and em-dashes prior to SQLite FTS5 ingestion.
- Explicit epistemic provenance tags distinguish `measured_verified`, `modeled_or_draft`, and `modeled_simulation` outputs, aligning with continuous `0-100` Analog Org Brain hygiene.
- All keyword taxonomies, PRNG seeds, trial counts, horizon lengths, triangular execution-regime multipliers, and monthly operating costs live in `config/medallion_sim_grid.json` (`teleion.oss.medallion_org_brain_grid.v1`).

## CLI and Python Usage

```bash
python3 -m org_brain_kit.cli \
  --docs-dir examples/demo_docs \
  --sqlite-out /tmp/medallion_demo.sqlite \
  --grid config/medallion_sim_grid.json
```

```python
import json
from pathlib import Path
from org_brain_kit.medallion import extract_medallion_sqlite, scrub_text, simulate_recurring_growth

grid = json.loads(Path("config/medallion_sim_grid.json").read_text(encoding="utf-8"))
clean = scrub_text("Contact ops@example.com with Bearer token_abc123")
medallion = extract_medallion_sqlite(Path("examples/demo_docs"), Path("/tmp/medallion.sqlite"), grid)
forecast = simulate_recurring_growth([8.0, 18.0, 32.0], arpu_usd=49.0, monthly_churn=0.055, grid=grid)
```

## Companion Remote OAuth 2.1 MCP Plugin

See `plugins/teleion-org-brain/` for `.mcp.json`, `plugin.json`, `skills/teleion-org-brain/SKILL.md`, and `verify_teleion_grokbot.py`.

## Conformance Verification

```bash
python3 -m unittest discover -s tests -v
```
