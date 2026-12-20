# C3/C4 Adversarial Self-Review — CG-C3C4-01 §7/§8

Executed Dec 20, 2026 against the packaged production reducer (`production/d3_status.py`, SHA-256 bbfbd780363a15d774244acc5ed7cc0a397f74ff0d5689f7912a91e965719cf2 — byte-identical to the shipped site-tools module). Every case ran against an isolated synthetic tree under /tmp; the live D3 chain and the production workspace were only read (the real fwm_gates.json served as the healthy background artefact). HANDLED is claimed only where the behaviour was actually executed and observed in this run — never from source inspection alone. Cases A13/A14 concern the shipped generation code around the reducer; their evidence types are labelled explicitly in each case. The reducer was NOT modified: every FINDING is reported for a separately identified future repair revision.

Baseline for effect fields: the healthy background tree (lcdm valid FAIL gate + real fwm_gates) yields gated_count=0, 0 publication blockers, programme state per artefacts.

| ID | Target | Disposition |
|---|---|---|
| A1 | Duplicate JSON object keys | **FINDING** |
| A2a | Nonfinite constant — gate.rms_target = NaN | **HANDLED** |
| A2b | Nonfinite constant — candidate rms = Infinity | **HANDLED** |
| A2c | Nonfinite constant — gate.passed = NaN | **HANDLED** |
| A2d | Nonfinite evidence value — stageD lnZ = NaN | **HANDLED** |
| A2e | Nonfinite constant in an unvalidated field (n_train) | **HANDLED** |
| A3a | Unexpected nested field type | **HANDLED** |
| A3b | Unexpected nested field type | **HANDLED** |
| A3c | Unexpected nested field type | **HANDLED** |
| A3d | Unexpected nested field type — fwm_gates gate_i | **HANDLED** |
| A4 | Incorrect model identity | **HANDLED** |
| A5 | Incorrect revision / provenance | **FINDING** |
| A6 | Stale artefact | **FINDING** |
| A7 | Conflicting evidence artefact | **HANDLED** |
| A8-withdrawn | Evidence status 'withdrawn' | **HANDLED** |
| A8-superseded | Evidence status 'superseded' | **HANDLED** |
| A8-provisional | Evidence status 'provisional' | **HANDLED** |
| A9 | Valid FAIL vs malformed INVALID | **HANDLED** |
| A10 | Missing mandatory artefacts | **HANDLED** |
| A11 | Artefact changes during generation (hash/read race) | **FINDING** |
| A12a | Checkpoint disappears between exists() and stat() | **FINDING** |
| A12b | Checkpoint path is a directory | **FINDING** |
| A13 | Status-record persistence failure (generation code) | **FINDING** |
| A14 | Different snapshots consumed by different generators | **FINDING** |

## A1 — Duplicate JSON object keys

- **Exact input mutation:** emu_cpl.json carries the 'gate' key twice: first passed:false, then passed:true
- **Expected behaviour:** duplicate keys rejected or diagnosed; the artefact must not pass on an ambiguous document
- **Actual observed behaviour:** disposition=PASS; evidence_state=none; stage label='Stage C — gated, sampling not yet running'
- **Exit status:** returned normally
- **Diagnostics:** []
- **Affected model:** cpl
- **Effect on aggregate gate count:** gated_count=1
- **Effect on displayed status:** headline='D3 full-Planck evidence NOT RUNNING — Stage C, — base; 1 of 5 models gated; '
- **Effect on publication certification:** publication_blockers=0
- **Disposition:** **FINDING**
- **Note:** json.load keeps the LAST occurrence; no object_pairs_hook duplicate detection exists in _load_artifact. No diagnostic.

## A2a — Nonfinite constant — gate.rms_target = NaN

- **Exact input mutation:** raw JSON with rms_target: NaN
- **Expected behaviour:** INVALID (nonfinite rejected)
- **Actual observed behaviour:** disposition=INVALID; evidence_state=none; stage label='BLOCKED — gate artefact invalid (see D3 status record)'
- **Exit status:** returned normally
- **Diagnostics:** ['gate-nonfinite']
- **Affected model:** cpl
- **Effect on aggregate gate count:** gated_count=0
- **Effect on displayed status:** headline='D3 full-Planck evidence BLOCKED — emu artefact for CPL is INVALID — publication certification blocked (S-4 fail-closed); gated count not certified; '
- **Effect on publication certification:** publication_blockers=1
- **Disposition:** **HANDLED**

## A2b — Nonfinite constant — candidate rms = Infinity

- **Exact input mutation:** raw JSON with candidate rms: Infinity
- **Expected behaviour:** INVALID (nonfinite rejected)
- **Actual observed behaviour:** disposition=INVALID; evidence_state=none; stage label='BLOCKED — gate artefact invalid (see D3 status record)'
- **Exit status:** returned normally
- **Diagnostics:** ['candidate-nonfinite']
- **Affected model:** cpl
- **Effect on aggregate gate count:** gated_count=0
- **Effect on displayed status:** headline='D3 full-Planck evidence BLOCKED — emu artefact for CPL is INVALID — publication certification blocked (S-4 fail-closed); gated count not certified; '
- **Effect on publication certification:** publication_blockers=1
- **Disposition:** **HANDLED**
- **Note:** NaN variant covered by suite X1.

## A2c — Nonfinite constant — gate.passed = NaN

- **Exact input mutation:** raw JSON with passed: NaN
- **Expected behaviour:** INVALID under S-5 (not a boolean)
- **Actual observed behaviour:** disposition=INVALID; evidence_state=none; stage label='BLOCKED — gate artefact invalid (see D3 status record)'
- **Exit status:** returned normally
- **Diagnostics:** ['gate-passed-type']
- **Affected model:** cpl
- **Effect on aggregate gate count:** gated_count=0
- **Effect on displayed status:** headline='D3 full-Planck evidence BLOCKED — emu artefact for CPL is INVALID — publication certification blocked (S-4 fail-closed); gated count not certified; '
- **Effect on publication certification:** publication_blockers=1
- **Disposition:** **HANDLED**

## A2d — Nonfinite evidence value — stageD lnZ = NaN

- **Exact input mutation:** stageD_cpl.json status complete with lnZ: NaN
- **Expected behaviour:** evidence malformed + publication blocker
- **Actual observed behaviour:** disposition=PASS; evidence_state=malformed; stage label='Stage C — gated, sampling not yet running'
- **Exit status:** returned normally
- **Diagnostics:** ['evidence-malformed']
- **Affected model:** cpl
- **Effect on aggregate gate count:** gated_count=1
- **Effect on displayed status:** headline='D3 full-Planck evidence BLOCKED — evidence artefact for CPL is malformed — publication certification blocked (S-4 fail-closed); gated count not certified; '
- **Effect on publication certification:** publication_blockers=1
- **Disposition:** **HANDLED**

## A2e — Nonfinite constant in an unvalidated field (n_train)

- **Exact input mutation:** raw JSON with n_train: NaN alongside a valid PASS gate
- **Expected behaviour:** parse-level rejection would be strictest; field-level validation leaves it inert
- **Actual observed behaviour:** disposition=PASS; evidence_state=none; stage label='Stage C — gated, sampling not yet running'
- **Exit status:** returned normally
- **Diagnostics:** []
- **Affected model:** cpl
- **Effect on aggregate gate count:** gated_count=1
- **Effect on displayed status:** headline='D3 full-Planck evidence NOT RUNNING — Stage C, — base; 1 of 5 models gated; '
- **Effect on publication certification:** publication_blockers=0
- **Disposition:** **HANDLED**
- **Note:** json.load ACCEPTS NaN/Infinity (no parse_constant restriction); all load-bearing fields are _finite()-validated (A2a-A2d), so this value is parsed but cannot affect any disposition, count, or displayed string. Recorded as HANDLED (inert) with the parse-level caveat stated.

## A3a — Unexpected nested field type

- **Exact input mutation:** 'gate' is a JSON array
- **Expected behaviour:** INVALID with a type diagnostic
- **Actual observed behaviour:** disposition=INVALID; evidence_state=none; stage label='BLOCKED — gate artefact invalid (see D3 status record)'
- **Exit status:** returned normally
- **Diagnostics:** ['gate-type']
- **Affected model:** cpl
- **Effect on aggregate gate count:** gated_count=0
- **Effect on displayed status:** headline='D3 full-Planck evidence BLOCKED — emu artefact for CPL is INVALID — publication certification blocked (S-4 fail-closed); gated count not certified; '
- **Effect on publication certification:** publication_blockers=1
- **Disposition:** **HANDLED**

## A3b — Unexpected nested field type

- **Exact input mutation:** 'candidates' is an object, not a list
- **Expected behaviour:** INVALID with a type diagnostic
- **Actual observed behaviour:** disposition=INVALID; evidence_state=none; stage label='BLOCKED — gate artefact invalid (see D3 status record)'
- **Exit status:** returned normally
- **Diagnostics:** ['candidates-missing']
- **Affected model:** cpl
- **Effect on aggregate gate count:** gated_count=0
- **Effect on displayed status:** headline='D3 full-Planck evidence BLOCKED — emu artefact for CPL is INVALID — publication certification blocked (S-4 fail-closed); gated count not certified; '
- **Effect on publication certification:** publication_blockers=1
- **Disposition:** **HANDLED**

## A3c — Unexpected nested field type

- **Exact input mutation:** candidate entry is a string, not an object
- **Expected behaviour:** INVALID with a type diagnostic
- **Actual observed behaviour:** disposition=INVALID; evidence_state=none; stage label='BLOCKED — gate artefact invalid (see D3 status record)'
- **Exit status:** returned normally
- **Diagnostics:** ['candidate-nonfinite']
- **Affected model:** cpl
- **Effect on aggregate gate count:** gated_count=0
- **Effect on displayed status:** headline='D3 full-Planck evidence BLOCKED — emu artefact for CPL is INVALID — publication certification blocked (S-4 fail-closed); gated count not certified; '
- **Effect on publication certification:** publication_blockers=1
- **Disposition:** **HANDLED**

## A3d — Unexpected nested field type — fwm_gates gate_i

- **Exact input mutation:** gate_i is the string 'yes', not an object
- **Expected behaviour:** fwm gates INVALID + publication blocker
- **Actual observed behaviour:** disposition=INVALID; evidence_state=none; stage label='Stage B — not yet gated'
- **Exit status:** returned normally
- **Diagnostics:** []
- **Affected model:** fwm (FW-M fork gates)
- **Effect on aggregate gate count:** gated_count=0
- **Effect on displayed status:** headline='D3 full-Planck evidence BLOCKED — mandatory artefact fwm_gates.json is INVALID — publication certification blocked (S-4 fail-closed); gated count not certified; '
- **Effect on publication certification:** publication_blockers=1
- **Disposition:** **HANDLED**

## A4 — Incorrect model identity

- **Exact input mutation:** emu_cpl.json declares "model": "lcdm"
- **Expected behaviour:** INVALID (model-identity)
- **Actual observed behaviour:** disposition=INVALID; evidence_state=none; stage label='BLOCKED — gate artefact invalid (see D3 status record)'
- **Exit status:** returned normally
- **Diagnostics:** ['model-identity']
- **Affected model:** cpl
- **Effect on aggregate gate count:** gated_count=0
- **Effect on displayed status:** headline='D3 full-Planck evidence BLOCKED — emu artefact for CPL is INVALID — publication certification blocked (S-4 fail-closed); gated count not certified; '
- **Effect on publication certification:** publication_blockers=1
- **Disposition:** **HANDLED**
- **Note:** Covered by suite X2 (artefact declares fwe there).

## A5 — Incorrect revision / provenance

- **Exact input mutation:** valid PASS gate plus revision='bogus-999', provenance='unknown', generated_by='nobody'
- **Expected behaviour:** INTENDED (repair spec S-4 validation list): revision/provenance are validated; an incorrect revision is INVALID or diagnosed
- **Actual observed behaviour:** disposition=PASS; evidence_state=none; stage label='Stage C — gated, sampling not yet running'
- **Exit status:** returned normally
- **Diagnostics:** []
- **Affected model:** cpl
- **Effect on aggregate gate count:** gated_count=1
- **Effect on displayed status:** headline='D3 full-Planck evidence NOT RUNNING — Stage C, — base; 1 of 5 models gated; '
- **Effect on publication certification:** publication_blockers=0
- **Disposition:** **FINDING**
- **Note:** The artefact conventions define NO revision/provenance fields, so nothing exists to validate against; the fields are ignored (cf. suite X4: unknown extra fields tolerated). The spec item is unimplementable until the conventions define such fields.

## A6 — Stale artefact

- **Exact input mutation:** valid PASS gate artefact with mtime set 30 days in the past
- **Expected behaviour:** staleness detected or at least diagnosed
- **Actual observed behaviour:** disposition=PASS; evidence_state=none; stage label='Stage C — gated, sampling not yet running'
- **Exit status:** returned normally
- **Diagnostics:** []
- **Affected model:** cpl
- **Effect on aggregate gate count:** gated_count=1
- **Effect on displayed status:** headline='D3 full-Planck evidence NOT RUNNING — Stage C, — base; 1 of 5 models gated; '
- **Effect on publication certification:** publication_blockers=0
- **Disposition:** **FINDING**
- **Note:** No freshness check exists for gate artefacts; a well-formed artefact from a superseded run is indistinguishable from a current one.

## A7 — Conflicting evidence artefact

- **Exact input mutation:** stageD_cpl.json claims complete evidence (lnZ -38.1) while the emulator gate is FAIL
- **Expected behaviour:** state-consistency violation raised; evidence flagged ungated
- **Actual observed behaviour:** disposition=FAIL; evidence_state=completed_valid; stage label='Stage B — not yet gated'
- **Exit status:** returned normally
- **Diagnostics:** ['evidence-without-gate']; consistency violations: ['evidence-without-gate']
- **Affected model:** cpl
- **Effect on aggregate gate count:** gated_count=0
- **Effect on displayed status:** headline='D3 full-Planck evidence NOT RUNNING — Stage B, — base; 0 of 5 models gated; '
- **Effect on publication certification:** publication_blockers=0
- **Disposition:** **HANDLED**
- **Note:** Covered by suite C3. Two evidence FILES cannot conflict: the convention fixes one path per model.

## A8-withdrawn — Evidence status 'withdrawn'

- **Exact input mutation:** stageD_cpl.json with status 'withdrawn' on a gated model
- **Expected behaviour:** evidence state 'withdrawn' with its prescribed cell text
- **Actual observed behaviour:** disposition=PASS; evidence_state=withdrawn; stage label='Stage C — gated, sampling not yet running'
- **Exit status:** returned normally
- **Diagnostics:** []
- **Affected model:** cpl
- **Effect on aggregate gate count:** gated_count=1
- **Effect on displayed status:** headline='D3 full-Planck evidence NOT RUNNING — Stage C, — base; 1 of 5 models gated; '
- **Effect on publication certification:** publication_blockers=0
- **Disposition:** **HANDLED**
- **Note:** Suite C6 family.

## A8-superseded — Evidence status 'superseded'

- **Exact input mutation:** stageD_cpl.json with status 'superseded' on a gated model
- **Expected behaviour:** evidence state 'superseded' with its prescribed cell text
- **Actual observed behaviour:** disposition=PASS; evidence_state=superseded; stage label='Stage C — gated, sampling not yet running'
- **Exit status:** returned normally
- **Diagnostics:** []
- **Affected model:** cpl
- **Effect on aggregate gate count:** gated_count=1
- **Effect on displayed status:** headline='D3 full-Planck evidence NOT RUNNING — Stage C, — base; 1 of 5 models gated; '
- **Effect on publication certification:** publication_blockers=0
- **Disposition:** **HANDLED**
- **Note:** Suite C6 family.

## A8-provisional — Evidence status 'provisional'

- **Exact input mutation:** stageD_cpl.json with status 'provisional' on a gated model
- **Expected behaviour:** evidence state 'provisional' with its prescribed cell text
- **Actual observed behaviour:** disposition=PASS; evidence_state=provisional; stage label='Stage C — gated, sampling not yet running'
- **Exit status:** returned normally
- **Diagnostics:** []
- **Affected model:** cpl
- **Effect on aggregate gate count:** gated_count=1
- **Effect on displayed status:** headline='D3 full-Planck evidence NOT RUNNING — Stage C, — base; 1 of 5 models gated; '
- **Effect on publication certification:** publication_blockers=0
- **Disposition:** **HANDLED**
- **Note:** Suite C6 family.

## A9 — Valid FAIL vs malformed INVALID

- **Exact input mutation:** two trees: passed:false (valid FAIL) and passed:'false' (malformed)
- **Expected behaviour:** FAIL excluded from count with NO blocker; the string form INVALID WITH a publication blocker
- **Actual observed behaviour:** disposition=INVALID; evidence_state=none; stage label='BLOCKED — gate artefact invalid (see D3 status record)'
- **Exit status:** returned normally
- **Diagnostics:** ['gate-passed-type']
- **Affected model:** cpl
- **Effect on aggregate gate count:** gated_count=0
- **Effect on displayed status:** headline='D3 full-Planck evidence BLOCKED — emu artefact for CPL is INVALID — publication certification blocked (S-4 fail-closed); gated count not certified; '
- **Effect on publication certification:** publication_blockers=1
- **Disposition:** **HANDLED**
- **Note:** FAIL tree: disposition=FAIL, blockers=0. String tree: disposition=INVALID, blockers=1. S-5 contract; suite B01-B12, S3a, S4d.

## A10 — Missing mandatory artefacts

- **Exact input mutation:** empty results tree: emu_lcdm.json and fwm_gates.json both absent
- **Expected behaviour:** programme BLOCKED with one publication blocker per mandatory artefact
- **Actual observed behaviour:** disposition=NOT RUN; evidence_state=none; stage label='Stage B — not yet gated'
- **Exit status:** returned normally
- **Diagnostics:** []
- **Affected model:** lcdm + fwm (both mandatory)
- **Effect on aggregate gate count:** gated_count=0
- **Effect on displayed status:** headline='D3 full-Planck evidence BLOCKED — mandatory artefact fwm_gates.json is BLOCKED — publication certification blocked (S-4 fail-closed); gated count not certified; '
- **Effect on publication certification:** publication_blockers=2
- **Disposition:** **HANDLED**
- **Note:** Suite X3 (lcdm) and S4e (fwm_gates).

## A11 — Artefact changes during generation (hash/read race)

- **Exact input mutation:** emu_cpl.json flipped between PASS-content and FAIL-content by a concurrent writer while reduce_status runs repeatedly
- **Expected behaviour:** the recorded input hash always describes the bytes that were parsed and validated (single-read snapshot)
- **Actual observed behaviour:** disposition=PASS; evidence_state=None; stage label=None
- **Exit status:** returned normally (all reductions)
- **Diagnostics:** []
- **Affected model:** cpl (emu artefact inputs)
- **Effect on aggregate gate count:** gated_count=None
- **Effect on displayed status:** headline=None
- **Effect on publication certification:** publication_blockers=None
- **Disposition:** **FINDING**
- **Note:** Race reproduced after 49 reductions: disposition=PASS was derived from one content while the recorded input sha256 (3c3ef46b1886e654…) is the hash of the OTHER content (35839d1cc726ae5b…). Root cause: validate_emu / validate_fwm_gates call _sha256(path) and then _load_artifact(path) — two separate opens, no single-read snapshot.

## A12a — Checkpoint disappears between exists() and stat()

- **Exact input mutation:** checkpoint file removed after os.path.exists() returns True but before os.stat() runs (simulated by raising FileNotFoundError on the reducer's stat call)
- **Expected behaviour:** reducer absorbs the disappearance (its contract: never raises on artefact problems)
- **Actual observed behaviour:** disposition=None; evidence_state=None; stage label=None
- **Exit status:** RAISED FileNotFoundError: vanished between exists() and stat()
- **Diagnostics:** []
- **Affected model:** cpl
- **Effect on aggregate gate count:** gated_count=None
- **Effect on displayed status:** headline=None
- **Effect on publication certification:** publication_blockers=None
- **Disposition:** **FINDING**
- **Note:** If FINDING: _checkpoint() performs exists() and stat() as two unprotected calls; the exception escapes reduce_status.

## A12b — Checkpoint path is a directory

- **Exact input mutation:** d3/checkpoints/stageC_cpl_base.save exists as a DIRECTORY
- **Expected behaviour:** non-file checkpoint rejected or diagnosed
- **Actual observed behaviour:** disposition=NOT RUN; evidence_state=checkpoint_only; stage label='COMPUTATION DETECTED — REQUIRED GATE NOT VERIFIED'
- **Exit status:** returned normally
- **Diagnostics:** []; consistency violations: ['checkpoint-without-gate']
- **Affected model:** cpl
- **Effect on aggregate gate count:** gated_count=0
- **Effect on displayed status:** headline='D3 full-Planck evidence RUNNING — Stage C, CPL base; 0 of 5 models gated; '
- **Effect on publication certification:** publication_blockers=0
- **Disposition:** **FINDING**
- **Note:** checkpoint present=True, cell='stageC_cpl_base.save — 40 bytes, last written 2026-12-20 17:51 UTC (read from disk at page generation)'. _checkpoint() checks existence only — no is-file validation.

## A13 — Status-record persistence failure (generation code)

- **Exact input mutation:** the shipped writer (sprint_gen.py:486-488) writes d3/status-record.json with a direct open('w') + json.dump — no temporary file, no fsync, no os.replace
- **Expected behaviour:** record publication is atomic: a crash mid-write never leaves a truncated record at the canonical path
- **Actual observed behaviour:** disposition=None; evidence_state=None; stage label=None
- **Exit status:** pattern executed in sandbox (see note)
- **Diagnostics:** []
- **Affected model:** programme (record file)
- **Effect on aggregate gate count:** gated_count=None
- **Effect on displayed status:** headline=None
- **Effect on publication certification:** publication_blockers=None
- **Disposition:** **FINDING**
- **Note:** Executed demonstration of the shipped write pattern (direct open('w') + json.dump, sprint_gen.py:486-488): starting from a complete record at the path, the writer was killed mid-dump, leaving 1228800 bytes at the canonical path with json.load failing (JSONDecodeError ). The pattern has no temporary file, fsync, or os.replace, so any crash in the window leaves a truncated record. build.py's Gate 0 re-derives rather than reading the file, so the corruption would not fail the next build — it would ship. Evidence: source inspection of the shipped writer + this executed pattern demonstration (the production writer itself was not executed). Severity: minor.

## A14 — Different snapshots consumed by different generators

- **Exact input mutation:** checkpoint grows between two reductions of the same tree (as the live chain makes it do continuously)
- **Expected behaviour:** one build consumes ONE canonical snapshot for the gate, the record file, and every surface
- **Actual observed behaviour:** disposition=FAIL; evidence_state=None; stage label=None
- **Exit status:** returned normally (both reductions)
- **Diagnostics:** []
- **Affected model:** lcdm (checkpoint cell)
- **Effect on aggregate gate count:** gated_count=0
- **Effect on displayed status:** headline='D3 full-Planck evidence RUNNING — Stage C, ΛCDM base; 0 of 5 models gated; '
- **Effect on publication certification:** publication_blockers=0
- **Disposition:** **FINDING**
- **Note:** Reduction 1 cell: 'stageC_lcdm_base.save — 1,000,000 bytes, last written 2026-12-20 17:51 UTC (read from disk at page generation)'; reduction 2 cell: 'stageC_lcdm_base.save — 2,000,000 bytes, last written 2026-12-20 17:51 UTC (read from disk at page generation)'. The reducer is deterministic per snapshot, but the shipped build reduces independently at build.py:48 (Gate 0), sprint_gen.py:485 (record + dashboard + digest) and re-validates emu_lcdm at sprint_gen.py:501 — with a live checkpoint changing between them, Gate 0 can certify a different snapshot than the one written to status-record.json and rendered. Gate-relevant state is stable in practice today; the volatile fields are checkpoint size/mtime. Severity: low.

**Totals: 24 cases — 16 HANDLED, 8 FINDING, 0 NOT RUN, 0 BLOCKED.**

Findings (for a future repair revision; none fixed here): A1 duplicate JSON keys silently resolved last-wins; A5 no revision/provenance fields exist in the artefact conventions to validate; A6 no staleness/freshness check on gate artefacts; A11 recorded input hashes are taken in a separate open from the parse, so a concurrent change can make the recorded hash describe different bytes than were validated; A12a _checkpoint()'s exists()/stat() pair is unprotected — a disappearance between them raises out of reduce_status, breaking its never-raises contract; A12b a directory at the checkpoint path is accepted as a live checkpoint; A13 the status-record writer is non-atomic (direct open('w') + json.dump in sprint_gen.py); A14 the shipped build reduces independently at Gate 0 and at generation time, so one build can certify and render different snapshots while artefacts change underneath it.
