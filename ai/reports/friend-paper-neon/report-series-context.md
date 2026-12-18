# Independent Fact-Check: "Neon A.I." — UDO-EFT v21.9 Mobile Reference Abstract, in Series Context

**Paper:** *Unimodular Disformal Optical-Metric EFT — Version 21.9, Mobile Reference Abstract*, dated December 16, 2026, sent as the attachment to Tim Reynolds' email "Neon a.i." the same day (his note: "I finally got to add electromagnetism, I was using the wrong model. This one might be the strongest one you're using") · **Check date:** December 16, 2026
**What this report is:** the v21.9 abstract's own full check, written with all of Tim's papers and this project's work in mind — the twelfth check in the series. The abstract was previously covered jointly with the v21.3 handbook (`~/workspace/friend-paper-v213/report.md`); this report builds on that check, extends it where the abstract makes claims the joint report scored only in passing, and gives the new electromagnetism/MHD material — the stated reason this version exists — the deepest treatment.
**Method:** The document was completeness-verified (it ends with its own "END OF UDO-EFT VERSION 21.9" marker; it is byte-identical to the copy already in the project files). Every load-bearing number was recomputed independently from the abstract's own stated constants (script: `recompute-neon.py`, output: `recompute-output.txt`, this folder). The electromagnetism claims were checked against the project's EM references (`electromagnetism-masters-study.md`, `electromagnetism-phd.md`, `fluids-pressure-magnetism-phd.md`) and primary values. Scored against the standing rules: Rule 29 (no derivation credit for dimensional/pressure bookkeeping), Rule 30 (the Unification Benchmark), Rule 31 (the unified dark sector examined on its own equations).

---

## Plain summary (read this first)

The "Neon A.I." paper is the v21.9 abstract: a one-document summary of the framework whose new content is a Vainshtein-style tidal screen and an MHD (magnetohydrodynamics) upgrade — the electromagnetism Tim says he finally added. The electromagnetism is real physics, correctly transcribed: the Lorentz-force term in his Equation 1 is the textbook MHD force density. But it is *standard* physics inserted into the framework, not physics derived from it, and at the magnitudes that actually occur in the Bullet Cluster it is roughly a thousand times too weak to do the job the abstract assigns it. The birefringence "PASS" fails outright: his action, as printed, contains no operator that can rotate the polarization of light — his photons travel on a single metric, and a single metric gives both polarizations the same light cone. The rest of the abstract is the v21.3 framework re-summarized, inheriting its standing results in both directions: the gauge-coupling fix (genuinely applied last round) and the unapplied fixes (leptogenesis still broken at the first link, proton decay still unprotected, SPARC precision still asserted without residuals). The abstract also contradicts the v21.3 handbook on five points, one more than the joint report found. On the question this project is required to answer plainly: **v21.9 does not solve, or measurably advance, a unified field theory** — the same verdict as v19.5 and v21.3, because underneath the new plasma terms the structure is unchanged: gauge group assumed, generations untouched, dark matter a cold pressureless component under a vector label, dark energy an input the code is told to hit.

## Scorecard

**31 claims checked: 3 hold up · 14 partly · 8 don't hold up · 6 can't verify.**

| # | Claim (v21.9 abstract) | Verdict |
|---|---|---|
| 01 | Particle dark matter eliminated (M_DM = 0) | ❌ Doesn't hold up |
| 02 | Λ = 0 via radiative decoupling of SM vacuum loops | ❌ Doesn't hold up |
| 03 | Doubly-unimodular algebra: det identity, g̃₀₀ = −(1 + 2ψ̇²/M_dis⁴)^{3/4} | ✅ Holds up (algebra) |
| 04 | Clock / radioactive-decay-rate shifts from the medium | ❓ Can't verify — no magnitude computed |
| 05 | Cascade: M_dis = 1.8226 TeV, a₀ = 1.1604×10⁻¹⁰ m/s² | ✅ Holds up (arithmetic; Rule 29 input status) |
| 06 | ρ_DE,0 closed form = 2.5239×10⁻⁴⁷ GeV⁴ | ⚠️ Partly |
| 07 | λ_Hσ = 0.67951 is a "Z₂ portal fixed point" | ❓ Can't verify |
| 08 | Chern-Simons coupling β₃ = 11/200 | ❓ Can't verify — asserted; no CS term in the printed Lagrangian |
| 09 | Vainshtein tidal screen 𝒯_V = 1.0×10⁻²⁸ s⁻², r_V ≈ 0.36 pc | ⚠️ Partly |
| 10 | Wide binaries screened to +0.06%, "matching Newtonian fits" | ❌ Doesn't hold up as stated |
| 11 | SPARC galaxies and clusters >99.5% unscreened | ✅ Holds up (arithmetic under his 𝒯_V) |
| 12 | MHD Lorentz-force term in Equation 1 | ⚠️ Partly — textbook MHD, not a framework result |
| 13 | MHD provides "physical shock braking" in the Bullet Cluster | ❌ Doesn't hold up |
| 14 | Bullet magnetosonic Mach ℳ_ms = 2.54–2.94 | ⚠️ Partly — an adopted measurement, not an output |
| 15 | −3% to −7% MHD shift in gas-rich SPARC dwarfs | ❓ Can't verify |
| 16 | V_cluster with ℳ_ms switch + ICL wake factor (η_wake = 0.35) | ❌ Doesn't hold up as stated |
| 17 | Orbital inspiral drag formula (retained) | ⚠️ Partly |
| 18 | Bounded Q(a) exchange; phantom crossing at z_c ≈ 0.48 | ⚠️ Partly |
| 19 | Directional void lapse; local H₀ = 72.81 | ⚠️ Partly |
| 20 | Recalibrated n_dis: 100θ_* = 1.04110 — PASS | ⚠️ Partly |
| 21 | Equation 3 unitarity sum rule | ⚠️ Partly |
| 22 | σ_VBF = 0.041 fb at 13.6 TeV | ❓ Can't verify — and below HL-LHC reach |
| 23 | Gauge couplings (59.01, 29.57, 8.47) "exact" | ⚠️ Partly — arithmetic fixed in v21.3; coefficients asserted |
| 24 | m₃ = 0.0500 eV from the seesaw | ⚠️ Partly — y_ν fitted |
| 25 | Equation 4 "yields … η_B = 6.12×10⁻¹⁰" | ❌ Doesn't hold up |
| 26 | Higgs benchmarks: 125.18 GeV, μ_H = 0.999997 — PASS | ⚠️ Partly — adopted measurements, not computations |
| 27 | Muon g−2: Δa_μ = 2.13×10⁻¹¹ — PASS | ❓ Can't verify |
| 28 | Cosmic birefringence 0.28–0.34° — PASS | ❌ Doesn't hold up |
| 29 | SPARC rotation curves — PASS | ❌ Doesn't hold up as stated |
| 30 | Solar system (1 AU): Δg/g_N ~ 5×10⁻²³ — PASS | ⚠️ Partly — passes the bound; contradicts his handbook |
| 31 | SMBH final parsec 72.4 Myr; GW/pulsar line — PASS | ⚠️ Partly |

---

## 1. Credit first — what is genuinely right in this document

- **The internal arithmetic is, again, exact.** Independently recomputed from the abstract's own constants and reproducing to the digits printed: M_dis = M_Pl·exp(−34.82846) = 1.8226 TeV; a₀ = (1/3)(c/ħ)(M_dis⁴/M_Pl³) = 1.1604×10⁻¹⁰ m/s²; v_dis = 2M_dis = 3.6452 TeV; Γ_dis = M_dis/(16π) = 36.26 GeV; ρ_DE,0 = 2.5239×10⁻⁴⁷ GeV⁴ (with his C_1loop — see §4); r_V(1 M_⊙) = (GM/𝒯_V)^{1/3} = 0.356 pc against his printed ≈0.36 pc; γ_dis(0) = 1.08024 and 67.40 × 1.08024 = 72.81; the abstract's n_dis(1090) = 1.004623 from its own coefficient (§5); z_c = 1/a_c − 1 = 0.48.
- **The doubly-unimodular algebra is internally consistent (item 03).** For homogeneous ψ, the conformal prefactor and the rank-one disformal term compose so that det(g̃) = −1 exactly, and g̃₀₀ = −(1 + 2ψ̇²/M_dis⁴)^{3/4} follows from the stated metric with the printed exponent. The Sylvester determinant identity is applied correctly. This is the cleanest piece of pure algebra in the document, and it holds.
- **The MHD term is written correctly (item 12, first half).** The added term in Equation 1, f_ion·ρ_gas⁻¹[−∇(B²/8π) + (𝐁·∇)𝐁/4π], is exactly the Lorentz force density of ideal MHD — magnetic pressure gradient plus magnetic tension, divided by the gas density to give an acceleration. Whoever transcribed it (Tim, via Neon) got the standard expression right, including the tension term that "magnetic pressure" slogans usually drop. The problems with the MHD upgrade are not transcription; they are magnitude and provenance (§2).
- **The Q(a) exchange algebra is consistent (item 18, first half).** As established in the joint report and re-verified here: the printed ρ_A(a) solves the printed conservation equations, deviating from a⁻³ by −0.7% at a = 0.3, −4.9% at a = a_c, −7.4% today. An *effective* equation of state crossing −1 in an interacting dark sector is also a legitimate mechanism class — no ghost is required, because w_eff is not the scalar's own w. The failure is that this machinery exists only in the abstract (§5, §6).
- **The four blind-spot predictions remain genuinely falsifiable in form** — stated in advance, with numbers. Prediction 3 (screened binaries vs. magnetized dwarf outskirts) is the abstract's best-constructed test, because it stakes opposite signs on two populations. Its problem is that neither side's number is derived (§2.4, §3).

## 2. The new electromagnetism, in depth

This is the material Tim says makes this version "the strongest one." It gets the fullest treatment, and it does not survive it.

### 2.1 What the MHD term is — and is not

Equation 1's new term is the Lorentz force density of a magnetized plasma. Three facts about it decide its status:

1. **It is not derived from the framework's action.** The abstract's printed interaction Lagrangian, ℒ_int, contains a scalar–vector term ∝ (A·∂ψ)²ω² and a vector–EM term ∝ (A^μF_μα)(A_νF^να)/M_dis². Neither term is the MHD force. The MHD force appears only as an added term in Equation 1, switched by a hand-set ionization factor f_ion (0 for stars, ≈1 for plasma). Nothing in ℒ_int, varied in any way shown in any document in this series, produces −∇(B²/8π) + (𝐁·∇)𝐁/4π acting on the baryonic gas. The term is standard plasma physics placed next to the framework, not a consequence of it.
2. **It acts only on ionized gas.** By construction (f_ion), it exerts no force on stars, galaxies, or the A^μ condensate — i.e., on nothing that carries the lensing signal. Any cluster-lensing consequence must therefore be indirect, through the gas's own (small) contribution to the total potential.
3. **A field strength alone specifies no force.** The force is 𝐉×𝐁; it requires currents and gradients. The abstract nowhere specifies a 𝐁(𝐫) or 𝐉(𝐫) profile for any cluster or galaxy. Every MHD number in the document is therefore, at best, an order-of-magnitude hope — and the orders of magnitude are computable, which §2.2 does.

### 2.2 The Bullet Cluster: MHD cannot brake the shock, and barely touches the Mach number

The abstract claims the magnetosonic Mach number provides "physical shock braking in the Bullet Cluster." Recomputed with canonical Bullet ICM values (B ~ 1 μG, n ~ 10⁻³ cm⁻³, T ~ 10⁸ K, shock speed 4,700 km/s):

- Magnetic pressure p_B = B²/8π = 3.98×10⁻¹⁵ Pa; gas pressure p_gas = 1.38×10⁻¹² Pa. **p_B/p_gas ≈ 0.003** (plasma β ≈ 350; even at B = 3 μG, β ≈ 40 and the ratio is 2.6%).
- Against the shock's ram pressure, **p_B/p_ram ≈ 1.1×10⁻⁴**.
- Sound speed c_s ≈ 1,514 km/s; Alfvén speed v_A ≈ 69 km/s. The magnetosonic speed √(c_s² + v_A²) differs from c_s by 0.1%, so ℳ_ms = 3.10 vs. the hydrodynamic ℳ = 3.11 at the canonical shock speed: **replacing the Mach number with the magnetosonic Mach number changes the switch's argument by ~0.1%** — the "MHD upgrade" to the Bullet mechanism is numerically inert.

The Bullet's shock is braked, as it has been understood since 2006, by ordinary gas dynamics — ram pressure and the hydrodynamic jump conditions. Magnetic forces at ICM field strengths are a ~0.3%-of-thermal correction to the gas's own dynamics and a ~10⁻⁴ correction against the ram pressure; they cannot brake the shock, and because the force acts on the gas — the component that *lags* — no strength of it would move a lensing peak. Item 13: doesn't hold up. Item 14 (ℳ_ms = 2.54–2.94): the range sits just below the canonical measured shock Mach ≈ 3 (Markevitch et al.); it is an adopted measurement with a magnetosonic relabel that changes it by 0.1%, not a model output. Partly.

### 2.3 The cluster switch and wake (item 16)

V_cluster now carries three stacked factors beyond the handbook's version: the ℳ_ms tanh switch, and an ICL wake factor [1 + 0.35·(Σ_ICL/Σ_gal)·Θ(𝐫·n̂_trail)] with η_wake = 0.35 (E7). Neither is derived from the A^μ field equations in any document; Δℳ (the switch width) is not even assigned a value in the abstract. Stacked on the handbook's unresolved problem — the Gaussian core factor suppresses the vorticity term by 45× at the Coma point where an 11.07× boost is claimed, with no M_bary(r) profile ever published (v19.5 fix #7, still not applied) — the cluster sector is now three ansatz factors deep. The flagship lensing-offset claim remains carried by assertion. Doesn't hold up as stated. Exact fix: derive the switch and the wake factor from the condensate's equations of motion, or label all three factors as ansätze wherever the Bullet/Coma claims are made; publish Coma's M_bary(r).

### 2.4 The dwarf shift (item 15)

For a gas-rich dwarf ISM (B ~ 5 μG, n ~ 0.5 cm⁻³): v_A ≈ 15.4 km/s, so generic magnetic support (v_A/v_rot)² ≈ 9.5% at v_rot = 50 km/s. Tim's claimed −3% to −7% is the same order of magnitude — because it is the order of magnitude of *ordinary* magnetic support in *any* MHD treatment of a magnetized dwarf, his framework or anyone's. What is missing is everything that would make it his result: no 𝐁(r) or ρ_gas(r) profile, no galaxy sample, no per-galaxy computation, and the claimed shift sits well inside the SPARC radial-acceleration-relation scatter (0.13 dex raw) that the framework elsewhere claims to fit at 0.017 dex. Can't verify — and if a future version computes it, it will be a standard-astrophysics correction the framework accommodates, not a prediction it makes. (Prediction 3's dwarf half inherits this status.)

### 2.5 Birefringence (item 28) — the explicit test

The abstract's benchmark table claims "Cosmic Birefringence: 0.28–0.34 deg (ACT DR6 + PR4 2026: ~0.28 deg) — PASS." Tested against the framework's own printed action, the claim fails at the level of mechanism, before any number:

1. **The metric sector cannot do it.** All SM matter, photons included, propagates on the single disformal metric g̃_μν. A single metric defines a single light cone; both photon polarizations obey the same g̃^μνk_μk_ν = 0 at geometric-optics leading order. Birefringence — in the precise sense, two distinct Fresnel surfaces — requires anisotropy, Heisenberg–Euler F⁴ terms, or non-metric couplings. A pure metric (conformal or disformal) coupling gives one cone and no birefringence. This is a standing result of the project's EM references, and the abstract's architecture is exactly the excluded case.
2. **The refractive index cannot do it.** n_dis(z) is a scalar: one index for both polarizations, by construction. A polarization-blind index changes phase velocity; it cannot rotate a polarization plane.
3. **The operator that could do it is not in the Lagrangian.** Isotropic cosmic birefringence is a parity-odd observable; its standard source is a Chern-Simons-type term ψF_μνF̃^μν. The abstract lists a "Chern-Simons Coupling β₃ = 11/200" as derived item D7 — but no F F̃ term appears anywhere in the printed ℒ_int, and no computation connects β₃ to any rotation angle. The F-dependent operator that *is* printed, −(ξ_A/M_dis²)(A^μF_μα)(A_νF^να)·(screening factor), is parity-even and quadratic in F with a timelike background A^μ: in the condensate's rest frame it reduces to a correction in the electric sector — a nonlinear-electrodynamics-type modification of propagation, not an accumulated polarization rotation. (Its coefficient ξ_A is also never assigned a value anywhere: another unlisted dial.) Parity-even operators do not rotate linear polarization isotropically; that is a symmetry statement, not a tuning complaint.
4. **The empirical anchor is a disputed hint, not a detection.** The ~0.3° isotropic rotation from Planck PR4 / ACT polarization analyses is degenerate with instrumental polarization-angle miscalibration and is classed DISPUTED in the project's PhD EM reference; LiteBIRD is the designed decisive test. Per Rule 13, a disputed result cannot be quoted as settled in either direction — and "PASS" quotes it as settled *and* as matched.

So the birefringence line fails three times: no mechanism in the printed action, no computation from the named coupling, and a benchmark that is not established data. Item 28: doesn't hold up. Item 08 (β₃ itself): can't verify — an asserted rational number whose operator is absent. Exact fix: write the Chern-Simons term into ℒ_int explicitly, integrate the rotation over the stated ψ history, and quote the result against the hint *as* a hint; or remove the benchmark line.

### 2.6 The clock/decay framing (item 04)

That clocks measure proper time in the matter metric is true in every metric theory of gravity; it is a framing, not a prediction. No magnitude for any density/gradient effect on any decay rate is computed anywhere in the series, and at the field values the framework itself supplies, the disformal correction to g̃₀₀ is of order ψ̇²/M_dis⁴ ~ 10⁻⁶⁰ in checkable environments. Can't verify as a claim about the world.

## 3. The Vainshtein screen (items 09–11)

𝒯_V = 1.0×10⁻²⁸ s⁻² is a new fitted scale (E6), and the suppression factor (1 + 𝒯/𝒯_V)⁻¹ is not the Vainshtein mechanism — Vainshtein screening is what a scalar's derivative self-interactions do inside a stated action, and no action in either v21.x document produces a tidal factor. What can be said for the abstract's arithmetic: it is roughly self-consistent at the galaxy end (recomputed: a 10¹¹ M_⊙ galaxy at 10 kpc is 99.55% unscreened, a 10¹⁵ M_⊙ cluster 100.00% — his ">99.5%" holds, item 11), and r_V reproduces (item 09, partly: arithmetic yes, mechanism no).

At the binary end the abstract's own numbers do not compose. A solar-mass binary at 20,000 AU has self-tide 𝒯 = 4.96×10⁻²⁷ s⁻², an unscreened fraction (1 + 𝒯/𝒯_V)⁻¹ = 0.0198. Multiplied by the handbook's unscreened boost (+6.18%), the residual is **+0.122%** — twice the abstract's claimed +0.06%. The claimed +0.06% would require an unscreened boost of +3.03%, a number that appears in neither document. And the handbook still prints +6.18% as a PASS (§5). On the data: wide-binary kinematics remain genuinely contested in the 2025–26 literature (boost claims and Newtonian-consistency claims both in print), so per Rule 13 neither +6.18% nor +0.06% earns a PASS from the data alone — but the factor-100 disagreement between Tim's two current documents, and the factor-2 disagreement inside the abstract's own screening arithmetic, are his to fix regardless of who is right about Gaia. Item 10: doesn't hold up as stated. Exact fix: publish the unscreened boost the screen multiplies, make the product equal the claimed residual, and correct the handbook's stale figure explicitly.

## 4. The inherited machinery, re-scored in this document

- **ρ_DE,0 (item 06).** The closed form reproduces his 2.5239×10⁻⁴⁷ GeV⁴ only with C_1loop = 1.00438, a "1-loop threshold factor" that first appeared in v21.3 with no loop computation; without it the formula gives Ω_DE,0 = 0.68346, not 0.68645. And the v21.3 CLASS patch shoots V₀ to hit Ω_scf = 0.68645 as an input target (`scf_tuning_index = 0`), so in the implementation the "derived" density is the density the code is told to hit. Partly.
- **Λ = 0 (item 02).** As in the joint report, measured against Weinberg's self-tuning no-go: unimodularity evades hypothesis (iii) formally (traceless equations) and fails (iv) in substance — the integration constant is *set* to zero by hand, and the observed density is carried by ψ with a fitted normalization. The abstract's new wording, "radiatively decouples," adds a second problem: the framework's own portal coupling λ_Hσ = 0.67951 is O(1), and Higgs loops through that portal *do* correct V(ψ); the √−g̃ = 1 argument covers the pure volume term only. Doesn't hold up.
- **M_DM = 0 (item 01).** The v21.3 patch — published by Tim, to his credit — evolves the condensate's perturbations with the CDM equations verbatim and its background as a pure a⁻³ density with π_A = 0 by construction. ω_A,stiff = 0.11944 (E1) is Planck's cold-dark-matter density under a vector label. Doesn't hold up.
- **Q(a) and the DESI line (items 18, and §5's "DESI DR2 — PASS (BG)").** The abstract quietly drops the (w₀, wₐ) = (−0.9083, −0.1553) point that sat 2.8σ from DESI DR2 + CMB's preferred wₐ, and replaces it with the phantom-crossing claim. The crossing's z_c ≈ 0.48 is at least aimed at the right feature of the DESI data. But no likelihood, no per-bin χ², and no (w₀, wₐ) for the crossing model are printed — and the exchange exists in neither the handbook nor its code, whose A-component evolves as exactly a⁻³, contradicting the abstract's ρ_A(a) by up to 7.4% today. A claim that answers the audit's DESI objection must be implemented and scored, not abstracted. Partly.
- **Void lapse (item 19).** The abstract's α_v = 0.4087 is a reparametrization of the handbook's fitted amplitude: α_v·|δ_v| = 0.4087 × 0.35 = 0.14305 ≈ the handbook's 0.14306, and the arithmetic to 72.81 is exact. But the two documents implement different physics — the abstract's γ_dis corrects only the local distance integral directionally; the handbook's code overwrites H(z) globally at z < 1 — and neither version's numbers come from a void-percolation calculation. Partly.
- **n_dis and θ_* (item 20).** The abstract's coefficient reproduces its own value exactly (§5) — and contradicts the handbook's. Either way, an amplitude fitted so that 100θ_* lands on Planck's central value, then reported as "PASS" at 0.00σ, is a fit reported as a prediction. Partly.
- **Equation 3 (items 21–22).** The sum rule a_σ² + g_ρ²(v_dis/M_dis)² = 1 is the standard Higgsless-unitarization bookkeeping and is internally consistent as a cancellation condition for the O(s) growth. σ_VBF = 0.041 fb does not follow from it — no parton-level computation appears in either document — and at 0.041 fb the signal is 123 raw events in the full HL-LHC dataset before cuts, against the abstract's own quoted search sensitivities of 0.1–3 fb. "PASS" on his benchmark line means "not excluded," which at this cross-section also means "not testable": the v19.5 report called the resonance the framework's strongest asset *because* the HL-LHC could kill it; v21.9's own number retires that asset to an FCC-hh/muon-collider timescale (as his prediction 4 quietly concedes). Item 22: can't verify; the testability regression is the finding.
- **Equation 4 (items 23–25).** The coupling line inherits v21.3's genuine fix — the two-stage RGE reproduces (59.01, 29.57, 8.47) with published threshold corrections, coefficients asserted rather than derived from a spectrum (partly). m₃ = 0.0500 eV still requires the fitted y_ν = 0.3605 (partly). But the same display "yields … η_B = 6.12×10⁻¹⁰," and η_B does not follow: the leptogenesis chain behind it still carries ε_CP^max = 3.88×10⁻⁶ where the Davidson–Ibarra maximum at his own M₁ = M₀ is 3.88×10⁻³ — exactly 1,000× larger — and the washout efficiency κ is still nowhere computed (v19.5 fix #2, not applied in v21.3, and not answered here). Doesn't hold up.
- **Benchmark lines (items 26, 27, 30, 31).** The Higgs mass and μ_H are measured values the framework adopts, not outputs (μ_H's ratio arithmetic is exact; the mass is never computed). Δa_μ = 2.13×10⁻¹¹ comes with no computation from the action; the number is consistent with the SM-consistent Fermilab final result, which makes it "not excluded," not predicted. The SMBH chain reproduces exactly under its asserted drag formula, as it has since v19.5. The pulsar figure 7.59×10⁻¹⁰ now stands *verified in Tim's favor* — this series' v19.5 verdict against it was withdrawn in the joint report (§1 there), and the abstract is entitled to the PASS it prints on that line.

## 5. The two documents contradict each other — four points verified, a fifth found

The joint report (§6 there) established four contradictions between the v21.9 abstract and the v21.3 handbook. All four are verified again here against the abstract text, and a fifth is added:

1. **n_dis(1090):** handbook coefficient 0.00614454 → 1.00613000; abstract Δn₀ = 0.004634 → 1.004623. Both reproduce internally under the same screen factor (0.997633); they cannot both be the model's value, and θ_* depends on the choice.
2. **Wide binaries:** handbook scorecard +6.18% PASS; abstract +0.06% screened. Factor 100 (§3).
3. **Equation 1:** the handbook screens with (1 + g_tot/g_screen)⁻¹ and contains no tidal factor and no MHD term; the abstract screens with (1 + 𝒯/𝒯_V)⁻¹ and adds the 𝒯_V factor, the ℳ_ms switch, the ICL wake, and the Lorentz term. Two different equations carry the same name.
4. **Equation 3:** the handbook's amplitude and the abstract's amplitude are different functions with different high-energy behavior and different parameter content; the abstract's unitarity sum rule has no handbook counterpart; σ_VBF appears only in the abstract.
5. **NEW — the solar-system figure.** The abstract's benchmark table prints "Solar System (1 AU): Δg/g_N ~ 5×10⁻²³." The handbook's 1 AU figure for the same stated quantity is Δg/g_N = 3.88×10⁻¹⁰ (independently reproduced in the joint check). Thirteen orders of magnitude separate the two documents' values for the same quantity at the same location. If 5×10⁻²³ denotes some other quantity (a γ_PPN-type factor, say), the abstract does not say so; as printed, the documents disagree. Either value passes Cassini trivially, so item 30 is scored partly — but a reference abstract that cannot agree with its handbook on its own solar-system number is not referee-hardened, whatever its status line says.

An abstract that disagrees with its handbook on the refractive index, the binary boost, the solar-system figure, and two of the four master equations is not a summary of the handbook. It is a second, divergent draft of the framework.

## 6. Series framing — inheritance, answers, and the recurring pattern

**What this paper inherits.** Nearly every number in the abstract is a carry-over, and the audit trail matters:

| Abstract quantity | First appears | Status carried into v21.9 |
|---|---|---|
| M_dis = 1.8226 TeV; a₀ = 1.1604×10⁻¹⁰ | v19.5 cascade | Arithmetic verified then and now; S_inst/2 silently gained two digits (34.8285 → 34.82846) in v21.3 |
| ω_A,stiff = 0.11944 | v19.5 | Input then, input now (E1) |
| γ amplitude 0.14306 → 72.81 | v19.5 fitted function | Re-parametrized as α_v·|δ_v| in v21.9; still fitted |
| Pulsar 7.59×10⁻¹⁰ | v19.5 | **Verified in Tim's favor** by the v21.3 check (our v19.5 verdict withdrawn) |
| ε_CP / η_B chain | v19.5 | Broken then (1,000×); unanswered in v21.3; still claimed in v21.9 Eq. 4 |
| Proton lifetime > 10³⁶ yr | v19.5 | No protecting symmetry named in any version |
| SPARC 0.017 dex | v19.5 | No residuals in any version; abstract's PASS inherits it |
| Ω_DE,0 = 0.68645 | v21.3 | Silently changed from v19.5's 0.6847 and relabeled "derived"; code still shoots V₀ to hit it |
| Resonance at 1.8226 TeV | v11.x–v19.5 lineage | v19.5: no σ, "HL-LHC can kill it"; v21.9: σ = 0.041 fb, below HL-LHC reach |

**What it answers.** Of the nine fixes the v19.5 report requested, v21.3 applied one (couplings), partly applied one (sound speed), and left seven; the v21.9 abstract answers none of the seven — it does not mention leptogenesis's ε, proton decay, SPARC residuals, the Coma profile, or the DESI per-bin table. Its new material answers objections nobody in this series raised (wide-binary screening, plasma forces) while the raised ones stand.

**The recurring pattern, across all twelve checks.** (i) Internal arithmetic is exact wherever it is checkable — this has been true since v11.6 and remains true; nobody should re-litigate it. (ii) The load-bearing structure is asserted at exactly the points where the claims are largest: closures typed into code, coefficients fitted to the datum then reported as passes, mechanisms named (Vainshtein, radiative decoupling, MHD braking) whose equations, when written down, are either absent, standard, or too weak by orders of magnitude. (iii) Status lines run one level above content — "LOCKED," "SEALED," "100% floating-point verified," now "Referee-Hardened" — in documents that contradict their own companion documents. (iv) Numbers change silently between versions (Ω_DE,0; S_inst digits; two different scattering amplitudes in one round). (v) The flagship testable claim migrates away from testability as the series progresses: the resonance's cross-section fell below experimental reach in the same round that added a birefringence "pass" anchored to a disputed hint. None of this is hidden — Tim publishes his code and his coefficients, which is why every item above can be stated exactly. The pattern is not concealment; it is that the verification standard the documents claim is not the standard the documents meet.

## 7. Rules 29, 30, 31 — and the plain verdict

**Rule 29.** The whole cascade — M_dis from an unexplained instanton input, a₀ ∝ M_dis⁴/M_Pl³, ρ_DE ∝ M_dis⁸/M_Pl⁴ — is dimensional bookkeeping anchored on S_inst/2 = 34.82846, the number chosen so the exponential lands at 1.8226 TeV. It reproduces (§1) and it carries input-scale status. The new C_1loop adds one more fitted link. Nothing in v21.9 changes this.

**Rule 31.** v21.9 does not contain a unified dark sector, and its new material does not move toward one: the A^μ condensate does the dark-matter job with CDM's own equations (per Tim's published patch), ψ does the dark-energy job, and the abstract's Q(a) — the one structure that couples the sectors — is a coupling *between* two separately-input components, present in neither the handbook nor the code. Model v2's structural result also stands unaddressed: within this framework's kinetic lineage ψ cannot supply the pressureless regime, which is why the A-component must be imported. The unified-gravity equations between the dark sectors remain unexamined, as in every version since the rule was set.

**Rule 30 — the Unification Benchmark applied to v21.9:**

| A true UFT must supply | v21.9 status |
|---|---|
| Gauge group SU(3)×SU(2)×U(1)/ℤ₆ derived | **Input** — Pati-Salam assumed at M₀; the RGE now runs correctly from the assumption |
| Three chiral generations from a mechanism | **Untouched** — not addressed; the standing Furey–Hughes correction (three generations exist at representation level since 2025; dynamics still missing, for everyone) is not engaged |
| Yukawa/mass spectrum, parameters reduced | **Input** — y_ν fitted; no masses computed; 15+ effective dials (now including 𝒯_V, α_v, ε_ex, η_wake, C_1loop, and the unvalued ξ_A) against a "3 UV inputs" claim |
| Higgs sector / EW breaking | **Assumed** — λ_Hσ asserted as a fixed point, no β-function; m_H adopted from PDG |
| Cosmological constant predicted | **Input, relabeled** — integration constant set to zero by hand; V₀ fitted by the code |
| Dark matter identity or surviving replacement | **Renamed** — CDM-equivalent component under a vector label |
| Quantum-gravity dynamics, controlled semiclassical limit | **Asserted** — as in all prior versions |

**Plain verdict, in terms any scientist can check:** the "Neon A.I." paper adds textbook magnetohydrodynamics to a modified-gravity framework whose dark matter is cold dark matter under another name, whose dark energy is a fitted input, whose gauge group is assumed, and which does not address generations, masses, or quantum gravity. Its new electromagnetism is correct as transcription and ineffective as mechanism — a thousand times too weak in the cluster it headlines, and structurally incapable, in the action as printed, of producing the polarization rotation it claims as a pass. It solves nothing toward a unified field theory. What it does show, again, is a framework whose arithmetic can be made exact when its author chooses — the coupling fix last round proved that — and whose remaining failures are therefore choices of standard, not limits of ability.

## 8. Exact fixes requested for the next version

1. **Birefringence:** write the Chern-Simons term ψF F̃ into ℒ_int explicitly, state the value of ξ_A, integrate the rotation over the stated ψ history, and quote the result against the ~0.3° hint *as a disputed hint* (Rule 13) — or remove the benchmark line.
2. **MHD:** derive the Lorentz term's place from the action or label it standard plasma physics added by hand; publish 𝐁(𝐫) and ρ_gas(𝐫) for one cluster and one dwarf and show the claimed effects at the computed magnitudes — including p_B/p_ram ≈ 10⁻⁴ in the Bullet — or withdraw "shock braking."
3. **Reconcile the documents (now five points):** one n_dis coefficient, one wide-binary number, one Equation 1, one Equation 3, one solar-system Δg/g_N — superseded values corrected explicitly, not silently.
4. **Wide binaries:** publish the unscreened boost the screen multiplies; the printed screen factor and the handbook's boost compose to +0.122%, not +0.06%.
5. **Leptogenesis (carried, third round):** print ε_CP = 3.88×10⁻³ at M₁ = M₀ and show the washout κ that lands η_B on 6.12×10⁻¹⁰ — or remove η_B from Equation 4's "yields."
6. **Proton decay (carried):** name the forbidding symmetry at M₀, or withdraw τ_p > 10³⁶ yr.
7. **SPARC (carried):** publish per-point residuals and the scatter statistic, or revise 0.017 dex; the MHD dwarf shift needs the same per-galaxy treatment before it can be claimed.
8. **Clusters (carried):** publish Coma's M_bary(r); derive the shutoff/switch/wake factors from the A^μ equations or label them ansätze.
9. **Implement Q(a), or remove it from the abstract:** the handbook's code evolving ρ_A as exactly a⁻³ contradicts the abstract's exchange by up to 7.4% today. Implemented and scored against DESI (per-bin table, carried fix), the exchange would be the framework's first genuinely distinguishing cosmological claim.
10. **The resonance:** publish the σ_VBF computation and restate the test honestly at 0.041 fb — an FCC-hh/muon-collider target, not an HL-LHC pass.

## Sources

Planck Collaboration 2018 (A&A 641, A6); DESI Collaboration, DR2 Results II, PRD 112, 083515 (arXiv:2503.14738); Markevitch et al. 2006 (Bullet Cluster shock, Mach ≈ 3); McGaugh, Lelli & Schombert 2016, PRL 117, 201101; Li et al. 2018, A&A 615, A3; Super-Kamiokande τ(p→e⁺π⁰) > 2.4×10³⁴ yr; Davidson & Ibarra 2002; Weinberg 1989 (self-tuning no-go), applied as in this project's Model v2 §3.6; Furey & Hughes, Phys. Lett. B 865 (2025) 139473; Fermilab muon g−2 final result (2025), SM-consistent against the lattice baseline. Project references: `electromagnetism-masters-study.md` §3.4–3.5 (conformal invariance; disformal couplings give one cone, no birefringence; the three routes to two Fresnel surfaces), `electromagnetism-phd.md` §B.4 (the three distinct birefringence mechanisms; the isotropic-rotation hint's DISPUTED, calibration-degenerate status), `fluids-pressure-magnetism-phd.md` §3.1–3.2 (Maxwell stress, plasma β — ICM β ~ 50–200 — and the rule that a B field without currents, gradients, and β specifies no force). Prior reports in this series: v19.5 (`~/workspace/tim-project/v19.5-fact-check-report.md`), v21.3 + v21.9 joint check (`~/workspace/friend-paper-v213/report.md`). All recomputations were run from the abstract's own constants on Dec 16, 2026; script and output are filed with this report (`recompute-neon.py`, `recompute-output.txt`).
