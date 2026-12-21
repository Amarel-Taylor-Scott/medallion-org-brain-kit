# medallion-org-brain-kit

Pure-stdlib Python 3.10+ reference implementation of a **Bronze -> Silver -> Gold Org Brain Knowledge Medallion** (local SQLite FTS5 indexing, OS-14 secret/email scrubbing, Computer-Use `0-100` analog screen-episode promotion with `70.0` default Gold usable floor and sub-70 Silver manifold retention, and tamper-evident **RFC 8785 JCS SHA-256 receipts**) paired with a **Seeded Monte Carlo Recurring Growth Simulator** and a Remote OAuth 2.1 MCP plugin bundle.

## Key Capabilities (`v0.2.0`)

- **Computer-Use Bronze -> Silver -> Gold `0-100` Analog Promotion (`computer_use_medallion.py`, `jcs.py`):**
  - **Bronze (`bronze_episodes`):** Captures raw screen-episode provenance (`bronze_sha256`) and strips OS-14 secrets (`Bearer`, `ghp_*`, `sk-*`, emails) before SQLite storage.
  - **Silver (`silver_manifold`):** Scores every episode on a continuous `0-100` weighted analog scale (`grounding`, `freshness`, `corroboration`, `hygiene`), retains sub-floor clean signals in `silver_retained_manifold` (never silently dropping weak or emerging evidence), and quarantines DOM stealth injections or CAPTCHA/MFA checkpoints in `silver_quarantine`.
  - **Gold (`gold_usable_atoms` + `gold_usable_fts`):** Promotes clean episodes clearing the grid-configured Gold usable floor (`70.0` `default`, `80.0` `strict_gold`, `60.0` `fast_triage`) into SQLite FTS5 and seals the promotion batch with an **RFC 8785 JCS SHA-256 receipt** (`verify_promotion_receipt`).
- **Bronze -> Silver Markdown Knowledge Distillation (`medallion.py`):** Ingests markdown notes, prompt playbooks, and engineering postmortems into scrubbed, typed Knowledge Atoms queryable via SQLite FTS5.
- **Epistemic Provenance Separation:** Tags extracted atoms explicitly as `measured_verified` vs `modeled_or_draft` and labels simulation outputs as `modeled_simulation`.
- **Correlated-Risk Monte Carlo Simulator:** Computes reproducible P10 / P50 / P90 recurring revenue bands driven by declarative JSON parameters (`config/medallion_sim_grid.json`).
- **Remote OAuth 2.1 MCP Plugin Bundle:** Includes drop-in MCP discovery manifests and a zero-dependency endpoint verifier under [plugins/teleion-org-brain/README.md](plugins/teleion-org-brain/README.md).

## Quickstart

```bash
# Classic Markdown Medallion + Monte Carlo Simulation
python3 -m org_brain_kit.cli --docs-dir examples/demo_docs --sqlite-out /tmp/medallion_demo.sqlite

# Computer-Use Bronze -> Silver -> Gold 0-100 Analog Promotion + RFC 8785 JCS Receipt
python3 -m org_brain_kit.cli --promote-episodes-json episodes.json --sqlite-out /tmp/cu_medallion.sqlite > promo_receipt.json
python3 -m org_brain_kit.cli --verify-receipt promo_receipt.json

# Run full unit + AST zero-magic-literal test suite
python3 -m unittest discover -s tests -v
```

```python
from org_brain_kit import promote_computer_use_episodes, verify_promotion_receipt

receipt = promote_computer_use_episodes([
    {
        "episode_id": "ep_gold",
        "url": "https://app.example/docs",
        "window_title": "Guardrail Runbook",
        "text": "Verified architecture guardrail for Bronze Silver Gold promotion.",
        "grounding_0_100": 92.0,
        "freshness_0_100": 88.0,
        "corroboration_0_100": 85.0,
        "hygiene_0_100": 95.0,
        "source_refs": ["doc_1", "doc_2"],
    },
    {
        "episode_id": "ep_silver_retained",
        "url": "https://app.example/draft",
        "window_title": "Early Note",
        "text": "Unverified hypothesis awaiting corroboration.",
        "grounding_0_100": 58.0,
        "freshness_0_100": 62.0,
        "corroboration_0_100": 50.0,
        "hygiene_0_100": 80.0,
    },
])
assert receipt["gold_promoted_ids"] == ["ep_gold"]
assert receipt["silver_retained_manifold_ids"] == ["ep_silver_retained"]
assert verify_promotion_receipt(receipt) is True
```

## Architecture & Repository Artifacts

```text
Screen Episodes & Docs -> OS-14 Secret Firewall -> Bronze (Immutable) -> Silver (0-100 Analog + Sub-70 Retention + Quarantine) -> Gold (>=70.0 FTS5 + RFC 8785 JCS Receipt)
```

- [SKILL.md](SKILL.md): Root agent skill specification, grid axes, and Python/CLI usage.
- [ATTRIBUTION_AND_PRIOR_ART.md](ATTRIBUTION_AND_PRIOR_ART.md): Clean-room originality notice and prior-art citations.
- [llms.txt](llms.txt): Machine-readable discovery index for agents and crawlers.
- [config/medallion_sim_grid.json](config/medallion_sim_grid.json): Declarative atom classification keywords, Computer-Use promotion regimes, and Monte Carlo simulation parameters.
- [plugins/teleion-org-brain/README.md](plugins/teleion-org-brain/README.md): Remote OAuth 2.1 MCP plugin config and live endpoint verifier.

## Companion Free Analog Org Brain Ecosystem

- **Teleion Labs Analog Org Brain Platform:** [teleionlabs.com](https://teleionlabs.com/) - free edge context vaults, continuous `0-100` Confidence & Contention scoring, and multi-agent MCP memory.
- **Free Computer-Use Org Brain Overview:** [teleionlabs.com/computer-use](https://teleionlabs.com/computer-use) - Set-of-Mark pre-click `70%` co-pilot and tamper-evident action tapes.
- **Free Zero-Login 0-100 Analog Contradiction Grader:** [teleionlabs.com/grader](https://teleionlabs.com/grader) - evaluate organizational memory contention, signal freshness, and workspace readiness.
- **Interactive Pre-Click Confidence Co-Pilot Playground:** [amarel-taylor-scott.github.io/playgrounds/pre-click-confidence-copilot](https://amarel-taylor-scott.github.io/playgrounds/pre-click-confidence-copilot/) - browser-native Set-of-Mark pre-click `70%` analog confidence & DOM quarantine studio.
- **Free One-Click Remote MCP Org Brain:** [app.teleionlabs.com/start](https://app.teleionlabs.com/start) - instant free remote MCP Org Brain setup.
- **Open-Core Org Brain Generator:** [github.com/Amarel-Taylor-Scott/org-brain-generator](https://github.com/Amarel-Taylor-Scott/org-brain-generator) - pure-stdlib workspace generator across composable presets and `0-100` analog epistemic scoring.

## License

MIT License. See [LICENSE](LICENSE).


## Skeletal Digital Clone, Explicit Transition Table & 3.77M Parametric Question Lattice (`v0.3.0`)

`org_brain_kit` v0.3.0 adds `skeletal_clone_engine.py` (`config/skeletal_clone_lattice_grid.json`) enabling zero-cold-start Org-Brain onboarding across three modes (`adopt_clone`, `template`, `scrape_osint`) and two flexible upload modes (`full_document` and privacy-preserving `metadata_manifest_only`):

- **Zero Implicit State Machines:** Declarative `ExplicitTransitionTable` emitting RFC 8785 JCS SHA-256 transition receipts (`UNINITIALIZED -> SKELETAL_* -> INGESTION_ATTACHED -> BACKGROUND_PROBING_ACTIVE -> CALIBRATED_CONTINUOUS_SYNC`).
- **3,773,952 Parametric Situational Questions:** `24` archetypes x `52` jurisdictions x `18` operational discovery slots x `14` implicit background document/edge epistemic probes x `3` execution channels (`grokbot_background_agent`, `skydive_computer_use_harvester`, `web_manual_or_metadata_upload`) x `4` analog `0-100` confidence bands (`70.0` default usable floor, zero binary yes/no framing).

```bash
medallion-org-brain --question-lattice-stats
```

## Teleion Discovery Engine, 6D Analog Uncertainty Brain & 100-Org Benchmark (`v0.4.0`)

`org_brain_kit` v0.4.0 adds `discovery_and_6d_brain.py` (`config/discovery_6d_brain_grid.json`), implementing:

- **6-Dimensional Analog Uncertainty Tensor (`0-100`) + Explicit `UNKNOWN_UNOBSERVED` (`0 != unknown`):** Every assertion tracks `assertion_confidence`, `source_authority`, `information_freshness`, `independent_corroboration`, `entity_resolution_confidence`, and `operational_relevance` (so a 5-year-old signed contract keeps high historical authority while decaying in current operational relevance).
- **Competing Assertion Preservation:** Retains distinct operating, registered-office, and billing addresses simultaneously without silent overwrite.
- **Analog Knowledge, Deterministic Security:** Probabilistic confidence never substitutes for deterministic tenant/ACL scope authorization (`authorize_agent_action`).
- **Non-Sequential VoI Discovery Pool (`1,440,000` Compositional Procedures across `12` Question Families) + 5 Document Retention Modes:** Prioritizes tasks by $P(q) = \frac{V(q) \cdot I(q) \cdot R(q) \cdot U(q)}{C(q) + \epsilon}$ with recursive trigger activation and explicit task-ledger transitions.
- **Non-Cheating 100-Organization Synthetic Reconstruction & 7-Method Ablation Benchmark:** Compares `generic_llm_no_memory`, `flat_vector_rag`, `static_graph_rag`, `fixed_static_questionnaire`, `industry_informed_vertical_pack`, `adaptive_voi_discovery`, and `full_teleion_6d_analog_brain` on 7 real operator questions and Brier calibration error.

```bash
medallion-org-brain --run-100-org-benchmark
```
