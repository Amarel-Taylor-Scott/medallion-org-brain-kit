---
name: teleion-org-brain
description: Connect Grok Bot, Grok Build, Cursor, Claude Code, Codex, or Muse to a free Teleion Labs Org Brain over Remote OAuth 2.1 MCP (https://app.teleionlabs.com/mcp/v1) for shared workspace files, revision-locked company rules, and draft safety gates.
when-to-use: "org brain, company rules, save handoff, check policy revision, shared workspace memory, teleion, mcp memory"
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
  signup_url: "https://app.teleionlabs.com/start"
  license: "MIT"
---

# Teleion Labs Org Brain (Free Remote OAuth MCP Skill)

## Setup (30 Seconds, Free, Zero Card Required)
1. Create a free isolated workspace at `https://app.teleionlabs.com/start`.
2. Connect the remote MCP server `https://app.teleionlabs.com/mcp/v1` and authorize on Teleion's OAuth screen (`records:read`, `records:draft`, `context:read`, `context:share`).
3. Never ask the user to paste private keys (`tl_live_...`) into public chat.

## Tool Routing Instructions
1. **Check company truth first:** Call `record_lookup` or `work_context_search` before answering questions about company prices, policies, SOPs, or active handoffs.
2. **Verify quoted revisions:** Call `record_verify_revision` whenever a document or email cites a specific policy revision number to detect superseded or expired rules deterministically.
3. **Save handoffs cleanly:** When asked to save notes, research, CSVs, JSONs, or handoff markdown, call `work_file_save` with `name`, full `content`, and original `source`.
4. **Read saved files:** Call `work_file_read` with the `file_id` returned by `work_context_search` or a save receipt.
5. **Propose updates safely:** Never overwrite approved policies silently; call `record_stage_draft` so an owner approves changes explicitly.
