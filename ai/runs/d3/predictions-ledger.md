# D3 — Registered Predictions Ledger

Registered in advance per Rule 11 / protocol P3 (six fields per entry; no
retroactive band edits — amendments are dated and appended, never rewritten).
Scoring verdicts: CONFIRMED / FAILED / CONSISTENT–NOT SCORED / UNSCORED–HINT.

---

## Stage A pilot entries (registered Dec 17, 2026, before the pilot runs)

**D3-P1 — CLASS per-point cost.**
- Prediction: one plik-grade ΛCDM classy evaluation (§3 settings of design.md)
  on this VM costs 2–10 s wall (median), i.e. the ~125 CPU-hour deeper-pass
  route estimate implies a five-model training programme of order 10⁵ points
  is NOT what the estimate assumed, or the estimate's per-point cost was
  GPU-era optimistic.
- Basis: D2 planck-leg evaluations completed interactively (seconds-scale);
  growth-run CLASS fork calls in Stage 1 gates were seconds-scale.
- Registered: Dec 17, 2026, before any pilot timing.
- Score when: pilot timing table filed (results/stageA-pilot.md).
- Verdict: **CONFIRMED** (scored Dec 17, 2026; stageA-pilot.md §1, §6).
  Measured median 3.41 s/point (mean 3.42, range 2.59–5.44, n = 320).

**D3-P2 — Pilot emulator accuracy scaling.**
- Prediction: a PCA+MLP emulator trained on 256 ΛCDM points reaches
  |ΔlogL| (plik_lite stack, held-out) RMS in the range 1–10 — i.e. NOT yet
  evidence-grade (target ≲ 0.1) — and the 128→256 accuracy improvement is
  consistent with a power-law in N with exponent between −1 and −0.4 in
  ΔlogL RMS, putting evidence-grade N in the 10⁴–10⁵ range per model.
- Basis: CONNECT/CosmoPower literature (10⁴–10⁶ training points for
  sub-0.1 logL accuracy in 6–7 dimensions); pilot is 2–3 orders below that.
- Registered: Dec 17, 2026, before any pilot training.
- Score when: pilot accuracy table filed.
- Verdict: **FAILED** (scored Dec 17, 2026; stageA-pilot.md §2, §6).
  Measured ΔlogL RMS at N = 256 is 1228 (predicted band 1–10). The
  exponent clause survives (−0.43 vs band [−1, −0.4]) and is what kills
  the N clause: full-box extrapolation to RMS 0.1 gives ~10¹²
  points/model, not 10⁴–10⁵. Decomposition: PCA truncation alone is
  0.25 near-peak; the MLP regression is the failure.

**D3-P3 — Full-plik per-call cost.**
- Prediction: full plik via the installed clipy costs ≥ 0.5 s per call
  (≥ 30× plik_lite), making sampled-nuisance full plik the dominant Stage C
  cost at dynesty call counts (~10⁵–10⁶ calls/model): ≥ 15 CPU-hours/model
  of pure likelihood time even with a perfect emulator.
- Basis: clipy is a pure-python reimplementation; plik_lite's analytic
  marginalisation exists precisely to avoid this cost.
- Registered: Dec 17, 2026, before any pilot timing.
- Score when: pilot likelihood-timing table filed.
- Verdict: **FAILED as registered, with surviving clauses** (scored
  Dec 17, 2026; stageA-pilot.md §3, §6). Measured full-plik median
  0.124 s/call — the ≥ 0.5 s headline is wrong by ~4×. Ratio clause
  survives (73× vs predicted ≥ 30× plik_lite's 0.0017 s). The
  ≥ 15 CPU-h/model clause survives only at 10⁶ calls (~34 CPU-h);
  at 10⁵ calls it is ~3.4 CPU-h. Full plik is a secondary cost;
  training cost dominates.

## Stage C entries

**FROZEN Dec 17, 2026 (~18:12 CST), under P8, after the Stage A NO-GO
and Calvin's adoption of Alt A + Alt B (18:10 CST), BEFORE any Stage B
training or Stage C evidence run.**

### Frozen prior table (identical on shared parameters across all models)

Shared (all five models), flat priors:
| parameter | prior |
|---|---|
| ω_b | [0.019, 0.026] |
| ω_cdm (early-density analogue for FW/MF-1) | [0.09, 0.16] |
| H0 | [55, 85] |
| ln(10¹⁰A_s) | [2.9, 3.2] |
| n_s | [0.90, 1.03] |
| τ_reio | [0.02, 0.10] |

Model-specific, flat priors (the D2 Stage-5 base/freeex conventions):
| model | extra parameters |
|---|---|
| ΛCDM | — |
| CPL | w₀ ∈ [−2, 0], wₐ ∈ [−3, 2] |
| FW-E | w₀ ∈ [−2, 0], wₐ ∈ [−3, 2], ε_ex ∈ [0, 0.30], a_c ∈ [0.30, 1.0] |
| FW-M | same as FW-E |
| MF-1 | log₁₀n ∈ [1, 7] (MF-1's own base prior; ω_cdm slot carries ω_dust) |

A_planck fixed = 1.0 for all models (D2 planck-leg convention) — Stage C evidences are therefore CONDITIONAL on A_planck = 1.0 (amended Dec 18, 2026, cross-walk C2; sensitivity at the plik_lite prior edge reported per model, design.md §8 items 4 and 6).
Likelihood stack (all models, Alt B): planck_2018_highl_plik.TTTEEE_lite
+ planck_2018_lowl.TT + planck_2018_lowl.EE, plc_3.0 data at
growth-run/cobaya_packages — labelled "nuisance-marginalised plik
(plik_lite)" in every product. Lensing likelihood excluded (stated).
Sampler: dynesty nlive = 600, dlogz = 0.05, checkpoint_every = 60 s
(dill pickler, per D2). Second estimator: Laplace at the MAP (P1(d)),
with the D2 caveat (invalid where the MAP sits in a flat/unbounded
direction — flagged, not hidden). Prior sensitivity per P1(c): halved
and doubled widths on every non-shared parameter.

### Known-answer expectations (registered before Stage C)

- **KAT-1 (fiducial recovery).** Each pipeline, evaluated at the Planck
  fiducial (ω_b 0.02236, ω_cdm 0.1200, H0 67.4, A_s 2.09897e-9,
  n_s 0.9649, τ 0.054), must reproduce the D2 planck-leg ΛCDM total
  χ² = 1026.86 within ±2 (the pilot harness already validated FixedCl
  vs classy-theory to |ΔlogL| ≤ 0.07).
- **KAT-2 (CPL sign).** Planck-only evidence is expected to mildly
  disfavour or roughly tie CPL vs ΛCDM: registered expectation
  Δln Z(CPL − ΛCDM) ∈ [−3, +1]. Basis: Planck-alone posteriors sit
  close to (w₀, wₐ) = (−1, 0) relative to the frozen CPL prior volume,
  and the Bayesian DESI+Planck reanalysis (academy-04 §1.4) gives
  ln B = −0.57 ± 0.26 for a dataset that adds DESI's dynamical pull;
  Planck alone should be no more favourable to CPL. A Stage C result
  outside [−3, +1] triggers a pipeline audit before any framework model
  is quoted.
- **KAT-3 (absolute scale).** Absolute ln Z values under the plik_lite
  stack are NOT comparable to published full-plik Planck evidences
  (different likelihood normalisation); only Δln Z within this run,
  under identical stack and priors, is a product. Registered so no
  later product quotes an absolute D3 ln Z against a published one.

### Alt A registered expectations (Stage B)

- **D3-P4 — focused-design gate.** Prediction: for ΛCDM, an emulator
  trained on N ≤ 30,000 posterior-focused points (5σ ellipsoid) passes
  the gate (held-out focused ΔlogL RMS ≤ 0.1). Basis: pilot
  decomposition (PCA truncation alone is 0.25 near-peak at N = 256;
  CONNECT/CosmoPower reach ≲0.1 near-peak with 10⁴–10⁵ focused points).
  Score when: the ΛCDM Stage B validation result is filed.
- **D3-P5 — containment.** Prediction: for every model that receives an
  evidence number, ≥ 99% of its dynesty posterior mass lies inside its
  validated ellipsoid. Score when: Stage C per-model cards are filed.

## Amendments

- **Dec 17, 2026, 18:10 CST — Alternative A + B adopted by Calvin**
  (decision-widget tap; recorded in design.md §8 and run-record.md).
  Training distribution and accuracy criterion change as specified
  there; P8 prior-volume reading re-frozen (design.md §8 item 3).
  No Stage A entry above is altered; D3-P1…P3 stand as scored.
