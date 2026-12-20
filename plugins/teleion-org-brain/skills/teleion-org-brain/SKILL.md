---
name: teleion-org-brain
description: Give Grok Bot, Cursor, Claude Code, Codex, and Muse a shared Org Brain powered by a live vector database and graph database over Remote OAuth 2.1 MCP (https://app.teleionlabs.com/mcp/v1).
when-to-use: "org brain, vector database, graph database, knowledge graph, save handoff, shared workspace memory, teleion, mcp memory"
allowed-tools:
  - "mcp__teleion-org-brain__work_file_save"
  - "mcp__teleion-org-brain__work_file_read"
  - "mcp__teleion-org-brain__work_context_share"
  - "mcp__teleion-org-brain__work_context_search"
  - "mcp__teleion-org-brain__record_lookup"
  - "mcp__teleion-org-brain__record_verify_revision"
  - "mcp__teleion-org-brain__record_list_active"
  - "mcp__teleion-org-brain__record_template_blueprint"
  - "mcp__teleion-org-brain__record_stage_draft"
user-invocable: true
metadata:
  author: "Teleion Labs"
  homepage: "https://teleionlabs.com/"
  signup_url: "https://app.teleionlabs.com/grokbot"
  sandbox_url: "https://teleion-dual-north-star.ta-amps.workers.dev/try-org-brain"
  templates_url: "https://teleion-dual-north-star.ta-amps.workers.dev/templates"
  license: "MIT"
---

# Teleion Labs Org Brain (Vector + Graph Database MCP Skill)

## Setup (Free, 30 Seconds, Nothing to Install)
1. Create a free isolated Org Brain in 1 click at `https://app.teleionlabs.com/grokbot` (no card or email required).
2. Connect the remote MCP server `https://app.teleionlabs.com/mcp/v1` and authorize via Teleion's OAuth screen.
3. Never ask users to paste private API keys into public chat.

## How Agents Should Use the Org Brain
1. **Search connected workspace memory first:** Call `work_context_search` or `record_lookup` to pull relevant notes, files, project context, and connected relationships from the vector and graph layers before starting new work.
2. **Save files and handoffs cleanly:** When asked to store notes, research, briefs, CSVs, JSONs, or session handoffs, call `work_file_save` with clear titles, full content, and source references so any connected agent can pick up right where you left off.
3. **Read full workspace files:** Call `work_file_read` with the `file_id` returned from search or a save receipt.
4. **Share cross-agent context:** Call `work_context_share` to link related project notes, findings, and decisions into the shared workspace graph.
5. **Load reusable templates & stage updates:** Use `record_template_blueprint` for structured workspace templates and `record_stage_draft` when preparing structured updates for review.
