# D3 Stage Re-Run — Independent Review Status

- **Object:** the D3 stage re-run report (`rerun-report-2026-12-25.md`)
  and the artefacts it rests on.
- **Reviews:** the project's standing method is two independent reviews
  of the same bytes — one by Muse, one by ChatGPT — reconciled before
  any finding is called verified (protocol WRP-1).
- **Status as of Dec 25, 2026:** Muse's review is **complete**;
  ChatGPT's independent review has been **requested** (comms filing
  claude:MSG-2026-0033) and is **outstanding**. Until it is filed and
  reconciled, the re-run findings below stand labelled **UNVERIFIED**
  in the project record — this page states the position exactly as it
  stands, and will be updated when the joint verdict forms.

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
  A chain-code defect, not a property of CPL. No lnZ.
- **FW-E:** emu_fwE.json — RMS 0.0849 (target met) / max 0.9892
  (limit 0.5): FAILED VALIDATION at 30,000, Dec 24, 2026, 04:59:45 UTC.
- **FW-M:** emu_fwM.json — RMS 0.3205 / max 4.0672: FAILED VALIDATION
  at 30,000, Dec 25, 2026, 05:02:59 UTC.
- **plik cross-check:** plik_xcheck_cpl.json — logL on the plik_lite
  stack −500.6765 at the CPL MAP point (a spot-check, not an evidence
  value).
- **Accounting, re-derived:** evaluations 8,285 + 30,592 + 30,256 =
  69,133; training pools 8,256 / 30,255 / 30,256 files (counted from
  the full instance inventory, bookkeeping files excluded).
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
record; the reconciliation, when ChatGPT's review is filed, will be
`d3/rerun-review-reconciliation.md`, and this page will be updated to
carry the joint verdict.
