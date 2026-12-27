# UDO-EFT v24.4 — GCP Stand-Up Checkpoint (venue transfer)

Filed Dec 27, 2026. Source record: `friend-paper-udo-eft-v244-baseline/gcp-standup-checkpoint.md`
+ `run-record.md` (project record; operational details such as machine
addresses and access instructions are not published here).

## Status: IN PROGRESS — self-check PASS both configs; switchover HELD

- **Venue confirmed:** Tim's $300 Google Cloud free-trial credit is real
  and active — Promo "Free Trial", $300.00 value, $300.00 remaining,
  expiration Mar 28, 2027 (screenshot relayed by Calvin, Dec 26, 2026
  20:16 CST). Calvin's own GCP was verified NOT usable the same evening
  (billing account closed, no credits) — that earlier "$300 banner"
  reading is superseded by the verification pass. Spend basis: Tim's
  trial credit only; the account is free-trial (not upgraded), and a
  floor guard will be armed on the VM on the same discipline as AWS.
- **VM stood up:** `tim-project-run` in Tim's project (Calvin Editor,
  Tim Owner, no billing access) — 16 vCPU, 62 GB RAM (61 available),
  93 GB free disk, Ubuntu 24.04.5 LTS, Python 3.12.3. Version parity
  with the AWS reference build is EXACT, so the environment was
  tar-mirrored from AWS at identical `/home/ubuntu` paths.
- **Package verified:** the cloud package transferred to the VM and its
  `manifest.sha256` verified 15/15 OK, including both of Tim's YAMLs at
  their pinned hashes. AWS operational extras were overlaid.
- **Environment mirror verified:** the AWS → GCP environment archive
  assembled on the VM with SHA-256
  `3259edf25e11df0dfaf9b3648c5ee4318ddd0670c011b4b849497a6f2b53d9ca`,
  matching the AWS archive; extracted to `/home/ubuntu/v244` (4.0 G,
  full layout); both venvs import OK.
- **SELF-CHECK GATE: PASS BOTH CONFIGS (Dec 27, 2026, 03:51 UTC).**
  Baseline: 59.6 s wall, peak RSS 17.90 GiB, minuslogpost −1128.937 —
  the pilot reference exactly. Model: 117.9 s wall, peak RSS 17.98 GiB,
  minuslogpost −1177.040 — the pilot reference exactly. Exit 0, no
  stability flags, either config. Per-evaluation wall times run
  ~31–34% slower than the AWS box at identical memory, so chain
  throughput on GCP will be ~25% lower per chain. N_safe = 3 unchanged.
- **BLOCKER — switchover held:** bucket sync from the VM returns 403 —
  the VM's default service account has no storage permissions on the
  results bucket (`storage.objects.list` denied). Per the stand-up
  brief this was reported, not improvised around: no keys were created
  and no credentials placed. The fix is a console action by an Editor:
  grant that service account Storage Object Admin on the bucket, and
  check the instance's API access scopes include storage read/write.
  Gate work proceeded independently; the switchover will not happen
  until the sync round-trip verifies.
- **AWS run — live and untouched:** baseline chains running at the
  Dec 27, 2026, 02:30 UTC snapshot: fullA 227 / fullB 218 / fullC 204 =
  **649 accepted samples**. Floor guard healthy (estimated remaining
  $32.98 at that snapshot). Nothing on AWS has been touched by the
  stand-up; by design it stays live until the GCP gate and sync both
  pass.

## What this does and does not establish

Established: the GCP venue exists, matches the AWS build exactly, and
passes the same self-check gate at the same reference points. Not
established: any full-run result — no chain state has moved, no GCP
chain has sampled, and no Δχ², ΔAIC or evidence figure is claimed from
the stand-up. The full R−1 < 0.01 run remains the AWS run until the
switchover completes.
