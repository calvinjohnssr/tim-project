# Tim Project v24.4 full R−1 run — INTERIM report, evening (GCP)

Filed Dec 27, 2026. Source record:
`friend-paper-udo-eft-v244-baseline/run-record.md` (project record;
operational details such as machine addresses and account identifiers
are not published here).

**Date:** Dec 27, 2026 — evening interim. GCP snapshot taken
2026-12-28T03:05–03:08Z (Dec 27, 2026 21:05–21:08 CST)
**Status label: INTERIM — descriptive status only.** No Δχ²/ΔAIC, no
H0-cap scoring, no convergence claims. The pre-registered scoring
happens only at run completion. Every number below is an interim
status number.

## 1. GCP interim status (venue: tim-project-run, Tim's project, Calvin Editor)

Baseline phase is running on GCP, resumed 2026-12-27T17:30:45Z with the
same run IDs after the hash-verified transfer from AWS. The model phase
has **not** started — the fullrun tree contains only the `baseline/`
directory, and there is no STOP flag on GCP.

Per-chain state at the final snapshot (2026-12-28T03:05–03:08Z), INTERIM:

| Chain | Accepted samples | Best (minimum) minuslogpost so far (INTERIM) |
|---|---|---|
| fullA | 770 | 1100.9683 |
| fullB | 561 | 1100.7629 |
| fullC | 569 | 1101.0244 |

- Stored-row counts match the log accepted counts exactly
  (770 / 561 / 569 data rows).
- **Liveness proven by new output, not by process listing alone:**
  against the switchover verification counts at 17:49:29Z
  (fullA 460 / fullB 445 / fullC 454), the chains have advanced by
  +310 / +116 / +115 accepted samples. Against the 13:00 CST interim
  report earlier today (fullA 476 / fullB 454 / fullC 468), they have
  advanced by +294 / +107 / +101. Within this check itself, the
  Progress step counters advanced between the 03:05Z and 03:07–03:08Z
  reads.
- fullD remains preserved and not running: 2 accepted samples banked,
  last progress Dec 25, 2026 — unchanged, as at the AWS close-out.
  fullE has no chain file (0 samples, Dec 25 launch attempt only).
- **GCP floor guard:** $300 basis (Tim's free-trial credit, expires
  2027-03-28), anchored at VM creation. Latest tick at snapshot:
  2026-12-28T03:00:01Z estimated remaining **$280.79**, elapsed
  24.6336 h, disk_avail 89G. At the guard's $0.78/h clock, the $12
  floor (stop chains + final bucket sync, instance left running) is
  ~344 h out — roughly Jan 10, 2027. No floor or disk-watermark event
  has fired.
- **Bucket sync:** the 10-minute sync cron is ticking cleanly —
  "sync ok" at every tick through 2026-12-28T03:00:04Z. Hash
  verification this check: the bucket copy of baseline/fullA.1.txt
  from the 03:00:03Z sync (464,476 bytes, 769 lines = header + 768
  data rows) was downloaded; its SHA-256
  (6d8fe474890815468f55ad3c19271b2772af46df74f1f7c6a8f0858733da87a1)
  is identical to the SHA-256 of the first 769 lines of the VM's live
  fullA.1.txt — the bucket holds an exact snapshot of the VM file as
  of that sync, and the VM file has since appended further rows, which
  the next sync tick banks.

## 2. Resume-state documentation (summary)

- **Stored-row counts (resume basis, INTERIM snapshot 03:05–03:08Z):**
  baseline fullA 770 rows, fullB 561 rows, fullC 569 rows, fullD 2 rows
  (preserved, not running); fullE no chain file. Model phase: no
  chains, no directory — it has not started.
- **Checkpoint / covmat presence:** for each of fullA, fullB, fullC and
  fullD, both the checkpoint and covmat files are present. The
  checkpoint Rminus1_last values recorded in the source record are
  descriptive file contents only — no convergence claim is made
  from them.
- **Chain-file validation (read-only, this check):** the project's
  chain validator was run over the fullA/fullB/fullC/fullD files:
  **{files: 4, rows: 1902, problems: [], ok: True}** — zero problems.
- **Resume recipe:** as used at the switchover — validate the banked
  chain files read-only, confirm no STOP flag exists, then launch the
  resume driver detached; baseline first, model auto-follows baseline
  completion. On resume each chain log records "Resuming from previous
  sample!" / "Sampling!" and counts continue from banked, not from zero.
- **Guard basis:** estimated remaining = $300 − $0.78/h × elapsed hours
  since VM creation. At ≤ $12.00 the guard stops the chains, runs the
  final bucket sync, and leaves the instance running. The trial
  account was never upgraded, so at $0 the trial itself hard-stops the
  resource; there is no real-money path.
- **Bucket sync currency:** "sync ok" at every tick through
  2026-12-28T03:00:04Z, with the fullA hash verification above. Sync
  is current within its normal 10-minute cadence.

## Discipline note

This report is descriptive interim status only, per Calvin's Dec 26,
2026 condition. No scoring of any kind has been done or is implied.
Nothing was relaunched, resumed, stopped, started, or shut down on
either venue for this report; no guard, guard state, or chain was
modified; no email was sent to Tim.

- BANKING VERIFIED (03:20Z): the standalone report file was placed on
  the GCP VM (sha256 72b10f7583f0f254b32e52c9237cd885b206ed4d3c9c1a506e89e1c18dc158ee,
  8,749 bytes, identical to the local copy) and the 03:20:03Z bucket
  sync banked it, downloaded copy hash-identical. Guard at 03:20:01Z:
  estimated remaining $280.53, elapsed 24.9669 h, disk 89G. Chains
  still advancing at the verification read (03:20–03:21Z):
  fullA 782 / fullB 566 / fullC 569 accepted (INTERIM).
