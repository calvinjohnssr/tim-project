# Fact-Check: "Eliminating Quadratic Field-Shift Degeneracy to Test Vacuum Refractive Nonlinearity via 3-Transition Co-Trapped Sm⁺ Optical Spectroscopy" — Experimental Proposal, Version 10.3 (Dec 15, 2026)

**Prepared for:** Calvin Lee Johns Sr. — independent check, nothing sent to the author
**Document checked:** `Sm_Plus_GKP_Proposal_v10.3.md` (8,543 bytes, complete — abstract through §5 falsifiability criteria), received Dec 15, 2026
**Method:** every formula recomputed from CODATA values; the proposal's central algebraic claim tested with an explicit numerical counterexample; every literature claim, nuclear datum, and spectroscopy claim checked against the published record (NIST ASD, Angeli & Marinova 2013, and the Yb/Ca King-plot papers the abstract cites). This proposal is the standalone expansion of §6 of the Version 10.3 theory paper checked earlier today; findings that carry over are marked *(carried over)*.

---

## Bottom line

**No — this proposal does not solve the problem it sets itself, and its formulas do not produce its predictions.** The experimental *idea* remains legitimate: samarium's N = 88→90 shape transition is real, the three NIST levels are real, and generalized King plots are a real, active technique. But the document's three load-bearing claims each fail:

1. **The predicted signal fails the paper's own formula by ~7.3 million times** *(carried over)*. Δν = (2Δu_E/M_dis⁴)·ν₀ with M_dis = 1.85 TeV gives **1.26×10⁻⁵ Hz**, not −92.28 Hz.
2. **The "Null Standard Model Theorem" is false, and now disproven by explicit counterexample, not just in principle.** I built the proposal's exact 3×3 mass-normalized matrix from pure Standard Model inputs — no new physics anywhere — and its determinant is **1.27×10³⁴, not zero** (§3 below).
3. **The design is too small to do the job even if the algebra were right.** The 3-transition × 3-pair system has 9 measurements against 12 Standard Model unknowns (11 after the one rescaling redundancy) — it is *underdetermined*. There is no residual left to measure. The published minimum for eliminating even **one** higher-order SM term is 3 transitions × **4** isotope pairs (Ono et al., PRX 2022) — and samarium has a fifth spin-0 isotope, ¹⁴⁴Sm, that the proposal doesn't use.

On top of that, the proposal's own isotope table contradicts measurement: its "equivalent radius" *shrinks* from ¹⁴⁸Sm to ¹⁵⁴Sm, while the measured charge radii **grow** (5.0042 → 5.1053 fm, Angeli & Marinova). And the known Standard Model structure in this very element — a documented 32 MHz King-plot anomaly in samarium from 1979 — is ~350,000× larger than the 92 Hz signal the proposal claims to isolate, and is never mentioned.

### Scorecard — 22 claims

| Verdict | Count |
|---|---|
| ✅ Holds up | 4 |
| 🟡 Partly | 7 |
| ❌ Doesn't hold up | 8 |
| ❓ Can't verify | 3 |

---

## 1. The claims that hold up — credit where due

1. **The isotope-shift expansion with a quadratic term** (§1: δν = K δμ + F δ⟨r²⟩ + G(δ⟨r²⟩)² + BSM) is the standard parametrization used by the field.
2. **The two-transition degeneracy problem is real.** In ordinary King plots the quadratic field shift genuinely mimics a new-physics signal and is the named suspect in Counts et al. 2020 (Yb⁺). The motivation is honestly stated.
3. **The NIST data are exact.** Levels 7524.86 / 8578.70 / 9410.00 cm⁻¹, wavelengths 1328.928 / 1165.678 / 1062.699 nm, frequencies 225.590 / 257.183 / 282.105 THz — all verified against NIST ASD. The β₂ deformations (0.142/0.193/0.306/0.341) and the reality of the N = 88→90 shape transition are standard.
4. **The matrix factorization in §3 is algebraically correct** as a factorization: **M** = **A·B** with **A** = (K, F, G) columns and **B** the nuclear rows. The error is not here — it is in what the paper claims follows from it.

## 2. The signal still fails its own formula ❌ *(carried over)*

§1/Abstract: ΔK_EM = 2u_E/M_dis⁴, Δu_E = +0.68×10³¹ Pa across ¹⁵⁰Sm→¹⁵²Sm, M_dis = 1.85 TeV → claimed kinks −92.28 / −105.20 / −115.40 Hz.

Recomputed: M_dis⁴ as an energy density = 2.44×10⁵⁰ Pa, so ΔK = 5.57×10⁻²⁰ and Δν_α = **1.26×10⁻⁵ Hz**. The printed numbers are **7.3×10⁶ times larger** than the formula produces, and all three are exactly proportional to ν₀ (ratio 4.091×10⁻¹³ each) — they were generated from one assumed fractional shift, not calculated per-line. Reaching −92.28 Hz requires M_dis ≈ 35.5 GeV. Every significance figure in the paper (130σ, 180σ, 210σ, 230σ) is a multiple of a signal the stated model does not predict.

## 3. The "Null Standard Model Theorem" — numerical counterexample ❌

The proposal claims ζ_GKP = det(**M**) = 0 "identically" for any pure-SM combination because the SM has "rank ≤ 3." That confuses the size of a square matrix with its rank: a 3×3 matrix of rank 3 has a **nonzero** determinant — that is what rank 3 means. Since **M** = **A·B**, det(**M**) = det(**A**)·det(**B**), generically nonzero.

This is not just an argument — I ran it. Feeding the proposal's own construction plausible pure-SM constants (K, F, G per line) and realistic δ⟨r²⟩ values with the shape-transition step at ¹⁵⁰→¹⁵²:

- Pure-SM mass-normalized matrix **M** comes out **full rank (rank 3)**
- **det(M) = 1.27×10³⁴ ≠ 0**
- det(**A**)·det(**B**) reproduces det(**M**) exactly, confirming the factorization — and the non-cancellation

So a nonzero ζ_GKP is what the Standard Model *generically predicts* in this construction. It cannot, by itself, signal new physics. (Full script and output: `computations.py` / `computations.txt` in the working folder.)

## 4. The counting problem: the design has no testable residual ❌

- Data: 3 transitions × 3 isotope pairs = **9 numbers**.
- SM unknowns: K_i, F_i, G_i = 9 electronic constants, **plus the 3 nuclear values δ⟨r²⟩⁽ʲ⁾ themselves** = **12 unknowns** (11 after the rescaling redundancy x→λx). **Underdetermined by 2.** Infinitely many pure-SM parameter sets fit any 9 measurements exactly, so no residual exists to attribute to new physics.
- Even if the radii were imported as "known," 9 equations vs 9 unknowns is *exactly* determined — the SM fit is perfect by construction and a BSM residual is unidentifiable, not measured.
- The field's actual minimum (Berengut et al.; Ono et al., PRX 12, 021033 (2022), Yb): **3 transitions × 4 isotope pairs** (5 isotopes) eliminates exactly **one** higher-order SM source — and Ono still found a 3σ residual afterward, i.e. at least two higher-order sources were present. Eliminating the quadratic shift *plus* second-order mass shift *plus* nuclear polarization data-driven would take ~5 transitions, or else those terms must be calculated and subtracted (the Ca¹⁴⁺ strategy, feasible only in few-electron systems — not in Sm⁺ with its open 4f shell).
- Samarium offers the missing data and the proposal leaves it on the table: **¹⁴⁴Sm (I = 0, 3.07% abundance)** would supply the 4th pair.

## 5. The Standard Model spoilers the proposal never estimates ❌

The claim "annihilates all SM shifts… without relying on nuclear structure models" ignores the documented list of SM nonlinearity sources, none of which live in the {1, δ⟨r²⟩, (δ⟨r²⟩)²} span:

- **δ⟨r⁴⟩ / Seltzer higher moments** — this is what *explained* the big Yb nonlinearity (Hur et al. 2022: the 240σ trend is a Standard Model 4th-moment effect, reproduced by nuclear DFT).
- **Nuclear polarization** — the Ca papers' designated remaining explanation for their ~10³σ nonlinearity (Door et al., PRL 134, 233002 (2025)); Flambaum–Geddes–Viatkina showed it can significantly bend King plots.
- **Second-order mass shift** — with nuclear polarization, one of the two *dominant* nonlinearity sources in state-of-the-art Ca calculations (PRA 108, 022802 (2023)).
- **Samarium's own record:** Griffith et al. (1979) measured a **32 MHz** King-plot deviation in Sm I for the ¹⁵⁴Sm–¹⁵²Sm pair — later traced largely to level mixing (second-order isotope-shift perturbation). Documented SM structure in this element is ~3.5×10⁵ times the claimed 92 Hz kink. A proposal to find a 92 Hz effect in samarium that never mentions the 32 MHz one has not done its homework.

Scale check: raw Sm isotope shifts run hundreds of MHz per pair, ~GHz across the chain. The kink is ~4×10⁻⁸ of the raw signal. The claimed cancellation would have to hold to ~1 part in 10⁷–10⁸ against all the terms above. Nothing in the document estimates any of them.

## 6. The isotope table contradicts the measured radii ❌ / 🟡

- Proposal's R_eq: 6.063 → 5.988 → 5.786 → 5.740 fm — *decreasing* with A.
- Measured rms charge radii (Angeli & Marinova 2013): **5.0042 → 5.0387 → 5.0819 → 5.1053 fm — increasing**, as they must: adding neutrons and deforming the nucleus grows the charge distribution. The proposal's trend is backwards, and since its u_E column is built from R_eq (u_E rises *because* R falls), the Coulomb-energy densities — including the headline Δu_E = 0.68×10³¹ Pa — inherit the error. (The subtraction 3.75 − 3.07 = 0.68 is internally consistent; the inputs are not.)
- The real δ⟨r²⟩ steps (Angeli & Marinova): ¹⁴⁸→¹⁵⁰: 0.3041 fm²; **¹⁵⁰→¹⁵²: 0.4253 fm² (the largest — the shape snap)**; ¹⁵²→¹⁵⁴: 0.2313 fm². The physics motivation (biggest radius step at the transition) is genuinely right; the table's numbers are not the measured ones.
- "All four **stable** even-even isotopes" 🟡: I = 0 for all four is correct, but **¹⁴⁸Sm is radioactive** (α decay, t½ ≈ 6–7×10¹⁵ yr — primordial, harmless in a trap, but not stable). Abundances (¹⁴⁸Sm 11.25%, ¹⁵⁰Sm 7.37%) also mean loading/enrichment is a real experimental issue the proposal never addresses.

## 7. The abstract's "85σ–1000σ" 🟡

Both numbers exist in the literature, but not as advertised:

- **85σ** is Ishiyama et al. 2025 — in **neutral Yb** (3D generalized King plot), not Yb⁺.
- **~1000σ** is Door et al. 2025 in calcium (Ca¹⁴⁺/Ca⁺, PRL 134, 233002) — quoted in the paper as ~10³σ, so "exceeding 1000σ" overstates the ceiling; nothing published exceeds it.
- The framing "searches are stalled" misrepresents all four papers: the big nonlinearities are **mostly explained by the Standard Model** (δ⟨r⁴⟩ for Yb; nuclear polarization the leading suspect for Ca) and are used to *bound* new physics, not evidence of it. The field is not stalled — it is publishing exactly the eliminations this proposal claims are impossible without it (Ono 2022 eliminated the quadratic shift in Yb).

## 8. The experimental plan: plausible techniques, unmeasured foundations 🟡 / ❓

- **QPN arithmetic is fine** 🟡: at τ_R = 200 ms, the single-ion quantum-projection-noise limit over 10⁴ s is ~4–8 mHz, so "<0.3 Hz" is conservative — *if* the upper states live ≫200 ms and readout is near-ideal.
- **But nothing about these levels is measured.** The three 5d levels are parity-metastable in principle (E1 to the 6s ground state is parity-forbidden), yet **no radiative lifetime has ever been published for any of them**; published Sm II lifetimes cover different (odd-parity) levels entirely. Ramsey interrogation at 200 ms is a bet on an unmeasured number.
- **Sm⁺ has never been laser-cooled, never run as a clock, and never measured below MHz precision.** All precision Sm II spectroscopy on record is fast-ion-beam work at ~15–90 MHz accuracy (Villemoes et al. 1995). There is no demonstrated cycling transition or cooling scheme for Sm⁺; the quantum-logic co-trapping design is borrowed from Al⁺, which had decades of spectroscopy behind it. The real samarium clock proposals in the literature are for **highly charged ions (Sm¹⁰⁺, Sm¹⁵⁺)** — theory papers, no experiments.
- **The error budget (<0.50 Hz total)** ❓: each line uses a real technique (cryogenic BBR suppression, 3-axis quadrupole averaging), but every number is asserted for an ion species and level set where the relevant moments (quadrupole moments of the 5d states, branching, Zeeman sensitivities) are unmeasured. It is a budget for an experiment whose input constants don't exist yet.
- **Internal inconsistency** ❌: the abstract claims ">130σ," §4 claims >180σ / >210σ / >230σ. §4's figures match the stated 0.5 Hz budget (92.28/0.5 = 185); the abstract's 130σ matches nothing in the document.
- **Inherited, unsourced** ❓ *(carried over)*: "exact shift symmetry eliminates static Yukawa fifth forces (F₅th/F_grav ~ 10⁻²²)" — asserted, no derivation or citation, same as in the theory paper.
- **Falsification threshold** 🟡: the M_dis scaling (null 1.5 Hz ↔ 5.2 TeV) is internally consistent M⁻⁴ arithmetic (recomputed: 5.18 TeV) — but it inherits the wrong normalization from §2, so as a statement about the stated model it does not follow: with the model's own formula, even M_dis = 1.85 TeV predicts an effect 60,000× below the 1.5 Hz null threshold, so a null result would "rule out" nothing the formula actually predicts, and a positive 92 Hz result would contradict the formula, not confirm it.

## 9. Does it "solve everything"?

No — and this document doesn't even claim the scope the question implies. It is a single-experiment proposal testing one coupling of the v10.3 framework. Judged on its own terms, it fails three ways: the signal doesn't come out of its own formula, the cancellation theorem is disproven by counterexample, and the 3×3 design is mathematically too small to isolate anything — before reaching the practical gaps (backwards radii, unmeasured lifetimes, an ion that has never been cooled or clocked). The genuinely good bones are the same as in the theory paper: a real isotope chain, a real shape transition, real NIST levels, and falsification thresholds stated in advance.

**What would fix it:** (1) correct the kink arithmetic and republish the prediction the formula actually makes; (2) withdraw the "theorem" and do what the field does — add ¹⁴⁴Sm for a 4th pair and treat the determinant as a fit residual with errors, not an identity; (3) replace the R_eq table with the measured Angeli & Marinova radii and rebuild u_E from them; (4) estimate the δ⟨r⁴⟩, nuclear-polarization, and second-order-mass-shift terms for Sm, or state honestly that they are uncalculated; (5) measure or calculate the 5d lifetimes before quoting a Ramsey time; (6) fix the abstract's σ figure.

---

## Sources

- NIST ASD Sm II levels — https://pml.nist.gov/PhysRefData/Handbook/Tables/samariumtable6.htm
- Angeli & Marinova, *At. Data Nucl. Data Tables* 99 (2013) 69–95 (charge radii) — https://web-wp.archive.org/web/20251109101728/http://aculina.jinr.ru/grigorenko/nuclei/angeli_marinova_2014_adndt_charge_radii.pdf
- Counts et al., PRL 125, 123002 (2020) (Yb⁺ 3σ) — https://arxiv.org/abs/2004.11383
- Hur et al., PRL 128, 163201 (2022) (Yb 240σ, δ⟨r⁴⟩ explanation) — https://arxiv.org/abs/2201.03578
- Ono et al., PRX 12, 021033 (2022) (3-transition GKP, quadratic-shift elimination) — https://journals.aps.org/prx/abstract/10.1103/PhysRevX.12.021033
- Berengut et al., PRResearch 2, 043444 (2020) (GKP counting) — https://journals.aps.org/prresearch/abstract/10.1103/PhysRevResearch.2.043444
- Ishiyama et al. (2025) (neutral Yb 3D-GKP, 85σ) — https://arxiv.org/html/2505.04154v1
- Door et al., PRL 134, 233002 (2025) (Ca ~10³σ, nuclear polarization) — https://journals.aps.org/prl/pdf/10.1103/PhysRevLett.134.233002
- Door et al., PRL 134, 063002 (2025) (quartic charge moment in Yb) — https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.134.063002
- PRA 108, 022802 (2023) (second-order mass shift + nuclear polarization dominant in Ca) — https://journals.aps.org/pra/abstract/10.1103/PhysRevA.108.022802
- Flambaum, Geddes & Viatkina, PRA 97, 032510 (2018) (nuclear polarizability bends King plots) — https://arxiv.org/pdf/1709.00600
- Villemoes et al., PRA 51, 2838 (1995) (Sm II beam spectroscopy, MHz precision) — https://harvest.aps.org:443/v2/journals/articles/10.1103/PhysRevA.51.2838/fulltext
- Griffith et al., J. Phys. B 12, L1 (1979) (Sm 32 MHz King-plot anomaly) — https://iopscience.iop.org/article/10.1088/0022-3700/12/1/001
- Allehabi, Dzuba & Flambaum (2024) (Sm¹⁰⁺ HCI clock/King-plot proposal) — https://arxiv.org/pdf/2404.00854
- Isotopes of samarium (¹⁴⁸Sm α half-life, abundances) — https://ptable.com/wiki/en/Isotopes_of_samarium

*Recomputation script and output: `computations.py`, `computations.txt` (this folder). Companion check: the Version 10.3 theory paper report (`report-v103.md`), delivered and emailed to the author Dec 15, 2026.*
