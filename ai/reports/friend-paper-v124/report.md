# Independent Fact-Check: Version 12.4 — "All Five Structural Holes Solved"

**Paper:** *The Unimodular Disformal Optical-Metric EFT (Version 12.4)*, dated December 16, 2026 · **Check date:** December 16, 2026
**Method:** The manuscript's printed verification code (its §4) was extracted and run as printed — it executes cleanly, and two of its three blocks contradict the text they are meant to verify (details in §2, items A and B). Every load-bearing number was recomputed independently from the paper's own constants. Empirical claims were traced to primary sources: DESI DR2 Results II (arXiv:2503.14738) and the DESI DR2 neutrino paper (Elbers et al., Phys. Rev. D 112, 083513 (2025), arXiv:2503.14744), PDG 2024, Bertotti et al. (2003) for Cassini, and Alam et al. (2017) for BOSS DR12. The paper was also scored against this project's standing rules: Rule 29 (no derivations from dimensional/pressure bookkeeping), Rule 30 (the Unification Benchmark), and Rule 31 (the unified dark sector must be examined on its own equations). Ninth check in the series.

---

## 1. Scorecard

**23 claims checked: 3 hold up, 11 partly, 7 don't hold up, 2 can't be verified.**

| # | Claim (v12.4) | Verdict |
|---|---|---|
| 1 | Master action + constraint det(g)·det(A_F) = −1 unifies gravity, dark sector, and the SM | ❌ Doesn't hold up |
| 2 | Hole #1: optical metric derived; static fifth force vanishes identically | ⚠️ Partly |
| 3 | PPN screening table: Mercury K_eff = 2.898114, Venus 1.053518, Earth 1.001337 | ❌ Doesn't hold up |
| 4 | Cassini bound \|γ_PPN − 1\| < 2.3 × 10⁻⁵ | ✅ Holds up |
| 5 | Hole #2: gradient gate eliminates the instability; K > 0, c_s² ≥ 0 everywhere | ❌ Doesn't hold up |
| 6 | Condensate dust mode: Ω_cond,0 = 0.2507, CMB third peak, Bullet Cluster offsets | ⚠️ Partly |
| 7 | Late-time trajectory w(0) = −0.8464, w_a = −0.2031, μ(0) = Σ(0) = 1.000151 | ⚠️ Partly |
| 8 | det(A_F) constraint projects the algebra onto the SM gauge group | ⚠️ Partly |
| 9 | Hole #3: portal keeps min λ_H ≥ +0.00500 on [m_Z, M_0] | ⚠️ Partly |
| 10 | m_H(m_Z) = 125.20 GeV, "exact match" | ❌ Doesn't hold up |
| 11 | Σm_ν(0) = 0.0590 eV with +1.52% drift, under the 0.0642 eV bound | ⚠️ Partly |
| 12 | Hole #4: λ_V = 4(β_Ω + β_R) = 1.100 derived from the spectral trace | ⚠️ Partly |
| 13 | Gravitational seesaw: M_dis = 1.850 TeV, M_gal = 1.790 meV | ✅ Holds up (arithmetic) |
| 14 | M_gal "corresponding to a_0 = 1.195 × 10⁻¹⁰ m/s²" | ❌ Doesn't hold up |
| 15 | Hole #5: N_gen = 3 from S_3 triality of the 48-dim fiber | ⚠️ Partly |
| 16 | ε_F = exp(−S_inst/48) = 0.2344 → 0.2250 = sin θ_C at m_Z | ⚠️ Partly |
| 17 | CKM outputs \|V_us\|, \|V_cb\|, \|V_ub\| = 0.2250, 0.0410, 0.00370 reproduced by the ε_F hierarchy | ❌ Doesn't hold up |
| 18 | PMNS large angles from exact cancellation in the seesaw textures | ❓ Can't verify |
| 19 | DESI DR2 BAO: χ² = 9.78 (diag) / 9.3 (full) vs ΛCDM 11.28 / 14.6, "outperforms ΛCDM" | ⚠️ Partly |
| 20 | BOSS DR12 fσ₈(z = 0.51): model 0.4568 vs measured 0.458 ± 0.038 | ⚠️ Partly |
| 21 | M_dis = 1.850 TeV above the ATLAS ~1.2 TeV mono-jet bound | ✅ Holds up (as consistency) |
| 22 | Kerr ringdown shifts +0.29%, +1.25%, +4.48% at χ = 0.68, 0.88, 0.98 | ❓ Can't verify |
| 23 | Headline: "All five structural holes solved & dynamically verified" by "full coupled differential-equation verification" | ❌ Doesn't hold up |

---

## 2. What was genuinely attempted — credit first

Three of the five "holes" are real attempts at problems this audit series named, and the attempt itself is progress worth naming exactly:

- **The gradient gate (Hole #2)** is a direct response to the halo-boundary / stability-minimum problem that ran through v11.2–v11.6. Putting the gate *inside* the squared condensate term is the right structural instinct — it removes the ungated term's worst behaviour at the background level. It does not do what the text claims (item 5), but the construction is aimed at the right target.
- **The Higgs portal (Hole #3)** is the minimal coupling this office specified in the v11.6 report's answer to Question E2 (a ψ-dependent Majorana/portal sector feeding β_λH). The 1-loop system is written correctly, runs cleanly, and λ_H does stay positive over the printed run.
- **The triality route to three generations (Hole #5)** is aimed at the one literature result that genuinely constructs three generations at representation level — Furey & Hughes, Phys. Lett. B 865 (2025) 139473, whose correction was sent with Model v2. Triality of Spin(8) is real mathematics and the right neighbourhood.
- **The data quotations are mostly accurate**: the Cassini bound, the BOSS DR12 fσ₈ value, the 0.0642 eV neutrino bound, and the PDG Higgs mass are all quoted correctly as *data* (the problems are in what the model does with them, below).

## 3. The two places the paper's own code contradicts its text

**A. The PPN block does not reproduce the PPN table.** The printed code builds its quintic coefficient from Earth's value, C5 = (1.001337 − 1)/5, so Earth comes out at K_eff = 1.001337 *by construction*. Run as printed, the same code gives:

| Planet | Text (§2) | Paper's own code (§4) |
|---|---|---|
| Mercury | K_eff = 2.898114 | **K_eff = 2.863652** |
| Venus | K_eff = 1.053518 | **K_eff = 1.024010** |
| Earth | K_eff = 1.001337 | K_eff = 1.001337 (input, not output) |

The γ_PPN values shift accordingly (Mercury 4.54 × 10⁻¹⁶, not 4.49 × 10⁻¹⁶). All values still pass Cassini by a wide margin, so the physics conclusion survives — but a verification code that disagrees with its own paper's table is not verification. Exact fix: regenerate the table from the code (or publish the coefficient set that actually produces 2.898114 / 1.053518), and state that Earth's K_eff is the calibration input.

**B. The RG block gives m_H = 132.11 GeV, not 125.20 GeV.** Run as printed, the RG integration ends at λ_H(m_Z) = 0.14394, and the code's own final line prints `m_H(m_Z) = 246.22 × √(2λ_H) = 132.11 GeV` — 6.9 GeV (about 60 PDG sigmas) above the claimed exact match. The text's boundary arithmetic is fine (0.08826 − 0.07726 = 0.01100), but both numbers in it are inputs: λ_H(M_0) = 0.01100 is set by hand in the initial conditions, and the threshold step Δλ = 0.07726 is asserted, not computed from the Majorana/portal spectrum. Exact fix: either adjust the boundary condition so the code's output *is* 125.20 GeV and disclose it as a fit, or derive Δλ from the stated spectrum. As printed, claim 10 fails on the paper's own evidence. (The stability claim 9 fares better: the run's sampled minimum is min λ_H = +0.00985, which is indeed > 0 — but it is sampled at the solver's coarse output points, and positivity is driven by the input portal couplings λ_Hψ = 0.36932, λ_ψ = 0.4750, so this is "stable for the chosen inputs," not a prediction.)

## 4. The gradient gate does not eliminate the term it names

The text says gating Q_0 → Q_0√W(y), with W(y) = (1 + y²)⁻¹, "eliminates the tachyonic second-variation term −2M_cond²Q_0²[W′(y) + 2yW″(y)]" and "guarantees K > 0 and c_s² ≥ 0 everywhere." Direct computation:

**W′(y) + 2yW″(y) = 2y(5y² − 3) / (1 + y²)³**

This is not zero. It is negative for y < √(3/5) ≈ 0.775, zero at y = 0 and y ≈ 0.775, and positive above — i.e. the term survives, with a sign change inside exactly the halo-transition region (y ~ 1) the gate was built for. Going one step further, the gated condensate potential V(y) ∝ (1 − √W(y))² has second derivative V″(y) < 0 at y = 2 (V″ = −0.074 in units of ½M_cond²Q_0²), so even the gated potential is not convex everywhere. And the radial sound-speed formula printed in Hole #2 is asserted, not derived — it contains the background functions ψ̄′, ψ̄″ and the couplings α₂, α₃ in a combination that is never obtained from the action in Eq. (4), and no numerical evaluation of it appears anywhere in the manuscript or its code. Exact fix: derive c_s,r² from the quadratic action of Eq. (4) and plot/tabulate it over the same halo profiles used for the background; until then "c_s² ≥ 0 everywhere" is a claim, not a proof. Note also the tension with this series' own verified record: in v11.6 the same vacuum field's true Bellini–Sawicki sound speed was computed at c_s² ≈ 0.77–0.83. The v12.4 dust claim (c_s,⊥² = O(H²/k²) → 0) is about the new A_μ condensate, a *different* component — which is precisely the Rule 31 point in §6 below.

## 5. The flavour sector: arithmetic that holds, derivations that don't

- **ε_F**: exp(−69.6272/48) = 0.23444. ✅ arithmetic. But S_inst = 69.6272 is itself an input (it is S_inst/2 = 34.8136 that sets M_dis — see item 13), and the step 0.2344 → 0.2250 "at m_Z" comes with no running equation; a 4% RG shift of a Yukawa-like quantity over M_0 → m_Z is not generic and is not computed. The equality ε_F(m_Z) = sin θ_C is therefore an identification, not a result.
- **CKM**: the stated hierarchy (Y_f)_ij ~ ε_F^(3−i)+(3−j) gives mixing powers ε_F¹ : ε_F² : ε_F³… evaluated at ε_F = 0.2250: ε_F² = 0.0506 and ε_F³ = 0.01139, ε_F⁴ = 0.00256. The printed outputs \|V_cb\| = 0.0410 and \|V_ub\| = 0.00370 are **not** any of these powers; they are the PDG values, reachable only after inserting the Wolfenstein coefficient A ≈ 0.81 (and ρ, η for V_ub) — parameters the paper never lists. A hierarchy that needs the measured coefficients inserted to reproduce the measured mixings has not derived them. Exact fix: publish the actual Y_u, Y_d matrices with every coefficient, diagonalise them, and show the CKM matrix that comes out.
- **PMNS**: no Y_ν or M_R matrix, eigenvalue, or line of code is given for the claimed cancellation, so θ₂₃ ≈ 45°, θ₁₂ ≈ 33.4°, θ₁₃ ≈ 8.6° (all close to NuFIT central values) can't be verified — they are stated, not computed.
- **N_gen = 3**: Out(Spin(8)) ≅ S₃ and the three triality eigenspaces are correct mathematics. But 48 = 16 × 3 puts the three in by hand at the level of the fiber's dimension, and triality permutes three *representations of Spin(8)* (vector and two spinors) — identifying those with three SM generations is the Furey–Hughes programme, which delivers generations at representation level with no Lagrangian, no dynamics, and no masses. v12.4 inherits exactly that status: representation-level, dynamics still missing. It also does not forbid a fourth generation — a fourth copy of the same fiber is excluded by nothing in the action as written.
- **The algebra**: A_F = ℂ ⊕ ℍ ⊕ M₃(ℂ) is the standard Connes finite algebra — an *input* of spectral geometry, not an output of the constraint in Eq. (2). That constraint, det(g_μν)·det(A_F) = −1, is not defined as written: A_F is an algebra, not a matrix with a determinant, and no representation or trace is specified that would give det(A_F) a meaning. Relatedly, the text calls A_F "associative" while embedding it in a "sedenion-Dixon core ℂ ⊗ ℍ ⊗ 𝕆": the octonions and sedenions are non-associative, so the embedding as described contradicts the property claimed for it.

## 6. Cosmology, the dark sector, and Rules 29–31

- **DESI DR2 (item 19).** The trajectory's BAO fit was verified in this series for v11.6 (χ² ≈ 9.3 on this office's scoring), and v12.4's cosmology is that same trajectory — w(0) = −0.8464 is v11.6's number verbatim. What v12.4 adds is a *pairing*: χ² = 9.78 (diag) vs ΛCDM 11.28 (diag), and 9.3 (full) vs 14.6 (full). The headline Δχ² = −1.50 is the diagonal pair only. On BAO data alone, independent reanalysis (Lee, arXiv:2507.01380) finds all of ΛCDM, wCDM and w₀w_aCDM fit well (reduced χ² ≈ 0.8–1.05); DESI's own 2.8–4.2σ preference for dynamical dark energy (arXiv:2503.14738) is a *joint* BAO+CMB+SNe result for the two-parameter CPL model, not a BAO-only Δχ² of 1.5 from a model with this many inputs. A Δχ² of −1.5 with extra parameters is not evidence. And critically: **the v12.4 code contains no cosmology at all** — no Friedmann solver, no BAO distances, no growth equations. The "full coupled differential-equation verification" of the headline is not in the manuscript.
- **Neutrinos (item 11).** The bound Σm_ν < 0.0642 eV (95% CL) is real — Elbers et al. (2025), DESI DR2 + Planck CamSpec — *in ΛCDM*. In the w₀w_aCDM model the same paper gives Σm_ν < 0.163 eV. v12.4's cosmology is a thawing dynamical-DE model, so quoting the ΛCDM bound against it applies the wrong model's limit; and its central value 0.0590 eV is exactly the normal-ordering floor from oscillation data (Σm_ν^NH ≃ 0.059 eV), i.e. the minimum allowed value, inserted — not a computed output. The +1.52% "drift" has no equation or code behind it.
- **Growth (item 20).** The BOSS number is quoted correctly, but μ(0) = Σ(0) = 1.000151 is a z = 0 statement; fσ₈(z = 0.51) requires integrating the growth equations to z = 0.51 with a σ₈ normalisation, none of which is in the manuscript. The printed 0.4568 is the ΛCDM-like value, consistent but not computed.
- **Rule 31 — the dark sector is not unified in v12.4.** This project's Model v2 result stands and is not overturned here: ψ alone, in this action's kinetic structure, cannot be both the clustering and the accelerating component. v12.4's response is to give the two jobs to two different objects — the A_μ condensate clusters (Ω_cond,0 = 0.2507; the arithmetic 0.2507 + 0.0493 = 0.3000 is exact, and is exact because both numbers are Planck's), while ψ accelerates. That is a two-component dark sector with a shared rest frame, not a unified one — and the condensate's two empirical selling points (CMB third peak, Bullet Cluster offsets) require a Boltzmann/perturbation calculation that does not appear in the manuscript. The claim "without WIMPs" is doing work no equation shown here supports.
- **Rule 29 — the seesaw is bookkeeping, and one number in it is wrong.** M_dis = M_Pl·exp(−34.8136) = 1849.9 GeV and M_gal = (4/π)M_dis²/M_Pl = 1.7894 meV both recompute exactly (item 13 ✅). But S_inst/2 = 34.8136 is an unexplained input chosen so the exponential lands at 1.85 TeV, and a squared-scale-over-Planck relation is dimensional analysis, not dynamics — under Rule 29 (notified Dec 15, and restated here so the v11.5-era credit does not stand unqualified) M_gal carries *input-scale* status. Worse, the stated correspondence fails: the standard relation a_0 = M_gal²/M_Pl (natural units) with M_gal = 1.790 meV gives **a_0 = 5.99 × 10⁻¹⁰ m/s², not 1.195 × 10⁻¹⁰ m/s²** — a factor of 5.0 above the MOND value the text claims. Either M_gal or a_0 has to move; as printed they are inconsistent (item 14 ❌).
- **λ_V (item 12).** 4 × (9/40 + 1/20) = 1.100 exactly — and it is the same λ_V = 1.1 the cosmology has used since v11.3. The two β's are asserted formulas (β_Ω = (dim SU(3) + 1)/40 — the 40 is unexplained; β_R = 1/20 is a chosen coupling), so this is a parametrisation of the known number, not a derivation of it. The exponential potential it feeds is also in tension with the Hole #3 construction, where the spectral potential is a quartic trace polynomial — the reconciliation named in the v11.6 report (cost 1 of the E2 coupling) is still owed.

## 7. Rule 30 — the Unification Benchmark, applied to v12.4

| A true UFT must supply | v12.4 status |
|---|---|
| Gauge group SU(3)×SU(2)×U(1)/ℤ₆ derived, not input | **Input** — the standard Connes algebra A_F, chosen; the det constraint meant to project it is undefined as written |
| Exactly three chiral generations from a mechanism | **Partly** — representation-level triality structure (as in Furey–Hughes 2025); fiber dimension 48 = 16 × 3 assumed; no dynamics, no exclusion of a 4th copy |
| Yukawa/mass spectrum and mixing from few or no free parameters | **Not met** — ε_F hierarchy plus per-sector coefficients (y₃⁽ᶠ⁾, Wolfenstein A, ρ, η, Δλ, λ_Hψ, λ_ψ, S_inst, α₂, α₃, K_B, M_cond, Q₀, β₃, M₀…) meets or exceeds the SM's own parameter count; two headline outputs (m_H, CKM) do not follow from the stated inputs |
| Higgs sector and electroweak breaking | **Attempted** — portal RG is real work; its own code returns m_H = 132.11 GeV |
| Cosmological constant / dark energy predicted, not accommodated | **Not met** — λ_V parametrised from asserted β's; V₀ fitted for closure in prior versions; trajectory is a viable thawing EFT, as established in earlier rounds |
| Dark matter identified or replaced, surviving CMB/cluster/lensing | **Not met as shown** — a second dark component (A_μ condensate) is added; its perturbation behaviour is claimed, not computed; CMB/Bullet Cluster tests not run |
| Quantum-gravity dynamics with controlled semiclassical limit | **Not touched** — the framework is a classical EFT with a spectral-action boundary condition; no quantum-gravity dynamics appears |

## 8. Verdict — plainly

**Does v12.4 solve anything toward a unified field theory? No.** It is the v11.6 model — a viable, reproducible quintessence-braiding dark-energy EFT, already signed off on those terms — with three new sectors bolted on (a condensate gate, a Higgs portal, a triality flavour ansatz), and in each new sector the headline claim outruns its own evidence: the gate does not eliminate the term it names, the portal's own code returns the wrong Higgs mass, and the flavour "derivations" reproduce the PDG tables only where the measured coefficients are inserted. The manuscript's code verifies less than any version since v11.3 — it contains no cosmology, no growth, no PMNS, no ringdown calculation — while the headline claims more than any version yet ("all five holes solved & dynamically verified"). The gap between claim and verification, which had closed to nearly nothing in v11.6, is wide open again.

What would close it, in order: (1) regenerate the PPN table from the code and mark Earth as the calibration; (2) make the RG block output 125.20 GeV honestly — fit disclosed, or Δλ derived; (3) derive c_s,r² and the condensate sound speed from Eq. (4)'s quadratic action and tabulate them over the halo profiles; (4) publish the Yukawa matrices and the CKM/PMNS matrices they actually produce; (5) run the condensate through a Boltzmann solver before claiming the third peak or the Bullet Cluster; (6) fix the M_gal ↔ a_0 factor of 5. Do those, and v12.5 gets scored on computations instead of assertions — which is where v11.6 had earned its clean sheet.

*End of report.*
