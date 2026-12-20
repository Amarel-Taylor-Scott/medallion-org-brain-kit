# medallion-org-brain-kit

Stdlib-only reference implementation of a **Bronze -> Silver -> Gold Knowledge Medallion** (local SQLite FTS5 + automatic secret/email scrubbing + typed Knowledge Atoms + evidence grading) paired with a **Seeded Monte Carlo Recurring Growth Simulator** using correlated trial-level execution risk.

## Features
- **Bronze -> Silver Knowledge Distillation:** Turns markdown notes, prompt playbooks, and agent postmortems into scrubbed, typed Knowledge Atoms queryable via SQLite FTS5.
- **Zero-Secret Hygiene:** Automatically redacts Bearer tokens, API keys, and emails before indexing.
- **Correlated-Risk Monte Carlo Simulator:** Models realistic P10 / P50 / P90 recurring revenue bands with explicit `modeled_simulation` tagging.

## Quickstart
```bash
python3 -m org_brain_kit.cli --docs-dir examples/demo_docs --sqlite-out /tmp/medallion_demo.sqlite
python3 -m unittest discover -s tests -v
```

## Live Hosted Sandbox & Architecture

Explore the hosted multi-agent org-brain environment and reference architecture behind this kit:

```text
Markdown & Postmortems -> Secret/PII Scrubber -> Bronze/Silver SQLite FTS5 -> Gold Knowledge Atoms -> Monte Carlo Growth Bands
```

- **Launch Live Sandbox:** [app.teleionlabs.com](https://app.teleionlabs.com) - interactive hosted workspace for testing org-brain retrieval, typed knowledge distillation, and agent workflows.
- **Platform Architecture & Docs:** [teleionlabs.com](https://teleionlabs.com) - overview of the managed Teleion multi-agent knowledge and orchestration stack.
- **Public Benchmarks & Portfolio:** [benchmarks.teleionlabs.com/portfolio/](https://benchmarks.teleionlabs.com/portfolio/) - reproducible evaluation results, system metrics, and engineering portfolio.

---

## Ecosystem & Related Work

Built as part of the open tooling suite by **Taylor Amarel** / **Teleion Labs**:

- **Hosted Multi-Agent Org-Brain:** [teleionlabs.com](https://teleionlabs.com)
- **Public Benchmarks & Portfolio:** [benchmarks.teleionlabs.com/portfolio/](https://benchmarks.teleionlabs.com/portfolio/)
- **AI Prompting & Workflows Newsletter:** [luxeprompting.com](https://luxeprompting.com)

Licensed under the [MIT License](LICENSE).
