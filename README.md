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

---

## Ecosystem & Related Work

Built as part of the open tooling suite by **Taylor Amarel** / **Teleion Labs**:

- **Hosted Multi-Agent Org-Brain:** [teleionlabs.com](https://teleionlabs.com)
- **Public Benchmarks & Portfolio:** [benchmarks.teleionlabs.com/portfolio/](https://benchmarks.teleionlabs.com/portfolio/)
- **AI Prompting & Workflows Newsletter:** [luxeprompting.com](https://luxeprompting.com)
- **Company & Market Research Briefings:** [lotsofcompanies.com](https://lotsofcompanies.com)

Licensed under the [MIT License](LICENSE).
