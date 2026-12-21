# Attribution, Prior Art, and Originality Notice

This repository contains **original, clean-room Python standard library implementations** written for `medallion-org-brain-kit` under the MIT License ([LICENSE](LICENSE)). No third-party source code is copied or vendored into `org_brain_kit/`, `config/`, or `plugins/`.

Where data-refinement patterns, full-text indexing primitives, canonical JSON sealing, probabilistic simulation techniques, or authentication discovery protocols draw on established public scholarship or open specifications, credit is explicitly attributed below:

| Concept Used in This Project | Foundational Author(s) / Standard | Reference | How Our Implementation Differs |
| :--- | :--- | :--- | :--- |
| Medallion Multi-Hop Data Refinement (`Bronze -> Silver -> Gold`) | Modern data-lakehouse layered architecture pattern | Multi-stage ingestion, scrubbing, and typed relational promotion | Implemented purely with local Python `sqlite3` tables (`bronze_episodes`, `silver_manifold`, `gold_usable_atoms`) and FTS5 virtual indices with `0-100` analog sub-70 Silver retention and zero external dependencies. |
| JSON Canonicalization Scheme (JCS) | A. Rundgren, B. Jordan, S. Erdtman (2020) | IETF RFC 8785 (*JSON Canonicalization Scheme (JCS)*) | Pure-stdlib UTF-16 code-unit key sorting, ECMAScript number formatting, and SHA-256 receipt verification in `org_brain_kit/jcs.py`. |
| BM25 Full-Text Search & Embedded SQL | S. Robertson & H. Zaragoza (2009); D. R. Hipp | *Foundations and Trends in IR*; SQLite FTS5 | Accessed strictly through Python's bundled `sqlite3` module without vendoring SQLite C source. |
| Monte Carlo Simulation with Triangular Risk Regimes | N. Metropolis & S. Ulam (1949); D. Vose (2008) | *The Monte Carlo Method* (JASA); *Risk Analysis: A Quantitative Guide* | Seeded deterministic `random.Random` loop applying a correlated trial-level triangular execution multiplier across monthly cohorts. |
| OAuth 2.1 & Protected Resource Metadata Discovery | IETF OAuth Working Group & MCP Specification | IETF RFC 8414; IETF RFC 9728; MCP Streamable HTTP transport | Referenced declaratively in `plugins/teleion-org-brain/.mcp.json` and checked via stdlib `urllib.request` in `verify_teleion_grokbot.py`. |
| Epistemic Provenance Separation | Teleion Labs Analog Org Brain engineering hygiene | `measured_verified` vs `modeled_or_draft` / `modeled_simulation` | Mechanically labels extracted atoms and Monte Carlo quantiles so modeled projections are never conflated with measured empirical telemetry. |

## Anti-Plagiarism & Clean-Room Policy

1. **Zero copy-paste source reuse:** Every Python module in `org_brain_kit/`, `plugins/`, and `tests/` is authored from first principles using only the Python 3.10+ standard library.
2. **Explicit prior-art credit:** Foundational papers, statistical methods, and IETF/MCP standards are cited transparently whenever referenced.
3. **No deceptive endorsements:** Mentions of compatible MCP clients (such as Grok Bot, Cursor, Claude Code, Codex, or Muse) describe standard protocol interoperability and imply no third-party sponsorship or endorsement.
4. **License preservation:** Downstream redistributions must retain the root `LICENSE` copyright and permission notice.
5. **Measured vs. modeled transparency:** Outputs from `simulate_recurring_growth` always carry `"evidence_label": "modeled_simulation"` and must never be presented as audited financial actuals.

## Reporting an Attribution Issue

If any file, reference, or concept appears missing an appropriate credit or overlaps an upstream license obligation, please open an issue in the repository tracker with the file path, reference details, and suggested notice text so it can be addressed promptly.
