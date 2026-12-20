# Teleion Labs Org Brain Plugin for Grok Bot (Free)

Connect **Grok Bot** (plus Muse, Claude Code, Codex, or Cursor) to a free **Teleion Labs Org Brain** over Remote OAuth 2.1 MCP in 30 seconds, with zero card required.

## Quick Start (Free, Zero Local Install)
1. **Create your free workspace:** Visit [app.teleionlabs.com/start](https://app.teleionlabs.com/start) and enter your name and email.
2. **Connect Grok Bot in 1 click:** Click **Open Grok Bot** on the ready screen, or paste the remote MCP endpoint `https://app.teleionlabs.com/mcp/v1` into Grok Bot's MCP settings and authorize via Teleion's OAuth screen.
3. **Install the Skill (Optional):** Copy `SKILL.md` into your Grok Bot / agent skills folder so your bot automatically knows when to save handoffs (`work_file_save`), search shared notes (`work_context_search`), and verify company rules (`record_lookup`, `record_verify_revision`).

## Included Files
- `SKILL.md`: Drop-in instruction skill for Grok Bot, Claude Code, Codex, and Cursor.
- `mcp.json`: Standard MCP client configuration for `https://app.teleionlabs.com/mcp/v1` (OAuth 2.1 Streamable HTTP) and `https://app.teleionlabs.com/mcp` (public reference).
- `grokbot-plugin.json`: Machine-readable manifest listing all `9` verified workspace tools and OAuth discovery endpoints.
- `verify_teleion_grokbot.py`: Zero-dependency Python verifier (`python3 verify_teleion_grokbot.py`).

## Verified Live Endpoints
- Homepage: `https://teleionlabs.com/`
- Free Signup: `https://app.teleionlabs.com/start`
- Grok Bot Workspace Console: `https://app.teleionlabs.com/grokbot`
- Authenticated Remote MCP: `https://app.teleionlabs.com/mcp/v1` (`9` workspace tools)
- Public Reference MCP: `https://app.teleionlabs.com/mcp` (`7` read-only audit tools)
- License: MIT
