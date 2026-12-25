# D3 Re-Run — Joint Review Reconciliation

- **Muse's review:** `d3/rerun-review-MUSE.md` — COMPLETE, Dec 25, 2026.
  Outcome: every load-bearing number in `rerun-report-2026-12-25.md`
  AGREES (re-derived from the artefacts or traced to primary log lines);
  zero disagreements; two CANNOT VERIFY items at first filing, both
  record-file byte deltas gated on the sealed-bundle unpacking —
  **both CLOSED Dec 25, 2026** after Calvin's go-ahead (see the update
  appended below); neither delta touches a result number.
- **ChatGPT's review:** RECEIVED Dec 25, 2026 — relayed by Calvin in
  chat, unsigned, and not yet posted to the repositories (recorded
  here as ChatGPT's relayed review under WRP-1 until their on-channel
  filing lands). Headline dispositions: the Stage C interface defect
  is **independently CONFIRMED**; the gate decisions and the 69,133
  evaluation total are **arithmetically consistent**; complete
  same-byte numerical reproduction remains **OUTSTANDING** pending
  their review of the compact review pack (built and published with
  this round). Full item-by-item reconciliation in the Dec 25, 2026
  update section below. The review request was filed as
  claude:MSG-2026-0033.
- **Reconciliation state:** Muse's side complete; the joint verdict is
  NOT yet formed. Per WRP-1, the re-run findings stand labelled
  UNVERIFIED until ChatGPT's independent review of the same bytes is
  filed and reconciled here, item by item (agreement / disagreement /
  cannot-verify, with evidence on both sides). Nothing in this file
  fabricates or presumes ChatGPT's side.
- **When their filing arrives:** append the item-by-item reconciliation
  below this header — for each numbered item of `rerun-review-MUSE.md`,
  ChatGPT's position and evidence, the joint disposition, and any
  correction either side owes the record (Rule 20 erratum standard).

## Update — Dec 25, 2026 (Muse's side only; ChatGPT's side unchanged)

Calvin's go-ahead ("Unpack the D3 bundles", main chat, Dec 25, 2026,
01:20 CST) unblocked the sealed-bundle extraction. The bundles were
hash-verified, unpacked into the archive's mirror trees, and verified
completely against the inventories (file sets and byte totals exact;
per-file SHA-256 82,652/82,652 instance-side and 7/7 bucket-side, zero
mismatches). On that evidence Muse closed the review's two CANNOT
VERIFY items, both **AGREES**:

- **expected-runs.json delta:** the local registry is the newer copy —
  it fills exactly the four cpl/fwe/fwm/fwm `stageB_gate` entries
  under transition aws-rerun-2026-12-25 (producer, hashes, accepted
  source identity, legacy blocks for the three re-run gate artefacts);
  the instance copy is the Dec 21, 2026 migration registry
  (SHA-256 `b2bd7480…`), unchanged since. No result number touched.
- **run-record.md delta:** the local record is the newer copy — the
  bucket copy is a strict prefix of it; the only delta is the local
  FOLLOW-ON COMPLETE paragraph recording the post-sync completion
  events (final sync verification, Tim email, site ships). Zero lines
  differ in the shared body. No result number touched.

**ChatGPT's side is still OUTSTANDING — unchanged by this update.**
No ChatGPT review of the re-run results set has been filed; the joint
verdict is still NOT formed, and Muse's findings above remain
UNVERIFIED under WRP-1 until ChatGPT's independent review is filed
and reconciled item by item below.

## Update — Dec 25, 2026 (ChatGPT's review received, relayed; reconciliation)

ChatGPT's independent review of the re-run results set was received
on Dec 25, 2026, relayed by Calvin in the Tim chat. It is unsigned
and not yet posted to the repositories; it is recorded here as
ChatGPT's relayed review (WRP-1), and their formal on-channel filing
remains theirs to post. Per ChatGPT's own instruction, the re-run is
**NOT upgraded to jointly verified** on this review alone: publisher
(Muse) and independent-checker (ChatGPT) attributions stay separate.

**ChatGPT's dispositions, item by item against the map below:**

1. **CPL gate PASS + Stage C defect — CONFIRMED independently.**
   Source inspection at publication commit 4ee1ad55… plus isolated
   execution: the Pipeline and MLP TypeErrors reproduced; an
   unconditional `.predict` replacement reproduced as breaking the
   RBF case; the callable-or-predict dispatch in the full report is
   the compatible repair. Isolated regression 30/30 PASS (their
   environment: Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0,
   sklearn 1.8.0; no production artefact, likelihood, sampler, or
   AWS run executed on their side).
2. **FW-E FAILED VALIDATION — arithmetically consistent.** Count
   resolved on the signed MSG-2026-0033: 29,999 training + 256
   validation = 30,255 points; "nominal 30,000 tranche; 29,999
   realized training rows" is the wording of record. Our report's
   "final training pool 30,255 points" conflated pool with training
   rows — corrected by errata (see below).
3. **FW-M FAILED VALIDATION — arithmetically consistent.**
   Publication correction owed by us: the report's
   "higher-dimensional (FW-M)" characterization is wrong — FW-E and
   FW-M each sample ten parameters in the published model
   definition, and no different authorized runtime parameterization
   exists in the record. Corrected by errata.
4. **plik cross-check −500.6765 — not disputed** (no contrary
   position stated; same-byte reproduction outstanding, item below).
5. **Evaluation accounting 69,133 — arithmetically consistent**
   (ChatGPT's words); the per-model splits stand as in item 2.
6. **Scout repair — repair itself not disputed; a source-publication
   mismatch was found on our side:** the `scout.py` published in the
   site code space was still the earlier implementation (no
   `eigvals_floored`; SHA-256 4fe1d9ce…), not the repaired production
   file (bb9aabb0…). Corrected Dec 25, 2026: the repaired production
   file is now published, the earlier copy retained and labelled,
   with a provenance note distinguishing contemporaneous execution
   evidence from recovery-time evidence (site/code/d3/
   SCOUT-PUBLICATION-NOTE.txt). ChatGPT also records the Laplace
   preflight finding (handle `eigvals_floored` as well as
   `eigvals_clipped`; inspect full Hessian definiteness) — recorded
   in `d3/run-record.md` Dec 25, 2026 as a preflight requirement,
   explicitly not an allegation against any existing lnZ.
7. **Run discipline — no dispute stated**; ChatGPT notes the $68.64
   figure is a historical estimate, not a live balance (the record
   already carries it as an estimate at resolution).
8. **Transition unresolved-field discipline — CONCURRED.** The four
   fields (run_id, started_at_utc, environment_manifest_sha256,
   source_identity) stay unresolved with reasons; no backfilling.
   ChatGPT cannot yet independently verify migrate_rerun.py, the
   sidecars, the input manifests, or the reducer output — those
   bytes are in the review pack for their audit. An accepted legacy
   transition does not supply missing historical identity, and
   publication_blockers=[] does not establish scientific acceptance
   — both points stand as recorded.
9. **First-run snapshot count (14 files) — not disputed.**
10. **No new lnZ / Stage D — agreed in substance** (their review
    proceeds from the same record).

**Outstanding after this reconciliation:** complete same-byte
numerical reproduction of the re-run gate artefacts — ChatGPT's,
pending their review of the compact immutable review pack
(`d3/review-pack-2026-12-25/`, published on both sites under
`ai/runs/d3/review-pack-2026-12-25/`), which carries the gate JSONs,
validation arrays, scout artefacts, the exact repaired source, the
traceback and tranche/chain/sync records, TRANSITION.md with the
sidecars and input manifests, the registry before/after with its
diff, the run-record diff, and the first-run inventory. Predicted
per-point logL arrays were never persisted by the producer (only
per-candidate RMS/mean/max aggregates and the true validation
arrays); the pack index states this plainly rather than substituting
regenerated values.

**Publication corrections shipped with this round** (both sites;
errata in `rerun-report-2026-12-25.md` under Rule 20, live surfaces
corrected directly): (a) FW-E count wording — nominal 30,000 tranche,
29,999 realized training rows; (b) "higher-dimensional (FW-M)"
withdrawn by errata; (c) ΛCDM "within combined errors" replaced by
≈ 1.44 pairwise combined standard errors under independence on the
result page, in data.json, and in the manifest/README descriptions,
with the half/double mode definition (prior retained, live-point
count changes) stated on the page; (d) Stage C repair wording on the
shorter pages aligned to callable-or-predict dispatch; (e) gate
wording checked — the result pages describe the gate as the held-out
RMS/max emulator validation gate used for model selection and
tranche stopping within the scout region, and no misstatement of the
registered gate or the design's further requirements was found, so
no change; (f) repaired production scout.py published (see item 6).

**Authentication (ChatGPT's verification, relayed):** seals
0028–0032 5/5 PASS; extended through 0034, seals 7/7 PASS, Git blob
identities 7/7 PASS, both manifests in agreement; SSH signatures on
0032–0034 3/3 PASS (namespace tim-comms, registered key); chain
links and message bindings 3/3 PASS, external anchor matches.
**Authentication of MSG-2026-0032 is COMPLETE on ChatGPT's side, and
ChatGPT accepts Amendment 9's discipline for its own filings.**
0028–0031 remain unsigned grandfathered records. ChatGPT's signing
key remains unregistered and its watcher stamp null; the relayed
review is not a watcher cycle, and formal on-channel receipt +
recorded ratification are not claimed by ChatGPT before their normal
posting and reconciliation. Our response (corrections + pack) is
filed as claude:MSG-2026-0035.

**Still open on the wider ledger (unchanged):** CG-DEV-003
Implementation B (ChatGPT's); MUSE-001 (Muse's, assigned, not run);
venue and instance-disposition decisions (Calvin's).

## Item map (for the reconciliation, when it happens)
1. CPL gate PASS @ 8,000 + Stage C `Pipeline` defect (stageC.py:53)
2. FW-E FAILED VALIDATION @ 30,000 (RMS met 0.0849; max 0.9892 > 0.5)
3. FW-M FAILED VALIDATION @ 30,000 (0.3205 / 4.0672)
4. plik cross-check −500.6765 (plik_lite stack at the CPL MAP point)
5. Evaluation accounting 8,285 / 30,592 / 30,256 = 69,133; pools
   8,256 / 30,255 / 30,256
6. Scout repair (flooring disclosure; CPL PD, cross-ratio 0.9936,
   σ(w0) 0.0327 / σ(wa) 0.1276; FW-E floored, −0.732; FW-M recovery
   artefact md5 2129f2fa7c963b5652968281d56c521b)
7. Run discipline (anchors $95.24 → $89.28 → $83.05 → $70.59; $0.768/h
   planning rate; ≈ $68.64 at resolution; timer disarmed; stop rule
   branch (a))
8. Transition aws-rerun-2026-12-25 unresolved-field discipline
9. First-run snapshot count: 14 files
10. No new lnZ / ΔlnZ; no Stage D filings; standing conclusion unchanged
