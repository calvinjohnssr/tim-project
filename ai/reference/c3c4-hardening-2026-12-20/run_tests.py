#!/usr/bin/env python3
"""Behavioural regression harness for the C3/C4 D3-status derivation
(ChatGPT section 5 scenarios, adopted Dec 20, 2026).

Drives derivation.derive() -- the verbatim copy of production
sprint_gen.py lines 485-538 -- against synthetic d3 artifact trees and
asserts the rendered outputs. Production files are only READ (the
control scenario and the real fwm_gates.json baseline); synthetic trees
live under ./trees/. Nothing in site-tools/ or site/ is modified.

Run: python3 run_tests.py   (writes results.json, prints the table)
"""
import json
import os
import shutil
import sys
import traceback

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from derivation import derive  # noqa: E402

PROD_ROOT = "/home/hatch/workspace/tim-project"
REAL_FWM_GATES = os.path.join(PROD_ROOT, "d3", "results", "fwm_gates.json")
REAL_DATA = os.path.join(PROD_ROOT, "site", "data.json")
TREES = os.path.join(HERE, "trees")

PASS_GATE = {"gate": {"rms_target": 0.1, "max_target": 0.5, "passed": True}}
FAIL_GATE = {"gate": {"rms_target": 0.1, "max_target": 0.5, "passed": False}}

real_d3st = json.load(open(REAL_DATA, encoding="utf-8"))["d3_status"]
BASE_D3ST = {"state": real_d3st["state"], "stage": real_d3st["stage"]}

NOT_GATED = "Stage B — not yet gated"
NOT_GATED_FWM = "Stage B — not yet gated (route OPEN)"
GATED_IDLE = "Stage C — gated, sampling not yet running"
RUNNING = "Stage C — base sampling RUNNING"

results = []


def record(sid, name, expected, observed, verdict, note=""):
    results.append({"id": sid, "scenario": name, "expected": expected,
                    "observed": observed, "verdict": verdict, "note": note})
    print(f"[{verdict}] {sid} {name}\n    expected: {expected}\n"
          f"    observed: {observed}" + (f"\n    note: {note}" if note else ""))


def make_tree(name, emu=None, ckpts=(), fwm_gates="real", extra_files=None):
    """Build a synthetic artifact tree. emu: {key: obj-or-raw-string}."""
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
    # fwm_gates is None -> file absent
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
    """Return (outputs, exception-tuple-or-None)."""
    try:
        return derive(root, d3st), None
    except Exception as e:  # noqa: BLE001 - recording behaviour is the point
        return None, (type(e).__name__, str(e),
                      traceback.format_exc(limit=3))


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
      and live_counts[RUNNING] == 1 and live_counts[NOT_GATED] == 4
      and live_counts["(route OPEN)"] == 1
      and live_counts["1 of 5 models gated"] == 1)
record("S0", "Control — real inputs reproduce the live render",
       "labels RUNNING/not-gated x3/not-gated(route OPEN); count 1; "
       "c4 'RUNNING — Stage C, ΛCDM base; 1 of 5 models gated'",
       f"exc={exc}; labels={out['labels'] if out else None}; "
       f"count={out['gated_count'] if out else None}; "
       f"c4={out['c4_txt']!r}; live-page occurrence counts={live_counts}",
       "PASS" if ok else "FAIL")

# ---------------------------------------------------------------- S1
out, exc = run(make_tree("s1", emu={"cpl": PASS_GATE}))
ok = (exc is None and out["gated_count"] == 1
      and "1 of 5 models gated" in out["c4_txt"]
      and out["labels"]["cpl"] == GATED_IDLE
      and out["labels"]["lcdm"] == NOT_GATED
      and out["labels"]["fwm"] == NOT_GATED_FWM)
record("S1", "One valid gate-pass artifact",
       "'1 of 5 models gated'; CPL label gated-idle",
       f"exc={exc}; count={out['gated_count'] if out else None}; "
       f"cpl={out['labels']['cpl'] if out else None!r}",
       "PASS" if ok else "FAIL")

# ---------------------------------------------------------------- S2
out, exc = run(make_tree("s2", emu={"cpl": PASS_GATE, "fwe": PASS_GATE}))
ok = (exc is None and out["gated_count"] == 2
      and "2 of 5 models gated" in out["c4_txt"])
record("S2", "Second gate-pass artifact (different model)",
       "'2 of 5 models gated'",
       f"exc={exc}; count={out['gated_count'] if out else None}; "
       f"c4={out['c4_txt']!r}" if out else f"exc={exc}",
       "PASS" if ok else "FAIL")

# ---------------------------------------------------------------- S3
out, exc = run(make_tree("s3a", emu={"cpl": FAIL_GATE}))
ok_a = (exc is None and out["gated_count"] == 0
        and out["labels"]["cpl"] == NOT_GATED)
record("S3a", "Artifact reports failure (only artifact)",
       "gated count 0; CPL label not gated",
       f"exc={exc}; count={out['gated_count'] if out else None}; "
       f"cpl={out['labels']['cpl'] if out else None!r}",
       "PASS" if ok_a else "FAIL")
out, exc = run(make_tree("s3b", emu={"cpl": FAIL_GATE, "fwe": PASS_GATE}))
ok_b = (exc is None and out["gated_count"] == 1
        and out["gated_lbls"] == ["FW-E"])
record("S3b", "Failure artifact alongside a passing one",
       "gated count stays 1 (FW-E only); failure adds nothing",
       f"exc={exc}; count={out['gated_count'] if out else None}; "
       f"gated={out['gated_lbls'] if out else None}",
       "PASS" if ok_b else "FAIL")

# ---------------------------------------------------------------- S4
# Requirement (ChatGPT S5.4): malformed artifact -> validation failure
# or an explicit blocked state. Observed behaviour recorded per sub-case.
out, exc = run(make_tree("s4a", emu={"cpl": "{not json",
                                     "fwe": PASS_GATE}))
record("S4a", "Malformed artifact — invalid JSON",
       "validation failure or explicit blocked state",
       f"derive() raised {exc[0]}: {exc[1]}" if exc else
       f"no exception; count={out['gated_count']}",
       "DEVIATION",
       "Unhandled exception propagates out of the derivation (in "
       "production it aborts round2() page generation entirely). It is "
       "a failure, but not a validation failure or blocked state: no "
       "guard, no fallback, no rendered blocked marker.")

out, exc = run(make_tree("s4b", emu={"cpl": {}, "fwe": PASS_GATE}))
ok = (exc is None and out["gated_count"] == 1
      and out["labels"]["cpl"] == NOT_GATED)
record("S4b", "Malformed artifact — valid JSON, 'gate' key missing",
       "not counted as gated; no crash",
       f"exc={exc}; count={out['gated_count'] if out else None}; "
       f"cpl={out['labels']['cpl'] if out else None!r}",
       "PASS" if ok else "FAIL",
       "emu_passed() uses .get('gate', {}).get('passed'), so a missing "
       "gate block degrades gracefully to not-gated.")

out, exc = run(make_tree("s4c", emu={"cpl": "[]", "fwe": PASS_GATE}))
record("S4c", "Malformed artifact — JSON array instead of object",
       "validation failure or explicit blocked state",
       f"derive() raised {exc[0]}: {exc[1]}" if exc else
       f"no exception; count={out['gated_count']}",
       "DEVIATION",
       "Same unguarded-crash behaviour as S4a (.get on a list).")

out, exc = run(make_tree("s4d", emu={"cpl": {"gate": {"passed": "false"}},
                                     "fwe": PASS_GATE}))
record("S4d", "Malformed artifact — passed as string 'false'",
       "not counted as gated (the artifact reports failure)",
       f"exc={exc}; count={out['gated_count'] if out else None}; "
       f"gated={out['gated_lbls'] if out else None}",
       "DEVIATION",
       "bool('false') is True in Python, so a string-typed passed "
       "field is silently counted as a gate PASS. Silent miscount, "
       "no error of any kind.")

out, exc = run(make_tree("s4e", emu={"fwe": PASS_GATE}, fwm_gates=None))
record("S4e", "fwm_gates.json absent entirely",
       "validation failure or explicit blocked state",
       f"derive() raised {exc[0]}: {exc[1]}" if exc else
       f"no exception; count={out['gated_count']}",
       "DEVIATION",
       "The derivation reads fwm_gates.json unconditionally (twice); "
       "absence crashes the whole derivation, not just the FW-M row.")

out, exc = run(make_tree("s4f", emu={"fwe": PASS_GATE}, fwm_gates="{}"))
record("S4f", "fwm_gates.json present but missing gate_i/gate_ii",
       "validation failure or explicit blocked state",
       f"derive() raised {exc[0]}: {exc[1]}" if exc else
       f"no exception; count={out['gated_count']}",
       "DEVIATION",
       "KeyError on _fg['gate_i'] propagates unguarded.")

out, exc = run(make_tree("s4g", emu={"fwe": PASS_GATE}),
               d3st={"state": "RUNNING"})
record("S4g", "d3_status missing the 'stage' key",
       "validation failure or explicit blocked state",
       f"derive() raised {exc[0]}: {exc[1]}" if exc else
       f"no exception; c4={out['c4_txt']!r}",
       "DEVIATION",
       "KeyError propagates from the c4 composition; the per-model "
       "labels/count were computed but are lost with the exception.")

# ---------------------------------------------------------------- S5
out, exc = run(make_tree("s5a", emu={"cpl": PASS_GATE}, ckpts=("cpl",)))
ok = (exc is None and out["gated_lbls"] == ["CPL"]
      and out["gated_count"] == 1 and out["labels"]["cpl"] == RUNNING)
record("S5a", "Duplicate evidence for one model (gate-pass + checkpoint)",
       "model counted once; label RUNNING",
       f"exc={exc}; gated={out['gated_lbls'] if out else None}; "
       f"cpl={out['labels']['cpl'] if out else None!r}",
       "PASS" if ok else "FAIL",
       "gated_lbls is a comprehension over the fixed 5-model list, so "
       "each model can contribute at most one entry by construction.")
out, exc = run(make_tree(
    "s5b", emu={"cpl": PASS_GATE},
    extra_files={"d3/results/emu_cpl_copy.json": json.dumps(PASS_GATE),
                 "d3/results/emu_CPL.json": json.dumps(PASS_GATE)}))
ok = (exc is None and out["gated_count"] == 1)
record("S5b", "Duplicate artifact files under other names",
       "count unchanged (1); only emu_<key>.json is ever read",
       f"exc={exc}; count={out['gated_count'] if out else None}",
       "PASS" if ok else "FAIL")

# ---------------------------------------------------------------- S6
root6 = make_tree("s6", emu={"cpl": PASS_GATE})
out1, exc1 = run(root6)
with open(os.path.join(root6, "d3", "results", "emu_cpl.json"),
          "w", encoding="utf-8") as f:
    json.dump(FAIL_GATE, f)
out2, exc2 = run(root6)
ok = (exc1 is None and exc2 is None and out1["gated_count"] == 1
      and out2["gated_count"] == 0
      and out2["labels"]["cpl"] == NOT_GATED)
record("S6", "Gate superseded/invalidated by a newer artifact",
       "operative (current) artifact governs: count 1 -> 0, label reverts",
       f"before: count={out1['gated_count'] if out1 else exc1}; "
       f"after overwrite with passed=false: "
       f"count={out2['gated_count'] if out2 else exc2}, "
       f"cpl={out2['labels']['cpl'] if out2 else None!r}",
       "PASS" if ok else "FAIL",
       "Mechanism: the derivation keeps no history -- the current "
       "emu_<key>.json IS the disposition. Caveat: if the superseding "
       "artifact were malformed, S4a applies (crash, no fallback to "
       "the historical pass).")

# ---------------------------------------------------------------- S7
out, exc = run(make_tree("s7", ckpts=("cpl",)))
src = open(os.path.join(PROD_ROOT, "site-tools", "sprint_gen.py"),
           encoding="utf-8").read()
ev_literals = ['"None yet — no Stage C result filed"', '"None yet"',
               "<strong>no D3 evidence numbers exist yet</strong>"]
ev_hardcoded = all(s in src for s in ev_literals)
ok = (exc is None and out["labels"]["cpl"] == RUNNING
      and out["running_lbl"] == "CPL" and out["gated_count"] == 0
      and "evidence" not in out and ev_hardcoded)
record("S7", "Checkpoint exists without completed evidence",
       "no completed-evidence claim is rendered",
       f"exc={exc}; cpl label={out['labels']['cpl'] if out else None!r}; "
       f"gated count={out['gated_count'] if out else None}; the "
       f"derivation returns no evidence output at all, and the "
       f"production 'Evidence available' cells + the 'no D3 evidence "
       f"numbers exist yet' line are hard-coded literals in "
       f"sprint_gen.py (verified present verbatim: {ev_hardcoded})",
       "PASS" if ok else "FAIL",
       "Behaviour is correct today but by CONSTANT, not derivation: "
       "if a Stage C result were filed, the page would still render "
       "'None yet' until sprint_gen.py is edited. Secondary "
       "observation: checkpoint existence outranks the gate in "
       "stage_label, so this tree renders CPL as 'Stage C — base "
       "sampling RUNNING' while the count says '0 of 5 models gated'.")

# ---------------------------------------------------------------- S8
base8 = make_tree("s8", emu={"lcdm": PASS_GATE}, ckpts=("lcdm",))
out_base, exc_b = run(base8)
stale_detail = dict(real_d3st)
stale_detail["detail"] = ("Stage B, 0 of 5 models gated; Stage C has "
                          "not run. (stale historical narrative)")
out_a, exc_a = run(base8, stale_detail)
ok_a = (exc_b is None and exc_a is None and out_a == out_base)
record("S8a", "Stale narrative in d3_status.detail vs current artifacts",
       "current artifacts govern; detail has no effect on the render",
       f"exc={exc_a}; outputs identical to artifact-only baseline: "
       f"{ok_a}",
       "PASS" if ok_a else "FAIL",
       "The derivation block never reads d3_status['detail'] "
       "(verified in the extracted copy: only ['state'] and ['stage'] "
       "are accessed).")
stale_head = {"state": "STAGE B",
              "stage": "Stage B — emulator training (historical)"}
out_h, exc_h = run(base8, stale_head)
record("S8b", "Stale d3_status.state/stage vs current artifacts",
       "the current authoritative state governs the rendered status",
       f"exc={exc_h}; labels lcdm="
       f"{out_h['labels']['lcdm'] if out_h else None!r}, "
       f"count={out_h['gated_count'] if out_h else None}, but "
       f"c4={out_h['c4_txt']!r}" if out_h else f"exc={exc_h}",
       "DEVIATION",
       "Split behaviour: per-model labels and the gated count are "
       "artifact-derived and govern correctly, but the C4 headline's "
       "state/stage tokens are copied verbatim from the narrative "
       "fields d3_status['state']/['stage'] -- with stale fields the "
       "headline contradicts the table on the same page ('STAGE B — "
       "Stage B ... 1 of 5 models gated' over a Stage C RUNNING row). "
       "No live misrender today: the real d3_status agrees with the "
       "artifacts (S0). The risk is a stale data.json edit silently "
       "desyncing the headline from the derived rows.")

with open(os.path.join(HERE, "results.json"), "w", encoding="utf-8") as f:
    json.dump(results, f, indent=1, ensure_ascii=False)
n_pass = sum(1 for r in results if r["verdict"] == "PASS")
n_dev = sum(1 for r in results if r["verdict"] == "DEVIATION")
n_fail = sum(1 for r in results if r["verdict"] == "FAIL")
print(f"\n== {len(results)} scenario runs: {n_pass} PASS, "
      f"{n_dev} DEVIATION, {n_fail} FAIL ==")
