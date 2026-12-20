# C3/C4 derivation — behavioural regression tests

**Date:** Dec 20, 2026 · **Status:** STAGING ONLY — nothing in `site-tools/` or `site/` was modified, nothing shipped.
**Code under test:** the C3/C4 D3-status derivation block of `site-tools/sprint_gen.py` (`round2()`, lines 485–538 as shipped in the generator-repairs pass), extracted mechanically by `extract_derivation.py` into `derivation.py`. Fidelity: the copy differs from the production slice on exactly 5 lines — the documented substitutions (`ROOT` → parameter, `data["d3_status"]` → argument) — proven by the extractor's diff check.
**Harness:** `run_tests.py` drives the copy against synthetic `d3/results` + `d3/checkpoints` trees (kept under `trees/` as minimal reproductions) and, for the control, against the real production tree read-only. Machine-readable results: `results.json`.

## Results table

| ID | Scenario | Expected (ChatGPT §5) | Observed | Verdict |
|---|---|---|---|---|
| S0 | Control — real inputs | Live values reproduced exactly | Labels ΛCDM RUNNING, CPL/FW-E/MF-1 not gated, FW-M not gated (route OPEN); count 1; C4 = "D3 full-Planck evidence RUNNING — Stage C, ΛCDM base; 1 of 5 models gated; "; all five strings match the live dashboard.html occurrence counts | **PASS** |
| S1 | One valid gate-pass artifact | "1 of 5 models gated" | Count 1; CPL label "Stage C — gated, sampling not yet running" | **PASS** |
| S2 | Second gate-pass artifact, different model | "2 of 5 models gated" | Count 2; C4 carries "2 of 5 models gated" | **PASS** |
| S3a | Artifact reports failure (only artifact) | Count does not increase | Count 0; CPL label "Stage B — not yet gated" | **PASS** |
| S3b | Failure artifact + one passing artifact | Count reflects only the pass | Count 1 (FW-E only) | **PASS** |
| S4a | Malformed: invalid JSON in emu file | Validation failure or explicit blocked state | Unhandled `JSONDecodeError` propagates out of the derivation | **DEVIATION → F-1** |
| S4b | Malformed: valid JSON, `gate` key missing | Not counted; no crash | Not counted; no crash (`.get` chain degrades gracefully) | **PASS** |
| S4c | Malformed: JSON array instead of object | Validation failure or explicit blocked state | Unhandled `AttributeError` ('list' object has no attribute 'get') | **DEVIATION → F-1** |
| S4d | Malformed: `passed` as string `"false"` | Not counted (artifact reports failure) | **Counted as a gate PASS** — `bool("false")` is `True`; silent miscount, no error | **DEVIATION → F-2** |
| S4e | `fwm_gates.json` absent | Validation failure or explicit blocked state | Unhandled `FileNotFoundError`; whole derivation dies, not just the FW-M row | **DEVIATION → F-1** |
| S4f | `fwm_gates.json` missing `gate_i`/`gate_ii` | Validation failure or explicit blocked state | Unhandled `KeyError: 'gate_i'` | **DEVIATION → F-1** |
| S4g | `d3_status` missing `stage` key | Validation failure or explicit blocked state | Unhandled `KeyError: 'stage'` at the C4 composition; computed labels/count lost with the exception | **DEVIATION → F-1** |
| S5a | Duplicate evidence for one model (gate-pass + checkpoint) | Model counted once | `gated_lbls == ["CPL"]`, count 1, label RUNNING — at most one entry per model by construction (comprehension over the fixed 5-model list) | **PASS** |
| S5b | Duplicate artifact files under other names | Count unchanged | Count 1; only the fixed filename `emu_<key>.json` is ever read | **PASS** |
| S6 | Gate superseded by a newer artifact | Operative disposition governs | Overwriting emu_cpl pass → fail moves count 1 → 0 and reverts the label | **PASS** (mechanism note below) |
| S7 | Checkpoint exists, no completed evidence | No completed-evidence claim rendered | Derivation produces no evidence output; the rendered "Evidence available" cells and "no D3 evidence numbers exist yet" are hard-coded literals in `sprint_gen.py` | **PASS** (mechanism observation below) |
| S8a | Stale narrative in `d3_status.detail` | Current artifacts govern | Outputs byte-identical to baseline — the block never reads `detail` | **PASS** |
| S8b | Stale `d3_status.state`/`stage` | Current authoritative state governs the rendered status | Rows and count govern correctly, but the C4 headline copies the stale narrative verbatim: "…STAGE B — Stage B, ΛCDM base; 1 of 5 models gated; " over a Stage C RUNNING table | **DEVIATION → F-3** |

**Totals: 18 runs — 11 PASS, 7 DEVIATION (3 findings), 0 FAIL.**

## Findings (for the corrections record)

**F-1 — No validation layer: malformed artifacts crash the whole derivation instead of producing a blocked state.** (S4a, S4c, S4e, S4f, S4g)
`load_json` is a bare `json.load`, and the block dereferences artifact fields (`_fg["gate_i"]`, `d3st["stage"]`) without guards. Any malformed input — invalid JSON, a JSON array in place of an object, a missing `fwm_gates.json`, an incomplete one, a missing `d3_status` key — raises an unhandled exception that propagates out of the derivation; in production that aborts the entire `round2()` dashboard generation, not just the affected model's row. There is no explicit blocked state and no per-model isolation. Minimal reproductions: `trees/s4a`, `trees/s4c`, `trees/s4e`, `trees/s4f` (and the S4g input in `run_tests.py`). The one graceful malformed case is a missing `gate` key (S4b), which the `.get("gate", {})` chain absorbs. *Context, same pattern, outside the tested block:* `round2()` also hard-requires `stageC_lcdm_base.save` (`os.stat`, ~line 473) and `emu_lcdm.json` (~line 475) above the block, so the current page generation would likewise crash if the ΛCDM checkpoint or emu file disappeared.

**F-2 — String-typed `passed` is silently counted as a gate pass.** (S4d)
`emu_passed()` returns `bool(...get("passed"))`; for an artifact carrying `"passed": "false"` (a string, as a hand-edited or differently-generated JSON might), `bool("false")` is `True` and the model is counted as gated — a silent miscount with no error of any kind. The count is correct only as long as every artifact writes a real JSON boolean (today's do — S0). Minimal reproduction: `trees/s4d` (count 2 where the CPL artifact reports failure).

**F-3 — The C4 headline's state/stage tokens are narrative-carried, not derived.** (S8b)
The per-model labels and the gated count are artifact-derived and behave correctly under every scenario, including supersession (S6). But the C4 sentence takes its state and stage words verbatim from `data.json`'s `d3_status["state"]` / `["stage"]`. With stale narrative fields the headline contradicts the derived table on the same page (reproduction: `trees/s8` driven with the stale-head dict in `run_tests.py`). **No live misrender exists today** — S0 confirms the real `d3_status` agrees with the artifacts. The exposure is forward-looking: a stale `data.json` edit would silently desync the headline from the rows beneath it, which is exactly the failure mode the C3/C4 derivation repair was meant to remove from the rest of the block.

## Observations (expected behaviour holds; mechanism worth knowing)

- **S6 mechanism:** supersession works because the derivation keeps no history — the current `emu_<key>.json` *is* the disposition. The flip side belongs to F-1: a malformed superseding artifact crashes rather than falling back to the historical pass.
- **S7 mechanism:** "no completed-evidence claim" is guaranteed by hard-coded literals (`"None yet"`, `"None yet — no Stage C result filed"`, `<strong>no D3 evidence numbers exist yet</strong>`), not by derivation. Correct today, but a filed Stage C result would not change the rendered evidence cells until `sprint_gen.py` is edited — the evidence column is the one part of the C3/C4 block the Dec 20 repair left un-derived.
- **S7 secondary:** checkpoint existence outranks the gate in `stage_label`, so a never-gated model with a checkpoint file renders "Stage C — base sampling RUNNING" while the count reads "0 of 5 models gated" — a state the code can produce that reads as internally inconsistent.
- **S2 cosmetic:** with gated models but nothing running, the C4 sentence renders "— base;" (the `running_lbl` default) — faithful production behaviour, noted for completeness.

## Files

- [derivation.py](sandbox://workspace/tim-project/site-staging/c3c4-tests/derivation.py) — the verbatim production copy under test
- [extract_derivation.py](sandbox://workspace/tim-project/site-staging/c3c4-tests/extract_derivation.py) — mechanical extractor + fidelity proof
- [run_tests.py](sandbox://workspace/tim-project/site-staging/c3c4-tests/run_tests.py) — the harness (18 scenario runs)
- [results.json](sandbox://workspace/tim-project/site-staging/c3c4-tests/results.json) — machine-readable results
- `trees/` — the synthetic artifact trees (minimal reproductions for every scenario, incl. F-1/F-2)
