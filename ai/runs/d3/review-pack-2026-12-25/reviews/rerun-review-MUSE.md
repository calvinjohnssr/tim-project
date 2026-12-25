# D3 Re-Run — Muse's Independent Review of the Full Results Set

- **Object of review:** `d3/rerun-report-2026-12-25.md` (the CPL / FW-E / FW-M
  re-run report, Dec 25, 2026) and the artefacts it rests on.
- **Reviewer:** Muse, Dec 25, 2026, from the downloaded results set
  (instance + bucket inventories, SHA-256, 107,755 instance files; local
  copies hash-verified identical to the instance for every artefact cited
  below unless a difference is named).
- **Method:** every load-bearing number was re-derived from the artefact
  itself (recomputation from the stored arrays/JSON fields) or traced to
  the primary log line that produced it. Nothing was taken from the
  report's own prose. Per WRP-1, this review is Muse's side of the
  verification handshake: its findings stand as UNVERIFIED until
  ChatGPT's independent review is reconciled against them
  (`rerun-review-reconciliation.md`).
- **Headline:** the report is accurate. Every load-bearing number checked
  **AGREES**. No disagreements were found. Two items were CANNOT VERIFY
  at first filing for a stated, mechanical reason (sealed-bundle
  extraction pending Calvin's go-ahead after a runtime execution-risk
  flag); both were **CLOSED on Dec 25, 2026** after Calvin's go-ahead —
  determinations in the closing section below, both AGREES, neither
  delta touching a result number. Three notes are recorded that do not
  change any conclusion.

## Item-by-item findings

### 1. CPL — gate PASS at 8,000, then Stage C crash — AGREES
- `results/emu_cpl.json` (hash-identical local / instance / bucket):
  best candidate nystroem RMS 0.0556181525, max |ΔlogL| 0.4634363938 —
  the report's 0.0556 / 0.4634. `gate.passed = true` against the frozen
  targets (RMS ≤ 0.1, max ≤ 0.5). rbf_local at 8,000: 0.0583705313 /
  0.4955073946 — the report's 0.0584 / 0.4955, also inside both targets.
  The 4,000-tranche row (rbf_local 0.0786 / 0.8406, fail on max) traces
  to the run-record's per-tranche verdict entry quoting the tranche's
  emu artefact.
- The crash: `results/stageC_cpl.log` traceback ends at
  `stageC.py, line 53, in predict` — `Zh = art["predict_z"](Xs) ...` —
  `TypeError: 'Pipeline' object is not callable`. The code path reads
  exactly as the report describes: `train_emu.py:244` stores the winning
  candidate **object** as `predict_z`; `stageC.py`'s `make_predictor`
  calls it. CPL's winner is the sklearn-Pipeline nystroem candidate;
  ΛCDM's was the callable scipy RBFInterpolator. `rerun_main.log` shows
  the three Stage C modes launched ~2 s apart (04:42:14 / 16 / 18 UTC,
  Dec 23) and the plik cross-check immediately after — consistent with
  an instant crash in each mode, no sampling. **No lnZ, no Stage D
  filing — AGREES, and the defect is a chain-code bug, not a CPL
  property.**

### 2. FW-E — FAILED VALIDATION at 30,000 — AGREES
- `results/emu_fwE.json`: nystroem RMS 0.0849025681 (report 0.0849 —
  meets the 0.1 RMS target), max |ΔlogL| 0.9892474620 (report 0.9892 —
  fails the 0.5 limit), `gate.passed = false`. The gate is conjunctive;
  the refusal is correct under the programme's own rules.
- `rerun_main.log`: `fwE FAILED VALIDATION at 30000`, Dec 24, 2026,
  04:59:45 UTC — the report's timestamp. Intermediate tranche rows
  (4,000 → 22,000) trace to the run-record's per-tranche verdict
  entries; the 30,000 verdict entry (run-record, Dec 24 05:04 UTC)
  independently restates 0.0849 / 0.9892 and rbf_local 0.0990 / 0.9153,
  matching the artefact's 0.0990094911 / 0.9153115182.
- Note (no disagreement): the artefact records `n_train = 29,999` —
  the run-record states the accounting explicitly (30,255 generation
  points = 29,999 train + 256 validation). The report's "30,000"
  figures are tranche labels; its pool and evaluation totals are the
  exact ones (see item 5).

### 3. FW-M — FAILED VALIDATION at 30,000 — AGREES
- `results/emu_fwM.json`: nystroem RMS 0.3204838199 / max 4.0672181982 —
  the report's 0.3205 / 4.0672, failing both criteria; `gate.passed =
  false`. `rerun_main.log`: FAILED VALIDATION Dec 25, 2026, 05:02:59
  UTC, followed by the RERUN COMPLETE line — the report's timestamps.
- All four earlier tranche rows trace to run-record verdict entries
  (4,000: 1.0508; 8,000: 1.5847; 14,000: 0.4455 / 4.2773; 22,000:
  0.4593 / 5.7271) quoting the per-tranche artefacts.

### 4. The plik cross-check — AGREES
- `results/plik_xcheck_cpl.json`: `logL_pliklite_stack =
  -500.6764631013847` (report: −500.676; the filing brief's −500.6765),
  `logL_fullplik_at_ref_nuisance = -1436.5509147506440` (report:
  −1436.551). A likelihood spot-check at the CPL MAP point, correctly
  described as not an evidence value.

### 5. Evaluation accounting — AGREES (arithmetic re-derived)
- CPL 8,285 (8,000 generation + 285 scout-side); FW-E 30,592
  (30,255 + 337); FW-M 30,256 (all generation; recovery artefact cost
  zero new evals — `scout_fwM.json` itself records `n_new_evals = 0`,
  cache 1,971). Total 8,285 + 30,592 + 30,256 = **69,133** ✓.
- Training pools, counted from the instance inventory: focused_cpl
  8,258 files − 2 bookkeeping (sample.npy, manifest.json) = **8,256**;
  focused_fwE 30,258 − 3 (sample.npy, manifest.json, failures.json) =
  **30,255**; focused_fwM 30,258 − 2 = **30,256**. All three match the
  report exactly.

### 6. The scout repair — AGREES (recomputed from the stored arrays)
- CPL `scout_cpl.json`: `eigvals_floored = false`; σ(w0) recomputed
  from the stored covariance = 0.0326661 (report 0.0327); σ(wa) =
  0.1275737 (report 0.1276); Hessian (w0, wa) cross-ratio recomputed =
  0.9935763 (report 0.9936; the pre-repair value was 1.179); minimum
  covariance eigenvalue recomputed = +5.0133e-9 (report +5.013e-9);
  `logL_map = -500.6394126` (report −500.639); `n_new_evals = 128`,
  cache 726 — the report's figures.
- FW-E `scout_fwE.json`: `eigvals_floored = true` (disclosed, as the
  report states); σ(w0) = 0.0523, σ(wa) = 0.1006 (recomputed, exact);
  Hessian cross-ratio 0.9840 (recomputed); minimum Hessian eigenvalue
  recomputed = −0.732 (report −0.732, outside the (w0, wa) block —
  the block itself is positive definite); `logL_map = -501.1673701`
  (report −501.167); `n_new_evals = 181`, cache 2,698 ✓.
- FW-M `scout_fwM.json`: md5 of the local artefact (hash-identical to
  the instance's) = **2129f2fa7c963b5652968281d56c521b** — exactly the
  md5 the report publishes for the recovery artefact. Minimum
  covariance eigenvalue recomputed = +5.2890e-9 (report +5.289e-9);
  floored, disclosed. Note: the artefact's stored Hessian is the
  original cliff-step measurement (cross-ratio 1.2157) — the recovery
  regenerated the covariance from cache with flooring, which is what
  the report says; no claim in the report depends on the stored
  Hessian. The broken original is preserved as
  `scout_fwM.json.pre-eigfloor` in the bucket set.
- The disclosure discipline holds: the flooring is named in the
  artefacts (`eigvals_floored`), the pre-patch scout is preserved, and
  the report describes the fix as a repair of the training-design
  ellipsoid only — the dynesty integral never uses this covariance.
  The eigenvalue-flooring disclosure stays disclosed (Rule 37).

### 7. Run discipline — credits, timer, stop rule — AGREES
- Credit anchors, all in the run-record with console figures: $95.24
  @ Dec 23 17:33 UTC → corrected $89.28 @ Dec 24 02:59 UTC → #2 $83.05
  @ Dec 24 14:30 UTC → #3 $70.59 @ Dec 25 02:31 UTC. Planning rate
  $0.768/h held throughout (observed burn was slower — the safe
  direction). Estimate at resolution recomputed: $70.59 − 2.55 h ×
  0.768 = $68.63 ≈ the report's ≈ $68.64 ✓.
- The Dec 26 shutdown deadline was cancelled on Calvin's order and the
  `d3-failsafe-shutdown.timer` disarmed: the run-record's Dec 24 02:59
  UTC entry records the disarmament, and this review independently
  captured the live state from the instance (Dec 25): timer unit
  **disabled** and **inactive**, absent from `list-timers`, unit files
  archived in the download. The stop rule's branch (a) — all three
  stages resolved — is what ended the run; the $12 floor was not
  reached. AGREES.
- Cosmetic note: the timer unit's Description line reads
  "2026-12-27T02:00:00 UTC" while its OnCalendar is 2026-12-26
  14:00:00 UTC. The OnCalendar is what systemd would have fired on;
  the Description is a stale label. No consequence (the timer never
  fired and stands disarmed), recorded here so the record is exact.

### 8. Transition aws-rerun-2026-12-25 — AGREES
- `d3/runs/rerun-transition-2026-12-25/TRANSITION.md` and the three
  per-model input manifests exist in the record. The transition keeps
  the unresolved-field discipline: `run_id`, `started_at_utc`,
  `environment_manifest_sha256`, and `source_identity` are named in
  the transition record as **not minted / not written at production**
  — not backfilled, exactly as the second-hardening discipline
  requires. The gate artefacts' provenance rests on the documented
  transition, and the transition says so plainly.

### 9. First-run snapshot — AGREES
- `results/first-run-failed-validation/` holds **14 files**, counted
  locally and confirmed against the bucket listing (14 objects under
  that prefix). The report's 14 stands. (An earlier lane brief said
  16; the follow-on record already corrected that to 14, and this
  review's count is a third confirmation.)

### 10. What the re-run did not produce — AGREES
- No Stage C sampling ran for any re-run model (CPL crashed pre-sample;
  FW-E / FW-M were refused at the gate), so there are **no new lnZ
  values, no new ΔlnZ against ΛCDM, and no Stage D filings** — the
  report states this in its first paragraph and the artefacts bear it
  out (no stageC_cpl/fwE/fwM result JSONs exist in the results set;
  the ΛCDM Stage C JSONs are the first programme run's, untouched).
  The standing conclusion is unchanged: a viable quintessence-braiding
  dark-energy EFT, not a unified theory.

## Formerly CANNOT VERIFY — CLOSED Dec 25, 2026 (bundle unpacking)

Both items below were CANNOT VERIFY at first filing, gated by a
runtime execution-risk flag raised while reading the downloaded
project content: unpacking the sealed bundles required Calvin's
plain-words go-ahead. Calvin gave it in the main chat on Dec 25, 2026
(01:20 CST): "Unpack the D3 bundles." The three bundle hashes were
re-verified before extraction (pull-rest 0a160dbf…, pull-bucket
f89af052…, pull-training 6a51388a… — all match), the bundles were
unpacked into the archive's `bucket/` and `instance-only/` mirror
trees, and the unpacked trees verify completely against the
inventories: file sets exact (82,652 instance-side files; 7 bucket
files), byte totals exact (6,026,485,409 B and 1,613,005,471 B,
together reconciling to the manifest's differ + missing total of
7,639,490,880 B), and per-file SHA-256 **82,652/82,652 and 7/7 OK —
zero mismatches** (`aws-archive/unpack-verification.log`). Extraction
and byte comparison only; no code from the bundles was executed.

1. **The byte-level delta of `d3/expected-runs.json`** (instance vs
   local) — **AGREES (delta fully explained; no result number
   touched).** The two copies share the same structure (same
   `registry_version`, the same 12 entries in the same order); 8 of
   12 entries are byte-identical. Exactly four entries differ — the
   `stageB_gate` / `emulator_gate` entries for **cpl, fwe, fwm, and
   the duplicate fwm entry**. On the instance they are the unfilled
   placeholders written by the Dec 21, 2026 second-hardening
   migration (`expected_producer = d3/code/artifact_envelope.py`, all
   expected hashes null, no accepted source identities, no legacy
   block). The local copy fills exactly those four entries under the
   re-run transition **aws-rerun-2026-12-25**: producer
   `d3/code/train_emu.py`, model-revision / configuration /
   acceptance-spec / input-manifest hashes populated, the accepted
   source identity recorded (source tree `68caced4…`, the same
   identity the lcdm entry carries), the re-run `expected_source_note`,
   and a `legacy` block naming each re-run gate artefact and its
   provenance sidecar (emu_cpl.json `f9f53f84…`, emu_fwE.json
   `c608ecf0…`, emu_fwM.json `812d637e…`). **The local copy is the
   newer one**, on three independent evidences: its content registers
   the Dec 23–25 re-run, which postdates the instance copy's
   Dec 22, 2026 00:26 UTC mtime; the instance copy is byte-identical
   to the registry as created by the Dec 21 migration (SHA-256
   `b2bd7480…`, the hash recorded for the registry at implementation);
   and the transition that produced the local content is itself a
   verified record (review item 8). The registry update was written
   locally by the follow-on lane's transition tool
   (`d3/code/migrate_rerun.py`) and never written back to the
   instance. **No result number is touched, confirming the filing
   expectation explicitly:** the file is a registry of expected
   producer/configuration identities — it contains no lnZ, no gate
   value, and no result data — and the artefact hashes it registers
   are for the same gate artefacts this review verified hash-identical
   across local / instance / bucket in items 1–3.
2. **The byte-level delta of the local run-record.md vs the
   bucket/instance copy** — **AGREES (delta fully explained; no
   result number touched).** The diff is a single hunk at the end of
   the file: the bucket copy (347,831 B, SHA-256 `a249cee0…`, the
   instance's record as last synced to S3) is a **strict prefix** of
   the local copy (349,337 B) — every shared line is byte-identical,
   zero lines differ in the shared body, and the local copy's only
   addition is its closing **FOLLOW-ON COMPLETE** paragraph (1,506 B)
   recording events after the instance's last sync: the final S3 sync
   verification (Dec 25, 2026 05:10:04 UTC), the report writing, the
   verified Tim email (OUTBOUND 1562697546921776), the site ships, and
   QUEUE item 53 / decision-history #39. **The local copy is the newer
   one**: the bucket copy's last entry (05:04 UTC, Dec 25) closes by
   saying the final sync is "due 05:10 UTC and to be verified before
   the final report" — the follow-on paragraph is precisely the record
   of that verification, written on this machine. **No result number
   is touched, confirming the filing expectation explicitly:** no
   number in the shared body changes, and the added paragraph's
   figures are administrative identifiers (a file count of 14, an
   email id, deployment/commit ids) consistent with this review's own
   findings.

## Review outcome
Muse's side of the joint review is COMPLETE: the re-run report is
accurate in every load-bearing particular, with zero disagreements
and, after the Dec 25, 2026 unpacking, zero items outstanding on
Muse's side. The joint verdict awaits ChatGPT's independent review
of the same bytes (requested as claude:MSG-2026-0033) and the
reconciliation in `rerun-review-reconciliation.md`.
