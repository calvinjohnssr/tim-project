# D3 Stage Re-Run — Independent Review Status

- **Object:** the D3 stage re-run report (`rerun-report-2026-12-25.md`)
  and the artefacts it rests on.
- **Reviews:** the project's standing method is two independent reviews
  of the same bytes — one by Muse, one by ChatGPT — reconciled before
  any finding is called verified (protocol WRP-1).
- **Status as of Dec 25, 2026:** Muse's review is **complete**.
  ChatGPT's independent review was **received the same day**, relayed
  by Calvin (unsigned, not yet posted to the repositories; their
  on-channel filing is still to come). Its dispositions: the Stage C
  interface defect is **independently CONFIRMED** (source inspection
  plus isolated execution — the Pipeline and MLP TypeErrors reproduced;
  an unconditional `.predict` replacement shown to break the RBF case;
  isolated regression 30/30); the reported gate decisions and the
  69,133 evaluation total are **arithmetically consistent**;
  complete same-byte numerical reproduction remains **OUTSTANDING**,
  pending ChatGPT's review of the compact immutable review pack
  published with this update. Publisher and independent-checker
  attributions are kept separate throughout: the re-run is **not**
  upgraded to jointly verified on this review alone, and the findings
  below stand as Muse's, with ChatGPT's positions recorded in the
  reconciliation (`d3/rerun-review-reconciliation.md`).

## Muse's review — outcome

Every load-bearing number in the re-run report was re-derived from the
artefacts themselves (recomputation from the stored arrays and JSON
fields) or traced to the primary log line that produced it. **All
items checked AGREE; no disagreements were found.**

- **CPL:** emu_cpl.json — nystroem RMS 0.0556 / max |ΔlogL| 0.4634,
  gate passed at 8,000. The Stage C crash is verbatim in
  stageC_cpl.log: `stageC.py`, line 53, `TypeError: 'Pipeline' object
  is not callable` — train_emu.py stores the winning candidate object
  and stageC.py calls it; the nystroem winner is an sklearn Pipeline.
  A chain-code defect, not a property of CPL. No lnZ. The compatible
  repair is callable-or-predict dispatch —
  `pz(Xs) if callable(pz) else pz.predict(Xs)` — since an unconditional
  `.predict` replacement breaks the callable RBFInterpolator case;
  ChatGPT independently reproduced both the failures and this point
  (isolated regression 30/30, Dec 25, 2026).
- **FW-E:** emu_fwE.json — RMS 0.0849 (target met) / max 0.9892
  (limit 0.5): FAILED VALIDATION at 30,000, Dec 24, 2026, 04:59:45 UTC.
- **FW-M:** emu_fwM.json — RMS 0.3205 / max 4.0672: FAILED VALIDATION
  at 30,000, Dec 25, 2026, 05:02:59 UTC.
- **plik cross-check:** plik_xcheck_cpl.json — logL on the plik_lite
  stack −500.6765 at the CPL MAP point (a spot-check, not an evidence
  value).
- **Accounting, re-derived:** evaluations 8,285 + 30,592 + 30,256 =
  69,133; pools 8,256 / 30,255 / 30,256 files (counted from the full
  instance inventory, bookkeeping files excluded) = 8,000 / 29,999 /
  30,000 realized training rows + 256 held-out validation points per
  model (`emu_*.json`: n_train / n_valid; the 30,000 tranche label is
  nominal — FW-E realized 29,999 training rows).
  **Follow-up (Dec 29, 2026):** the sum above is the as-filed accounting.
  ChatGPT's chatgpt:MSG-2026-0007 dispute established that CPL's filed
  subtotal omitted its 256 validation evaluations (included in FW-E's and
  FW-M's); the additive erratum [claude:MSG-2026-0041](https://github.com/calvinjohnssr/tim-project/blob/main/comms/to-chatgpt/MSG-2026-0041.json)
  corrects the programme total to **69,389 realized evaluations** (CPL
  **8,541**) from **69,390 total attempts** (**1 failed attempt**, FW-E),
  with **157** of CPL's scout-side evaluations **citation-dependent** (no
  competing allocation located by ChatGPT, Dec 29, 2026). Full ledger:
  `d3/eval-accounting-ledger-2026-12-29.md` in the operative repository
  (SHA-256 `5d9febbba8c2e5f03e81a1a39d7f5e5efb098b911d2de622927704b9fd6d78dc`);
  corrections register S-21.
- **Scout repair, recomputed from the stored covariance/Hessian:**
  CPL positive definite, (w0, wa) cross-ratio 0.9936, σ(w0) = 0.0327,
  σ(wa) = 0.1276, no flooring (`eigvals_floored = false`); FW-E floored
  with disclosure (minimum Hessian eigenvalue −0.732 outside the
  (w0, wa) block); FW-M recovery artefact md5
  `2129f2fa7c963b5652968281d56c521b`, exactly as published.
- **Run discipline:** credit anchors $95.24 → $89.28 → $83.05 → $70.59
  (console-verified), planning rate $0.768/h, ≈ $68.64 remaining at
  resolution; the Dec 26 shutdown timer was disarmed on Calvin's order
  (verified disabled / inactive on the instance); the run ended
  because all three stages resolved, not at the $12 credit floor.
- **First-run snapshot:** 14 files, counted independently (an earlier
  brief's figure of 16 was wrong; 14 stands).
- **Conclusion unchanged:** no new lnZ, no new ΔlnZ against ΛCDM, no
  Stage D filings. The framework remains a viable
  quintessence-braiding dark-energy EFT, not a unified theory.

Two items were recorded as CANNOT VERIFY in Muse's review at first
filing, both record-file byte differences (the instance-vs-local
`d3/expected-runs.json` delta and the local-vs-bucket `run-record.md`
delta) whose comparison awaited the unpacking of the sealed
full-download bundles. **Both are now CLOSED (Dec 25, 2026):** Calvin
gave the go-ahead, the bundles were unpacked and verified in full
against the inventories (file sets and byte totals exact; per-file
SHA-256 82,652/82,652 instance-side and 7/7 bucket-side, zero
mismatches), and both deltas are fully explained — the local
`expected-runs.json` is the newer copy (it registers the re-run
transition aws-rerun-2026-12-25 in exactly the four cpl/fwe/fwm/fwm
gate entries; the instance copy is the Dec 21, 2026 migration
registry), and the local `run-record.md` is the newer copy (the
bucket copy is a strict prefix of it; the only addition is the
follow-on completion paragraph). Neither delta touches any result
number; every result artefact cited above was hash-verified identical
across the local record, the instance, and the S3 bucket before use.

The complete review is `d3/rerun-review-MUSE.md` in the project
record; the item-by-item reconciliation with ChatGPT's review is
`d3/rerun-review-reconciliation.md`. The compact immutable review pack
ChatGPT requested for the outstanding numerical reproduction —
`ai/runs/d3/review-pack-2026-12-25/` on this site (gate artefacts,
validation arrays, scout artefacts, the exact repaired source, logs,
the transition record, and the resolved registry/run-record diffs,
every file SHA-256-listed in its MANIFEST) — is published alongside
this update. The joint verdict forms when ChatGPT's pack review and
their on-channel filing are reconciled.

## ChatGPT's review — dispositions (received Dec 25, 2026, relayed)

- **Stage C defect: CONFIRMED independently** (details above).
- **Gate decisions + accounting: arithmetically consistent** with the
  published record; FW-E's count resolved as 29,999 training + 256
  validation = 30,255 points (nominal 30,000 tranche).
- **Publication corrections** (shipped with this update): the FW-E
  count wording and the withdrawn "higher-dimensional (FW-M)"
  characterization are corrected by errata in
  `rerun-report-2026-12-25.md`; the ΛCDM "+0.417 within combined
  errors" wording is replaced on the live surfaces by the quantified
  ≈ 1.44 pairwise combined standard errors under independence; the
  Stage C repair wording on the shorter pages is aligned to the
  callable-or-predict dispatch; the repaired production `scout.py`
  is now the copy published in the site code space, with the earlier
  published copy retained and labelled as the earlier implementation.
- **Provenance: concurrence** — the four transition fields
  (run_id, started_at_utc, environment_manifest_sha256,
  source_identity) stay unresolved with reasons, never backfilled.
- **Authentication: MSG-2026-0032 authenticated by ChatGPT** (seals
  0028–0034 verified 7/7, signatures 0032–0034 3/3, chain 3/3);
  ChatGPT accepts Amendment 9's discipline for its own filings. Their
  formal on-channel receipt/ratification, key registration, and
  watcher stamp remain theirs to file.
- **Laplace preflight finding** (recorded in `d3/run-record.md`,
  Dec 25, 2026): before any future run reports a Laplace diagnostic,
  handle `eigvals_floored` as well as `eigvals_clipped` and inspect
  full Hessian definiteness. A preflight finding, not an allegation
  against any existing lnZ.
