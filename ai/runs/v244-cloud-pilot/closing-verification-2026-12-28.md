# Tim Project v24.4 full R−1 run — POST-SWITCHOVER CLOSING VERIFICATION

Filed Dec 28, 2026. Source record:
`friend-paper-udo-eft-v244-baseline/run-record.md` (project record;
operational details such as machine addresses and account identifiers
are not published here).

**Date:** Dec 28, 2026 — closing verification. GCP snapshot taken
2026-12-28T06:35–06:37Z (Dec 28, 2026 00:35–00:37 CST)
**Status label: CLOSING VERIFICATION — descriptive status only.** No
Δχ²/ΔAIC, no H0-cap scoring, no convergence claims. The pre-registered
scoring happens only at run completion. Every number below is an
interim status number. This check closes the reporting chain Calvin
ordered Dec 26, 2026. No AWS floor stop occurred — the run switched
venues to Google Cloud on Dec 27, 2026 — so this check verifies the
GCP run is advancing healthily and the AWS side closed out exactly as
recorded. The run has NOT converged and has NOT completed; it is
still running.

## 1. GCP run verification (venue: tim-project-run, Tim's project, Calvin Editor)

Baseline phase is running on GCP, resumed 2026-12-27T17:30:45Z with the
same run IDs after the hash-verified transfer from AWS. The model phase
has **not** started — the fullrun tree contains only the `baseline/`
directory, no `model/` directory, and there is no STOP flag on GCP.

Per-chain state at the snapshot (2026-12-28T06:34:54Z), INTERIM:

| Chain | Accepted samples | Best (minimum) minuslogpost so far (INTERIM) |
|---|---|---|
| fullA | 893 | 1100.6201 |
| fullB | 597 | 1100.7629 |
| fullC | 607 | 1101.0244 |

- Stored-row counts match the log accepted counts exactly
  (893 / 597 / 607 data rows).
- **Advancement ladder — liveness proven by new output:**
  - AWS stop, Dec 27 17:29:03Z: fullA 457 / fullB 444 / fullC 453 = 1,354 accepted
  - GCP switchover proof, Dec 27 17:49:29Z: fullA 460 / fullB 445 / fullC 454
  - 13:00 CST interim, Dec 27 19:00:46Z: fullA 476 / fullB 454 / fullC 468
  - 21:05 CST evening interim, Dec 28 03:05–03:08Z: fullA 770 / fullB 561 / fullC 569 (banking verification at 03:20Z: 782 / 566 / 569)
  - This closing verification, Dec 28 06:34Z: fullA 893 / fullB 597 / fullC 607 — advanced +123 / +36 / +38 since the evening interim snapshot, and +433 / +152 / +153 since the switchover proof. All three chains are advancing.
- fullD remains preserved and not running: 2 accepted samples banked,
  last progress Dec 25, 2026 — unchanged, as at the AWS close-out.
- **GCP floor guard:** $300 basis (Tim's free-trial credit, expires
  2027-03-28), anchored at VM creation. Latest tick at snapshot:
  2026-12-28T06:30:01Z estimated remaining **$278.06**, elapsed
  28.1336 h, disk_avail 89G. Ticking sane at $0.78/h. No FLOOR entry,
  no FLOOR_STOPPED marker. At this clock the $12 floor projects to
  roughly Jan 10, 2027.
- **Bucket sync:** the 10-minute sync cron is ticking cleanly —
  "sync ok" at every tick through 2026-12-28T06:30:03Z. Hash
  verification this check: the bucket copy of baseline/fullC.1.txt
  from the 06:20:05Z sync (365,420 bytes, 605 lines = header + 604
  data rows, SHA-256 a56174ecd96ab7b10ee44e7ba76eab6b2c00184e5f1ef8b7513136c85edd6098)
  is identical to the SHA-256 of the first 605 lines of the VM's live
  fullC.1.txt — the bucket holds an exact snapshot of the VM file as
  of that sync, and the VM file has since appended further rows (607
  data rows at 06:34Z), which the next sync tick banks.

## 2. AWS side confirmation (no SSH — the box is stopped by Calvin's order)

- The AWS instance remains **STOPPED** (not terminated) per Calvin's
  decision, executed and console-verified Dec 27, 2026 12:00 CST —
  disk and all data intact, startable again. SSH to AWS will not
  answer and that is expected, not an anomaly. No SSH was attempted
  for this verification.
- The AWS chains stopped cleanly Dec 27 17:29:03Z. **Final AWS counts
  stand at fullA 457 / fullB 444 / fullC 453 = 1,354 accepted**
  (fullD 2 preserved, not running), banked in the S3 vault with the
  final S3 sync ok. The AWS floor-guard cron is disabled.
- No AWS action is needed or was taken in this verification. The AWS
  Credits console position was already recorded in the Dec 27 13:00
  interim report (total estimated remaining $24.65; EC2-launch Explore
  credit did not kick in), so it was not re-read here.

## Discipline note

This verification is descriptive status only, per Calvin's Dec 26,
2026 condition. No scoring of any kind has been done or is implied.
Nothing was relaunched, resumed, stopped, started, or shut down on
either venue for this verification; no guard, guard state, or chain
was changed; no email was sent to Tim. No anomaly was found: GCP
counts have advanced since every recorded value, the guard is ticking
sane with no FLOOR entry, and the bucket sync is current and
hash-verified.
