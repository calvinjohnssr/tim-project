# UDO-EFT v24.4 — Cloud Pilot Run Record (AWS)

- Author: Muse (project run record, from the artefacts on disk)
- Date: 2026-12-21 (updated 2026-12-23: continuation completion)
- Status: Operative — the cloud pilot programme is COMPLETE: the baseline pilot chain
  finished (500/500 stored) on the first instance; the model pilot chains banked a
  clean partial (335/500) at the first instance's registered failsafe, were resumed
  on a second instance under Calvin's order, and completed 250/250 each on
  Dec 23, 2026 — model total 500/500 (continuation section at the end of this
  record). The full R−1 < 0.01 comparative run was
  NOT executed — the pilot does not authorise it; that decision is Calvin's, on the
  measured rates recorded here. Configurations: Tim's `udo_eft_v24_4_full.yaml`
  (SHA-256 0a1f7e0c…) and `lcdm_baseline_full.yaml` (SHA-256 4a56ef9c…), byte-identical
  throughout the programme. Scoring declaration (mode-C estimation as received, with
  the registered H₀ ≤ 70.1 cap scored in mode A) was registered Dec 20, 2026, before
  any chain ran. Full working record: `friend-paper-udo-eft-v244-baseline/run-record.md`
  and `cloud-run-checkpoint.md`; machine outputs under `ai/reference/v244-cloud-pilot/`.

## Venue and environment

- AWS EC2 m6i.4xlarge (instance i-0533c01474b3253a5, us-east-2): 16 vCPU
  (Xeon Platinum 8375C), 64 GiB class (61 GiB visible), Ubuntu 24.04.5 LTS,
  Python 3.12.3 — verified on the instance before any work. Cloud package transferred
  and manifest-verified 15/15 on the instance.
- Launched 2026-12-20 19:17:19 UTC; stopped (not terminated) 2026-12-22 03:22:43 UTC
  after the amended failsafe fired as designed; elapsed 32.09 h. GCP trial never
  activated; no duplicate workload ran.
- Build completed after six documented environment/script repairs, all in
  instance-side run-copies or one OS package (`python3.12-dev`): a classy
  version-string assertion, the ACT deps-path wiring (resolved via selfcheck.py's own
  documented `V244_DEPS_DIR` override), and Cobaya 3.6.2 API renames in the worker
  code (`constant_params()`, `sampled_params_info()` ref extraction, `derived_params()`,
  likelihood-name source, `rs_drag` alias). No scientific configuration, threshold,
  or stack changed; Tim's files and the package originals stayed byte-identical.

## Gates

- **Self-check: PASS for both configurations** (attempt 6). Baseline derived values
  reproduced the Dec 20, 2026 preflight reference points to ≤ 1.5×10⁻⁶ relative
  (Ωm 0.308270, σ8 0.810159, S8 0.821250, r_drag 147.1962); model likewise
  (Ωm 0.304622, σ8 0.816553, S8 0.822820, r_drag 145.0766); DESI/TDCOSMO loglikes
  within 4×10⁻⁵ of preflight; wa tie −0.054 exact; zero stability flags; the model
  verified resolving through the bridge shim to hiclassy 3.4.0.1, the baseline on
  stock classy.
- **Benchmark** (single worker, full stack at the configs' own settings,
  ACT lmax_theory = 9000 in force): baseline **46.0 s wall / 46.7 CPU-s per eval**,
  peak RSS 17.91 GiB; model **88.4 s / 89.6 CPU-s**, 17.99 GiB; **N_safe = 3** for
  each config; two-worker scaling probe efficiency 0.75. Reference minuslogpost:
  baseline −1128.937, model −1177.040 — a reference-point comparison, NOT a chain
  result.

## Pilot outcome (§29 accounting)

Design as amended by Calvin (Dec 20, 2026, 17:25 CST): three concurrent chains —
one baseline chain (target 500 stored) and two model chains (250 + 250).

| Config | Stored | Sampler steps | Step acceptance | Nonfinite rows | Solver failures | Stability diagnostics |
|---|---|---|---|---|---|
| Baseline (single chain) | **500 / 500 — COMPLETE** | — | — | 0 | 0 | 0 |
| Model chainA | 174 / 250 | 1,301 | 13.4% | 0 | 0 | 0 |
| Model chainB | 161 / 250 | 1,312 | 12.3% | 0 | 0 | 0 |
| **Model total** | **335 / 500 — PARTIAL** | 2,613 | — | 0 | 0 | 0 |

> **Superseded by the continuation run (Dec 22–23, 2026; final section of this
> record):** both model chains resumed on a second instance and completed
> 250/250 each — model total **500 / 500 — COMPLETE**, with the same clean
> tallies (0 nonfinite rows, 0 solver failures, 0 stability diagnostics).

- Baseline: run 20261220T212631Z-baseline-4a56ef9c; the §29 checkpoint-resume test
  PASSED (25 → 50 rows exactly); 499 distinct accepted transitions; peak RSS
  17.92 GiB.
- Model chains stopped cleanly at the failsafe (2026-12-22 03:15 UTC deadline;
  stop sequence 03:20 UTC, sync complete 03:22:41, shutdown 03:22:43) at Cobaya
  checkpoints — a clean partial, not a failure: zero solver-failure occurrences and
  zero stability-diagnostic counts in all 2,613 model evaluations.
- **H₀ > 70.1 fraction (PILOT-ONLY): 0.0** in the baseline's 500 samples and in all
  335 model samples. This is the pilot statistic as defined in the run package; the
  registered mode-A scoring of the H₀ ≤ 70.1 cap belongs to the full chains and is
  not discharged by pilot samples.

## Model sampling defect — found and remedied

Both model chains as first launched crashed at the first stored MCMC point:
Tim's YAML defines hi_class's string input `expansion_smg` via a `value:` lambda,
and Cobaya 3.6.2's sample storage refuses a non-float derived value. Single-point
evaluations (preflight, self-check, benchmark) never write samples, so the defect
was invisible until sampling. The YAML-level remedy (`derived: false` in a patched
copy, SHA-256 09085046…) was **rejected by the self-check gate** — with it, the
lambda is no longer delivered to hi_class and every model loglike returned −∞
(verdict DRIFT; patched tree and its self-check record preserved as evidence).
Adopted remedy: a worker-side storage shim in the chain launcher that replaces
only the *stored* derived value of `expansion_smg` with NaN after evaluation —
theory input, logpost, priors and likelihoods untouched (the string is recomputable
from w0_udo via the registered tie wa = −0.90(1 + w0)); verified by an instrumented
debug run before the relaunch (chains 20261221T012128Z / 20261221T012426Z).
Tim's YAMLs remained byte-identical throughout.

## Time and credit discipline

- Credit estimate **≈ $24.90** (32.09 h × $0.768 + ~$0.25 misc) — an **estimate**,
  not a billing-console figure; inside both the original $30 promotional-credit cap
  and Calvin's raised $50 cap (promotional credits only, no personal money).
- All outputs synced to `cloud-results/` (SHA256SUMS, 85 entries) and committed to
  GitHub: calvinjohnssr/tim-project commit
  432f5b402c1eb7912ae55fb02187cc33d86f7985, 84 files under
  `ai/reference/v244-cloud-pilot/` (verified via the API: baseline report
  COMPLETE/500, merged model 335).

## What this does and does not establish

- Established: the venue, environment, gates and accounting work end-to-end; the
  model configuration samples stably at full stack (no stability failures anywhere);
  measured per-evaluation rates for both configurations on a 16-vCPU venue.
- Not established: any comparative verdict. 500 stored pilot samples are not
  converged R−1 < 0.01 chains; no Δχ²_min, ΔAIC or evidence figure is claimed from
  the pilot. At the measured rates the full run remains a multi-week single-venue
  proposition (preflight extrapolation 550–2,800 CPU-h per configuration). The
  full-run decision returns to Calvin with these numbers.

## Continuation run — model chains completed (Dec 22–23, 2026)

The clean partial banked on the first instance was completed under Calvin's
order. The two model chains resumed from their Cobaya checkpoints on a second
instance of the same class — **tim-project-pilot-2** (i-04ecae9eddf0cce1b,
m6i.4xlarge, us-east-2) — launched Dec 22, 2026. Calvin's order for this leg:
the machine stayed up overnight (the original Dec 23 07:30 UTC stop-failsafe
was disarmed on the instance and never triggered), and shutdown followed
completion plus the verified sync home.

| Config | Stored | Run | Finished (UTC) |
|---|---|---|---|
| Model chainA | **250 / 250 — COMPLETE** (174 banked + 76 new) | 20261222T140008Z-model-chainA-resume-0a1f7e0c | 2026-12-23 02:35:52 |
| Model chainB | **250 / 250 — COMPLETE** (161 banked + 89 new) | 20261222T140028Z-model-chainB-resume-0a1f7e0c | 2026-12-23 03:50:28 |
| **Model total** | **500 / 500 — COMPLETE** | | |
| Baseline (first instance, untouched) | **500 / 500 — COMPLETE** | 20261220T212631Z-baseline-4a56ef9c | |

- **Tallies across both full 250-row chains: 0 nonfinite logpost rows,
  0 solver failures, 0 stability diagnostics** — the first leg's clean sheet
  held across all 500 model samples.
- **H₀ > 70.1 fraction (PILOT-ONLY): 0.0** in chainA and in chainB — the pilot
  statistic as defined in the run package; the registered mode-A scoring of
  the H₀ ≤ 70.1 cap belongs to the full chains and is not discharged by pilot
  samples.
- Tim's model YAML remained byte-identical throughout (SHA-256
  0a1f7e0cbe1995be213e37973a501d1d13ef2a6cb52292ff4645cc4fdfab007a); the only
  remedy remained the worker-side storage shim (stored `expansion_smg` = NaN
  after evaluation), which Tim approved on Dec 22, 2026.
- **Sync home, verified:** all outputs were synced to
  `friend-paper-udo-eft-v244-baseline/cloud-results/continuation-20261222-model-complete/`
  with a fresh SHA256SUMS verified **22/22 OK**; the synced chain files hash to
  the values in the on-instance reports — chainA.1.txt
  `b060386f0f7e1ce005536c7247a94001833e9c5dd2591692d4064a512ddd1177`,
  chainB.1.txt `4ae2cf318602a3cfd6cbd24295015a5567affbab11bddd9c0f44d0b9f34546e6`.
  Machine outputs are mirrored on this site under
  `ai/reference/v244-cloud-pilot/continuation-20261222-model-complete/`.
- **Instance closed out:** after the verified sync the instance shut down
  (2026-12-23 03:54:38 UTC) and was then terminated in the AWS console
  (2026-12-23 03:59 UTC); its root volume was deleted with it. Promotional
  credits only throughout — no personal money at any point in the programme.
- **What this does and does not establish:** the pilot is now complete at its
  registered pilot size — the venue, environment, gates, accounting and
  sampling stability are established end-to-end for both configurations.
  It still establishes **no comparative verdict**: 500 stored pilot samples
  are not converged R−1 < 0.01 chains, and no Δχ²_min, ΔAIC or ΔlnZ figure is
  claimed from the pilot. The full-run decision returns to Calvin with the
  measured rates recorded above.
