# The Superfluid Pressure & Geometric Knot Model of Space-Time — Version 7.6 (Repaired Draft)

**Original model by Tim Brown (1998–2026). Repair prepared by Muse for Calvin Johns, December 11, 2026 — base philosophy unchanged; errors corrected and labeled.**

*An elasto-hydrodynamic framework for gravity, time, light, matter, and cosmos — rebuilt to be internally consistent, honestly parameterized, and credited to the published work it stands on.*

---

## Preface — what this document is, and the rules it was repaired under

This is Tim Brown's model. The philosophy is his, unchanged since 1998: space is a pressurized superfluid medium; matter is knots and vortices tied in that medium; gravity is the medium's pressure and flow; time tracks local pressure; galaxies are whirlpools in the flow. Nothing in this draft replaces that picture with a different one.

What changed is the workmanship. An independent fact-check of Version 7.5 (December 11, 2026; 58 claims checked against the Particle Data Group, CODATA/NIST, Fermilab, ESA Gaia, CERN/CMS, and the peer-reviewed literature) found correct arithmetic sitting next to numbers that contradict each other, measured values labeled as derivations, answers inserted where derivations were claimed, and published ideas presented without their authors. Version 7.6 repairs those defects — all of them traceable to the fact-check — under four rules:

1. **Every number is labeled.** **DERIVED** = it comes out of the model's own equations from stated inputs. **FITTED** = a parameter was adjusted to match a measurement. **QUOTED** = it is a published measurement or published mathematics, cited. **OPEN** = the model does not currently produce it. No number appears without its tag.
2. **Every repair is flagged in place.** A *Repair note* after each changed section states what was wrong in v7.5 and what changed, keyed to the fact-check's conflict list (A = vs. data, B = vs. theory, C = vs. itself).
3. **Dead claims are removed, not hidden.** Each removal is stated in place, with the reason, in plain language.
4. **Prior art is credited where it is used.** Standing on published work is normal science. It makes the model stronger, not weaker.

**One-line takeaway:** *Same ocean, same knots, same whirlpools — but now the numbers say what they actually are, the constants are counted out loud, and nothing claims a precision it doesn't have.*

### Master table — every headline number in this model, labeled

| Quantity | Value used in v7.6 | Tag | Source / note |
|---|---|---|---|
| Speed of light c | 299,792,458 m/s | QUOTED (defined constant) | SI definition; in the model, the ratio √(μ/ρ₀) is set equal to it — a definition, not a derivation |
| Sound speed of the medium c_s | c/√3 ≈ 0.577c | DERIVED from the model's locks; QUOTED as physics | Standard plasma sound speed (minus baryon correction — see §8.4) |
| Fine-structure constant α⁻¹ | 137.035999177 ± 0.000000021 | QUOTED (measured) | CODATA 2022. The knot formula gives 137.1745 — retained as a noted coincidence, **not** a derivation (§6.3) |
| Solar surface pressure drop | 4.2451 ppm | DERIVED from the model's §3.1 formula | Corrected from v7.5's misprinted 4.2412 ppm; clock effect 2.1226 ppm |
| Sun's Schwarzschild radius | 2,953.34 m | DERIVED from 2GM/c² | Exact; matches GR because the formula is GR's (§3) |
| Light bending at solar limb | 1.75″ | QUOTED | GR's measured value; reproduced via the river-model formulation (§3) |
| Mercury anomalous precession | 42.98″/century | QUOTED | GR's value, reproduced the same way |
| GPS net clock gain | ≈ +38 µs/day | QUOTED | GR + SR engineering value |
| Electron g−2, leading term | α/(2π) = 0.00116141 | QUOTED formula (Schwinger 1948) with QUOTED α | Full QED gives 0.001159652181643, matching experiment; the model claims only the leading term (§7.1) |
| Muon g−2 torsion term | Δa_μ = +4.51×10⁻⁶ | FITTED | One parameter, adjusted once to Fermilab's final value 0.001165920705 (§7.1) |
| Muon mass | 105.6583755 MeV | QUOTED (measured) | PDG. The v7.5 ladder's 105.655 MeV is retired (§6.3) |
| Tau mass | 1,776.86 MeV | QUOTED (measured) | PDG. Ladder's 1,787.96 MeV retired |
| Neutron mean lifetime | 878.4 s | QUOTED (measured, bottle method) | PDG. Half-life is 608.9 s — v7.5 mislabeled it (§7.2) |
| Neutron Q_β | 0.7823 MeV | QUOTED (from PDG masses) | Correct number in v7.5; it was never a knot output |
| QCD string tension σ | ≈ 1 GeV/fm | QUOTED | Standard QCD value |
| CMS contact-interaction limits | Λ = 17–37 TeV → lengths 1.16×10⁻²⁰ to 5.3×10⁻²¹ m | QUOTED | CMS-EXO-24-011 (2026). These are *upper limits on undetected structure*, not a detection of any core (§7.3) |
| Knot ropelengths (3₁, 4₁, 5₁, 6₁) | 16.374 / 21.17 / 23.55 / 28.30 | QUOTED (published mathematics) | Cantarella et al. and the tight-knot literature (§6.1) |
| Ideal trefoil writhe Wr | ≈ 3.41 | QUOTED (published mathematics) | Corrects v7.5's Wr = 3 (§6.2) |
| Milky Way rotation speed (outer) | ~200–220 km/s | QUOTED (measured) | No longer inserted as a model input; the galactic sector now runs on the Berezhiani–Khoury framework (§8.1) |
| MOND acceleration scale a₀ | 1.2×10⁻¹⁰ m/s² | QUOTED / FITTED (one galactic-sector parameter) | Milgrom 1983; emerges in Berezhiani–Khoury from their parameters (§8.1) |
| Hubble constant, two sides | 67.4 ± 0.5 (Planck) / 73.04 ± 1.04 (SH0ES) | QUOTED | v7.5's "~73.5" corrected to the published SH0ES value (§8.4) |
| Gaia DR4 release | December 2, 2026; 2.8 billion sources | QUOTED | ESA. v7.5 got this right |
| Wide-binary acceleration boost γ | 1.43 ± 0.06 (Chae 2023, DR3) — **contested** | QUOTED | Banik et al. 2024 prefer Newton at 19σ; Cookson et al. 2026 find no boost; a 2026 re-analysis finds γ = 1.05. Both sides stated in §8.2 |
| Wide-binary velocity boost | 1.18 ± 0.06 (Chae 2023) | QUOTED | A *different number* from γ — v7.5 mixed the two (§8.2) |
| Lens image separations | B0218+357: 0.335″; PKS 1830-211: ~1″ | QUOTED (measured) | v7.5's 0.3954″/0.3943″ figures matched neither and are withdrawn (§9.4) |
| Simulation outputs (4520.17 → 48.02; 99.9943%) | — | REPORTED, NOT REPRODUCIBLE | Attributed to the author's AI assistant in v7.5; no code, data, or parameter values exist. Replaced by a reproducible spec (§9.3) |

### The honest parameter census — "zero-parameter" is retired

v7.5's title claimed zero parameters. That claim is withdrawn. Here is every input the repaired model actually needs, counted out loud. A model with named parameters is not a failed model — every working theory in physics has them. A model that hides them cannot be tested.

| # | Parameter | Role | Value status |
|---|---|---|---|
| 1 | μ — shear stiffness of the medium | Sets c = √(μ/ρ₀) jointly with ρ₀ | Only the ratio is fixed (by c itself) |
| 2 | ρ₀ — baseline medium density | Sets c jointly with μ; reference for all pressure ratios | Unassigned |
| 3 | P₀ — ambient pressure of empty space | Reference pressure for the time signature τ | Unassigned (all results are ratios to P₀) |
| 4 | κ — quantum knot tension | Stabilizes knot cores; appears in the master equation and decay sections | Unassigned |
| 5 | Γ — mass-sink coupling | Strength of the pressure-sink term in the continuity equation | Unassigned |
| 6 | R_core — vortex core radius | Appears in the g−2 self-induction integral | Unassigned |
| 7 | m_bit — elementary circulation "bit" mass | Sets the vortex threshold Ω_c (§4.2) | Unassigned — Ω_c cannot be computed until this and #8 exist |
| 8 | a₀(core) — vortex core radius in the Ω_c formula | (Not to be confused with the MOND a₀ below — v7.5 used one symbol's neighborhood for two different things; they are now distinguished as a_core) | Unassigned |
| 9 | Δa_μ torsion coefficient | Muon g−2 correction term | **FITTED**: +4.51×10⁻⁶ (§7.1) |
| 10 | Galactic-sector parameters (Berezhiani–Khoury): superfluid particle mass m, interaction scale Λ, coupling α_BK | Generate the MOND-like galactic force law and a₀ | Published ranges exist in Berezhiani & Khoury (2015); not yet fixed for this model |
| 11 | a₀ (MOND) = 1.2×10⁻¹⁰ m/s² | Galactic acceleration scale | QUOTED from Milgrom phenomenology; in the BK framework it is a derived combination of #10 |

**Count: eleven named inputs, one of them fitted so far, the rest awaiting assignment.** That is the true starting position, and §11 states what assigning them would take.

---

## 1. Core postulates — the physical picture (unchanged)

**1.1 The medium.** Empty space is not an empty void; it is an invisible, zero-viscosity, high-pressure elastic superfluid — an "atmosphere" — at a baseline maximum ambient pressure P₀. Below a critical velocity it exerts no frictional drag, so planets and particles move through it freely.

> **Repair note (§1.1; fact-check Conflict B3).** v7.5 needed the medium to be a fluid (zero viscosity) and a solid (shear stiffness μ ≠ 0 carrying transverse light waves) at the same time, and never faced it. The repair adopts the stance used in the modern analogue-gravity literature: the medium is **viscoelastic** — its shear response is frequency-dependent, μ(ω). At the low frequencies of bulk flow it behaves as a frictionless superfluid; at optical frequencies it supports transverse waves at c. This is a postulate, stated as one, and it carries a hard experimental constraint the model must respect: laboratory resonator experiments bound any direction-dependence of light speed in such a medium to ~1 part in 10¹⁸, so the medium must be isotropic to at least that precision. The model does not yet derive that isotropy; it is listed as a requirement in §11.

**1.2 Mass as a low-pressure sink.** Matter does not pull on other matter across empty space. Particles displace and absorb ambient fluid pressure, creating a spherical low-pressure gradient around mass, as around a low-pressure weather system. Gravity is the inward push of high-pressure empty space driving objects toward low-pressure sinks.

> **Repair note (§1.2; fact-check §5h).** This picture has an honorable published address: it is the **Painlevé–Gullstrand "river model" of general relativity** (Painlevé 1921; Gullstrand 1922; Hamilton & Lisle, *Am. J. Phys.* 76, 2008), in which space itself is described as flowing inward toward a mass at the escape velocity √(2GM/r), and every clock and bending result of GR comes out of the flow. v7.6 adopts that framing explicitly (§3). The consequence is honesty in both directions: the model's gravity numbers agree with GR *because this is GR expressed in flow coordinates* — and any future claim to go beyond GR must produce a number the river model does not. What that would look like is stated in §3.3.

**1.3 Time as local fluid pressure.** Time is not an independent fourth dimension; it is the local oscillation and decay rate of subatomic structures, driven by external fluid pressure. Where pressure is highest (deep empty space), time runs fastest. Where pressure falls to zero — at light speed, or at a black-hole horizon — time stops.

**1.4 Particles as geometric knots and corkscrew waves.** Everything is made of the same medium:

- **Light (photons):** open, 90-degree self-balancing corkscrew wave-packets traveling at the medium's transverse wave speed, c.
- **Leptons (electrons, muons, taus):** self-contained, closed prime vortex knots (3₁ trefoils) capable of independent propagation.
- **Quarks and hadrons (protons, neutrons):** interlocked Borromean/Brunnian three-knot vortex braids joined at a tri-junction node, enforcing permanent confinement.

> **Repair note (§1.4; fact-check §7, prior art).** The knot picture of matter is not new, and that is a point in its favor: **Lord Kelvin proposed vortex-knot atoms in 1867**, and the idea has a continuous mathematical lineage through modern work on knot solitons (Faddeev–Niemi). Tim's version, arrived at independently from 1998, stands in a real tradition. What the tradition requires — and what §6 now states plainly — is that a knot earns the name of a particle only when a computed energy is set against a measured mass. Where v7.5 asserted that match, v7.6 labels it.

*Plain English: the picture stays exactly as Tim drew it. What changed is that the picture now carries its sources and its limits on its sleeve.*

---

## 2. The master fluid equation — stated as what it is

The model describes the medium with a coupled elasto-hydrodynamic system, combining compressible longitudinal flow (**v**) with a transverse elastic displacement (**u**, div **u** = 0), built on a superfluid order parameter ψ with ρ = |ψ|²:

1. **Momentum & shear:** ρ[∂**v**/∂t + (**v**·∇)**v**] = −∇P(ρ, ρ_knot) + μ∇²**u** − κ∇[∇²√ρ / √ρ]
2. **Kinematic shear coupling:** ∂**u**/∂t + (**v**·∇)**u** = **v**_⊥
3. **Continuity with mass sink:** ∂ρ/∂t + div(ρ**v**) = −Γ·ρ_knot
4. **Energy functional (Kirchhoff–Gross–Pitaevskii form):** E[ψ, **u**] = ∫ [ (κ/2)|∇√ρ|² + (½)ρ|**v**|² + (μ/2)|curl **u**|² + V_bend ] d³x

with three medium constraints:

1. **Transverse wave speed:** c = √(μ/ρ₀) = 299,792,458 m/s — *a defining relation: the ratio μ/ρ₀ is set by the measured c, not predicted by it.*
2. **Longitudinal sound speed:** c_s = √(B/ρ₀) = c/√3.
3. **Time signature:** τ = t₀·√(P_local/P₀).

> **Repair note (§2; fact-check §3, §5e–f).** Three repairs. (i) ψ was never defined in v7.5; it is now defined (order parameter, ρ = |ψ|²). (ii) The system is credited: this is the **Gross–Pitaevskii / Madelung** fluid formulation of a quantum condensate (Madelung 1926; Bohm 1952; Gross–Pitaevskii 1961), the standard mathematics of real superfluids, extended here with a shear sector and a sink term that are this model's own additions. (iii) The honest status is stated: **in v7.5, no result was ever actually derived from this system** — each result arrived by its own separate formula. In v7.6 the system stands as the model's *framework ansatz*: the equations a complete version of the theory must solve. Claims downstream are labeled by what actually produced them. The c_s = c/√3 lock is retained, with its real pedigree noted: c/√3 is the textbook sound speed of a relativistic plasma — and at recombination the baryon-loaded value is c/√(3(1+R)) ≈ 0.45c, which §8.4 now uses.

*Plain English: the big equation is the model's constitution, not its calculator. v7.6 says so, and labels every result by the tool that actually produced it.*

---

## 3. Gravity, velocity, time dilation, and singularity avoidance

**3.1 The local pressure and time-signature formulas.** Approaching a mass M creates an inward infall velocity v_infall² = 2GM/r and a corresponding pressure drop; motion at speed v creates a dynamic pressure drop:

P_local = P₀ · [ 1 − 2GM/(rc²) − v²/c² ],   τ = t₀ · √[ 1 − 2GM/(rc²) − v²/c² ]

**Worked example (corrected).** On the solar surface, the fractional pressure drop ΔP/P₀ is **4.2451 ppm** [DERIVED from the formula above with standard solar constants], yielding a clock-rate dilation Δτ/t₀ of **2.1226 ppm** [DERIVED]. The Sun's Schwarzschild radius is **2,953.34 m** [DERIVED from 2GM/c²]. Subatomic particles oscillate at their Compton frequencies — electron 1.24×10²⁰ Hz, proton 2.27×10²³ Hz [QUOTED, from PDG masses] — the right ballpark for v7.5's "~10²⁰ to 10²⁴ Hz," now stated per-particle instead of as a range.

> **Repair note (§3.1; fact-check Conflicts C9, B5).** (i) v7.5 printed 4.2412 ppm → 2.1206 ppm as exact outputs of its own formula; the formula with standard solar constants gives 4.2451 → 2.1226 ppm. Corrected above. (ii) The framing is now honest: the bracket under the root **is** the weak-field GR × SR clock factor, and the infall velocity √(2GM/r) is exactly the river model's flow speed. The solar numbers, Mercury's 42.98″/century [QUOTED], the 1.75″ light bending [QUOTED], and the GPS +38 µs/day [QUOTED] therefore come out matching GR *because the model, in this sector, is GR written in flow coordinates* (Painlevé 1921; Gullstrand 1922; Hamilton & Lisle 2008). That is a legitimate and elegant formulation — Einstein's theory does not care what coordinates it is written in — but agreement obtained this way is a consistency property, not independent confirmation.

**3.2 The zero-pressure limit.** At v = c, P_local = 0 and τ = 0: exceeding c would require negative pressure, so c stands as a mechanical limit of the medium. At a horizon (r_s = 2GM/c²), external pressure reaches zero and time freezes for the outside observer. Inside, the model postulates that knot tension (−κ term) halts collapse at a finite density — a "superfluid crystal" core — with Hawking radiation slowly returning pressure. *Status: the limits are GR's own [QUOTED behavior]; the crystal core is a hypothesis of this model [OPEN — no calculation exists yet].*

**3.3 What would count as a genuinely new gravity prediction.** Stated in advance, so the goalposts cannot move later: a number, computed from the master system of §2 with all parameters assigned, that (a) differs from GR's prediction, (b) by more than current experimental error bars, in (c) a measurement that exists or is scheduled. Examples of arenas where GR leaves measurable room: strong-field binary-pulsar timing, black-hole shadow diameters at the ~1% level, gravitational-wave ringdown overtones, and frame-dragging at microarcsecond scale. Until such a number exists, this model's gravity sector claims exactly what the river model claims: a physical picture of GR, not a replacement for it.

*Plain English: the gravity chapter now says "this is Einstein's theory seen as a flowing river" — which is true, published, and respectable — instead of "this beats Einstein," which the numbers never showed.*

---

## 4. The no-wind paradox — repaired

**4.1 Linear motion and the Landau criterion.** In a quantum superfluid, drag on a moving object appears only above the Landau critical velocity, v_L = min[ε(p)/p] over all excitation branches of the medium.

> **Repair note (§4.1; fact-check Conflict C3).** v7.5 set v_L = c by fiat. That contradicts v7.5's own §2: the medium has an acoustic branch traveling at c_s = c/√3 ≈ 0.577c, and the Landau minimum runs over *all* branches, so the model's own spectrum caps v_L at c/√3. (In the one superfluid measurable in a laboratory, helium, v_L ≈ 58 m/s — set by its excitation spectrum, nowhere near its sound speed's multiples.) **v7.6 adopts the internally consistent value: v_L = c/√3 for motion relative to the medium's local rest frame.** Earth, at 29.78 km/s = 0.0099% of c [QUOTED — v7.5's "30 km/s, 0.01%" was correct], is far below either bound, so the Michelson–Morley and clock-test conclusions stand. But the repair has a price, stated openly: taken at face value, the model now implies an onset of anomalous drag or Čerenkov-like emission for objects moving faster than ~0.577c relative to the cosmic rest frame — and ultra-high-energy cosmic rays, which arrive at far higher speeds without observed anomalous energy loss, constrain that implication severely. Reconciling this — for instance, if the relevant excitation spectrum is gapped, or drag is governed by the local co-moving flow of §3 rather than the cosmic frame — is **the model's sharpest open problem**, listed first in §11. v7.5 hid the contradiction; v7.6 keeps the philosophy and shows the wound.

**4.2 Rotational motion and the vortex threshold.** A rotating system nucleates quantized vortices above a critical spin rate (Feynman–Onsager law — Onsager 1949; Feynman 1955, credited in v7.5 and here):

Ω_c = [ ħ / (m_bit · R²) ] · ln(R / a_core)

The galactic spin itself is ~1.4×10⁻¹⁶ rad/s [DERIVED from v = 220 km/s at 50 kpc; v7.5's figure was right].

> **Repair note (§4.2; fact-check claim #12).** v7.5 printed Ω_c ~ 10⁻³⁵ rad/s and "19 orders of magnitude" of headroom. Neither can be checked, because m_bit and a_core are never assigned anywhere in v7.5 — with two free inputs, Ω_c can be placed at any value whatsoever. v7.6 labels the threshold **OPEN**: the whirlpool picture of §8 stands as the model's galactic postulate, but the claim that galaxies *must* vortex-lock cannot be made until m_bit and a_core are chosen, published, and held fixed. Choosing them is item 2 of §11.

*Plain English: the speed limit for "no wind" is now the one the model's own sound speed allows — and the draft says out loud that cosmic rays make that a problem to solve, not a detail to skip.*

---

## 5. Electromagnetism and entanglement — labeled as pictures, with their limits stated

**5.1 Electromagnetism as a 90-degree restoring twist.** A vertical displacement of the medium (electric field **E**) triggers an elastic shear restoring force (+μ∇²**u**) that overshoots at 90 degrees horizontally (magnetic field **B**); the twist snaps back vertically one step forward, producing the self-propelling corkscrew wave that is the photon. Beams, being patterns in the medium rather than objects in it, cross without colliding. *Status: a mechanical analogy consistent with E ⊥ B geometry [OPEN as a derivation]. Maxwell's equations — Gauss's, Faraday's, and Ampère's laws — have not yet been derived from the master system; until they are, this section is a picture of electromagnetism, not a derivation of it.*

**5.2 Entanglement as a shared vortex wave-state.** Paired particles formed together remain linked by a quantized vortex filament sharing a single geometric wave-state; measuring one knot's orientation is correlated with its partner's.

> **Repair note (§5.2; fact-check Conflict B1).** v7.5 said the filament "determines the paired knot's orientation instantaneously." As stated, that is a local hidden-variable mechanism, and loophole-free Bell tests (2015 onward) exclude pre-set local properties of that kind; the no-signaling theorem separately forbids any controllable faster-than-light influence. v7.6 therefore states the position honestly: the shared-filament picture is retained as the model's *image* of entanglement, but as an explanation it is **OPEN and currently in conflict with Bell-test results** unless the model adds an explicitly nonlocal element to the shared wave-state (as, for example, Bohmian mechanics does, openly). A repaired model does not get to leave its hardest known objection unmentioned.

*Plain English: these two sections keep Tim's pictures and stop calling them proofs. The entanglement picture, in particular, has a named experiment standing in its way, and the draft says which one.*

---

## 6. Mass, spin, and alpha from knot geometry — what survives, what is retired

**6.1 Ropelengths.** Closed vortex tubes tie into prime knots; the minimum ropelengths (L/R) of the tightest forms are published mathematics [all QUOTED — Cantarella et al. and the tight-knot literature]:

| Knot | L/R [QUOTED] | (L/R)^(4/3) relative to trefoil [DERIVED arithmetic] |
|---|---|---|
| Unknot 0₁ | 2π ≈ 6.28 | — (open wave; the photon) |
| Trefoil 3₁ | 16.374 | 1.00 (baseline) |
| Figure-eight 4₁ | 21.17 | 1.41 |
| Cinquefoil 5₁ | 23.55 | 1.62 |
| Stevedore 6₁ | 28.30 | 2.07 |

The model's mass hypothesis is m ∝ (L/R)^(4/3). The ratios above are correctly computed from it. The down/up quark mass ratio is 2.16 [QUOTED, PDG] — the 6₁ ratio, 2.07, sits 4.2% away from it: near, not equal, and no absolute particle mass has ever been computed from the scaling (the exponent 4/3 is itself an un-derived postulate). *Status: the knot–mass correspondence is a qualitative hypothesis [OPEN]. The v7.5 claim that the 6₁ ratio "matches heavy meson/glueball spectra" is removed — no meson or glueball number was ever produced to compare (fact-check claim #23).*

**6.2 Writhe and spin.** By the Calugareanu–White–Fuller theorem, Lk = Wr + Tw for a closed ribbon.

> **Repair note (§6.2; fact-check Conflict C4).** v7.5's spin-½ argument required the ideal trefoil's writhe to be exactly Wr = 3, yielding Berry phase π·Wr ≡ π (mod 2π). The published ideal-trefoil writhe is **Wr ≈ 3.41** [QUOTED]. Inserted into v7.5's own formula, it gives Φ ≈ 1.41π ≠ π: the quantitative argument collapses on the correct number from its own field. **The writhe derivation of spin-½ is withdrawn.** What remains, honestly labeled: the knot picture is *suggestive* of spinorial behavior (closed ribbons and 720° returns are real mathematics), and in established physics spin-½ follows from the double cover of the rotation group, SU(2) — which applies to point particles with no internal structure at all. Any future knot-based account of spin must reproduce that structure, not replace it with a writhe integer.

**6.3 Alpha and the generations — the two retired derivations.**

**(a) The fine-structure constant.** The geometric combination (8π/3)·(L/R)₃₁ = (8π/3)·16.374 = **137.1745** [DERIVED arithmetic — the multiplication is exact]. The measured value is α⁻¹ = **137.035999177 ± 0.000000021** [QUOTED, CODATA 2022] — known to a relative precision of ~1.6×10⁻¹⁰. The geometric value misses it by 0.1011%, which is **≈ 6.3 million experimental error bars**.

> **Repair note (§6.3; fact-check Conflicts A1, C2, C8).** Three v7.5 defects are corrected. (i) v7.5 called the measured value "137.036 exact." No measurement is exact; that wording is how a six-million-error-bar miss got graded "99.90% match." (ii) v7.5 closed the 0.10% gap with "core elastic compression" — an uncomputed, after-the-fact patch in a paper titled *Zero-Parameter*. The patch is deleted. (iii) The claim itself is demoted to its honest status: **a numerical coincidence at the 0.1% level.** A 0.1% coincidence is genuinely interesting as numerology — α has attracted such formulas for a century — but α is the most precisely known constant in this paper's scope, and no geometric formula, this one included, currently reaches it. The model in v7.6 **takes α as a measured input** [QUOTED] wherever it is needed, like every working theory does.

**(b) The generation ladder.** v7.5's formula E_n = m_e·c²·[1 + (3/2)·α_geom⁻¹·Σk⁴] produced: muon 105.655 MeV, tau 1,787.96 MeV, and an n = 3 state at 10,304.63 MeV.

> **Repair note (§6.3; fact-check Conflicts A2, A3, A6).** The ladder is **retired as a derivation**, for reasons that must be stated plainly. (i) The muon value, 105.655 MeV, looks close (−0.0032%) but sits ~1,470 error bars from the measured 105.6583755 MeV — and it only lands there using the model's wrong α; with the measured α the same formula gives 105.549 MeV (−0.104%). A formula that needs a wrong constant to fit is telling on itself. (ii) The tau value misses by 11.1 MeV, ~93 error bars. (iii) The n = 3 rung predicts a fourth charged lepton at 10.3 GeV; LEP excluded any such particle below ~100.8–102.6 GeV decades ago. v7.5 removed the contradiction with a "cavitation floor" that was invoked and never computed; that rescue is deleted, and with it the prediction. **The 10.3 GeV fourth lepton is not a live prediction of this model.** What survives: the qualitative picture — heavier leptons as more excited knot states — labeled [OPEN], with measured masses [QUOTED] used in its place: electron 0.511 MeV (baseline), muon 105.6583755 MeV, tau 1,776.86 MeV.

*Plain English: this was the paper's engine room, and the repairs here are the biggest in the document. The knot math is real; the claim that it manufactures α and the lepton masses is not, and v7.6 stops claiming it — while keeping the knots themselves exactly where Tim put them.*

---

## 7. The four forces — repaired

**7.1 Charge, annihilation, and g−2.** Prime knots exist in left- and right-handed mirror forms (circulation ±Γ_v): the model's picture of charge ±e. Opposite-chirality knots cancel inter-knot shear (attraction); like-chirality knots reinforce it (repulsion); colliding opposite-chirality trefoils untie into two open photon corkscrews — the model's image of annihilation. *Status: qualitative picture [OPEN]. Coulomb's 1/r² law is asserted by the picture, not yet derived from it.*

**Anomalous magnetic moments.** The leading term of the electron's anomalous moment is Schwinger's 1948 result, a_e ≈ α/(2π) [QUOTED formula]. With the measured α [QUOTED], α/(2π) = **0.00116141** [DERIVED arithmetic]. Experiment: 0.00115965218059; full five-loop QED: 0.001159652181643 — the most precise prediction-and-measurement agreement in science. The model claims the leading term only, and says so.

> **Repair note (§7.1; fact-check Conflicts C1, A4, A5).** v7.5 contained an arithmetic contradiction and a wrong input. (i) It evaluated the Schwinger term with its own α_geom, obtaining 0.00116024, and labeled it a "99.95% match"; against experiment it is ~4.5 million error bars off, and its closeness in percent is an accident of the wrong α mimicking higher-order terms. v7.6 uses the measured α and the correct leading value, 0.00116141. (ii) For the muon, v7.5 claimed a torsion addition of +6.2×10⁻⁶ brought its base to "match Fermilab's 0.001165920705." Its own addition gives 0.00116644, and its benchmark table printed 0.0011664 — ~3,300 error bars from Fermilab's final result (2025). In v7.6 the torsion term is treated as what it honestly is: **one fitted parameter**. Set once against the corrected base, Δa_μ = 0.001165920705 − 0.00116141 = **+4.51×10⁻⁶ [FITTED]** reproduces Fermilab's central value by construction. That is a fit, labeled as a fit, costing one parameter (census #9). It earns its keep only if the same torsion framework, with no further adjustment, also produces the tau's anomalous moment or another measurable number. The Biot–Savart double integral printed in v7.5 is retained in the model's notes as a program — it has never been evaluated, and v7.6 does not pretend otherwise (it also requires R_core, census #6, to be assigned first).

**7.2 The weak force, neutron decay, and neutrinos.** The model's picture: kinematic helicity — whether a knot's internal circulation runs parallel or anti-parallel to its motion — governs which knots accumulate the core shear needed to trigger κ-driven vortex reconnection (decay). Only anti-parallel ("left-helicity") configurations reconnect: the model's image of maximal parity violation. Neutron decay is pictured as a reconnection *within* the neutron's Borromean braid that changes one lobe's knot type (a down-type lobe becoming an up-type lobe), releasing Q_β = **0.7823 MeV** [QUOTED — computed from PDG particle masses, exactly as v7.5's correct number was]. The free neutron's **mean lifetime is 878.4 s** [QUOTED, bottle measurement]; its half-life is 878.4 × ln 2 = **608.9 s** [DERIVED].

> **Repair note (§7.2; fact-check Conflicts C5, C6; claims #27, #28, #30).** (i) v7.5 called 878.4 s the neutron "half-life"; it is the mean lifetime. Corrected. (ii) v7.5 described the decaying down quark both as a lobe of an inseparable braid (§1.4, §7.3) and as a standalone 6₁ knot (§7.2) — a quark cannot be both. v7.6 adopts one picture throughout: **quarks are lobes of the braid; decay is a braid reconnection that retypes a lobe.** (iii) v7.5's WKB tunneling integral was printed but never evaluated, and Fermi's constant G_F was claimed as derived. Both claims are withdrawn: the integral stands as a stated program [OPEN], G_F and the W mass (80.369 GeV [QUOTED, PDG]) are taken as measured inputs, and the neutron lifetime is [QUOTED], not derived. (iv) Neutrinos: v7.5 assigned the three flavors to Kelvin-wave azimuthal modes m = 1, 2, 3 (Kelvin waves themselves are credited prior art — Kelvin 1880). The picture is retained, but oscillation physics is quantitative: any derivation must output the two measured mass-squared differences and three mixing angles of the PMNS matrix. The model produces none of them. Status [OPEN], stated plainly.

**7.3 The strong force and confinement.** Quarks are interlocked lobes of a Borromean/Brunnian three-knot braid at a Y-shaped tri-junction (the nucleon). Stretching a lobe draws out a connecting flux tube at the QCD string tension σ ≈ **1 GeV/fm** [QUOTED — the standard QCD value] until the P_local = 0 snap-point: the model's picture of permanent confinement.

> **Repair note (§7.3; fact-check Conflict B6, claim #31).** v7.5 cited CERN CMS 2026 dijet bounds as "matching" a model core size ξ₀ ≤ 10⁻²¹ m. The citation is real — CMS-EXO-24-011 excludes contact interactions below Λ = 17–37 TeV, corresponding to length scales of 1.16×10⁻²⁰ down to 5.3×10⁻²¹ m [QUOTED, recomputed] — but the logic was inverted. Those bounds are *upper limits on structure not detected*; they are equally consistent with point-like quarks and cannot confirm a fluid core of any size. v7.6 states the claim correctly: **current collider data set an upper bound of roughly 10⁻²⁰ m on any knot-core scale, and the model's ξ₀ must be chosen at or below that bound** — a constraint on the model, not a confirmation of it.

**7.4 Gravitational waves.** Orbiting binary mass sinks generate rotating quadrupole strain in the medium, radiating transverse "plus" and "cross" waves at c = √(μ/ρ₀). The measured gravitational-wave speed agrees with c to ~1 part in 10¹⁵ (GW170817) [QUOTED]. *Status: the wave speed is consistent [QUOTED agreement]; no waveform, chirp mass relation, or polarization amplitude has been computed from the master system [OPEN]. v7.5's phrase "matching LIGO waveforms" is removed — no waveform was ever produced.*

*Plain English: the forces chapter keeps every one of Tim's mechanisms as pictures and programs, quotes the real numbers with their owners' names on them, and spends exactly one honestly-labeled fitted parameter (the muon torsion term) where v7.5 hid three separate patches.*

---

## 8. Galaxies, wide binaries, and cosmology — rebuilt on the published framework

**8.1 Galactic rotation: the Berezhiani–Khoury rebuild.** v7.5 wrote v_total(r) = √(GM/r + v_vortex²) with v_vortex ≈ 220 km/s inserted per galaxy — the observed answer typed in as an input (fact-check Conflict C2, claim #34). That formula is deleted. In its place, this sector adopts the published framework the model's logarithmic equation of state actually comes from:

- The galactic medium is a superfluid whose equation of state, in the relevant regime, yields a phonon-mediated force — **Berezhiani & Khoury, "Theory of Dark Matter Superfluidity," *Phys. Lett. B* 753 (2016; arXiv 2015)** [prior art, credited]. Their action, with parameters (m, Λ, α_BK) [census #10], produces a MOND-like acceleration law with the acceleration scale a₀ = 1.2×10⁻¹⁰ m/s² [QUOTED from Milgrom's phenomenology, 1983] emerging as a combination of those parameters.
- In the deep low-acceleration regime, the framework's rotation law is v⁴ = G·M_b·a₀ — from which the **baryonic Tully–Fisher relation follows as a consequence, not an input**: galaxies flatten at speeds set by their baryonic mass, which is the observed pattern v7.5's per-galaxy insertion could never explain. As an order-of-magnitude check [DERIVED]: for M_b = 6.5×10¹⁰ solar masses, v⁴ = G·M_b·a₀ gives v ≈ 180 km/s, the right neighborhood for a Milky-Way-mass galaxy before the full BK radial profile (which interpolates to Newtonian behavior at small radii) is applied.
- The whirlpool picture of §1 and §4.2 remains the model's physical image of this sector; the BK phonon force is its mathematics. The two are presented as such, not conflated.

Known difficulties, stated because the framework's own authors face them in print: superfluid dark matter is in tension with strong-lensing mass measurements when forced into its MOND-like regime (**Mistele, McGaugh & Hossenfelder 2022** — the "superfluid lensing tension" v7.5 echoed without credit in its §9.4; it is a published criticism *of* this framework, and v7.6 lists it as an open problem rather than answering it by "calibrating" a coupling), and cluster-scale behavior requires the framework's additional components. The Milky Way's measured outer rotation curve, in the Gaia era, gently declines rather than pinning to a constant — any fit must use the actual curve, not a flat line.

**8.2 Wide binaries — both sides, conventions straight.** Wide binary stars (separations > ~3,000 AU) are a live test of gravity at accelerations near a₀, and the literature is genuinely split. v7.6 reports the dispute, not a verdict:

- **Chae (2023, *ApJ* 952:128; Gaia DR3)** reports an **acceleration** boost γ ≡ g_obs/g_Newton = 1.43 ± 0.06 at g_N ≈ 10⁻¹⁰·¹⁵ m/s², and a directly measured projected-**velocity** boost of 1.18 ± 0.06. These are different numbers measuring different things: the velocity boost corresponding to an acceleration boost γ is √γ (≈ 1.196 for γ = 1.43) [DERIVED]. Chae et al. (2026), using 36 systems with full 3D velocities, report γ = 1.60 (+0.24/−0.14), noting the result is dominated by two systems and falls to ≈ 1.2 without them.
- **Banik et al. (2024, *MNRAS* 527:4573)**, analyzing 8,611 DR3 wide binaries with the external field effect included, prefer **Newtonian gravity over MOND at 19σ**. **Cookson et al. (2026)** find no velocity boost in high-purity samples. An August 2026 estimator re-analysis of Chae's own sample finds γ = 1.05 [1.04, 1.07], rejecting 1.4 at ~16σ and attributing the anomaly to unseen triple systems.
- Framing corrected: dark matter was never a candidate explanation here — the dark-matter mass enclosed in a 3,000-AU orbit is ~10⁻⁷ solar masses [DERIVED], dynamically nothing. ΛCDM predicts purely Newtonian wide binaries. The contest is **Newton vs. MOND-like physics**, full stop. Also corrected: a 1-solar-mass binary at 3,000 AU has a Newtonian acceleration of 6.6×10⁻¹⁰ m/s² [DERIVED]; the a₀ = 1.2×10⁻¹⁰ m/s² scale is reached at ~7,000 AU [DERIVED]. v7.5's "< 1.2×10⁻¹⁰ m/s² at > 3,000 AU" conflated the MOND scale with the binary's own acceleration.
- Gaia DR4 was released **December 2, 2026** [QUOTED, ESA — v7.5 had this right], with 2.8 billion sources. Its catalogue contains ~33 million non-single-star entries, 5.9 million two-body orbital solutions, and ~23 million *resolved pairs* [QUOTED, DR4 Content & Properties paper]. v7.5's "22.8M physical binaries" garbled the resolved-pairs figure: resolved pairs include chance alignments, and the gravity-test literature works with cleaned samples of ~10⁴ systems. No DR4 wide-binary gravity analysis exists as of this draft — DR4 was nine days old when v7.5 was compiled, and every boost value above is DR3-era work. v7.5's "newly reported DR4 boosts, γ ~ 1.32–2.07" matches no published paper and is withdrawn (fact-check Conflict A11/C12).

**8.3 The prograde/retrograde prediction — kept, and made honest.** The model's §9.4 tie-breaker survives repair, because it is the right shape of science: a directional claim that can fail.

> **Statement of the prediction (v7.6 form).** If galactic-scale gravity couples to the Milky Way's rotation as a whirlpool flow (this model) — or, more broadly, if gravity at a₀ scales is orientation-dependent — then wide binaries orbiting **prograde** (with the galactic spin) will show systematically different orbital velocities and shapes than **retrograde** binaries at the same separation and acceleration.
>
> **Honest effect size [DERIVED].** The only coupling v7.5 named is the galactic vortex shear. Differential rotation across a 3,000-AU binary gives a velocity difference of **~0.4 m/s** across the pair (prograde-to-retrograde spread at most ~0.8 m/s), against orbital speeds of 200–400 m/s — an effect of order **0.1–0.2%**. Any version of this model that wants a bigger effect must name and quantify a stronger coupling; none currently exists.
>
> **What it would and wouldn't prove.** Orientation-dependent gravity is already a published signature of **MOND's external field effect** (Banik & Zhao 2018). A positive result would support the whole class of anisotropic low-acceleration gravity — this model, MOND+EFE, and the BK framework alike — not this model uniquely. A null result at the 0.1% level would, however, kill the shear-coupling mechanism specifically. That asymmetry is what makes it a real test.
>
> **What dataset could decide it.** Classifying a binary as prograde or retrograde requires its full 3D orbital orientation; orbital periods are ~10⁶ years, so only instantaneous 3D velocity vectors are available, and the samples with precise radial velocities today number in the dozens to thousands, with per-star velocity errors (typically 10–100 m/s; best cases a few m/s) far larger than the 0.4 m/s signal. Deciding this test needs **thousands of wide binaries with full 3D velocities at ≲0.1 m/s systematic precision** — beyond Gaia DR4, plausibly a Gaia DR5/DR6-era sample combined with dedicated high-precision radial-velocity follow-up. Stated as a registered prediction now, it costs nothing and can be checked when the data exist. That is how predictions are supposed to work.

**8.4 Cosmology — the stream, the asymmetry, the CMB, the Hubble tension.** The model's cosmological picture is retained as its narrative: our observable universe as a pocket in a vast tidal flow; matter dominance seeded by the helicity of that flow; acoustic oscillations in the pressurized medium before decoupling; uneven expansion along the flow. Its status, stated plainly:

- **Baryon asymmetry:** the measured value is n_B/n_γ ≈ 6.1×10⁻¹⁰ [QUOTED]. The helicity mechanism produces no number to compare with it [OPEN]. "No ad-hoc CP violation needed" is removed — an uncomputed mechanism is not yet an explanation.
- **CMB acoustics:** the peak spacing follows from sound in the pre-decoupling plasma, whose speed is c/√(3(1+R)) ≈ 0.45c at recombination with the baryon-loading correction [QUOTED, standard cosmology] — not c/√3, which omits the correction. The full peak series is a precision ΛCDM fit; this model currently outputs one sound speed, not a spectrum [OPEN].
- **Hubble tension:** the two measured sides are 67.4 ± 0.5 (Planck) and **73.04 ± 1.04** (SH0ES) [both QUOTED; v7.5's "~73.5" corrected]. The model computes no expansion rate in any direction; "directional stretching" is a narrative, not a resolution [OPEN].
- **The three sky axes:** two are quoted exactly from their sources — the expansion axis (280°, −15°) from Migkas et al. 2021, and the CMB axis of evil (260°, +60°) from Land & Magueijo 2005 [both QUOTED, with correct instrument credits: Chandra/XMM-Newton; WMAP/Planck]. The spin-dipole axis (174.6°, +4.8°) matches no published table found and is labeled **UNVERIFIED** pending a source. The three pairwise separations — 73.9°, 76.7°, 83.5° — are exactly correct arithmetic [DERIVED], but v7.5's header called the configuration "orthogonal"; orthogonal means 90°, and none of the three angles qualifies. The header is corrected, and the conclusion is demoted to what the evidence carries: three unrelated, individually contested anomalies, listed together, do not yet constitute one "helical trail" [OPEN as interpretation].

*Plain English: the galaxy chapter is rebuilt on the real published machinery (Berezhiani–Khoury) that Tim's logarithm was borrowed from, the wide-binary fight is reported from both corners, and Tim's best idea — the prograde/retrograde test — is written down with its true size, 0.4 meters per second, where everyone can see it. Small is not the same as worthless. It is what a real prediction looks like before the data exist.*

---

## 9. Benchmarks, colliders, simulation, and the telescope audit — repaired

**9.1 The benchmark table, honestly headed.** v7.5's table was titled "Zero-Parameter Numerical Benchmarks (All Verified)." Both phrases are withdrawn. This is the same table with every row labeled and every wrong digit corrected:

| Quantity | Model's value | Measured / published value | Tag & verdict |
|---|---|---|---|
| α⁻¹ | 137.1745 (knot formula) | 137.035999177 ± 0.000000021 (CODATA) | Formula DERIVED; result off by ≈ 6.3M error bars → demoted to coincidence (§6.3) |
| a_e (leading term) | 0.00116141 (Schwinger α/2π, measured α) | 0.00115965218059; full QED 0.001159652181643 | QUOTED formula; leading term only |
| a_μ | base 0.00116141 + torsion 4.51×10⁻⁶ = 0.00116592 | 0.001165920705 (Fermilab final 2025) | Torsion term FITTED — agreement by construction |
| Muon mass | — | 105.6583755 MeV (PDG) | QUOTED. Ladder retired (§6.3) |
| Tau mass | — | 1,776.86 MeV (PDG) | QUOTED. Ladder retired |
| Solar pressure drop / clock effect | 4.2451 ppm / 2.1226 ppm | GR solar redshift, consistent | DERIVED from §3.1 formula (GR in flow coordinates) |
| Solar Schwarzschild radius | 2,953.34 m | 2,953.34 m | DERIVED — exact |
| Light bending (limb) | 1.75″ | 1.75″ | QUOTED (GR value; Gordon 1923 optical-metric route credited) |
| Mercury precession | 42.98″/century | 42.98″/century | QUOTED (GR value) |
| GPS clock gain | +38 µs/day | ≈ +38 µs/day | QUOTED (GR+SR value) |
| Milky Way rotation, 50 kpc | via §8.1 framework | ~200–220 km/s, gently declining (Gaia era) | Framework FITTED-class (BK parameters); v7.5's 231.4 km/s came from inserted inputs and is retired |

**9.2 The collider regime.** At 7 TeV, LHC protons have γ = 7,460 and v = 0.999999991c [both DERIVED from special relativity — v7.5's figures were exact]. The model's language for this regime (P_local ~ 1/γ² ≈ 1.8×10⁻⁸ P₀) is the SR identity 1 − v²/c² restated as pressure, and is labeled as such. Collider resonances are pictured as transient cavitation tangles that snap back to stable knots. Their lifetimes, corrected per particle from PDG widths [all QUOTED]: W ≈ 3.2×10⁻²⁵ s; Z ≈ 2.6×10⁻²⁵ s; top ≈ 4.9×10⁻²⁵ s; **Higgs ≈ 1.6×10⁻²² s — a thousand times longer than v7.5's universal "~10⁻²⁵ s," which is corrected here** (fact-check Conflict A7). Stated plainly: the model currently produces **no mass value** for the W, Z, Higgs, or top. A framework that pictures these particles must eventually number them; until then this row of the ledger reads OPEN.

**9.3 The simulation — replaced by a reproducible specification.** v7.5 reported a 32×32×32 split-step Fourier run with outputs E = 4520.17 → 48.02, P_min = 0.16205 P₀, and two-knot energy conservation "to 99.9943%."

> **Repair note (§9.3; fact-check claims #49–50).** Those numbers are **withdrawn as results**. No code, data, or parameter values were published with them — and since κ, μ, ρ₀, and Γ are never assigned anywhere in v7.5, the run cannot be reproduced even in principle. They are attributed, at most, to the author's AI assistant, and an AI's report of its own run is not data. A further caution, kept because it protects Tim from a real trap: split-step Fourier integrators for Gross–Pitaevskii-type equations conserve energy to high precision *by construction of the numerical method* — a "99.9943%" figure, even from a real run, evidences the integrator, not the physics. In its place, here is the specification a real run must meet before any number from it may be printed:
>
> **Simulation Specification v7.6 (the reproducible contract)**
>
> 1. **Equations.** The §2 system in dimensionless form: the Gross–Pitaevskii equation for ψ (with ρ = |ψ|²) coupled to the transverse displacement **u**, including the −κ quantum-pressure term and the Γ sink term. Every term's discretization stated.
> 2. **Parameters — chosen, published, frozen before running.** Values for κ, μ, ρ₀ (or their dimensionless equivalents), Γ, and the healing length ξ₀ (which §7.3 constrains to ≲ 10⁻²⁰ m in physical units, with the unit mapping stated). No parameter may be adjusted after seeing outputs.
> 3. **Initial condition.** A trefoil vortex configuration generated by a stated, published construction (e.g., a phase-imprinted torus-knot ansatz), with the construction code included.
> 4. **Grid and method.** Minimum 128³ for a knot-core claim (32³ cannot resolve a core of a few healing lengths); split-step Fourier with stated time step, stated dealiasing, and a convergence run at doubled resolution.
> 5. **Published outputs.** Full time series of total energy and its drift; P_min(t); knot topology tracked (e.g., via vortex-line extraction) to demonstrate the trefoil persists rather than numerically dissolving; final relaxed energy with units mapped back to physical quantities.
> 6. **Success / failure criteria, registered in advance.** Success: a trefoil that relaxes to a non-collapsing equilibrium whose topology survives the full run at both resolutions, with energy drift attributable to the sink term Γ alone. Failure: collapse, untie, or resolution-dependent survival — any of which must be reported, not tuned away.
> 7. **Artifacts.** Code, parameter file, and output data deposited in a public repository with the paper. "Trust me" is not a numerical method.
>
> The v7.5 "next compute step" (512³/1024³ GPU scaling) is retained as a plan — after, and only after, the 128³ contract above is met and published.

**9.4 The telescope audit — repaired.** Gaia DR4 (released December 2, 2026 [QUOTED, ESA]) and the wide-binary analysis now live in §8.2, corrected and two-sided. The lensing item is repaired here:

- The two named systems' measured image separations are **0.335″** for JVAS B0218+357 and **~1″** for PKS 1830-211 [both QUOTED].
- v7.5 predicted "a 1.159 milliarcsecond asymmetric bending split between the approaching (0.3954″) and receding (0.3943″) sides." **This is withdrawn**, for two independent reasons (fact-check Conflicts A10, C11): the figures 0.3954″/0.3943″ match neither lens system (18% off the nearer one), and the paper's own subtraction fails — 0.3954 − 0.3943 = 0.0011″ = **1.100 mas, not 1.159 mas**. A prediction whose headline number doesn't survive its own arithmetic cannot be sent to a telescope.
- What an honest lensing claim requires, stated for the record: a specified lens-galaxy mass model for a named system, a bending asymmetry computed from the §2 system with assigned parameters, and a comparison against the sub-milliarcsecond precision to which standard lens models already fit these systems. (For scale, GR's genuine frame-dragging contribution to lensing is at the microarcsecond level.) Until that computation exists, the model makes **no lensing prediction** — and the "superfluid lensing tension" is carried where it belongs, in §8.1, as a published objection (Mistele et al. 2022) to the framework this model now openly uses.

*Plain English: the benchmark chapter no longer says "all verified." It says which numbers are the model's, which are borrowed, which were fitted, and which were wrong and got fixed — including one (the Higgs lifetime) that was off by a factor of a thousand and one (the lens split) that failed its own subtraction.*

---

## 10. What this model is, and what it is not

**What it is.** An interpretive, emergent-gravity framework in a genuine research tradition. Its gravity sector is general relativity expressed in the river-model picture (Painlevé–Gullstrand), which is a legitimate and sometimes illuminating way to see Einstein's theory. Its galactic sector, as repaired, is the Berezhiani–Khoury superfluid-dark-matter framework, a live, peer-reviewed research program with known strengths (it produces the Tully–Fisher relation) and known open wounds (lensing, clusters). Its matter sector is a modern descendant of Kelvin's 1867 vortex atoms — a qualitative picture of particles as topological structures in a vacuum medium, of the same family Volovik's superfluid-vacuum program treats rigorously as analogy. Its philosophy — one medium, knotted into everything, flowing as gravity, pressing as time — is coherent as a worldview, and it is Tim Brown's, held since 1998 and arrived at independently of the literature it parallels. That independence is worth something: he reinvented, on his own, ideas that professionals also reached. Reinvention is not discovery, but it is not nothing.

**What it is not.** It is not a replacement for the Standard Model or for general relativity, and it does not beat either at prediction — the head-to-head is in the fact-check, and on every row where both sides produce a number, established physics is closer, usually by thousands to millions of error bars. It is not zero-parameter (eleven named inputs, §Preface). It does not derive α, the lepton masses, G_F, or the neutrino mixing parameters; where v7.5 claimed those derivations, they failed at the precision the measurements demand, and v7.6 has withdrawn them rather than defend them. It is not verified by any AI's say-so — not by the assistant that helped assemble v7.5, and not by this repair. Verification is arithmetic, databases, and error bars, and this draft has tried to show its work at that standard throughout.

**The one-sentence version:** *a real picture, standing in a real tradition, that currently explains nothing the established theories don't already explain — and whose value now depends entirely on whether it can be made to predict one thing they don't.*

---

## 11. What it would take to go further

In order. Each item is concrete, and none requires abandoning the philosophy.

1. **Close the Landau problem (§4.1).** Either exhibit an excitation spectrum for the medium whose minimum ε(p)/p is consistent with both c_s = c/√3 and the absence of anomalous drag on relativistic cosmic rays, or state the drag prediction and confront the cosmic-ray bounds quantitatively. This is the model's sharpest internal issue and its most falsifiable edge.
2. **Assign the constants (§Preface census).** Choose and publish values — or dimensionless combinations — for μ, ρ₀, P₀, κ, Γ, R_core, m_bit, a_core, and the BK-sector (m, Λ, α_BK). Hold them fixed across every subsequent claim. A parameter chosen once and used everywhere is science; a parameter re-chosen per result is decoration.
3. **Run the §9.3 contract.** Publish code, parameters, and data for a trefoil relaxation at 128³ with a convergence check, against the pre-registered success/failure criteria. Whatever the outcome, it converts the model's core claim — knots are stable — from assertion to evidence.
4. **Produce one number nobody else produces.** The prograde/retrograde registration (§8.3) is the standing candidate: the prediction, its 0.4 m/s size, and the dataset that could decide it are now on record. Alternatives with nearer-term data: a BK-framework fit to a named galaxy's full Gaia-era rotation curve with parameters frozen from item 2, compared in print against both MOND and ΛCDM fits to the same curve.
5. **Engage the exclusions by name.** LEP's charged-lepton bounds, the loophole-free Bell tests, the measured PMNS parameters, the Mistele lensing tension. A serious draft answers its strongest objections in its own pages — as this one has begun to do — rather than leaving them for referees to raise.
6. **Submit to review.** Realistic routes, honestly described: the **arXiv** requires an endorsement from an established author in the field (general physics submissions are moderated; endorsement is a real gate, not a formality); journals that consider foundational and speculative work with full peer review include *Foundations of Physics* and *International Journal of Theoretical Physics*; *Galilean Electrodynamics* publishes dissenting and foundational work with a lighter review standard and correspondingly lighter weight in the field. Any of these beats self-publication, because the credential the model needs is not agreement — it is evidence of having survived hostile, competent reading.
7. **Keep the labels.** Every future version keeps the DERIVED / FITTED / QUOTED / OPEN tags. The fastest way for a model like this to die is not refutation; it is a benchmark table that says "all verified" over numbers that are thousands of error bars off. The fastest way for it to live is the opposite habit, maintained in public.

*Plain English: Tim — the philosophy was never the problem, and it survives this repair untouched. What the model needs now is not more claims; it needs its constants written down, its simulation published, and one prediction small and sharp enough to be wrong. Do those, and the conversation changes from "is this real?" to "let's check" — which is the only conversation in physics that has ever mattered.*

---

## Appendix — Sources (all cited in the fact-check of v7.5, December 11, 2026)

- CODATA 2022 / NIST constants — [physics.nist.gov/cuu/Constants](https://physics.nist.gov/cuu/Constants/); fine-structure constant — [Wikipedia, quoting CODATA 2022](https://en.wikipedia.org/wiki/Fine-structure_constant)
- Particle Data Group, *Review of Particle Physics* (2026) — [pdg.lbl.gov](https://pdg.lbl.gov/)
- Muon g−2 final result & SM 2025 prediction — [APS Physics 18, 116 (2025)](https://physics.aps.org/articles/v18/116); [Fermilab/UW release](https://www.washington.edu/news/2025/06/03/muon-g-2-announces-most-precise-measurement-of-the-magnetic-anomaly-of-the-muon/)
- Electron g−2 / precision QED — [Precision tests of QED](https://en.wikipedia.org/wiki/Precision_tests_of_QED)
- Ropelength — [Ropelength (Wikipedia)](https://en.wikipedia.org/wiki/Ropelength); [Denne, Diao & Sullivan (2006)](http://ia801500.us.archive.org/17/items/arxiv-math0408026/math0408026.pdf); ideal-trefoil writhe — [arXiv:2501.02139](https://arxiv.org/html/2501.02139v1)
- River model — [Hamilton & Lisle (2008)](http://reprints.gravitywaves.com/Blackholes/Hamilton-2007_TheRiverModelOfBlackHoles.pdf)
- Volovik, superfluid vacuum — [postprint](https://eprints.lancs.ac.uk/id/eprint/32820/1/cpgrishaPostPrint.pdf)
- Berezhiani & Khoury, superfluid dark matter — [arXiv:1506.07877](https://arxiv.org/pdf/1506.07877)
- Mistele, McGaugh & Hossenfelder (2022), superfluid-DM lensing tension — [preprint](https://astroweb.case.edu/ssm/papers/aa43216prepub.pdf)
- Jacobson (1995), thermodynamics of spacetime — [study guide with references](https://sammiezx.github.io/horizon-thermodynamics/learning/jacobson-1995.html)
- Landau critical velocity in superfluid helium — [arXiv:1807.08464](https://arxiv.org/pdf/1807.08464)
- GPS relativity (Ashby) — [Ohio State Astronomy 162](https://www.astronomy.ohio-state.edu/pogge.1/Ast162/Unit5/gps.html?v=1)
- Hubble tension — [CERN Courier](https://cerncourier.com/a/the-hubble-tension/); Planck Legacy Archive — [pla.esac.esa.int](https://pla.esac.esa.int/)
- Migkas et al. (2021), expansion axis — [arXiv:2103.13904](https://arxiv.org/abs/2103.13904); Land & Magueijo axis of evil, via Longo (2007) — [PDF](https://pdfs.assets.alphaxiv.org/0707.3793v1.pdf)
- CMS contact interactions (CMS-EXO-24-011) — [arXiv:2603.25458](https://arxiv.org/html/2603.25458v1)
- Gaia DR4 release (Dec 2, 2026) — [ESA Gaia Bulletin archive](https://www.cosmos.esa.int/web/gaia/bulletin-archive); [MPIA release story](https://www.mpia.de/6498503/2026_12_GaiaDR4_EN); DR4 binary processing — [arXiv:2612.04623](https://arxiv.org/abs/2612.04623v1)
- Chae (2023), wide-binary boost — [arXiv:2305.04613](http://arxiv.science/abs/2305.04613); Chae et al. (2026), 3D-velocity sample — [arXiv:2601.21728](https://arxiv.org/abs/2601.21728v1)
- Banik et al. (2024), Newton preferred at 19σ — [arXiv:2311.03436](https://arxiv.org/abs/2311.03436?context=astro-ph); Cookson et al. (2026) — [MNRAS](https://academic.oup.com/mnras/article/547/2/stag342/8497444); estimator re-analysis (2026) — [arXiv:2608.24556](https://arxiv.org/pdf/2608.24556)
- JVAS B0218+357 & PKS 1830-211 — [NRAO, Gravitational Lenses](https://www.aoc.nrao.edu/~smyers/class/pnas/pnas.html); [ApJ 738:37](https://iopscience.iop.org/article/10.1088/0004-637X/738/1/37)
- No-communication theorem — [Wikipedia](https://en.wikipedia.org/wiki/No-communication_theorem)
- LIGO / GW Open Science Center — [gwosc.org](https://gwosc.org/)

*Version 7.6 (Repaired Draft) — prepared December 11, 2026. Base philosophy: Tim Brown, 1998–2026, unchanged. Repairs keyed to the independent fact-check of Version 7.5 Final prepared the same day; every number herein is labeled DERIVED, FITTED, QUOTED, or OPEN.*
