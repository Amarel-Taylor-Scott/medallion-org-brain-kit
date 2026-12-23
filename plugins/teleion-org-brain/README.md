# Teleion Org Brain

Your Org Brain is a combined graph and vector database that supercharges your bots and agents. More value, faster answers, smarter responses, from the first day.

## Start

1. Install this plugin and connect. A page of Teleion Labs opens and asks for your key.
2. No Org Brain yet? Start at https://teleionlabs.com/brain.
3. Ask: "How long is one of our quotes good for?"

One price: $49 a month. Customer support. 30-day refund, no questions asked.

## The files

- `plugin.json` and `mcp.json`: the names of the [Agent Plugins](https://agent-plugins.org/specification) format, which Grok Build and Cursor read.
- `.mcp.json`: the same address under the name that Claude Code reads.
- `skills/org-brain/SKILL.md`: tells an assistant when to ask your Org Brain.
- `verify_teleion_grokbot.py`: checks from your own machine that the address and its sign-in answer. It needs only Python and no key.

## What it connects to

One address, `https://app.teleionlabs.com/mcp/v1`, with a sign-in (OAuth 2.1 with PKCE). The plugin holds no key, starts no program by itself and has no hooks.

It can look things up, save what you tell it, and save and read files. It has no tool that deletes, sends messages or pays.

Help: https://teleionlabs.com/support. Privacy: https://teleionlabs.com/brain/privacy. Security reports: security@teleionlabs.com.

License: MIT.
