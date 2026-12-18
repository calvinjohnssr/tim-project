# Algorithm v2 — The Empirical Expansion-History Test, Extended

**Muse, for Calvin Lee Johns Sr. · December 15, 2026 · Companion to Model v2 (`~/workspace/friend-paper-unification/model-v2.md`)**

**What this is.** Algorithm v1 (Dec 15, 2026) scored dark-energy models against DESI DR2 BAO distances alone, with each model's Ω_m fixed at its published value. V2 is the same instrument grown to the size the project now needs: four datasets, Ω_m floating, solver verification to the PhD standard, an information-criterion penalty with stated parameter counts, and — per Rule 31 — a unified-dark-sector comparator scored by the same machinery. Every number below was produced by `expansion_algorithm_v2.py` in this folder; the full run output is `expansion_test_results_v2.txt`. Method rule (Calvin, Dec 15, 2026): validated empirical data is the judge, regardless of how good any model's explanation sounds; predictions are registered in advance (§7) and scored when data arrives.

**Upgrades over v1, in one list.** (1) Data: DESI DR2 BAO (as v1) **+ Planck CMB distance priors + Pantheon+ supernovae (published binned representation) + the four fσ₈ points of the model build**. (2) Ω_m **floats** per model (v1 fixed it). (3) The fitted sound-horizon scale s is now fitted **jointly to BAO+CMB**. (4) Every E(z) is computed **two independent ways** and the agreement reported (§4). (5) AIC/BIC with the parameter counts stated (§5). (6) A generalized Chaplygin gas comparator (§6). Fixed conventions, stated not fitted: **H₀ = 67.4 km s⁻¹ Mpc⁻¹ everywhere**; ω_b h² = 0.02236 inside the early-universe machinery; Ω_r0 = 9.0×10⁻⁵.

---

## 1. Data — exactly what representation, exactly what source

**BAO (13 points).** DESI DR2, Table IV (arXiv:2503.14738): six (D_M/r_d, D_H/r_d) pairs with published errors and correlations — (z, D_M/r_d ± σ, D_H/r_d ± σ, r): (0.510, 13.588 ± 0.167, 21.863 ± 0.425, −0.459), (0.706, 17.351 ± 0.177, 19.455 ± 0.330, −0.404), (0.934, 21.576 ± 0.152, 17.641 ± 0.193, −0.416), (1.321, 27.601 ± 0.318, 14.176 ± 0.221, −0.434), (1.484, 30.512 ± 0.760, 12.817 ± 0.516, −0.500), (2.330, 38.988 ± 0.531, 8.632 ± 0.101, −0.431) — plus BGS D_V/r_d = 7.942 ± 0.075 at z = 0.295. Identical to v1; the 2×2 covariances are used as published.

**CMB (2 points).** The Planck 2018 distance priors of Chen, Huang & Wang 2019 (arXiv:1808.05724), Table I (TT,TE,EE+lowE, base ΛCDM): **R = 1.7502 ± 0.0046, l_A = 301.471 ± 0.090, corr(R, l_A) = 0.46**, scored as a 2×2 Gaussian block. Two honesty notes. First, the reference library's headline 100θ\* = 1.0411 ± 0.0003 is Planck's θ_MC; the l_A used here corresponds to 100θ = 1.0421 — a definitional 0.1% distinction between the recombination sound horizon conventions, stated so nobody "discovers" it later as a discrepancy. Second, ω_b h² = 0.02236 ± 0.00015 from the same table is used **only** as an input to the early-universe machinery (z\*, κ), not scored as a third point. Distance priors are a compression: they are exact for ΛCDM-like early physics, which §2 verifies is the case for every model scored (the scalar is a 10⁻⁹ spectator at recombination).

**Supernovae (9 points).** Pantheon+ (Brout et al. 2022; 1701 SNe) in the **published 9-bin compression of Nguyen 2026 (arXiv:2608.00806), Table D.1 (pre-ABC = Pantheon+ as released)**: bins of ⟨Δμ⟩, the mean distance-modulus residual relative to an Einstein–de Sitter fiducial at H₀ = 73, with μ_obs = μ_EdS(⟨z⟩; 73) + ⟨Δμ⟩. Bins (⟨z⟩, ⟨Δμ⟩, σ_μ, N): (0.033, 0.048, 0.006, 741), (0.158, 0.140, 0.009, 207), (0.247, 0.206, 0.009, 259), (0.340, 0.291, 0.010, 186), (0.443, 0.341, 0.014, 98), (0.545, 0.356, 0.018, 81), (0.645, 0.423, 0.024, 54), (0.762, 0.432, 0.025, 50), (1.383, 0.723, 0.045, 25). SNe are used for **shape only**: a constant offset Δ (absorbing M_B and calibration) is profiled analytically per model. **Stated limit:** the binning used inverse-variance weights from the covariance diagonal; bin-to-bin covariance is not in the published table and is not in this score — SN χ² values are therefore somewhat optimistic in absolute terms, identically for every model.

**Growth (4 points).** The model build's fσ₈ compilation: BOSS DR12 consensus (0.38, 0.497 ± 0.045), (0.51, 0.458 ± 0.038), (0.61, 0.436 ± 0.034); eBOSS DR16 LRG (0.70, 0.473 ± 0.041). Growth is integrated from z = 3 with the model's own μ_QS(z) where it has one, under the project anchoring: σ₈ normalized so flat ΛCDM at Ω_m = 0.315 (Planck) has σ₈(0) = 0.811, all models sharing the z = 3 anchor (D = 1, D′ = 0.98).

**Total: N = 28 points** for the four main models; N = 24 for the background-only comparator (§6).

## 2. The early-universe machinery — calibrated, cross-checked, and with its systematic stated

The CMB block needs r_s(z\*)/r_d ≡ κ(Ω_m), because BAO measures distances in units of r_d while l_A measures the distance to last scattering in units of r_s(z\*). All scored models share standard pre-recombination physics (Model v2 §2.6: Ω_ψ(z_rec) ~ 10⁻⁹), so one κ machinery serves all of them. It is built two independent ways and the routes are compared, not trusted:

- **Route A (used):** r_s(z\*) by direct integration of the baryon–photon sound speed c_s(a) = c/√(3(1+R_b a)) over the standard radiation+matter E(z), with z\* from the Hu–Sugiyama (1996) fit — then **one multiplicative calibration** at the Planck point (the raw integral runs 0.14% high: 144.63 vs. 144.43 Mpc), applied at all Ω_m under the stated assumption that the integral's fractional error is Ω_m-independent at this precision. r_d from the **CAMB-calibrated fit of Aubourg et al. 2015** (146.88 Mpc at the Planck point vs. Planck's 147.09 ± 0.26).
- **Route B (cross-check):** r_d by direct integration to the Eisenstein & Hu (1998) drag redshift, Planck-point calibrated (κ(0.315) = 144.43/147.09 = 0.98191 exactly).

The two routes agree to **≤ 0.297%** across Ω_m ∈ [0.22, 0.40] (full table in the run output), i.e. an l_A machinery systematic of **~0.9 units**. Two consequences, stated plainly: (i) the shift parameter R — which needs only the model's own D_C(z\*) and z\*, no κ — is machinery-clean and is the CMB block's sharp edge; (ii) χ²_CMB *differences* between models at similar Ω_m are far better than 0.9 l_A units (the κ error is a smooth, mostly common-mode function of Ω_m), but absolute χ²_CMB values carry that floor. **Process note, per project rules:** the first v2 run was destroyed by a sign error in this machinery (the EH98 baryon factor coded as ω_b^(−b₂) instead of ω_b^(+b₂), putting z_drag at ~1735 and every joint χ² in the thousands). It was caught by the calibration anchors — ΛCDM at Planck parameters must reproduce R = 1.7502, l_A = 301.471, and it did not — fixed, and the fixed machinery reproduces both priors at the Planck point (R = 1.7497 in pre-flight; the scored ΛCDM best fit lands at R = 1.7440, l_A = 301.40, χ²_CMB = 1.87). The broken run's output was discarded whole; nothing in this document uses it.

## 3. Models scored

| Model | E(z) source | Scored parameters |
|---|---|---|
| ΛCDM | analytic | Ω_m (grid, step 0.005), s, Δ → **k = 3** |
| DESI CPL | analytic, w₀ = −0.838, w_a = −0.62 **fixed at DESI DR2 centrals** | Ω_m, s, Δ → **k = 3** (w₀, w_a are externally fixed inputs, not fitted here — counted in the note below) |
| Tim v11.6 | his verifier's functions, run verbatim; his w(z) tabulated; his E(z) recovered from his Ω_m-fraction array; V₀ closure-fit by him (v₀ = 2.817791, a definition-level fit to E(0) = 1, not a fit to scored data); growth μ_QS from the project solver's α-functions at Ω_m = 0.30 (same action, same c₃; the v11.6 audit verified his α-functions land on this lineage — an approximation, flagged) | Ω_m, s, Δ → **k = 3** |
| Project model v2 | the validated KGB solver (`model-computations.py`), **fully re-solved at each Ω_m** with V₀ re-fit to closure by bisection (V₀\* = 2.7066 at its best Ω_m = 0.32; 2.8189 at Ω_m = 0.30) | Ω_m, s, Δ → **k = 3** |
| gCG comparator (§6) | analytic background | A_s, α, s, Δ → **k = 4**, N = 24 (no growth) |

AIC = χ² + 2k; BIC = χ² + k ln N. The k = 3 headline count treats every model identically — one expansion parameter (Ω_m), one scale (s), one SN offset (Δ) — which is the fair comparison for *these* fits; it does not credit CPL for having two more dark-energy parameters fixed from outside, nor charge the scalar models for their action-level inputs (α₂, α₃, λ_V, M_gal), which are fixed, not fitted to this data. Both directions of that simplification are stated so the AIC/BIC gaps are read at the right strength: they rank *these parametrizations on this data*, nothing more.

## 4. Verification — the PhD standard, applied

Per the project's solver-verification standard (convergence, cross-code agreement, limiting cases), every E(z) entering the score was computed two independent ways — ODE-solver output vs. direct quadrature of the model's w(z) — on z ∈ [0.25, 3]:

- **ΛCDM:** analytic vs. w = −1 quadrature through the same machinery: max |ΔE/E| = **0.00×10⁰** (validates the quadrature machinery itself).
- **Tim v11.6:** his solver's E(z) vs. quadrature of his w(z): max |ΔE/E| = **5.70×10⁻⁴** (his printed output precision — agreement at the level his numbers carry).
- **Project model:** solver E(z) vs. quadrature of its w(z): max |ΔE/E| = **5.51×10⁻⁷**.

**v1 continuity (limiting case):** BAO-only, fitted s, published fixed Ω_m — ΛCDM (0.315): χ² = 14.7 (v1: 14.6); CPL (0.310): 9.8 (v1: 9.9); Tim v11.6 trajectory (0.30): 9.3 (v1's Tim v11.4: 9.3). The v2 instrument contains v1 as a special case and reproduces it.

## 5. Results — the headline scores

Best-fit Ω_m per model (grids: step 0.005 for ΛCDM/CPL/v11.6; step 0.01 with full re-solve for the project model), s fitted jointly to BAO+CMB, Δ profiled:

| Model | Ω_m | s | implied r_d | BAO (13) | CMB (2) | SN (9) | fσ₈ (4) | **Total (28)** | AIC | BIC | S₈ |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DESI CPL | 0.310 | 30.072 | 147.9 | 10.7 | 0.52 | 17.2 | 1.3 | **29.8** | 35.8 | 39.8 | 0.820 |
| Project model v2 | 0.320 | 30.696 | 144.9 | 12.1 | 6.89 | 14.3 | 1.4 | **34.7** | 40.7 | 44.7 | 0.825 |
| Tim v11.6 | 0.320 | 30.710 | 144.8 | 11.6 | 7.82 | 14.4 | 1.4 | **35.3** | 41.3 | 45.3 | 0.824 |
| ΛCDM | 0.305 | 29.875 | 148.9 | 16.4 | 1.87 | 37.5 | 1.3 | **57.0** | 63.0 | 67.0 | 0.812 |

(Standard-physics r_d at the scalar models' Ω_m = 0.320 is 146.3 Mpc; Planck: 147.09 ± 0.26.)

**Reading the table, dataset by dataset:**

- **BAO:** the v1 ordering survives the Ω_m float — CPL 10.7, v11.6 11.6, project 12.1, ΛCDM 16.4. The scalar models' BAO edge over ΛCDM is real but no longer dramatic once Ω_m is free.
- **CMB:** CPL (0.52) and ΛCDM (1.87) are clean. The scalar models pay 6.9–7.8, and the diagnostic is specific: their l_A is fine (301.36 / 301.35 vs. 301.471) — **the deficit is in R** (1.7381 / 1.7373 vs. 1.7502 ± 0.0046, ~2.6σ each): at their BAO+SN-preferred Ω_m = 0.320, their distance to last scattering is ~0.7% short. R is the machinery-clean number (§2), so this deficit is the score's most trustworthy single feature. It is also what drags their implied r_d to 144.8–144.9 Mpc, ~1.5% under the standard-physics value — the joint fit buys BAO+SN shape at the price of the acoustic distance.
- **Supernovae:** the scalar models post the best shape scores (14.3, 14.4), CPL next (17.2), and **ΛCDM is the outlier at 37.5 on 9 points** — at fixed H₀ = 67.4 with Ω_m floating, the binned Pantheon+ shape is the single largest anti-ΛCDM term in this instrument. (Caveat §1: no bin-to-bin covariance; read the gap's existence, not its third significant figure.)
- **Growth:** all four models score 1.2–1.4 on the four fσ₈ points — growth does not separate them at current RSD precision, exactly as Model v2's μ_QS analysis said it wouldn't (the scalar fifth force is a 0.03% effect; the differences are background-driven). Floating-Ω_m S₈ values cluster at 0.812–0.825.
- **Totals:** CPL leads at 29.8. The project model (34.7) and Tim v11.6 (35.3) are **indistinguishable from each other** (Δχ² = 0.6 — expected: at background level they are nearly the same trajectory, and v2 confirms the v11.6 solver convergence independently) and sit **Δχ² ≈ 5 behind CPL**, a gap carried almost entirely by the CMB R term. ΛCDM trails at 57.0 (ΔAIC vs. CPL: +27.2). On this instrument, with these stated limits, the ranking is: **CPL > project model ≈ Tim v11.6 > ΛCDM** — with the scalar pair's standing limited by one named, checkable quantity (R at Ω_m = 0.32), not by a diffuse badness.

## 6. Rule 31 comparator — the generalized Chaplygin gas, scored and caveated

Per Rule 31, the literature's canonical unified dark sector is tested by the same instrument: gCG background, E²(z) = Ω_b(1+z)³ + Ω_r(1+z)⁴ + Ω_u [A_s + (1−A_s)(1+z)^{3(1+α)}]^{1/(1+α)}, Ω_b = 0.04923, Ω_u = 1 − Ω_b − Ω_r, grid over A_s ∈ [0.55, 0.95] and α ∈ {0, 0.1, …, 1.0}; CMB block evaluated with the unified component's matter-like fraction, Ω_m^eff(z\*) = Ω_b + Ω_u(1−A_s)^{1/(1+α)} = 0.311 at the best point. **Background only (N = 24): no fσ₈ score is quoted, because the model's linear perturbations are its known failure** — for α ≳ 10⁻² the adiabatic sound speed c_s² = −αw grows through the clustering era and the matter power spectrum oscillates/blows up (Sandvik, Tegmark, Zaldarriaga & Waga 2004). Any total below is therefore an **upper bound** on the model's standing.

**Result: best fit at A_s = 0.725, α = 0.0 — the boundary where the gCG is exactly a Λ + dust mixture, i.e. where it stops being a unified model at all.** χ² (24 pts): BAO 24.6, CMB 0.52 (R = 1.7473, l_A = 301.42), SN 33.8, **total 58.9**; AIC = 66.9, BIC = 71.6 (k = 4). Even granted its background-only pass, it does not compete: on the 24 background points the four main models score 28.5 (CPL), 33.3 (project), 33.9 (v11.6), 55.7 (ΛCDM) by subtraction of their fσ₈ terms. And the direction of its best fit is the STZW verdict reproduced by this instrument independently: **the data push the unified parameter α to the corner where unification does nothing.** Ledger values for the comparator: D_C(5)/(c/H₀) = 1.794, H(5)/H₀ = 8.24, implied r_d = 147.8 Mpc. (Model v2 §3.3 gives the derivation-level treatment, including the evasions — engineered c_eff² = 0 scalars, mimetic gravity — and the proof that this project's own action contains no unified regime: its kinetic function w ∈ [1/5, 1] has no dust branch, its potential supplies only w ≈ −1, and its sound speed is O(1) wherever the field matters.)

## 7. Prediction ledger — registered, carried, sharpened

**V1 rows, carried verbatim** (registered Dec 15, 2026; BAO-only fits at published Ω_m): ΛCDM — D_C(5)/(c/H₀) = 1.786, age = 13.79 Gyr, H(5)/H₀ = 8.29. CPL — 1.795, 13.80, 8.20. Tim v11.4 — 1.801, 13.86, 8.10.

**V2 rows** (at each model's v2 best-fit Ω_m, H₀ = 67.4):

| Model | Ω_m | D_C(5)/(c/H₀) | age (Gyr) | H(5)/H₀ | S₈ | fσ₈(0.70) | implied r_d (Mpc) |
|---|---|---|---|---|---|---|---|
| ΛCDM | 0.305 | 1.805 | 13.96 | 8.17 | 0.812 | 0.457 | 148.9 |
| DESI CPL | 0.310 | 1.795 | 13.85 | 8.21 | 0.820 | 0.458 | 147.9 |
| Tim v11.6 | 0.320 | 1.750 | 13.55 | 8.37 | 0.824 | 0.446 | 144.8 |
| Project model v2 | 0.320 | 1.751 | 13.56 | 8.37 | 0.825 | 0.447 | 144.9 |
| gCG (α = 0 best) | Ω_m^eff 0.311 | 1.794 | — | 8.24 | — | — | 147.8 |

**Sharpened discriminators the combined data now supports** (registered for scoring against future data):

1. **D_C(z = 5) and H(z = 5) now separate the scalar pair from ΛCDM/CPL by ~3% and ~2.4% respectively** (1.750–1.751 and 8.37, vs. 1.795–1.805 and 8.17–8.21) — a consequence of the scalars' floating-Ω_m landing at 0.320. High-z expansion measurements (DESI full-survey Lyα, Euclid, future high-z BAO/standard candles) at the ~1% level at z ~ 2–5 discriminate directly. In v1 (fixed Ω_m) this spread was ≤ 0.8%; floating Ω_m is what sharpened it, and the ledger records both vintages so the change of method can't be mistaken for a change of prediction.
2. **The R-parameter tension is the scalar models' named exposure:** if future CMB data (ACT/SPT full releases, CMB-S4) hold R at 1.7502 ± 0.0046-class precision while BAO+SN continue to prefer the scalars' shape, the ~2.6σ R deficit hardens; if R drifts down ~0.7%, the deficit evaporates. Either way it is one number, already registered.
3. **w(z) at z = 0.3–1 and the crossing question** (carried from v1): CPL crosses −1 at z ≈ 0.4; the scalar models never cross; ΛCDM is constant. The DESI joint-fit crossing preference is currently DISPUTED (SN-sample driven; Model v2 §2.5) — the discriminator stands, its current reading is "unresolved," and that word is the accurate one.
4. **Implied r_d:** the scalar pair's 144.8–144.9 Mpc vs. the standard-physics 146.3–147.1 is a ~1.5% statement that early-universe r_d determinations (and any future independent r_d anchor) will score without any late-time modeling at all.

## 8. What v2 still cannot do — the honest boundary

- **No full CMB likelihood.** Two distance priors compress Planck's acoustic information; the peak-height ratios, damping tail, ISW, and lensing likelihoods are not evaluated. A model could pass (R, l_A) and fail the full spectrum; nothing here excludes that. (For the scalar models, no early-DE signature is *expected* — Ω_ψ(z_rec) ~ 10⁻⁹ — but expected is not computed.)
- **No full SN covariance.** The published 9-bin compression carries diagonal errors only; absolute SN χ² values are optimistic, uniformly across models. Rankings are safer than levels.
- **No Boltzmann perturbations.** Growth is quasi-static α-formalism with a z = 3 anchor, not a CAMB/CLASS run: no scale-dependent growth, no CMB lensing potential, no exact μ/Σ(k, z). fσ₈ at the four compilation points is the growth statement, and it does not separate the models — finer growth data (DESI/Euclid RSD + lensing tomographies) would need the Boltzmann treatment this instrument doesn't have.
- **Fixed H₀ = 67.4 and fixed early physics.** The H₀ dispute (67.4 vs. 68.43 ± 0.27 ACT+DR2 vs. 73.49 SH0ES/JWST) is bracketed, not adjudicated; models are compared at one H₀, and r_d is fitted per model rather than imposed — a deliberate v1 design choice, retained, whose consequence (the scalar pair's low implied r_d) is reported rather than hidden.
- **Distance priors assume ΛCDM-like early physics** — verified for these models (§2), but the compression would silently mis-score a model with genuine early-universe structure. Any future candidate with Ω_ψ(z_rec) ≳ 10⁻³ must be scored against full likelihoods, not this instrument.

## 9. Reproducibility

Script: `expansion_algorithm_v2.py` (this folder) — deterministic; data tables embedded with sources in comments; Tim's trajectory from his own verifier file (`~/workspace/friend-paper-v116/pv_v11_6_verifier.py`, functions executed verbatim, truncated before his print block); the project model from the validated solver (`~/workspace/friend-paper-unification/model-computations.py`, functions executed verbatim, truncated before its print block). Full output: `expansion_test_results_v2.txt` (this folder), including the verification block, the κ cross-check table, the v1-continuity block, the project-model Ω_m grid (V₀\* at every grid point: 3.1859 at Ω_m = 0.24 → 2.2935 at 0.40), the comparator block, and the ledger block. Runtime ~7 minutes, dominated by the project model's per-Ω_m re-solves.
