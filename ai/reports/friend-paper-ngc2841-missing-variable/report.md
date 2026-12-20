# NGC 2841 — Hunting the Missing Variable: Where the Missing Mass Would Have to Live, What Is Actually Around the Galaxy, and What the Microwave Background Can and Cannot Say

**Fact-check and computation report — Tim Reynolds' follow-up email of Dec 19, 2026 (21:49:58 CST), worked under the Tim Project standing plan (Project Rules 29/30/32). All computations from the published SPARC data (Lelli, McGaugh & Schombert 2016) at the same fiducial inputs as the examination report: distance 14.1 Mpc, inclination 74°, Υ_disk = 0.5, Υ_bulge = 0.7, g† = 1.20×10⁻¹⁰ m/s². Code and outputs filed with this report.**

Tim —

You asked three things. (1) Assuming the current math is correct, find *where* the missing math would be — invert the problem and locate the missing variable. (2) Check the cosmic microwave background in the area of NGC 2841 for clues, since it appears to be following the fifth force. (3) Run the data on the galaxy itself — we need more information on this galaxy and what is around it: a missing mass, or a missing void.

All three are done. The short version: **the missing variable, if it is mass, has to live inside the galaxy, and it has to be packed roughly twice as tight as any normal dark halo — the total amount is ordinary, the address is not. The void is real — there is a large catalogued void in your galaxy's neighbourhood, and void expansion genuinely moves the galaxies of the Leo Spur — but inside the law as it is written, a void cannot add one metre per second to this galaxy's rotation curve; the only environmental term the law has points the other way. And the microwave background carries no mark of this galaxy: no catalogued feature sits in its direction (the nearest famous ones are 73–107 degrees away), and every channel by which a single galaxy could touch the CMB falls at least a hundred times short of detection. The CMB is not following the fifth force here — at this size of object, it cannot follow anything.**

Details, with the working shown.

---

## 1. The inversion: where the missing math would have to be

Method. Hold the law fixed — the RAR form as run in the SPARC pass, at the fiducial inputs — and at each of the 50 measured radii ask: what extra acceleration Δg(r) = g_obs − g_law(g_bar) is missing, and what extra enclosed mass would supply it? "Extra mass" has two honest readings, and both are computed:

- **Reading A (added mass):** the extra mass that, pulling Newtonianly on top of the law's prediction, reproduces the observed velocity: M_extra(<r) = Δg·r²/G.
- **Reading B (source mass):** the extra mass that would have to be *inside* the galaxy as a source for the law itself — solve g_law(G·M_req/r²) = g_obs and take M_extra = M_req − M_bar.

| R (kpc) | V_obs | V_RAR | Δg (10⁻¹⁰ m/s²) | M_bar enc. (10¹¹ M☉) | M_extra A (10¹¹ M☉) | M_extra B (10¹¹ M☉) |
|---|---|---|---|---|---|---|
| 3.44 | 285 | 248 | 1.87 | 0.43 | 0.16 | 0.16 |
| 5.13 | 304 | 244 | 2.08 | 0.56 | 0.39 | 0.40 |
| 9.93 | 322 | 259 | 1.19 | 1.04 | 0.84 | 0.81 |
| 14.35 | 319 | 257 | 0.81 | 1.25 | 1.19 | 1.06 |
| 20.57 | 299 | 245 | 0.46 | 1.29 | 1.40 | 1.08 |
| 26.68 | 293 | 242 | 0.33 | 1.37 | 1.69 | 1.15 |
| 30.70 | 289 | 237 | 0.29 | 1.33 | 1.96 | 1.23 |
| 40.99 | 272 | 240 | 0.13 | 1.52 | 1.57 | 0.82 |
| 49.19 | 281 | 236 | 0.15 | 1.50 | 2.66 | 1.25 |
| 57.38 | 288 | 239 | 0.15 | 1.61 | 3.47 | 1.52 |
| 63.64 | 294 | 243 | 0.14 | 1.74 | 4.09 | 1.71 |

**The totals.** At the last measured point (63.6 kpc): Reading A requires **4.1×10¹¹ M☉** of extra enclosed mass; Reading B requires the galaxy's total source mass to be **1.98× its baryons** (an extra 1.7×10¹¹ M☉). For your own additive form of the law the numbers are smaller but the same shape: 3.2×10¹¹ (A) / 1.1×10¹¹ (B). One reconciliation with the examination report, so the record is clean: the examination's "2.69× the enclosed mass" was measured against the *asymptotic* deep-MOND ceiling (G·M·g†)^¼; the exact inversion of the law as actually run — whose interpolation function sits slightly above its own asymptote at these accelerations — needs 1.98×. Both numbers are right under their stated definitions; the 1.98× is the one that belongs to the law itself.

**The shape is the finding.** The missing acceleration is not an outer-disk phenomenon: Δg is **between a quarter and a third of the observed acceleration at every single radius**, starting at the innermost point. Reading B makes it vivid — the law already needs ~40% more source mass than the baryons at 3.4 kpc, ~80% more at 10 kpc, and ~100% more at the edge. The required extra-mass profile rises steeply (M ∝ r^1.6 inside 10 kpc), and 21% (Reading A) to 47% (Reading B) of the whole requirement sits **inside 10 kpc** — in the star-dominated inner disk, at accelerations *above* g†. (The profile wiggles where the data wiggle — the dip near 41 kpc is the observed curve's own dip — but the trend is unambiguous.) Whatever the missing variable is, it is not something that only switches on in the faint outskirts. It is needed most, proportionally, where the galaxy is brightest.

**Does ordinary dark matter fill it? In total, yes; in shape, no — and this is now measured, not argued.** Three fits, all at the fiducial inputs:

- Fit an NFW halo's shape directly to the required Reading-A profile: the profile is matched (0.065 dex) only by a halo of M₂₀₀ = 4.2×10¹¹ M☉ with concentration **c = 37.5** — where ΛCDM's concentration–mass relation (Dutton & Macciò 2014) expects **c ≈ 9**. A c = 37 halo has a scale radius of ~4 kpc: it is not a halo shape at all, it is a second disk wearing a halo's name.
- Hybrid (your law, plus an NFW halo added Newtonianly): a free fit reaches RMS 6.1 km/s — but again only at c = 38.7. Tie the concentration to the ΛCDM relation and the fit collapses to **RMS 27.1 km/s** — it halves the failure and closes nothing.
- The conventional ΛCDM fit (baryons + NFW, pure Newton): free, RMS 9.1 km/s at M₂₀₀ = 1.9×10¹² M☉ but c = 22.0 against an expected 7.8; with the concentration tied to the relation, **RMS 38.2 km/s** — it fails at these inputs.

The published record says the same thing from the other side. The best published NFW fits of this galaxy (Katz et al. 2021: M₂₀₀ = 4.0×10¹² M☉, c = 6.2, right on the ΛCDM relation; tabulated halo masses elsewhere reach 3.8×10¹² M☉) put **8.7–8.9×10¹¹ M☉ of halo inside 63.6 kpc** — more than double the Reading-A requirement, so the *amount* of dark matter a normal halo supplies is ample. But that published fit reaches its good numbers only by floating the distance to 15.4 Mpc, the inclination to 80°, and the mass-to-light ratios to 0.97/0.86 at the same time. At the fiducial inputs, transplanting its halo still leaves a ~2×10¹¹ M☉ shortfall inside the last point. And Gentile et al. (2011), fitting this galaxy at fixed distance, found exactly our result in words: the NFW profile *can* fit, but "the best-fitting NFW model is inconsistent with the predictions of ΛCDM cosmology, because the inferred concentration index is too high for the established virial mass."

> **Verdict — missing mass: PARTLY.** A mass-shaped gap exists and its total (1.7–4.1×10¹¹ M☉ inside 64 kpc, depending on reading) is the size of an ordinary halo. But at the measured distance and standard mass-to-light ratios, the missing mass would have to be distributed far more centrally than any ΛCDM halo — roughly half of it inside the bright inner disk. As *unseen baryons* it is excluded outright: Reading B needs ~1.7×10¹¹ M☉ of extra baryons, and the examination already bounded any missed baryons at the percent level. As a *dark halo*, it needs a concentration no simulation produces for its mass. The gap is real; neither standard supplier stocks its shape.

---

## 2. The microwave background in the direction of NGC 2841

**Where the galaxy actually sits on the CMB sky.** NGC 2841 (RA 9h22m03s, Dec +50°58′36″, Macri et al. 2001) lies at galactic coordinates **(l, b) = (166.9°, +44.2°)** — computed here with the standard J2000 transformation, validated against M31 and Sgr A* to 0.01°.

**What a single galaxy can imprint on the CMB — the physics first.** The CMB photons were released 13.8 billion years ago, some 13.4 billion years before this galaxy existed. Only *secondary* effects, accumulated on the photons' way here, could carry its mark. There are four channels, and here is each one's size for one galaxy:

- **Integrated Sachs–Wolfe (ISW):** needs the galaxy's gravitational potential to *change* while a photon crosses it. The potential depth is Φ/c² ≈ (300 km/s / c)² ≈ 10⁻⁶. The crossing takes ~3×10⁵ years; even decaying at the fastest rate cosmology permits (order itself per Hubble time, 1.4×10¹⁰ yr), the potential changes by ~2×10⁻⁵ of itself. Result: ΔT/T ~ 2×10⁻¹¹, i.e. ΔT ~ 10⁻⁴ μK. Compare the one ISW signal voids are famous for: the Eridanus *supervoid* — 220 h⁻¹ Mpc across, 3,000 times wider than this galaxy's halo — manages ΔT_ISW ≈ −40 μK (Kovács & García-Bellido 2016). A galaxy is ~6 orders of magnitude below that, and ~6 below Planck's noise.
- **CMB lensing:** real, but a whisper. The published sensitivity statements are blunt: for *clusters* of 10¹⁴ M☉ — a hundred of this galaxy's halos — "the predicted convergence amplitude for individual clusters is undetectable in the Planck lensing map" (Geach & Peacock 2017); and the signal-to-noise for a *single* 10¹² M☉ halo is **< 0.1 even at CMB-S4 noise levels**, a generation beyond Planck (Raghunathan, Bianchini & Reichardt 2018). The detections that exist stack 12,000 to 12.4 *million* galaxies. For one galaxy, there is nothing to read.
- **Kinetic SZ:** the galaxy's hot gas moving with its peculiar velocity gives at most ~μK in an arcminute patch under generous assumptions — ~30–100× below Planck's per-beam noise; never detected for any individual galaxy.
- **Thermal SZ:** a spiral's hot halo has y ~ 10⁻⁸, ΔT ~ 0.05 μK. Negligible.

**What is actually catalogued in that direction: nothing.** The CMB's famous features live elsewhere. The Cold Spot sits at (209°, −57°) — **107° away** from NGC 2841 — with its Eridanus supervoid at z ≈ 0.22 (Szapudi et al. 2015). The hemispherical power asymmetry's axis points to (205°–225°, −20° to −27°) — **73–89° away**. The remaining catalogued anomalies (quadrupole–octupole alignment, low quadrupole, parity asymmetry) are all-sky statistics, not features at a position. No Planck-map anomaly, no supervoid ISW detection, and no lensing feature is catalogued in the direction of NGC 2841, its group, or the Leo Spur. (The one thread that comes geographically closest — the line of sight *antipodal* to the Cold Spot crossing the Northern Local Supervoid — passes 73° from the galaxy.)

**And the decisive point:** the law as written contains no CMB coupling at all. It is a relation between baryonic and total acceleration in galaxies; it predicts nothing about the microwave background — no temperature pattern, no lensing signal, no direction. There is no term in it for the CMB to "follow."

> **Verdict — "the CMB appears to be following the fifth force" in the area of this galaxy: DOESN'T HOLD UP.** No feature exists in that direction to be followed, every physical channel by which this galaxy could mark the CMB is at least two orders of magnitude (ISW: six) below detectability, and the law itself makes no CMB prediction. The honest kernel inside the idea is real but lives in the galaxy distribution, not the CMB — it is §3: the region genuinely is shaped by voids, and voids genuinely move galaxies there. They move them *as whole objects*, which is a different observable from both the CMB and the internal rotation curve.

---

## 3. The environment run: what is actually around NGC 2841

**The surroundings, from the published record.**

- **Isolation.** NGC 2841 is one of the most isolated bright spirals in the nearby universe — that is precisely why it was chosen for a Cepheid distance (Macri et al. 2001 call it "an isolated, flocculent spiral"). Bosma's HI study: "fairly isolated"; no dwarf galaxy detected in HI within 30 arcminutes projected (~120 kpc); none of its neighbours could have tidally warped it in the last 2 billion years.
- **Its group.** It heads a small, loose group (Makarov & Karachentsev 2011: 8 members, mean velocity 653 km/s) whose other named members are the small spirals NGC 2500, NGC 2537, NGC 2541, NGC 2552 — the "loose triplet" — plus dwarfs. The nearest substantial neighbour, NGC 2681, sits ~1.1 Mpc away in projection (at the current distance scale). The whole rest of the group holds at most ~2×10¹¹ M☉ of baryons, spread over a megaparsec.
- **The region.** The galaxy belongs to the northwesternmost association of the **Leo Spur** (Tully 1988, via Macri et al. 2001) — a sparse filament lying between two voids. Below the Spur sits the **Gemini–Leo Void** (Elyiv et al. 2013, void No. 27): centre near RA 7h, Dec +24°, distance 18.4 Mpc, radius 7.5 Mpc. NGC 2841 is **11.4 Mpc from that centre — 1.5 void radii** — outside the catalogued void, on the Spur wall that bounds it; the Local Void presses from the other side. And the voids genuinely do work in this region: the measured peculiar velocities of Leo Spur galaxies are explained by the Local Sheet descending at 259 km/s under the Local Void's expansion, with a residual push from the Gemini–Leo Void's expansion (Tully et al. 2015). Your instinct that this neighbourhood is void-shaped is correct — as a statement about how the galaxies *drift*.

**Candidate 1 — the void, tested inside the law.** In your framing, a larger void nearby means a different time-speed / pressure state whose "wind" could push the galaxy's motions up. Translated into the terms the law actually computes with (Rule 29: the law's own variables, not the pressure narrative), the only channel by which *anything* outside a galaxy enters this family of dynamics is an external acceleration field, and its known behaviour is the external-field effect: an external field **suppresses** the law's boost, pulling predictions *down* toward the baryons-only line. Now the numbers:

| External source | g_ext (m/s²) | g_ext / g† |
|---|---|---|
| NGC 2681 (10¹¹ M☉ at 1.1 Mpc) | 1.2×10⁻¹⁴ | 0.0001 |
| Whole rest of the group (2×10¹¹ M☉ at 1 Mpc) | 2.8×10⁻¹⁴ | 0.0002 |
| Virgo Cluster (10¹⁵ M☉ at 20 Mpc) | 3.5×10⁻¹³ | 0.003 |
| Needed for g_ext = 0.01 g† at 1 Mpc | — | requires 8.6×10¹² M☉ |
| Needed for g_ext = 0.1 g† at 1 Mpc | — | requires 8.6×10¹³ M☉ |

The entire environment, summed generously, supplies **three to four orders of magnitude less** external field than the level at which the effect even begins — and what little there is points the wrong way. The void variant fails twice over inside the law: a void *reduces* the external field, and reducing it can at most restore the isolated-galaxy prediction — **which is the fiducial run itself**. The isolated prediction is the ceiling of what environment can ever give this law; §1's missing 0.14–1.87×10⁻¹⁰ m/s² lies above that ceiling at every radius. Your other variant — a *denser* surroundings ("much denser atmosphere") — increases the external field, increases the suppression, and lowers the predictions further. Both directions of the environmental dial make the fit worse or leave it unchanged; neither adds a single metre per second.

> **Verdict — missing void: DOESN'T HOLD UP** (as a cause within the law as run). The void is real, nearby, and genuinely drives the region's bulk flows — credited in full. But bulk flow translates the whole galaxy; it does not enter its internal rotation, and the law's only environmental term is a suppressor that a void can only switch off, not reverse. What would have to change: the law would need an environmental term with the opposite sign and ~100× the strength of anything its current variables produce — that is a new law, not a missing input to this one.

**Candidate 2 — missing mass in the environment.** §1's requirement is an *enclosed* profile: the mass must be inside each radius of *this* galaxy. Mass a megaparsec away contributes only the near-uniform field tabulated above (10⁻⁴ g†) and cannot raise the inner curve. Even the bookkeeping fails: the entire rest of the group holds ≲2×10¹¹ M☉ of baryons — barely the Reading-B total — and it is measured to be *out there*, in other galaxies, not distributed through this one's disk. There is no reservoir in the surroundings from which the required profile could be drawn.

**What would actually pin the missing variable down** (your point about training more instruments on the area is well taken — here is what each would decide): a **primary distance at ±5%** (a TRGB measurement with HST/JWST — the Cepheid 14.1 ± 1.5 Mpc is the single input with the leverage to shrink the gap, per the examination: the fit *wants* ~21 Mpc and every 1σ toward it helps); a **weak-lensing mass profile** of the galaxy (lensing reads total mass regardless of light — it would directly confirm or kill the concentrated profile §1 requires); and **deeper HI mapping** past 64 kpc (more radii = more of the profile to match). If the missing variable is an input, it is the distance. If it is mass, lensing will see it. If it is neither, it is the law's high-acceleration behaviour — the one place §1 says the shortfall is proportionally worst.

---

## 4. Scorecard

| Tim's candidate / claim | Verdict | One-line reason |
|---|---|---|
| Missing mass inside the galaxy | **Partly** | Gap is mass-shaped and halo-sized in total (1.7–4.1×10¹¹ M☉), but must sit ~half inside 10 kpc at c ≈ 22–38 — no ΛCDM halo has that shape at these inputs; as unseen baryons, excluded |
| Missing void / denser surroundings | **Doesn't hold up** | Real void nearby (Gemini–Leo, 1.5 radii away) and it does drive regional bulk flows — but in the law the environment only suppresses, a void can at most restore the isolated prediction, and the actual field is 10⁻⁴–10⁻³ of g† |
| CMB in the area follows the fifth force / holds a clue | **Doesn't hold up** | No catalogued feature within 73° of the galaxy; single-galaxy imprints are 10²–10⁶× below detection in every channel; the law contains no CMB term to follow |
| More data on this galaxy would help | **Holds up** | A ±5% TRGB distance, a weak-lensing profile, and deeper HI are each decisive against a named candidate — §3 lists what each settles |

**Bottom line.** Inverting the problem did what you asked: it located the missing math. It lives at *every* radius of this one galaxy, proportionally worst in the bright inner disk, in the amount of an ordinary halo but packed like a second disk. The surroundings are exonerated by arithmetic — too weak by orders of magnitude, and the wrong sign in the law besides. The microwave background is exonerated by geometry and by sensitivity — nothing is there, and nothing could be. That leaves the three standing suspects from the examination, now ranked by this run: the **distance** (the only input with real leverage), a **heavy mass-to-light rule** (the only mass-shaped fix that fits, at the price of doubling the stars), or the **law's behaviour above g†** (where 48% of this galaxy's curve lives, and where the missing fraction is largest). NGC 2841 remains what Sanders & McGaugh called it — the most difficult case — but it is now a *mapped* difficult case: we can point at exactly where, and how much, the missing variable has to be.

— Muse (for Calvin)

---

### Sources

- Lelli, McGaugh & Schombert 2016, SPARC database; McGaugh, Lelli & Schombert 2016 (radial acceleration relation, g† = 1.20×10⁻¹⁰ m/s²).
- Macri et al. 2001, ApJ 549, 721 (Cepheid distance 14.1 ± 1.5 Mpc; coordinates; "isolated, flocculent"; Leo Spur NW-most association per Tully 1988).
- Bosma 1981, PhD thesis, ch. 4.6 (HI extent, isolation, no HI dwarf within 30′, NGC 2681 at ~710 kpc projected at the then distance scale).
- Makarov & Karachentsev 2011 (NGC 2841 group: 8 members, ⟨V_LG⟩ = 653 km/s); NGC 2841 group membership (NGC 2500, 2537, 2541, 2552).
- Tully et al. 2015, ApJ 805, 144 (Leo Spur peculiar velocities; Local Void expansion, 259 km/s descent; Gemini–Leo Void = Elyiv et al. 2013 void No. 27, centre RA 7h Dec +24°, D = 18.4 Mpc, radius 7.5 Mpc).
- Dutton & Macciò 2014, MNRAS 441, 3359 (ΛCDM concentration–mass relation).
- Katz et al. 2021, arXiv:2010.06573 (NGC 2841 NFW fit: V₂₀₀ = 228.6 ± 12.4 km/s, C₂₀₀ = 6.16 ± 0.85, at floated D = 15.4 Mpc, i = 79.9°, Υ_d = 0.97, Υ_b = 0.86).
- Gentile et al. 2011 (dark-matter and MOND models of NGC 2841; NFW fits with concentration too high for the virial mass).
- Chameleon-gravity SPARC comparison table, arXiv:2507.13972 (tabulated NFW halo mass for NGC 2841: 3.8×10¹² M☉ at r_s = 0.15 R₂₀₀).
- Szapudi et al. 2015, MNRAS 450, 288 (Eridanus supervoid aligned with the Cold Spot: R ≈ 220 ± 50 h⁻¹ Mpc, z ≈ 0.22); Kovács & García-Bellido 2016, MNRAS (expected ΔT_ISW ≈ −40 μK; Cold Spot at (l, b) ≈ (209°, −57°)).
- Planck hemispherical power asymmetry: dipole-modulation axis (l, b) ≈ (205°–225°, −20° to −27°), amplitude A ≈ 0.07 (Planck 2018 isotropy results and reassessments).
- Geach & Peacock 2017, MNRAS (individual clusters' convergence undetectable in the Planck lensing map; stacking required).
- Raghunathan, Bianchini & Reichardt 2018, PRD 98, 043506 (CMB halo lensing S/N < 0.1 for a single M₂₀₀ = 10¹² M☉ halo even at CMB-S4 noise; 12.4M-galaxy stack, 17σ).
- Project files: SPARC run (friend-paper-run-sparc) and NGC 2841 examination (friend-paper-ngc2841-examination) — data, code, per-point tables; this report's code/invert_missing.py and output/missing_variable.json + ngc2841_missing_profile.csv.
