# D3 Stage B — Progress Record (interim, Dec 17, 2026 ~18:50 CST)

**Alt A adopted** by Calvin Dec 17, 2026, 18:10 CST (decision-widget
tap). Design amendment: design.md §8, written before any Stage B
computation. Priors + known-answer expectations (KAT-1…3) + Alt A
predictions (D3-P4/P5) frozen in predictions-ledger.md the same hour.

## Done

- **KAT-1 pre-check PASS:** fiducial ΛCDM χ² = 1027.27 vs D2 reference
  1026.86 (frozen tolerance ±2).
- **ΛCDM scout COMPLETE** (`results/scout_lcdm.json`): MAP
  ω_b = 0.02236, ω_cdm = 0.11998, H0 = 67.85, ln10¹⁰A_s = 3.04605,
  n_s = 0.96486, τ = 0.05588; logL_MAP = −500.865 (χ² = 1001.73, an
  improvement of 25.5 over the fiducial point). Hessian sigmas
  (1.48×10⁻⁴, 1.30×10⁻³, 0.58, 0.0145, 0.0042, 0.0074) match the
  published Planck 2018 errors parameter by parameter — the scout
  covariance is the Planck covariance, as it should be. No eigenvalue
  clipping needed for ΛCDM.
- **FW-M fork extension: BOTH GATES PASS** (`results/fwm_gates.json`).
  Gate (i) ε→0 spectra recovery: relative RMS 1.03×10⁻⁴ (max
  3.3×10⁻⁴) vs ΛCDM, ℓ = 10–2000. Gate (ii) fiducial σ₈ = 0.8229 vs
  the D2 integrator's FW-M 0.8192 (+0.45%, inside the ~1% shape
  systematic). One segfault was caught and fixed at these gates
  before any FW-M number existed (PPF θ_fld indexing; the term now
  uses D2's own scored form, θ_ψ = 0 — see apply_patch_m.py).
- **Machinery:** theory routes (all 5 models, ℓ ≤ 2508, units
  conversion at load), focused generation (30,000-point pool per
  model from the 5σ ellipsoid ∩ prior box; tranches are prefixes of
  one design; per-point disk saves), emulator training with the
  frozen gate (validation ΔlogL RMS ≤ 0.1, max ≤ 0.5; three regressor
  candidates compete), Stage C sampler that refuses to run without a
  passed-gate artefact, full-plik MAP cross-check script, master
  chain `code/run_chain.sh` (scout → generation with tranche
  escalation 4k/8k/14k/22k/30k → Stage C base + halved/doubled
  prior sensitivity → plik cross-check, per model; fully resumable).

## Running

Master chain launched ~18:48 CST. Currently: ΛCDM focused generation,
tranche 1 (4,000 train + 256 validation points). At the pilot's
measured 3.41 s/point the full five-model programme remains
consistent with the ~140 CPU-hour projection; the >200 CPU-hour stop
rule is in force and will be re-evaluated at each tranche gate with
measured numbers (first re-evaluation: the ΛCDM gate result).

## Next deliverable

**Stage B handoff** the moment the ΛCDM emulator gate lands: measured
validation accuracy (RMS/max, winning regressor, N) + per-model
projected cost from measured per-point times (FW-E/FW-M/MF-1 per-point
costs are measured by their generation tranches, replacing the
pilot's unmeasured status).
