# Fact-Check: "The Unimodular Disformal Optical-Metric EFT" — Version 11.4, Model-Unified & Path B Closed (Dec 15, 2026)

**Prepared for:** Calvin Lee Johns Sr.
**Document checked:** `Polarizable_Vacuum_Gravity_Model_v11.4.txt` (15,445 bytes, complete — ends "END OF VERSION 11.4 MASTER SPECIFICATION LOG — PATH A & PATH B VERIFIED"), received Dec 15, 2026
**Method:** the embedded verifier (`pv_v11_4_verifier.py`) was extracted and run verbatim; its cosmology block was re-run with diagnostics to locate the grid minima; the static-sector algebra, the Path B moduli/anomaly/ADD arithmetic were recomputed independently; collider/astrophysical ADD bounds were checked against ATLAS Run 2 and the PDG extra-dimensions review. The paper's Questions C1–C2 are answered directly in §4–§5. Sixth check in the series.

---

## Bottom line

**Real progress, honestly reported — and Path A is now one formal error and one still-hollow PPN test short of sign-off, while Path B's headline bridge is already excluded by the LHC.** The v11.4 script runs end-to-end and reproduces **every** printed number exactly: the ladder, the Kerr percentages, ψ′(1 AU) = 1.607×10⁻⁴⁴ GeV², |γ_PPN − 1|_tot = 1.95×10⁻¹⁶, the w(z) trajectory, and the full 27-run robustness grid (worst-case min D_kin = +0.000444, min c_s² = +0.5355, 100% pass). The v11.3 audit's items 1, 2, 5 and 6 are genuinely closed: the cosmology now carries a dimensionally correct parameter bridge (S_gal = 1.1848 → c₂ = 1.7548, c₃ = 0.0770), the robustness scan exists and passes, the phantom crossing is explicitly retired, and the hardcoded "+" signs are gone.

Three things keep C1 at "not yet." **(1)** The new §3C "exact X³ algebra" is not X³ algebra: the script solves a u⁹ equation (correction ∝ (u/M_gal)⁸), which is the derivative structure of an **X⁵** term; the true X³ correction is ∝ u⁴/M_gal⁸. Numerically it changes nothing (both corrections are < 10⁻⁸⁰ at 1 AU, K_eff = 1 either way), but the section's central claim — exact reconciliation — is formally wrong, and it replaced v11.3's exponent, which was the correct one. **(2)** M_dis now *appears* in the PPN block, but only in a term worth 1.67×10⁻⁹³; the total is still carried entirely by 2Φ_N², a quantity defined, not derived, from the disformal coupling — the test still cannot constrain the coupling. **(3)** Path B's B3 bridge (flat ADD, d = 6, M_* = 1.85 TeV) is **excluded by ATLAS mono-jet data (M_D > 5.9 TeV for n = 6)**, and its KK tower spacing is 1/R_int ≈ 17 MeV, not ~1.85 TeV. The warped option (B3b) survives better — at the price of giving up the M_* = M_dis identification. Details and the C2 answer in §5.

### Scorecard — 24 claims (20 from the paper + 4 from the cosmology deep-check, §7)

| Verdict | Count |
|---|---|
| ✅ Holds up | 8 |
| 🟡 Partly | 6 |
| ❌ Doesn't hold up | 6 |
| ❓ Can't verify | 4 |

---

## 1. What v11.4 genuinely fixes ✅

1. **Full reproducibility, again.** Every §3 number is produced by the embedded script, run as written — including the new 27-run grid. No discrepancies anywhere.
2. **The parameter bridge is dimensionally correct for G₂.** With X measured in units of H₀²M_Pl², the X³ coefficient picks up exactly α₂·[(H₀M_Pl)²/M_gal⁴]² = α₂·S_gal². S_gal = 1.1848, c₂ = 1.7548 and c₃ = 0.0770 all check out arithmetically (using the reduced Planck mass, as the script does). The v11.3 "sibling model" objection is substantially answered — see the caveat in §3.
3. **The robustness scan is real.** All 27 (φ_i, φ′_i, α₃) combinations pass; worst cases reproduce exactly. This was audit item 2 and it is done.
4. **The phantom crossing is on the record.** §1 item 3 states plainly that the stability fix retired the w = −1 crossing and labels the model thawing quintessence-braiding, with w(0) = −0.9142. Exactly the sentence the v11.3 audit asked for.
5. **Honest print formatting.** The hardcoded "+" signs are removed; Kerr and stability outputs print raw signs.
6. **B2's anomaly traces are exactly zero.** Recomputed with exact fractions for one SM generation (left-handed Weyl basis): Tr(Y) = Tr(Y³) = Tr(SU(3)²Y) = Tr(SU(2)²Y) = 0 identically, so ×3 generations is still zero — the paper's 6.7×10⁻¹⁶ is floating-point residue of a true zero.
7. **B3's ADD arithmetic is correct.** V_int = M_Pl²/M_dis⁸ = 4.32×10¹⁰ GeV⁻⁶ and R_int = V_int^(1/6) = 59.24 GeV⁻¹ = 1.169×10⁻¹⁴ m both reproduce (reduced Planck mass). The arithmetic is right; the physics conclusion drawn from it is not (§5).
8. **B1's minimum algebra is correct.** For V_mod = −A/R⁴ + B/R⁶ with A, B > 0, dV/dR = 0 gives R_min = √(3B/2A) and V″(R_min) = 8A/R_min⁶ > 0 — a genuine minimum of the stated potential.

## 2. The static sector: the "exact X³" reconciliation is the wrong exponent ❌

§3C claims the exact X³ radial equation with "u⁹ scaling." Work it from §2's own G₂:

- G₂ ⊃ (α₂/M_gal⁸)X³ ⇒ G₂,ₓ = 1 + 3α₂X²/M_gal⁸.
- Static radial field: X = −ψ′²/2, so X² = ψ′⁴/4 and G₂,ₓ = 1 + 0.75·α₂·ψ′⁴/M_gal⁸.
- The static equation is therefore ψ′·(1 + 0.75α₂ψ′⁴/M_gal⁸) = source — a **u⁵** equation, with correction term 0.75α₂(u/M_gal²)⁴.

The v11.4 script instead solves u·(1 + 0.75α₂(u/M_gal)⁸) = source — a u⁹ equation whose G₂,ₓ − 1 ∝ u⁸ ∝ X⁴, i.e. the derivative of an **X⁵** self-interaction. Ironically, v11.3's static block used the (u/M)⁴ structure, which had the right power of u (its M_gal power-counting was loose, but the u-exponent was X³'s). v11.4 "fixed" the version that was closer.

**Numerical effect: zero.** At 1 AU, the correct X³ correction is 5.8×10⁻⁸² and the script's X⁵-style correction is 3.9×10⁻²⁵⁷; K_eff = 1.000000 either way, ψ′(1 AU) = 1.607×10⁻⁴⁴ GeV² is just the linear (source) solution, and no printed number changes. This is a formal-correctness failure in the one section whose headline is formal correctness — fix the exponent (u⁵, correction 0.75α₂u⁴/M_gal⁸) and the claim becomes true.

## 3. The PPN test and the cosmology: closer, with the same two soft spots 🟡

**PPN.** M_dis is now explicit — in a term worth |γ−1|_dis = 1.67×10⁻⁹³, seventy-seven orders of magnitude below the total. The total, 1.95×10⁻¹⁶, is still 2β_eff²/K_eff with β_eff *defined* as Φ_N = GM_☉/(rc²) and K_eff = 1. So the Cassini pass still does not flow from the disformal coupling (1/M_dis⁴)∂ψ∂ψ·T: no value of M_dis in any plausible range changes the answer, which means the test, as constructed, can neither confirm nor constrain the model's own coupling. The velocity-suppression *premise* remains literature-supported for disformal couplings; what is missing is the derivation of β_eff from the coupling for an orbiting source (v11.3 audit item 3, still open).

**Cosmology.** The bridge answers the identity objection in form, with two caveats. (i) α₃ = 0.065 is a *newly chosen* §2 value picked so the bridge lands near v11.3's toy c₃ = 0.08 — legitimate model-building, but the revision log should say "α₃ set to 0.065" rather than implying the stated model was integrated all along; the baseline initial condition also quietly changed (φ′_i: 0.02 → 0.04). (ii) My diagnostics: the grid's worst-case D_kin (run φ_i = 0.02, φ′_i = 0.02, α₃ = 0.04) and the grid's worst-case c_s² both attain their minima **at the initial point z = 3**, so the thinnest margins are still initial-condition-set — the scan proves the neighborhood is stable, but the margin's origin is unchanged. The baseline trajectory's D_kin minimum, by contrast, is now interior (z ≈ 2.32), which is genuine improvement.

## 4. Answer to Question C1 — does Path A pass full verification?

Not yet — but the residual list is down to three items, none requiring new physics:

1. **Fix the §3C exponent** to the true X³ structure (u⁵ equation; §2 above). One-line change, no number moves.
2. **Derive β_eff from the disformal coupling**, or explicitly label §3C a velocity-suppression *estimate* whose total is independent of M_dis. As written, "M_dis explicit in |γ_PPN − 1|" overstates what the formula does.
3. **Record the parameter choices honestly** in the revision log: α₃ = 0.065 newly set; baseline φ′_i changed 0.02 → 0.04.

Items closed since v11.3: model-identity bridge, robustness scan, phantom-crossing record, sign formatting, full reproducibility (held for two consecutive versions). With items 1–3 done, Path A passes on the terms the paper itself sets.

## 5. Path B and the answer to Question C2

**B1 🟡 / ❓.** The two-term potential and its minimum are correct algebra (§1.8) — and this is the mechanism the v11.3 audit recommended. But A and B are never given, so R_min = 59.24 GeV⁻¹ and V″(R_min) = 1.851×10⁻¹⁰ GeV⁶ are **can't verify**: as presented, R_min is set equal to B3's R_int rather than computed from named A, B — the agreement between B1 and B3 is an input, not a result. Also, V″(R) > 0 shows a minimum; it is not m_radion², which requires the radion's kinetic normalization (the canonically normalized field is ∝ ln R), and "fixing g₁, g₂, g₃ dynamically" needs the gauge kinetic functions of R, which are not exhibited.

**B2 🟡.** The trace arithmetic is exact (§1.6) and the |χ|/2 = 3 index logic is the right route. Two qualifications: the Dixon-ideal spectrum and the χ = −6 compactification are asserted, not exhibited (no zero-mode list, no χ computation — can't verify from the text); and the Green–Schwarz sentence overreaches — GS cancels *one* anomalous U(1) under specific conditions (heterotic Bianchi identity), not "any additional geometric U(1)." A census of extra U(1)s is still owed, as in the v11.3 answer.

**B3 ❌ — and the C2 answer.** The sharpest bound on flat ADD at d = 6 is **not** astrophysical. SN1987A and neutron-star KK-cooling bounds fall steeply with dimension (PDG: M_D > 27 TeV at δ = 2, 2.4 TeV at δ = 3, and weaker beyond; at δ = 6 they sit at or below the TeV scale). The LHC is sharper: ATLAS's full Run-2 mono-jet search (139 fb⁻¹, 13 TeV) sets **M_D > 5.9 TeV for n = 6** (11.2 TeV for n = 2) at 95% CL. A flat d = 6 bridge at M_* = 1.85 TeV is therefore **excluded by roughly a factor of three**, convention differences (GRW vs HLZ normalizations) notwithstanding — they move limits by O(1) factors in M_D definitions, and the paper should state its convention, but they do not rescue 1.85 TeV. Two further problems with the text as written: the KK tower spacing is 1/R_int ≈ **17 MeV**, so bulk-graviton production is a near-continuum missing-energy spectrum from MeV spacing upward, not "signatures at √s ~ 1.85 TeV"; and brane-localizing the SM evades KK *gauge-boson* resonance bounds (true) while doing nothing about bulk-*graviton* missing-energy bounds, which are the operative ones.

**Flat d ≥ 6 vs warped B3b:** raising d past 6 is not available inside this construction (the CY threefold fixes d = 6) and collider limits stay multi-TeV for all d in 2–6, so the flat route does not survive at 1.85 TeV for any d. The **warped throat (B3b) survives better**: in an RS-type geometry the fundamental scale stays Planckian, the TeV scale is a redshift, and the operative bounds become KK-graviton *resonance* searches (first mode ≳ 4–5 TeV depending on k/M̄_Pl) — a constraint on the throat's curvature and IR scale, not a blanket exclusion of a 1.85 TeV *disformal* scale, because M_dis would no longer be the fundamental gravity scale. The cost is real and should be stated: B3b abandons the identification M_* = M_dis that made B3 elegant, and Path B then owes a separate account of what sets M_dis = 1.85 TeV. That is the honest fork: keep the identification and raise M_* above ~6 TeV (which moves R_int and breaks the B1 coincidence), or keep 1.85 TeV and go warped.

## 6. Verdict

v11.4 is the strongest version yet: its verification apparatus is now boring in the best way — everything runs, everything reproduces, the scan is real, the record is honest about the phantom crossing. What remains is one wrong exponent in the section claiming exactness, one PPN formula that still doesn't touch the coupling it tests, and a Path B bridge whose arithmetic is impeccable and whose flat-ADD realization the LHC has already ruled out at the stated scale. Path B is not "closed"; it is, however, now precise enough to be killed or saved by data — which remains this framework's best quality.

---

## 7. Cosmology deep-check: the §3D model against the observational record

*(Added at Calvin's request: a full research pass on the cosmology, beyond recomputing the ODEs. Sources at the end.)*

**7.1 DESI DR2 and the w₀–wₐ plane.** DESI DR2 (2025) fits give, for DESI+CMB: w₀ = −0.42 ± 0.21, wₐ = −1.75 ± 0.58 (3.1σ from ΛCDM); +Pantheon+: w₀ = −0.838 ± 0.055, wₐ = −0.62 (2.8σ); +Union3: −0.667, −1.09 (3.8σ); +DES-Y5: −0.752, −0.86 (4.2σ). Every combination prefers a phantom past crossing to quintessence-like today near z ≈ 0.4. The v11.4 trajectory (w₀ = −0.9142, implied CPL wₐ ≈ −0.10…−0.15) is a textbook Caldwell–Linder thawing model — it sits inside the thawing band for its w₀ (wₐ ∈ [−0.258, −0.086]) — but the DESI centrals lie far outside that band, and w₀ = −0.9142 is ~1.4σ below the Pantheon+ central and ~2.8σ below the DES-Y5/Union3 centrals (one-dimensional; the exact 2-D tension requires the DESI chains). One genuine mitigation: DESI BAO alone under constant-w gives w = −0.916 ± 0.078 — the model's w₀ exactly. The tension is a joint CMB+SN statement, not a BAO statement. **Verdict on "cosmology verified": ❌ as a data claim** — the model is internally integrated but has never been fit, and the joint data currently prefer a trajectory class (crossing) the model has explicitly retired.

**7.2 Stability, by the field's standards.** D_kin = α_K + (3/2)α_B² > 0 and c_s² > 0 are the *necessary background-level* conditions of the Bellini–Sawicki EFT-of-DE formalism; published analyses (EFTCAMB viability priors; Kreisch & Komatsu 2018, who do constrain α_B with Planck+RSD) apply them **on top of** full likelihood fits, alongside M_*² > 0, matter-era sound speed, and tachyonic-mode checks. The model's braiding is small (α_B of order 0.1 or less), comfortably inside the surviving parameter space — with the corollary that its growth signatures are also small. GW170817 (|c_g/c − 1| ≲ 5×10⁻¹⁶, Ezquiaga & Zumalacárregui) eliminates G₄,ₓ ≠ 0 and non-constant G₅; **the model's sector (G₄ const, G₅ = 0, G₂ + G₃(X)) is exactly the surviving luminal subclass — ✅ this part of the framework is on solid published ground.** The 27-run scan is a legitimate viability check; it is not, by itself, the standard test.

**7.3 The early universe is uncomputed — ❓.** Nothing integrates the model back past z = 3. A frozen thawing field would be negligible at BBN (~10⁻³⁵), but the model does not guarantee frozen early behaviour: the X³ term dominates at large X, and the exponential potential admits tracking/kination regimes that would collide with the early-dark-energy bounds (persistent Ω_e ≲ 0.04–0.06, Planck-era; N_eff = 2.99 ± 0.17 caps extra density at BBN at a few percent). One checked point in the model's favour: at large X its pre-braiding sound speed tends to c_s² → (1 + 3c₂X²)/(1 + 15c₂X²) → 1/5 — finite and positive for α₂ > 0. The obligation is concrete: extend the solver and report Ω_ψ(z_BBN) and Ω_ψ(z_rec).

**7.4 Growth of structure — ❓.** No version computes μ, Σ, or fσ₈. Generic kinetic braiding *enhances* growth at fixed Ω_m, and with α_M = 0 this model lacks the usual compensating lever. The S₈ landscape is itself moving (Planck 0.832 ± 0.013; KiDS-Legacy 2025 ≈ 0.815 — tension largely gone; DES-Y6 still ~2.5σ low in recent compilations), so there may be little left to explain — but the model currently makes no growth prediction at all.

**7.5 Phantom crossing, the literature position.** Vikman's 2005 no-go bars stable crossing in single-field P(φ, X); Deffayet et al. (2010) showed braiding can cross stably; the current literature is genuinely unsettled, with 2025–26 claims on both sides. Note for this model: because it carries a potential V(ψ), it is only *softly* shift-symmetric — the class where crossing is least controversial. The crossing literature therefore does not threaten the model's consistency; it threatens its *fit*, since the data currently lean toward the crossing the model gave up for stability. That trade may yet prove right — DESI's preference is 2.8–4.2σ depending on the supernova set, not a discovery — but it should be argued in the paper, not left implicit.

**7.6 MOND cosmology — ❌ not attempted.** Nothing in G₂/G₃/G₄ contains a₀; the cosmology is CDM + quintessence-braiding dark energy. The standing problems conceded in earlier drafts — CMB acoustic peak ratios (the third peak needs a dark-matter-like component at recombination), the Bullet Cluster lensing offset, the residual cluster missing mass — receive no mechanism here: no CDM replacement at recombination, no cluster-scale lensing offset. The galaxy-scale and cosmology sectors remain disconnected, and the cosmology cannot be cited as support for the MOND side of the framework.

---

## Sources

- ATLAS Collaboration, mono-jet + missing transverse momentum, 139 fb⁻¹ at 13 TeV, PRD 103, 112006 (2021) — ADD limits M_D > 11.2 TeV (n = 2) to 5.9 TeV (n = 6)
- Particle Data Group, "Extra Dimensions" review (rev. Aug 2023) — SN1987A M_D > 27 (2.4) TeV for δ = 2 (3); neutron-star heating bounds — https://pdg.lbl.gov/2023/reviews/rpp2023-rev-extra-dimensions.pdf
- Hannestad & Raffelt, PRD 67, 125008 (2003) — supernova/neutron-star KK graviton limits and their steep dimension dependence
- Angeli & Marinova, ADNDT 99 (2013) — nuclear charge radii (the deferred u_E rung)
- DESI Collaboration, DR2 results (arXiv:2503.14738, 2025) — w₀–wₐ fits: +CMB (−0.42 ± 0.21, −1.75 ± 0.58, 3.1σ), +Pantheon+ (−0.838 ± 0.055, −0.62, 2.8σ), +Union3 (−0.667, −1.09, 3.8σ), +DES-Y5 (−0.752, −0.86, 4.2σ); phantom crossing near z ≈ 0.4
- Planck Collaboration VI (2020) — w₀ = −1.03 ± 0.03 (with BAO+SN), N_eff = 2.99 ± 0.17, S₈ = 0.832 ± 0.013; ACT DR6 — no early dark energy, f_EDE < 0.12 (95%)
- Ezquiaga & Zumalacárregui (2017) — GW170817 bound |c_g/c − 1| ≲ 5×10⁻¹⁶ and the surviving Horndeski subclass; Bellini & Sawicki (2014) — the α-function formalism (D_kin = α_K + (3/2)α_B²); Kreisch & Komatsu (2018) — Planck+RSD constraints on braiding
- Vikman (2005) — phantom-crossing no-go for P(φ, X); Deffayet et al. (2010) — stable crossing in kinetic braiding; Caldwell & Linder (2005) — the thawing band in the w–w′ plane
- Doran & Robbers (2006) and Planck-era early-DE analyses — persistent early dark energy fraction Ω_e ≲ 0.04–0.06

*Working files: verifier extracted verbatim (`pv_v11_4_verifier.py`, `verifier-output.txt`), grid-minimum diagnostics and independent algebra checks (`audit-checks.txt`), this folder. Prior checks: v10.3, Sm⁺ GKP proposal, v11.0, v11.2, v11.3 — all delivered and emailed to the author Dec 15, 2026.*
