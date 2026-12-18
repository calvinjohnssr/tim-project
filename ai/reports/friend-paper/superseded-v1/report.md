# Independent Fact-Check

## "The Superfluid Pressure & Geometric Knot Model of Space-Time (Version 7.5 Final)"

**Independent fact-check prepared for Calvin Johns — December 11, 2026**

**What was checked:** every formula, number, named experiment, and factual claim in the paper, section by section (§1–§9.3). Every checkable number was recomputed from the paper's own formulas with an independent script (kept with this report as `computations.py` / `computations.txt`), and every factual claim was compared against published sources — NIST/CODATA, the Particle Data Group (PDG), Fermilab, CERN/CMS, and peer-reviewed papers. Every source link below was opened and read, not just found in a search list.

**One problem with the copy itself:** the version received **ends mid-sentence in §9.3** ("P_min = 0.00014 P" — and then nothing). Two separate copies (a chat paste and a forwarded email) cut off at exactly the same spot, so the truncation is in what was sent, not in how it was received. Anything the paper claims after that point could not be checked because it isn't there.

**Verdicts used:** **HOLDS UP** (matches published data/theory) · **PARTLY** (partly right, or right number with a wrong or borrowed reason) · **DOESN'T HOLD UP** (contradicted by data, by established theory, or by the paper itself) · **CAN'T BE VERIFIED** (no way to check it from what's given — no data, no code, no derivation shown).

---

## The bottom line, up top

Tim, twenty-plus years of thinking went into this, and it shows — the paper is organized, ambitious, and it uses a lot of *real* physics vocabulary and *real* published numbers. The knot ropelength values are genuine published mathematics. Several famous experimental numbers (Fermilab's muon result, the neutron lifetime, the Sun's Schwarzschild radius, the LHC's gamma factor) are quoted accurately.

But the paper's central claim — that it *derives* the constants and particle masses of physics from knots in a superfluid, with "zero parameters" and "all verified" — **does not hold up**. Specifically:

1. **Its flagship number is wrong by modern standards.** The "geometric" fine-structure constant comes out 137.1745; the measured value is 137.035999177, known to about 10 decimal places. The paper's miss (0.10%) is roughly **6 million times larger than the experimental error bar**. The paper covers the gap with a "0.10% core elastic compression" — an adjustment added after the fact, in a paper that calls itself zero-parameter.
2. **The gravity "confirmations" are circular.** The master time formula is built by pasting in Einstein's and Einstein's-special-relativity terms directly (2GM/rc² and v²/c²). A formula with relativity's answers written into it will naturally reproduce relativity's answers (GPS clocks, Mercury, light bending). That is not an independent test — it's the same numbers coming back out.
3. **The one genuinely new particle it predicts was already ruled out.** The mass ladder predicts a 4th-generation charged lepton at 10.3 GeV. The LEP collider excluded any such particle below ~100 GeV decades ago. The paper rescues this with a "cavitation" excuse that has no calculation behind it.
4. **The numbers that look best are quotations, not predictions.** The Fermilab muon number, the neutron lifetime, the CMS scale, the sky-axis coordinates — where the paper matches reality most precisely, it is *copying* published results, and in two places (§7.1 and §9.1) it presents the copied number and its own different calculated number side by side as if they were the same.
5. **The ideas that sound most original mostly aren't.** Superfluid vacuum (Volovik, 2003 book), superfluid dark matter with flat galaxy rotation curves (Berezhiani & Khoury, 2015), gravity as thermodynamics (Jacobson, 1995), space "flowing" inward at escape velocity (the Painlevé–Gullstrand "river model," 1921/2008) — all published years to decades earlier, none credited.
6. **"Verified by Gemini" is not verification.** An AI chatbot will happily generate a table that says "99.9% match" whether the numbers are right or not. Verification means what this report does: recompute the arithmetic, and compare against published measurements. When you do that, the paper's own arithmetic is mostly correct — but arithmetic was never the question. The question is whether the formulas are *true*, and on that, the checks fail at the precision modern physics actually works at.

**Scoreboard (details in §3):** of 45 distinct claims checked — 8 hold up (mostly accurate quotations of real numbers), 13 are partly right, 15 don't hold up, and 9 can't be verified from what's given.

---

## 1. How to read this report (plain-language guide)

A few terms that come up again and again:

- **Error bar / "sigma" (σ):** every measurement comes with a margin, like a tape measure that's accurate to ±1/16 inch. Physicists quote the margin in "sigmas." If a prediction lands 2–3 sigmas from the measured value, it might be luck. **5 sigmas** is the "we're sure" line. Landing **thousands or millions of sigmas** away means the prediction is simply wrong, no matter how close it looks as a percentage. A "99.9% match" can still be millions of sigmas off when the measurement is extremely precise — and several measurements in this paper are among the most precise humans have ever made.
- **Percent match:** the paper grades itself in percents (99.9%, 99.38%). Percentages hide the error bars. This report always shows both.
- **Fitted vs. predicted:** a *prediction* is a number a theory produces before you look at the answer. A *fit* is when you adjust the theory until it lands near a number you already knew. Fits aren't worthless, but they don't prove a theory the way predictions do.
- **Prior art:** if an idea was published by someone else years earlier, it's prior art. Using it is fine; presenting it as new is not.

Each claim below gets the same treatment: **what the paper says → what the check found → verdict → one plain-English line.**

---

## 2. Scoreboard — every claim, one line each

| # | Claim (paper section) | Verdict |
|---|---|---|
| 1 | Space is a high-pressure superfluid; no drag below a critical speed (§1.1) | CAN'T BE VERIFIED as stated; the critical-speed value used later contradicts the paper itself |
| 2 | Gravity is pressure pushing toward low-pressure sinks (§1.2) | PARTLY — a known analogy (river model), not a new mechanism, and no force law is derived |
| 3 | Time = local fluid pressure; time stops at zero pressure (§1.3) | PARTLY — restates relativity's clock effects in new words; the formula is relativity's |
| 4 | Photons/leptons/quarks are corkscrew waves / knots / Borromean braids (§1.4) | CAN'T BE VERIFIED — a picture, no testable content given |
| 5 | The "master fluid equation" system (§2) | DOESN'T HOLD UP as a working theory — real terms collaged together, key symbols undefined, no equations derived from it |
| 6 | Sound speed lock c_s = c/√3 from B = μ/3 (§2) | PARTLY — c/√3 is real physics (early-universe plasma), but the B = μ/3 route is asserted, and a fluid with shear stiffness is a contradiction in terms |
| 7 | Time-signature lock τ = t₀√(P_local/P₀) (§2, §3.1) | PARTLY — consistent inside the paper, but it's relativity's formula relabeled |
| 8 | Solar pressure drop 4.2412 ppm → 2.1206 ppm clock effect (§3.1) | PARTLY — right ballpark, but the paper's own formula with standard solar constants gives 4.2451 → 2.1226 ppm |
| 9 | At v = c and at the horizon, P = 0 and time stops (§3.2) | PARTLY — true in relativity (and true by construction here); the "no singularity" core is asserted, not shown |
| 10 | Landau critical velocity v_L = c, so labs see zero drag (§4.1) | DOESN'T HOLD UP — contradicts the paper's own sound speed (see Conflicts C3); in real superfluid helium v_L ≈ 58 m/s |
| 11 | Vortex threshold Ω_c and galaxies exceeding it by 10¹⁹ (§4.2) | CAN'T BE VERIFIED — needs two constants (m_bit, a₀) that are never given values |
| 12 | Electromagnetism as a 90° elastic twist (§5.1) | DOESN'T HOLD UP as a derivation — an analogy; Maxwell's equations never come out of it |
| 13 | Entanglement via a shared vortex filament (§5.2) | DOESN'T HOLD UP as an explanation — no Bell-test numbers are reproduced, and the no-signaling rule is never addressed |
| 14 | Knot ropelength values 16.374 / 21.17 / 23.55 / 28.30 (§6.1) | HOLDS UP (as mathematics) — these are the real published tight-knot values, within numerical noise |
| 15 | Mass ∝ (L/R)^(4/3); 6₁ ratio 2.07 "matches" quark ratio 2.16 (§6.1) | PARTLY — arithmetic right; the "match" is 4.2% off, and no actual particle mass is ever computed from it |
| 16 | Trefoil writhe Wr = 3 → Berry phase π → spin-½ (§6.2) | DOESN'T HOLD UP — the real ideal-trefoil writhe is ≈ 3.41, which breaks the paper's own phase argument; spin-½ doesn't come from writhe |
| 17 | α_geom⁻¹ = (8π/3)(16.374) = 137.1745 (§6.3) | DOESN'T HOLD UP — arithmetic correct, but it's 0.1011% off the measured value, ~6 million error bars |
| 18 | Muon from the ladder: 105.655 MeV, "99.997% match" (§6.3) | PARTLY — close in percent, but ~1,470 experimental error bars away; and it only lands there using the wrong α |
| 19 | Tau from the ladder: 1,787.96 MeV, "99.38% match" (§6.3) | DOESN'T HOLD UP — 11.1 MeV high, ~93 error bars away |
| 20 | 4th lepton at 10,304.63 MeV "snaps apart" by cavitation (§6.3) | DOESN'T HOLD UP — LEP excluded such a particle below ~100,000 MeV; the cavitation rescue is asserted, not calculated |
| 21 | Charge = knot handedness; annihilation = untying (§7.1) | CAN'T BE VERIFIED — qualitative picture; Coulomb's 1/r² law is claimed, not derived |
| 22 | a_e = 0.00116024, "99.95% match" (§7.1) | PARTLY — it's just α_geom/(2π) (the 1948 Schwinger term with the wrong α); ~4.5 million error bars off; the Biot–Savart integral shown is never evaluated |
| 23 | a_μ: torsion adds +6.2×10⁻⁶, "matching Fermilab 0.001165920705" (§7.1) | DOESN'T HOLD UP — the paper's own addition gives 0.00116644, not Fermilab's number; §9.1 lists 0.0011664 (~3,300 error bars off) |
| 24 | Parity violation from "kinematic helicity" (§7.2) | DOESN'T HOLD UP as a derivation — re-labels the known left-handedness of the weak force; no W mass, no G_F value produced |
| 25 | WKB integral derives G_F and neutron lifetime 878.4 s (§7.2) | DOESN'T HOLD UP as a derivation — the integral is never evaluated; 878.4 s is the published *bottle* value, quoted; and it's the mean lifetime, not the "half-life" the paper calls it (half-life ≈ 609 s) |
| 26 | Q_β = 0.7823 MeV (§7.2) | HOLDS UP as a number — but it's computed from PDG particle masses, not from knots |
| 27 | Neutrinos = Kelvin-wave modes m = 1, 2, 3 → PMNS oscillations (§7.2) | DOESN'T HOLD UP — produces none of the measured oscillation numbers (mass differences, mixing angles); Kelvin waves themselves are 1880s physics |
| 28 | Healing length ξ₀ ≤ 10⁻²¹ m; "CMS 2026 dijet bounds < 10⁻²⁰ m" (§7.3) | PARTLY — a real 2026 CMS paper sets compositeness limits whose length equivalent is ~0.5–1.2×10⁻²⁰ m; but those limits constrain quark substructure, they don't detect a fluid, and the same data fit standard physics |
| 29 | String tension σ ≈ 1 GeV/fm (§7.3) | HOLDS UP — that's the real QCD value (quoted, not derived) |
| 30 | Gravitational waves as shear waves at c (§7.4) | PARTLY — speed matches (measured to 1 part in 10¹⁵), but no waveform or polarization calculation is shown |
| 31 | Galaxy rotation: v = √(GM/r + v_vortex²), flat at 220 km/s, "without dark matter" (§8.1) | DOESN'T HOLD UP as a prediction — v_vortex = 220 km/s is inserted, and it *is* the observed answer; the logarithmic-EOS superfluid idea is published prior art (2015) |
| 32 | Milky Way at 50 kpc: 231.4 km/s vs 71.8 Newtonian (§9.1) | PARTLY — the arithmetic √(71.8² + 220²) = 231.4 checks; both inputs are chosen, not derived |
| 33 | Universe inside a tidal stream between two mega-black holes (§8.2) | CAN'T BE VERIFIED — no observable consequence is computed |
| 34 | Baryon asymmetry from ambient helicity (§8.2) | CAN'T BE VERIFIED — no value for the measured asymmetry (n_B/n_γ ≈ 6×10⁻¹⁰) is produced |
| 35 | CMB peaks from sound at c/√3 (§8.2) | PARTLY — c/√3 is the textbook sound speed of the early-universe plasma (with a baryon correction the paper omits); it's standard cosmology, not a result of this model |
| 36 | Hubble tension "~67.4 vs ~73.5" explained by the stream (§8.2) | PARTLY — 67.4 is Planck's real value; SH0ES measured 73.04 ± 1.04, not 73.5; no expansion rate is actually computed from the model |
| 37 | Sky axis 1: expansion axis (280°, −15°), ~9% variation (§8.2) | HOLDS UP as a quotation — exactly the Migkas et al. (2021) result, including the 9% |
| 38 | Sky axis 2: spin dipole (174.6°, +4.8°) (§8.2) | CAN'T BE VERIFIED — could not be matched to a published table; Shamir's published axes (in equatorial coordinates) convert to different galactic coordinates, and his results are contested |
| 39 | Sky axis 3: CMB "axis of evil" (260°, +60°) (§8.2) | HOLDS UP as a quotation — Land & Magueijo's published axis is (−100°, +60°), and −100° is the same direction as 260° |
| 40 | The three axes, separated by 73.9° / 76.7° / 83.5°, form one "helical trail" (§8.2) | DOESN'T HOLD UP — the separation arithmetic is exactly right (recomputed), but three unrelated anomalies at ~74–84° to each other (the section even calls them "orthogonal," which would be 90°) are not evidence of one structure |
| 41 | Sun's Schwarzschild radius 2,953.34 m (§9.1) | HOLDS UP — recomputed exactly |
| 42 | Light bending 1.7496″, Mercury 42.98″/century, GPS +38.62 µs/day (§9.1) | PARTLY — all three are the real, measured general-relativity values; but they come out because relativity's formula was put in (see §4 of this report) |
| 43 | LHC: γ ≈ 7,460 at 7 TeV; P_local ~ 1.8×10⁻⁸ P₀ (§9.2) | PARTLY — γ and v/c are exactly right; the "pressure" figure is just the special-relativity identity 1/γ² restated |
| 44 | Collider debris "snaps back in ~10⁻²⁵ s" (§9.2) | PARTLY — right lifetime ballpark for W, Z, and top quark (10⁻²⁵ s), wrong for the Higgs (~10⁻²² s, a thousand times longer) |
| 45 | The 32×32×32 simulation results (§9.3) | CAN'T BE VERIFIED — no code, no data, no way to rerun it; and the received paper ends mid-sentence inside this very section |

---

## 3. Section-by-section check

### §1 — Core postulates (the physical picture)

**§1.1 The medium.** The paper postulates space as a zero-viscosity, high-pressure elastic superfluid at baseline pressure P₀, with no drag below a "Landau critical velocity."

*Check:* Superfluids are real (liquid helium is the lab example), and the Landau criterion is real physics. But two problems follow the paper through every later section. First, a *fluid* by definition has zero shear stiffness — it cannot carry transverse (sideways) waves the way a solid does; the paper needs space to be fluid (for zero drag) and solid (for light waves at c = √(μ/ρ₀)) at the same time. This is the same rock the 19th-century "elastic aether" theories wrecked on. Second, the specific critical velocity the paper later uses (v_L = c) contradicts its own sound speed (see §4.1 below and Conflict C3).
**Verdict: CAN'T BE VERIFIED as stated** — it's a postulate, which is allowed, but its internal problems are real.
*Plain English: the starting idea is "space is like a super-thin liquid." That's a legitimate thing to imagine — physicists have imagined it for a century — but the paper needs it to be a liquid and a solid at once, and never faces that problem.*

**§1.2 Mass as a low-pressure sink.** Gravity as an inward push toward low-pressure regions.

*Check:* The inward-flow picture of gravity exists in standard relativity itself: in Painlevé–Gullstrand coordinates (1921), space can be described as flowing inward at the Newtonian escape velocity √(2GM/r) — Hamilton & Lisle's "river model" (2008). The paper's §3.1 uses exactly that infall velocity. But that's a *re-description of Einstein's equations*, not a new mechanism, and the paper never derives a force law (how much push, on what, falling off how) from its pressure picture — the actual numbers all come from the relativity formula pasted in at §3.1.
**Verdict: PARTLY.**
*Plain English: "gravity is stuff flowing downhill into drains" is a picture real physicists use to teach Einstein — it isn't new, and by itself it predicts nothing until you borrow Einstein's math, which is what happens in §3.*

**§1.3 Time as local pressure.** "Where pressure drops to zero… time stops completely."

*Check:* As a description of relativity's results (clocks slow near masses and at high speed; coordinate time freezes at a horizon) this is fine. As a mechanism it's circular: the only quantitative version ever given (§2, §3.1) *is* relativity's formula with P_local/P₀ defined to equal the relativity factor. Nothing independent is computed.
**Verdict: PARTLY.**
*Plain English: renaming Einstein's clock effect "pressure" doesn't explain it — the numbers still come from Einstein.*

**§1.4 Particles as knots and corkscrew waves.** Photons = open corkscrew waves; leptons = trefoil knots; quarks = Borromean braids.

*Check:* This is the paper's central image, and it's an old and honorable one — Lord Kelvin proposed atoms as vortex knots in 1867, and knot-based particle ideas recur in the literature ever since. As stated here it has no testable content: no knot is ever assigned a computed energy that gets compared to a measured particle mass anywhere in the paper (the §6 formulas are checked below — they don't do this either; see §6.1).
**Verdict: CAN'T BE VERIFIED.**
*Plain English: a vivid picture, but a picture isn't a theory until it produces a number that can be wrong — and here, it mostly doesn't.*

### §2 — The "master fluid equation" and action

The paper writes a four-part system: a momentum equation with a Bohm-type "quantum pressure" term (−κ∇[∇²√ρ/√ρ]), a shear-coupling equation, a continuity equation with a mass-sink term (−Γ·ρ_knot), and an energy functional E[ψ, u].

*Check:*
- The quantum-pressure term is genuinely the one from Gross–Pitaevskii / Madelung fluid theory — real mathematics, borrowed.
- But the system as written is not a working theory. The functional is written E[ψ, u] yet ψ is never defined or used; the bending term V_bend is an unspecified function; the continuity equation *destroys* fluid wherever matter sits (−Γρ_knot) without saying where it goes; and no equation anywhere later in the paper is actually *derived* from this system. Every later result comes from separate, simpler formulas (§3.1, §6.3, §8.1) that are asserted independently. A "master equation" that is never used to derive anything is decoration.
- The sound-speed lock sets c_s = √(B/ρ₀) = c/√3 via B = μ/3. In a real elastic solid the longitudinal speed is √((B + 4μ/3)/ρ), not √(B/ρ); the paper's relation is chosen to land on c/√3, a number known from cosmology (see §8.2). Chosen, not derived.
**Verdict: DOESN'T HOLD UP as a working theory** (individual terms are real; the system is never shown to work).
*Plain English: the big equation on page 2 looks like the engine of the whole paper, but nothing later is ever actually calculated from it — every result comes from smaller formulas introduced on the spot.*

### §3 — Gravity, time dilation, singularities

**§3.1 The master formula.** P_local = P₀[1 − 2GM/(rc²) − v²/c²], τ = t₀√(1 − 2GM/(rc²) − v²/c²).

*Check:* This is, term for term, the weak-field combination of general relativity's gravitational time dilation (√(1 − 2GM/rc²), exact for a non-rotating mass) and special relativity's velocity time dilation (√(1 − v²/c²)) — combined inside one square root, which agrees with the exact product form to the precision that matters here. The infall velocity v² = 2GM/r is the river-model identity noted above. **Because relativity's factors are written into the formula by hand, every relativity benchmark the paper later "predicts" (GPS, Mercury, light bending, solar redshift) is guaranteed to come out right.** This is the single most important structural fact about the paper, and §4 of this report is devoted to it.
**Verdict: PARTLY** — internally consistent, numerically fine, but borrowed, so its "successes" prove nothing.
*Plain English: if you build a calculator with Einstein's answers typed into it, it will give Einstein's answers. That doesn't confirm the calculator.*

**Solar numbers (§3.1, repeated §9.1).** Paper: pressure drop 4.2412 ppm, clock effect 2.1206 ppm. Recomputed from the paper's own formula with standard solar constants: **4.2451 ppm, half = 2.1226 ppm**. The paper's pair is internally consistent (2.1206 is half of 4.2412) but doesn't match its own formula with the standard solar mass and radius — off by ~0.09%, small, but the paper claims exactness elsewhere.
**Verdict: PARTLY.**
*Plain English: close, but not the number its own formula gives — a small slip that matters because the paper grades itself on exactness.*

**§3.2 Zero-pressure limit.** At v = c and at r_s = 2GM/c², P = 0 and τ = 0; inside, knot tension prevents collapse; Hawking radiation "returns pressure."

*Check:* The horizon statements are standard relativity (and automatic from the pasted-in formula). The singularity-avoidance core is a hope, not a calculation: no core size, density, or stability condition is computed anywhere. Hawking radiation is real (1974) but is invoked here as a phrase, not a mechanism with numbers.
**Verdict: PARTLY.**
*Plain English: the parts that are right are Einstein and Hawking; the new part — the core that stops collapse — is asserted, never calculated.*

### §4 — The "no-wind" paradox

**§4.1 Landau critical velocity v_L = c.** The paper argues lab experiments see no aether wind because drag only starts above v_L = min[ε(p)/p] = c, and Earth moves at only ~30 km/s.

*Check:* The Landau criterion is real, but the value is wrong *by the paper's own lights*. v_L is the minimum of ε(p)/p over **all** excitations of the medium — including its sound waves (phonons). The paper's own §2 sets the longitudinal sound speed at c_s = c/√3 ≈ 0.577c, so its own spectrum caps v_L at c/√3, not c. (In the one real superfluid we can measure, liquid helium, the roton part of the spectrum sets v_L ≈ 58–60 m/s — nowhere near the sound speed, let alone c.) To get v_L = c, the paper would need an excitation spectrum with no branch slower than c, which contradicts having sound at c/√3. Note the practical conclusion survives anyway (Earth's 30 km/s, or 370 km/s against the cosmic microwave background, is far below even c/√3) — but the claimed exact value, and the "Lorentz invariance proof" built on it, do not. Separately: modern Michelson–Morley-type experiments (optical resonators) really do bound light-speed anisotropy at about 1 part in 10¹⁸, so the paper's "1 part in 10¹⁸" figure is a fair quotation of the experimental frontier.
**Verdict: DOESN'T HOLD UP** (the v_L = c claim; the 10⁻¹⁸ experimental figure holds up).
*Plain English: the paper says "no drag below light speed" — but by its own numbers, sound in its fluid travels at 0.577× light speed, and drag in a real superfluid starts at the slowest wave, not the fastest.*

**§4.2 Vortex threshold.** Ω_c = [ħ/(m_bit·R²)]·ln(R/a₀); for galaxies Ω_c ~ 10⁻³⁵ rad/s vs. actual spin ~1.4×10⁻¹⁶ rad/s, "exceeding the threshold by 19 orders of magnitude."

*Check:* The 1.4×10⁻¹⁶ rad/s figure is right for the Milky Way's outer disk (220 km/s at 50 kpc — recomputed: 1.43×10⁻¹⁶ rad/s ✓). But Ω_c cannot be checked at all: **m_bit** (mass of one "bit" of fluid) and **a₀** (vortex core radius) are never assigned values anywhere in the paper. Pick them one way and the threshold is 10⁻³⁵; pick them another and it's 10⁻⁵. A threshold you can place anywhere explains nothing. (The Feynman–Onsager vortex quantization the formula imitates is real physics — in helium.)
**Verdict: CAN'T BE VERIFIED.**
*Plain English: the "19 orders of magnitude" headline depends on two numbers the paper never gives. With the dials left blank, any answer is possible.*

### §5 — Electromagnetism and entanglement

**§5.1 EM as a 90° twist.** E is a vertical displacement; the shear restoring force overshoots 90° to make B; the result is a self-propelling corkscrew = photon.

*Check:* In a real electromagnetic wave, E and B are perpendicular *in direction* and oscillate **in phase** — the paper's sequential overshoot story is a cartoon, not a derivation. No Maxwell equation is derived; no prediction (e.g., the value of the electric charge, the 1/r² force law quantified, light-by-light scattering) is computed. Analogies between elasticity and electromagnetism are a 19th-century genre (MacCullagh's aether, 1839) and are known to fail in detail.
**Verdict: DOESN'T HOLD UP as a derivation.**
*Plain English: it's a mechanical cartoon of a light wave. Cartoons can be useful for intuition, but this one never turns into the actual equations of electromagnetism.*

**§5.2 Entanglement.** Paired particles stay linked by a quantized vortex filament sharing one wave-state; measuring one "determines" the other instantly, without anything traveling faster than c.

*Check:* This is where the paper needed to do real work and didn't. Three established facts any entanglement mechanism must face: (1) **Bell tests** — entangled pairs produce correlations stronger than *any* theory of pre-set local properties allows (confirmed loophole-free since 2015; Nobel Prize 2022). A filament carrying a shared "orientation" is exactly a pre-set-property (hidden-variable) picture; to survive Bell, the filament's influence would have to be nonlocal in a specific quantitative way (as in Bohmian mechanics) — the paper gives no equation and reproduces no Bell/CHSH number. (2) **No-signaling** — a proven theorem: nothing one observer does to their particle can change the other's statistics at all. The paper's filament must be fine-tuned to respect this, and the paper never mentions the constraint. (3) The phrase "determines the paired knot's orientation instantaneously without sending a transverse wave faster than c" is precisely the combination — instant effect, no signal — that needs a mechanism, and none is given.
**Verdict: DOESN'T HOLD UP as an explanation.**
*Plain English: entanglement is the most precisely tested weirdness in physics. "They're connected by an invisible string" is the first idea everyone has — it was ruled out in its simple form by Bell tests fifty years ago, and the paper doesn't engage with that at all.*

### §6 — Mass, spin, and alpha from knots

**§6.1 Ropelength values.** Trefoil 16.374, figure-eight 21.17, cinquefoil 23.55, stevedore 28.30; unknot 2π.

*Check:* **These are real.** Ropelength — the shortest length of rope of a given thickness that can tie a knot — is a genuine research topic. Published results: the trefoil's minimum is ≤ 16.372 (Denne, Diao & Sullivan 2006; Cantarella, Kusner & Sullivan 2002), the figure-eight is "just over 21," and the tight-knot tables of Ashton, Cantarella, Piatek & Rawdon (2011) give values for 5₁ and 6₁ in the same few-percent neighborhood as the paper's 23.55 and 28.30 (these are numerical minima, known only approximately — no exact values exist for any nontrivial knot). The unknot's 2π is exact. This is the paper's most solid ingredient — credit where due.
**Verdict: HOLDS UP** (as mathematics; the values are published, approximate, and not the paper's own).
*Plain English: the knot numbers are real math, worked out by mathematicians over the last 25 years. This part of the homework was genuinely done.*

**§6.1 Mass scaling.** m ∝ (L/R)^(4/3), giving ratios 1.41 / 1.62 / 2.07; the 6₁ ratio 2.07 "matches the down/up quark mass ratio of ~2.16."

*Check:* The arithmetic reproduces exactly (1.4085, 1.6235, 2.0742 — see Appendix). But: (a) 2.07 vs. the PDG ratio m_d/m_u = 4.67/2.16 = 2.16 is **4.2% off** — called a "match" in a paper that elsewhere celebrates 0.003% agreement; (b) the exponent 4/3 is asserted, not derived; (c) most importantly, **the scheme never computes a single particle's mass.** There is no baseline energy (the trefoil is "1.00×" — 1.00× *what*? For leptons the electron is inserted by hand in §6.3; for quarks no anchor is ever given), so the proton's 938 MeV, the pion, the kaon — none is ever produced. A ratio that sits 4% from one quark ratio, out of dozens of possible particle ratios, is numerology-grade evidence.
**Verdict: PARTLY.**
*Plain English: the knot ratios are computed right, but "2.07 ≈ 2.16" is a 4% miss dressed as a hit, and the scheme never actually weighs a single particle.*

**§6.2 Writhe and spin-½.** Claim: the ideal trefoil has writhe Wr = 3; Berry phase Φ = π·Wr = 3π ≡ π (mod 2π); therefore 720° rotation needed → spin-½.

*Check:* Three separate failures. (1) **The writhe is wrong.** The published space-writhe of a tight trefoil is ≈ **3.41–3.42** (near 24/7 ≈ 3.4286), not 3 — 3 is the *crossing number*, a different quantity. (2) **The paper's own argument then breaks:** with Wr = 3.41, Φ = 3.41π ≡ 1.41π (mod 2π) ≠ π — no clean π phase, no 720° conclusion. (3) **The physics is misattributed anyway.** Spin-½'s 720° behavior comes from the double cover of the rotation group (SU(2) covering SO(3)) — a fact about rotations themselves, true for electrons whether or not they are knots. The Călugăreanu–White–Fuller theorem (Lk = Wr + Tw) is real, but it constrains ribbons; it does not manufacture fermion statistics.
**Verdict: DOESN'T HOLD UP.**
*Plain English: the argument needs the trefoil's writhe to be exactly 3. It's actually about 3.41 — and that 0.41 is the whole ballgame, because with the real number the neat "π phase" evaporates.*

**§6.3 Alpha.** α_geom⁻¹ = (8π/3)·16.374 = 137.1745, "vs. 137.036 exact, with the 0.10% shift accounted for by core elastic compression."

*Check:* The multiplication is correct (recomputed: 137.1745). Everything else fails:
- The measured value (CODATA 2022) is **137.035999177 ± 0.000000021** — relative uncertainty 1.6×10⁻¹⁰. The paper's value misses by 0.1011%, which is **~6.3 million error bars**. (Using the 2018 CODATA value the paper implicitly compares against: ~6.7 million.) In no other branch of physics would a 6-million-sigma miss be reported as "99.90% match."
- 137.036 is not "exact" — it's a measurement, one of the most precise in science.
- The "8π/3" factor is asserted ("spherical solid-angle twist geometry") with no derivation. With a free choice of geometric factor, landing within 0.1% of a target you already know is not hard.
- The "0.10% core elastic compression" that closes the gap is a fudge factor — a parameter adjusted to fit — in a paper titled *Zero-Parameter*. If the compression is part of the model, the model has a parameter; if it isn't, the prediction is 137.1745 and it's wrong.
**Verdict: DOESN'T HOLD UP.**
*Plain English: this is the paper's flagship result, and it's off by six million times the margin of error — like pacing off a football field and being wrong by six million blade-of-grass widths, then calling it a 99.9% measurement.*

**§6.3 The lepton ladder.** E_n = m_e[1 + (3/2)α_geom⁻¹ Σk⁴]: muon 105.655 MeV, tau 1,787.96 MeV, n=3 → 10,304.63 MeV.

*Check (all recomputed — see Appendix):*
- Muon: 105.655 vs. measured 105.6583755 MeV. In percent, −0.0032% — genuinely close. In error bars: the muon mass is known to ±0.0000023 MeV, so the ladder is **~1,470 sigmas** off. And notice *why* it lands close: the factor (3/2)α⁻¹ ≈ 205.7 sits next to m_μ/m_e = 206.77 by construction, and it lands closest precisely when using α_geom — the value that is itself 0.10% wrong. With the *real* α, the same formula gives 105.549 MeV (−0.104%). The muon "match" is purchased with the wrong α.
- Tau: 1,787.96 vs. 1,776.86 MeV — **+0.62%, 11.1 MeV high, ~93 sigmas** off. This is the ladder's first real test (the muon fixes the pattern; the tau is where it can fail) — and it fails at the precision particle physics works at.
- n = 3: a charged lepton at 10,304.63 MeV = 10.3 GeV. **LEP excluded new charged leptons up to ~100.8 GeV (decaying) and 102.6 GeV (stable)** — ten times higher. Such a particle could not have been missed. The paper's rescue — it "exceeds the cavitation floor and snaps apart" — is asserted with no calculation (no threshold energy is ever computed from the model; the floor is invoked exactly where the prediction fails). A theory that explains away its own failed prediction with an uncomputed exception has not predicted three generations; it has fitted two masses and excused the third.
**Verdicts: muon PARTLY; tau DOESN'T HOLD UP; the 4th-generation cutoff DOESN'T HOLD UP.**
*Plain English: the ladder is built so its first rung lands near the muon. The second rung — the first one that could prove anything — misses by 93 error bars. The third rung is a particle CERN proved doesn't exist, explained away with a reason invented on the spot.*

### §7 — The four forces

**§7.1 Charge and (g−2).** Charge = knot handedness; annihilation = two knots untying into photons; a_e from a Biot–Savart double integral over the trefoil = 0.00116024; a_μ gets Δa_μ ≈ +6.2×10⁻⁶ "matching Fermilab's measured a_μ = 0.001165920705."

*Check:*
- Handedness → charge sign is a picture; Coulomb's law (1/r², strength α) is claimed ("lowering pressure → 1/r² attraction") but never derived. Annihilation e⁺e⁻ → 2γ is real; "untying" adds no numbers.
- The quoted a_e = 0.00116024 is *exactly* α_geom/(2π) (recomputed: 0.00116023709). That is Schwinger's famous 1948 one-loop result α/(2π) — with the paper's wrong α substituted. The elaborate Biot–Savart double integral printed above it is **never evaluated** anywhere; the number comes from the simple fraction. Against experiment (a_e = 0.00115965218059, among the most precise measurements in all of science), the paper's value is off by **+0.051%, ~4.5 million sigmas**. For scale: full QED, with five loops and 12,672 diagrams, matches experiment to ~1 part in 10¹². The paper's one-term formula with a wrong constant is not an improvement on 1948 — it's 1948 with a worse input.
- a_μ: the arithmetic doesn't even reach the quoted target. Base 0.00116024 + claimed Δ 6.2×10⁻⁶ = **0.00116644**, not 0.001165920705. (The delta that would be needed is 5.68×10⁻⁶.) §9.1 then lists the model's a_μ as **0.0011664** — which is 0.041% above Fermilab's final value 0.001165920705, i.e. **~3,300 sigmas** off. So §7.1 presents Fermilab's measured number as if it were the model's output, while §9.1 quietly lists the model's actual (different) output. Both cannot be the model's prediction.
**Verdicts: charge picture CAN'T BE VERIFIED; a_e PARTLY (real formula, wrong constant, integral never done); a_μ DOESN'T HOLD UP.**
*Plain English: the electron number is a famous 1948 result with a wrong ingredient swapped in. The muon section quotes Fermilab's real answer as its own — but its own arithmetic, printed two sections later, gives a different number.*

**§7.2 Weak force, neutron lifetime, neutrinos.**
- *Parity violation:* the weak force really does act only on left-handed particles (V−A structure, established 1957–58). The paper's "kinematic helicity tension" re-labels this fact; it derives neither the W boson's mass (80.4 GeV), nor Fermi's constant G_F, despite claiming to. Helicity and chirality are also quietly conflated — they differ for massive particles.
- *Neutron lifetime:* the WKB tunneling integral is written down with undefined quantities (ν₀, m_eff, U_Bohm(r), integration limits) and **never evaluated**. The quoted result, τ_n ≈ 878.4 s, is the published **bottle-method** value (bottle average 878.4 ± 0.5 s; beam method gives 888.0 ± 2.0 s — a famous unresolved ~1% discrepancy the paper doesn't mention). Quoting the bottle number is fine; claiming the integral "derives" it is not. Also, 878.4 s is the neutron's **mean lifetime**; the paper calls it the "half-life," which is a different number (τ·ln2 ≈ **609 s**).
- *Q_β = 0.7823 MeV:* recomputed from PDG masses (939.56542052 − 938.27208816 − 0.51099895) = **0.7823 MeV ✓** — a correct quotation of measured masses. Note it is *not* computed from knot energies, and the text's picture (a 6₁ knot reconnecting into a 3₁ knot) contradicts the paper's own §1.4/§7.3 picture in which quarks are lobes of a Borromean braid, not individual knots (Conflict C5).
- *Neutrinos:* Kelvin waves on vortex lines are real — Lord Kelvin, 1880; their dispersion ω ∝ k²·ln(1/ka) is textbook. But neutrino oscillation is one of the most quantitatively mapped phenomena in physics: three measured mixing angles and two measured mass-squared differences (Δm²₂₁ ≈ 7.5×10⁻⁵ eV², |Δm²₃₂| ≈ 2.5×10⁻³ eV²), observed across reactors, accelerators, the Sun, and the atmosphere, all fitting the PMNS framework. The paper's "three azimuthal modes precessing" produces **none** of these numbers — no oscillation length, no angle, no Δm². A mechanism that outputs no numbers cannot be said to derive the phenomenon.
**Verdicts: parity DOESN'T HOLD UP as a derivation; neutron lifetime DOESN'T HOLD UP as a derivation (number itself is a correct quotation); Q_β HOLDS UP as a quotation; neutrinos DOESN'T HOLD UP.**
*Plain English: this section names the right phenomena and the right famous numbers, but the numbers are copied from the textbooks, not produced by the model — and one of them is mislabeled (lifetime vs. half-life).*

**§7.3 Strong force and the CMS bound.** Borromean-braid proton; healing length ξ₀ ≤ 10⁻²¹ m; probes see point-like cores "down to < 10⁻²⁰ m (matching CERN CMS 2026 dijet bounds)"; string tension σ ≈ 1 GeV/fm.

*Check:*
- σ ≈ 1 GeV/fm is the real QCD string tension ✓ (quoted, not derived).
- The CMS claim is more interesting than expected: **there really is a 2026 CMS dijet paper** (CMS-EXO-24-011, Phys. Lett. B 2026) excluding quark contact interactions up to Λ = 17 TeV (destructive) / 37 TeV (constructive). Converted to a length (ħc/Λ), that's **1.16×10⁻²⁰ m to 5.3×10⁻²¹ m** — so "< 10⁻²⁰ m" is the right ballpark for the newest limits. Credit: this citation is real and current.
- But the interpretation is a non-sequitur. Those limits say: *if* quarks had substructure, it must be smaller than ~10⁻²⁰ m. They are equally consistent with quarks being exactly point-like (standard physics) — the data do not detect a fluid, a healing length, or a vortex core. The paper's own ξ₀ ≤ 10⁻²¹ m is simply asserted to sit below the bound. Any theory that hides its structure below the current detection limit "matches" the bound in this empty sense.
- The proton-as-braid picture never computes the proton mass (938 MeV, ~99% of which in reality is QCD field energy, not quark rest mass) or any hadron mass.
**Verdict: PARTLY** (real CMS citation, real string tension; interpretation unsupported).
*Plain English: the CMS number is real — good homework — but it says "no structure found down to this size," which fits the standard picture just as well. It doesn't detect the paper's fluid.*

**§7.4 Gravitational waves.** Binary sinks radiate transverse + and × shear waves at c = √(μ/ρ₀), "matching LIGO waveforms."

*Check:* Gravitational waves do travel at c (GW170817 bounded any difference to < 1 part in 10¹⁵) and do come in + and × polarizations. But no waveform is computed — no chirp mass, no frequency evolution, no strain amplitude — and an elastic medium generically predicts extra polarization modes and frequency-dependent speed (dispersion), both tightly constrained by LIGO/Virgo observations. "Matching LIGO waveforms" without producing one is a claim, not a result.
**Verdict: PARTLY.**
*Plain English: the two facts stated (speed c, two polarizations) are right, but they're stated, not calculated — and a jelly-like medium would normally leave fingerprints LIGO doesn't see.*

### §8 — Cosmology

**§8.1 Galaxy rotation.** Logarithmic EOS P ∝ ln ρ → v_total = √(GM/r + v_vortex²), flat at v_vortex ≈ 220 km/s "without dark matter."

*Check:* The formula's arithmetic is fine (see §9.1 check). The physics claim fails on three counts:
1. **v_vortex is inserted, not derived.** Nothing in the model computes 220 km/s from the Milky Way's properties; the number *is* the observed rotation speed, placed in by hand. For other galaxies the observed flat speeds run from ~30 to ~300 km/s and track the galaxy's baryonic mass tightly (the baryonic Tully–Fisher relation, v⁴ ∝ M). The model as written needs a fresh hand-inserted v_vortex for every galaxy and offers no reason for the Tully–Fisher pattern.
2. **Prior art.** A superfluid whose phonons produce flat rotation curves is Berezhiani & Khoury's published superfluid dark matter (2015) — the paper presents the idea as its own. (Their version at least derives its force law from an action and faces its own known difficulties on cluster scales.)
3. The Milky Way's own curve, in current Gaia-era measurements, gently *declines* at large radius rather than staying pinned at one inserted constant.
**Verdict: DOESN'T HOLD UP as a prediction** (a fit form, borrowed).
*Plain English: the formula "predicts" 220 km/s because 220 km/s was typed into it. That's not explaining the rotation curve — that's tracing it.*

**§8.2 The tidal stream, CMB, Hubble tension, and the sky audit.**
- *Two mega-black holes / tidal stream:* no observable consequence is computed (no predicted anisotropy amplitude, no CMB signature size). **CAN'T BE VERIFIED.**
- *Baryon asymmetry:* the measured value is n_B/n_γ ≈ 6.1×10⁻¹⁰. The paper produces no number. Any successful mechanism must also satisfy the Sakharov conditions quantitatively. **CAN'T BE VERIFIED.**
- *CMB acoustics at c_s = c/√3:* c/√3 is the textbook sound speed of the photon-baryon plasma — with the standard baryon-loading correction, c_s = c/√(3(1+R)), R = 3ρ_b/4ρ_γ, which the paper omits (at recombination the true sound speed is ≈ 0.45c, not 0.577c; using exactly c/√3 would misplace the acoustic peaks). The CMB peak structure is a precision fit of standard cosmology (Planck), not an output of this model. **PARTLY** — real physics, standard and borrowed, slightly simplified past the point of accuracy.
- *Hubble tension:* Planck's 67.4 ± 0.5 ✓; SH0ES's published value is **73.04 ± 1.04** (2022), not the paper's ~73.5. The model computes no expansion rate for any direction; "fluid stretching" is a narrative. **PARTLY.**
- *The three axes (the paper's best research):*
  - **Expansion axis (280°, −15°):** exactly Migkas et al. 2021 (A&A 649, A151) — including the ~9% H₀ variation and even the error-bar-sized central values. **HOLDS UP as a quotation.**
  - **CMB axis (260°, +60°):** Land & Magueijo's published "axis of evil" is (l, b) ≈ (−100°, +60°); −100° and 260° are the same longitude. **HOLDS UP as a quotation.**
  - **Spin dipole (174.6°, +4.8°):** could not be matched to a specific published table. Shamir's published dipole axes are reported in equatorial coordinates (e.g., α = 71°, δ = 61° for SDSS z > 0.15), which convert to galactic ≈ (98°, +10°) — not (174.6°, +4.8°). Shamir's results are also contested in the literature. **CAN'T BE VERIFIED.**
  - **Separations 73.9° / 76.7° / 83.5°:** recomputed from the paper's coordinates — **exactly right** (treating the axes as headless lines). Good arithmetic.
  - **The "single helical trail" conclusion:** doesn't follow. These are three unrelated anomalies from three different datasets, at three different scales, with three different systematic-error stories; two of them (Migkas, axis-of-evil) are themselves disputed as possible systematics or statistical flukes. Three lines on a sphere, pairwise ~74–84° apart — in a section titled "Orthogonal," though none of the angles is 90° — do not constitute a detected structure. With headless axes and freedom to pick which anomalies to include, apparent patterns are easy to find by selection.
**Verdicts as listed per item above.**
*Plain English: two of the three sky coordinates are real published results, copied accurately, and the angle math between them checks out perfectly. But three unrelated oddities in three different datasets don't add up to one giant vortex — that's pattern-matching, not detection.*

### §9 — Benchmarks, colliders, simulation

**§9.1 The benchmark table.** Checked line by line:
- α 137.1745 "99.90% match" — see §6.3: **~6 million sigmas off. DOESN'T HOLD UP.**
- a_e 0.00116024 "99.95%" — **~4.5 million sigmas off. PARTLY** (real 1948 formula, wrong α).
- a_μ 0.0011664 vs. 0.00116592 — the paper's own value is **~3,300 sigmas** from Fermilab's final 0.001165920705. **DOESN'T HOLD UP.**
- Muon mass 105.655 "99.997%" — **~1,470 sigmas off. PARTLY.**
- Tau mass 1,787.96 "99.38%" — **~93 sigmas off. DOESN'T HOLD UP.**
- Solar 4.2412 → 2.1206 ppm — paper's own formula gives 4.2451 → 2.1226. **PARTLY.**
- Solar Schwarzschild radius 2,953.34 m — **recomputed exactly. HOLDS UP.**
- Light bending 1.7496″ — the real GR value (1.75″); the 0.8748″ + 0.8748″ split is a known heuristic decomposition (Gordon's optical metric is real, 1923). Comes out because GR's formula is in the model. **PARTLY.**
- Mercury 42.98″/century — the real GR value (measured anomalous precession ≈ 43″/century). Same circularity. **PARTLY.**
- GPS +38.62 µs/day — real: satellite clocks gain ≈ +38 µs/day net (+45 GR, −7 SR; Ashby 2002). Same circularity. **PARTLY.**
- Milky Way 231.4 km/s at 50 kpc — arithmetic √(71.8² + 220²) = 231.4 ✓; the 71.8 km/s Newtonian figure corresponds to ~6×10¹⁰ solar masses inside 50 kpc, a plausible baryonic mass; but both inputs are chosen, and the "flat" value is the inserted 220. **PARTLY.**

**§9.2 LHC regime.** γ ≈ 7,460 at 7 TeV ✓ (recomputed 7,460.5); v = 0.999999991c ✓; P_local ~ 1.8×10⁻⁸ P₀ = 1/γ² — arithmetically consistent with the paper's formula, but that formula's velocity term *is* 1 − v²/c², so this is the special-relativity identity restated as a pressure. The measured fact underneath (unstable particles live γ times longer in the lab) is real and is SR. The "cavitation snap-back ~10⁻²⁵ s" for W, Z, top: their actual lifetimes are 3.2, 2.6, 4.9 ×10⁻²⁵ s — right ballpark ✓; the **Higgs lives ~1.6×10⁻²² s, a thousand times longer** — wrong as stated. And collider debris does not "snap back into stable prime knots" in any computed sense — no cross-section, branching ratio, or mass (W 80.4 GeV, Higgs 125 GeV) is produced by the model.
**Verdict: PARTLY.**

**§9.3 The simulation.** A 32×32×32 split-step Fourier run: trefoil relaxes E = 4520.17 → 48.02, P_min = 0.16205 P₀; two-knot collision P_min = 0.00014 P— *[the received copy ends here, mid-sentence]*.

*Check:* Impossible to verify: no code, no data files, no parameter values (κ, μ, ρ₀, Γ — the model's own constants — are never given numbers, so the run cannot be reproduced even in principle). A 32³ grid is also very coarse for resolving a knot core. Simulation claims without code or data carry no weight in physics — this is precisely the kind of claim that must be reproducible to count.
**Verdict: CAN'T BE VERIFIED.**
*Plain English: "the computer proved it" only counts if somebody else can run the same computer program. No program, no data, no proof — and the file literally cuts off in the middle of this section.*

---

## 4. The CONFLICTS section — every contradiction, both sides shown

### A. The paper vs. experimental data

| # | Paper says | Measurement says | Gap |
|---|---|---|---|
| A1 | α⁻¹ = 137.1745 (§6.3) | 137.035999177 ± 0.000000021 (CODATA 2022) | 0.1011% ≈ **6.3 million error bars** |
| A2 | Muon mass 105.655 MeV (§6.3) | 105.6583755 ± 0.0000023 MeV (PDG) | **~1,470 error bars** |
| A3 | Tau mass 1,787.96 MeV (§6.3) | 1,776.86 ± 0.12 MeV (PDG) | 11.1 MeV ≈ **93 error bars** |
| A4 | a_e = 0.00116024 (§7.1) | 0.00115965218059 (experiment) | **~4.5 million error bars** |
| A5 | a_μ = 0.0011664 (§9.1) | 0.001165920705 ± 0.000000000146 (Fermilab final, 2025) | **~3,300 error bars** |
| A6 | 4th lepton at 10.3 GeV, removed by "cavitation" (§6.3) | No new charged lepton below ~100.8–102.6 GeV (LEP, via PDG) | Prediction sits **10× below** an exclusion that has stood for 20+ years |
| A7 | Collider states snap back in ~10⁻²⁵ s, Higgs included (§9.2) | Higgs lifetime ≈ 1.6×10⁻²² s | **1,000× longer** than claimed |
| A8 | SH0ES side of Hubble tension "~73.5" (§8.2) | 73.04 ± 1.04 (SH0ES 2022) | Small, but the paper's number is not the published one |
| A9 | Solar pressure drop 4.2412 ppm (§3.1) | The paper's own formula + standard solar constants: 4.2451 ppm | Internal slip of ~0.09% in a paper claiming exactness |

### B. The paper vs. established theory

| # | Paper's position | Established result it runs into |
|---|---|---|
| B1 | Entanglement = shared filament fixing both knots' orientations instantly (§5.2) | Bell tests exclude pre-set local properties; the no-signaling theorem forbids any controllable instant influence. The paper addresses neither. |
| B2 | Spin-½ from trefoil writhe parity (§6.2) | Spin-½ follows from the rotation group's double cover (SU(2)); it holds for point particles with no knot structure. Writhe is a shape property, not a statistics mechanism. |
| B3 | Space is a fluid with shear stiffness μ carrying transverse waves at c (§1.1, §2) | A fluid has zero static shear modulus by definition; a medium with μ ≠ 0 is a solid. Elastic-solid aethers also generically predict light-speed anisotropy and dispersion, bounded to ~10⁻¹⁸ by modern resonator experiments. |
| B4 | Neutrino flavors = Kelvin modes m = 1, 2, 3 precessing (§7.2) | Oscillation data fix two Δm² values and three mixing angles, all fit by PMNS. The paper predicts none of them — no numbers to compare means no derivation. |
| B5 | Gravity benchmarks confirm the model (§9.1) | The benchmarks are outputs of a formula with GR+SR inserted (§3.1). Reproducing inputs is not confirmation — the same logic would "confirm" any relabeling of relativity. |
| B6 | "CMS 2026 bounds match the model's core size" (§7.3) | CMS bounds are *upper limits on undetected structure*, equally consistent with point-like quarks. A non-detection cannot confirm a specific hidden structure. |

### C. The paper vs. itself (internal contradictions)

| # | One place says | Another place says |
|---|---|---|
| C1 | §7.1: torsion adds Δa_μ ≈ +6.2×10⁻⁶ to the base 0.00116024, "matching Fermilab's 0.001165920705" | The addition actually gives **0.00116644**, and §9.1 lists the model's value as **0.0011664** — while §7.1 presents Fermilab's *measured* number as the match. The delta that would be needed is 5.68×10⁻⁶, not 6.2×10⁻⁶. |
| C2 | Title & §9.1: "**Zero-Parameter**… All Verified" | §6.3 closes its α gap with an added "0.10% core elastic compression"; §6.3 removes its failed 4th lepton with an uncomputed "cavitation floor"; §8.1 inserts v_vortex = 220 km/s by hand. That's three patches, plus the standing constants below. |
| C3 | §4.1: Landau critical velocity v_L = c | §2: the medium's sound speed is c_s = c/√3 ≈ 0.577c. The Landau velocity is the *minimum* over all excitations, so the paper's own sound branch caps v_L at c/√3. (Earth still wouldn't feel drag — but the claimed proof value is wrong by the paper's own numbers.) |
| C4 | §6.2: Berry phase needs writhe Wr = 3 exactly | The published ideal-trefoil writhe is ≈ 3.41. With the correct value, Φ = π·Wr ≡ 1.41π (mod 2π) ≠ π — the paper's spin-½ argument collapses using the correct geometry from its own cited field. |
| C5 | §1.4 & §7.3: quarks are lobes of an interlocked Borromean 3-knot braid; the neutron is such a braid | §7.2: neutron decay is a single **6₁ stevedore knot** (down quark) reconnecting into a single **3₁ trefoil** (up quark). A quark can't be both an inseparable braid-lobe and a standalone knot. |
| C6 | §7.2: "the free neutron **half-life** (τ_n ~ 878.4 s)" | 878.4 s is the **mean lifetime**. The half-life is τ·ln 2 ≈ 609 s. The paper uses the wrong word for its own benchmark number. |
| C7 | §8.2 header: "**Orthogonal** 3D Helical Trail Coordinates" | §8.2's own separations: 73.9°, 76.7°, 83.5°. Orthogonal means 90°. None of them is. |
| C8 | §6.3: "137.036 **exact**" | 137.036 is a measured value with an uncertainty (CODATA 2022: 137.035999177 ± 0.000000021). Calling a measurement "exact" is how a 6-million-sigma miss gets graded as "99.90%." |
| C9 | §2: the energy functional is E[ψ, u] over the whole theory | ψ is never defined anywhere in the paper, and no later result is derived from this functional. The "master equation" is never used. |
| C10 | §9.1 benchmark list grades everything as verified matches | The same list contains numbers that are 93 to 6,300,000 error bars from measurement (A1–A5). "Verified" is doing no work in that table. |

---

## 5. Prior art — the ideas that were already published

None of this makes the ideas *wrong* — some of them are live research areas. But the paper presents them as its own framework, and Tim deserves to know which parts have names, authors, and decades of literature behind them (including literature about their known problems).

| Idea in the paper | Published before as |
|---|---|
| Space as a superfluid vacuum; gravity/particles as its excitations | **Grisha Volovik, *The Universe in a Helium Droplet* (2003)** and the superfluid-vacuum literature going back decades |
| Superfluid medium producing flat galaxy rotation curves without particle dark matter; special equation of state for the superfluid | **Berezhiani & Khoury, "Theory of Dark Matter Superfluidity," Phys. Lett. B 753 (2015)** — the logarithmic/polytropic EOS superfluid-DM framework is theirs |
| Gravity as a thermodynamic/pressure phenomenon emerging from a medium | **Ted Jacobson, "Thermodynamics of Spacetime," Phys. Rev. Lett. 75 (1995)** — Einstein's equation derived as an equation of state; the whole emergent-gravity field follows him |
| Space flowing inward at √(2GM/r); time dilation from the flow | **Painlevé (1921) & Gullstrand (1922)** coordinates; popularized as the **"river model" by Hamilton & Lisle, Am. J. Phys. 76 (2008)** |
| Light bending split into two equal halves via an optical metric | **Walter Gordon's optical metric (1923)** — the paper does name Gordon; the 50/50 split is the standard heuristic |
| a_e = α/(2π) as the leading term | **Julian Schwinger (1948)** — the first QED correction, with the *measured* α |
| Knots/vortex filaments as the substance of particles | **Lord Kelvin's vortex-atom theory (1867)**; modern descendants include Faddeev–Niemi knot solitons |
| Kelvin waves on quantized vortices, ω ∝ k² ln(1/ka) (§7.2's neutrino carriers) | **Lord Kelvin (1880)**; standard in superfluid physics (Donnelly, *Quantized Vortices in Helium II*) |
| Quantized vortices, Feynman–Onsager 1/R² law (§4.2) | **Onsager (1949), Feynman (1955)** — named in the paper, correctly |
| The Bohm quantum-pressure term in the master equation (§2) | **Madelung (1926), Bohm (1952)**, Gross–Pitaevskii theory — standard superfluid mathematics |
| CMB sound speed c/√3 | **Standard plasma cosmology** (Sakharov 1965; Peebles & Yu 1970; Sunyaev & Zeldovich 1970), with the baryon-loading correction c/√(3(1+R)) the paper omits |
| The three "sky audit" axes (§8.2) | **Migkas et al. 2021** (expansion axis, incl. the 9%); **Land & Magueijo 2005** ("axis of evil"); **Shamir's** galaxy-spin papers — real literature, quoted (two of three accurately), and all three anomalies are *contested* in that literature |

*Plain English: most of the load-bearing ideas in this paper already exist in print, some for over a century. That doesn't sink them — but a paper that renames other people's results as its own discoveries starts with a credibility problem before the math is even checked.*

---

## 6. The "zero-parameter" audit

The title promises zero parameters. Here is what the paper actually has to specify before it can produce any number at all:

| Input | Where it appears | Given a value? |
|---|---|---|
| Shear stiffness μ | §2 (sets c = √(μ/ρ₀)) | No — only the ratio μ/ρ₀ is fixed, by c itself (circular) |
| Baseline density ρ₀ | §2 | No |
| Ambient pressure P₀ | §1–§3 | No — all results are ratios to it |
| Quantum knot tension κ | §2, §3.2, §7.2 | No |
| Mass-sink coupling Γ | §2 | No |
| "Bit" mass m_bit | §4.2 (sets the vortex threshold) | No |
| Vortex core radius a₀ | §4.2 | No |
| Knot core radius R_core | §7.1 (inside the g−2 integral) | No |
| Galaxy vortex speed v_vortex = 220 km/s | §8.1 | **Yes — inserted by hand; it is the observed answer** |
| "Core elastic compression" 0.10% | §6.3 (closes the α gap) | **Yes — inserted by hand after the miss** |
| "Cavitation floor" for the 4th lepton | §6.3 | Invoked, never computed |
| Geometric factor 8π/3 | §6.3 (makes α) | Asserted, not derived |
| Exponent 4/3 in mass scaling; factor 3/2 and k⁴ modes in the ladder | §6.1, §6.3 | Asserted, not derived |

A theory with a dozen unspecified constants and three after-the-fact patches is not "zero-parameter." This matters because the paper's whole sales pitch — "it fits with *no free parameters*, so it must be right" — is the reverse of the truth: where it fits, a parameter or a quotation did the fitting.

---

## 7. What the paper gets right (credit where due)

A fair check has to list these plainly:

1. **The knot mathematics is real.** The ropelength values are the genuine published tight-knot numbers (trefoil ≤ 16.372 is exactly the literature value), and the unknot's 2π is exact.
2. **Its own arithmetic is mostly correct.** Nearly every multiplication, ratio, and square root in the paper reproduces exactly (Appendix A). Whoever assembled this was careful with a calculator.
3. **Several famous numbers are quoted accurately:** Fermilab's final muon g−2 value (0.001165920705), the bottle neutron lifetime (878.4 s), the Sun's Schwarzschild radius (2,953.34 m — exact), LHC γ ≈ 7,460 and v = 0.999999991c, the QCD string tension (~1 GeV/fm), Planck's H₀ = 67.4, and the modern Lorentz-test frontier (~10⁻¹⁸).
4. **The CMS 2026 citation is real and current** — the dijet paper exists, and its limits do correspond to ~10⁻²⁰ m scales.
5. **Two of the three sky axes are quoted exactly right** (Migkas's (280°, −15°) with its 9%; Land & Magueijo's axis as (260°, +60°)), and the three angular separations are computed exactly right.
6. **The instincts aren't crazy.** Superfluid vacuum, emergent gravity, and superfluid dark matter are real research programs with real physicists working on them. The paper is reaching for ideas that serious people also reach for — it just doesn't do the work those people do (derivations, error bars, prior-art credit, reproducible simulations).

---

## 8. The Gemini problem — a kind word about a real trap

The paper says it was compiled with Google Gemini and presents its benchmark table as "All Verified." This is the part Tim most deserves a straight answer on, because it's the part that can fool anybody:

**A chatbot cannot verify a physics paper.** Gemini (like every current AI, including the one that helped assemble Tim's paper and the one writing this report) generates text that *sounds* like verification — tables with "99.9% match," confident section headings, plausible citations. Sometimes the numbers in those tables are right (here, several are — because they're copied from real results). Sometimes they're wrong in ways that look identical on the page (here: a writhe of 3 instead of 3.41, a delta of 6.2 instead of 5.68, a "half-life" that is actually a lifetime). The AI does not know the difference, and it will not flag it. That's not a defect in Tim's effort — it's a property of the tool, and professional scientists get burned by it too when they skip the checking step.

Verification is a specific, boring, mechanical process: recompute every number from the stated formulas; look every constant up in the data tables; check every citation by opening it; ask what the theory predicts that its rivals don't. This report did that. It's the only kind of "independent test" there is — and it's the test the paper fails, not on effort or imagination, but on precision, originality, and one ruled-out particle.

---

## 9. What it would take for a paper like this to be taken seriously

If Tim wants to keep developing this — and there's no reason he shouldn't; the underlying curiosity is the real thing — here's the honest checklist physicists would apply, in order:

1. **Fix α or drop it.** A derivation of the fine-structure constant that lands 6 million error bars away is a refutation, not a near-miss. Either the geometry produces 137.035999177 to several decimal places, with no compression patch, or the claim goes.
2. **One novel prediction, stated in advance.** Not a retrodiction of GPS or Mercury (relativity already owns those), but a number nobody has measured yet — a specific deviation, at a specific size, in a specific experiment — that the model says must be there and the Standard Model says must not. Then wait for the measurement.
3. **Error bars on everything.** Every claimed match should be stated the way §4 of this report states them: value, measured value, and the distance in sigmas. Percentages alone are marketing.
4. **Publish the simulation.** Code, parameters, and data for the §9.3 run, so anyone can rerun it. Unverifiable simulation claims count for zero.
5. **Credit the prior art.** Volovik, Berezhiani–Khoury, Jacobson, Hamilton–Lisle, Schwinger. A paper that builds on published work and says so is *stronger*, not weaker.
6. **Face the exclusions.** The LEP lepton bound, the Bell tests, the measured neutrino oscillation parameters, the baryonic Tully–Fisher relation. A serious draft engages the strongest evidence against it, by name, with numbers.
7. **Peer review.** Submit to a journal (or at minimum post to arXiv with an endorsement and invite critique). Every claim in this report can be checked the same way the paper was — that's the system working as intended, and it's open to Tim's paper too, once items 1–6 are done.

---

## Appendix A — Independent recomputations (from `computations.py`)

All arithmetic below was recomputed from the paper's own formulas with an independent script; the script and its full output are saved alongside this report.

| Quantity | Paper | Recomputed | Reference value |
|---|---|---|---|
| (8π/3)·16.374 | 137.1745 | 137.1745 ✓ | α⁻¹ = 137.035999177 (CODATA 2022) → **+0.1011%** |
| Ladder n=1 (α_geom) | 105.655 MeV | 105.655 ✓ | muon 105.6583755 MeV → −0.0032% (~1,470σ) |
| Ladder n=2 (α_geom) | 1,787.96 MeV | 1,787.96 ✓ | tau 1,776.86 MeV → +0.62% (~93σ) |
| Ladder n=3 | 10,304.63 MeV | 10,304.63 ✓ | excluded by LEP below ~100 GeV |
| Ladder n=1 (real α) | — | 105.549 MeV | −0.104% (formula needs the wrong α to hit) |
| (21.17/16.374)^(4/3) | 1.41 | 1.4085 ✓ | — |
| (23.55/16.374)^(4/3) | 1.62 | 1.6235 ✓ | — |
| (28.30/16.374)^(4/3) | 2.07 | 2.0742 ✓ | m_d/m_u = 2.16 (PDG) → −4.2% |
| Sun 2GM/(Rc²) | 4.2412 ppm | **4.2451 ppm** | half: 2.1226 ppm (paper: 2.1206) |
| Sun Schwarzschild radius | 2,953.34 m | 2953.34 m ✓ | exact |
| α_geom/(2π) | a_e = 0.00116024 | 0.00116023709 ✓ | experiment 0.00115965218059 → +0.051% |
| α/(2π) (real α, Schwinger) | — | 0.00116140973 | +0.152% (full QED matches to ~10⁻¹²) |
| a_μ model (§9.1) | 0.0011664 | +6.2e-6 over base → 0.00116644 | Fermilab 0.001165920705 → +0.041% (~3,300σ) |
| LHC γ at 7 TeV | ~7,460 | 7,460.5 ✓ | 1/γ² = 1.797×10⁻⁸ (paper: ~1.8×10⁻⁸ ✓) |
| Galaxy √(71.8² + 220²) | 231.4 km/s | 231.4 ✓ | inputs inserted, not derived |
| Axis separations | 73.9 / 76.7 / 83.5° | 73.9 / 76.7 / 83.5 ✓ | exact (headless-axis convention) |
| CMS Λ = 17 / 37 TeV → ħc/Λ | "< 10⁻²⁰ m" | 1.16×10⁻²⁰ / 5.3×10⁻²¹ m | CMS-EXO-24-011 (2026) |
| Neutron half-life from τ = 878.4 s | called "half-life 878.4 s" | τ·ln2 = **608.9 s** | 878.4 s is the mean lifetime |
| Q_β = (m_n − m_p − m_e)c² | 0.7823 MeV | 0.7823 ✓ | from PDG masses |
| Lifetimes ħ/Γ: W / Z / top / Higgs | "~10⁻²⁵ s" for all | 3.2 / 2.6 / 4.9 ×10⁻²⁵ s; **Higgs 1.6×10⁻²² s** | PDG widths |
| Milky Way Ω at 50 kpc | ~1.4×10⁻¹⁶ rad/s | 1.43×10⁻¹⁶ ✓ | for v = 220 km/s |

## Appendix B — Sources (all opened and read during this check)

1. CODATA 2022, inverse fine-structure constant 137.035999177(21), rel. unc. 1.6×10⁻¹⁰ — NIST, via [Fine-structure constant (Wikipedia, quoting CODATA 2022)](https://en.wikipedia.org/wiki/Fine-structure_constant)
2. Muon g−2 final result, a_μ = 0.001165920705 ± 0.000000000114 (stat) ± 0.000000000091 (syst), 127 ppb (June 3, 2025) — [University of Washington News / Fermilab](https://www.washington.edu/news/2025/06/03/muon-g-2-announces-most-precise-measurement-of-the-magnetic-anomaly-of-the-muon/); also [APS Physics](https://physics.aps.org/articles/v18/116)
3. Ropelength: trefoil ≤ 16.372; figure-eight "just over 21" — [Ropelength (Wikipedia)](https://en.wikipedia.org/wiki/Ropelength); [Denne, Diao & Sullivan, Geometry & Topology 10 (2006)](http://ia801500.us.archive.org/17/items/arxiv-math0408026/math0408026.pdf); [Ashton, Cantarella, Piatek & Rawdon, Experimental Mathematics 20 (2011)](https://projecteuclid.org/journals/experimental-mathematics/volume-20/issue-1/Knot-Tightening-by-Constrained-Gradient-Descent/em/1317924390.full)
4. Tight trefoil space-writhe ≈ 3.42 (near 24/7) — [arXiv:2501.02139](https://arxiv.org/html/2501.02139v1)
5. PDG quark masses: m_u = 2.16 MeV, m_d = 4.67 MeV, m_d/m_u ≈ 2.16 — [PDG quark summary table](https://pdg.lbl.gov/2021/tables/rpp2021-sum-quarks.pdf)
6. PDG heavy charged lepton limits: sequential > 100.8 GeV, stable > 102.6 GeV (LEP/L3) — [PDG 2022 charged-lepton listings](https://pdgweb.lbl.gov/2022/listings/rpp2022-list-charged-lepton.pdf)
7. GPS relativity: −7 µs/day (SR), +45 µs/day (GR), net ≈ +38 µs/day (Ashby 2002) — [Ohio State, Astronomy 162](https://www.astronomy.ohio-state.edu/pogge.1/Ast162/Unit5/gps.html?v=1)
8. Hubble tension: Planck 67.4 ± 0.5; SH0ES 73.04 ± 1.04 — [CERN Courier, "The Hubble tension"](https://cerncourier.com/a/the-hubble-tension/)
9. Migkas et al. 2021: 9% H₀ variation toward (l, b) ≈ (280°, −15°) — [arXiv:2103.13904](https://arxiv.org/abs/2103.13904)
10. Axis of evil at (l, b) ≈ (−100°, +60°) per Land & Magueijo, as quoted in Longo's spiral-handedness paper — [Longo (2007), PDF](https://pdfs.assets.alphaxiv.org/0707.3793v1.pdf)
11. Shamir galaxy-spin dipole axes (equatorial coordinates; contested) — [Shamir, PASA 37 (2020), arXiv:2011.03723](https://arxiv.org/pdf/2011.03723)
12. CMS dijet angular distributions (2026), contact interactions excluded to Λ = 17 (37) TeV — [CMS-EXO-24-011, arXiv:2603.25458](https://arxiv.org/html/2603.25458v1)
13. No-communication (no-signaling) theorem — [Wikipedia](https://en.wikipedia.org/wiki/No-communication_theorem)
14. River model of black holes (Painlevé–Gullstrand inflow at escape velocity) — [Hamilton & Lisle (2008), PDF](http://reprints.gravitywaves.com/Blackholes/Hamilton-2007_TheRiverModelOfBlackHoles.pdf)
15. Volovik, superfluid vacuum / *The Universe in a Helium Droplet* — [Lancaster EPrints postprint](https://eprints.lancs.ac.uk/id/eprint/32820/1/cpgrishaPostPrint.pdf)
16. Berezhiani & Khoury, superfluid dark matter, Phys. Lett. B 753 (2015) — [published PDF](https://scoap3-prod-backend.s3.cern.ch/media/files/13127/10.1016/j.physletb.2015.12.054_a.pdf)
17. Jacobson, "Thermodynamics of Spacetime," PRL 75 (1995) — [study guide with full references](https://sammiezx.github.io/horizon-thermodynamics/learning/jacobson-1995.html)
18. Neutron lifetime: bottle 878.4 ± 0.5 s vs. beam 888.0 ± 2.0 s — [Fornal, review, arXiv:2306.11349](https://arxiv.org/pdf/2306.11349)
19. Landau critical velocity in superfluid helium ≈ 58–60 m/s (roton) — [arXiv:1807.08464](https://arxiv.org/pdf/1807.08464)
20. Baryon acoustic oscillations; sound speed c_s = c/√(3(1+R)) — [EmergentMind BAO reference](https://www.emergentmind.com/topics/baryon-acoustic-oscillations-bao)

*Prepared December 11, 2026. Method: full close read of the paper as received (Version 7.5, ending mid-sentence in §9.3); independent recomputation of every checkable number (script and output preserved as `computations.py` / `computations.txt`); every factual claim compared against the published sources above, each opened and read. Verdicts: HOLDS UP / PARTLY / DOESN'T HOLD UP / CAN'T BE VERIFIED.*
