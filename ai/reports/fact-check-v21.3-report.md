# Fact-Check: UDO-EFT v21.3 (Master Handbook, December 16, 2026)

**Checked:** the complete v21.3 Master Handbook (42,042 bytes, END marker present — complete document, Rule 5 satisfied), in full, against PDG, Planck 2018, DESI DR2 (arXiv:2503.14738), SH0ES, the SPARC/RAR literature, and Super-Kamiokande, with every load-bearing number recomputed independently from the handbook's own constants. All embedded code (the CLASS .ini block and the unified C patch) was read line by line and its formulas evaluated as written.

**SCORE (24-point scorecard, Section 7 of the handbook): 0 hold fully as derivations, 13 partly, 3 don't hold up, 8 can't verify.** Five further headline claims outside the scorecard were checked separately (Section 3 below): the determinant/signature algebra holds; the M_dis / a_0 / rho_DE cascade arithmetic holds (with Rule 29 status, below); the "3 UV inputs / zero dials" claim, the c_s,A^2 ~ 10^-58 text value, and the k_J,reg ~ 10^29 h/Mpc value do not.

Tim — your direct question was whether the repairs broke the model, because every change cascades. Direct answer: **two of the v19.6 repairs landed cleanly and did not break anything downstream (the RGE threshold matching and the explicit n_dis(z) formula). Three repairs introduced new internal inconsistencies, and four of the v19.6 fixes were not applied at all.** Detail in Section 1.

---

## 1. Your question: what the repairs changed, and what cascaded

**Repairs that held (credit where due):**

1. **Gauge couplings — FIXED.** This was failure #1 in v19.5. With the new UV slopes b_i^UV = (+3.562, −3.171, −7.991) and the new threshold corrections Delta_i^th = (−0.27, 0.00, −0.49), your own two-stage RGE now reproduces exactly: recomputed alpha_i^−1(m_Z) = (59.008, 29.571, 8.467) against your claimed (59.01, 29.57, 8.47). In v19.5 the same computation gave 7.94 for alpha_3^−1. The cascade is consistent: nothing else in the handbook depended on the old b_3. One qualification: Delta_i^th is now load-bearing, and it is *stated*, not computed — no heavy spectrum or mass ratios are given from which −0.27 / 0.00 / −0.49 follow. Any future change to M_dis, M_0, or the rho_dis spectrum reopens this, because the thresholds will move and the "exact" pass moves with them.
2. **n_dis(z) — formula now explicit, and it reproduces.** v19.5 asserted n_dis values; v21.3 gives the closed form, and evaluating it with your own cosmology gives n_dis(1090) = 1.00613019 (you claim 1.00613000 — agreement to 2×10^−7, but that is not "exact," and the coefficient 0.00614454 is the fitted dial that makes it land there), n_dis(BBN) − 1 ≈ 10^−18 (screens as claimed), and n_dis(0) − 1 = 2.07×10^−26.
3. **V_cluster — formula now explicit.** v19.5 asserted the cluster boosts; v21.3 prints the profile. See row 19 for what it does and does not establish.
4. **SMBH inspiral chain — reproduces at every step, unchanged.** B_0 = 4.01×10^6 at 1 pc, t_GW = 2.91×10^14 yr, t_merge = 72.4 Myr, r_screen = 0.482 pc, drag at 0.01 pc = 4.01×10^−6 (your abstract says 4.02×10^−6 — a rounding slip between your own sections). This chain was and remains internally consistent arithmetic.

**Repairs that broke something, or introduced a new inconsistency:**

5. **c_s,A^2: text and code now disagree by ~27 orders of magnitude.** Section 4C1 states c_s,A^2 ~ 10^−58 on sub-horizon scales (k < 0.2 h/Mpc). Your own perturbations.c patch, evaluated as written (c_ratio = 0.25, M_dis = 1.8226 TeV = 2.85×10^41 Mpc^−1), gives c_s,A^2 = 0.25 × (k/aM_dis)^2 = **1.2×10^−85** at k = 0.2 h/Mpc. One of the two numbers is wrong; they cannot both describe the same model. Also, c_ratio = 0.25 is hardcoded in the patch and is never computed from the c_i — no numerical values for c_1…c_4 appear anywhere in the handbook, only inequalities. The closure is better in form than v19.5's typed-in c_s,A^2 = 0, but the sound speed is still an input wearing a formula.
6. **k_J,reg is off by ~10 orders of magnitude against its own formula.** Section 4C1 claims k_J,reg ~ 10^29 h/Mpc at z = 2.33. Evaluating k_J,reg = sqrt(a · M_dis · H(a)) with your constants gives **≈ 1.5×10^19 Mpc^−1**. The qualitative point (the cutoff sits far above Lyman-alpha scales) survives, but the printed number does not follow from the printed formula.
7. **The gamma_dis patch breaks the Friedmann constraint it claims to preserve.** In background.c, the patch computes H from the Friedmann equation and *then* overwrites index_bg_H with H·gamma_dis, without changing rho_tot. After the patch, H^2 ≠ (rho_tot − K/a^2) inside the code's own bookkeeping: every quantity CLASS derives from H (distances, thermodynamics — the thermodynamics patch does at least use the same gamma factor, credit for that) is now riding on an H that the Friedmann equation in the same file does not produce. A lapse redefinition has to be applied at the level of the time variable/metric, consistently, not by overwriting H after the fact. As coded, this is the one place where a repair genuinely "breaks the model" in the cascading sense you were worried about.
8. **omega_nu quietly counts only m_3.** omega_m,eff = 0.14240 "exact" uses omega_nu = 0.00054, which is m_3 = 0.0500 eV alone (0.0500/93.14 = 0.000537). Your own hierarchy has m_2 ≈ 0.0086 eV; including it gives omega_nu = 0.000629 and omega_m,eff = 0.14249. The .ini likewise sets a single massive species at 0.0500 eV. The "exact" Planck match is exact only because the second neutrino's mass was dropped from the sum.

**v19.6 fixes NOT applied in v21.3:**

9. **Leptogenesis — unchanged, still broken at the first link.** The Davidson–Ibarra maximum at M_1 = M_0 = 7.878×10^13 GeV is epsilon_CP^max = 3/(16π) · M_1 m_3 / v^2 = **3.88×10^−3** (v = 246 GeV). The handbook still prints 3.88×10^−6 — exactly 1,000× smaller, the value for M_1 = 7.88×10^10 GeV. Multiplying by sin(2 theta_CP) = 0.50 does not repair this; it makes the claimed epsilon smaller still relative to the bound. And no washout efficiency kappa is computed anywhere, so eta_B = 6.12×10^−10 remains an asserted endpoint, not a chain. (Scorecard row 05.)
10. **Proton lifetime — unchanged, still no symmetry.** A dimension-6 estimate at M_0 gives tau_p ~ 10^27 yr, nine orders below the claimed > 10^36 yr and seven below Super-Kamiokande's limit (tau(p → e+ pi0) > 2.4×10^34 yr). Pati-Salam leptoquark gauge bosons at 7.878×10^13 GeV mediate proton decay unless a symmetry forbids it. v21.3 still names no symmetry. Name it or withdraw the number.
11. **SPARC — unchanged.** 0.017 dex over 2,693 points with zero free parameters is still below every published floor (raw RAR scatter 0.13 dex; best per-galaxy marginalized fits 0.057 dex), and still no residuals or code are supplied. (Row 17.)
12. **DESI — unchanged, and the gap is in w_a.** DESI DR2 + CMB + DESY5 gives (w_0, w_a) = (−0.752 ± 0.057, −0.86 +0.23/−0.20); DESI DR2 + CMB + Pantheon+ gives (−0.838 ± 0.055, −0.62 +0.22/−0.19). Your (−0.9083, −0.1553) sits ~3σ away in w_a from the DESY5 combination. The quoted chi^2 = 11.76 still comes with no per-bin table for your actual H(z). (Row 13.)

---

## 2. The 24-point scorecard, row by row

| # | Claim | Verdict | Basis |
|---|-------|---------|-------|
| 01 | Higgs mass 125.18 GeV | Partly | Consistent with the measured value, but nothing in the handbook derives it — it is a benchmark restated. The "PDG 2026" and CMS Nov 2026 (HIG-26-010) figures could not be verified against a published source. |
| 02 | mu_H = 0.999997 | Partly | The off-shell interference ratio reproduces exactly: recomputed 1.978×10^−13 vs claimed 1.98×10^−13. But sin theta = 0 is assumed, and mu_H does not follow from the ratio as printed. |
| 03 | alpha_i^−1 = (59.01, 29.57, 8.47) exact | Partly | **Arithmetic now exact** (recomputed 59.008 / 29.571 / 8.467) — the v19.5 failure is fixed. Demoted from "hold" only because Delta_i^th and b_i^UV are stated, not computed from a spectrum: this is exact arithmetic on fitted inputs. |
| 04 | m_3 = 0.0500 eV | Partly | Seesaw arithmetic reproduces only with the fitted Yukawa y_nu = 0.360 (recomputed from your M_0 and m_3) — a dial, as in v19.5. The value itself is consistent with NuFIT's Delta m^2_atm under m_1 ≈ 0, which is the assumption being tested, not an independent pass. |
| 05 | eta_B = 6.12×10^−10 exact | **Don't** | epsilon_CP is 1,000× below the Davidson–Ibarra maximum at your own M_1 (Section 1.9); no washout calculation is shown. The chain is broken at the first link and asserted at the last. |
| 06 | 1.8226 TeV hadrophobic VBF resonance, 2:1:1 | Can't verify | A prediction, not a result — and still the strongest item in the handbook, because HL-LHC can kill it. Gamma_dis = M_dis/(16π) = 36.26 GeV reproduces. Registered as a prediction. |
| 07 | m_bb = 1.8–3.9 meV | Can't verify | A prediction consistent with current limits (KamLAND-Zen < 36–156 meV); the Majorana phases that set the range are not given. |
| 08 | 100 theta_* = 1.04110, r_D/r_s invariant | Partly | n_dis(1090) reproduces to 2×10^−7 (not "exact"), via a fitted coefficient (Section 1.2). The r_D/r_s invariance is asserted: the patch divides c_s^2 by n^2 and the opacity by n, and those two rescalings do not cancel in the diffusion integral — r_D scales with a different power of n than r_s. No integral is shown. |
| 09 | Birefringence 0.28–0.34 deg | Can't verify | No formula in the handbook connects beta_3 = 11/200 to a rotation angle. The ACT DR6 + PR4 benchmark figure also could not be verified as quoted. |
| 10 | r = 0.00556–0.00661 | Partly | The arithmetic reproduces: 12 alpha / N_e^2 with alpha = 5/3 gives 0.00661 (N_e = 55) to 0.00556 (N_e = 60). But alpha = 5/3 is an input and no inflationary sector is derived. |
| 11 | omega_m,eff = 0.14240 exact | Partly | The sum reproduces — with two qualifications: omega_nu omits m_2 (Section 1.8), and omega_A,stiff = 0.11944 is a non-baryonic a^−3, w = 0, pi_A = 0 density inserted into the background code in the CDM slot. Functionally CDM in every observable cited (Rules 30/31, Section 4). |
| 12 | H_0,local = 72.81 | Partly | The arithmetic is exact: 67.40 × (1 − 0.14306)^−1/2 = 72.81. But 0.14306 and the width z_t = 0.085 are a fitted two-parameter function; the void average <g^ij d_i psi d_j psi>_void = 0.07153 M_dis^4 at z = 0 is stated, not computed from a void solution. And the code implementation breaks Friedmann consistency (Section 1.7). |
| 13 | DESI DR2 chi^2 = 11.76, "tracks" | **Don't** | (w_0, w_a) is ~3σ from the DESI DR2 joint fits in w_a (Section 1.12); no per-bin table is supplied for the handbook's actual H(z), whose DE term, Omega_DE,0 (1 + z_sat)^0.275, is not the CPL form the quoted fits use. |
| 14 | S_8 = 0.7568–0.7998 | Can't verify | A range is quoted with no computation behind it — no sigma_8 is derived anywhere in the handbook; A_s is an .ini input. |
| 15 | BBN: Delta H/H = 0.00, n_dis = 1 | Partly | The n_dis screening at BBN genuinely works in the formula (n − 1 ≈ 10^−18, Section 1.2). Delta H/H = 0.00 "exact" rests on psi being Hubble-frozen with \|2X\|/M_dis^4 ~ 10^−58, which is asserted, not obtained from a solution of the Klein–Gordon equation in the radiation era. |
| 16 | Void B_0 ~ 10^−15–10^−14 G | Can't verify | No magnetogenesis calculation appears in the handbook — no Chern–Simons coupling value, no spectrum, no number derived. |
| 17 | SPARC: a_0, RMS 0.017 dex, 2,693 pts | **Don't** | Section 1.11. a_0 itself reproduces from the cascade (Section 3); the scatter claim does not survive comparison with the published floors and is supplied without residuals. |
| 18 | DF2: 11.95 km/s; DF44: 29.7 km/s | Can't verify | Point values with no per-galaxy inputs (M_bary(r), g_ext for each galaxy) shown, so the EFE evaluation cannot be re-run. |
| 19 | Bullet 5.60–5.68× core; Coma 11.07× at 1.5 Mpc | Partly | The V_cluster formula is now explicit (credit). Coma's 11.07× *is* reachable from Eq. 1 — for sigma_v ≈ 1,100 km/s and M_bary(1.5 Mpc) ≈ 10^14 M_sun — but neither input is stated in the handbook, and no Coma baryon profile is given, so the number cannot be verified as published. The shock shutoff remains a tanh factor inserted by hand with a free width (lambda_visc ~ 10–50 kpc); it is not derived from the field equations, and that factor is the entire lensing-offset mechanism. The Bullet core boost likewise depends on unstated M_bary and sigma_v. |
| 20 | JWST t_coll = 223.1 Myr | Can't verify | A single number; no collapse calculation is shown. |
| 21 | Wide binaries +6.18% at 20,000 AU | Can't verify | No sample, fit, or computation is shown. Note the empirical record here is genuinely disputed (claims both of a MOND-like boost and of Newtonian consistency in Gaia DR3 samples) — per project rules both sides must be reported, and a bare "+6.18% PASS" reports neither. |
| 22 | Cassini 3.88×10^−10 at 1 AU; EHT 1.11×10^−13 | Partly | The Cassini number reproduces exactly from Eq. 1 (g_N(1 AU) = 5.93×10^−3 m/s^2 → Delta g/g = 3.88×10^−10). The EHT/M87* figure has no calculation behind it in the handbook. |
| 23 | c_T = c; dn(0) = 0.0000e+00; B1913+16 | Partly | c_T = c follows from imposing c_1 + c_3 = 0 — a constraint chosen to get it, standard in Einstein-aether, not a prediction. dn(0) is **not** zero: it is 2.07×10^−26, which gives a GW170817 delay of ~10^−10 s over 40 Mpc — physically far below the bound, so the conclusion is safe, but "0.0000e+00 in IEEE-754 double precision" is false; 2×10^−26 is perfectly representable. The B1913+16 error figure 7.59×10^−10 is stated with no derivation. |
| 24 | t_merge = 72.4 Myr; Delta a_mu = 2.13×10^−11 | Partly | The inspiral half reproduces at every step (Section 1.4). The muon g−2 half has no formula or loop calculation anywhere in the handbook — nothing to check. |

**Tally: 0 hold fully as derivations · 13 partly · 3 don't (rows 05, 13, 17) · 8 can't verify.**

---

## 3. Headline claims outside the scorecard

- **Determinant / signature algebra — holds.** det(g_tilde) = −1 follows correctly: the (1 − 2X/M_dis^4)^−1/4 prefactor contributes (…)^−1 to the 4D determinant and the matrix determinant lemma contributes (1 − 2X/M_dis^4); with X = −psi_dot^2 < 0 the factor is 1 + 2 psi_dot^2/M_dis^4 > 0, and g_tilde_00 = −(1 + 2 psi_dot^2/M_dis^4)^{3/4} < 0. This piece of algebra is right.
- **The cascade arithmetic — holds as arithmetic.** M_dis = M_Pl exp(−34.82846) = 1.82260 TeV; a_0 = (1/3)(c/hbar)(M_dis^4/M_Pl^3) = 1.16038×10^−10 m/s^2 (claimed 1.1604); rho_DE = (4π/√3)·C_1loop·(M_dis^8/M_Pl^4) = 2.52394×10^−47 GeV^4 (claimed 2.5239), giving Omega_DE,0 = 0.68645 against the critical density at h = 0.6740; a_0/(c H_0,local) = 0.16404 (claimed 0.1640 — though "~1/(2π)" is 0.15915, a 3% resemblance, not an identity). **Rule 29 status, stated plainly as the rules require:** this cascade is dimensional bookkeeping built on the instanton input S_inst/2 — it reproduces, but it carries input-scale status, not derivation credit. S_inst/2 = 34.82846 is itself one of the three inputs, and it is doing the work of every "derived" scale.
- **"3 UV inputs / zero dials" — doesn't hold.** Counted from the handbook's own .ini and equations, the working inputs include: h, omega_b, Omega_scf = 0.68645 (typed directly into the .ini — the dark-energy density is an input file parameter, shot to by scf_tuning_index), the potential slope 1.3822 (via Z_psi = 0.6333 and alpha = 1.1, both stated), A_s, n_s, tau_reio, m_ncdm, the gamma_dis amplitude 0.14306 and width 0.085, the n_dis coefficient 0.00614454, g_screen = 1.20×10^−4, lambda_Hs = 0.67951, beta_3 = 11/200, alpha_attractor = 5/3, c_ratio = 0.25 (hardcoded), Delta_M / lambda_visc, and y_nu = 0.360. That is a normal phenomenological parameter set — comparable to what any modified-gravity EFT carries — but it is not three, and it is not zero dials.
- **c_s,A^2 ~ 10^−58 (text) — doesn't hold against the handbook's own code** (1.2×10^−85 as coded; Section 1.5).
- **k_J,reg ~ 10^29 h/Mpc — doesn't hold against its own formula** (≈ 1.5×10^19 Mpc^−1; Section 1.6).

---

## 4. Rules 30 and 31, plainly

**Rule 30 (Unification Benchmark).** Against what a true unified field theory must supply: the gauge group is *assumed* (Pati-Salam at M_0, itself an input); three generations are not addressed anywhere in v21.3; no mass is computed from the action (m_3 requires the fitted y_nu = 0.360; the Higgs mass is a restated benchmark); the dark-energy density Omega_DE,0 = 0.68645 is typed into the .ini and shot to by the tuning index; quantum gravity is not touched. The one genuinely improved item is the coupling running, which is now exact arithmetic — on stated thresholds.

**Rule 31 (Unified dark sector).** The two dark sectors remain separate, independently input components. The "stiff" A-component is, in the handbook's own code, a w = 0, pi_A = 0, c_s^2 ≈ 0, a^−3 density occupying the CDM slot (omega_cdm is zeroed and Omega0_A_stiff is added to rho_m and rho_tot in its place) — cold dark matter in every observable the handbook cites, under a vector label. The scalar sector separately supplies an input dark-energy density. Nothing in the action couples them into one regime, and per the Model v2 result sent December 15, the kinetic structure of this action family does not admit a single-field unified dark sector in any case. "M_DM = 0" remains true only of the particle line in the .ini file.

**Plain answer:** v21.3 does not solve, or measurably advance, a unified field theory. It is a MOND-class modified-gravity phenomenology with a CDM-equivalent vector component and an input dark-energy constant, wrapped around a TeV resonance prediction. It is, however, a *cleaner* phenomenology than v19.5: the coupling arithmetic is now honest, the n_dis and V_cluster formulas are on the page where they can be checked, and the inspiral and Cassini numbers recompute exactly.

---

## 5. The v21.4 fix list

1. Reconcile c_s,A^2: either the text's 10^−58 or the code's 10^−85 — publish the c_i values and compute c_ratio from them, so the number is checkable either way.
2. Correct k_J,reg to the value its own formula gives (~10^19 Mpc^−1), or print the formula that actually yields 10^29.
3. Implement gamma_dis as a lapse/time redefinition applied consistently (background, thermodynamics, perturbations), not as an overwrite of H after the Friedmann solve — or show that the patched system still satisfies the Friedmann constraint.
4. Fix the neutrino accounting: omega_nu = 0.000629 with m_2 included, omega_m,eff = 0.14249, and re-run the flatness sum honestly (it still lands within Planck's error bar — the "exact" label is what has to go).
5. Leptogenesis: state M_1, use epsilon_CP ≤ 3.88×10^−3 at M_1 = M_0, and show the washout efficiency that lands on 6.12×10^−10 — or relabel eta_B as fitted.
6. Proton decay: name the symmetry that forbids the Pati-Salam leptoquark operators, or withdraw tau_p > 10^36 yr.
7. Publish the SPARC residuals (or the code) behind the 0.017 dex figure, or withdraw it.
8. Publish the DESI per-bin chi^2 for the handbook's actual H(z), and confront the w_a offset (~3σ vs DESI DR2 + CMB + DESY5) directly.
9. Give Coma's M_bary(r) profile and sigma_v, and the Bullet Cluster's, so rows 19's boosts become verifiable; derive the shock shutoff from the field equations or label it an ansatz with a fitted width.
10. Correct "dn(0) = 0.0000e+00" to 2.07×10^−26 (the GW170817 conclusion is unchanged — the delay is ~10^−10 s).
11. Relabel the stiff component honestly, or register one observable where it differs from CDM.
12. Drop "zero dials": publish the full input list (Section 3) in the handbook's own parameter table.

The resonance remains the way forward: it is the one claim here that experiment, not argument, will settle.

---

*Method note: all recomputations were run from the handbook's own printed constants (M_Pl = 2.435×10^18 GeV, S_inst/2 = 34.82846, M_0 = 7.878×10^13 GeV, h = 0.6740, and the values in the handbook's tables and code patch). Benchmarks: PDG; Planck 2018; DESI DR2, Phys. Rev. D 112, 083515 (2025), arXiv:2503.14738; SH0ES; McGaugh, Lelli & Schombert SPARC/RAR literature; Super-Kamiokande proton-decay limits; NuFIT. Where a cited benchmark could not be verified against a published source (the "2026" CMS/PDG items), the row is marked accordingly rather than passed or failed on trust.*
