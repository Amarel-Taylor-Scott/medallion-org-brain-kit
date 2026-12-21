# Teleion Labs Org Brain Plugin for Grok Bot (Free)

Give **Grok Bot**, **Cursor (Grok Build)**, **Claude Code**, **Codex**, and **Muse** a shared **Analog Org Brain powered by a live Vector Database and Graph Database** over Remote OAuth 2.1 MCP. Ready in seconds with nothing to install locally and no card required.

## Try Live Right Now (No Signup)
- **Interactive Vector + Graph Sandbox:** [Try Org Brain Live](https://teleion-dual-north-star.ta-amps.workers.dev/try-org-brain) (`2,508` live graph nodes and `2,763` typed edges, `0` LLM tokens per retrieval)
- **5 Free Cloneable Starter Templates:** [Org Brain Starter Context Packs](https://teleion-dual-north-star.ta-amps.workers.dev/templates) (JSON graph seeds + Markdown playbooks for Agency Ops, Creator Studios, Solo SaaS Builders, Storefronts, and Service Desks)

## Quick Start (Free, 30 Seconds)
1. **Create your free Org Brain in 1 click:** Visit [app.teleionlabs.com/grokbot](https://app.teleionlabs.com/grokbot), enter a workspace name, and click **Create workspace** (no card or email required).
2. **Connect Remote MCP:** Add [app.teleionlabs.com/mcp/v1](https://app.teleionlabs.com/mcp/v1) in Grok Bot, Cursor, Claude Code, or Codex and sign in via Teleion's OAuth screen.
3. **Or wire locally in 1 command:**
   ```bash
   curl -fsSL https://teleion-dual-north-star.ta-amps.workers.dev/install.sh | bash -s -- --dry-run
   ```

## Why Vector + Graph Memory
- **Semantic Vector Search:** Surface grounded Context Signals across team files, notes, docs, research, and workflows without stuffing everything into one prompt.
- **Knowledge Graph Relationships:** Follow how projects, assets, handoffs, and workflows connect across your entire organization so no session starts from scratch.
- **Shared Across Every Agent:** Connect Grok Bot, Cursor, Claude Code, Codex, and your whole team to one live workspace.

## Included Files
- `.mcp.json`: Standard Streamable HTTP MCP config targeting `/mcp/v1`.
- `plugin.json`: Plugin manifest (`v1.0.2`) referencing live OAuth 2.1 discovery and MCP endpoints.
- `skills/teleion-org-brain/SKILL.md`: Drop-in instruction skill for Grok Bot, Cursor, Claude Code, Codex, and Muse.
- `verify_teleion_grokbot.py`: Zero-dependency Python verifier (`python3 verify_teleion_grokbot.py`).

## Additional Discovery Endpoints
- Homepage: [teleionlabs.com](https://teleionlabs.com/)
- SEP-2127 Server Card: [server-card.json](https://app.teleionlabs.com/.well-known/mcp/server-card.json)
- Official MCP Registry: `com.teleionlabs.app/teleion-org-brain` (`v1.0.2`)
- License: MIT
