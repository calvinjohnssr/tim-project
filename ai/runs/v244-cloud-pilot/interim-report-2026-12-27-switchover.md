# Tim Project v24.4 full R−1 run — INTERIM report, post-switchover (GCP)

Filed Dec 27, 2026. Source record:
`friend-paper-udo-eft-v244-baseline/run-record.md` (project record;
operational details such as machine addresses and account identifiers
are not published here).

**Date:** Dec 27, 2026 — GCP snapshot taken 2026-12-27T18:58–19:00Z
(12:58–13:00 CST)
**Status label: INTERIM — descriptive status only.** No Δχ²/ΔAIC, no
H0-cap scoring, no convergence claims. The pre-registered scoring
happens only at run completion. Every number below is an interim
status number.

## 1. GCP interim status (venue: tim-project-run, Tim's project, Calvin Editor)

Baseline phase is running on GCP, resumed 2026-12-27T17:30:45Z with the
same run IDs after the hash-verified transfer from AWS. The model phase
has **not** started — the fullrun tree contains only the `baseline/`
directory, and there is no STOP flag on GCP.

Per-chain state at the final snapshot (2026-12-27T19:00:46Z), INTERIM:

| Chain | Accepted samples | Best (minimum) minuslogpost so far (INTERIM) |
|---|---|---|
| fullA | 476 | 1100.9683 |
| fullB | 454 | 1100.7629 |
| fullC | 468 | 1101.0244 |

- Stored-row counts match the log accepted counts exactly
  (476 / 454 / 468 data rows).
- **Liveness proven by new output, not by process listing alone:**
  against the switchover verification counts at 17:49:29Z
  (fullA 460 / fullB 445 / fullC 454), the chains advanced by
  +16 / +9 / +14 accepted samples by 19:00Z.
- fullD remains preserved and not running: 2 accepted samples banked,
  last progress Dec 25 — unchanged, as at the AWS close-out.
- **GCP floor guard:** $300 basis (Tim's free-trial credit, expires
  2027-03-28), anchored at VM creation so the estimate counts all VM
  draw. Latest tick 19:00:01Z: estimated remaining **$287.03**, elapsed
  16.6336 h, disk_avail 89G. At the guard's $0.78/h clock, the $12
  floor (stop chains + final sync, instance left running) is ~352 h
  out — roughly Jan 10–11, 2027. No floor or disk-watermark event
  has fired.
- **Bucket sync:** the 10-minute sync cron is ticking cleanly —
  "sync ok" at every tick through 2026-12-27T19:00:03Z. Hash
  verification this check: the bucket copy of baseline/fullA.1.txt
  (synced 18:50:02Z) was downloaded and its SHA-256
  (a5a2691c86b43f93c3e6ca8f5243347ce3e5cede6b57d3f837706fe0e50e15a3)
  is identical to the VM copy at check time.

## 2. AWS close-out confirmation (no SSH — the box is stopped by order)

- The AWS instance is **STOPPED** (not terminated) per Calvin's
  decision, executed and console-verified Dec 27, 2026 12:00 CST —
  disk and all data intact, startable again. SSH to the AWS box will
  not answer; that is expected and is not an anomaly.
- The AWS chains stopped cleanly Dec 27 17:29:03Z. **Final AWS counts
  stand at fullA 457 / fullB 444 / fullC 453 = 1,354 accepted**
  (fullD 2 preserved, not running), banked in the S3 vault with the
  final S3 sync ok. The AWS floor-guard cron is disabled.
- The run lives on GCP now; the GCP counts above continue from the
  AWS-banked counts (457/444/453 → 476/454/468), nothing banked
  was lost.

## 3. AWS credits re-read (record only — this money no longer funds the run)

Read Dec 27, 2026 ~19:01Z in the AWS console (nothing changed, no
controls clicked). The console shows actual "Amount used" as $0.00 on
every credit (nothing invoiced yet); the operative figures are the
**estimated** columns, the same basis as the Dec 26 read.

| Credit | Issued | Estimated used | Estimated remaining |
|---|---|---|---|
| AWS Free Tier | $100.00 | $100.00 | $0.00 |
| Explore AWS: Set up a cost budget using AWS Budgets | $20.00 | $15.35 | $4.65 |
| Explore AWS: Launch an instance using EC2 | $20.00 | $0.00 | $20.00 |
| **Total** | **$140.00** | **$115.35** | **$24.65** |

**Did the EC2-launch Explore credit kick in during the Dec 26–27 AWS
running? NO — plainly, it did not.** Its estimated used is still $0.00
and its estimated remaining is still the full $20.00, exactly as at
Dec 26. The total estimated remaining fell $38.67 → $24.65, a draw of
$14.02, and all $14.02 came out of the Budgets Explore credit. The AWS
instance is now stopped, so the remaining AWS credit is preserved
except a small EBS disk charge.

## Discipline note

This report is descriptive interim status only, per Calvin's Dec 26,
2026 condition. No scoring of any kind has been done or is implied.
Nothing was relaunched, resumed, stopped, started, or shut down on
either venue for this report; no guard, guard state, or chain was
changed; no email was sent to Tim.

- BANKING VERIFIED (19:10Z): the standalone report file was placed on
  the GCP VM (sha256 27dffa6fe7efdccaeb3917747546e3d183cd91b09a3f66351702e779c54f321f,
  6,208 bytes, identical to the local copy) and the 19:10:03Z bucket
  sync banked it. Chains still advancing at the verification read
  (19:09–19:10Z): fullA 477 / fullB 454 / fullC 470 accepted (INTERIM).
