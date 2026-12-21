---
name: medallion-org-brain-kit
description: Pure-stdlib Bronze -> Silver -> Gold SQLite FTS5 Org Brain Knowledge Medallion with Computer-Use 0-100 analog screen-episode promotion (70.0 default Gold floor, sub-70 Silver retention), RFC 8785 JCS receipts, OS-14 secret scrubbing, and seeded growth simulation.
---

# medallion-org-brain-kit

Use this skill when distilling local Markdown notes or Computer-Use screen episodes through a **Bronze -> Silver -> Gold** SQLite FTS5 Org Brain Medallion with continuous `0-100` analog confidence (`70.0` default Gold usable floor, sub-70 Silver manifold retention), DOM stealth quarantine, RFC 8785 JCS SHA-256 receipts, or seeded correlated-risk growth simulations.

## Scope and Guarantees

- Pure Python 3.10+ standard library only (`sqlite3`, `hashlib`, `hmac`, `random`, `re`, `json`, `argparse`): zero third-party runtime dependencies and zero local LLM daemons.
- Automatic OS-14 secret and PII firewall strips Bearer tokens, `ghp_*` / `sk-*` keys, email addresses, and em-dashes prior to SQLite FTS5 ingestion or receipt emission.
- Continuous `0-100` Bronze -> Silver -> Gold promotion (`promote_computer_use_episodes`): episodes `>= 70.0` (`default`), `>= 80.0` (`strict_gold`), or `>= 60.0` (`fast_triage`) promote to `gold_usable_atoms` + `gold_usable_fts`; clean sub-floor evidence stays preserved in `silver_retained_manifold`; DOM stealth injections and CAPTCHA/MFA checkpoints are isolated in `silver_quarantine`.
- Every promotion batch is sealed with an RFC 8785 JCS SHA-256 digest verified offline via `verify_promotion_receipt()`.
- All promotion floors, axis weights, regex rules, JCS limits, and simulation parameters live in `config/medallion_sim_grid.json` (`org_brain_kit/data/medallion_sim_grid.json`).

## CLI and Python Usage

```bash
# 1. Classic Markdown Bronze -> Silver FTS5 + Monte Carlo simulation
python3 -m org_brain_kit.cli \
  --docs-dir examples/demo_docs \
  --sqlite-out /tmp/medallion_demo.sqlite \
  --grid config/medallion_sim_grid.json

# 2. Computer-Use Bronze -> Silver -> Gold 0-100 analog promotion + RFC 8785 JCS receipt
python3 -m org_brain_kit.cli \
  --promote-episodes-json episodes.json \
  --sqlite-out /tmp/cu_medallion.sqlite > promo_receipt.json

# 3. Verify RFC 8785 JCS promotion receipt offline
python3 -m org_brain_kit.cli --verify-receipt promo_receipt.json
```

```python
from org_brain_kit import promote_computer_use_episodes, verify_promotion_receipt

receipt = promote_computer_use_episodes(
    [{"episode_id": "ep_1", "text": "Verified architecture guardrail", "grounding_0_100": 90.0}],
    sqlite_out="/tmp/cu_medallion.sqlite",
    regime="default",
)
assert verify_promotion_receipt(receipt) is True
```

## Companion Remote OAuth 2.1 MCP Plugin

See `plugins/teleion-org-brain/` for `.mcp.json`, `plugin.json`, `skills/teleion-org-brain/SKILL.md`, and `verify_teleion_grokbot.py`.

## Conformance Verification

```bash
python3 -m unittest discover -s tests -v
```
