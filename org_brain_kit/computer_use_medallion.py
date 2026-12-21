"""Computer-Use Bronze -> Silver -> Gold 0-100 analog screen-episode promotion pipeline with RFC 8785 JCS receipts."""

from __future__ import annotations

import json
import re
import sqlite3
from pathlib import Path
from typing import Any, Dict, List, Mapping, Optional, Sequence

from .jcs import jcs_sha256, verify_jcs_receipt


class MedallionPromotionError(ValueError):
    """Raised when the medallion promotion grid, regime, or episode input is invalid."""


def default_grid_path() -> Path:
    pkg = Path(__file__).resolve().parent / "data" / "medallion_sim_grid.json"
    if pkg.is_file():
        return pkg
    return Path(__file__).resolve().parent.parent / "config" / "medallion_sim_grid.json"


def load_medallion_grid(path: Optional[str | Path] = None) -> Dict[str, Any]:
    """Load the declarative Medallion Org Brain configuration grid."""
    target = default_grid_path() if path is None else Path(path)
    data = json.loads(target.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or "computer_use_medallion" not in data:
        raise MedallionPromotionError(f"Grid at {target} missing 'computer_use_medallion' section")
    return data


def _clamp(value: float, low: float, high: float) -> float:
    if value < low:
        return low
    if value > high:
        return high
    return value


def _scrub_os14(raw: str, scrub_specs: Sequence[Mapping[str, Any]]) -> str:
    text = str(raw or "")
    for spec in scrub_specs:
        text = re.sub(str(spec["regex"]), str(spec["replacement"]), text)
    return text.strip()


def _detect_pattern_ids(text: str, specs: Sequence[Mapping[str, Any]]) -> List[str]:
    hits: List[str] = []
    if not text:
        return hits
    for spec in specs:
        rx = re.compile(str(spec["regex"]), re.IGNORECASE)
        if rx.search(text):
            hits.append(str(spec["id"]))
    return hits


def _classify_atom_type(low_text: str, atom_types: Mapping[str, Sequence[str]]) -> str:
    best_type = "architecture_and_engine"
    best_hits = 0
    for tid, keywords in atom_types.items():
        hits = sum(1 for kw in keywords if str(kw).lower() in low_text)
        if hits > best_hits:
            best_hits = hits
            best_type = str(tid)
    return best_type


def _resolve_axis(
    episode: Mapping[str, Any],
    key: str,
    defaults: Mapping[str, Any],
    scale_max: float,
) -> float:
    raw = episode.get(f"{key}_0_100")
    if raw is None:
        axes = episode.get("analog_axes")
        if isinstance(axes, Mapping):
            raw = axes.get(key)
    if raw is None:
        raw = defaults[key]
    return _clamp(float(raw), 0.0, scale_max)


def _persist_medallion_sqlite(
    sqlite_out: Path,
    bronze_rows: Sequence[Mapping[str, Any]],
    silver_rows: Sequence[Mapping[str, Any]],
    gold_rows: Sequence[Mapping[str, Any]],
) -> None:
    sqlite_out.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(sqlite_out))
    try:
        conn.execute(
            "CREATE TABLE IF NOT EXISTS bronze_episodes ("
            "episode_key TEXT PRIMARY KEY, episode_id TEXT, bronze_sha256 TEXT, "
            "url TEXT, window_title TEXT, scrubbed_excerpt TEXT)"
        )
        conn.execute(
            "CREATE TABLE IF NOT EXISTS silver_manifold ("
            "episode_key TEXT PRIMARY KEY, episode_id TEXT, atom_type TEXT, "
            "tier TEXT, analog_confidence_0_100 REAL, gold_usable_floor_0_100 REAL, "
            "retention_reason TEXT, stealth_flags_json TEXT, handoff_flags_json TEXT, "
            "scrubbed_excerpt TEXT)"
        )
        conn.execute(
            "CREATE TABLE IF NOT EXISTS gold_usable_atoms ("
            "episode_key TEXT PRIMARY KEY, episode_id TEXT, atom_type TEXT, "
            "analog_confidence_0_100 REAL, url TEXT, title TEXT, excerpt TEXT, bronze_sha256 TEXT)"
        )
        conn.execute("DROP TABLE IF EXISTS gold_usable_fts")
        conn.execute(
            "CREATE VIRTUAL TABLE gold_usable_fts USING fts5("
            "episode_key UNINDEXED, atom_type, title, excerpt)"
        )
        conn.execute("DELETE FROM bronze_episodes")
        conn.execute("DELETE FROM silver_manifold")
        conn.execute("DELETE FROM gold_usable_atoms")
        conn.executemany(
            "INSERT OR REPLACE INTO bronze_episodes VALUES (?, ?, ?, ?, ?, ?)",
            [
                (
                    r["episode_key"],
                    r["episode_id"],
                    r["bronze_sha256"],
                    r["url"],
                    r["window_title"],
                    r["scrubbed_excerpt"],
                )
                for r in bronze_rows
            ],
        )
        conn.executemany(
            "INSERT OR REPLACE INTO silver_manifold VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            [
                (
                    r["episode_key"],
                    r["episode_id"],
                    r["atom_type"],
                    r["tier"],
                    float(r["analog_confidence_0_100"]),
                    float(r["gold_usable_floor_0_100"]),
                    r["retention_reason"],
                    json.dumps(r["stealth_flags"]),
                    json.dumps(r["handoff_flags"]),
                    r["scrubbed_excerpt"],
                )
                for r in silver_rows
            ],
        )
        conn.executemany(
            "INSERT OR REPLACE INTO gold_usable_atoms VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
            [
                (
                    r["episode_key"],
                    r["episode_id"],
                    r["atom_type"],
                    float(r["analog_confidence_0_100"]),
                    r["url"],
                    r["title"],
                    r["scrubbed_excerpt"],
                    r["bronze_sha256"],
                )
                for r in gold_rows
            ],
        )
        conn.executemany(
            "INSERT INTO gold_usable_fts VALUES (?, ?, ?, ?)",
            [
                (r["episode_key"], r["atom_type"], r["title"], r["scrubbed_excerpt"])
                for r in gold_rows
            ],
        )
        conn.commit()
    finally:
        conn.close()


def promote_computer_use_episodes(
    episodes: Sequence[Mapping[str, Any]],
    *,
    sqlite_out: Optional[str | Path] = None,
    grid: Optional[Mapping[str, Any]] = None,
    regime: Optional[str] = None,
    gold_floor_override: Optional[float] = None,
) -> Dict[str, Any]:
    """Run Bronze -> Silver -> Gold 0-100 analog promotion for Computer-Use screen episodes.

    Promotes clean episodes meeting the Gold usable floor (default 70.0 / 100) into
    ``gold_usable``, retains sub-floor clean evidence in ``silver_retained_manifold``
    (never silently dropping emerging signals), quarantines stealth-DOM or operator-handoff
    episodes in ``silver_quarantine``, and seals the report with RFC 8785 JCS SHA-256.
    """
    active_grid = load_medallion_grid() if grid is None else grid
    cu = active_grid["computer_use_medallion"]
    regimes = cu["regimes"]
    selected_regime = str(cu["default_regime"]) if regime is None else str(regime)
    if selected_regime not in regimes:
        raise MedallionPromotionError(
            f"Unknown regime {selected_regime!r}; available: {sorted(regimes.keys())}"
        )

    regime_cfg = regimes[selected_regime]
    bounds = cu["bounds"]
    scale_max = float(cu["scale_max"])
    round_digits = int(cu["round_digits"])
    hex_len = int(cu["sha256_hex_length"])
    short_len = int(cu["short_key_hex_length"])
    max_excerpt = int(cu["max_excerpt_chars"])
    stealth_penalty = float(cu["stealth_injection_penalty_0_100"])

    gold_bounds = bounds["gold_usable_floor_0_100"]
    raw_gold_floor = (
        float(regime_cfg["gold_usable_floor_0_100"])
        if gold_floor_override is None
        else float(gold_floor_override)
    )
    gold_floor = round(
        _clamp(raw_gold_floor, float(gold_bounds[0]), float(gold_bounds[1])),
        round_digits,
    )
    quarantine_bounds = bounds["quarantine_floor_0_100"]
    quarantine_floor = round(
        _clamp(
            float(regime_cfg["quarantine_floor_0_100"]),
            float(quarantine_bounds[0]),
            float(quarantine_bounds[1]),
        ),
        round_digits,
    )
    min_corroboration = int(regime_cfg["min_corroborating_signals"])

    weights = cu["axis_weights"]
    w_grounding = float(weights["grounding"])
    w_freshness = float(weights["freshness"])
    w_corroboration = float(weights["corroboration"])
    w_hygiene = float(weights["hygiene"])
    weight_total = w_grounding + w_freshness + w_corroboration + w_hygiene

    default_axes = cu["default_axis_scores"]
    stealth_specs = cu["stealth_injection_patterns"]
    handoff_specs = cu["handoff_patterns"]
    scrub_specs = cu["scrub_patterns"]
    atom_types = active_grid.get("atom_types", {})

    bronze_rows: List[Dict[str, Any]] = []
    silver_rows: List[Dict[str, Any]] = []
    gold_rows: List[Dict[str, Any]] = []
    silver_retained_ids: List[str] = []
    quarantined_ids: List[str] = []
    gold_ids: List[str] = []

    for idx, ep in enumerate(episodes):
        if not isinstance(ep, Mapping):
            raise MedallionPromotionError(f"Episode at index {idx} must be a mapping")
        episode_id = str(ep.get("episode_id") or f"ep_{idx}")
        url = _scrub_os14(str(ep.get("url") or ""), scrub_specs)
        window_title = _scrub_os14(str(ep.get("window_title") or episode_id), scrub_specs)

        raw_parts = [
            str(ep.get("dom_html") or ""),
            str(ep.get("accessibility_text") or ""),
            str(ep.get("text") or ""),
        ]
        raw_combined = "\n".join(part for part in raw_parts if part)
        scrubbed_combined = _scrub_os14(raw_combined, scrub_specs)
        scrubbed_excerpt = " ".join(scrubbed_combined.split())[:max_excerpt]

        stealth_flags = _detect_pattern_ids(raw_combined, stealth_specs)
        handoff_flags = _detect_pattern_ids(raw_combined, handoff_specs)
        explicit_handoff = bool(ep.get("human_handoff_required", False))
        if explicit_handoff and "explicit_human_handoff_flag" not in handoff_flags:
            handoff_flags.append("explicit_human_handoff_flag")
        human_handoff_required = bool(handoff_flags)

        bronze_digest = jcs_sha256(
            {
                "episode_id": episode_id,
                "url": url,
                "window_title": window_title,
                "scrubbed_excerpt": scrubbed_excerpt,
            },
            grid=active_grid,
        )[:hex_len]
        episode_key = bronze_digest[:short_len]

        s_grounding = _resolve_axis(ep, "grounding", default_axes, scale_max)
        s_freshness = _resolve_axis(ep, "freshness", default_axes, scale_max)
        s_corroboration = _resolve_axis(ep, "corroboration", default_axes, scale_max)
        s_hygiene = _resolve_axis(ep, "hygiene", default_axes, scale_max)

        base_confidence = (
            (w_grounding * s_grounding)
            + (w_freshness * s_freshness)
            + (w_corroboration * s_corroboration)
            + (w_hygiene * s_hygiene)
        ) / weight_total

        if human_handoff_required:
            analog_confidence = 0.0
        else:
            penalty = stealth_penalty if stealth_flags else 0.0
            analog_confidence = round(
                _clamp(base_confidence - penalty, 0.0, scale_max),
                round_digits,
            )

        raw_refs = ep.get("source_refs")
        if isinstance(raw_refs, Sequence) and not isinstance(raw_refs, (str, bytes)):
            corroborating_count = len(raw_refs)
        else:
            corroborating_count = int(ep.get("corroborating_signals", 1))

        atom_type = _classify_atom_type(scrubbed_combined.lower(), atom_types)
        margin_vs_gold = round(analog_confidence - gold_floor, round_digits)

        if human_handoff_required or stealth_flags or analog_confidence < quarantine_floor:
            tier = "silver_quarantine"
            promoted = False
            if human_handoff_required:
                retention_reason = "operator_handoff_required"
            elif stealth_flags:
                retention_reason = "dom_stealth_injection_detected"
            else:
                retention_reason = "below_quarantine_floor"
            quarantined_ids.append(episode_id)
        elif analog_confidence >= gold_floor and corroborating_count >= min_corroboration:
            tier = "gold_usable"
            promoted = True
            retention_reason = "promoted_meets_gold_usable_floor"
            gold_ids.append(episode_id)
        else:
            tier = "silver_retained_manifold"
            promoted = False
            retention_reason = (
                "sub_floor_retained_in_silver_manifold"
                if analog_confidence < gold_floor
                else "awaiting_corroboration_in_silver_manifold"
            )
            silver_retained_ids.append(episode_id)

        bronze_row = {
            "episode_key": episode_key,
            "episode_id": episode_id,
            "bronze_sha256": bronze_digest,
            "url": url,
            "window_title": window_title,
            "scrubbed_excerpt": scrubbed_excerpt,
        }
        bronze_rows.append(bronze_row)

        silver_row = {
            "episode_key": episode_key,
            "episode_id": episode_id,
            "bronze_sha256": bronze_digest,
            "atom_type": atom_type,
            "title": window_title,
            "url": url,
            "tier": tier,
            "promoted_to_gold": promoted,
            "analog_confidence_0_100": analog_confidence,
            "gold_usable_floor_0_100": gold_floor,
            "confidence_margin_vs_gold": margin_vs_gold,
            "corroborating_signals": corroborating_count,
            "retention_reason": retention_reason,
            "human_handoff_required": human_handoff_required,
            "stealth_flags": stealth_flags,
            "handoff_flags": handoff_flags,
            "scrubbed_excerpt": scrubbed_excerpt,
        }
        silver_rows.append(silver_row)
        if promoted:
            gold_rows.append(silver_row)

    sqlite_written = ""
    if sqlite_out is not None:
        out_path = Path(sqlite_out)
        _persist_medallion_sqlite(out_path, bronze_rows, silver_rows, gold_rows)
        sqlite_written = str(out_path)

    body: Dict[str, Any] = {
        "schema_id": str(cu["receipt_schema_id"]),
        "grid_schema_id": str(active_grid["schema_id"]),
        "regime": selected_regime,
        "gold_usable_floor_0_100": gold_floor,
        "quarantine_floor_0_100": quarantine_floor,
        "min_corroborating_signals": min_corroboration,
        "bronze_ingested_count": len(bronze_rows),
        "silver_total_count": len(silver_rows),
        "gold_promoted_count": len(gold_rows),
        "silver_retained_manifold_count": len(silver_retained_ids),
        "silver_quarantine_count": len(quarantined_ids),
        "gold_promoted_ids": gold_ids,
        "silver_retained_manifold_ids": silver_retained_ids,
        "silver_quarantine_ids": quarantined_ids,
        "sqlite_path": sqlite_written,
        "records": silver_rows,
    }
    receipt_sha = jcs_sha256(body, grid=active_grid)[:hex_len]
    return {**body, "receipt_sha256": receipt_sha}


def verify_promotion_receipt(
    receipt: Mapping[str, Any],
    *,
    grid: Optional[Mapping[str, Any]] = None,
) -> bool:
    """Return True iff the promotion receipt matches its embedded RFC 8785 JCS SHA-256 digest."""
    active_grid = load_medallion_grid() if grid is None else grid
    return verify_jcs_receipt(receipt, hash_field="receipt_sha256", grid=active_grid)
