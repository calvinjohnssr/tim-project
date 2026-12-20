# C3/C4 hardening — acceptance record (Dec 20, 2026)

Repairs S-4 (artefact validation & isolation), S-5 (strict gate boolean) and
S-6 (canonical status reduction) in the D3 dashboard derivation, implemented
per `REPAIR-SPEC-2026-12-20.md` (adopted whole, ChatGPT's specification of
Dec 20, 2026). Shipped as one publication on both hosts in the C3/C4
hardening ship; ship identities are recorded in
`expansion/c3c4-hardening-checkpoint.md` and the publication watermark.

## Revisions and source hashes (SHA-256)

| Artefact | Before | After |
|---|---|---|
| `site-tools/sprint_gen.py` | 8824079c26a105f5afd5c72c37a9a7eb2ef2379a90f16c92dcd565842f1294ce | 62d1e76b3a067e67d5dc4a17f3b64f4aa0284450fd638c4fcb810deddb994c3e |
| `site-tools/build.py` | e003f05b358fcfc1ee5cafde89d5184001313ed6ff470f9703df907c14e5fec8 | a65304fa281c77bd53071106946a6cc7c3e5b7b9e65a9b01a960e3b48966c387 |
| `site-tools/d3_status.py` | — (new module) | bbfbd780363a15d774244acc5ed7cc0a397f74ff0d5689f7912a91e965719cf2 |

Byte-exact pre-repair copies are preserved in
`expansion/c3c4-hardening/` (sprint_gen.py.pre-hardening,
build.py.pre-hardening, plus pre-state copies of dashboard.html, index.html,
digest.txt, data.json and pre-state-hashes.txt).

## Harness identities (SHA-256)

| File | SHA-256 |
|---|---|
| Original suite `run_tests.py` (historical, untouched) | 566873fc2ddb061fffa78436df93615cc7d5b44abba7a3fae2d8ea9e511164a3 |
| Original `derivation.py` (mechanical extract, untouched) | f4a424348ae51d89905acb612617b1060af59bce24fc7957dbc07cff2cc1f068 |
| Original `extract_derivation.py` (untouched) | 67a6a499e51fd77cb83aea983a82dba9e2b6983d61ad111b78e70d60d51d2246 |
| Original `results.json` (historical observed behaviour) | 7ccb2ce71a2272e2ff34ff84926a91997ecf1c362fe81a252ba0d365ca64dd04 |
| Repaired-suite `run_tests_v2.py` | e5bbe2b1a384a6e36496b65fc365b17bccf062bd146fd23234e5243a494b6a21 |
| Repaired-suite `derivation_v2.py` (imports production `d3_status`, never copies it) | a08ff91a99751976971e096a5921dd8ba7f310a204188fd4f599b94c604eeaed |
| Repaired-suite `results_v2.json` | 9746c01adea0e3a5973fbf1e11b23d7919589ecafeaffcf25a1cabce742abe42 |
| `REPAIR-SPEC-2026-12-20.md` | 5b4e91f81012296b70c3e182e44c6cd7735b52da0b80240534898139e16589c7 |

## Input artefact identities at the control run (SHA-256)

| Artefact | SHA-256 |
|---|---|
| `d3/results/emu_lcdm.json` | a3ccd2c0d07d245d911f9e248c8b897561dfc3a13faaf001e18bcda999a5a967 |
| `d3/results/fwm_gates.json` | c26666835e5a6a0435e74cfb4b4b0eb5800a21f9e571308bad225d282ed0c9cd |
| `d3/checkpoints/stageC_lcdm_base.save` | live chain artefact — identity is (size, mtime): 536,674,664 bytes, last written 2026-12-20 16:28 UTC at the control run |

## Results

- **Repaired suite v2: 48 runs — 48 PASS, 0 FAIL, 0 deviations.**
  - Original 18 scenarios under repaired expectations: 18 PASS (the 7
    historical deviations — S4a, S4c, S4d, S4e, S4f, S4g, S7 — are retained as
    mandatory historical cases and now behave per the specification; their
    historical observed behaviour is preserved in the original
    `results.json`/`results.md`, filed alongside).
  - S-5 boolean contract (12 rows B01–B12): 12 PASS — only JSON `true`
    yields PASS; `false` yields FAIL; "true"/"false"/"False"/"0"/1/0/null/
    []/{} and a missing field yield INVALID.
  - Expanded families: artefact schema X1–X4 (4 PASS), state consistency
    C3/C5/C6×3/C7 (6 PASS), aggregation A1–A4 (4 PASS), publication
    behaviour P2 (1 PASS), cross-representation consistency S0-X/S4a-X/A1-X
    (3 PASS, attached to their base scenarios).
- **Control requirement — HELD.** Under the real inputs, the canonical
  reduction reproduces the live render exactly: gated count 1 (ΛCDM),
  programme state RUNNING, stage display "Stage C — ΛCDM base running", C4
  headline byte-identical ("D3 full-Planck evidence RUNNING — Stage C,
  ΛCDM base; 1 of 5 models gated; "), zero blockers, zero diagnostics, zero
  consistency violations, narrative cross-check agrees. A full regeneration
  (`sprint_gen.py` + `build.py`) against the pre-repair page copies differed
  in exactly one dashboard line — the ΛCDM checkpoint cell's size/mtime,
  which are live values the running chain advanced between the two
  generations (535,128,443 bytes / 15:33 UTC → 536,674,664 bytes / 16:28
  UTC); every status string is byte-identical. The digest's D3 line differed
  only in the same derived checkpoint stamp. Exit statuses: `d3_status.py`
  CLI 0; `build.py` 0 (Gate 0 silent pass; validate_data 0/0; --pages 0;
  structure gate 0 errors / 115 pages; check_links 7,229 / 0 problems).

## Sample diagnostics (from the record, scenario S4a)

- `publication-blocker` on `d3/results/emu_cpl.json`: "artefact failed
  validation (INVALID): malformed JSON: Expecting property name enclosed in
  double quotes: line 1 column 2 (char 1)" — while FW-E still derives PASS
  and is counted (isolation evidence: suite v2 S4a and A2, where an INVALID
  MF-1, a FAIL FW-E and a PASS CPL coexist and only the PASS counts).
- S7 raises exactly one `checkpoint-without-gate` consistency violation and
  the label "COMPUTATION DETECTED — REQUIRED GATE NOT VERIFIED".
- S8b: rendered outputs identical to the artefact-only baseline plus a
  `narrative-mismatch` diagnostic — the derived record governs, the stale
  narrative is reported, never rendered.

## Intentional output changes (documented per the control requirement)

1. **digest.txt D3 line is now machine-derived** by `sprint_gen.py` from the
   canonical record on every generation (previously an agent-regenerated
   narrative line with no deterministic generator). Under today's inputs the
   state/stage/count text is unchanged; the checkpoint stamp is the live
   derived value.
2. **Derived programme state where the narrative was the only source:** in
   scenario S2's class (gate passes, no checkpoint anywhere) the derived
   state is "NOT RUNNING" where the historical code copied the narrative
   "RUNNING". On the live site nothing changes — the ΛCDM checkpoint exists,
   so the derived state is RUNNING.
3. **Checkpoint-without-gate label:** "COMPUTATION DETECTED — REQUIRED GATE
   NOT VERIFIED" replaces "Stage C — base sampling RUNNING" for that
   (currently hypothetical) state, per the specification.
4. **Missing `gate` key (S4b class):** explicit BLOCKED disposition with a
   named publication blocker replaces the historical silent degradation
   (`.get` default). Fail-closed is the specified behaviour.
5. Counts bookkeeping in the corrections register: §G site-record entries
   1 → 6 and the register total 55 → 60 are arithmetic consequences of
   adding S-4/S-5/S-6 in this ship, recorded here so the change is not
   mistaken for content drift.

## Register references

- Corrections register §G: **S-4** (validation & isolation), **S-5** (strict
  boolean), **S-6** (canonical status reduction) — added in this ship.
- **CG-DESIGN-NEW-01**: known-defect register wording replaced with the
  absolute-gate text; original wording preserved in the dated correction
  note in the same file.
- Census correction: "66 pages" → **65 distinct affected pages**, derivation
  in the same correction note (64 D1 pages + index.html under A/E; 74 errors
  = 64 D1 + 3 A + 4 C + 3 E instances; page-check combinations 66 kept
  distinct from distinct pages 65).
- **CG-DESIGN-NEW-02**: homepage #ngc2841 sentence scoped (see the ship
  record for before/after).
- Cepheid pairing: data.json examination strings now state both pairings
  (20.7 Mpc → +4.4σ; 21.0 Mpc → +4.6σ; Cepheid 14.1 ± 1.5 Mpc).
- Destinations four-way classification appended to
  `expansion/design-ship-checkpoint.md` (7 exact preservations; Last 24
  hours = retirement under approvals #17 + approved replacement).

## Publication gate wiring

`build.py` Gate 0 recomputes the canonical record from the real artefacts
immediately after `data.json` loads and aborts the build with the named
blocker diagnostics before any page is written. `sprint_gen.py` writes the
full record to `d3/status-record.json` on every generation. No
degraded-publication policy is in force; none was invoked for this ship
(the control run carried zero blockers).
