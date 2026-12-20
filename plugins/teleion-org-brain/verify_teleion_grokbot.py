#!/usr/bin/env python3
"""Zero-dependency verifier for Teleion Labs Grok Bot Remote OAuth MCP endpoints."""
from __future__ import annotations

import json
import sys
import urllib.error
import urllib.request

BASE = "https://app.teleionlabs.com"
UA = {"User-Agent": "Teleion-GrokBot-Plugin-Verifier/1.0"}


def get_json(path: str) -> tuple[int, dict]:
    req = urllib.request.Request(f"{BASE}{path}", headers=UA)
    with urllib.request.urlopen(req, timeout=15) as resp:
        return resp.status, json.loads(resp.read().decode("utf-8"))


def main() -> int:
    st_h, health = get_json("/health")
    st_o, oauth = get_json("/.well-known/oauth-authorization-server")
    st_r, resource = get_json("/.well-known/oauth-protected-resource")
    st_c, card = get_json("/.well-known/mcp/server-card.json")
    st_m, pub_mcp = get_json("/mcp")

    # Verify /mcp/v1 enforces Bearer OAuth challenge cleanly
    mcp_v1_challenge_ok = False
    try:
        urllib.request.urlopen(urllib.request.Request(f"{BASE}/mcp/v1", headers=UA), timeout=15)
    except urllib.error.HTTPError as err:
        mcp_v1_challenge_ok = err.code == 401 and "resource_metadata" in str(err.headers.get("WWW-Authenticate", ""))

    receipt = {
        "ok": all([
            st_h == 200 and health.get("status") == "ok",
            st_o == 200 and bool(oauth.get("registration_endpoint")),
            st_r == 200 and resource.get("resource") == f"{BASE}/mcp/v1",
            st_c == 200 and card.get("name") == "com.teleionlabs.app/teleion-org-brain",
            st_m == 200 and bool(pub_mcp.get("ok")),
            mcp_v1_challenge_ok,
        ]),
        "health_env": health.get("environment"),
        "server_card_version": card.get("version"),
        "server_card_tools_count": len(card.get("tools", [])),
        "oauth_dcr_endpoint": oauth.get("registration_endpoint"),
        "protected_resource": resource.get("resource"),
        "scopes": resource.get("scopes_supported"),
        "public_mcp_tools_count": pub_mcp.get("tools_count"),
        "mcp_v1_oauth_challenge_verified": mcp_v1_challenge_ok,
    }
    print(json.dumps(receipt, indent=2))
    return 0 if receipt["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
