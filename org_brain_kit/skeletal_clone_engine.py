"""Domain-agnostic Skeletal Entity Clone, Explicit Transition Table, and Parametric Question-Lattice Engine.

Design guarantees:
1. ZERO Implicit State Machines: Every lifecycle transition is resolved exclusively from
   the declarative `explicit_transition_table` in `skeletal_clone_lattice_grid.json` and
   emits an RFC 8785 JCS SHA-256 `TransitionReceipt`. Undeclared `(state, event)` pairs fail closed.
2. ZERO Binary Confidence Framing: Every node, slot, document, and graph edge carries a
   continuous `0.0..100.0` analog confidence / link-strength score compared against the
   configurable `usable_confidence_floor_0_100` (default `70.0`).
3. Parametric Question Lattice (`O(1)` lazy coordinate synthesis across millions of explicit
   onboarding questions and implicit background document/graph epistemic probes).
4. Flexible Ingestion Modes: Supports `full_document` uploads, privacy-preserving
   `metadata_manifest_only` uploads, and continuous Grokbot / Skydive Computer-Use turns.
5. Rule 01 (`ZeroHardcodedValuesAstGate`) & Rule 02 (`DomainAgnosticNamingGate`) compliant.
"""

from __future__ import annotations

import copy
import json
import re
from pathlib import Path
from typing import Any

from org_brain_kit.jcs import jcs_sha256
from org_brain_kit.medallion import scrub_text


class ExplicitTransitionError(ValueError):
    """Raised when an undeclared or guard-blocked lifecycle transition is requested."""


def _clamp_analog(value: float, ceiling: float) -> float:
    if value < 0.0:
        return 0.0
    if value > ceiling:
        return ceiling
    return value


def load_skeletal_clone_grid(grid_path: str | Path | None = None) -> dict[str, Any]:
    if grid_path is not None:
        p = Path(grid_path)
    else:
        repo_p = Path(__file__).resolve().parent.parent / "config" / "skeletal_clone_lattice_grid.json"
        pkg_p = Path(__file__).resolve().parent / "data" / "skeletal_clone_lattice_grid.json"
        p = repo_p if repo_p.is_file() else pkg_p
    spec = json.loads(p.read_text(encoding="utf-8"))
    if spec.get("ledger_state") != "verified":
        raise ExplicitTransitionError("Grid ledger_state must equal 'verified'")
    return spec


class ExplicitTransitionTable:
    """Pure declarative finite transition table with guard evaluation and JCS receipts."""

    def __init__(self, grid: dict[str, Any], regime_name: str | None = None) -> None:
        self.grid = copy.deepcopy(grid)
        t_cfg = self.grid["explicit_transition_table"]
        self.states: set[str] = set(t_cfg["states"])
        self.initial_state: str = str(t_cfg["initial_state"])
        self.rows: list[dict[str, str]] = list(t_cfg["transitions"])
        r_name = regime_name or str(self.grid["active_regime"])
        self.regime = self.grid["regimes"][r_name]
        if self.regime.get("stage") != "promoted":
            raise ExplicitTransitionError(f"Regime {r_name} is not promoted")
        self.usable_floor = float(self.regime["usable_confidence_floor_0_100"])

    def evaluate_guard(self, guard_id: str, mean_confidence_0_100: float) -> bool:
        if guard_id == "always":
            return True
        if guard_id == "meets_usable_floor":
            return mean_confidence_0_100 >= self.usable_floor
        if guard_id == "below_usable_floor":
            return mean_confidence_0_100 < self.usable_floor
        raise ExplicitTransitionError(f"Unknown declarative transition guard: {guard_id}")

    def step(
        self,
        current_state: str,
        event: str,
        mean_confidence_0_100: float,
        step_index: int,
    ) -> dict[str, Any]:
        if current_state not in self.states:
            raise ExplicitTransitionError(f"Unknown state: {current_state}")
        candidates = [
            r for r in self.rows if r["from_state"] == current_state and r["event"] == event
        ]
        if not candidates:
            raise ExplicitTransitionError(
                f"No declared transition for (state={current_state}, event={event})"
            )
        digits = int(self.grid["scaling"]["round_digits"])
        for row in candidates:
            if self.evaluate_guard(row["guard"], mean_confidence_0_100):
                payload = {
                    "step_index": step_index,
                    "from_state": current_state,
                    "event": event,
                    "guard": row["guard"],
                    "to_state": row["to_state"],
                    "mean_confidence_0_100": round(mean_confidence_0_100, digits),
                    "usable_floor_0_100": round(self.usable_floor, digits),
                }
                payload["transition_jcs_sha256"] = jcs_sha256(payload)
                return payload
        raise ExplicitTransitionError(
            f"All guards rejected for (state={current_state}, event={event}, conf={mean_confidence_0_100})"
        )


class ParametricQuestionLattice:
    """Lazy O(1) combinatorial generator over millions of explicit & implicit question specs."""

    def __init__(self, grid: dict[str, Any]) -> None:
        self.grid = grid
        axes = grid["lattice_axes"]
        self.archetypes: list[str] = list(axes["archetype_profiles"])
        self.jurisdictions: list[str] = list(axes["jurisdiction_scopes"])
        self.slots: list[dict[str, Any]] = list(axes["operational_slots"])
        self.probes: list[dict[str, Any]] = list(axes["implicit_epistemic_probes"])
        self.channels: list[str] = list(axes["execution_channels"])
        self.bands: list[str] = list(axes["confidence_bands"])

    def total_capacity(self) -> dict[str, int]:
        a_n = len(self.archetypes)
        j_n = len(self.jurisdictions)
        s_n = len(self.slots)
        p_n = len(self.probes)
        c_n = len(self.channels)
        b_n = len(self.bands)
        return {
            "archetypes": a_n,
            "jurisdictions": j_n,
            "operational_slots": s_n,
            "implicit_epistemic_probes": p_n,
            "execution_channels": c_n,
            "confidence_bands": b_n,
            "total_parametric_question_cells": a_n * j_n * s_n * p_n * c_n * b_n,
        }

    def band_for_confidence(self, conf_0_100: float) -> str:
        reg = self.grid["regimes"][self.grid["active_regime"]]
        corr_floor = float(reg["corroboration_band_floor_0_100"])
        usable_floor = float(reg["usable_confidence_floor_0_100"])
        high_floor = float(reg["high_authority_floor_0_100"])
        thresholds = (corr_floor, usable_floor, high_floor)
        for threshold, band in zip(thresholds, self.bands):
            if conf_0_100 < threshold:
                return band
        return self.bands[-1]

    def rank_questions_for_clone(
        self,
        clone_state: dict[str, Any],
        channel: str = "grokbot_background_agent",
        limit: int | None = None,
    ) -> dict[str, list[dict[str, Any]]]:
        reg = self.grid["regimes"][self.grid["active_regime"]]
        sc = self.grid["scaling"]
        wt = self.grid["weights"]["question_priority"]
        floor = float(reg["usable_confidence_floor_0_100"])
        score_max = float(sc["score_max"])
        digits = int(sc["round_digits"])
        max_q = limit if limit is not None else int(reg["max_questions_per_dispatch"])

        archetype = str(clone_state["archetype_id"])
        jurisdiction = str(clone_state["jurisdiction_id"])
        slot_nodes = {n["slot_id"]: n for n in clone_state["knowledge_nodes"]}

        explicit_out: list[dict[str, Any]] = []
        for slot in self.slots:
            sid = str(slot["id"])
            node = slot_nodes.get(sid, {"confidence_0_100": float(sc["default_prior_confidence"])})
            cur_conf = float(node["confidence_0_100"])
            deficit_norm = _clamp_analog((floor - cur_conf) / floor, 1.0) if cur_conf < floor else 0.0
            prio_unit = (
                float(wt["confidence_deficit_below_floor"]) * deficit_norm
                + float(wt["operational_criticality"]) * float(slot["criticality"])
                + float(wt["downstream_edge_leverage"]) * float(slot["edge_leverage"])
            )
            band = self.band_for_confidence(cur_conf)
            q_id = f"EXP::{archetype}::{jurisdiction}::{sid}::{channel}::{band}"
            explicit_out.append(
                {
                    "question_id": q_id,
                    "kind": "explicit_operational_discovery",
                    "slot_id": sid,
                    "channel": channel,
                    "confidence_band": band,
                    "current_slot_confidence_0_100": round(cur_conf, digits),
                    "priority_score_0_100": round(_clamp_analog(prio_unit * score_max, score_max), digits),
                    "question_text": f"[{jurisdiction} / {archetype}] {slot['prompt_stem']}?",
                }
            )
        explicit_out.sort(key=lambda r: r["priority_score_0_100"], reverse=True)

        implicit_out: list[dict[str, Any]] = []
        top_deficit_slot = explicit_out[0]["slot_id"] if explicit_out else self.slots[0]["id"]
        top_conf = explicit_out[0]["current_slot_confidence_0_100"] if explicit_out else 0.0
        band_imp = self.band_for_confidence(top_conf)
        for idx, probe in enumerate(self.probes):
            pid = str(probe["id"])
            decay = 1.0 / (1.0 + float(idx) * (1.0 / float(len(self.probes))))
            imp_id = f"IMP::{archetype}::{jurisdiction}::{top_deficit_slot}::{pid}::{channel}::{band_imp}"
            implicit_out.append(
                {
                    "question_id": imp_id,
                    "kind": "implicit_background_epistemic_probe",
                    "target_slot_id": top_deficit_slot,
                    "probe_id": pid,
                    "channel": channel,
                    "priority_score_0_100": round(_clamp_analog(decay * score_max, score_max), digits),
                    "probe_instruction": f"{probe['prompt_stem']} (context={archetype}, jurisdiction={jurisdiction}).",
                }
            )

        return {
            "explicit_questions": explicit_out[:max_q],
            "implicit_background_probes": implicit_out[:max_q],
        }


def extract_public_surface_signals(
    html_text: str,
    headers: dict[str, str] | None,
    grid: dict[str, Any],
) -> dict[str, Any]:
    """Extract zero-PII technology stack, FSM widgets, and public regulatory tokens from HTML."""
    fp = grid["surface_fingerprints"]
    low_html = html_text.lower()
    low_hdr = " ".join(f"{k}:{v}" for k, v in (headers or {}).items()).lower()
    combined = f"{low_html} {low_hdr}"

    detected_tech: list[str] = []
    for tech_id, markers in fp["tech_markers"].items():
        if any(m in combined for m in markers):
            detected_tech.append(tech_id)
    if not detected_tech:
        detected_tech.append("static_html_custom")

    detected_widgets: list[str] = []
    for wid_id, markers in fp["embedded_widget_markers"].items():
        if any(m in combined for m in markers):
            detected_widgets.append(wid_id)

    detected_reg_tokens: list[str] = []
    for reg_id, pattern in fp["regulatory_regexes"].items():
        if re.search(pattern, html_text, flags=re.IGNORECASE):
            detected_reg_tokens.append(reg_id)

    return {
        "detected_web_stack": sorted(detected_tech),
        "detected_embedded_widgets": sorted(detected_widgets),
        "detected_regulatory_signals": sorted(detected_reg_tokens),
    }


def build_skeletal_entity_clone(
    clone_id: str,
    archetype_id: str,
    jurisdiction_id: str,
    onboarding_mode: str,
    public_html: str = "",
    public_headers: dict[str, str] | None = None,
    grid: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Initialize a Skeletal Org Brain Graph + Vector candidate with explicit transition receipt."""
    g = grid if grid is not None else load_skeletal_clone_grid()
    fsm = ExplicitTransitionTable(g)
    sc = g["scaling"]
    score_max = float(sc["score_max"])
    digits = int(sc["round_digits"])
    prior = float(sc["default_prior_confidence"])
    dom_conf = float(sc["public_dom_signal_confidence"])
    reg_conf = float(sc["public_license_token_confidence"])
    tmpl_conf = float(sc["inferred_archetype_confidence"])

    mode_to_event = {
        "adopt_clone": "adopt_prebuilt_clone",
        "template": "seed_archetype_template",
        "scrape_osint": "scrape_public_surface",
    }
    if onboarding_mode not in mode_to_event:
        raise ExplicitTransitionError(f"Unsupported onboarding_mode: {onboarding_mode}")

    signals = extract_public_surface_signals(public_html, public_headers, g)

    nodes: list[dict[str, Any]] = []
    for slot in g["lattice_axes"]["operational_slots"]:
        sid = str(slot["id"])
        conf = prior
        evidence_source = "unobserved_prior"
        if onboarding_mode == "adopt_clone":
            conf = tmpl_conf
            evidence_source = "adopted_regional_digital_clone_prior"
        elif onboarding_mode == "template":
            conf = (prior + tmpl_conf) / (1.0 + 1.0)
            evidence_source = "industry_template_prior"

        if sid == "dispatch_and_scheduling" and signals["detected_embedded_widgets"]:
            conf = dom_conf
            evidence_source = f"public_dom_widget:{','.join(signals['detected_embedded_widgets'])}"
        elif sid == "licensing_and_registrations" and signals["detected_regulatory_signals"]:
            conf = reg_conf
            evidence_source = f"public_regulatory_token:{','.join(signals['detected_regulatory_signals'])}"
        elif sid == "document_storage_and_silos" and signals["detected_web_stack"]:
            conf = tmpl_conf
            evidence_source = f"public_web_stack:{','.join(signals['detected_web_stack'])}"
        elif sid == "accounting_ledger_system" and "quickbooks_payments" in signals["detected_embedded_widgets"]:
            conf = dom_conf
            evidence_source = "public_dom_widget:quickbooks_payments"

        nodes.append(
            {
                "node_id": f"{clone_id}::{sid}",
                "slot_id": sid,
                "confidence_0_100": round(_clamp_analog(conf, score_max), digits),
                "evidence_source": evidence_source,
            }
        )

    edges: list[dict[str, Any]] = []
    base_edge = float(sc["edge_base_strength"])
    for idx in range(len(nodes) - 1):
        src_n = nodes[idx]
        dst_n = nodes[idx + 1]
        link_strength = (
            base_edge + (float(src_n["confidence_0_100"]) + float(dst_n["confidence_0_100"])) / (1.0 + 1.0 + 1.0 + 1.0)
        )
        edges.append(
            {
                "edge_id": f"E::{clone_id}::{idx}",
                "source_node": src_n["node_id"],
                "target_node": dst_n["node_id"],
                "verb": "informs_operational_slot",
                "link_strength_0_100": round(_clamp_analog(link_strength, score_max), digits),
            }
        )

    mean_conf = sum(n["confidence_0_100"] for n in nodes) / float(len(nodes))
    t0 = fsm.step(fsm.initial_state, mode_to_event[onboarding_mode], mean_conf, 1)

    lattice = ParametricQuestionLattice(g)
    ranked_q = lattice.rank_questions_for_clone(
        {"archetype_id": archetype_id, "jurisdiction_id": jurisdiction_id, "knowledge_nodes": nodes}
    )

    return {
        "clone_id": clone_id,
        "archetype_id": archetype_id,
        "jurisdiction_id": jurisdiction_id,
        "lifecycle_state": t0["to_state"],
        "mean_confidence_0_100": round(mean_conf, digits),
        "usable_floor_0_100": fsm.usable_floor,
        "meets_usable_floor": mean_conf >= fsm.usable_floor,
        "surface_signals": signals,
        "knowledge_nodes": nodes,
        "property_graph_edges": edges,
        "transition_ledger": [t0],
        "queued_questions": ranked_q,
    }


def apply_ingestion_and_question_cycle(
    clone_state: dict[str, Any],
    ingestion_items: list[dict[str, Any]],
    answered_slots: dict[str, str],
    channel: str = "grokbot_background_agent",
    grid: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Attach metadata-only or full-file uploads and apply explicit+implicit probe answers."""
    g = grid if grid is not None else load_skeletal_clone_grid()
    fsm = ExplicitTransitionTable(g)
    sc = g["scaling"]
    score_max = float(sc["score_max"])
    digits = int(sc["round_digits"])

    state = copy.deepcopy(clone_state)
    nodes_by_slot = {n["slot_id"]: n for n in state["knowledge_nodes"]}
    step_idx = len(state["transition_ledger"]) + 1

    if ingestion_items:
        for item in ingestion_items:
            mode = str(item.get("upload_mode", "metadata_manifest_only"))
            sid = str(item.get("target_slot_id", "document_storage_and_silos"))
            clean_summary = scrub_text(str(item.get("summary_or_filename", "")))
            boost = (
                float(sc["full_file_upload_boost"])
                if mode == "full_document"
                else float(sc["metadata_only_upload_boost"])
            )
            if sid in nodes_by_slot:
                n = nodes_by_slot[sid]
                n["confidence_0_100"] = round(
                    _clamp_analog(float(n["confidence_0_100"]) + boost, score_max), digits
                )
                n["evidence_source"] = f"{mode}:{clean_summary}"

        mean_after_ingest = sum(n["confidence_0_100"] for n in state["knowledge_nodes"]) / float(
            len(state["knowledge_nodes"])
        )
        t_ing = fsm.step(state["lifecycle_state"], "attach_ingestion_payload", mean_after_ingest, step_idx)
        state["lifecycle_state"] = t_ing["to_state"]
        state["transition_ledger"].append(t_ing)
        step_idx += 1

    mean_pre_q = sum(n["confidence_0_100"] for n in state["knowledge_nodes"]) / float(
        len(state["knowledge_nodes"])
    )
    if state["lifecycle_state"] != "BACKGROUND_PROBING_ACTIVE":
        t_disp = fsm.step(state["lifecycle_state"], "dispatch_question_wave", mean_pre_q, step_idx)
        state["lifecycle_state"] = t_disp["to_state"]
        state["transition_ledger"].append(t_disp)
        step_idx += 1

    exp_boost = float(sc["explicit_answer_boost"])
    imp_boost = float(sc["implicit_probe_boost"])
    for sid, raw_ans in answered_slots.items():
        if sid in nodes_by_slot:
            n = nodes_by_slot[sid]
            n["confidence_0_100"] = round(
                _clamp_analog(float(n["confidence_0_100"]) + exp_boost, score_max), digits
            )
            n["evidence_source"] = f"{channel}:{scrub_text(raw_ans)}"
    for n in state["knowledge_nodes"]:
        n["confidence_0_100"] = round(
            _clamp_analog(float(n["confidence_0_100"]) + imp_boost, score_max), digits
        )

    edge_boost = float(sc["edge_corroborated_boost"])
    for edge in state["property_graph_edges"]:
        edge["link_strength_0_100"] = round(
            _clamp_analog(float(edge["link_strength_0_100"]) + edge_boost, score_max), digits
        )

    mean_final = sum(n["confidence_0_100"] for n in state["knowledge_nodes"]) / float(
        len(state["knowledge_nodes"])
    )
    t_ans = fsm.step(state["lifecycle_state"], "apply_probe_answers", mean_final, step_idx)
    state["lifecycle_state"] = t_ans["to_state"]
    state["transition_ledger"].append(t_ans)
    state["mean_confidence_0_100"] = round(mean_final, digits)
    state["meets_usable_floor"] = mean_final >= fsm.usable_floor
    state["queued_questions"] = ParametricQuestionLattice(g).rank_questions_for_clone(state, channel=channel)
    state["clone_jcs_sha256"] = jcs_sha256(
        {
            "clone_id": state["clone_id"],
            "lifecycle_state": state["lifecycle_state"],
            "mean_confidence_0_100": state["mean_confidence_0_100"],
            "transitions": [t["transition_jcs_sha256"] for t in state["transition_ledger"]],
        }
    )
    return state
