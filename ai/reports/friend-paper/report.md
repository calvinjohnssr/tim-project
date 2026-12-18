# Independent Fact-Check

## "The Superfluid Pressure & Geometric Knot Model of Space-Time (Version 7.5 Final)" — Tim Brown

**Independent fact-check prepared for Calvin Johns — December 11, 2026**

**Basis of this report:** the complete Version 7.5 Final document, received as the attachment `Superfluid_Knot_Model_v7_5.txt` (21,514 bytes, ending "END OF DOCUMENT — VERSION 7.5 FINAL"). Every formula, number, named experiment, date, and factual assertion in the complete text was checked — §1 through §9.4, line by line. *Methods note: an earlier draft of this check was prepared from a truncated email-body copy of the paper; at Calvin's direction that draft was discarded and its conclusions withdrawn. This report is a single, fresh assessment of the complete document only.*

**Verdicts used:** **HOLDS UP** (matches published data/theory) · **PARTLY** (partly right, or a right number with a wrong or borrowed reason) · **DOESN'T HOLD UP** (contradicted by data, by established theory, or by the paper itself) · **CAN'T BE VERIFIED** (nothing given that could be checked — no data, no code, no derivation, or too vague to test).

---

## Methods — what was actually consulted

Tim's own test, in his texts to Calvin, was: *"put it in your most advanced AI and test it against the current standard model of physics and see which one is better."* That is exactly what was done — except that an AI's say-so is not a test, so every check below is mechanical: recompute the arithmetic from the paper's own formulas, and look the constants up in the databases physicists actually use.

**Databases and primary sources used (all opened during this check):**

- **Particle Data Group (PDG), *Review of Particle Physics* (2026 edition, live at pdg.lbl.gov)** — particle masses, widths, lifetimes, quark masses, LEP exclusion limits.
- **NIST / CODATA 2022** (physics.nist.gov) — the fine-structure constant and fundamental constants.
- **arXiv & NASA ADS literature** — the peer-reviewed papers cited throughout. (The ADS web interface returned no readable text to this reader; papers were read via arXiv and publisher pages instead. Noted here rather than skipped silently.)
- **ESA Gaia mission pages & the Gaia DR4 "Content and Properties" release paper** — DR3/DR4 release dates, catalogue contents, binary counts.
- **CERN / CMS publications** — the 2026 CMS dijet contact-interaction analysis (CMS-EXO-24-011).
- **Planck Legacy Archive (pla.esac.esa.int) & Planck published values** — H₀, CMB acoustic-scale results.
- **Fermilab Muon g−2 (final 2025 result) & the Muon g−2 Theory Initiative 2025 White Paper** — via Fermilab/APS reporting.
- **LIGO / GW Open Science Center (gwosc.org)** — gravitational-wave results.
- **Journals & publishers** — *The Astrophysical Journal*, *MNRAS* (Oxford Academic), *Physics Letters B*, NRAO lens pages, IOP.

**Recomputation:** every checkable number was recomputed with an independent script, preserved with this report as `computations.py` / `computations.txt` and summarized in Appendix A.

---

## The bottom line, up top

Tim, the effort is real and parts of the homework are genuinely good. The knot mathematics quoted in §6 is real published mathematics. Several famous measured numbers are copied accurately. The paper even gets a very current fact right: Gaia DR4 really was released on December 2, 2026, nine days before this check.

But the paper's central claim — a **zero-parameter** derivation of gravity, time, the particle spectrum, and α that **beats the Standard Model** — **does not hold up**, for reasons that can each be shown with numbers:

1. **The flagship constant is wrong by the standards of the field it challenges.** The model's α⁻¹ = 137.1745; the measured value is 137.035999177, known to ten decimal places. The miss is ~**6.3 million experimental error bars**, and the paper closes it with an admitted after-the-fact patch ("0.10% core elastic compression") — in a paper titled *Zero-Parameter*.
2. **Where the paper matches relativity, it is because relativity was pasted in.** The master clock formula *is* Einstein's factor √(1 − 2GM/rc² − v²/c²) with a pressure label on it. GPS, Mercury, and light-bending then "come out right" the way an answer key comes out right when it's copied into the exam.
3. **Where the paper predicts something new, it is wrong or excluded.** Its mass ladder predicts a fourth charged lepton at 10.3 GeV; LEP excluded any such particle below ~100 GeV. Its own muon g−2 value sits ~3,300 error bars from Fermilab's final measurement — while the actual Standard Model prediction (2025) agrees with that measurement to 0.6 error bars.
4. **The newest section (§9.4) repeats the pattern.** The Gaia DR4 release date is right, but the "22.8M physical binaries" mislabels the catalogue, the claimed boost range "γ ~ 1.32–2.07" appears in no published paper, the boosts quoted are 2023–2026 **DR3** results attributed to a nine-day-old DR4, and the lensing numbers (0.3954″ / 0.3943″) match neither named lens system — and don't even subtract to the paper's own claimed difference.
5. **Most of the framework is prior art, uncredited.** Superfluid vacuum (Volovik), superfluid dark matter (Berezhiani–Khoury), gravity from thermodynamics (Jacobson), the inward "river" of space (Painlevé–Gullstrand, 1921), the optical metric (Gordon, 1923), Schwinger's α/2π (1948), Kelvin's vortex atoms (1867) and Kelvin waves (1880). Standing on published work is normal science; presenting it as a new unified theory is not.
6. **"Gemini verified it" is not verification.** The paper was assembled with an AI that also graded it ("All Verified," "99.9% match"). A chatbot will produce that table whether the numbers are right or not — in this paper, both kinds sit side by side, formatted identically. Verification is what this report does instead: arithmetic, databases, and error bars.

**Scoreboard: 58 distinct claims checked — 9 hold up, 22 are partly right, 17 don't hold up, 10 can't be verified.** The holds are almost all accurate *quotations* of other people's results. Every load-bearing *derivation* fails at the precision the field works at.

---

## 1. How to read this report

- **Error bar / "sigma" (σ):** every measurement carries a margin. Physicists state it in sigmas. 5σ is the "we're sure" line. A prediction thousands or millions of sigmas away is not "close" — it is wrong, even if the percent difference looks tiny. Several quantities here (α, electron g−2) are among the most precisely measured numbers in all of science, so percent-grading ("99.9% match") badly misleads.
- **Predicted vs. fitted vs. quoted:** a *prediction* is produced before looking at the answer; a *fit* inserts the answer as an input; a *quotation* copies a published result. Only the first tests a theory. This report tags which is which.
- **Prior art:** an idea published earlier by someone else. Using it is fine; claiming it as new is not.

Each claim gets: **what the paper says → what the check found → verdict → one plain-English line.**

---

## 2. Scoreboard — every claim, one line each

| # | Claim (paper section) | Compared against | Verdict |
|---|---|---|---|
| 1 | Space is a high-pressure elastic superfluid; no drag below a critical speed (§1.1) | Lab superfluids; Volovik's superfluid vacuum | CAN'T BE VERIFIED as stated — a postulate whose later numbers contradict it (see #11) |
| 2 | Gravity is pressure pushing matter toward low-pressure sinks (§1.2) | GR; river model (1921) | PARTLY — a known re-description of Einstein, not a new mechanism; no force law derived |
| 3 | Time is local fluid pressure; time stops at zero pressure (§1.3) | GR clock effects | PARTLY — relativity's results renamed; the only formula given is relativity's |
| 4 | Photons = corkscrew waves; leptons = trefoil knots; quarks = Borromean braids (§1.4) | Standard Model spectrum | CAN'T BE VERIFIED — a picture; no computed energy is ever compared to a measured mass |
| 5 | The four-part "master fluid equation" system (§2) | Gross–Pitaevskii / Madelung fluid theory | DOESN'T HOLD UP as a working theory — real borrowed terms collaged; key symbols undefined; nothing is ever derived from it |
| 6 | Sound-speed lock c_s = c/√3 via B = μ/3 (§2) | ΛCDM early-universe plasma | PARTLY — c/√3 is real textbook physics; the B = μ/3 route is asserted, and a fluid with shear stiffness is a contradiction in terms |
| 7 | Time-signature lock τ = t₀√(P_local/P₀) (§2, §3.1) | GR + SR | PARTLY — internally consistent, but it is relativity's formula relabeled |
| 8 | Solar pressure drop 4.2412 ppm → clock effect 2.1206 ppm (§3.1) | GR solar redshift | PARTLY — right ballpark; the paper's own formula with standard solar constants gives 4.2451 → 2.1226 ppm |
| 9 | At v = c and at the horizon P = 0, time stops; knot crystal avoids singularities (§3.2) | GR; Hawking radiation | PARTLY — the limits are relativity's, true by construction; the "crystal" core is asserted, not shown |
| 10 | Subatomic particles oscillate at ~10²⁰–10²⁴ Hz (§3.1) | Compton frequencies (PDG masses) | PARTLY — right ballpark (electron 1.24×10²⁰ Hz, proton 2.27×10²³ Hz), but it does no work in any derivation |
| 11 | Landau critical velocity v_L = c, so laboratories feel zero drag (§4.1) | Landau criterion; the paper's own §2 | DOESN'T HOLD UP — the paper's own sound speed (c/√3) caps v_L below c (Conflict C3); in real superfluid helium v_L ≈ 58 m/s |
| 12 | Vortex threshold Ω_c ≈ 10⁻³⁵ rad/s; galaxies exceed it by 10¹⁹ (§4.2) | Feynman–Onsager vortex law | CAN'T BE VERIFIED — Ω_c needs m_bit and a₀, never given values anywhere |
| 13 | Earth moves at ~30 km/s = 0.01% of c (§4.1) | Measured orbital speed 29.78 km/s | HOLDS UP — correct |
| 14 | Electromagnetism is a 90° elastic twist of the medium (§5.1) | Maxwell/QED | DOESN'T HOLD UP as a derivation — an analogy; Maxwell's equations never come out of it |
| 15 | Entanglement is a shared vortex filament fixing both particles instantly (§5.2) | Bell tests; no-signaling theorem | DOESN'T HOLD UP as an explanation — reproduces no Bell-test numbers; never addresses no-signaling |
| 16 | Knot ropelengths 16.374 / 21.17 / 23.55 / 28.30 (§6.1) | Published tight-knot tables | HOLDS UP (as mathematics) — the real published values, within numerical noise |
| 17 | Mass ∝ (L/R)^(4/3); the 6₁ ratio 2.07 "matches" the down/up quark ratio 2.16 (§6.1) | PDG quark masses | PARTLY — arithmetic right; the "match" is 4.2% off, and no particle mass is ever actually computed from the scaling |
| 18 | Trefoil writhe Wr = 3 → Berry phase π → spin-½ (§6.2) | Published knot geometry; SU(2) | DOESN'T HOLD UP — the real ideal-trefoil writhe is ≈ 3.41, which breaks the paper's own phase argument |
| 19 | α_geom⁻¹ = (8π/3)(16.374) = 137.1745 (§6.3) | CODATA 2022: 137.035999177 | DOESN'T HOLD UP — arithmetic correct; result is 0.1011% off, ≈ 6.3 million error bars |
| 20 | Muon from the ladder: 105.655 MeV, "99.997% match" (§6.3) | PDG: 105.6583755 MeV | PARTLY — close in percent, ~1,470 error bars away, and only lands there using the wrong α |
| 21 | Tau from the ladder: 1,787.96 MeV, "99.38% match" (§6.3) | PDG: 1,776.86 MeV | DOESN'T HOLD UP — 11.1 MeV high, ~93 error bars |
| 22 | A 4th lepton at 10,304.63 MeV "snaps apart" at a cavitation floor (§6.3) | LEP exclusions (PDG) | DOESN'T HOLD UP — LEP excluded such a particle below ~100,000 MeV; the cavitation rescue is never calculated |
| 23 | The 6₁ knot also "matches heavy meson/glueball spectra" (§6.1) | PDG / lattice QCD spectra | CAN'T BE VERIFIED — no meson or glueball number is ever produced to compare |
| 24 | Charge = knot handedness; annihilation = knots untying (§7.1) | QED | CAN'T BE VERIFIED — qualitative picture; Coulomb's 1/r² law is claimed, not derived |
| 25 | a_e = 0.00116024, "99.95% match" (§7.1) | QED vs experiment | PARTLY — it is Schwinger's 1948 α/(2π) with the wrong α; ~4.5 million error bars off; the printed Biot–Savart integral is never evaluated |
| 26 | a_μ: torsion adds +6.2×10⁻⁶, "matching Fermilab 0.001165920705" (§7.1) | Fermilab final (2025); SM 2025 prediction | DOESN'T HOLD UP — the paper's own addition gives 0.00116644; its §9.1 value 0.0011664 is ~3,300 error bars from measurement |
| 27 | Parity violation from "kinematic helicity" (§7.2) | Standard Model weak force | DOESN'T HOLD UP as a derivation — renames the known left-handedness; produces no W mass, no G_F |
| 28 | A WKB integral derives G_F and the neutron lifetime 878.4 s (§7.2) | PDG neutron data | DOESN'T HOLD UP as a derivation — the integral is never evaluated; 878.4 s is the published bottle value, quoted; and it is the mean lifetime, not the "half-life" the paper calls it (half-life ≈ 609 s) |
| 29 | Q_β = 0.7823 MeV (§7.2) | PDG masses | HOLDS UP as a number — but computed from PDG particle masses, not from knots |
| 30 | Neutrino flavors = Kelvin-wave modes m = 1, 2, 3 → PMNS oscillations (§7.2) | Measured oscillation parameters | DOESN'T HOLD UP — produces none of the measured numbers (two Δm² values, three mixing angles) |
| 31 | Healing length ξ₀ ≤ 10⁻²¹ m, matching "CMS 2026 dijet bounds < 10⁻²⁰ m" (§7.3) | CMS-EXO-24-011 (2026) | PARTLY — the CMS paper is real and its limits do correspond to ~0.5–1.2×10⁻²⁰ m; but they bound quark substructure — they do not detect a fluid, and the same data fit standard physics |
| 32 | String tension σ ≈ 1 GeV/fm (§7.3) | QCD | HOLDS UP — the real QCD value (quoted, not derived) |
| 33 | Gravitational waves are transverse shear waves at c, "matching LIGO waveforms" (§7.4) | LIGO/Virgo (GWOSC) | PARTLY — the speed matches (measured to 1 part in 10¹⁵); no waveform or polarization is ever computed |
| 34 | Galaxy rotation: v = √(GM/r + v_vortex²), flat at ~220 km/s "without dark matter" (§8.1) | MOND; superfluid DM; ΛCDM | DOESN'T HOLD UP as a prediction — v_vortex = 220 km/s is inserted by hand and *is* the observed answer; the logarithmic-EOS superfluid idea is 2015 prior art |
| 35 | Milky Way at 50 kpc: 231.4 km/s vs 71.8 Newtonian (§9.1) | Gaia-era rotation curves | PARTLY — the arithmetic √(71.8² + 220²) = 231.4 checks; both inputs are chosen, not derived |
| 36 | The universe is a pocket in a tidal stream between two mega-black holes (§8.2) | Any observable | CAN'T BE VERIFIED — no observable consequence is computed |
| 37 | Baryon asymmetry from ambient helicity, "no ad-hoc CP violation needed" (§8.2) | Measured n_B/n_γ ≈ 6×10⁻¹⁰; Sakharov conditions | CAN'T BE VERIFIED — the measured value is never produced |
| 38 | CMB acoustic peaks from sound at c/√3 (§8.2) | Planck / ΛCDM peak fit | PARTLY — c/√3 is the textbook plasma sound speed (minus the baryon correction the paper omits); the full peak pattern is a precision ΛCDM fit, not an output of this model |
| 39 | Hubble tension "~67.4 vs ~73.5" explained by stream stretching (§8.2) | Planck 67.4 ± 0.5; SH0ES 73.04 ± 1.04 | PARTLY — 67.4 is Planck's real value; SH0ES published 73.04, not 73.5; the model computes no expansion rate in any direction |
| 40 | Sky axis 1: expansion axis (280°, −15°), ~9% variation (§8.2) | Migkas et al. 2021 | HOLDS UP as a quotation — exact, including the 9% |
| 41 | Sky axis 2: spin dipole (174.6°, +4.8°) (§8.2) | Shamir's published axes | CAN'T BE VERIFIED — matches no published table found; Shamir's axes are published in equatorial coordinates and convert to ≈ (98°, +10°); his results are also contested |
| 42 | Sky axis 3: CMB "axis of evil" (260°, +60°) (§8.2) | Land & Magueijo 2005 | HOLDS UP as a quotation — their (−100°, +60°) is the same direction (−100° ≡ 260°) |
| 43 | The three axes (73.9° / 76.7° / 83.5° apart) form one "helical trail" (§8.2) | The three source papers | DOESN'T HOLD UP — the separation arithmetic is exactly right (recomputed), but three unrelated, individually contested anomalies are not one structure; the section calls them "orthogonal," which would be 90° |
| 44 | Instrument credits: expansion axis "(Chandra/XMM-Newton)", CMB axis "(WMAP/Planck)" (§8.2) | The source papers | HOLDS UP — Migkas et al. did use XMM-Newton/Chandra; the axis of evil is a WMAP result re-examined with Planck |
| 45 | Sun's Schwarzschild radius 2,953.34 m (§9.1) | 2GM/c² | HOLDS UP — recomputed exactly |
| 46 | Light bending 1.7496″; Mercury 42.98″/century; GPS +38.62 µs/day (§9.1) | GR's measured values | PARTLY — all three are the real GR values; they emerge because GR's formula was inserted (Conflict B5) |
| 47 | LHC: protons at γ ≈ 7,460; P_local ~ 1.8×10⁻⁸ P₀ (§9.2) | SR at 7 TeV | PARTLY — γ and v/c are exactly right; the "pressure" figure is the SR identity 1/γ² restated |
| 48 | W/Z/top/Higgs debris "snaps back in ~10⁻²⁵ s" (§9.2) | PDG lifetimes | PARTLY — right ballpark for W, Z, top (2.6–4.9×10⁻²⁵ s); the Higgs lives ~1.6×10⁻²² s, a thousand times longer |
| 49 | Simulation: single trefoil relaxes E = 4520.17 → 48.02, P_min = 0.16205 P₀ (§9.3) | Reproducibility standard | CAN'T BE VERIFIED — no code, no data, no parameter values; a 32³ grid is also very coarse for a knot core |
| 50 | Simulation: two-knot collision conserves energy "to 99.9943%" (§9.3) | Numerical-methods practice | CAN'T BE VERIFIED — no code or data; and split-step Fourier integrators conserve energy to high precision *by construction*, so the number would not evidence the physics even if the run were shared |
| 51 | "Gaia DR4 (Released Dec 2, 2026)" (§9.4) | ESA | HOLDS UP — DR4 was released 2 December 2026, 66 months of data, 2.8 billion sources |
| 52 | DR4 contains "22.8M physical binaries" (§9.4) | Gaia DR4 Content & Properties paper | PARTLY — the real catalogue has ~33M non-single-star entries, 5.9M two-body orbits and ~23M resolved pairs; "22.8M" garbles the resolved-pairs figure, resolved pairs are not all physical binaries, and the gravity-test samples in the literature number ~10⁴ stars, not tens of millions |
| 53 | Wide binaries > 3,000 AU show a velocity boost "γ ~ 1.41," matching reports (§9.4) | Chae 2023; Chae et al. 2026; Banik et al. 2024; Cookson et al. 2026 | PARTLY — γ ≈ 1.43 is Chae's **DR3 acceleration** boost (the *velocity* boost is √γ ≈ 1.19); the literature is split down the middle — Banik et al. prefer Newton at 19σ, Cookson et al. find no boost in high-purity samples |
| 54 | "Newly reported Gaia DR4 wide-binary boosts (γ ~ 1.32–2.07)" (§9.4) | Publication record | DOESN'T HOLD UP — no published analysis reports a 1.32–2.07 range; the highest published γ is 1.60 (+0.24) — and every boost quoted is from DR3-era work. DR4 was nine days old at compilation; no DR4 wide-binary gravity analysis exists |
| 55 | These boosts are ones "standard Dark Matter cannot explain" (§9.4) | Galactic dynamics | DOESN'T HOLD UP as framing — dark matter was never expected to affect wide binaries: the DM mass inside a 3,000-AU orbit is ~10⁻⁷ solar masses (recomputed). The actual contest is Newton vs. MOND, and half the literature finds Newton sufficient |
| 56 | Tie-breaker: prograde wide binaries will outrun retrograde ones (§9.4) | MOND external-field-effect literature | PARTLY — a genuinely directional, in-principle-testable prediction (credit for sticking its neck out), but no size for the effect is computed (galactic shear across 3,000 AU is ~0.4 m/s against ~200–400 m/s orbital speeds), orientation-dependent gravity is already MOND-EFE territory, and no current dataset can decide it |
| 57 | VLBI lenses: a 1.159 mas bending split between 0.3954″ and 0.3943″ (§9.4) | Measured lens separations | DOESN'T HOLD UP — B0218+357's images are 0.335″ apart and PKS 1830-211's ~1″; the paper's figures match neither system, and its own two numbers subtract to 1.100 mas, not 1.159 |
| 58 | The "superfluid lensing tension" (§9.4) | Mistele, McGaugh & Hossenfelder 2022 | PARTLY — the tension is real *published* criticism of superfluid dark matter (its mass runs into strong-lensing data); the paper echoes it without credit and answers it with "calibrating" a coupling — one more free parameter |

**Totals: 58 claims — 9 HOLDS UP · 22 PARTLY · 17 DOESN'T HOLD UP · 10 CAN'T BE VERIFIED.**

---

## 3. Section-by-section check

### §1 — Core postulates

**§1.1 The medium.** Space as a zero-viscosity, high-pressure *elastic* superfluid. Superfluids are real, and the Landau criterion is real. But a fluid, by definition, has zero static shear stiffness — it cannot carry the transverse waves the paper needs light to be (c = √(μ/ρ₀) requires μ ≠ 0, a solid's property). The paper needs the medium to be liquid and solid at once and never faces it; 19th-century elastic-aether theories wrecked on exactly this rock, and modern resonator experiments bound any such medium's light-speed anisotropy to ~10⁻¹⁸. **CAN'T BE VERIFIED as stated.**
*Plain English: the starting picture is legitimate to imagine — physicists have imagined it for a century — but it contains a contradiction (liquid vs. solid) that the paper never addresses.*

**§1.2 Mass as a low-pressure sink.** Gravity as an inward push. The inward-flow picture already exists inside standard relativity: in Painlevé–Gullstrand coordinates (1921), space is describable as flowing inward at the escape velocity √(2GM/r) — the "river model" (Hamilton & Lisle 2008). That is a *re-description of Einstein's equations*, not a new mechanism, and the paper never derives a force law from pressure; every number comes from the relativity formula inserted in §3.1. **PARTLY.**

**§1.3 Time as pressure.** As a relabeling of relativity's clock effects (slowing near mass, freezing at horizons) it is consistent; as a mechanism it is circular, because the only quantitative form ever given is relativity's factor with P_local/P₀ defined to equal it. **PARTLY.**

**§1.4 Particles as knots.** Kelvin proposed vortex-knot atoms in 1867; the image is honorable. But no knot is ever assigned a computed energy and set against a measured particle mass anywhere in the paper — the §6 formulas (checked below) do not do it either. **CAN'T BE VERIFIED.**
*Plain English: a picture becomes a theory when it produces a number that could come out wrong. Mostly, this one doesn't.*

### §2 — The master equation

The four-part system mixes a Navier–Stokes-style momentum equation, a Bohm "quantum pressure" term (genuine Gross–Pitaevskii/Madelung mathematics, borrowed), a shear coupling, a continuity equation with a mass-sink term, and an energy functional E[ψ, u].

*Check:* ψ is never defined. Γ, κ, μ, ρ₀ are never given values. No later result in the paper is derived from this system — not α, not the ladder, not the rotation curve; each arrives by its own separate assertion. A "master equation" that is never used masters nothing. The sound-speed lock c_s = c/√3 is real physics (the photon-baryon plasma of the early universe), but the stated route (B = μ/3) is asserted, and it quietly contradicts §1.1: bulk modulus is a fluid property, shear modulus μ is not. **Verdicts: system DOESN'T HOLD UP as a working theory; c_s lock PARTLY.**
*Plain English: the big equation on page 2 is decoration. Every result in the paper comes from somewhere else.*

### §3 — Gravity and time

**§3.1** The formula τ = t₀√(1 − 2GM/rc² − v²/c²) is the standard weak-field GR × SR clock factor. Built from it, the solar numbers land near GR's — but not on the paper's own digits: with standard solar constants the paper's formula gives a pressure drop of **4.2451 ppm** and a clock effect of **2.1226 ppm**, not the printed 4.2412 / 2.1206 (Conflict C9). The claim that particles oscillate at 10²⁰–10²⁴ Hz is the right ballpark for Compton frequencies (electron 1.24×10²⁰ Hz; proton 2.27×10²³ Hz — recomputed) but plays no derived role. **PARTLY.**

**§3.2** "Time stops at v = c and at the horizon" is relativity, true here by construction. The singularity-avoiding "superfluid crystal" core is asserted with no calculation; Hawking radiation is named but never used quantitatively. **PARTLY.**

### §4 — The no-wind paradox

**§4.1** Sets the Landau critical velocity v_L = c by fiat ("min[ε(p)/p] = c"). Two problems. (i) In the one real superfluid we can measure, helium, v_L ≈ 58 m/s — set by the roton spectrum, nowhere near any wave speed of the medium. (ii) The Landau velocity is the *minimum* over all excitation branches; the paper's own §2 gives the medium a sound branch at c/√3 ≈ 0.577c, which caps v_L at c/√3 by the paper's own numbers (Conflict C3). Earth at 30 km/s (0.01% of c — that figure is correct) would feel no drag either way, but the claimed *proof* is internally broken. **DOESN'T HOLD UP.**

**§4.2** Ω_c = [ħ/(m_bit R²)] ln(R/a₀): with m_bit and a₀ never assigned, Ω_c can be placed anywhere; the printed "~10⁻³⁵ rad/s" and "19 orders of magnitude" cannot be checked and explain nothing until the constants exist. (The galactic spin figure itself, ~1.4×10⁻¹⁶ rad/s, recomputes correctly.) **CAN'T BE VERIFIED.**
*Plain English: a speed limit and a threshold are announced, but the numbers that would set them are never supplied — so both claims are unfalsifiable as printed.*

### §5 — Electromagnetism and entanglement

**§5.1** E and B as perpendicular elastic twists is a suggestive analogy (real EM waves do have E ⊥ B), but Maxwell's equations — the actual content of electromagnetism — are never derived: no Gauss law, no Faraday law, no wave equation from the medium's equations. **DOESN'T HOLD UP as a derivation.**

**§5.2** A shared filament that fixes both particles' orientations at formation is a local hidden-variable picture. Bell tests (loophole-free since 2015) exclude pre-set local properties of that kind, and the no-signaling theorem forbids any controllable instant influence; the paper engages neither, and reproduces no Bell correlation number. **DOESN'T HOLD UP as an explanation.**
*Plain English: these two sections rename known physics in fluid words. Renaming is not deriving.*

### §6 — Mass, spin, and alpha from knots

**§6.1 Ropelengths.** The tight-knot values are real: trefoil L/R ≈ 16.37 (published bound 16.372), figure-eight ≈ 21.2, and the 5₁/6₁ figures sit inside the published numerical spread. **HOLDS UP as mathematics.** The mass law m ∝ (L/R)^(4/3) reproduces its printed ratios (1.41, 1.62, 2.07 — recomputed exactly), but the exponent 4/3 is asserted, the ratios are compared to a quark-mass ratio (2.16, PDG) they miss by 4.2%, and no absolute particle mass is ever computed from the scaling. The further claim that 6₁ "matches heavy meson/glueball spectra" comes with no numbers at all. **PARTLY / CAN'T BE VERIFIED (spectra claim).**

**§6.2 Writhe and spin.** The argument needs the ideal trefoil's writhe to be exactly 3 so that Φ = π·Wr ≡ π (mod 2π). The published ideal-trefoil writhe is ≈ **3.41** (near 24/7), giving Φ ≈ 1.41π ≠ π — the argument collapses on the correct number from its own field (Conflict C4). Separately, spin-½ in real physics comes from the rotation group's double cover and applies to point particles with no internal structure at all. **DOESN'T HOLD UP.**

**§6.3 Alpha and the ladder.** (8π/3)·16.374 = 137.1745 — arithmetic exact. Against CODATA's 137.035999177 ± 0.000000021, that is +0.1011%, ≈ **6.3 million error bars** — and §6.3 calls the measured 137.036 "exact," which no measurement is (Conflict C8). The 0.10% gap is closed by "core elastic compression," an uncomputed patch (Conflict C2). The ladder E_n = m_e[1 + (3/2)α⁻¹Σk⁴]: with the paper's α it gives the muon at 105.655 MeV (−0.0032%, but ~1,470 error bars, since the muon mass is known to 2.3×10⁻⁶ MeV); with the *real* α it gives 105.549 MeV (−0.104%) — the formula needs the wrong α to land where it lands. The tau comes out 1,787.96 vs. 1,776.86 MeV (~93 error bars). The n = 3 rung predicts a 10.3 GeV charged lepton; LEP excluded new charged leptons below ≈ 100.8–102.6 GeV, and the "cavitation floor" that removes it is invoked, never computed. **α: DOESN'T HOLD UP. Muon: PARTLY. Tau: DOESN'T HOLD UP. 4th lepton: DOESN'T HOLD UP.**
*Plain English: this is the paper's engine room, and it's where it fails hardest. The one constant it "derives" is off by six million error bars, and the one new particle it predicts was ruled out before some of its readers were born.*

### §7 — The four forces

**§7.1 g−2.** The electron value 0.00116024 is exactly α_geom/(2π) — Schwinger's 1948 one-loop term with the paper's wrong α substituted. Experiment: 0.00115965218059; full QED: 0.001159652181643 — theory and experiment agree to more than ten significant figures (see §4 of this report). The paper's value is ~4.5 million error bars off, and the Biot–Savart double integral printed above it is never evaluated. For the muon, §7.1 says a torsion term of +6.2×10⁻⁶ brings the base 0.00116024 to "match Fermilab's 0.001165920705." The addition actually gives **0.00116644**, and §9.1 prints the model's value as **0.0011664** — ~3,300 error bars from Fermilab's final result (Conflict C1). The delta that would have worked is 5.68×10⁻⁶. **a_e: PARTLY (real formula, wrong input). a_μ: DOESN'T HOLD UP.**

**§7.2 Weak force.** "Kinematic helicity" renames the weak force's known left-handedness without producing the W mass (80.37 GeV), G_F, or any decay rate. The neutron section never evaluates its WKB integral; the quoted 878.4 s is the published *bottle* lifetime, and the paper mislabels this mean lifetime a "half-life" (the half-life is ≈ 609 s — Conflict C6). Q_β = 0.7823 MeV is correct — computed from PDG masses. The neutrino section assigns flavors to Kelvin modes m = 1, 2, 3 but produces none of the measured oscillation parameters (Δm²₂₁, Δm²₃₁, three mixing angles) that any PMNS derivation must output. **Parity & lifetime derivations: DOESN'T HOLD UP. Q_β: HOLDS UP as a number.**

**§7.3 Strong force.** The CMS citation is real: CMS-EXO-24-011 (2026) excludes contact interactions below Λ = 17–37 TeV, whose length equivalents (ħc/Λ, recomputed) are 1.16×10⁻²⁰ m and 5.3×10⁻²¹ m — so "< 10⁻²⁰ m" is a fair scale quotation. But those are *upper limits on undetected substructure*, equally consistent with point-like quarks; a non-detection cannot confirm a fluid core of any specific size. σ ≈ 1 GeV/fm is the genuine QCD string tension, quoted. **PARTLY / HOLDS UP (string tension).**

**§7.4 Gravitational waves.** Shear waves at c match the measured GW speed (GW170817 bounded |c_g − c|/c to ~10⁻¹⁵), but no waveform, chirp, or polarization pattern is computed — "matching LIGO waveforms" is asserted. **PARTLY.**

### §8 — Cosmology

**§8.1 Galaxy rotation.** The formula v = √(GM/r + v_vortex²) with v_vortex = 220 km/s "predicts" a flat 220 km/s because 220 km/s was typed in. Real galaxies flatten at 30–300 km/s in lockstep with their baryonic mass (the baryonic Tully–Fisher relation, v⁴ ∝ M_b); the model would need a fresh hand-inserted v_vortex per galaxy and offers no reason for that pattern. The logarithmic-EOS superfluid behind it is Berezhiani & Khoury's 2015 superfluid dark matter, uncredited — and the Milky Way's measured outer curve in the Gaia era gently *declines* rather than pinning to a constant. **DOESN'T HOLD UP as a prediction.**

**§8.2 Stream, asymmetry, CMB, Hubble, axes.** The mega-black-hole stream and helicity-driven baryon asymmetry produce no observable number (the measured asymmetry is n_B/n_γ ≈ 6.1×10⁻¹⁰; nothing is computed to compare). **CAN'T BE VERIFIED.** CMB peaks: c/√3 is the textbook plasma sound speed *before* the baryon-loading correction c/√(3(1+R)) (true value at recombination ≈ 0.45c); the observed peak pattern is a six-parameter ΛCDM fit, not a consequence of one sound speed. **PARTLY.** Hubble: Planck's 67.4 ✓; SH0ES published 73.04 ± 1.04, not "~73.5"; no directional expansion rate is computed. **PARTLY.** The axes: axes 1 and 3 are quoted *exactly* from Migkas 2021 and Land & Magueijo (and the instrument credits, Chandra/XMM-Newton and WMAP/Planck, are right); axis 2 matches no published table found; the three separations recompute exactly (73.9° / 76.7° / 83.5°) — but three unrelated, individually contested anomalies do not become one "helical trail" by being listed together, and none of the angles is the "orthogonal" 90° the header claims (Conflict C7). **Quotations HOLDS UP; the trail conclusion DOESN'T HOLD UP.**

### §9 — Benchmarks, colliders, simulation, telescope audit

**§9.1** Line by line: α — ~6.3 million σ off. a_e — ~4.5 million σ off (real 1948 formula, wrong α). a_μ 0.0011664 — ~3,300 σ off. Muon mass — ~1,470 σ off. Tau — ~93 σ off. Solar ppm — the paper's digits disagree with its own formula. Schwarzschild radius 2,953.34 m — exact. Bending 1.7496″, Mercury 42.98″/cy, GPS +38.62 µs/day — the real GR values, produced by the inserted GR formula. Milky Way 231.4 km/s — arithmetic exact, inputs chosen. A table headed "All Verified" containing values 93 to 6,300,000 error bars from measurement is not verified in any sense the word survives (Conflict C10).

**§9.2** γ = 7,460 at 7 TeV and v = 0.999999991c recompute exactly; P_local ~ 1.8×10⁻⁸ P₀ is 1/γ², i.e., the SR identity restated as pressure. W/Z/top lifetimes (3.2 / 2.6 / 4.9 ×10⁻²⁵ s, from PDG widths) fit "~10⁻²⁵ s"; the Higgs (1.6×10⁻²² s) does not — it lives a thousand times longer than the claimed universal snap-back. No W, Z, top, or Higgs *mass* is produced anywhere (see §4). **PARTLY.**

**§9.3 The simulation (now complete in the document).** Three claims: trefoil relaxation (E = 4520.17 → 48.02, P_min = 0.16205 P₀); a two-knot collision with P_min = 0.00014 P₀ "conserving total energy to 99.9943%"; and a plan to scale to 512³/1024³ GPU grids. None can be verified: no code, no data, and none of the model's own constants (κ, μ, ρ₀, Γ) is ever given a value, so the run cannot be reproduced even in principle. The 99.9943% figure deserves a specific note: split-step Fourier integrators of Gross–Pitaevskii-type equations are unitary/symplectic — near-perfect energy conservation is a *property of the numerical method*, expected on any run, right or wrong physics. It is evidence the integrator worked, not that space is a superfluid. A 32³ grid is also very coarse for resolving a knot core. **CAN'T BE VERIFIED.**
*Plain English: "the computer conserved energy" is like "the calculator's arithmetic checked out" — necessary, and no evidence at all for the theory. Without the code, there is nothing here anyone can test.*

**§9.4 The telescope audit (new in the complete document).**

- **Gaia DR4's release date is right.** ESA released DR4 on **2 December 2026** (66 months of observations, 2.8 billion sources). **HOLDS UP.**
- **"22.8M physical binaries" is a garbled catalogue figure.** The DR4 Content & Properties paper lists ~33 million non-single-star entries, 5.9 million two-body orbital solutions, and ~23 million *resolved pairs*. Resolved pairs include optical (chance-alignment) pairs — they are not all "physical binaries" — and the wide-binary gravity literature works with carefully cleaned samples of ~10⁴ systems (Chae: 26,615; Banik: 8,611), not tens of millions. **PARTLY.**
- **The boost numbers conflate two different quantities and two different data releases.** Chae (2023, *ApJ* 952:128) measured an **acceleration** boost γ = g_obs/g_pred = 1.43 ± 0.06 at g_N ≈ 10⁻¹⁰·¹⁵ m/s² in **DR3** data; the corresponding *velocity* boost is √γ ≈ 1.196, and Chae's directly measured projected-velocity boost was 1.18 ± 0.06. The paper's "~19–41% velocity boost (γ ~ 1.41)" spans exactly √1.41 − 1 = 19% to 1.41 − 1 = 41% — the same γ quoted under both conventions at once (Conflict C13). Its threshold is also loose: a 1 M☉ binary at 3,000 AU has a Newtonian acceleration of 6.6×10⁻¹⁰ m/s² (recomputed), not < 1.2×10⁻¹⁰.
- **"γ ~ 1.32–2.07, newly reported from DR4" matches nothing published.** The published γ values are 1.43 ± 0.06 (Chae 2023), 1.60 (+0.24/−0.14) from a 36-system 3D-velocity sample (Chae et al. 2026) — whose own authors note the result is dominated by two systems and falls to ≈ 1.2 without them — and MOND-with-external-field predicts γ ≈ 1.35–1.40. Nothing reaches 2.07, and all of it is DR3-era: DR4 was nine days old when the paper was compiled, and no DR4 wide-binary gravity analysis exists. **DOESN'T HOLD UP.**
- **The field is split, and the paper cites only one side.** Banik et al. (2024, *MNRAS* 527:4573), analyzing 8,611 DR3 wide binaries with the external field effect included, find Newtonian gravity preferred over MOND at **19σ**; Cookson et al. (2026, *MNRAS*) find no velocity boost in a high-purity sample; an August 2026 estimator study re-measuring Chae's own sample finds γ = 1.05 [1.04, 1.07] and rejects γ = 1.4 at ~16σ, attributing the anomaly to unseen triple stars. An honest audit reports the dispute; §9.4 reports a verdict.
- **"Standard Dark Matter cannot explain it" is a strawman.** Dark matter was never a candidate explanation for wide-binary speeds: the DM mass enclosed within a 3,000-AU orbit at the local density (~0.01 M☉/pc³) is ~**10⁻⁷ solar masses** (recomputed) — dynamically nothing. In ΛCDM, wide binaries are predicted to be purely Newtonian; the live contest is Newton vs. MOND. **DOESN'T HOLD UP as framing.**
- **The prograde/retrograde tie-breaker is the section's best idea — and it still isn't a test yet.** A directional prediction is genuinely falsifiable in principle, and Tim's side deserves credit for making one. But: (i) no size is predicted — galactic differential-rotation shear across a 3,000-AU binary is ~0.4 m/s (recomputed) against orbital speeds of 200–400 m/s, so the "whirlpool coupling" has three orders of magnitude to make up, with no mechanism quantified; (ii) orientation-dependent gravity is already a signature of MOND's external field effect, so a positive result would not single out this model; (iii) classifying binaries as prograde/retrograde needs full 3D orbits — periods of ~10⁶ years mean only instantaneous velocity vectors exist, and the samples with precise radial velocities number in the dozens to thousands. **PARTLY.**
- **The lensing numbers match neither lens.** JVAS B0218+357's two images are separated by **0.335″** (335 mas — one of the smallest known lens separations, measured for three decades); PKS 1830-211's by **~1″**. The paper's "approaching (0.3954″) and receding (0.3943″) sides" match neither system — 0.3954″ is 18% off B0218+357 and nowhere near PKS 1830-211 — and no derivation from either system's lens galaxy (B0218's is a nearly face-on spiral at z = 0.685) is shown. Worse, the paper's own subtraction fails: 0.3954 − 0.3943 = 0.0011″ = **1.100 mas, not the claimed 1.159 mas** (Conflict C11). For scale, GR's genuine rotation (frame-dragging) contribution to lensing is at the microarcsecond level; a mas-scale systematic asymmetry is not hiding in data that standard lens models already fit to sub-mas precision. **DOESN'T HOLD UP.**
- **The "superfluid lensing tension" is real — as somebody else's published criticism.** Mistele, McGaugh & Hossenfelder (2022) showed superfluid dark matter, forced into its MOND-like regime, carries a total mass in tension with strong-lensing data. §9.4 echoes the phrase uncited and answers it by "calibrating elastic shear coupling" — i.e., by adjusting a parameter, in a zero-parameter paper (Conflicts C2, C14). **PARTLY.**
*Plain English for §9.4: the date is right and the topic is real — astronomers genuinely are fighting over wide binaries right now. But the section reads one side of a split field, mislabels the catalogue, mixes up acceleration and velocity boosts, attributes three-year-old DR3 results to a nine-day-old data release, and prints lens numbers that match neither lens and don't survive their own subtraction.*

---

## 4. Prediction head-to-head — the test Tim asked for

Tim's stated test: *"test it and see how it predicts versus the Standard Model… see which one actually works the best."* Here it is, quantity by quantity. "Predicts" means the number comes out of the theory; "quotes" means it is copied from a measurement; "inserts" means the measured value is placed in by hand.

| Quantity | Measured value | Standard Model / established physics | This paper | Winner |
|---|---|---|---|---|
| α⁻¹ (fine-structure constant) | 137.035999177 ± 0.000000021 (CODATA) | An input to the SM — but QED + this α predicts a_e below to 10+ digits | "Derives" 137.1745: **6.3 million σ off**, plus a 0.10% patch | **Established physics, by ~6 million σ.** The paper's one claimed derivation of a constant fails at the precision the constant is known to |
| Electron g−2, a_e | 0.00115965218059(13) | QED: 0.001159652181643(764) — **agrees to >10 significant figures** (0.15σ-class agreement) | 0.00116024 — agrees to ~4 significant figures; **~4.5 million σ off** | **QED, overwhelmingly.** The paper keeps Schwinger's first term and stops; QED's five-loop result is the most precise prediction in science |
| Muon g−2, a_μ | 0.001165920705(148) (Fermilab final, 2025) | SM (Theory Initiative 2025): 0.00116592033(62) — **0.6σ from experiment** | 0.0011664 — **~3,300 σ off**; its §7.1 "match" fails its own addition | **Standard Model.** The famous g−2 "anomaly" closed in 2025 — from the theory side, in the SM's favor |
| Muon mass | 105.6583755 ± 0.0000023 MeV | SM: input parameter (not predicted) — honestly labeled as such | Ladder: 105.655 — **~1,470 σ off**, and only with the wrong α | **Paper gets style points for attempting a prediction; the number still misses by 1,470 σ.** SM loses nothing — it never claimed to predict it |
| Tau mass | 1,776.86 ± 0.12 MeV | SM: input parameter | Ladder: 1,787.96 — **~93 σ off** | **Paper attempts, paper misses** |
| Next charged lepton | None below ~100 GeV (LEP) | SM: exactly three generations fit all data | Ladder predicts 10.3 GeV, removed by an uncomputed "cavitation floor" | **Established physics.** A prediction contradicted by experiment, rescued by an excuse with no calculation |
| W mass | 80.369 ± 0.013 GeV (PDG) | SM: predicted from α, G_F, m_Z before discovery-class precision; fits globally | **No number produced** — W is a "cavitation tangle" | **SM by default.** A theory of everything that outputs no mass for the W scores zero on this row |
| Z mass | 91.1876 ± 0.0021 GeV | SM: precision electroweak fits | **No number produced** | **SM by default** |
| Higgs mass & lifetime | 125.20 GeV; τ ≈ 1.6×10⁻²² s | SM: mass is an input; width/lifetime *predicted* 4.1 MeV ↔ ~1.6×10⁻²² s, consistent with measurement | No mass; lifetime lumped into "~10⁻²⁵ s snap-back" — **1,000× too short** | **SM** |
| Top quark mass | 172.69 ± 0.30 GeV | SM: input; its *existence and mass range* were predicted from precision fits before discovery (1995) | **No number produced** | **SM by default** |
| Neutron lifetime | 878.4 ± 0.5 s (bottle) | SM: computed from G_F, V_ud, g_A — the same framework that predicts β-decay rates across the chart of nuclei | The published value is quoted; the "deriving" integral is never evaluated; the value is mislabeled a half-life | **SM.** Quoting a number is not predicting it |
| Particle spectrum | 17 fundamental particles + full hadron spectrum, all observed where predicted | SM accounts for every observed particle, incl. 3 neutrino flavors, 8 gluons, and predicts oscillation parameters' framework (PMNS) with measured Δm² and angles fit to ~% precision | Knots assigned to some particles by shape; no masses computed for quarks (only ratios), no gluons, no oscillation numbers, one excluded extra lepton | **SM, completely** |
| Mercury precession | 42.98″/century anomalous | GR predicts it from the field equations | Reproduced — because GR's factor is inside the paper's clock formula | **Tie on the digit; GR owns the prediction.** The paper's version is GR with a pressure label |
| GPS clock rate | ≈ +38 µs/day net | GR + SR predict +45 − 7 ≈ +38 µs/day; the system is engineered on it | Same number out, same formula in | **Tie on the digit; GR owns the prediction** |
| Light bending | 1.75″ at the solar limb | GR (1915 prediction, 1919 test) | 1.7496″ via Gordon's 1923 optical metric built on GR | **Tie on the digit; GR owns the prediction** |
| Galaxy rotation curves | Flat curves; v⁴ ∝ baryonic mass (Tully–Fisher) | MOND predicts the Tully–Fisher slope and normalization from a₀; ΛCDM reproduces curves with halo fits | Inserts each galaxy's observed speed as v_vortex; no Tully–Fisher relation | **MOND (phenomenology), then ΛCDM.** The paper finishes behind both rivals on their home field |
| CMB acoustic peaks | Full peak series fit by Planck | ΛCDM: six parameters fit all peaks, heights, and damping tail | One sound speed, c/√3 — and the wrong one at recombination (omits baryon loading; true ≈ 0.45c) | **ΛCDM, decisively.** One number is not a spectrum |
| Wide binaries | Disputed (see §9.4 check) | Newton/GR: no boost. MOND+EFE: γ ≈ 1.35–1.40 | γ ~ 1.41 claimed — i.e., where it agrees with anyone, it agrees with **MOND's** published number, while citing only the pro-boost side of a split literature | **Unresolved in the field; the paper adds no new analysis and misattributes the data release** |

**Head-to-head summary:** on every quantity where both sides actually produce a number, established physics is closer — usually by thousands to millions of error bars. On the collider masses (W, Z, Higgs, top) the paper produces no number at all. The paper's best rows (Mercury, GPS, bending) are ties scored with relativity's own formula. There is no row the paper wins.

*Plain English: Tim asked which one works best. Measured the way physics measures — digits and error bars — it isn't close.*

---

## 5. Model vs. model — against every framework it competes with

**(a) Standard Model of particle physics.** *Already predicts:* a_e to 10+ digits, a_μ to 0.6σ (2025), the full particle spectrum, β-decay rates, collider cross-sections. *Paper reproduces:* Schwinger's first term; quoted masses and lifetimes. *Paper diverges:* α (6.3M σ), a_e, a_μ, tau mass, an extra excluded lepton. *Data supports:* the Standard Model, on every row of §4.

**(b) General Relativity.** *Already predicts:* Mercury, bending, GPS, gravitational waves (waveforms matched by LIGO templates), black-hole shadows, cosmology. *Paper reproduces:* GR's clock factor and infall velocity, relabeled as pressure — hence identical digits. *Paper diverges:* it adds a medium GR doesn't need, with a fluid/solid contradiction (§1.1) and a self-capped Landau velocity (§4.1). *Data supports:* GR; the paper is GR plus extra machinery that does no extra work.

**(c) ΛCDM cosmology.** *Already predicts:* the full CMB peak series (Planck six-parameter fit), baryon acoustic oscillations, structure formation, BBN abundances. *Paper reproduces:* the plasma sound speed c/√3 (without its baryon correction) and Planck's H₀ as a quotation. *Paper diverges:* no peak series, no abundances, no expansion history is computed. *Data supports:* ΛCDM on every cosmological observable the paper touches.

**(d) MOND (Milgrom).** *Already predicts:* flat rotation curves, the baryonic Tully–Fisher relation, and — for wide binaries — γ ≈ 1.35–1.40 *including* the external field effect. *Paper reproduces:* a flat-curve fit form and, in §9.4, effectively MOND's boost number. *Paper diverges:* MOND's boost comes from a stated acceleration scale a₀ = 1.2×10⁻¹⁰ m/s²; the paper inserts v_vortex per galaxy and never states an equivalent law, so it cannot reproduce Tully–Fisher. Note the irony in §8.1/§9.4: the paper's galaxy claims *behave like MOND with the serial numbers filed off* — while its "zero-parameter" branding claims to outdo MOND too. *Data supports:* on galaxies, MOND's phenomenology over the paper's; on wide binaries, the field is split between MOND-like boosts (Chae) and Newton (Banik, Cookson) — the paper's contribution is a citation of one side.

**(e) Superfluid dark matter (Berezhiani–Khoury 2015).** *Already predicts:* MOND-like galactic force from superfluid phonons, derived from an action, with a stated equation of state. *Paper reproduces:* the concept — a superfluid whose state produces flat curves — including a logarithmic EOS, presented as its own. *Paper diverges:* SFDM's authors publish their parameters and face their known problems in print (clusters; the Mistele et al. lensing tension the paper later echoes as the "superfluid lensing tension"). *Data supports:* SFDM is a live, criticized research program; the paper is that program minus the derivations, parameters, and citations.

**(f) Superfluid vacuum theory (Volovik).** *Already provides:* a full framework (2003 book) in which gravity, gauge fields, and fermionic particles emerge as excitations of a superfluid vacuum, with the same analogies the paper uses. *Paper reproduces:* the worldview. *Paper diverges:* Volovik's version is explicit that analogies constrain rather than replace GR/QFT, and it does not claim 99.9% derivations of α. *Data supports:* the framework as an analogy program — which is all the paper's version could claim either, if it cited it.

**(g) Emergent gravity (Verlinde 2016; Jacobson 1995).** *Already provides:* gravity as a thermodynamic/emergent phenomenon, with Jacobson deriving Einstein's equation as an equation of state. *Paper reproduces:* the slogan — gravity as pressure/thermodynamics of a medium. *Paper diverges:* no entropy, no temperature, no derivation connects the paper's pressure to any field equation. *Data supports:* emergent gravity remains speculative but mathematically articulated; the paper borrows the conclusion without the articulation.

**(h) Painlevé–Gullstrand "river model" (1921/1922; Hamilton & Lisle 2008).** *Already provides:* the exact inward-flow picture — space flowing at √(2GM/r), clocks slowing in the flow — as a coordinate description *of GR itself*. *Paper reproduces:* the picture and the infall velocity, as its §1.2/§3.1 mechanism. *Paper diverges:* the river model changes no prediction of GR and claims none; the paper presents the same picture as a new mechanism that "explains" GR's numbers. *Data supports:* the river model as pedagogy for GR — which is what the paper's gravity sections are, minus the acknowledgment.

**(i) Gordon optical metric (1923).** *Already provides:* light propagation in media/dielectrics as geodesic motion in an effective metric — the paper's own cited tool for its 0.8748″ + 0.8748″ bending split. *Paper reproduces:* the standard heuristic decomposition of GR's 1.75″. *Paper diverges:* Gordon's construction lives inside GR and yields GR's answer; it is not independent evidence for a superfluid. *Data supports:* GR, via Gordon — the paper's use is legitimate technique, borrowed authority.

**Model-vs-model bottom line:** against each rival, the same pattern — the rival published first, derived more, and fits the data at the precision the data demand. The paper's distinct additions (knot α, the ladder, the lens split, the DR4 audit) are precisely the parts that fail.

---

## 6. The CONFLICTS section — every contradiction, both sides shown

### A. The paper vs. experimental data

| # | Paper says | Measurement says | Gap |
|---|---|---|---|
| A1 | α⁻¹ = 137.1745 (§6.3) | 137.035999177 ± 0.000000021 (CODATA 2022) | 0.1011% ≈ **6.3 million error bars** |
| A2 | Muon mass 105.655 MeV (§6.3) | 105.6583755 ± 0.0000023 MeV (PDG) | **~1,470 error bars** |
| A3 | Tau mass 1,787.96 MeV (§6.3) | 1,776.86 ± 0.12 MeV (PDG) | 11.1 MeV ≈ **93 error bars** |
| A4 | a_e = 0.00116024 (§7.1) | 0.00115965218059 (experiment); QED agrees to >10 digits | **~4.5 million error bars** |
| A5 | a_μ = 0.0011664 (§9.1) | 0.001165920705 ± 0.000000000146 (Fermilab final 2025); SM prediction within 0.6σ | **~3,300 error bars** |
| A6 | 4th lepton at 10.3 GeV (§6.3) | No new charged lepton below ~100.8–102.6 GeV (LEP via PDG) | Prediction sits **10× below** a decades-old exclusion |
| A7 | Higgs "snaps back" in ~10⁻²⁵ s with the other collider states (§9.2) | Higgs lifetime ≈ 1.6×10⁻²² s (PDG width) | **1,000× longer** than claimed |
| A8 | SH0ES side of the Hubble tension "~73.5" (§8.2) | 73.04 ± 1.04 (SH0ES 2022) | The paper's number is not the published one |
| A9 | Solar pressure drop 4.2412 ppm (§3.1) | The paper's own formula + standard solar constants: 4.2451 ppm | Internal slip in a paper claiming exactness |
| A10 | Lens "sides" at 0.3954″ / 0.3943″ for B0218+357 & PKS 1830-211 (§9.4) | B0218+357 separation 0.335″; PKS 1830-211 ~1″ | Matches **neither** system (18% off the nearer one) |
| A11 | "Newly reported Gaia DR4 boosts, γ ~ 1.32–2.07" (§9.4) | Published record: γ = 1.43 ± 0.06 (2023, DR3); 1.60 (+0.24/−0.14) (2026, DR3); no DR4 analysis exists; DR4 released Dec 2, 2026 | A range nobody published, attributed to a release nine days old |

### B. The paper vs. established theory

| # | Paper's position | Established result it runs into |
|---|---|---|
| B1 | Entanglement = a filament pre-fixing both knots' orientations (§5.2) | Loophole-free Bell tests exclude pre-set local properties; no-signaling forbids controllable instant influence. Neither is addressed. |
| B2 | Spin-½ from trefoil writhe (§6.2) | Spin-½ follows from SU(2) double cover and holds for structureless point particles; writhe is a shape property, not a statistics mechanism. |
| B3 | A *fluid* with shear stiffness μ carrying transverse waves (§1.1, §2) | Fluids have zero static shear modulus by definition; μ ≠ 0 makes it a solid, and elastic-solid media predict light-speed anisotropy bounded to ~10⁻¹⁸ by resonator experiments. |
| B4 | Neutrino flavors = Kelvin modes m = 1, 2, 3 (§7.2) | Oscillation data fix two Δm² and three mixing angles, all fit by PMNS. The paper outputs none of them — no numbers, no derivation. |
| B5 | GR benchmarks "verify" the model (§9.1) | The benchmarks are outputs of a formula with GR+SR factors inserted (§3.1). Reproducing inputs is not confirmation — any relabeling of relativity would "pass" the same table. |
| B6 | "CMS bounds match the model's core size" (§7.3) | CMS bounds are upper limits on *undetected* structure, equally consistent with point-like quarks. A non-detection cannot confirm a specific hidden structure. |
| B7 | §9.4's tie-breaker presented as this model's decisive test | Orientation-dependent wide-binary gravity is already MOND's external-field-effect signature, in print since 2018 (Banik & Zhao). A positive result would support that whole class, not this model uniquely — and the paper computes no effect size to test. |

### C. The paper vs. itself

| # | One place says | Another place says |
|---|---|---|
| C1 | §7.1: base 0.00116024 + torsion Δ ≈ +6.2×10⁻⁶ "matches Fermilab's 0.001165920705" | The addition gives **0.00116644**; §9.1 lists the model's own value as **0.0011664**. The delta that would work is 5.68×10⁻⁶. §7.1 presents the *measured* number as if it were the model's output. |
| C2 | Title & §9.1: "**Zero-Parameter**… All Verified" | §6.3 patches α with "0.10% core elastic compression"; §6.3 removes its failed lepton with an uncomputed "cavitation floor"; §8.1 inserts v_vortex = 220 km/s by hand; §9.4 answers the lensing tension by "calibrating" a coupling. Four patches, plus the standing constants of §7 (audit below). |
| C3 | §4.1: Landau critical velocity v_L = c | §2: the medium's sound speed is c_s = c/√3 ≈ 0.577c. The Landau velocity is the minimum over excitations, so the paper's own sound branch caps v_L at c/√3. |
| C4 | §6.2: Berry phase π requires writhe Wr = 3 exactly | The published ideal-trefoil writhe is ≈ 3.41; the paper's own formula then gives Φ ≈ 1.41π ≠ π. |
| C5 | §1.4 & §7.3: a quark is a lobe of an inseparable Borromean 3-knot braid | §7.2: neutron decay is a single 6₁ knot (down quark) reconnecting into a single 3₁ knot (up quark). A quark cannot be both an inseparable braid-lobe and a standalone knot. |
| C6 | §7.2: "the free neutron **half-life** (τ_n ~ 878.4 s)" | 878.4 s is the **mean lifetime**; the half-life is τ·ln 2 ≈ 609 s. |
| C7 | §8.2 header: "**Orthogonal** 3D Helical Trail Coordinates" | §8.2's own separations: 73.9°, 76.7°, 83.5°. Orthogonal means 90°; none qualifies. |
| C8 | §6.3: measured α⁻¹ called "137.036 **exact**" | 137.036 is a measurement with an uncertainty (137.035999177 ± 0.000000021). Calling it exact is how a 6.3-million-σ miss gets graded "99.90%." |
| C9 | §3.1: solar drop 4.2412 ppm → dilation 2.1206 ppm, presented as exact outputs | The paper's own formula with standard solar constants gives 4.2451 → 2.1226 ppm. |
| C10 | §9.1's table is headed "All Verified" | The same table contains values 93 to 6,300,000 error bars from measurement (A1–A5). |
| C11 | §9.4: lens split "1.159 milliarcseconds" between 0.3954″ and 0.3943″ | 0.3954 − 0.3943 = 0.0011″ = **1.100 mas**. The headline number fails the paper's own subtraction. |
| C12 | §9.4: boosts are "newly reported" from **Gaia DR4** | Every boost value traces to DR3-era papers (2023–2026); DR4 was released Dec 2, 2026, days before compilation. The section's own first line dates the release that its citations predate. |
| C13 | §9.4: "velocity boost ~19–41% (γ ~ 1.41)" | 19% is √γ − 1 and 41% is γ − 1 for the *same* γ = 1.41 — an acceleration boost and a velocity boost quoted as one range. In the source literature the two are distinct numbers (1.43 vs. 1.18). |
| C14 | §8.1/§9.4: the model replaces dark matter; "standard Dark Matter cannot explain" wide binaries | The model's own mechanism is a dark, gravitating, space-filling medium whose effects are inserted where needed — functionally a dark-matter substitute — while §9.4 dismisses dark matter for failing a test (wide binaries) that ΛCDM never expected it to affect (enclosed DM ≈ 10⁻⁷ M☉). |

---

## 7. Prior art — the ideas that were already published

Using published ideas is normal. Presenting them as a new framework is the problem.

| Idea in the paper | Published before as |
|---|---|
| Space as a superfluid vacuum; particles/forces as its excitations | **Volovik, *The Universe in a Helium Droplet* (2003)** and the superfluid-vacuum literature |
| Superfluid medium yielding flat galaxy rotation curves; special superfluid equation of state | **Berezhiani & Khoury, "Theory of Dark Matter Superfluidity," Phys. Lett. B 753 (2015)** |
| Gravity as thermodynamics/pressure of a medium | **Jacobson, "Thermodynamics of Spacetime," PRL 75 (1995)**; emergent-gravity field after him (Verlinde 2016) |
| Space flowing inward at √(2GM/r); clock effects from the flow | **Painlevé (1921) & Gullstrand (1922)**; "river model," **Hamilton & Lisle, Am. J. Phys. 76 (2008)** |
| Light bending via an optical metric, split into two halves | **Gordon (1923)** — named in the paper; the split is the standard heuristic on GR's result |
| a_e = α/(2π) leading term | **Schwinger (1948)** — with the measured α |
| Particles as vortex knots | **Kelvin (1867)** vortex atoms; modern Faddeev–Niemi knot solitons |
| Kelvin waves on vortices, ω ∝ k² (§7.2's neutrino carriers) | **Kelvin (1880)**; standard superfluid physics (Donnelly) |
| Vortex reconnection approach law δ ∝ √(κ\|t − t₀\|) (§7.2) | The known quantum-vortex reconnection scaling (Bewley et al. 2008; Paoletti et al. 2008) |
| Quantized vortices; Feynman–Onsager circulation law (§4.2) | **Onsager (1949); Feynman (1955)** — named in the paper, correctly |
| Bohm quantum-pressure term (§2) | **Madelung (1926); Bohm (1952)**; Gross–Pitaevskii theory |
| CMB sound speed c/√3 | **Standard plasma cosmology** (Sakharov 1965; Peebles & Yu 1970), with the baryon correction c/√(3(1+R)) the paper omits |
| Wide-binary boost γ ≈ 1.4 with orientation/EFE dependence (§9.4) | **Chae (2023)** for the boost (as a MOND confirmation); **Banik & Zhao (2018)** for EFE orientation dependence in MOND |
| "Superfluid lensing tension" (§9.4) | **Mistele, McGaugh & Hossenfelder (2022)** — published criticism *of* superfluid dark matter |
| The three sky axes (§8.2) | **Migkas et al. (2021)**; **Land & Magueijo (2005)**; **Shamir's** spin-dipole papers — real, quoted (two of three exactly), and all contested in their own literature |

---

## 8. The "zero-parameter" audit

The title promises zero parameters. What the paper actually needs before it can produce any number:

| Input | Where | Given a value? |
|---|---|---|
| Shear stiffness μ | §2 (sets c = √(μ/ρ₀)) | No — only the ratio, fixed by c itself (circular) |
| Baseline density ρ₀; ambient pressure P₀ | §1–§3 | No — all results are ratios to P₀ |
| Quantum knot tension κ | §2, §3.2, §7.2 | No |
| Mass-sink coupling Γ | §2 | No |
| "Bit" mass m_bit; vortex core radius a₀ | §4.2 | No — so Ω_c (§4.2) can be anything |
| Knot core radius R_core | §7.1 (inside the g−2 integral) | No |
| Geometric factor 8π/3; exponent 4/3; ladder's 3/2 and k⁴ | §6.1, §6.3 | Asserted, not derived |
| v_vortex = 220 km/s | §8.1 | **Yes — inserted; it is the observed answer** |
| "Core elastic compression," 0.10% | §6.3 | **Yes — inserted after the α miss** |
| "Cavitation floor" | §6.3 | Invoked to delete a failed prediction; never computed |
| "Elastic shear coupling" calibration | §9.4 | Invoked to answer the lensing tension; never computed |

A dozen unspecified constants, three after-the-fact patches, and one invoked calibration: the paper's central selling point — "it fits with no free parameters, so it must be right" — inverts the record. Where it fits, a parameter, a patch, or a quotation did the fitting.

---

## 9. What the paper gets right (credit where due)

1. **The knot mathematics is real.** The ropelength values are the genuine published tight-knot numbers; the unknot's 2π is exact.
2. **Its internal arithmetic is mostly careful.** Nearly every printed multiplication, ratio, and root reproduces exactly (Appendix A) — including the three sky-axis separations, to the tenth of a degree.
3. **Several famous numbers are quoted accurately:** Fermilab's final a_μ (0.001165920705), the bottle neutron lifetime (878.4 s), the Sun's Schwarzschild radius (2,953.34 m, exact), LHC γ ≈ 7,460 and v = 0.999999991c, the QCD string tension (~1 GeV/fm), Planck's H₀ = 67.4, Earth's orbital speed (30 km/s ≈ 0.01% c), the modern Lorentz-test frontier (~10⁻¹⁸).
4. **The CMS 2026 citation is real and current**, and its limits do correspond to ~10⁻²⁰ m scales.
5. **The sky-axis research is the paper's best sourcing:** two of three axes quoted exactly, with correct instrument credits (Chandra/XMM-Newton; WMAP/Planck).
6. **Gaia DR4's release date (Dec 2, 2026) is right**, and §9.4 engages a genuinely live scientific controversy (wide binaries) — the paper is reading current literature, even if it reports only one side of it.
7. **The instincts point at real research programs.** Superfluid vacuum, emergent gravity, and superfluid dark matter employ real physicists. The gap is not imagination; it is derivations, error bars, prior-art credit, and reproducible computation — the work those programs actually do.

---

## 10. A necessary word about "the AI verified it"

Tim's texts say the model was built with Google Gemini, which also told him it "beats the standard model on all evaluations," and the paper's benchmark table is headed "All Verified." This deserves a straight answer, because the trap is not Tim's alone — professionals fall into it too:

**A chatbot cannot verify a physics paper.** An AI asked to "check" a document generates text that *looks like* checking — confident tables, percent matches, plausible citations — whether the content is right or wrong. In this paper both kinds sit side by side in identical formatting: a writhe of 3 (wrong; it's 3.41), a delta of 6.2 (wrong; 5.68 was needed), a "half-life" that is a lifetime, a lens split that fails its own subtraction — each presented with the same assurance as the numbers that are genuinely right. The AI did not know the difference and could not flag it. Verification is the mechanical process used here: recompute from the stated formulas, look constants up in the databases, open every citation, and state distances in error bars. That process is the only "independent test" there is — and it is the test the paper fails, on precision, originality, and one excluded particle, not on effort or imagination.

---

## 11. What it would take to be taken seriously

An honest checklist, in order, if Tim wants to keep developing this:

1. **Fix α or drop the claim.** A derivation landing 6.3 million error bars away is a refutation, not a near-miss. The geometry must produce 137.035999177 to several decimals, with no compression patch — or the claim goes.
2. **One novel prediction, registered in advance.** A specific number, at a specific size, in a specific experiment, that this model requires and the Standard Model forbids — stated *before* the measurement. (The §9.4 prograde/retrograde idea is the right *shape* of such a prediction; it needs a computed size and a defined dataset.)
3. **Error bars on everything.** Every claimed match stated as: model value, measured value, distance in sigmas. Percentages alone are marketing.
4. **Publish the simulation.** Code, parameter values, and data for §9.3, so anyone can rerun it. Unverifiable simulation claims count for zero.
5. **Report both sides of live controversies.** §9.4's wide-binary section must engage Banik et al. and Cookson et al., not only Chae.
6. **Credit the prior art.** Volovik, Berezhiani–Khoury, Jacobson, Hamilton–Lisle, Schwinger, Gordon. Building on published work, stated openly, makes a paper *stronger*.
7. **Face the exclusions by name.** The LEP lepton bound, the Bell tests, the measured neutrino parameters, the baryonic Tully–Fisher relation, the Mistele lensing tension.
8. **Peer review.** Journal submission, or arXiv with critique invited. Every claim in this report can be checked the same way the paper was — that openness is the system working, and it is available to this paper too once items 1–7 are done.

---

## Appendix A — Independent recomputations (from `computations.py`)

All arithmetic recomputed from the paper's own formulas and stated inputs with an independent script (preserved with this report).

| Quantity | Paper | Recomputed | Reference value |
|---|---|---|---|
| (8π/3)·16.374 | 137.1745 | 137.1745 ✓ | α⁻¹ = 137.035999177 (CODATA 2022) → +0.1011% ≈ 6.3M σ |
| Ladder n=1 (paper's α) | 105.655 MeV | 105.655 ✓ | muon 105.6583755 → −0.0032% (~1,470σ) |
| Ladder n=1 (real α) | — | 105.549 MeV | −0.104% (the formula needs the wrong α) |
| Ladder n=2 (paper's α) | 1,787.96 MeV | 1,787.96 ✓ | tau 1,776.86 → +0.62% (~93σ) |
| Ladder n=3 | 10,304.63 MeV | 10,304.63 ✓ | excluded by LEP below ~100 GeV |
| (21.17/16.374)^(4/3); (23.55/16.374)^(4/3); (28.30/16.374)^(4/3) | 1.41; 1.62; 2.07 | 1.4085; 1.6235; 2.0742 ✓ | m_d/m_u = 2.16 (PDG) → the 2.07 "match" is −4.2% |
| Sun 2GM/(Rc²) | 4.2412 ppm | **4.2451 ppm** | half: 2.1226 ppm (paper: 2.1206) |
| Sun Schwarzschild radius | 2,953.34 m | 2,953.34 m ✓ | exact |
| α_geom/(2π) | a_e = 0.00116024 | 0.00116023709 ✓ | experiment 0.00115965218059 → ~4.5M σ |
| a_μ model value | 0.0011664 (§9.1) | base + 6.2×10⁻⁶ = 0.00116644 | Fermilab 0.001165920705 → ~3,300σ; needed delta 5.68×10⁻⁶ |
| SM a_μ (2025) vs experiment | — | diff 3.8×10⁻¹⁰ | 0.6σ — the standard the paper must beat |
| LHC γ at 7 TeV | ~7,460 | 7,460.5 ✓ | 1/γ² = 1.797×10⁻⁸ (paper ~1.8×10⁻⁸ ✓) |
| Galaxy √(71.8² + 220²) | 231.4 km/s | 231.4 ✓ | inputs inserted, not derived |
| Axis separations | 73.9 / 76.7 / 83.5° | 73.9 / 76.7 / 83.5 ✓ | exact (headless-axis convention) |
| CMS Λ = 17 / 37 TeV → ħc/Λ | "< 10⁻²⁰ m" | 1.16×10⁻²⁰ / 5.3×10⁻²¹ m | CMS-EXO-24-011 (2026) |
| Neutron "half-life" | 878.4 s | τ·ln 2 = **608.9 s** | 878.4 s is the mean lifetime |
| Q_β from PDG masses | 0.7823 MeV | 0.7823 ✓ | — |
| Lifetimes ħ/Γ: W / Z / top / Higgs | "~10⁻²⁵ s" for all | 3.2 / 2.6 / 4.9 ×10⁻²⁵ s; **Higgs 1.6×10⁻²² s** | PDG widths |
| Compton frequencies: e / μ / p / top | "~10²⁰–10²⁴ Hz" | 1.24×10²⁰ / 2.55×10²² / 2.27×10²³ / 4.18×10²⁵ Hz | right ballpark for known particles |
| Earth orbital speed | 30 km/s = 0.01% c | 29.78 km/s = 0.0099% c ✓ | — |
| Lens split 0.3954″ − 0.3943″ | "1.159 mas" | **1.100 mas** | B0218+357 measured separation 0.335″; PKS 1830-211 ~1″ |
| Wide-binary γ → velocity boost | "γ ~ 1.41 → 19–41%" | √1.41 = 1.187 (+19%); γ − 1 = +41% | the paper's range mixes the two conventions; Chae 2023: γ = 1.43 (acceleration), velocity boost 1.18 ± 0.06 |
| Highest published wide-binary γ | "1.32–2.07" | — | 1.60 (+0.24) → upper edge 1.84 < 2.07 (Chae et al. 2026) |
| Newtonian accel., 1 M☉ at 3,000 AU | "< 1.2×10⁻¹⁰ m/s²" | 6.6×10⁻¹⁰ m/s² | 1.2×10⁻¹⁰ m/s² is MOND's a₀, reached at ~7,000 AU for 1 M☉ |
| DM mass inside a 3,000-AU orbit | "DM cannot explain" | ~1.3×10⁻⁷ M☉ | vs ~1–2 M☉ of star — DM is dynamically irrelevant here, as ΛCDM expects |
| Galactic shear across 3,000 AU | (tie-breaker mechanism) | ~0.4 m/s | vs orbital speeds 200–400 m/s — the coupling the tie-breaker needs is ~0.1% scale, unquantified in the paper |
| Milky Way Ω at 50 kpc | ~1.4×10⁻¹⁶ rad/s | 1.43×10⁻¹⁶ ✓ | for v = 220 km/s |

## Appendix B — Sources (all opened and read during this check)

1. CODATA 2022 inverse fine-structure constant 137.035999177(21) — NIST, via [Fine-structure constant (Wikipedia, quoting CODATA 2022)](https://en.wikipedia.org/wiki/Fine-structure_constant); NIST constants portal: [physics.nist.gov/cuu/Constants](https://physics.nist.gov/cuu/Constants/)
2. Particle Data Group, *Review of Particle Physics* (2026) — [pdg.lbl.gov](https://pdg.lbl.gov/); quark masses [PDG summary table](https://pdg.lbl.gov/2021/tables/rpp2021-sum-quarks.pdf); heavy charged-lepton limits [PDG listings](https://pdgweb.lbl.gov/2022/listings/rpp2022-list-charged-lepton.pdf)
3. Muon g−2 final result & SM 2025 prediction (a_μ^SM = 0.00116592033(62); agreement 0.6σ) — [APS Physics 18, 116 (2025)](https://physics.aps.org/articles/v18/116); [University of Washington / Fermilab release](https://www.washington.edu/news/2025/06/03/muon-g-2-announces-most-precise-measurement-of-the-magnetic-anomaly-of-the-muon/)
4. Electron g−2: QED prediction 0.001159652181643(764) vs experiment 0.00115965218059(13) — [Precision tests of QED (Wikipedia, with primary refs)](https://en.wikipedia.org/wiki/Precision_tests_of_QED); [Anomalous magnetic dipole moment](https://en.wikipedia.org/wiki/Anomalous_magnetic_dipole_moment)
5. Ropelength — [Ropelength (Wikipedia)](https://en.wikipedia.org/wiki/Ropelength); [Denne, Diao & Sullivan (2006)](http://ia801500.us.archive.org/17/items/arxiv-math0408026/math0408026.pdf); [Ashton et al. (2011)](https://projecteuclid.org/journals/experimental-mathematics/volume-20/issue-1/Knot-Tightening-by-Constrained-Gradient-Descent/em/1317924390.full)
6. Ideal-trefoil writhe ≈ 3.42 — [arXiv:2501.02139](https://arxiv.org/html/2501.02139v1)
7. GPS relativity (+45 − 7 ≈ +38 µs/day; Ashby) — [Ohio State Astronomy 162](https://www.astronomy.ohio-state.edu/pogge.1/Ast162/Unit5/gps.html?v=1)
8. Hubble tension (Planck 67.4 ± 0.5; SH0ES 73.04 ± 1.04) — [CERN Courier](https://cerncourier.com/a/the-hubble-tension/); Planck Legacy Archive: [pla.esac.esa.int](https://pla.esac.esa.int/)
9. Migkas et al. 2021 (expansion axis (280°, −15°), ~9%) — [arXiv:2103.13904](https://arxiv.org/abs/2103.13904)
10. Land & Magueijo axis of evil (−100°, +60°), as quoted in Longo (2007) — [PDF](https://pdfs.assets.alphaxiv.org/0707.3793v1.pdf)
11. Shamir galaxy-spin dipole axes — [arXiv:2011.03723](https://arxiv.org/pdf/2011.03723)
12. CMS dijet contact interactions, Λ = 17–37 TeV (CMS-EXO-24-011) — [arXiv:2603.25458](https://arxiv.org/html/2603.25458v1)
13. No-communication theorem — [Wikipedia](https://en.wikipedia.org/wiki/No-communication_theorem)
14. River model (Painlevé–Gullstrand) — [Hamilton & Lisle (2008), PDF](http://reprints.gravitywaves.com/Blackholes/Hamilton-2007_TheRiverModelOfBlackHoles.pdf)
15. Volovik, superfluid vacuum — [Lancaster EPrints postprint](https://eprints.lancs.ac.uk/id/eprint/32820/1/cpgrishaPostPrint.pdf)
16. Berezhiani & Khoury, superfluid dark matter, PLB 753 (2016) — [arXiv:1506.07877](https://arxiv.org/pdf/1506.07877); [published PDF](https://scoap3-prod-backend.s3.cern.ch/media/files/13127/10.1016/j.physletb.2015.12.054_a.pdf)
17. Mistele, McGaugh & Hossenfelder (2022), superfluid-DM lensing tension — [A&A preprint PDF](https://astroweb.case.edu/ssm/papers/aa43216prepub.pdf)
18. Jacobson (1995), thermodynamics of spacetime — [study guide with full references](https://sammiezx.github.io/horizon-thermodynamics/learning/jacobson-1995.html)
19. Neutron lifetime (bottle 878.4 ± 0.5 s vs beam 888.0 ± 2.0 s) — [Fornal, arXiv:2306.11349](https://arxiv.org/pdf/2306.11349)
20. Landau critical velocity in superfluid helium ≈ 58–60 m/s — [arXiv:1807.08464](https://arxiv.org/pdf/1807.08464)
21. BAO / plasma sound speed c/√(3(1+R)) — [EmergentMind BAO reference](https://www.emergentmind.com/topics/baryon-acoustic-oscillations-bao)
22. LIGO / GW Open Science Center — [gwosc.org](https://gwosc.org/)
23. **Gaia DR4 release, 2 December 2026** — [ESA Gaia Bulletin archive](https://www.cosmos.esa.int/web/gaia/bulletin-archive); [MPIA release story](https://www.mpia.de/6498503/2026_12_GaiaDR4_EN)
24. Gaia DR4 Content & Properties (≈33M non-single-star entries; 5.9M two-body orbits; ~23M resolved pairs; 2.8B sources) — [OpenAlex record W7242604104](https://openalex.org/W7242604104); [DR4 astrometric binary processing, arXiv:2612.04623](https://arxiv.org/abs/2612.04623v1)
25. Chae (2023), wide-binary acceleration boost γ = 1.43 ± 0.06; projected velocity boost 1.18 ± 0.06 (DR3) — [ApJ 952:128, arXiv:2305.04613](http://arxiv.science/abs/2305.04613)
26. Chae et al. (2026), 36 wide binaries with 3D velocities, γ = 1.60 (+0.24/−0.14) — [arXiv:2601.21728](https://arxiv.org/abs/2601.21728v1)
27. Banik et al. (2024), Newton preferred over MOND at 19σ (DR3) — [MNRAS 527:4573; arXiv:2311.03436](https://arxiv.org/abs/2311.03436?context=astro-ph)
28. Cookson et al. (2026), no MOND boost in high-purity wide binaries — [MNRAS (Oxford Academic)](https://academic.oup.com/mnras/article/547/2/stag342/8497444)
29. Estimator-forensics re-analysis (2026): γ = 1.05 [1.04, 1.07] on Chae's sample; γ = 1.4 rejected at ~16σ; MOND+EFE predicts γ ≈ 1.35–1.40 (+18% velocities) — [arXiv:2608.24556](https://arxiv.org/pdf/2608.24556)
30. JVAS B0218+357 (separation 0.335″) & PKS 1830-211 (~1″ Einstein ring) — [NRAO, "Gravitational Lenses" (PNAS classics)](https://www.aoc.nrao.edu/~smyers/class/pnas/pnas.html); [IOP, ApJ 738:37 (lens redshifts & 335 mas separation)](https://iopscience.iop.org/article/10.1088/0004-637X/738/1/37)

*Prepared December 11, 2026, from the complete Version 7.5 Final document (received as an attachment; ends "END OF DOCUMENT — VERSION 7.5 FINAL"). Method: full close read; independent recomputation of every checkable number (script and output preserved as `computations.py` / `computations.txt`); every factual claim compared against the published sources above, each opened and read. Databases: PDG, NIST/CODATA, arXiv/NASA ADS literature, ESA Gaia, CERN/CMS, Planck Legacy Archive, Fermilab, LIGO/GWOSC. (An earlier draft based on a truncated copy was discarded at the requester's direction and its conclusions withdrawn; this is the sole assessment.)*
