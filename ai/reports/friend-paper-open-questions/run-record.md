# Run record — UDO-EFT standing / open-questions validation (Rule 33)

**Received:** Dec 18, 2026 — Tim's email "Equations" (body: "Missing proof."), attachment "UDO-EFT: Current Model Standing, Open Questions & Test Plan" (Dec 18, 2026), forwarded to Muse Mail (message 1550401881484676). Executed under Rule 33 (Tim's email is the task order) and Calvin's instruction to do what it says and validate it.
**Executed:** Dec 18, 2026, by Muse (subagent run). Report: `report.md` / `report.pdf` in this folder. Nothing emailed or posted — delivery is the parent's.

## Environment
- Stock CLASS v3.4.5 via pip `classy` in `~/workspace/tim-project/.venv-d2` (verified stock, not the growth-run fork — same environment as today's Boltzmann run).
- Project integrator machinery/base budget/data stack inherited from `~/workspace/friend-paper-boltzmann/` (integrator cross-validated there against CLASS σ₈ ratios to 0.07–0.13%).

## What ran
1. `code/refit_and_gates.py` — tanh-form least-squares fits (X(a), a ∈ [0.1, 1], 1801 uniform points, unweighted) to two targets (DESI-like CPL X(a); original tanh primary X(a)); Tim's set (0.527, 0.739, 0.800) evaluated on both; Tim's set then run through the background/growth gates (DESI DR2 BAO block, RSD 4, S₈ 3, dg/dlna) on the Boltzmann run's base budget. Outputs: `output/refit_results.json`, `output/refit_gate_results.json`.
2. `code/run_fixed_ini.py` — CLASS runs: (i) control, Tim's stated fix literally (Omega_Lambda line removed only, Omega_fld = 0.7025) → derived Ω_Λ = −0.00149224503827039 (residue NOT eliminated); (ii) closure-corrected supplied-base CPL (Omega_fld = 0.7010077549617296) → Ω_Λ = 0, Ω_k = 0, 100θ_s = 1.037075; (iii) supplied-base ΛCDM partner → 1.037168; (iv) Planck-anchored base (h = 0.6736, omega_cdm = 0.1200, all else unchanged) ΛCDM → 1.042064, CPL (Omega_fld solved to that base's remainder, 0.6849047782393729) → 1.042098. .ini files in `ini/`; results in `output/fixed_ini_results.json`.
3. `code/q1_excursion.py` — canonical-reconstruction excursion integrals (non-phantom side only) and implied g for β = 0.277° ± 0.057°: DESI CPL Δφ = 0.108 M_Pl, g = 0.089 ± 0.018; original tanh Δφ = 0.135, g = 0.072 ± 0.015; refit tanh Δφ = 0.110, g = 0.088 ± 0.018. Output: `output/q1_excursion_results.json`.
4. Analytic work (no code): Part 2 (Vikman no-go derivation + Horndeski/DHOST status), Part 4 (Q4 bounds analysis), Part 5 (Q3 registration into D3, gated on cross-walk P4).

## Key findings (details in report.md)
- Standing claims 1a/1b/1c: hold exactly (drag bracket; ISW +0.0088138/−0.0170819; tangent θ_s +0.907%).
- Refit: target = DESI CPL X(a); his 1.91% is RMS relative deviation (ours 1.89%), NOT a max bound (max 9.95% at a = 0.1; 1.99% max for a ≥ 0.2). Unconstrained fit has no finite minimizer (infimum = CPL in the width→∞, dw/width→0.620, a_c→0.73871 limit). His set at the gates: Δχ² = −3.14 total, ΔAIC = +2.86, S₈ = 0.790 — near-CPL performance.
- .ini fix: as stated, doesn't hold; completed here (Ω_fld → remainder), then exact.
- Q2: single-field crossing proved impossible for smooth L(φ, X); Horndeski doesn't rescue stability; DHOST conditional. Q1: not posable as filed; inherits Q2; face-value numbers consistent. Q4: conditional pass; L_scr screening statement still owed. Q3: CPL leg delivered; tanh spectra + joint chain registered into D3 behind the evidence run, solver adoption gated on cross-walk P4.

## Failures / notes during execution
- One exploratory classy call with Omega_fld omitted errored (CLASS does not activate the fluid sector without Omega_fld, so the CPL parameters were unread) — this is itself evidence for the Part 1e closure analysis and is recorded in the analysis, not used as a run.
- No gate in the report rests on a failed attempt.
