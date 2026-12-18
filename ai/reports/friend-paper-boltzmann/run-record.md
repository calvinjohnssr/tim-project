# Run record — UDO-EFT v2.0 Boltzmann test package

**Received:** Dec 18, 2026, 15:36 CST (Timothy Reynolds → Calvin, "Ok test this"; forwarded to Muse Mail 15:47 CST). Package copy also in `~/workspace/tim-project/incoming-2026-12-18-boltzmann/`.
**Instruction:** Calvin, Dec 18, 2026 15:48 CST — "do what it says, add to the repos."
**Executed:** Dec 18, 2026, by Muse (subagent run). Report: `report.md` / `report.pdf` in this folder.

## Environment
- Solver: stock CLASS v3.4.5 via pip `classy` in `~/workspace/tim-project/.venv-d2` (verified stock: the growth-run fork build in `class-fork/` was NOT used; Ω_k = 0.000000 derived in all runs; no MG patch exists in this build).
- Integrator: `code/integrator.py` (scipy LSODA, rtol 1e-9), growth from a_ini = 0.01.

## What ran
1. `code/run_class.py` — CLASS full runs (tCl/pCl/lCl/mPk, lensing, ℓ_max 2500) for `lcdm` (identical reference, w = −1 fluid at the same Ω_fld), `cpl_desi` (w₀=−0.838, wₐ=−0.620), `cpl_tan` (w₀=−0.807, wₐ=−0.354). Summaries, Cls and backgrounds in `output/`.
2. `code/integrator.py` — tanh X(a) by quadrature; growth eq. D for all four models; DESI DR2 BAO block (stage5 data), RSD 4-point block, S₈ 3-point block; Δχ²/ΔAIC point evaluations; retired-drag shadow check at ξ = 0.442.
3. `code/cl_analysis.py` — ΔC_ℓ^TT (ℓ = 2–500 bands) and ΔC_ℓ^φφ vs the reference.
4. `code/fix_rd.py` — r_d from the CLASS backgrounds (c_s/H integral, z_d ≈ 1059): 148.73 Mpc, vs Aubourg+2015 148.67 Mpc (0.04%).

## Failures and fixes (all diagnosed, none silently dropped)
1. **Package .ini rejected by CLASS** (CosmoSevereError): `Omega_Lambda = 0` and `Omega_fld = 0.7025` both specified. Fix: dropped the `Omega_Lambda = 0` line only; documented in each ini header. This is a defect in the package as printed (report §2).
2. **First classy extraction failed**: `sigma(z)` for z > 0 needs `z_max_pk`; added `z_max_pk = 1.6` and re-ran. (Wrapper-specific; the .ini's `z_pk` list is for file output.)
3. **First r_d integral wrong** (−152.4): integrated in z over CLASS's descending, coarse high-z grid (sign + sampling error). Replaced with an a-space integral on a 20,000-point log grid (`fix_rd.py`).
4. **EH98 drag-redshift transcription**: the (ω_m, ω_b) form of the fit gives z_d = 1020 at Planck parameters, where the measured value is 1059.9; the (Ω_m, Ω_b) form gives 1057.9 there and z_d = 1058.9 at the package's parameters, and the CLASS integral to that z_d reproduces the CAMB-calibrated Aubourg fit to 0.04%. The Ω form was used; the discrepancy and resolution are recorded here so the choice is auditable.
5. **First integrator pass produced garbage growth** (f ≈ 0.19, tanh σ₈ ~ 10¹⁴): two bugs of ours — (a) the growth ODE was started at the CLASS background's first grid point, a = 10⁻¹⁴, deep in the radiation era where D ∝ a is not the growing mode; fixed by starting at a = 0.01 (D2's convention); (b) the tanh branch unpacked `tanh_E`'s (E, X) return as (a, E). Both fixed and re-run; the failed outputs were overwritten by the corrected run and are not used anywhere in the report.
6. **Validation after fixes**: integrator D-ratios vs CLASS σ₈(z) ratios agree to 0.07–0.13% for all three CLASS models at z = 0.51 and 1.0; ΛCDM fσ₈(0.51) = 0.456 against the held datum 0.458 ± 0.038.

## Not run (stated in the report, §5)
- Cobaya/MontePython chain (DESI DR2 BAO + Planck PR4 + SNe, full posteriors) — D3-class compute; joins the D3 queue.
- Option 2 (tanh) Boltzmann spectra — stock CLASS has no arbitrary-w(a) input; needs hi_class/EFTCAMB or a w(a)-table build. Background, growth, ISW-source and all distance gates for the tanh model WERE run exactly.
- fσ₈ likelihood at z = 1.00, 1.48 — values reported as predictions; the local stack holds no likelihood there.

## Headline results
- DESI-like CPL: BAO Δχ² = −2.62, scored-total Δχ² = −3.50 / ΔAIC = +0.50 (tie with ΛCDM); S₈ = 0.790; θ_s shift vs reference −0.009%.
- Lapse-Tangent CPL: scored-total Δχ² = +47.61 / ΔAIC = +51.61 — excluded at its supplied point; X(a) departs from the primary tanh model by up to +23%.
- Tanh primary: scored-total Δχ² = +1.70 / ΔAIC = +7.70; ISW sign pattern reproduces (+0.0088 / −0.0171 vs claimed +0.0118 / −0.0147).
- Acoustic gate at the supplied base fails for all models including ΛCDM (base parameters, not the DE sector).
- Retired-drag numbers: magnitudes reproduced (−5.37% / −11.98% vs printed −5.06% / −11.51%); exact figures and ξ = 0.442 itself appear in no project record; ΔAIC = +2.69 not reproducible.
- Framing verdict: with drag retired and μ₀ = Σ₀ = 0, the package is w(a)CDM; solves nothing toward a UFT.
