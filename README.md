# medallion-org-brain-kit

Pure-stdlib Python 3.10+ reference implementation of a **Bronze -> Silver -> Gold Org Brain Knowledge Medallion** (local SQLite FTS5 indexing, automatic secret/email scrubbing, typed Context Signals / Knowledge Atoms, and explicit epistemic provenance labels) paired with a **Seeded Monte Carlo Recurring Growth Simulator** and a ready-to-connect Remote OAuth 2.1 MCP plugin bundle.

## Key Capabilities

- **Bronze -> Silver Knowledge Distillation:** Ingests raw markdown notes, prompt playbooks, and engineering postmortems into scrubbed, typed Knowledge Atoms and Context Signals queryable via local SQLite FTS5.
- **Zero-Secret Hygiene Firewall:** Automatically redacts Bearer tokens, GitHub/API keys, email addresses, and non-ASCII punctuation before indexing.
- **Epistemic Provenance Separation:** Tags extracted atoms explicitly as `measured_verified` vs `modeled_or_draft` and labels simulation outputs as `modeled_simulation` so synthetic projections never masquerade as empirical telemetry.
- **Correlated-Risk Monte Carlo Simulator:** Computes reproducible P10 / P50 / P90 recurring revenue bands driven by declarative JSON parameters (`config/medallion_sim_grid.json`).
- **Remote OAuth 2.1 MCP Plugin Bundle:** Includes drop-in MCP discovery manifests and a zero-dependency endpoint verifier under [plugins/teleion-org-brain/README.md](plugins/teleion-org-brain/README.md).

## Quickstart

```bash
python3 -m org_brain_kit.cli --docs-dir examples/demo_docs --sqlite-out /tmp/medallion_demo.sqlite
python3 -m unittest discover -s tests -v
```

## Architecture & Repository Artifacts

```text
Markdown & Postmortems -> Secret/PII Firewall -> Bronze/Silver SQLite FTS5 -> Typed Context Signals -> Seeded Monte Carlo Growth Bands
```

- [SKILL.md](SKILL.md): Root agent skill specification, grid axes, and Python/CLI usage.
- [ATTRIBUTION_AND_PRIOR_ART.md](ATTRIBUTION_AND_PRIOR_ART.md): Clean-room originality notice and prior-art citations.
- [llms.txt](llms.txt): Machine-readable discovery index for agents and crawlers.
- [config/medallion_sim_grid.json](config/medallion_sim_grid.json): Declarative atom classification keywords and Monte Carlo simulation parameters.
- [plugins/teleion-org-brain/README.md](plugins/teleion-org-brain/README.md): Remote OAuth 2.1 MCP plugin config and live endpoint verifier.

## Companion Analog Org Brain Ecosystem

- **Teleion Labs Analog Org Brain Platform:** [teleionlabs.com](https://teleionlabs.com/) - managed edge context vaults, continuous `0-100` Confidence & Contention scoring, and multi-agent MCP memory.
- **Org Brain Readiness & Contention Grader:** [app.teleionlabs.com/grader](https://app.teleionlabs.com/grader) - evaluate organizational memory contention, signal freshness, and workspace readiness.
- **Plans & Value-Metric Packaging:** [app.teleionlabs.com/pricing](https://app.teleionlabs.com/pricing) - Free Sandbox, Pro, Team, and Multi-Client Agency vaults indexed by Weighted Context Signals.
- **Open-Core Org Brain Generator:** [github.com/Amarel-Taylor-Scott/org-brain-generator](https://github.com/Amarel-Taylor-Scott/org-brain-generator) - pure-stdlib workspace generator across 7 composable presets and `0-100` analog epistemic scoring.
- **Public Benchmarks & Portfolio:** [benchmarks.teleionlabs.com/portfolio](https://benchmarks.teleionlabs.com/portfolio/) - reproducible evaluation results, system metrics, and open engineering releases.

## License

MIT License. See [LICENSE](LICENSE).
