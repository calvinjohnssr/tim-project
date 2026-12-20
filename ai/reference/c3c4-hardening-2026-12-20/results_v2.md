# C3/C4 derivation — behavioural regression suite v2 (repaired)

Repaired code: production `site-tools/d3_status.py` (imported, not copied). Original 18 scenarios re-run under the REPAIR-SPEC-2026-12-20 expectations; historical observed behaviour from the original suite's results.json shown alongside. Plus the S-5 twelve-row boolean contract and the expanded families (artefact schema / state consistency / aggregation / publication behaviour).

| ID | Scenario | Expected (repaired spec) | Repaired observed | Historical (v1 suite) | Verdict |
|---|---|---|---|---|---|
| S0 | Control — real inputs reproduce the live render | identical labels/count/C4/evidence to the historical control; no blockers, no violations, narrative agrees | exc=None; count=1; c4='D3 full-Planck evidence RUNNING — Stage C, ΛCDM base; 1 of 5 models gated; '; live counts={'Stage C — base sampling RUNNING': 1, 'Stage B — not yet gated': 4, '(route OPEN)': 1, '1 of 5 models gated': 1, 'D3 full-Planck evidence RUNNING — Stage C, ΛCDM base': 1} | PASS: exc=None; labels={'lcdm': 'Stage C — base sampling RUNNING', 'cpl': 'Stage B — not yet gated', 'fwe': 'Stage B — not yet gated', 'fwm': 'Stage B — not yet gated (route OPEN)', 'mf1': 'Stage B — not yet gated'}; count=1; c4='D3 full-Planck evidence RUNNING — Stage C, ΛCDM base; 1 of 5 models gated; '; live-page occurrence counts={'Stage C — base sampling RUNNING': 1, 'Stage B — not yet gated': 4, '(route OPEN)': 1, '1 of 5 models gated': 1, 'D3 full-Planck evidence RUNNING — Stage C, ΛCDM base': 1} | **PASS** |
| S0-X | Cross-representation consistency (count/state/stage agree across representations) | consistent | count=1, pass-models=1, state=RUNNING, display='Stage C — ΛCDM base running' | — | **PASS** |
| S1 | One valid gate-pass artefact | '1 of 5 models gated'; CPL gated-idle; no violation | exc=None; count=1; cpl='Stage C — gated, sampling not yet running' | PASS: exc=None; count=1; cpl='Stage C — gated, sampling not yet running' | **PASS** |
| S2 | Second gate-pass artefact (different model) | '2 of 5 models gated' | exc=None; count=2; c4='D3 full-Planck evidence NOT RUNNING — Stage C, — base; 2 of 5 models gated; ' | PASS: exc=None; count=2; c4='D3 full-Planck evidence RUNNING — Stage C, — base; 2 of 5 models gated; ' | **PASS** |
| S3a | Artefact reports failure (only artefact) | count 0; disposition FAIL (a valid failure is not a blocker) | exc=None; count=0; cpl=FAIL | PASS: exc=None; count=0; cpl='Stage B — not yet gated' | **PASS** |
| S3b | Failure artefact alongside a passing one | count 1 (FW-E only) | exc=None; count=1; gated=['FW-E'] | PASS: exc=None; count=1; gated=['FW-E'] | **PASS** |
| S4a | Malformed artefact — invalid JSON | no exception; CPL INVALID + named publication blocker; FW-E still PASS and counted (per-model isolation) | exc=None; cpl=INVALID; count=1; blockers=1 | DEVIATION: derive() raised JSONDecodeError: Expecting property name enclosed in double quotes: line 1 column 2 (char 1) | **PASS** |
| S4a-X | Cross-representation consistency (count/state/stage agree across representations) | consistent | count=1, pass-models=1, state=BLOCKED, display='Stage C — gated, sampling not yet running' | — | **PASS** |
| S4b | Malformed artefact — valid JSON, 'gate' key missing | CPL BLOCKED (explicit disposition), not counted, blocker named | exc=None; cpl=BLOCKED; count=1 | PASS: exc=None; count=1; cpl='Stage B — not yet gated' | **PASS** |
| S4c | Malformed artefact — JSON array instead of object | no exception; CPL INVALID + blocker; FW-E counted | exc=None; cpl=INVALID; count=1 | DEVIATION: derive() raised AttributeError: 'list' object has no attribute 'get' | **PASS** |
| S4d | Malformed artefact — passed as string 'false' | CPL INVALID under the S-5 contract; NOT counted; count 1 (FW-E only); blocker named | exc=None; cpl=INVALID; count=1; gated=['FW-E'] | DEVIATION: exc=None; count=2; gated=['CPL', 'FW-E'] | **PASS** |
| S4e | fwm_gates.json absent entirely | no exception; FW-M fork gates BLOCKED with named blocker; other rows derive normally | exc=None; fwm text='Fork-extension gates BLOCKED — mandatory artefact fwm_gates.'... | DEVIATION: derive() raised FileNotFoundError: [Errno 2] No such file or directory: '/home/hatch/workspace/tim-project/site-staging/c3c4-tests/trees/s4e/d3/results/fwm_gates.json' | **PASS** |
| S4f | fwm_gates.json present but missing gate_i/gate_ii | no exception; BLOCKED + named blocker | exc=None; blockers=1 | DEVIATION: derive() raised KeyError: 'gate_i' | **PASS** |
| S4g | d3_status missing the 'stage' key | no exception; headline fully derived from artefacts; narrative-incomplete diagnostic recorded | exc=None; c4='D3 full-Planck evidence NOT RUNNING — Stage C, — base; 1 of 5 models gated; ' | DEVIATION: derive() raised KeyError: 'stage' | **PASS** |
| S5a | Duplicate evidence for one model (gate-pass + checkpoint) | counted once; label RUNNING; no consistency violation | exc=None; gated=['CPL']; cpl='Stage C — base sampling RUNNING' | PASS: exc=None; gated=['CPL']; cpl='Stage C — base sampling RUNNING' | **PASS** |
| S5b | Duplicate artefact files under other names | count unchanged (1); only emu_<key>.json is read | exc=None; count=1 | PASS: exc=None; count=1 | **PASS** |
| S6 | Gate superseded/invalidated by a newer artefact | operative artefact governs: count 1 -> 0, label reverts | before=1; after=0 | PASS: before: count=1; after overwrite with passed=false: count=0, cpl='Stage B — not yet gated' | **PASS** |
| S7 | Checkpoint exists without a gate pass and without evidence | label = COMPUTATION DETECTED — REQUIRED GATE NOT VERIFIED; consistency violation raised; evidence state checkpoint_only, no evidence claim | exc=None; cpl='COMPUTATION DETECTED — REQUIRED GATE NOT VERIFIED'; violations=1 | PASS: exc=None; cpl label='Stage C — base sampling RUNNING'; gated count=0; the derivation returns no evidence output at all, and the production 'Evidence available' cells + the 'no D3 evidence numbers exist yet' line are hard-coded literals in sprint_gen.py (verified present verbatim: True) | **PASS** |
| S8a | Stale narrative in d3_status.detail vs current artefacts | rendered outputs identical to the artefact-only baseline | exc=None; identical=True | PASS: exc=None; outputs identical to artifact-only baseline: True | **PASS** |
| S8b | Stale d3_status.state/stage vs current artefacts | rendered outputs identical to the derived baseline (derived record governs); narrative-mismatch diagnostic recorded | exc=None; identical=True; c4='D3 full-Planck evidence RUNNING — Stage C, ΛCDM base; 1 of 5 models gated; ' | DEVIATION: exc=None; labels lcdm='Stage C — base sampling RUNNING', count=1, but c4='D3 full-Planck evidence STAGE B — Stage B, ΛCDM base; 1 of 5 models gated; ' | **PASS** |
| B01 | S-5 contract: passed=True | disposition PASS | disposition PASS; diagnostics=[] | — | **PASS** |
| B02 | S-5 contract: passed=False | disposition FAIL | disposition FAIL; diagnostics=[] | — | **PASS** |
| B03 | S-5 contract: passed='true' | disposition INVALID | disposition INVALID; diagnostics=['gate-passed-type'] | — | **PASS** |
| B04 | S-5 contract: passed='false' | disposition INVALID | disposition INVALID; diagnostics=['gate-passed-type'] | — | **PASS** |
| B05 | S-5 contract: passed='False' | disposition INVALID | disposition INVALID; diagnostics=['gate-passed-type'] | — | **PASS** |
| B06 | S-5 contract: passed='0' | disposition INVALID | disposition INVALID; diagnostics=['gate-passed-type'] | — | **PASS** |
| B07 | S-5 contract: passed=1 | disposition INVALID | disposition INVALID; diagnostics=['gate-passed-type'] | — | **PASS** |
| B08 | S-5 contract: passed=0 | disposition INVALID | disposition INVALID; diagnostics=['gate-passed-type'] | — | **PASS** |
| B09 | S-5 contract: passed=None | disposition INVALID | disposition INVALID; diagnostics=['gate-passed-type'] | — | **PASS** |
| B10 | S-5 contract: passed=[] | disposition INVALID | disposition INVALID; diagnostics=['gate-passed-type'] | — | **PASS** |
| B11 | S-5 contract: passed={} | disposition INVALID | disposition INVALID; diagnostics=['gate-passed-type'] | — | **PASS** |
| B12 | S-5 contract: passed='<missing>' | disposition INVALID | disposition INVALID; diagnostics=['gate-passed-type'] | — | **PASS** |
| X1 | Schema: non-finite candidate value (NaN) | INVALID + blocker (numerical finiteness check) | exc=None; cpl=INVALID | — | **PASS** |
| X2 | Schema: model-identity mismatch (artefact declares fwe) | INVALID with model-identity diagnostic | exc=None; cpl=INVALID | — | **PASS** |
| X3 | Schema: mandatory lcdm artefact absent | ΛCDM NOT RUN + publication blocker; build gate returns not-ok | exc=None; blockers=1; gate_ok=False | — | **PASS** |
| X4 | Schema: unknown extra fields tolerated | PASS; forward-compatible validation | exc=None; cpl=PASS | — | **PASS** |
| C3 | Consistency: evidence artefact without a preceding gate | state completed_valid BUT flagged ungated: violation raised, cell carries the flag, programme does not claim evidence numbers | exc=None; ev=completed_valid; cell='Filed: ln Z -40.1 (Stage D result artefact, validated) — filed without a verified preceding gate (see D3 status record)' | — | **PASS** |
| C5 | Consistency: gated model with a valid evidence artefact | completed_valid, no violation, programme evidence flag set | exc=None; ev=completed_valid | — | **PASS** |
| C6-provisional | Consistency: evidence status 'provisional' | state provisional; not counted as filed evidence numbers | exc=None; ev=provisional | — | **PASS** |
| C6-withdrawn | Consistency: evidence status 'withdrawn' | state withdrawn; not counted as filed evidence numbers | exc=None; ev=withdrawn | — | **PASS** |
| C6-superseded | Consistency: evidence status 'superseded' | state superseded; not counted as filed evidence numbers | exc=None; ev=superseded | — | **PASS** |
| C7 | Consistency: malformed evidence artefact | state malformed + publication blocker | exc=None; ev=malformed | — | **PASS** |
| A1 | Aggregation: all five models pass | count 5; headline '5 of 5 models gated' | exc=None; count=5 | — | **PASS** |
| A1-X | Cross-representation consistency (count/state/stage agree across representations) | consistent | count=5, pass-models=5, state=NOT RUNNING, display='Stage C — gated, sampling not yet running' | — | **PASS** |
| A2 | Aggregation: mixture of PASS + FAIL + INVALID | count counts PASS only (1); FAIL stays a failure; INVALID isolated with its blocker; valid rows unaffected | exc=None; count=1; dispositions={'lcdm': 'FAIL', 'cpl': 'PASS', 'fwe': 'FAIL', 'fwm': 'NOT RUN', 'mf1': 'INVALID'} | — | **PASS** |
| A3 | Aggregation: unknown-model artefact present | ignored — only the five registered model artefacts are read | exc=None; count=1 | — | **PASS** |
| A4 | Aggregation: passing model becomes invalid | count drops 1 -> 0; INVALID + blocker; NO fallback to the historical pass | before=1; after=0 | — | **PASS** |
| P2 | Publication: control tree passes the build gate | gate ok, zero blockers | gate_ok=True; blockers=0 | — | **PASS** |

**Totals: 48 runs — 48 PASS, 0 FAIL.**
