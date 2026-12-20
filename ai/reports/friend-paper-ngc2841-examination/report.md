# Why NGC 2841 Failed — An Examination

**Requested by:** Timothy Reynolds, email of Dec 19, 2026 (21:20:59 CST) — "examine what is different about the Galaxy it failed on… construction and the basic tomic signatures of the mass… distance between other masses where time speed is higher… or if its something else my math or your math or scientific observation might of missed. Q. An examination."
**Basis:** the same published data and the same code as the SPARC three-galaxy test (Lelli, McGaugh & Schombert 2016 SPARC mass models, downloaded Dec 19, 2026; spot-checked row-by-row against an independent mirror copy — exact match). Every number below was recomputed for this examination; the code is filed with this report (`code/examine_ngc2841.py`, outputs in `output/`).
**Method note:** varying the distance rescales the published mass model exactly as the SPARC convention requires — radii scale with D, velocity components with √D, the observed velocities do not move, and the baryonic acceleration g_bar at each measured point is unchanged (both V² and R scale together). Varying the inclination rescales V_obs by sin(74°)/sin(i). Varying Υ rescales the disk and bulge contributions. One lever at a time, then the published combinations.

---

## 1. The failure, exactly as run

Fiducial inputs (SPARC adopted): D = 14.1 Mpc, i = 74°, Υ_disk = 0.5, Υ_bulge = 0.7, g† = 1.20×10⁻¹⁰ m/s². Fifty measured points, R = 3.44–63.64 kpc.

| Law | RMS (km/s) | χ²_red | Mean residual (km/s) |
|---|---|---|---|
| Baryons only | 130.5 | 746.3 | −126.5 |
| Additive (unscreened) | 29.9 | 30.0 | −29.2 |
| RAR | 55.5 | 86.3 | −54.6 |
| Bekenstein form (BK) | 53.0 | 81.4 | −52.3 |

Three facts define the failure's shape:

1. **It is a pure shortfall, everywhere.** For the RAR law the mean residual (−54.6 km/s) is essentially the whole RMS (55.5): the prediction sits below the data by a nearly constant amount at every radius. By radial band (RAR RMS / mean residual): R < 10 kpc: 62.4 / −62.0; 10–25 kpc: 57.7 / −57.6; R ≥ 25 kpc: 45.6 / −45.1. This is not a shape error in one region — the whole curve is shifted out of reach.
2. **The worst absolute misses are in the inner, star-dominated disk.** At R = 9.24–9.6 kpc the RAR law predicts 259 km/s against 323 observed (−64 km/s), where the baryonic acceleration is g_bar ≈ 1.5–1.6×10⁻¹⁰ m/s² — *above* g†. The observed velocity exceeds the baryonic velocity by a factor 1.52 there.
3. **The outer points break a hard bound, not just a fit.** Beyond R = 26.7 kpc the galaxy is in the deep low-acceleration regime (g_bar < 0.3×10⁻¹⁰, 19 points), where no law of this family can exceed the enclosed-mass ceiling (G·M_enc·g†)^¼. The observed velocities exceed that ceiling at every one of those points, by up to a factor **1.356**; at the last point (R = 63.64 kpc) the ceiling is 229.6 km/s against 294 observed. In deep-MOND scaling, closing that one point requires **2.69× the enclosed baryonic mass** the light shows. The observed/baryonic velocity ratio at the last point is 2.71 — the largest of the three test galaxies by far.

## 2. Lever 1 — the distance (his strongest candidate)

NGC 2841's distance is genuinely contested, and the lever is real: model velocities scale as √D. Recomputed RAR RMS by distance (fiducial Υ):

| D (Mpc) | Source | RAR RMS | BK RMS | Additive RMS |
|---|---|---|---|---|
| 9.5 | pre-Cepheid Hubble law | 99.4 | — | 78.3 |
| 12.6 | Cepheid −1σ | 68.9 | — | 44.6 |
| **14.1** | **Cepheid / SPARC adopted** | **55.5** | 53.0 | 29.9 |
| 15.5 | Li+2018 fit | 43.7 | 41.1 | 17.3 |
| 15.6 | Cepheid +1σ | 42.9 | — | 16.5 |
| 19.3 | Sanders 1996 MOND fit | 15.6 | 12.7 | 18.5 |
| **21.0** | **best fit (this run)** | **8.8** | — | — |
| 23.0 | Bottema+2002 free-distance fit | 16.3 | 18.3 | 47.0 |
| 24.0 | I-band Tully–Fisher | 22.3 | — | 54.4 |

Matching just the outer point with the RAR law needs **D = 20.7 Mpc**; the best whole-curve distance is **21.0 Mpc** (RMS 8.8 km/s). But the Cepheid measurement is 14.1 ± 1.5 Mpc (Macri et al. 2001, 18 Cepheids, HST): 20.7 Mpc is **+4.4σ** from it, 19.3 Mpc is +3.5σ, 23 Mpc is +5.9σ. Inside the Cepheid 1σ range the failure barely moves (RMS 68.9 → 42.9 across the full ±1σ span). And the two literature values that do reach the needed range do not independently support it: the Tully–Fisher distance is computed *from this galaxy's own rotation velocity* — the very quantity under test, so it cannot arbitrate it — and the SN 1999by distance (23.5 Mpc) rests on treating a subluminous, 1991bg-like Type Ia as a standard candle, which biases its distance high. Sanders saw the same wall in 1996: at 9.5 Mpc the fit was "exceptionally bad" with the discrepancy at accelerations *above* a₀; a reasonable fit needed 19.3 Mpc.

**Verdict: PARTLY.** Distance is the only single lever that *can* carry the whole fix, and the galaxy's distance really is less secure than most — but the distance the fit wants is excluded by the Cepheid measurement at more than 4σ, and the larger published distances are circular or biased. As one of three simultaneous 1σ nudges (§4) it contributes; alone, at any defensible value, it does not hold.

## 3. Lever 2 — the inclination

V_obs scales as sin(74°)/sin(i). The photometric inclination is ≈ 68°, the adopted kinematic value ≈ 74°.

| i | 68° | 71° | 74° (adopted) | 77° | 80° |
|---|---|---|---|---|---|
| RAR RMS (km/s) | 66.5 | 60.5 | 55.5 | 51.5 | 48.4 |

The entire plausible range moves the failure by ±20%; the photometric value makes it *worse*, and even an indefensible 80° leaves a 48 km/s RMS miss. The lever is worth ~±4% in velocity against a 28–52% shortfall.

**Verdict: DOESN'T.** Inclination uncertainty cannot explain the failure in either direction.

## 4. Lever 3 — the construction of the mass: Υ and the "atomic signatures"

What is different about this galaxy's mass is that it is almost all *stars*, and old ones: gas fraction f_gas = 0.12 (SPARC table), a large bulge plus disk, total baryonic mass log M_b = 11.03 (≈ 1.1×10¹¹ M☉). The atomic (gas) component is a minor constituent — even doubling all the gas would raise V_bar by under 6%, against a shortfall of 28–52%. So the mass question reduces to the stellar mass-to-light ratios. Recomputed (D = 14.1 fixed):

| Υ_disk / Υ_bulge | RAR RMS | Note |
|---|---|---|
| 0.5 / 0.7 (SPARC fiducial) | 55.5 | as run |
| 0.6 / 0.84 | 41.0 | |
| 0.7 / 0.98 | 28.0 | |
| 0.81 / 0.93 (Li+2018) | 21.5 | Υ alone, Cepheid distance |
| 1.0 / 1.0 | 8.8 | |
| **1.10 / 0.90 (best fit, this run)** | **7.9** (χ²_red 1.93) | grid-searched |
| ceiling-only requirement | — | Υ scale ×3.82 → (1.91 / 2.67) |

And the published combination — Li, Lelli, McGaugh & Schombert (2018), who fit this galaxy with Υ, distance, and inclination all free under priors — lands at Υ_disk = 0.81 ± 0.05, Υ_bulge = 0.93 ± 0.05, D = 15.5 Mpc. Recomputed at that point (i held at 74°): **RAR RMS 9.3 km/s, BK RMS 7.9 km/s** — the same quality as the passing galaxies' fits. (Their own published reduced χ² is 1.52 with the inclination also free; mine is 2.86 with it fixed. The mechanism is confirmed either way.) Note what that point is: *every* lever at the edge of its allowed range at once — distance at Cepheid +1σ, both Υ's at the top of the stellar-population range.

The honest cost accounting: Υ_disk ≈ 1.0–1.1 at 3.6 µm is roughly **double** the SPARC fiducial and above what standard stellar-population models give for any normal IMF (fiducial 0.5; even a bottom-heavy Salpeter-like IMF gives ≈ 0.8). Sanders & McGaugh (2002) put the implied mass-to-light at 8.5 in the B band and called this "the most difficult case for MOND" for exactly this reason. And even the best-fit-Υ curve still leaves the outermost point ~20 km/s short, because out there the bulge is gone and the enclosed-mass ceiling (§1) is a statement about total mass, not about the disk/bulge mix.

**Verdict: PARTLY — the strongest of the candidates.** The mass construction *is* where the failure lives (the worst misses sit exactly on the star-dominated radii), and published, defensible treatments (Li+2018) do fit this galaxy — by spending all three input freedoms at once. A fit that needs Υ_disk ≈ 1.1, or three simultaneous 1σ nudges, is an INPUT adjustment, not a prediction: it holds as a fit, it does not hold as the law predicting the galaxy from standard inputs.

## 5. Lever 4 — other masses, environment, "time speed higher elsewhere"

NGC 2841 is one of the most isolated large spirals in the nearby universe — Macri et al. (2001) describe it as "an isolated, flocculent spiral galaxy," which is precisely why it was chosen as a Cepheid target. There are no significant neighbouring masses. And in this family of dynamics, an external field from other masses can only *suppress* the low-acceleration boost (the external-field effect), pushing predicted velocities *down* toward the baryonic curve — the wrong direction by ~130 km/s of RMS. No arrangement of surrounding mass raises the predicted curve.

**Verdict: DOESN'T.** The galaxy's isolation is part of what makes the failure clean: there is no environment to appeal to, in either direction.

## 6. Lever 5 — data selection, and something observation missed

The failure survives every cut of the data (RAR RMS, fiducial inputs): all 50 points 55.5; dropping the first 3 points 55.9; dropping the last point 55.6; outer 10 points only 46.0; R < 25 kpc only 60.8; R ≥ 25 kpc only 45.6. It is not carried by any subset, any single point, or either end of the curve. Missed baryons fare no better: the outer point needs 2.69× the enclosed mass; molecular gas and any plausible faint stellar component are percent-level corrections (the entire observed gas component is 12% of the baryons). The two genuine observational caveats found — the subluminous SN 1999by and the circular Tully–Fisher distance — both cut *against* the large-distance rescue in §2, not in the model's favour.

**Verdict: DOESN'T.** Not a selection artefact; nothing plausibly unobserved is big enough.

For completeness, the calibration lever: pushing g† to the top of its published systematic range (1.44×10⁻¹⁰ m/s², McGaugh–Lelli–Schombert 2016) moves RAR RMS only 55.5 → 48.4 and the outer ceiling only 229.6 → 240.3 km/s. **Verdict: DOESN'T.**

## 7. Is this the same failure as the v4.1 audit found?

No — it is the mirror image, on the same arithmetic. In the v4.1 audit, the velocities *printed in the manuscript* exceeded what the stated masses permit (numbers above the ceiling that the formula cannot produce). Here the *observed* velocities exceed the ceiling at the fiducial inputs (a galaxy the formula cannot reach). Same ceiling, opposite side, different failing party: there, the manuscript's numbers; here, the model against the sky.

One further observation from the anatomy table: the only law that touches the inner curve is the unscreened additive form (residual −2.9 km/s at R = 3.44 kpc), because it keeps adding √(g_bar·g†) at high acceleration. The framework's own screening — the feature that distinguishes it — removes exactly that term exactly where this galaxy needs it, and even unscreened it still misses the outer points by 35–40 km/s (RMS 29.9 overall).

## 8. The structural verdict

What is different about NGC 2841 is its regime. Side by side with the two galaxies that passed:

| | DDO 154 | NGC 3198 | **NGC 2841** |
|---|---|---|---|
| Baryonic mass | ~5×10⁸ M☉ | ~3×10¹⁰ M☉ | **~1.1×10¹¹ M☉** |
| Max g_bar (×10⁻¹⁰ m/s²) | 0.06 | 2.03 | **5.04** |
| Share of points with g_bar > g† | 0% | 5% | **48%** |
| Gas fraction | dominant | moderate | **0.12** |
| Surface brightness | very low | moderate | **high (SB_eff ≈ 492 L☉/pc²)** |
| RAR RMS at fiducial inputs | 4.4 km/s | 10.9 km/s | **55.5 km/s** |

DDO 154 lives entirely in the deep low-acceleration regime, where the boost is large and the law has room to work. NGC 2841 spends half its curve at accelerations *above* g†, where every law of this family asymptotes back to the baryons-only prediction — and baryons-only misses this galaxy by 130 km/s RMS. The discrepancy in NGC 2841 is present at high acceleration, which is the one place the framework, by construction, adds almost nothing. Sanders diagnosed exactly this in 1996 ("the discrepancy appears at accelerations larger than a₀, where MOND predicts no discrepancy"), and thirty years of better data have not moved it.

For the failure to go away, one of these would have to change — none is in the model as filed:

1. **A mechanism that adds acceleration at high g_bar** — contradicts the screening the framework needs for its other results, and (§7) still doesn't reach the outer points.
2. **A principled heavy-Υ rule** (Υ_disk ≈ 1.0–1.1 for massive, high-surface-brightness galaxies) with independent evidence — a new input, not a derivation; or the Li+2018 route of fitting Υ, D, and i per galaxy with priors, stated openly as fitting.
3. **A distance revision to ≈ 21 Mpc** — needs new primary distance evidence against the Cepheid measurement.
4. **≈ 2.7× more enclosed baryonic mass at large radius than the light shows** — unseen baryons, against the premise of the programme.
5. Or the option already named in the SPARC report (§7 of that report): **scope the claim** — print that the galactic sector is not established on massive high-surface-brightness spirals and name NGC 2841 as the standing exception until one of 1–4 is supplied.

**Bottom line:** at the published inputs the failure is real, structural, and located in the model's high-acceleration regime — it is not a distance artefact, not an inclination artefact, not a data artefact, and not an environment effect. It is the known hardest case in the literature for this entire family of dynamics, and this framework inherits it unchanged.

## 9. Claim-by-claim verdicts

| # | Candidate explanation (Tim's questions, formalised) | Verdict | Decisive numbers |
|---|---|---|---|
| 1 | The distance is wrong; the galaxy is farther than 14.1 Mpc | **Partly** | Fit wants 20.7–21.0 Mpc = Cepheid +4.4σ; at +1σ (15.6) RMS only 55.5 → 42.9; TF distance circular, SN 1999by biased high |
| 2 | The inclination is off | **Doesn't** | i = 68°–80° moves RAR RMS only 66.5 → 48.4; photometric 68° worsens it |
| 3 | The mass construction / Υ ("atomic signatures") | **Partly** | Best-fit Υ (1.10, 0.90) → RMS 7.9, but ≈ 2× fiducial, above SPS range; Li+2018 point (0.81/0.93 + D 15.5) → RMS 9.3 using all levers at 1σ edges; gas is only 12% of the mass |
| 4 | Other masses / environment ("time speed higher elsewhere") | **Doesn't** | Galaxy is isolated (Macri+2001); external fields in this dynamics only suppress the boost — wrong direction |
| 5 | Data selection / something observation missed | **Doesn't** | RMS 45.6–60.8 under every subset; outer point needs 2.69× enclosed mass vs percent-level missing baryons |
| 6 | g† calibration | **Doesn't** | g† = 1.44×10⁻¹⁰: RMS 55.5 → 48.4; ceiling 229.6 → 240.3 vs 294 observed |
| 7 | Same failure mode as v4.1's printed SPARC numbers | **Doesn't** | Opposite side of the same ceiling: there the printed numbers exceeded the formula; here the sky does |
| 8 | The framework's galactic sector holds on NGC 2841 as filed | **Doesn't hold** | Fiducial χ²_red 86.3 (RAR); failure structural at high g_bar (§8) |

Benchmark tags (Rule 30 style): every successful treatment above is an **INPUT** adjustment (distance, Υ, inclination fitted per galaxy). No treatment is a **PREDICTION** — no version of the law, at the published inputs, predicts this galaxy's curve.

## References

- Lelli, McGaugh & Schombert 2016, AJ 152, 157 — SPARC database and mass models (data as used in the three-galaxy test).
- McGaugh, Lelli & Schombert 2016, PRL 117, 201101 — RAR, g† = (1.20 ± 0.02 stat ± 0.24 sys)×10⁻¹⁰ m/s².
- Li, Lelli, McGaugh & Schombert 2018, ApJS 236, 29 — MCMC fits of 175 SPARC galaxies; NGC 2841: Υ_disk = 0.81 ± 0.05, Υ_bulge = 0.93 ± 0.05, D = 15.5 Mpc; galaxy parameters log M_b = 11.03, f_gas = 0.12, SB_eff = 491.8 L☉/pc².
- Macri et al. 2001, ApJ 559, 243 — Cepheid distance 14.1 ± 1.5 Mpc; "an isolated, flocculent spiral galaxy."
- Sanders 1996, ApJ 473, 117 (astro-ph/9606089) — MOND fits; NGC 2841 "exceptionally bad" at 9.5 Mpc, discrepancy above a₀; reasonable fit at 19.3 Mpc.
- Sanders & McGaugh 2002, ARA&A 40, 263 — NGC 2841 "the most difficult case for MOND," implied M/L = 8.5.
- Bottema et al. 2002, A&A 393, 453 (astro-ph/0207469) — MOND requires D ≥ 20% above Cepheid; free-distance fit 23 Mpc; I-band TF 24 Mpc; SN 1999by 23.5 Mpc (1999by was a subluminous 1991bg-like event — standard-candle distance biased high).
