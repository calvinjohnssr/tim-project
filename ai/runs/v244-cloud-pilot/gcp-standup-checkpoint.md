# UDO-EFT v24.4 — GCP Stand-Up Checkpoint (venue transfer)

Filed Dec 27, 2026; updated Dec 28, 2026 for the completed switchover.
Source record: `friend-paper-udo-eft-v244-baseline/gcp-standup-checkpoint.md`
+ `run-record.md` (project record; operational details such as machine
addresses, access instructions and account identifiers are not published here).

## Status: COMPLETE — switchover done, run live on GCP

- **Venue confirmed:** Tim's $300 Google Cloud free-trial credit is real
  and active — Promo "Free Trial", $300.00 value, expiration Mar 28, 2027
  (confirmed Dec 26, 2026). Calvin's own GCP was verified NOT usable the
  same evening (billing account closed, no credits) — that earlier
  "$300 banner" reading is superseded by the verification pass. Spend
  basis: Tim's trial credit only; the account is free-trial (not
  upgraded), so there is no real-money path.
- **VM stood up:** `tim-project-run` in Tim's project (Calvin Editor,
  Tim Owner, no billing access) — 16 vCPU, 62 GB RAM, 93 GB free disk,
  Ubuntu 24.04.5 LTS, Python 3.12.3. Version parity with the AWS
  reference build is EXACT, so the environment was tar-mirrored from AWS.
- **Package verified:** the cloud package transferred to the VM and its
  `manifest.sha256` verified 15/15 OK, including both of Tim's YAMLs at
  their pinned hashes.
- **Environment mirror verified:** the AWS → GCP environment archive
  assembled on the VM with SHA-256
  `3259edf25e11df0dfaf9b3648c5ee4318ddd0670c011b4b849497a6f2b53d9ca`,
  matching the AWS archive; both venvs import OK.
- **SELF-CHECK GATE: PASS BOTH CONFIGS (Dec 27, 2026, 03:51 UTC).**
  Baseline: 59.6 s wall, peak RSS 17.90 GiB, minuslogpost −1128.937 —
  the pilot reference exactly. Model: 117.9 s wall, peak RSS 17.98 GiB,
  minuslogpost −1177.040 — the pilot reference exactly. Exit 0, no
  stability flags, either config. Per-evaluation wall times run
  ~31–34% slower than the AWS box, so chain throughput on GCP is
  ~25% lower per chain. N_safe = 3 unchanged.
- **Bucket round-trip: PASS (Dec 27, 2026, 17:27 UTC).** The earlier
  403 blocker was fixed by a console action (storage access granted to
  the VM, with the needed API scopes): a test object was written to the
  results bucket, read back with a matching SHA-256, and deleted.
- **GCP floor guard armed (17:28 UTC):** $300 basis anchored at VM
  creation, $12 floor → stop chains + final bucket sync, instance left
  running; first tick estimated remaining $288.21, disk 89G. At the
  guard's $0.78/h clock the $12 floor projects to roughly Jan 10, 2027.
- **AWS stop (17:29:03 UTC):** live counts read first — fullA 457 /
  fullB 444 / fullC 453 = **1,354 accepted** (fullD 2 preserved). Chains
  stopped cleanly, final S3 sync ok, AWS floor-guard cron disabled,
  AWS instance left running at that point (see the stop decision below).
- **Transfer verified:** the fullrun tree (1.4 MB, 52 files) tar
  SHA-256 `d882b2c2c3582d29daf96cb000dad441e6733d6f6d9ef147297c42ca6908e1ed`
  — identical on AWS, local staging, and GCP; chain files byte-identical
  on GCP; driver and launcher byte-identical to AWS; no STOP flag on GCP.
- **GCP resume (17:30:45 UTC) — liveness proven by new output:** chains
  resumed on the same run IDs; at 17:49:29 UTC — fullA 460 (+3) /
  fullB 445 (+1) / fullC 454 (+1), all logs recording "Resuming from
  previous sample!" and "Sampling!". Bucket sync hash-verified; guard
  ticking (estimated $288.07 at 17:40 UTC). The model phase auto-follows
  baseline completion; it has not started.
- **AWS instance stopped — Calvin's decision (Dec 27, 2026):** after the
  switchover, the idle AWS instance was stopped (not terminated) via the
  console to preserve its remaining credit — stop initiated 17:59:48 UTC,
  state verified "Stopped" at 18:00 UTC. Disk and all on-box data intact;
  the instance can be started again at any time. EC2 compute charges are
  now zero; only the small EBS disk charge continues. All run data also
  lives in the S3 vault and on the GCP VM.

## What this does and does not establish

Established: the GCP venue exists, matches the AWS build exactly, passes
the same self-check gate at the same reference points, and the full run
now lives there with its counts continuing from the AWS-banked counts —
nothing banked was lost. Not established: any full-run result — no
Δχ², ΔAIC, H0-cap scoring or convergence claim is made from the
transfer or from any interim count. The run has NOT converged and has
NOT completed; it is still running. Interim status after the switchover
is filed in the three reports alongside this checkpoint
(`interim-report-2026-12-27-switchover.md`,
`interim-report-2026-12-27-evening.md`,
`closing-verification-2026-12-28.md`); the latest of them (Dec 28, 2026,
00:35 CST) records fullA 893 / fullB 597 / fullC 607 accepted, guard
estimated remaining $278.06, bucket sync current and hash-verified, no
anomaly found.
