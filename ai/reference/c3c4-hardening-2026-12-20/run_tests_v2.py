#!/usr/bin/env python3
"""Behavioural regression suite v2 for the C3/C4 hardening repair
(REPAIR-SPEC-2026-12-20.md §6): the original 18 scenarios re-run against
the REPAIRED production reduction (site-tools/d3_status.py) under the
new spec expectations, the S-5 twelve-row boolean contract, and the
expanded families (artefact schema / state consistency / aggregation /
publication behaviour). Historical observed behaviour is read from the
original suite's results.json and reported alongside — never altered.

Trees for v2 live under ./trees2/; the original ./trees/ and
run_tests.py / derivation.py are untouched historical artefacts.

Run: python3 run_tests_v2.py   (writes results_v2.json + results_v2.md)
"""
import json
import os
import shutil
import sys
import traceback

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, "/home/hatch/workspace/tim-project/site-tools")
from derivation_v2 import derive2, rendered  # noqa: E402
import d3_status  # noqa: E402

PROD_ROOT = "/home/hatch/workspace/tim-project"
REAL_FWM_GATES = os.path.join(PROD_ROOT, "d3", "results", "fwm_gates.json")
REAL_DATA = os.path.join(PROD_ROOT, "site", "data.json")
TREES = os.path.join(HERE, "trees2")

HIST = {r["id"]: r for r in json.load(open(os.path.join(HERE,
        "results.json"), encoding="utf-8"))}

CANDS = [{"name": "rbf_local", "rms": 0.0364, "mean": -0.00008,
          "maxabs": 0.1132, "train_s": 3.3}]
PASS_GATE = {"model": None, "gate": {"rms_target": 0.1, "max_target": 0.5,
                                     "passed": True},
             "candidates": CANDS, "best": "rbf_local",
             "n_train": 3998, "n_valid": 255}
FAIL_GATE = {"gate": {"rms_target": 0.1, "max_target": 0.5,
                      "passed": False}}


def pass_gate(key):
    d = json.loads(json.dumps(PASS_GATE))
    d["model"] = key
    return d


real_d3st = json.load(open(REAL_DATA, encoding="utf-8"))["d3_status"]
BASE_D3ST = {"state": real_d3st["state"], "stage": real_d3st["stage"]}

NOT_GATED = "Stage B — not yet gated"
NOT_GATED_FWM = "Stage B — not yet gated (route OPEN)"
GATED_IDLE = "Stage C — gated, sampling not yet running"
RUNNING = "Stage C — base sampling RUNNING"
VIOLATION_LABEL = "COMPUTATION DETECTED — REQUIRED GATE NOT VERIFIED"

results = []


def record(sid, name, expected, ok, observed, historical_id=None,
           note=""):
    hist = ""
    if historical_id and historical_id in HIST:
        h = HIST[historical_id]
        hist = f"{h['verdict']}: {h['observed']}"
    results.append({"id": sid, "scenario": name, "expected": expected,
                    "observed": observed, "historical": hist,
                    "verdict": "PASS" if ok else "FAIL", "note": note})
    print(f"[{'PASS' if ok else 'FAIL'}] {sid} {name}\n"
          f"    expected: {expected}\n    observed: {observed}"
          + (f"\n    historical: {hist}" if hist else "")
          + (f"\n    note: {note}" if note else ""))


def make_tree(name, emu=None, ckpts=(), fwm_gates="real", extra_files=None,
              base_emu=True):
    # Scenario isolation: every tree starts from a healthy background —
    # the mandatory lcdm artefact present as a valid FAIL gate (not
    # counted, not a blocker) — unless base_emu=False (the X3 absence
    # scenario). The scenario's own emu dict overrides the background.
    merged = {"lcdm": FAIL_GATE} if base_emu else {}
    merged.update(emu or {})
    emu = merged
    root = os.path.join(TREES, name)
    shutil.rmtree(root, ignore_errors=True)
    os.makedirs(os.path.join(root, "d3", "results"))
    os.makedirs(os.path.join(root, "d3", "checkpoints"))
    if fwm_gates == "real":
        shutil.copy(REAL_FWM_GATES, os.path.join(root, "d3", "results",
                                                 "fwm_gates.json"))
    elif isinstance(fwm_gates, str):
        with open(os.path.join(root, "d3", "results", "fwm_gates.json"),
                  "w", encoding="utf-8") as f:
            f.write(fwm_gates)
    for key, val in (emu or {}).items():
        p = os.path.join(root, "d3", "results", f"emu_{key}.json")
        with open(p, "w", encoding="utf-8") as f:
            f.write(val if isinstance(val, str) else json.dumps(val))
    for key in ckpts:
        open(os.path.join(root, "d3", "checkpoints",
                          f"stageC_{key}_base.save"), "wb").close()
    for rel, content in (extra_files or {}).items():
        p = os.path.join(root, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8") as f:
            f.write(content)
    return root


def run(root, d3st=BASE_D3ST):
    try:
        return derive2(root, d3st), None
    except Exception as e:  # noqa: BLE001
        return None, (type(e).__name__, str(e),
                      traceback.format_exc(limit=3))


def consistency_check(sid, out):
    """Spec §3 per-scenario consistency: every representation generated
    from the record must agree on count / state / stage."""
    rec = out["record"]
    n_pass = sum(1 for k, _ in d3_status.MODELS
                 if out["gate_dispositions"][k] == "PASS")
    ok = (out["gated_count"] == n_pass
          and len(out["gated_lbls"]) == n_pass
          and (out["blockers"] or
               f"{n_pass} of 5 models gated" in out["c4_txt"]))
    record(sid + "-X", "Cross-representation consistency (count/state/"
           "stage agree across representations)", "consistent", ok,
           f"count={out['gated_count']}, pass-models={n_pass}, "
           f"state={out['programme_state']}, display="
           f"{out['stage_display']!r}")
    return ok


# ================================================================ PART 1
# The original 18 scenarios under the repaired expectations.
# ---------------------------------------------------------------- S0
out, exc = run(PROD_ROOT, real_d3st)
live = open(os.path.join(PROD_ROOT, "site", "dashboard.html"),
            encoding="utf-8").read()
live_counts = {s: live.count(s) for s in
               [RUNNING, NOT_GATED, "(route OPEN)", "1 of 5 models gated",
                "D3 full-Planck evidence RUNNING — Stage C, ΛCDM base"]}
ok = (exc is None
      and out["labels"] == {"lcdm": RUNNING, "cpl": NOT_GATED,
                            "fwe": NOT_GATED, "fwm": NOT_GATED_FWM,
                            "mf1": NOT_GATED}
      and out["gated_count"] == 1
      and out["c4_txt"] == ("D3 full-Planck evidence RUNNING — Stage C, "
                            "ΛCDM base; 1 of 5 models gated; ")
      and out["fwm_gate"].startswith("Fork-extension gates PASSED")
      and "stageC_lcdm_base.save — " in out["ck_cells"]["lcdm"]
      and out["evidence_states"]["lcdm"] == "checkpoint_only"
      and out["evidence_cells"]["lcdm"] == "None yet — no Stage C "
                                           "result filed"
      and out["blockers"] == [] and out["violations"] == []
      and out["record"]["narrative_check"]["agrees"] is True
      and live_counts[RUNNING] >= 1
      and live_counts["1 of 5 models gated"] >= 1)
record("S0", "Control — real inputs reproduce the live render",
       "identical labels/count/C4/evidence to the historical control; "
       "no blockers, no violations, narrative agrees",
       ok, f"exc={exc}; count={out['gated_count'] if out else None}; "
       f"c4={out['c4_txt']!r}; live counts={live_counts}",
       "S0")
consistency_check("S0", out)

# ---------------------------------------------------------------- S1
out, exc = run(make_tree("s1", emu={"cpl": pass_gate("cpl")}))
ok = (exc is None and out["gated_count"] == 1
      and "1 of 5 models gated" in out["c4_txt"]
      and out["labels"]["cpl"] == GATED_IDLE
      and out["labels"]["lcdm"] == NOT_GATED
      and out["labels"]["fwm"] == NOT_GATED_FWM
      and out["violations"] == [])
record("S1", "One valid gate-pass artefact",
       "'1 of 5 models gated'; CPL gated-idle; no violation",
       ok, f"exc={exc}; count={out['gated_count'] if out else None}; "
       f"cpl={out['labels']['cpl'] if out else None!r}", "S1")

# ---------------------------------------------------------------- S2
out, exc = run(make_tree("s2", emu={"cpl": pass_gate("cpl"),
                                   "fwe": pass_gate("fwe")}))
ok = (exc is None and out["gated_count"] == 2
      and "2 of 5 models gated" in out["c4_txt"])
record("S2", "Second gate-pass artefact (different model)",
       "'2 of 5 models gated'",
       ok, f"exc={exc}; count={out['gated_count'] if out else None}; "
       f"c4={out['c4_txt']!r}" if out else f"exc={exc}", "S2",
       "Derived programme state for a gated-but-not-sampling tree is "
       "'NOT RUNNING' (historical code copied the narrative RUNNING "
       "into the headline — the F-3 repair removes exactly that).")

# ---------------------------------------------------------------- S3
out, exc = run(make_tree("s3a", emu={"cpl": FAIL_GATE}))
ok = (exc is None and out["gated_count"] == 0
      and out["gate_dispositions"]["cpl"] == "FAIL"
      and out["labels"]["cpl"] == NOT_GATED and out["blockers"] == [])
record("S3a", "Artefact reports failure (only artefact)",
       "count 0; disposition FAIL (a valid failure is not a blocker)",
       ok, f"exc={exc}; count={out['gated_count'] if out else None}; "
       f"cpl={out['gate_dispositions']['cpl'] if out else None}", "S3a")
out, exc = run(make_tree("s3b", emu={"cpl": FAIL_GATE,
                                     "fwe": pass_gate("fwe")}))
ok = (exc is None and out["gated_count"] == 1
      and out["gated_lbls"] == ["FW-E"])
record("S3b", "Failure artefact alongside a passing one",
       "count 1 (FW-E only)",
       ok, f"exc={exc}; count={out['gated_count'] if out else None}; "
       f"gated={out['gated_lbls'] if out else None}", "S3b")

# ---------------------------------------------------------------- S4
out, exc = run(make_tree("s4a", emu={"cpl": "{not json",
                                     "fwe": pass_gate("fwe")}))
ok = (exc is None and out["gate_dispositions"]["cpl"] == "INVALID"
      and out["gated_count"] == 1
      and any("emu_cpl" in b["artifact"] for b in out["blockers"])
      and len(out["record"]["models"]) == 5)
record("S4a", "Malformed artefact — invalid JSON",
       "no exception; CPL INVALID + named publication blocker; FW-E "
       "still PASS and counted (per-model isolation)",
       ok, f"exc={exc}; cpl={out['gate_dispositions']['cpl'] if out else None}; "
       f"count={out['gated_count'] if out else None}; "
       f"blockers={len(out['blockers']) if out else None}", "S4a")
consistency_check("S4a", out)

out, exc = run(make_tree("s4b", emu={"cpl": {}, "fwe": pass_gate("fwe")}))
ok = (exc is None and out["gate_dispositions"]["cpl"] == "BLOCKED"
      and out["gated_count"] == 1
      and any("emu_cpl" in b["artifact"] for b in out["blockers"]))
record("S4b", "Malformed artefact — valid JSON, 'gate' key missing",
       "CPL BLOCKED (explicit disposition), not counted, blocker named",
       ok, f"exc={exc}; cpl={out['gate_dispositions']['cpl'] if out else None}; "
       f"count={out['gated_count'] if out else None}", "S4b",
       "Historical code degraded silently to not-gated; the repair "
       "makes the incomplete artefact an explicit BLOCKED disposition "
       "(spec §2 disposition set) — behaviour change is the repair.")

out, exc = run(make_tree("s4c", emu={"cpl": "[]",
                                     "fwe": pass_gate("fwe")}))
ok = (exc is None and out["gate_dispositions"]["cpl"] == "INVALID"
      and out["gated_count"] == 1 and len(out["blockers"]) == 1)
record("S4c", "Malformed artefact — JSON array instead of object",
       "no exception; CPL INVALID + blocker; FW-E counted",
       ok, f"exc={exc}; cpl={out['gate_dispositions']['cpl'] if out else None}; "
       f"count={out['gated_count'] if out else None}", "S4c")

out, exc = run(make_tree("s4d", emu={"cpl": {"gate": {"passed": "false"}},
                                     "fwe": pass_gate("fwe")}))
ok = (exc is None and out["gate_dispositions"]["cpl"] == "INVALID"
      and out["gated_count"] == 1 and out["gated_lbls"] == ["FW-E"]
      and len(out["blockers"]) == 1)
record("S4d", "Malformed artefact — passed as string 'false'",
       "CPL INVALID under the S-5 contract; NOT counted; count 1 "
       "(FW-E only); blocker named",
       ok, f"exc={exc}; cpl={out['gate_dispositions']['cpl'] if out else None}; "
       f"count={out['gated_count'] if out else None}; "
       f"gated={out['gated_lbls'] if out else None}", "S4d",
       "The F-2/S-5 silent miscount (historical count was 2) is now "
       "an explicit INVALID + blocker.")

out, exc = run(make_tree("s4e", emu={"fwe": pass_gate("fwe")},
                         fwm_gates=None))
ok = (exc is None and out["record"]["fwm_fork_gates"]["disposition"]
      == "BLOCKED" and "BLOCKED" in out["fwm_gate"]
      and out["gated_count"] == 1
      and any("fwm_gates" in b["artifact"] for b in out["blockers"])
      and out["labels"]["fwe"] == GATED_IDLE)
record("S4e", "fwm_gates.json absent entirely",
       "no exception; FW-M fork gates BLOCKED with named blocker; "
       "other rows derive normally",
       ok, f"exc={exc}; fwm text={out['fwm_gate'][:60]!r}..." if out
       else f"exc={exc}", "S4e")

out, exc = run(make_tree("s4f", emu={"fwe": pass_gate("fwe")},
                         fwm_gates="{}"))
ok = (exc is None and out["record"]["fwm_fork_gates"]["disposition"]
      == "BLOCKED" and len(out["blockers"]) == 1)
record("S4f", "fwm_gates.json present but missing gate_i/gate_ii",
       "no exception; BLOCKED + named blocker",
       ok, f"exc={exc}; blockers={len(out['blockers']) if out else None}",
       "S4f")

out, exc = run(make_tree("s4g", emu={"fwe": pass_gate("fwe")}),
               d3st={"state": "RUNNING"})
ok = (exc is None and out["gated_count"] == 1
      and out["c4_txt"] == ("D3 full-Planck evidence NOT RUNNING — "
                            "Stage C, — base; 1 of 5 models gated; ")
      and any(d["code"] == "narrative-incomplete"
              for d in out["diagnostics"]))
record("S4g", "d3_status missing the 'stage' key",
       "no exception; headline fully derived from artefacts; "
       "narrative-incomplete diagnostic recorded",
       ok, f"exc={exc}; c4={out['c4_txt']!r}" if out else f"exc={exc}",
       "S4g")

# ---------------------------------------------------------------- S5
out, exc = run(make_tree("s5a", emu={"cpl": pass_gate("cpl")},
                         ckpts=("cpl",)))
ok = (exc is None and out["gated_lbls"] == ["CPL"]
      and out["gated_count"] == 1 and out["labels"]["cpl"] == RUNNING
      and out["violations"] == [])
record("S5a", "Duplicate evidence for one model (gate-pass + checkpoint)",
       "counted once; label RUNNING; no consistency violation",
       ok, f"exc={exc}; gated={out['gated_lbls'] if out else None}; "
       f"cpl={out['labels']['cpl'] if out else None!r}", "S5a")
out, exc = run(make_tree(
    "s5b", emu={"cpl": pass_gate("cpl")},
    extra_files={"d3/results/emu_cpl_copy.json": json.dumps(pass_gate("cpl")),
                 "d3/results/emu_CPL.json": json.dumps(pass_gate("cpl"))}))
ok = (exc is None and out["gated_count"] == 1)
record("S5b", "Duplicate artefact files under other names",
       "count unchanged (1); only emu_<key>.json is read",
       ok, f"exc={exc}; count={out['gated_count'] if out else None}", "S5b")

# ---------------------------------------------------------------- S6
root6 = make_tree("s6", emu={"cpl": pass_gate("cpl")})
out1, exc1 = run(root6)
with open(os.path.join(root6, "d3", "results", "emu_cpl.json"),
          "w", encoding="utf-8") as f:
    json.dump(FAIL_GATE, f)
out2, exc2 = run(root6)
ok = (exc1 is None and exc2 is None and out1["gated_count"] == 1
      and out2["gated_count"] == 0
      and out2["labels"]["cpl"] == NOT_GATED)
record("S6", "Gate superseded/invalidated by a newer artefact",
       "operative artefact governs: count 1 -> 0, label reverts",
       ok, f"before={out1['gated_count'] if out1 else exc1}; "
       f"after={out2['gated_count'] if out2 else exc2}", "S6")

# ---------------------------------------------------------------- S7
out, exc = run(make_tree("s7", ckpts=("cpl",)))
ok = (exc is None and out["labels"]["cpl"] == VIOLATION_LABEL
      and len(out["violations"]) == 1
      and out["violations"][0]["code"] == "checkpoint-without-gate"
      and out["gated_count"] == 0
      and out["evidence_states"]["cpl"] == "checkpoint_only"
      and out["evidence_cells"]["cpl"] == "None yet — no Stage C "
                                          "result filed"
      and out["record"]["programme"]["evidence_numbers_exist"] is False)
record("S7", "Checkpoint exists without a gate pass and without evidence",
       "label = COMPUTATION DETECTED — REQUIRED GATE NOT VERIFIED; "
       "consistency violation raised; evidence state checkpoint_only, "
       "no evidence claim",
       ok, f"exc={exc}; cpl={out['labels']['cpl'] if out else None!r}; "
       f"violations={len(out['violations']) if out else None}", "S7",
       "Historical code rendered this tree 'Stage C — base sampling "
       "RUNNING' beside '0 of 5 models gated' (the S7 secondary "
       "observation); the repair separates the dimensions, per spec §5.")

# ---------------------------------------------------------------- S8
base8 = make_tree("s8", emu={"lcdm": pass_gate("lcdm")}, ckpts=("lcdm",))
out_base, exc_b = run(base8)
stale_detail = dict(real_d3st)
stale_detail["detail"] = ("Stage B, 0 of 5 models gated; Stage C has "
                          "not run. (stale historical narrative)")
out_a, exc_a = run(base8, stale_detail)
ok_a = (exc_b is None and exc_a is None
        and rendered(out_a) == rendered(out_base))
record("S8a", "Stale narrative in d3_status.detail vs current artefacts",
       "rendered outputs identical to the artefact-only baseline",
       ok_a, f"exc={exc_a}; identical={ok_a}", "S8a")
stale_head = {"state": "STAGE B",
              "stage": "Stage B — emulator training (historical)"}
out_h, exc_h = run(base8, stale_head)
ident_h = (rendered(out_h) == rendered(out_base)) if out_h else None
ok_h = (exc_h is None and ident_h
        and any(d["code"] == "narrative-mismatch"
                for d in out_h["diagnostics"]))
record("S8b", "Stale d3_status.state/stage vs current artefacts",
       "rendered outputs identical to the derived baseline (derived "
       "record governs); narrative-mismatch diagnostic recorded",
       ok_h, f"exc={exc_h}; identical={ident_h}; "
       f"c4={out_h['c4_txt']!r}" if out_h else f"exc={exc_h}", "S8b",
       "The F-3/S-6 defect (headline copied the stale narrative) is "
       "repaired: the headline is derived, and the disagreement is a "
       "recorded diagnostic instead of a rendered contradiction.")

# ================================================================ PART 2
# The S-5 twelve-row boolean contract, driven through validate_emu.
CONTRACT = [(True, "PASS"), (False, "FAIL"), ("true", "INVALID"),
            ("false", "INVALID"), ("False", "INVALID"), ("0", "INVALID"),
            (1, "INVALID"), (0, "INVALID"), (None, "INVALID"),
            ([], "INVALID"), ({}, "INVALID"), ("<missing>", "INVALID")]
for i, (val, want) in enumerate(CONTRACT):
    gate = {"rms_target": 0.1, "max_target": 0.5}
    if val != "<missing>":
        gate["passed"] = val
    art = {"model": "cpl", "gate": gate, "candidates": CANDS,
           "best": "rbf_local", "n_train": 10, "n_valid": 2}
    root = make_tree(f"contract{i}", emu={"cpl": art})
    rec = d3_status.validate_emu(root, "cpl")
    ok = rec["disposition"] == want
    record(f"B{i+1:02d}", f"S-5 contract: passed={val!r}",
           f"disposition {want}", ok,
           f"disposition {rec['disposition']}; diagnostics="
           f"{[d['code'] for d in rec['diagnostics']]}")

# ================================================================ PART 3
# Expanded families.
# --- artefact schema
nan_art = ('{"model": "cpl", "gate": {"rms_target": 0.1, '
           '"max_target": 0.5, "passed": true}, "candidates": '
           '[{"name": "rbf_local", "rms": NaN, "maxabs": 0.1}], '
           '"best": "rbf_local"}')
out, exc = run(make_tree("x1", emu={"cpl": nan_art}))
ok = (exc is None and out["gate_dispositions"]["cpl"] == "INVALID"
      and any("emu_cpl" in b["artifact"] for b in out["blockers"]))
record("X1", "Schema: non-finite candidate value (NaN)",
       "INVALID + blocker (numerical finiteness check)", ok,
       f"exc={exc}; cpl={out['gate_dispositions']['cpl'] if out else None}",
       note="Expanded family: artefact schema.")

bad_id = pass_gate("cpl")
bad_id["model"] = "fwe"
out, exc = run(make_tree("x2", emu={"cpl": bad_id}))
ok = (exc is None and out["gate_dispositions"]["cpl"] == "INVALID"
      and any(d["code"] == "model-identity" for d in out["diagnostics"]))
record("X2", "Schema: model-identity mismatch (artefact declares fwe)",
       "INVALID with model-identity diagnostic", ok,
       f"exc={exc}; cpl={out['gate_dispositions']['cpl'] if out else None}",
       note="Expanded family: artefact schema.")

out, exc = run(make_tree("x3", emu={}, base_emu=False))
okg, blockers = d3_status.publication_gate(
    os.path.join(TREES, "x3"), BASE_D3ST)
ok = (exc is None and out["gate_dispositions"]["lcdm"] == "NOT RUN"
      and any("emu_lcdm" in b["artifact"] for b in out["blockers"])
      and okg is False and len(blockers) >= 1)
record("X3", "Schema: mandatory lcdm artefact absent",
       "ΛCDM NOT RUN + publication blocker; build gate returns not-ok", ok,
       f"exc={exc}; blockers={len(out['blockers']) if out else None}; "
       f"gate_ok={okg}", note="Expanded family: artefact schema + "
       "publication behaviour.")

extra = pass_gate("cpl")
extra["unexpected_future_field"] = {"anything": 1}
out, exc = run(make_tree("x4", emu={"cpl": extra}))
ok = (exc is None and out["gate_dispositions"]["cpl"] == "PASS"
      and out["gated_count"] == 1)
record("X4", "Schema: unknown extra fields tolerated",
       "PASS; forward-compatible validation", ok,
       f"exc={exc}; cpl={out['gate_dispositions']['cpl'] if out else None}",
       note="Expanded family: artefact schema.")

# --- state consistency
out, exc = run(make_tree(
    "c3", emu={},
    extra_files={"d3/results/stageD_cpl.json":
                 json.dumps({"status": "complete", "lnZ": -40.1})}))
ok = (exc is None and out["evidence_states"]["cpl"] == "completed_valid"
      and any(v["code"] == "evidence-without-gate"
              for v in out["violations"])
      and "without a verified preceding gate"
      in out["evidence_cells"]["cpl"]
      and out["record"]["programme"]["evidence_numbers_exist"] is False)
record("C3", "Consistency: evidence artefact without a preceding gate",
       "state completed_valid BUT flagged ungated: violation raised, "
       "cell carries the flag, programme does not claim evidence numbers", ok,
       f"exc={exc}; ev={out['evidence_states']['cpl'] if out else None}; "
       f"cell={out['evidence_cells']['cpl'] if out else None!r}",
       note="Expanded family: state consistency.")

out, exc = run(make_tree(
    "c5", emu={"cpl": pass_gate("cpl")},
    extra_files={"d3/results/stageD_cpl.json":
                 json.dumps({"status": "complete", "lnZ": -40.1})}))
ok = (exc is None and out["evidence_states"]["cpl"] == "completed_valid"
      and out["violations"] == []
      and out["record"]["programme"]["evidence_numbers_exist"] is True)
record("C5", "Consistency: gated model with a valid evidence artefact",
       "completed_valid, no violation, programme evidence flag set", ok,
       f"exc={exc}; ev={out['evidence_states']['cpl'] if out else None}",
       note="Expanded family: state consistency (positive control for "
       "the seven-state evidence derivation).")

for st, want in (("provisional", "provisional"),
                 ("withdrawn", "withdrawn"),
                 ("superseded", "superseded")):
    out, exc = run(make_tree(
        f"c6-{st}", emu={"cpl": pass_gate("cpl")},
        extra_files={"d3/results/stageD_cpl.json":
                     json.dumps({"status": st, "lnZ": -40.1})}))
    ok = (exc is None and out["evidence_states"]["cpl"] == want
          and out["record"]["programme"]["evidence_numbers_exist"]
          is False)
    record(f"C6-{st}", f"Consistency: evidence status '{st}'",
           f"state {want}; not counted as filed evidence numbers", ok,
           f"exc={exc}; ev={out['evidence_states']['cpl'] if out else None}",
           note="Expanded family: seven-state evidence table.")

out, exc = run(make_tree(
    "c7", emu={"cpl": pass_gate("cpl")},
    extra_files={"d3/results/stageD_cpl.json": "{broken"}))
ok = (exc is None and out["evidence_states"]["cpl"] == "malformed"
      and any("stageD_cpl" in b["artifact"] for b in out["blockers"]))
record("C7", "Consistency: malformed evidence artefact",
       "state malformed + publication blocker", ok,
       f"exc={exc}; ev={out['evidence_states']['cpl'] if out else None}",
       note="Expanded family: state consistency + publication behaviour.")

# --- aggregation
allpass = {k: pass_gate(k) for k, _ in d3_status.MODELS}
out, exc = run(make_tree("a1", emu=allpass))
ok = (exc is None and out["gated_count"] == 5
      and "5 of 5 models gated" in out["c4_txt"])
record("A1", "Aggregation: all five models pass",
       "count 5; headline '5 of 5 models gated'", ok,
       f"exc={exc}; count={out['gated_count'] if out else None}",
       note="Expanded family: aggregation.")
consistency_check("A1", out)

out, exc = run(make_tree("a2", emu={"cpl": pass_gate("cpl"),
                                   "fwe": FAIL_GATE,
                                   "mf1": "{broken"}))
ok = (exc is None and out["gated_count"] == 1
      and out["gate_dispositions"]["fwe"] == "FAIL"
      and out["gate_dispositions"]["mf1"] == "INVALID"
      and out["labels"]["cpl"] == GATED_IDLE
      and len(out["blockers"]) == 1
      and "emu_mf1" in out["blockers"][0]["artifact"]
      and out["gate_dispositions"]["lcdm"] == "FAIL")
record("A2", "Aggregation: mixture of PASS + FAIL + INVALID",
       "count counts PASS only (1); FAIL stays a failure; INVALID "
       "isolated with its blocker; valid rows unaffected", ok,
       f"exc={exc}; count={out['gated_count'] if out else None}; "
       f"dispositions={out['gate_dispositions'] if out else None}",
       note="Expanded family: aggregation + isolation.")

out, exc = run(make_tree(
    "a3", emu={"cpl": pass_gate("cpl")},
    extra_files={"d3/results/emu_xxx.json": "{garbage"}))
ok = (exc is None and out["gated_count"] == 1 and out["blockers"] == [])
record("A3", "Aggregation: unknown-model artefact present",
       "ignored — only the five registered model artefacts are read", ok,
       f"exc={exc}; count={out['gated_count'] if out else None}",
       note="Expanded family: aggregation.")

root_a4 = make_tree("a4", emu={"cpl": pass_gate("cpl")})
out1, _ = run(root_a4)
with open(os.path.join(root_a4, "d3", "results", "emu_cpl.json"),
          "w", encoding="utf-8") as f:
    f.write("{corrupted")
out2, exc2 = run(root_a4)
ok = (exc2 is None and out1["gated_count"] == 1
      and out2["gated_count"] == 0
      and out2["gate_dispositions"]["cpl"] == "INVALID"
      and any("emu_cpl" in b["artifact"] for b in out2["blockers"]))
record("A4", "Aggregation: passing model becomes invalid",
       "count drops 1 -> 0; INVALID + blocker; NO fallback to the "
       "historical pass", ok,
       f"before={out1['gated_count'] if out1 else None}; "
       f"after={out2['gated_count'] if out2 else None}",
       note="Expanded family: aggregation (supersession by a malformed "
       "artefact degrades explicitly, never silently).")

# --- publication behaviour
okg, blockers = d3_status.publication_gate(PROD_ROOT, real_d3st)
record("P2", "Publication: control tree passes the build gate",
       "gate ok, zero blockers", okg is True and blockers == [],
       f"gate_ok={okg}; blockers={len(blockers)}",
       note="Expanded family: publication behaviour (the live build "
       "Gate 0 exercises the same function).")

with open(os.path.join(HERE, "results_v2.json"), "w",
          encoding="utf-8") as f:
    json.dump(results, f, indent=1, ensure_ascii=False)

lines = ["# C3/C4 derivation — behavioural regression suite v2 (repaired)",
         "",
         "Repaired code: production `site-tools/d3_status.py` (imported, "
         "not copied). Original 18 scenarios re-run under the "
         "REPAIR-SPEC-2026-12-20 expectations; historical observed "
         "behaviour from the original suite's results.json shown "
         "alongside. Plus the S-5 twelve-row boolean contract and the "
         "expanded families (artefact schema / state consistency / "
         "aggregation / publication behaviour).",
         "",
         "| ID | Scenario | Expected (repaired spec) | Repaired observed | Historical (v1 suite) | Verdict |",
         "|---|---|---|---|---|---|"]
for r in results:
    def cell(s):
        return str(s).replace("|", "\\|").replace("\n", " ")
    lines.append(f"| {r['id']} | {cell(r['scenario'])} | "
                 f"{cell(r['expected'])} | {cell(r['observed'])} | "
                 f"{cell(r['historical'] or '—')} | **{r['verdict']}** |")
n_pass = sum(1 for r in results if r["verdict"] == "PASS")
n_fail = sum(1 for r in results if r["verdict"] == "FAIL")
lines += ["", f"**Totals: {len(results)} runs — {n_pass} PASS, "
          f"{n_fail} FAIL.**"]
with open(os.path.join(HERE, "results_v2.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(lines) + "\n")
print(f"\n== {len(results)} runs: {n_pass} PASS, {n_fail} FAIL ==")
