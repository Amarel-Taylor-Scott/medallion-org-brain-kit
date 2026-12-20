"""Bronze -> Silver -> Gold local SQLite FTS5 Knowledge Medallion + Monte Carlo Scale Simulator."""
from __future__ import annotations

import hashlib
import random
import re
import sqlite3
from pathlib import Path
from typing import Any

EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
SECRET_RE = re.compile(r"(?:bearer\s+[A-Za-z0-9._-]+|ghp_[A-Za-z0-9]{16,}|sk-[A-Za-z0-9]{16,})", re.IGNORECASE)


def scrub_text(raw: str) -> str:
    s = (raw or "").replace(chr(8212), " - ")
    s = SECRET_RE.sub("[REDACTED_TOKEN]", s)
    return EMAIL_RE.sub("[REDACTED_EMAIL]", s).strip()


def extract_medallion_sqlite(docs_dir: Path, sqlite_out: Path, grid: dict[str, Any]) -> dict[str, Any]:
    """Ingest markdown docs into Bronze -> Silver FTS5 Knowledge Atoms with automatic secret redaction."""
    atoms: list[dict[str, Any]] = []
    for p in sorted(docs_dir.rglob("*.md")):
        raw = p.read_text(encoding="utf-8", errors="replace")
        clean = scrub_text(raw)
        low = clean.lower()
        best_type = "architecture_and_engine"
        best_hits = 0
        for tid, kws in grid.get("atom_types", {}).items():
            hits = sum(1 for kw in kws if str(kw).lower() in low)
            if hits > best_hits:
                best_hits = hits
                best_type = str(tid)
        key = hashlib.sha256(str(p).encode("utf-8")).hexdigest()[:16]
        evidence = "measured_verified" if ("verified" in low or "measured" in low) else "modeled_or_draft"
        atoms.append(
            {
                "atom_key": key,
                "atom_type": best_type,
                "evidence_label": evidence,
                "title": p.stem.replace("_", " ").replace("-", " "),
                "excerpt": " ".join(clean.split())[:320],
                "source_name": p.name,
            }
        )

    sqlite_out.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(sqlite_out))
    try:
        conn.execute(
            "CREATE TABLE IF NOT EXISTS silver_atoms (atom_key TEXT PRIMARY KEY, atom_type TEXT, evidence_label TEXT, title TEXT, excerpt TEXT, source_name TEXT)"
        )
        conn.execute("DROP TABLE IF EXISTS silver_atoms_fts")
        conn.execute("CREATE VIRTUAL TABLE silver_atoms_fts USING fts5(atom_key UNINDEXED, atom_type, title, excerpt)")
        conn.execute("DELETE FROM silver_atoms")
        conn.executemany(
            "INSERT OR REPLACE INTO silver_atoms VALUES (?, ?, ?, ?, ?, ?)",
            [(a["atom_key"], a["atom_type"], a["evidence_label"], a["title"], a["excerpt"], a["source_name"]) for a in atoms],
        )
        conn.executemany(
            "INSERT INTO silver_atoms_fts VALUES (?, ?, ?, ?)",
            [(a["atom_key"], a["atom_type"], a["title"], a["excerpt"]) for a in atoms],
        )
        conn.commit()
    finally:
        conn.close()
    return {"atoms_count": len(atoms), "sqlite_path": str(sqlite_out), "atoms": atoms}


def simulate_recurring_growth(
    monthly_new_customers_tri: list[float],
    arpu_usd: float,
    monthly_churn: float,
    grid: dict[str, Any],
) -> dict[str, Any]:
    """Seeded Monte Carlo recurring revenue simulator with correlated trial-level execution risk."""
    cfg = grid["simulation"]
    rng = random.Random(int(cfg["seed"]))
    trials = int(cfg["trials"])
    horizon = int(cfg["horizon_months"])
    reg_lo, reg_mode, reg_hi = [float(x) for x in cfg["regime_tri"]]
    cost_mo = float(cfg["monthly_cost_usd"])

    m_end_mrr: list[float] = []
    cum_net: list[float] = []
    for _ in range(trials):
        regime = rng.triangular(reg_lo, reg_hi, reg_mode)
        cust = 0.0
        net = 0.0
        for _m in range(horizon):
            adds = rng.triangular(
                float(monthly_new_customers_tri[0]),
                float(monthly_new_customers_tri[2]),
                float(monthly_new_customers_tri[1]),
            ) * regime
            cust = max(0.0, cust * (1.0 - monthly_churn) + adds)
            mrr = cust * arpu_usd
            net += mrr - cost_mo
        m_end_mrr.append(cust * arpu_usd)
        cum_net.append(net)

    m_end_mrr.sort()
    cum_net.sort()
    p10 = m_end_mrr[int(0.10 * (trials - 1))]
    p50 = m_end_mrr[int(0.50 * (trials - 1))]
    p90 = m_end_mrr[int(0.90 * (trials - 1))]
    return {
        "evidence_label": "modeled_simulation",
        "trials": trials,
        "horizon_months": horizon,
        "end_mrr_p10_usd": round(p10, 2),
        "end_mrr_p50_usd": round(p50, 2),
        "end_mrr_p90_usd": round(p90, 2),
        "cum_net_profit_p50_usd": round(cum_net[int(0.50 * (trials - 1))], 2),
    }
