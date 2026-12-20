#!/usr/bin/env python3
"""Canonical D3 status validation + reduction (C3/C4 hardening, Dec 20, 2026).

Implements corrections-register items S-4 / S-5 / S-6 under
site-staging/c3c4-tests/REPAIR-SPEC-2026-12-20.md:

- S-5 STRICT BOOLEAN: a gate verdict is accepted only from a genuine JSON
  boolean (`type(x) is bool`); the verdict is `passed is True`. Every other
  value — "true", "false", "False", "0", 1, 0, null, [], {}, or a missing
  field — makes the artefact INVALID. A valid FAIL and an INVALID artefact
  are both excluded from the gated count but carry different diagnostics.
- S-4 VALIDATION + ISOLATION + FAIL-CLOSED PUBLICATION: every D3 artefact
  is validated per model (existence, decode, top-level type, required
  fields, field types, numerical finiteness, model identity) and given a
  machine-readable disposition (NOT RUN / RUNNING / PASS / FAIL / BLOCKED /
  INVALID / SUPERSEDED). One model's bad artefact never raises and never
  touches another model's row. Mandatory-artefact INVALID/BLOCKED states
  are collected as `publication_blockers`: build.py's Gate 0 fails the
  build on them (fail-closed), while page generation itself degrades
  gracefully and renders the blocked state explicitly. No invalid status
  is ever replaced with an invented successful value.
- S-6 CANONICAL REDUCTION: `reduce_status()` is the single reduction
  function. It emits ONE record — per-model gate / activity / checkpoint /
  evidence states, the aggregate gated count, the derived programme state
  and stage, the C4 headline, and diagnostics — consumed identically by
  the dashboard table, the C4 headline, the homepage D3 band and footer
  stamps (build.py), and the digest D3 line. data.json's d3_status
  narrative is a cross-check only: disagreement is recorded as a
  diagnostic and the derived record governs. Evidence availability is
  derived from validated Stage D result artefacts under the spec's
  seven-state table; a checkpoint never establishes evidence.
  Checkpoint and gate are separate dimensions: a checkpoint without a
  gate PASS renders "COMPUTATION DETECTED — REQUIRED GATE NOT VERIFIED"
  and raises a state-consistency violation in the record.

Artefact conventions (d3/ tree):
- emulator gate:  d3/results/emu_<key>.json   (mandatory for lcdm, which
  the dashboard's gate cell is built from; mandatory-when-present for the
  other models)
- FW-M fork gates: d3/results/fwm_gates.json  (mandatory)
- Stage C activity: d3/checkpoints/stageC_<key>_base.save (presence only)
- Stage D evidence: d3/results/stageD_<key>.json with optional "status"
  in {"complete", "provisional", "withdrawn", "superseded"}; a "complete"
  artefact must carry at least one finite numeric evidence value.
"""
import hashlib
import json
import math
import os
from datetime import datetime, timezone

MODELS = [("lcdm", "ΛCDM"), ("cpl", "CPL"), ("fwe", "FW-E"),
          ("fwm", "FW-M"), ("mf1", "MF-1")]

GATE_PASS, GATE_FAIL = "PASS", "FAIL"
INVALID, BLOCKED, NOT_RUN = "INVALID", "BLOCKED", "NOT RUN"
RUNNING = "RUNNING"

EVIDENCE_STATES = ("none", "checkpoint_only", "malformed", "provisional",
                   "completed_valid", "withdrawn", "superseded")


def _sha256(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def _finite(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool) \
        and math.isfinite(x)


def strict_gate(value):
    """The S-5 contract. Returns (disposition, diagnostic-or-None) for one
    gate `passed` value: True -> PASS, False -> FAIL, anything else
    (including a missing field, passed as the _MISSING sentinel) ->
    INVALID."""
    if value is _MISSING:
        return INVALID, "gate 'passed' field missing — explicit invalid " \
                        "disposition (S-5 contract)"
    if type(value) is bool:
        return (GATE_PASS, None) if value else (GATE_FAIL, None)
    return INVALID, (f"gate 'passed' is {type(value).__name__} "
                     f"{value!r}, not a JSON boolean — INVALID under the "
                     f"S-5 strict-boolean contract")


class _Missing:
    pass


_MISSING = _Missing()


def _diag(code, artifact, message, model=None, severity="blocker"):
    return {"code": code, "artifact": artifact, "model": model,
            "message": message, "severity": severity}


def _load_artifact(path):
    """Returns (data, error-diagnostic-or-None). Never raises."""
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f), None
    except json.JSONDecodeError as e:
        return None, f"JSON decode failed: {e}"
    except OSError as e:
        return None, f"read failed: {e}"


def validate_emu(root, key):
    """Validate one emulator-gate artefact. Returns a record dict; the
    'disposition' is PASS / FAIL / INVALID / BLOCKED / NOT RUN."""
    rel = os.path.join("d3", "results", f"emu_{key}.json")
    path = os.path.join(root, rel)
    rec = {"artifact": rel, "present": os.path.exists(path),
           "disposition": NOT_RUN, "diagnostics": [], "data": None,
           "sha256": None}
    if not rec["present"]:
        return rec
    rec["sha256"] = _sha256(path)
    data, err = _load_artifact(path)
    if err:
        rec["disposition"] = INVALID
        rec["diagnostics"].append(_diag("artefact-unreadable", rel, err, key))
        return rec
    if not isinstance(data, dict):
        rec["disposition"] = INVALID
        rec["diagnostics"].append(_diag(
            "artefact-type", rel,
            f"top-level JSON is {type(data).__name__}, not an object", key))
        return rec
    rec["data"] = data
    if "model" in data and data["model"] != key:
        rec["disposition"] = INVALID
        rec["diagnostics"].append(_diag(
            "model-identity", rel,
            f"artefact declares model {data['model']!r}, expected {key!r}",
            key))
        return rec
    gate = data.get("gate", _MISSING)
    if gate is _MISSING:
        rec["disposition"] = BLOCKED
        rec["diagnostics"].append(_diag(
            "gate-missing", rel,
            "no 'gate' block — gate verdict cannot be established; "
            "explicit BLOCKED disposition, not counted", key))
        return rec
    if not isinstance(gate, dict):
        rec["disposition"] = INVALID
        rec["diagnostics"].append(_diag(
            "gate-type", rel,
            f"'gate' is {type(gate).__name__}, not an object", key))
        return rec
    for numkey in ("rms_target", "max_target"):
        if numkey in gate and not _finite(gate[numkey]):
            rec["disposition"] = INVALID
            rec["diagnostics"].append(_diag(
                "gate-nonfinite", rel,
                f"gate.{numkey} is not a finite number: {gate[numkey]!r}",
                key))
            return rec
    disp, diag = strict_gate(gate.get("passed", _MISSING))
    rec["disposition"] = disp
    if diag:
        rec["diagnostics"].append(_diag("gate-passed-type", rel, diag, key))
        return rec
    if disp != GATE_PASS:
        return rec
    # PASS path: structure the dashboard may derive from must be sound.
    # The candidate list is load-bearing for the ΛCDM gate cell, so it is
    # required for lcdm; for other models it is enforced when present.
    cands = data.get("candidates")
    if cands is None:
        if key == "lcdm":
            rec["disposition"] = INVALID
            rec["diagnostics"].append(_diag(
                "candidates-missing", rel,
                "'candidates' missing — the ΛCDM gate cell cannot be "
                "derived", key))
        return rec
    if not isinstance(cands, list) or not cands:
        rec["disposition"] = INVALID
        rec["diagnostics"].append(_diag(
            "candidates-missing", rel,
            "'candidates' is not a non-empty list", key))
        return rec
    for c in cands:
        if not isinstance(c, dict) or not _finite(c.get("rms")) \
                or not _finite(c.get("maxabs")):
            rec["disposition"] = INVALID
            rec["diagnostics"].append(_diag(
                "candidate-nonfinite", rel,
                "a candidate lacks finite rms/maxabs values", key))
            return rec
    if data.get("best") not in [c.get("name") for c in cands]:
        rec["disposition"] = INVALID
        rec["diagnostics"].append(_diag(
            "best-unknown", rel,
            f"'best' ({data.get('best')!r}) is not among the candidates",
            key))
        return rec
    return rec


def validate_fwm_gates(root):
    """Validate d3/results/fwm_gates.json (mandatory artefact)."""
    rel = os.path.join("d3", "results", "fwm_gates.json")
    path = os.path.join(root, rel)
    rec = {"artifact": rel, "present": os.path.exists(path),
           "disposition": BLOCKED, "diagnostics": [], "data": None,
           "sha256": None, "route_open": False, "text": None}
    if not rec["present"]:
        rec["diagnostics"].append(_diag(
            "artefact-missing", rel,
            "mandatory artefact fwm_gates.json is absent — FW-M fork-gate "
            "status BLOCKED", "fwm"))
        rec["text"] = ("Fork-extension gates BLOCKED — mandatory artefact "
                       "fwm_gates.json absent (see D3 status record)")
        return rec
    rec["sha256"] = _sha256(path)
    data, err = _load_artifact(path)
    if err:
        rec["disposition"] = INVALID
        rec["diagnostics"].append(_diag("artefact-unreadable", rel, err,
                                         "fwm"))
        rec["text"] = ("Fork-extension gates BLOCKED — fwm_gates.json "
                       "unreadable (see D3 status record)")
        return rec
    if not isinstance(data, dict):
        rec["disposition"] = INVALID
        rec["diagnostics"].append(_diag(
            "artefact-type", rel,
            f"top-level JSON is {type(data).__name__}, not an object",
            "fwm"))
        rec["text"] = ("Fork-extension gates BLOCKED — fwm_gates.json is "
                       "not a JSON object (see D3 status record)")
        return rec
    rec["data"] = data
    for gname in ("gate_i", "gate_ii"):
        if gname not in data:
            rec["diagnostics"].append(_diag(
                "gate-missing", rel,
                f"'{gname}' missing — fork-gate status BLOCKED", "fwm"))
            rec["text"] = (f"Fork-extension gates BLOCKED — '{gname}' "
                           f"missing from fwm_gates.json (see D3 status "
                           f"record)")
            return rec
        g = data[gname]
        if not isinstance(g, dict):
            rec["disposition"] = INVALID
            rec["diagnostics"].append(_diag(
                "gate-type", rel, f"'{gname}' is not an object", "fwm"))
            rec["text"] = ("Fork-extension gates BLOCKED — fwm_gates.json "
                           "malformed (see D3 status record)")
            return rec
        disp, diag = strict_gate(g.get("passed", _MISSING))
        if diag:
            rec["disposition"] = INVALID
            rec["diagnostics"].append(_diag("gate-passed-type", rel,
                                             f"{gname}: {diag}", "fwm"))
            rec["text"] = ("Fork-extension gates BLOCKED — fwm_gates.json "
                           "fails the S-5 strict-boolean contract (see D3 "
                           "status record)")
            return rec
        g["_disposition"] = disp
    for gname, fields in (("gate_i", ("rel_rms_tt_10_2000",)),
                          ("gate_ii", ("sigma8_fork_fwM",
                                       "sigma8_D2_integrator_fwM",
                                       "rel_diff"))):
        for f in fields:
            if not _finite(data[gname].get(f)):
                rec["disposition"] = INVALID
                rec["diagnostics"].append(_diag(
                    "gate-nonfinite", rel,
                    f"{gname}.{f} is not a finite number: "
                    f"{data[gname].get(f)!r}", "fwm"))
                rec["text"] = ("Fork-extension gates BLOCKED — "
                               "fwm_gates.json carries a non-finite "
                               "value (see D3 status record)")
                return rec
    ro = data.get("fwm_route_open", _MISSING)
    if ro is _MISSING:
        rec["diagnostics"].append(_diag(
            "route-flag-missing", rel,
            "'fwm_route_open' absent — treated as closed", "fwm",
            severity="warning"))
    elif type(ro) is not bool:
        rec["disposition"] = INVALID
        rec["diagnostics"].append(_diag(
            "route-flag-type", rel,
            f"'fwm_route_open' is {type(ro).__name__}, not a JSON boolean",
            "fwm"))
        rec["text"] = ("Fork-extension gates BLOCKED — fwm_gates.json "
                       "fails the S-5 strict-boolean contract (see D3 "
                       "status record)")
        return rec
    else:
        rec["route_open"] = ro
    gi, gii = data["gate_i"], data["gate_ii"]
    if gi["_disposition"] == GATE_PASS and gii["_disposition"] == GATE_PASS:
        rec["disposition"] = GATE_PASS
        rec["text"] = (f"Fork-extension gates PASSED: ε→0 recovery rel. RMS "
                       f"{_sci_sup(gi['rel_rms_tt_10_2000'])}; fiducial σ₈ "
                       f"{gii['sigma8_fork_fwM']:.4f} (fork) vs "
                       f"{gii['sigma8_D2_integrator_fwM']:.4f} (D2 "
                       f"integrator), {gii['rel_diff']:+.2%}")
    else:
        rec["disposition"] = GATE_FAIL
        rec["text"] = ("Fork-extension gates NOT passed — see "
                       "d3/results/fwm_gates.json")
    return rec


def _sci_sup(x):
    e = int(math.floor(math.log10(abs(x))))
    m = x / 10 ** e
    sup = str(e).translate(str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹"))
    return f"{m:.2f}×10{sup}"


def _checkpoint(root, key):
    rel = os.path.join("d3", "checkpoints", f"stageC_{key}_base.save")
    path = os.path.join(root, rel)
    if not os.path.exists(path):
        return {"present": False, "artifact": rel, "cell": None}
    st = os.stat(path)
    when = datetime.fromtimestamp(st.st_mtime, timezone.utc).strftime(
        "%Y-%m-%d %H:%M UTC")
    return {"present": True, "artifact": rel, "size": st.st_size,
            "mtime_epoch": st.st_mtime, "mtime_utc": when,
            "cell": (f"stageC_{key}_base.save — {st.st_size:,} bytes, "
                     f"last written {when} (read from disk at page "
                     f"generation)")}


_EVIDENCE_NUMKEYS = ("lnZ", "lnz", "logZ", "delta_lnZ", "ln_z")


def validate_evidence(root, key, has_checkpoint):
    """Derive the evidence state for one model from its Stage D result
    artefact (spec §4 seven-state table). A filename alone never
    establishes acceptance: contents and provenance fields are validated.
    """
    rel = os.path.join("d3", "results", f"stageD_{key}.json")
    path = os.path.join(root, rel)
    rec = {"artifact": rel, "state": "checkpoint_only" if has_checkpoint
           else "none", "diagnostics": [], "data": None}
    if not os.path.exists(path):
        return rec
    data, err = _load_artifact(path)
    if err or not isinstance(data, dict):
        rec["state"] = "malformed"
        rec["diagnostics"].append(_diag(
            "evidence-malformed", rel,
            err or "evidence artefact is not a JSON object", key))
        return rec
    status = data.get("status", "complete")
    if status == "provisional":
        rec["state"] = "provisional"
    elif status == "withdrawn":
        rec["state"] = "withdrawn"
    elif status == "superseded":
        rec["state"] = "superseded"
    elif status == "complete":
        if any(_finite(data.get(k)) for k in _EVIDENCE_NUMKEYS):
            rec["state"] = "completed_valid"
            rec["data"] = data
        else:
            rec["state"] = "malformed"
            rec["diagnostics"].append(_diag(
                "evidence-malformed", rel,
                "evidence artefact claims completion but carries no "
                "finite numeric evidence value", key))
    else:
        rec["state"] = "malformed"
        rec["diagnostics"].append(_diag(
            "evidence-malformed", rel,
            f"unknown evidence status {status!r}", key))
    return rec


_EVIDENCE_CELLS = {
    "none": "None yet",
    "checkpoint_only": "None yet — no Stage C result filed",
    "malformed": "Evidence BLOCKED — result artefact invalid (see D3 "
                 "status record)",
    "provisional": "Provisional result filed — not final (see Stage D "
                   "result artefact)",
    "withdrawn": "Withdrawn — excluded from operative conclusions",
    "superseded": "Superseded — historical; replacement identified in "
                  "the record",
}


def evidence_cell(ev):
    if ev["state"] == "completed_valid":
        d = ev["data"] or {}
        val = next((d[k] for k in _EVIDENCE_NUMKEYS if _finite(d.get(k))),
                   None)
        base = f"Filed: ln Z {val} (Stage D result artefact, validated)"
    else:
        base = _EVIDENCE_CELLS[ev["state"]]
    if ev.get("ungated"):
        base += (" — filed without a verified preceding gate (see D3 "
                 "status record)")
    return base


def reduce_status(root, d3st):
    """The single canonical reduction (S-6). `root` is the project root
    holding d3/; `d3st` is data.json's d3_status dict (cross-check only —
    it never overrides the derived record). Never raises on artefact
    problems: every defect lands in diagnostics / publication_blockers.
    """
    d3st = d3st if isinstance(d3st, dict) else {}
    models = {}
    diagnostics = []
    blockers = []
    violations = []
    inputs = {}

    fwm = validate_fwm_gates(root)
    diagnostics += fwm["diagnostics"]
    if fwm["sha256"]:
        inputs[fwm["artifact"]] = fwm["sha256"]
    if fwm["disposition"] in (INVALID, BLOCKED):
        blockers.append(_diag(
            "publication-blocker", fwm["artifact"],
            f"mandatory artefact fwm_gates.json is "
            f"{fwm['disposition']} — publication certification blocked "
            f"(S-4 fail-closed)", "fwm"))

    for key, lbl in MODELS:
        emu = validate_emu(root, key)
        diagnostics += emu["diagnostics"]
        if emu["sha256"]:
            inputs[emu["artifact"]] = emu["sha256"]
        if key == "lcdm" and emu["disposition"] == NOT_RUN:
            blockers.append(_diag(
                "publication-blocker", emu["artifact"],
                "mandatory artefact emu_lcdm.json is absent — the "
                "dashboard's ΛCDM gate cell cannot be derived; "
                "publication certification blocked (S-4 fail-closed)",
                key))
        if emu["disposition"] in (INVALID, BLOCKED):
            blockers.append(_diag(
                "publication-blocker", emu["artifact"],
                f"emu artefact for {lbl} is {emu['disposition']} — "
                f"publication certification blocked (S-4 fail-closed)",
                key))
        ck = _checkpoint(root, key)
        ev = validate_evidence(root, key, ck["present"])
        diagnostics += ev["diagnostics"]
        if ev["state"] in ("completed_valid", "provisional") \
                and emu["disposition"] != GATE_PASS:
            msg = (f"{lbl}: evidence artefact reports "
                   f"{ev['state']} but the emulator gate is "
                   f"{emu['disposition']}, not PASS — evidence filed "
                   f"without a verified preceding gate "
                   f"(state-consistency violation)")
            violations.append(_diag("evidence-without-gate",
                                    ev["artifact"], msg, key,
                                    severity="violation"))
            diagnostics.append(_diag("evidence-without-gate",
                                     ev["artifact"], msg, key,
                                     severity="warning"))
            ev["ungated"] = True
        if ev["state"] == "malformed":
            blockers.append(_diag(
                "publication-blocker", ev["artifact"],
                f"evidence artefact for {lbl} is malformed — publication "
                f"certification blocked (S-4 fail-closed)", key))
        gate = emu["disposition"]
        # --- stage label: gate and checkpoint are separate dimensions
        violation = None
        if ck["present"] and gate != GATE_PASS:
            violation = (f"{lbl}: Stage C checkpoint present but the "
                         f"emulator gate is {gate}, not PASS — "
                         f"computation detected without a verified gate "
                         f"(state-consistency violation)")
            violations.append(_diag("checkpoint-without-gate",
                                    ck["artifact"], violation, key,
                                    severity="violation"))
            label = "COMPUTATION DETECTED — REQUIRED GATE NOT VERIFIED"
        elif ck["present"]:
            label = "Stage C — base sampling RUNNING"
        elif gate == GATE_PASS:
            label = "Stage C — gated, sampling not yet running"
        elif gate == INVALID:
            label = "BLOCKED — gate artefact invalid (see D3 status record)"
        elif gate == BLOCKED:
            label = "BLOCKED — gate artefact incomplete (see D3 status record)"
        else:
            label = "Stage B — not yet gated"
            if key == "fwm" and fwm["route_open"]:
                label += " (route OPEN)"
        models[key] = {
            "label_name": lbl,
            "gate_disposition": gate,
            "gate_artifact": emu["artifact"],
            "activity": RUNNING if ck["present"] else NOT_RUN,
            "checkpoint": ck,
            "stage_label": label,
            "evidence": {"state": ev["state"], "cell": evidence_cell(ev),
                         "artifact": ev["artifact"],
                         "ungated": bool(ev.get("ungated"))},
            "consistency_violation": violation,
        }

    gated_lbls = [lbl for key, lbl in MODELS
                  if models[key]["gate_disposition"] == GATE_PASS]
    running_key = next((k for k, _ in MODELS if models[k]["checkpoint"]
                        ["present"]), None)
    running_lbl = models[running_key]["label_name"] if running_key else "—"
    any_gated = len(gated_lbls) > 0
    if running_key or any_gated:
        stage_name = "Stage C"
    elif any(models[k]["gate_disposition"] != NOT_RUN for k, _ in MODELS):
        stage_name = "Stage B"
    else:
        stage_name = "Stage A"
    if blockers:
        prog_state = BLOCKED
    elif running_key:
        prog_state = RUNNING
    else:
        prog_state = "NOT RUNNING"
    if running_key:
        stage_display = f"{stage_name} — {running_lbl} base running"
    elif any_gated:
        stage_display = f"{stage_name} — gated, sampling not yet running"
    else:
        stage_display = stage_name
    if blockers:
        b0 = blockers[0]
        headline = (f"D3 full-Planck evidence BLOCKED — {b0['message']}; "
                    f"gated count not certified; ")
    else:
        headline = (f"D3 full-Planck evidence {prog_state} — {stage_name}, "
                    f"{running_lbl} base; {len(gated_lbls)} of "
                    f"{len(MODELS)} models gated; ")
    ev_exist = any(models[k]["evidence"]["state"] == "completed_valid"
                   and models[k]["gate_disposition"] == GATE_PASS
                   for k, _ in MODELS)

    # --- narrative cross-check (S8b discipline): derived governs
    narrative = {"state": d3st.get("state"), "stage": d3st.get("stage")}
    agrees = True
    if narrative["state"] is not None and narrative["state"] != prog_state:
        agrees = False
        diagnostics.append(_diag(
            "narrative-mismatch", "site/data.json:d3_status",
            f"d3_status.state is {narrative['state']!r} but the derived "
            f"programme state is {prog_state!r} — derived record governs",
            severity="warning"))
    if narrative["stage"] is not None:
        nstage = narrative["stage"].split("—")[0].strip()
        if nstage != stage_name:
            agrees = False
            diagnostics.append(_diag(
                "narrative-mismatch", "site/data.json:d3_status",
                f"d3_status.stage head is {nstage!r} but the derived "
                f"stage is {stage_name!r} — derived record governs",
                severity="warning"))
    if "state" not in d3st or "stage" not in d3st:
        diagnostics.append(_diag(
            "narrative-incomplete", "site/data.json:d3_status",
            "d3_status lacks 'state' and/or 'stage' — headline derived "
            "from artefacts alone", severity="warning"))

    return {
        "kind": "d3-status-record",
        "version": 1,
        "models": models,
        "fwm_fork_gates": {"disposition": fwm["disposition"],
                           "text": fwm["text"],
                           "route_open": fwm["route_open"],
                           "artifact": fwm["artifact"]},
        "aggregate": {"gated_count": len(gated_lbls),
                      "gated_labels": gated_lbls,
                      "total_models": len(MODELS)},
        "programme": {"state": prog_state, "stage_name": stage_name,
                      "stage_display": stage_display,
                      "running_label": running_lbl,
                      "running_key": running_key,
                      "headline": headline,
                      "evidence_numbers_exist": ev_exist,
                      "evidence_sentence": None if ev_exist else
                      "no D3 evidence numbers exist yet"},
        "narrative_check": {"d3_status": narrative, "agrees": agrees},
        "diagnostics": diagnostics,
        "consistency_violations": violations,
        "publication_blockers": blockers,
        "inputs": inputs,
    }


def publication_gate(root, d3st):
    """Build-gate entry point (S-4 fail-closed): returns (ok, blockers).
    No degraded-publication policy is in force, so any blocker fails."""
    rec = reduce_status(root, d3st)
    return (len(rec["publication_blockers"]) == 0,
            rec["publication_blockers"])


if __name__ == "__main__":
    import sys
    root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    data = json.load(open(os.path.join(root, "site", "data.json"),
                          encoding="utf-8"))
    rec = reduce_status(root, data.get("d3_status", {}))
    print(json.dumps(rec, indent=1, ensure_ascii=False))
    sys.exit(0 if not rec["publication_blockers"] else 1)
