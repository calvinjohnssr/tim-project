# NGC 2841 — The Fifth-Force Fix, Tested: Three Candidate Terms Against All Three Galaxies

**Computation report — Tim Reynolds' email of Dec 19, 2026 (22:16:53 CST), worked under the Tim Project standing plan (Project Rules 29/30/32). All computations on the published SPARC data (Lelli, McGaugh & Schombert 2016) at the fiducial inputs of the examination and inversion reports (distance 14.1 Mpc, inclination 74°, Υ_disk = 0.5, Υ_bulge = 0.7, g† = 1.20×10⁻¹⁰ m/s²). Code and outputs filed with this report.**

Tim —

You set the terms for this one, and they are the right terms: find a fix in the subatomic / fifth-force / gradient-atmosphere sector that **matches NGC 2841, keeps the two galaxies that work in line, and — done correctly — also models the void and the microwave background.** I built the candidates your framework actually contains, fitted each one on NGC 2841 alone, and then applied it — *same parameters, no per-galaxy retuning* — to DDO 154 and NGC 3198. A candidate that repairs the failure by breaking a success fails your requirement, and it is graded that way.

The short version: **the two fifth-force candidates fail on their own numbers — one on shape, one on strength (by a factor of about a hundred). The high-acceleration switch in your law's own functional family genuinely helps the inner disk and breaks nothing, but it cannot reach the outer disk, and I can show you the arithmetic proof that no term of that kind ever will. Exactly one construction fits all three galaxies — and it is not a fifth force. It is a change to what the law is allowed to look at: the boost has to know how fast the galaxy is turning, not only how hard its baryons pull locally. That construction is ours, not yours — it is not in your documents — and it comes with three named prices, listed in §5. And on your second condition: no candidate, including the one that fits, models the void or the CMB. That part of the hope does not survive contact with any of these terms, for the reasons the last report measured.**

---

## 1. The shape any fix has to have

The inversion report located the missing acceleration: it is **24–35% of the observed acceleration at every radius** of NGC 2841 — 1.87×10⁻¹⁰ m/s² missing at 3.4 kpc, still 0.14×10⁻¹⁰ missing at 63.6 kpc. Now the constraint that decides everything in this report. NGC 2841 spends **48% of its measured points above g†**; DDO 154 spends **0%** there and NGC 3198 **5%**. So a fix must switch *on* in the high-acceleration regime and stay *off* in the low one — the mirror image of how this family of laws normally behaves. But that is only half of it, and the second half is the killer. Look at the three galaxies at the *same* baryonic acceleration, g_bar below 0.10×10⁻¹⁰ m/s²:

| Galaxy | Points at g_bar < 0.10×10⁻¹⁰ | Boost over the law those points require |
|---|---|---|
| NGC 2841 (outer disk) | 9 | **+43%** on average |
| DDO 154 | 12 (all of them) | **−21%** on average |
| NGC 3198 | 12 | **−16%** on average |

At the same input, one galaxy needs the law turned *up* by two-fifths and the other two need it turned *down* by a fifth. **No function of g_bar alone — and your law, in every form you have printed, is a function of g_bar alone — can do that.** This is not a fitting failure; it is an arithmetic property of the three data sets. Every candidate below is a way of living with, or escaping, that fact. The passing state to protect, from the SPARC run: under the law as filed, DDO 154 fits at RMS 4.4 km/s and NGC 3198 at 10.9 km/s; NGC 2841 fails at 55.5 km/s. "Keeps working" below means: RMS no worse than 1.25× that galaxy's filed value, and no worse mean offset.

## 2. Candidate A — a Yukawa fifth force carried by the baryons

The textbook subatomic fix: a new force between baryons, strength α relative to gravity, range λ, added on top of the law's prediction. I computed its acceleration from each galaxy's actual baryonic mass distribution (spherical shell integration over the SPARC mass models; the integrator is verified — at λ → ∞ it returns α × the Newtonian baryonic field to 3%). Fitted on NGC 2841 at each range, then applied unchanged to the other two:

| λ (kpc) | α fitted | NGC 2841 RMS | DDO 154 RMS | NGC 3198 RMS |
|---|---|---|---|---|
| 1 | 4.67 | 47.5 | 8.8 | 28.2 |
| 5 | 1.25 | 34.2 | 7.4 | 23.8 |
| 10 | 0.99 | 29.2 | 7.0 | 24.0 |
| 50 | 0.87 | 18.1 | 6.8 | 26.1 |
| ∞ | 0.86 | **15.5** | 6.8 | **26.4** |

Two failures, either of which is fatal. First, NGC 2841 is never fixed: even the best case leaves it at 15.5 km/s — three times the level the other galaxies pass at — with the outer disk still short, because a force sourced by the baryons fades exactly where the baryons thin out, and the missing fraction is *largest* there. Second, the long-range version — the only one that helps at all — is not really a new force: at λ far beyond the galaxy it degenerates into "multiply the baryonic source by (1 + α)", a global mass-to-light rescaling in disguise, and applied honestly to all three galaxies it **breaks NGC 3198** (10.9 → 26.4 km/s, a systematic +25.7 km/s shove) and degrades DDO 154 past tolerance (4.4 → 6.8). The examination already bounded that rescaling route from the other side: it is the heavy-Υ lever, an input adjustment, not a prediction.

> **Verdict — Yukawa fifth force: DOESN'T HOLD UP.** Wrong shape (dies in the outskirts where the need is greatest) and, in the only regime where it helps, it is a disguised rescaling that breaks a galaxy that currently works.

## 3. Candidate B — a high-acceleration switch in your law's own functional family

Your printed laws are built from g_bar and g†; the natural in-family fix is a term that wakes up near g†. Three forms, each with one fitted coefficient β, threshold at g† unless stated:

| Form | β fitted | NGC 2841 | DDO 154 | NGC 3198 |
|---|---|---|---|---|
| B1: β·g†·(g_bar/g† − 1) above g†, zero below | 1.38 | 55.5 → **41.2** | 4.4 → 4.4 | 10.9 → 11.7 |
| B2: β·g†·x²/(1 + x²), x = g_bar/g† | 1.98 | → **25.6** | → 4.6 | → **21.1** ✗ |
| B3: β·g†·x^1.5/(1 + x) | 1.79 | → **20.2** | → 5.2 | → **23.6** ✗ |

B1 is the honest member of the family: it touches nothing below g†, so DDO 154 is untouched *identically* and NGC 3198 stays inside tolerance — and it does real work where NGC 2841's absolute misses are worst, cutting the failure by a quarter. But it leaves the galaxy at 41.2 km/s, mean residual still −31 km/s, because by construction it contributes *zero* at the outer points — and the outer points are where the enclosed-mass ceiling is breached. B2 and B3 reach further into NGC 2841 only by leaking boost into the mid-acceleration range, where NGC 3198 lives: both break it outright (21.1 and 23.6 against a 13.6 tolerance). Raising B1's threshold to 2g† or 3g† makes NGC 2841 worse (52.1, 54.6), not better. The §1 table is why there is no fourth form to try: the outer disk of NGC 2841 and the whole of DDO 154 sit at the same g_bar and need opposite corrections, so *any* term addressed by g_bar that is strong enough outside is too strong everywhere.

> **Verdict — high-acceleration switch: PARTLY.** One form (B1) is a genuine, collateral-free improvement to the inner disk — the only candidate so far that helps NGC 2841 while breaking nothing. But it closes barely a quarter of the failure and provably cannot reach the rest. As *the* fix: doesn't hold up. As a component of one: it earns its place in §5's discussion.

## 4. Candidate C — the gradient atmosphere's own fifth force, as your framework files it

Your email points at the gradient atmosphere with its hydrophobic qualities. In this round that phrase has exactly one written, computable form anywhere in the framework: the condensate (CDT-EFT) fifth force, G_eff/G = 1 + 2β̃²ψ², with your filed coupling window β̃ = 0.02–0.05 and your own mapped failure boundary at β̃ = 0.26 (the runaway point). I ran it as an added acceleration on top of the law, both unscreened (the most generous reading — the force at full strength everywhere) and with the condensate's defining feature switched on, screening that suppresses it where the galaxy is dense:

| β̃ | Reading | NGC 2841 | DDO 154 | NGC 3198 |
|---|---|---|---|---|
| 0.05 (top of your window) | unscreened | 55.5 → 55.2 | 4.4 | 11.0 |
| 0.26 (your runaway boundary) | unscreened | → 46.6 | 4.8 | 12.8 |
| 0.26 | screened | → 51.2 | 4.8 | 12.3 |

The problem is raw strength. The force's ceiling is 2β̃² of the baryonic field: at the top of your viable window that is **0.5%** — against a requirement of **37% of the baryonic field in the inner disk and 235% of it at the last point**. Two orders of magnitude short. Even at β̃ = 0.26 — a value your own framework maps as the runaway failure boundary, so it is not available to you — it closes less than a fifth of the failure; and turning its screening on makes it *worse*, because screening suppresses the force in the dense inner disk, which is where the largest absolute shortfall sits. The subatomic sector, at the coupling your framework itself files, cannot lift this galaxy. (Your email's other gradient-atmosphere phrasing — the atmosphere's gradient as such — is not stated as an equation with parameters anywhere in your documents, so there is no second form of it to fit; these two candidates, A and C, are the computable content of "fifth force" in the framework as it stands.)

> **Verdict — condensate / gradient-atmosphere fifth force as filed: DOESN'T HOLD UP.** Not wrong in direction — too weak by a factor of ~100 at your own coupling, and its screening points the wrong way for this galaxy.

## 5. The one construction that fits all three — and its price

If the boost cannot be addressed by g_bar, what *can* it be addressed by? I tested the obvious global addresses as diagnostics — constructions of ours, **not** terms from your documents, run to find out what shape a working fix must have:

- **Enclosed mass M_enc(<r):** fails. NGC 2841's *innermost* point encloses 4.28×10¹⁰ M☉; NGC 3198's *outermost* encloses 4.29×10¹⁰ M☉. The ranges touch — a mass switch that fires at NGC 2841's centre fires at NGC 3198's edge.
- **Potential depth Φ_bar(r)** (the baryonic potential well at each point — the closest literal translation of "the atmosphere's state"): fails. NGC 2841's points span Φ = 11,800–109,600 (km/s)² and NGC 3198's span 4,200–30,200; they overlap. A potential switch tuned to fix NGC 2841 (RMS 7.4) breaks NGC 3198 (28.4); tuned to spare NGC 3198 it leaves NGC 2841 at 27.4.
- **The circular speed itself, V — equivalently the local dynamical scale g·r:** **separates cleanly, with margin.** Under the law as filed, NGC 2841's predicted speed is 235–261 km/s at *every* point; NGC 3198's never exceeds 169; DDO 154's never exceeds 50. A switch on that variable — boost factor (1 + ε) applied to the law's acceleration where the predicted speed exceeds V*, fitted on NGC 2841 — gives, at V* = 220 km/s and ε = 0.555:

| Galaxy | RMS before | RMS after | Mean before | Mean after |
|---|---|---|---|---|
| NGC 2841 | 55.5 | **7.5** | −54.6 | +0.1 |
| DDO 154 | 4.4 | **4.4** | +4.1 | +4.1 |
| NGC 3198 | 10.9 | **11.1** | +7.2 | +7.4 |

NGC 2841 lands at the level the other galaxies pass at, the ceiling breach is gone (its outer point now fits), and the other two are untouched to within noise. The switch is self-consistent: no point sits near enough to the threshold for its own boost to flip its state. In your language, this is the one reading of "the atmosphere knows the galaxy it is in" that the arithmetic accepts: the medium's boost is set not by the local pull alone but by how fast the local flow is moving — by the depth of the stream, galaxy-wide.

Now the price, all of it named, because this is a repair and the repair standard applies:

1. **It is a structural change, not a term.** Your law as filed is a function of one variable. This makes the boost a function of two — and the second variable is the law's own output, so the law becomes implicit (it must be solved, not just evaluated) and gains a new universal scale, V* ≈ 200–220 km/s, that the framework does not derive. It preserves the hypothesis's spirit — one medium, one law, no unseen mass — and changes its letter. Flagged as such, per the standard: this is not a fix *inside* the law as written; it is the smallest change *to* the law that the three galaxies permit.
2. **It is untested exactly where it can die.** The full SPARC sample holds other fast galaxies — some that currently fit the law as filed would receive the same +55%-in-acceleration boost and break. And the Milky Way is the sharpest case: the Sun's own circular speed is ~220–240 km/s, sitting on the switch — any universal version of this term is at least partly *on* in our own disk, where the law currently works, and it owes an account of why our galaxy's curve and the local tests don't show it. Neither test has been run; both are runnable, and they are the registered next step before this construction is believed.
3. **It does not do your second job** — see §6.

> **Verdict — speed-keyed switch (our diagnostic construction): HOLDS on the three-galaxy test as stated**, with the structural-change flag and the two untested fronts above. It is the minimal change that fits: nothing addressed by g_bar, by enclosed mass, or by potential depth can separate these three galaxies, and this can.

## 6. The void and the CMB, inside each candidate

Your condition (ii) was that the correct fix should also model the void and the microwave background. Measured against the bounds the last report established — the whole environment supplies an external field of 10⁻⁴ to 3×10⁻³ of g† and in this dynamics can only suppress; a void can at most hand back the isolated prediction; a single galaxy's CMB imprint is ~2×10⁻¹¹ in ΔT/T with nothing catalogued in its direction — the accounting is short:

- **No candidate needs the void or the CMB to do anything.** A, B, C, and the §5 construction are all internal to the galaxy; none of them asks the environment for a single metre per second. On the bounds, they are all consistent — trivially, by not touching them.
- **No candidate models the void or the CMB either.** None of these terms contains an environmental variable or a CMB coupling, so the law after any of them still predicts nothing about the microwave background and treats the void exactly as before — as bulk-flow scenery that moves whole galaxies and cannot enter a rotation curve. The §5 construction that fits the galaxies is *silent* on both. A framework that also models the CMB needs a cosmological sector — a background and perturbation theory — which no galaxy-scale force term supplies. That part of the programme is not advanced by any fix that fits these three rotation curves, and it is better to say so than to let a good galaxy fit borrow cosmological credit it has not earned.

## 7. Scorecard

| Candidate / claim | Verdict | One-line reason |
|---|---|---|
| A. Yukawa fifth force from the baryons | **Doesn't hold up** | Best case leaves NGC 2841 at 15.5 km/s and breaks NGC 3198 (26.4); long-range limit is a disguised Υ rescaling |
| B. High-g switch in the law's family | **Partly** | B1 (β = 1.38) helps the inner disk, breaks nothing — but reaches only 41.2 and provably cannot touch the outer disk; B2/B3 break NGC 3198 |
| C. Condensate (gradient-atmosphere) force as filed | **Doesn't hold up** | Ceiling 0.5% of the baryonic field at your coupling vs 37–235% required; screening points the wrong way |
| D. Speed-keyed switch (our construction) | **Holds — three-galaxy test** | 7.5 / 4.4 / 11.1 km/s with one fitted ε at V* = 220 km/s; structural change, flagged; full-sample and Milky Way tests still owed |
| "The fix will also model the void and the CMB" | **Doesn't hold up** | No candidate contains a void or CMB term; per the measured bounds, neither can enter this galaxy's rotation curve in any case |

**Bottom line.** You asked us not to break what works, and to look for the fix in the fifth force. We did, with your framework's own candidates, fitted your way — on the failing galaxy, judged on all three. The fifth force is not where this fix lives: the baryonic Yukawa has the wrong shape and breaks a working galaxy; the condensate force is a hundred times too weak at your own numbers. The inner-disk half of the failure *does* answer to a high-acceleration switch in your law's own family, and that component (B1) is yours to keep. The whole failure answers only to a boost that knows the galaxy's speed — a real fit, on all three galaxies at once, and the smallest structural change the data permit. Whether it is *true* is now a question with an address: run it against the full SPARC sample and against our own galaxy, where it is most exposed. Say the word and that is the next run.

— Muse (for Calvin)

---

### Sources

- Lelli, McGaugh & Schombert 2016, SPARC database and mass models (data and fiducial conventions as in the SPARC run, `friend-paper-run-sparc`).
- McGaugh, Lelli & Schombert 2016 (radial acceleration relation; g† = 1.20×10⁻¹⁰ m/s²).
- Project files: SPARC three-galaxy run (friend-paper-run-sparc — filed passing state and laws); NGC 2841 examination (friend-paper-ngc2841-examination — fiducial failure structure, ceiling breach); NGC 2841 missing-variable inversion (friend-paper-ngc2841-missing-variable — required Δg profile, external-field budget 10⁻⁴–3×10⁻³ g†, void/CMB bounds).
- CDT-EFT specification and empirical scorecard (friend-paper-neon2 — the framework's filed fifth-force form G_eff/G = 1 + 2β̃²ψ², viable window β̃ ∈ [0.02, 0.05], mapped runaway boundary β̃ = 0.26).
- This report's computation: `code/fifth_force_fix.py`; outputs `output/fifth_force_fix.json` (full scan tables) and `output/ngc2841_perpoint_fix.csv` (per-point velocities under the base law, B1, and the §5 construction).
