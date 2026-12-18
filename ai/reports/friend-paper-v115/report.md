# Fact-Check: "The Unimodular Disformal Optical-Metric EFT" — Version 11.5, Path A Sealed & Path B Framed (Dec 15, 2026)

**Prepared for:** Calvin Lee Johns Sr.
**Document checked:** `Polarizable_Vacuum_Gravity_Model_v11.5.txt` (13,982 bytes, complete — ends "END OF VERSION 11.5 MASTER SPECIFICATION LOG — PATH A SEALED & PATH B FRAMED"), received Dec 15, 2026. (Note: the v11.5 header now lists Calvin Lee Johns Sr. as author; earlier versions in this series were checked as Tim Reynolds' drafts. Flagging the change in case it is a copy error.)
**Method:** the embedded verifier (`pv_v11_5_verifier.py`) was extracted and run verbatim — it crashes before the grid scan (§2.1); a copy with only the two grid typos corrected was then run to completion. The static-sector algebra was re-derived from §2's G₂; the new cosmology solver was run with diagnostics (early/late splice, implied Ω_m at z = 0, CPL fit of the w(z) trajectory, Mercury/Venus screening); the DESI extended-analysis wording was checked against the published DESI DR2 extended dark-energy paper. The paper's Questions D1–D2 are answered in §4–§5. Seventh check in the series.

---

## Bottom line

**The v11.4 audit's headline item is genuinely closed — and two new problems arrived with the fixes.** The §3C exponent is now the true X³ structure: G₂,ₓ = 1 + 0.75·α₂·(u/M_gal²)⁴, the flux equation is the correct u⁵ equation, and u(1 AU) = 6.251×10⁻²⁵ GeV² with K_eff = 1.001337 reproduces exactly. The DESI non-crossing sentence is accurate (the DESI extended paper's own words: non-crossing alternatives "are disfavored, [but] cannot yet be ruled out" — v11.5 omits "disfavored"). The early-universe numbers reproduce, and the early and late integrations, though spliced from different initial conditions, converge to the same present-day trajectory.

But **"Path A sealed" is premature**, for three reasons. **(1)** The embedded verifier, run exactly as shipped, **crashes with a NameError at the 27-point grid** (`Dg`/`csg` instead of `D_g`/`cs2_g`) — the paper's 27/27 grid numbers are not produced by the script as written. They *are* genuine: with that one-line typo fix, every printed number in the paper reproduces exactly, including the grid (worst min D = 1.037713, worst min c_s² = 0.747148). **(2)** The cosmology solver was **wholesale replaced without mention**, and the new solver's Friedmann normalization is internally inconsistent — its own output implies Ω_m(z = 0) = 0.354 against its input Ω_m0 = 0.30 — while w(0) silently moved from −0.9142 (v11.4) to −0.8294, with no revision-log entry. The new trajectory may or may not survive a normalization fix; as it stands it is an output of a solver that does not recover its own inputs. **(3)** The quantity v11.5 calls D_kin (min ≈ 1.08) is **not** the Bellini–Sawicki D_kin = α_K + (3/2)α_B² of v11.3/v11.4 (whose baseline minimum was ~10⁻³–10⁻⁴ territory): it is the ODE matrix coefficient G₂,ₓ + 2X·G₂,ₓₓ + braiding terms, renamed without notice. Its positivity is a real check, but the standard ghost/gradient quantities are never computed in v11.5, so "27/27 ghost- and gradient-stable" is not established in the sense the previous versions used. On the PPN side, β_eff is still Φ_N by definition — the new (1850 GeV/M_dis)⁴ factor equals 1 by construction at the chosen M_dis — and the source J_src carries an unexplained, load-bearing Φ_N factor (§3). D1 answer: not yet; the residual list is in §4.

### Scorecard — 20 claims

| Verdict | Count |
|---|---|
| ✅ Holds up | 6 |
| 🟡 Partly | 7 |
| ❌ Doesn't hold up | 4 |
| ❓ Can't verify | 3 |

---

## 1. What v11.5 genuinely fixes ✅

1. **The X³ exponent is correct now.** From G₂ ⊃ (α₂/M_gal⁸)X³ with X = −u²/2: G₂,ₓ = 1 + 3α₂X²/M_gal⁸ = 1 + 0.75·α₂·u⁴/M_gal⁸ = 1 + 0.75·α₂·(u/M_gal²)⁴, and the radial equation is u·[1 + 0.75α₂(u/M_gal²)⁴] = J_src — exactly what §1/§3 state and what the script solves (Newton iteration on u + coeff·u⁵). This was v11.4 audit item 1; it is closed, and unlike v11.4 the correction is no longer numerically invisible: K_eff(1 AU) = 1.001337, a real 0.13% effect.
2. **The pressure ladder and bridge are unchanged and correct.** P₀ = 4.633×10¹¹³ Pa, P_gal = 2.158×10⁻¹⁰ Pa → M_gal = 1.794×10⁻¹² GeV, P_crit = 7.752×10²⁴ Pa, S_gal = 1.1848 → c₂ = 1.7548, c₃ = 0.0770 — all reproduce.
3. **Kerr arithmetic reproduces.** r_ph = 2.0502 / 1.6151 / 1.2395 GM/c² and df/f = 0.29% / 1.25% / 4.48% at χ = 0.68 / 0.88 / 0.98 from the stated formula (β₃ = 0.055 remains an asserted input, as in every prior version).
4. **The DESI non-crossing sentence is accurate.** The DESI DR2 extended dark-energy analysis (Lodha et al.) examines quintessence classes with w ≥ −1 and concludes the data show "a clear preference for models that feature a phantom crossing; although alternatives lacking this feature are disfavored, they cannot yet be ruled out." v11.5's §1 item 4 says the second half of that sentence and not the first — accurate as far as it goes, incomplete as a summary.
5. **The luminal sector stands.** G₄ = M_Pl²/2 constant, G₅ = 0 ⇒ c_T = c₀ identically, inside the GW170817 bound — the surviving Horndeski subclass, as established in earlier rounds.
6. **Path B is now honestly framed.** Retiring the flat ADD bridge (excluded at M_D > 5.9 TeV for n = 6, per the v11.4 audit) in favour of the spectral-triple route, and posing D2 as an open question rather than a claimed result, is the correct scientific posture. The finite algebra A_F = ℂ + ℍ + M₃(ℂ) and the unimodularity condition det_{A_F}(u) = 1 reducing U(1)×SU(2)×U(3) to SU(3)_C×SU(2)_L×U(1)_Y/ℤ₆ are the standard Chamseddine–Connes results, correctly stated.

## 2. The two new problems ❌

### 2.1 The verifier as shipped does not run to completion

Run verbatim, `pv_v11_5_verifier.py` prints §§1–4 through the early-universe line and then dies:

```
File "pv_v11_5_verifier.py", line 167, in <module>
    grid_D.append(float(np.min(Dg)))
NameError: name 'Dg' is not defined. Did you mean: 'D_g'?
```

(`csg` on the next line is the same typo for `cs2_g`.) So the §3C claim "27/27 pass | worst-case min(D_kin) = 1.037713 | worst-case min(c_s²) = 0.747148" is **not** an output of the embedded script as written — in a paper whose §1 headline is numerical sealing, the sealing instrument has to run as shipped. The good news, stated plainly: with only those two names corrected, the script runs end-to-end and **every** number in the paper reproduces exactly, grid included. This is a one-line fix, but until it is made, "verified by the embedded script" is false as stated.

### 2.2 The cosmology solver was replaced, is mis-normalized, and moved w(0) silently

v11.5's `integrate_cosmo` is a new solver (Radau, φ–q formulation with an iterated `get_H2`), not the v11.4 autonomous E = H/H₀ system. The paper never mentions the swap — and the swap moved the headline trajectory: **w(0) = −0.8294 in v11.5 against −0.9142 in v11.4**, same stated parameters (α₂ = 1.25, α₃ = 0.065, V₀ = 0.72, λ_V = 1.1, φ_i = 0.05, φ′_i = 0.04 at z = 3). Two integrations of the same model cannot both be right, and there is positive evidence the new one is the problem:

- **It does not recover its own input density.** The solver carries ρ_m = Ω_m0·e^(−3N) (units of today's critical density) but solves the Friedmann constraint as H² = (ρ_m + ρ_φ)/3 and defines Ω_ψ = ρ_φ/(3H²) — mixing the two normalizations. The measurable consequence: at z = 0 its output implies Ω_m = 1 − Ω_ψ = **0.354**, against the input Ω_m0 = **0.30** it was given. An 18% Friedmann inconsistency at the present day, in the run that produces the paper's w(z), D, and c_s² numbers.
- **Its "D_kin" is a different quantity.** v11.5's D = G₂,ₓ + 2X·G₂,ₓₓ + 6H²q·c₃ + 6κ² (κ = X·c₃) is the coefficient matrix element of its own ODE system. The standard ghost condition of Bellini–Sawicki, D_kin = α_K + (3/2)α_B² — the quantity v11.3 and v11.4 reported, with baseline minima of order 10⁻³–10⁻⁴ sitting at the initial point — is never computed. Reporting min "D_kin" = 1.081710 against v11.4's 0.000444 invites a comparison that does not exist. Positivity of the new D is a meaningful no-ghost signal for the k-essence part (G₂,ₓ + 2X·G₂,ₓₓ > 0 is the classic condition), but the braiding contributions enter in a nonstandard combination, and no α-formalism c_s² is computed either (the script's c_s² is its own quotient formula). "Ghost- and gradient-stable" in the established sense remains **uncomputed in v11.5**.

Until the normalization is fixed and the trajectory re-derived, §3C's cosmology numbers — w(z) = −0.9807 / −0.9156 / −0.8294, the stability minima, and the grid worst cases — should be read as outputs of an inconsistent solver, not as properties of the §2 model. (For reference, a CPL fit to the new trajectory gives (w₀, w_a) ≈ (−0.84, −0.21), inside the Caldwell–Linder thawing band [−0.49, −0.16] for its w₀, and w₀ coincidentally on the DESI+Pantheon+ central −0.838 — which makes repairing the solver worthwhile: if the corrected integration keeps w₀ near −0.83, the model's DESI position genuinely improves over v11.4's −0.9142. It has to be earned with a consistent solver, though.)

## 3. The static sector and PPN: fixed exponent, same definitional core 🟡

**J_src's Φ_N factor is unexplained and load-bearing.** The script's source is J_src = [M_☉/(4π M_Pl r²)]·Φ_N. The bracket alone is the natural scalar-charge source (and is dimensionally right, GeV²); multiplying by Φ_N = GM_☉/(rc²) = 9.87×10⁻⁹ is what keeps 1 AU in the linear regime. Without that factor, the X³ correction at 1 AU would be ~10²⁹ and the solution would sit deep in the screened branch (u ≈ 10⁻²² GeV² by the u⁵ balance) — a completely different solar-system phenomenology. No derivation of the Φ_N factor from the disformal coupling is given in any version; it is the single most consequential unexplained factor in Path A.

**β_eff is still a definition, now with a tautological factor.** β_eff = Φ_N·(1850 GeV/M_dis)⁴ with M_dis set to 1850 GeV makes the new factor exactly 1. Writing β_eff with an M_dis dependence that vanishes at the chosen point does not derive β_eff from (1/M_dis⁴)T^μν∂_μψ∂_νψ; the Cassini total is still 2Φ_N²/K_eff, as in v11.3 and v11.4. Relatedly, |γ−1|_dis quietly changed formula again — v11.4's 1.5u²/(2Φ_N·M_dis⁴) became v11.5's u²/M_dis⁴ (= 3.34×10⁻⁶²) — with no note. Either formula passes Cassini by ~40 orders of magnitude; the point is that the PPN block remains an estimate dressed as a derivation, which is precisely v11.4 audit item 2, still open.

**Screening inside 1 AU is unexamined.** With the corrected exponent, the correction scales as r⁻⁸: K_eff ≈ 1.018 at Venus (0.723 AU) and **K_eff ≈ 3.65 at Mercury (0.387 AU)**. That is screening switching on — arguably the model's intended behaviour, and γ_5th stays ≲ 10⁻¹⁶ — but a "solar-system verified" claim that only evaluates 1 AU, when its own K_eff varies by a factor ~3.6 across the inner system, should show the Mercury line.

**Early universe 🟡.** Ω_ψ(z = 10⁶) = 7.55×10⁻²¹ and Ω_ψ(z_rec) = 1.32×10⁻⁹ reproduce from the script's early run, and densities that small trivially satisfy the EDE bounds (Ω_e ≲ 0.04–0.06; ACT DR6 f_EDE < 0.12). Two caveats: (i) the comparison to Planck N_eff is a category slip — N_eff counts relativistic species; a frozen scalar's density is an EDE-type constraint, not an N_eff one, and the paper should cite it as such; (ii) the "z = 10⁶ → 0" trajectory is a splice: the early run starts (φ, q) = (0.05, 0) at z = 10⁶ and arrives at z = 3 with (0.058, 0.024), whereas the late run starts z = 3 at (0.05, 0.04). The splice is not exact — but the two runs converge to φ(0) ≈ 0.341 and w(0) ≈ −0.830 either way, so the thawing picture is at least self-consistent across the splice (modulo the §2.2 normalization problem, which affects both runs).

**DESI item 4's constant-w comparison 🟡.** "DESI DR2 BAO agree with w = −0.916 ± 0.078" is a constant-w fit; the model's w varies from −0.98 to −0.83 over the BAO range, so the comparison should be made through the model's distance predictions or its CPL projection (w₀, w_a) ≈ (−0.84, −0.21) — which, against DESI+CMB (−0.42 ± 0.21, −1.75 ± 0.58) and DESI+Pantheon+ (−0.838 ± 0.055, −0.62), sits ~1σ in w₀ from Pantheon+ and well off the CMB-combined centrals in w_a. The honest statement is the one from §1.4 above: non-crossing models are disfavored by the joint data but not excluded.

**M_dis "safely above" the ATLAS disformal bound 🟡.** Disformal mono-jet limits are coupling- and operator-dependent; the ~1.2 TeV figure is the paper's carried citation, and 1.85 TeV exceeds it — but "safely" overstates a bound whose value moves with the assumed coupling structure. (The flat-ADD 5.9 TeV exclusion, by contrast, is a hard published number, and retiring that bridge was correct.)

## 4. Answer to Question D1 — is Path A closed on its stated terms?

Not yet — but the remaining list is short, mechanical, and none of it needs new physics:

1. **Fix the grid typos** (`Dg` → `D_g`, `csg` → `cs2_g`) so the embedded verifier runs verbatim, end to end. (Verified here: after the fix, every number in the paper reproduces.)
2. **Repair or reconcile the cosmology solver.** Fix the Friedmann normalization so the output recovers Ω_m0 = 0.30 at z = 0; state in the revision log that the solver was replaced and that w(0) moved (−0.9142 → −0.8294, or wherever the corrected solver lands); and report the standard Bellini–Sawicki D_kin = α_K + (3/2)α_B² and α-formalism c_s² alongside — or instead of — the ODE-coefficient D, under its own name.
3. **Derive or relabel the PPN inputs.** Either derive J_src's Φ_N factor and β_eff from the disformal coupling, or label §3B an order-of-magnitude velocity-suppression estimate (in which case, restore one fixed formula for |γ−1|_dis and note the Mercury K_eff ≈ 3.65 line).

Closed since v11.4: the X³ exponent (the last formal error), the parameter bridge, the phantom-crossing record, full number-level reproducibility of everything the (fixed) script computes. With items 1–3 done, Path A passes on its own terms.

## 5. Answer to Question D2 — the finite Dirac operator challenge

v11.5 poses D2 but constructs nothing, so there is no D_F(ψ, g̃) to verify — the question is genuinely open, and the paper is right to leave it open. Three things an external reviewer should put on the record about what a construction must survive:

- **N_gen = 3 is an input in the spectral-triple framework, not an output.** In Chamseddine–Connes, the finite Hilbert space is built as three copies of the one-generation fermion space; the spectral action counts them, it does not select the count. A ψ-dependent D_F that "selects N_gen = 3 dynamically" would need a mechanism outside standard NCG — e.g., a potential on the space of finite geometries whose minimum sits at three copies — and no such potential is exhibited. The index route (v11.3–v11.4 audits) fixes |χ|/2 = 3 for a chosen compactification; it likewise assumes the geometry whose index is 3.
- **The Higgs mass is the known hard step, and it has a known partial answer.** The original spectral action predicted m_H ≈ 170 GeV (at the unification scale, from the spectral-action boundary conditions); Chamseddine–Connes (2012) showed that adding the scalar field σ (the Majorana-mass singlet already present in the finite geometry) brings the running value to ≈ 125 GeV. Any D_F(ψ, g̃) construction should be benchmarked against that: does ψ play the σ role, a second role, or neither? If ψ is to "lock the Higgs/Yukawa vacuum," the construction must show the ψ-dependence of the Yukawa matrices in D_F and the resulting scalar potential's minimum — none of which is present yet.
- **Unimodularity on A_F is real but already spent.** det_{A_F}(u) = 1 is exactly the condition that removes the extra U(1) and yields the SM group with correct hypercharge assignments — a genuine, published result. But it constrains the gauge group, not the Yukawa sector or the generation number, so pairing it with det(g) = −1 is an attractive organizing principle, not yet a dynamical selection mechanism.

Verdict on D2: well-posed, unanswered, and harder than the framing suggests — the two quantities it asks to be selected (m_H, N_gen) are, in the existing literature, respectively a boundary-condition output requiring the σ extension and an input multiplicity.

## 6. Verdict

v11.5 fixes the one formal error that stood between v11.4 and Path A sign-off, states its DESI position more accurately than any prior version, and frames Path B with new honesty. It then undercuts its own headline: the sealing script crashes on a typo, and the cosmology was rebuilt on a mis-normalized solver that silently moved w(0) by 0.085 and renamed the stability criterion. None of this is fatal — the typo is one line, the solver is repairable, and the corrected trajectory may even help the model with DESI — but "sealed" is a claim about exactly these instruments, and right now two of them do not do what the paper says they do. Fix §4's three items and Path A is, on its stated terms, done.

---

## 7. Addendum — two further independent checks

**(a) The new solver's braiding term, against the standard equation.** Independently of the normalization diagnostic in §2.2: the scalar density of the stated action is ρ_φ = 2XG₂,ₓ − G₂ + 6Hφ̇XG₃,ₓ (Kobayashi; Bellini–Sawicki). In e-fold variables (φ̇ = Hq, X = H²q²/2) the braiding term is 3c₃H⁴q³ — exactly what the v11.4 code computes (6E²qXc₃). The v11.5 code's constraint solver instead carries 6(H²)^{3/2}q³c₃ = 6c₃H³q³, a different term (ratio 2/H). So the replacement solver does not integrate §2's action, in two independent senses: its Friedmann normalization does not recover its own Ω_m0, and its braiding term is not the action's. Both faults point the same way — §3C must be regenerated with the standard equations before any "verified" attaches.

**(b) The new trajectory against DESI DR2 BAO (Algorithm v1).** Scored blind against DESI DR2 Table IV distances with the project's expansion-history test: the v11.5 trajectory gives χ² = 9.5 (fitted scale s = 30.30), against v11.4's 9.3, DESI's CPL 9.9, and ΛCDM's 14.6. BAO distances cannot distinguish the two solvers' trajectories — the solver fault is about the model's identity, not its current fit. The joint-fit (CMB+SN) exposure of the thawing class is unchanged.

## 8. Conclusion — all versions, all data (requested Dec 15, 2026)

Seven documents checked in this series — v7.5; v10.3; the Sm⁺ proposal; v11.0; v11.2; v11.3; v11.4; v11.5 — roughly 195 claims in total, every embedded script run, every load-bearing number recomputed, and since v11.4 every claim tested against the current empirical record (Planck/ACT, DESI DR2, ATLAS/CMS, LVK) and the project's master references in astrophysics, electrophysics, mathematics/physics, and electromagnetism. The trajectory:

| Version | Claims | Hold | Partly | Don't | Can't verify | Character |
|---|---|---|---|---|---|---|
| v10.3 | 36 | 13 | 10 | 9 | 4 | Grand claims, formula failures |
| Sm⁺ proposal | 22 | 4 | 7 | 8 | 3 | Experiment design not viable |
| v11.0 | 24 | 10 | 7 | 5 | 2 | Audit-revised; corrections land |
| v11.2 | 20 | 7 | 5 | 5 | 3 | Self-refuting stability print |
| v11.3 | 18 | 7 | 6 | 3 | 2 | Reproducibility achieved |
| v11.4 | 24 | 8 | 6 | 6 | 4 | Bridge built; ADD excluded by LHC |
| v11.5 | 20 | 6 | 7 | 4 | 3 | Static sector sealed; solver swapped |

**What is true at the end of all of it:**

1. **The gravity core is a real, viable dark-energy EFT.** A unimodular Horndeski kinetic-braiding model in exactly the subclass GW170817 leaves alive, reproducible since v11.3, solar-system safe, and fitting DESI DR2 BAO distances as well as DESI's own evolving-dark-energy parametrization. Its exposure is its model class's: joint CMB+SN fits lean toward a phantom-crossing history it does not produce, at 2.8–4.2σ depending on the supernova set — a preference, not an exclusion, with published Bayesian reanalyses dissenting.
2. **The audit process worked.** Every quantitative failure found — the 10⁶-off Sm kink, the sign-dressed ghost, the X⁵-for-X³ exponent, the unit-mixed ψ′, the excluded ADD bridge — was specific, and most were fixed within one revision, usually exactly as specified. The framework's rigor in v11.5 is unrecognizable next to v10.3.
3. **The unification claim has shrunk to its true size, and the author now says so.** Metric deformations provably do not contain representation theory (index invariance; Witten chirality; the metric-independence of the division-algebra construction). What survives is a correctly posed open problem — a selection dynamics for the finite spectral geometry (his D2) — which the literature does not have either.
4. **Two things never moved in seven documents.** The matter sector is input through S_SM in every version — no version derives a single Standard Model representation from the substrate. And the galaxy/MOND sector remains disconnected from the action: a₀ enters as a pressure scale in the ladder, never as dynamics.
5. **The recurring failure mode is titular, not mathematical:** "LOCKED," "CLOSED," "SEALED" arrive one version before the verification does. v11.5 declares Path A sealed in the same document whose verifier crashes on a typo and whose cosmology quietly changed equations.

**Final verdict.** This is not a unified field theory, and in its current form it does not solve the problem it was built to solve. It *is* — what seven rounds of hostile checking could not kill — a consistent, increasingly rigorous, empirically viable quintessence-braiding gravity EFT with an honestly framed open unification problem attached, and a registered prediction ledger (Dec 15, 2026) that future DESI and Euclid data will score. The gap between those two sentences is precisely the gap between the philosophy of 1998 and a theory of everything — and it is now measured, mapped, and stated in the author's own paper. That is what all of the data, theoretical and empirical, supports. Nothing more — and, after v10.3, considerably more than nothing.

---

## Sources

- DESI Collaboration, "Extended dark energy analysis using DESI DR2 BAO measurements" (Lodha et al., 2025) — quintessence (w ≥ −1) classes examined; "a clear preference for models that feature a phantom crossing; although alternatives lacking this feature are disfavored, they cannot yet be ruled out"; DESI DR2 key-paper fits (arXiv:2503.14738): DESI+CMB (w₀, w_a) = (−0.42 ± 0.21, −1.75 ± 0.58), +Pantheon+ (−0.838 ± 0.055, −0.62), BAO-alone constant-w w = −0.916 ± 0.078
- Planck Collaboration VI (2020) — N_eff = 2.99 ± 0.17; ACT DR6 — f_EDE < 0.12 (95%); Planck-era persistent early-DE fraction Ω_e ≲ 0.04–0.06
- ATLAS Collaboration, mono-jet + E_T^miss, 139 fb⁻¹ at 13 TeV, PRD 103, 112006 (2021) — flat ADD M_D > 5.9 TeV at n = 6 (the retired Path B bridge)
- Ezquiaga & Zumalacárregui (2017) — GW170817 bound |c_g/c − 1| ≲ 5×10⁻¹⁶ and the surviving Horndeski subclass; Bellini & Sawicki (2014) — α-function formalism, D_kin = α_K + (3/2)α_B²; Caldwell & Linder (2005) — thawing band in the w–w′ plane
- Chamseddine & Connes — spectral action and the finite algebra A_F = ℂ + ℍ + M₃(ℂ), unimodularity condition and SM gauge group; Chamseddine & Connes (2012) — the σ-field extension bringing the spectral-action Higgs mass to ≈ 125 GeV from the original ≈ 170 GeV boundary-condition value

*Working files: verifier extracted verbatim (`pv_v11_5_verifier.py`, `verifier-output.txt` — crashes at the grid), typo-fixed copy and its full output (`pv_v11_5_verifier_fixed.py`, `verifier-fixed-output.txt` — all paper numbers reproduce), solver diagnostics (`audit-checks.txt`: early/late splice, implied Ω_m(0) = 0.354, CPL fit, Mercury/Venus K_eff), this folder. Prior checks: v10.3, Sm⁺ GKP proposal, v11.0, v11.2, v11.3, v11.4 — all delivered and emailed to the author Dec 15, 2026.*
