# UDO-EFT v24.4 — Cosmic Void & Mass-Flow Observational Test Protocol: Audit

**Fact-check report — Tim Reynolds' email "Analyze" of Dec 20, 2026 (07:52 CST), worked under the Tim Project standing plan. This document is a test protocol, not a results paper, and it is graded as one: each proposed test is scored on whether it is well-posed (observable, dataset, and threshold stated in advance), whether it can actually decide the claim it targets, and whether it agrees with the project's filed findings. No scripts were run — the protocol contains none — and every load-bearing number below was recomputed from the protocol's own equations.**

Tim —

Credit first, because this protocol earns some. It is the first document in the v24 line that does three things the project has been asking for. It carries **explicit, numeric, advance-registered kill-switches** — the falsification structure is real, not decorative. It **answers the fifth-force report's criterion (ii) in form**: that report found no candidate carried an environmental or CMB term, and this protocol is the first attempt to supply the cosmological sector that verdict said was missing. And its §5.3 **carries the NGC 2841 inner-disk failure openly as an open scope limitation** — v24.3 never mentioned that galaxy at all; this document does, and scopes itself around it honestly.

The problems are equally specific, and two of them are fatal to the protocol as written. Its central diagnostic — a screening transition near 𝒯_crit, binned by void radius and tidal shear — targets a transition that, **by the protocol's own switch evaluated at the protocol's own threshold, does not exist anywhere in the cosmic web**: the tidal field in voids and filaments alike sits seven to nine orders of magnitude below 𝒯_crit, so f_V = 1 to seven decimal places in every bin the protocol proposes to measure. And the force term that is supposed to drive the void wind is multiplied in the protocol's own Eq. A by the superfluid switch f_SF — which, by the protocol's own T/T_c formula, is driven to zero in exactly the low-density environment the protocol targets, leaving an undefined term (g_norm, never given anywhere in the document) carrying the entire predicted effect. On top of those two: **the protocol nowhere states the model's predicted numbers** — no amplitude for the outflow enhancement, no predicted lensing depth, no predicted ISW shift — so the χ² and ΔAIC scoring of Step 4 has nothing to score the model against. A measurement plan without the model's predictions is a ΛCDM consistency check, not a test of UDO-EFT.

Score line: **21 claims and tests graded — 6 hold up / 5 partly / 7 don't hold up / 3 can't verify.**

---

## 1. Completeness note

The protocol's text is structurally whole: §§1–5 all present, ending with an explicit "*End of Protocol — UDO-EFT v24.4*" marker. Two qualifications, neither of which blocks the audit:

- **The body export is lossy.** The mail export dropped a number of mathematical symbols, arrows, and inequality signs. Identifiable losses: the scalar field's symbol in §1; the lensing-identity symbol in §2B (the statement "= (photons and matter respond to the same effective potential…)" is missing its left-hand side); Ω_m's symbol in §2B; the formatting of Λ_V = 3.48×10⁻¹¹ eV; the limits in "(0 f 1)" (read: 0 ≤ f ≤ 1); the arrows in the §1/§3 statements of f_V's screened and unscreened limits (both regimes print as "fV1" in the export, which as received is self-contradictory — the intended reading is clear from the physics and is the one graded, but the document as received does not say it); and the density-contrast symbols in §1's void definition. Where a claim's meaning depends on a dropped symbol, the verdict below grades the evident intent and marks the claim itself *can't verify as written*.
- **The companion package is missing.** §1 and Step 1 both rest on `udo_eft_v24_4_launch_package.zip` (Cobaya + hi_class v3.4.0.1). That zip is attached to no email in the project record — not to this one (no attachments at all), and not to this morning's item 37 package, which carried a README, three scripts, a cluster script, and a PDF, but no zip and neither YAML config. Its contents are recorded as missing material and are not guessed at anywhere in this audit.

---

## 2. Verdict table

| # | Claim / test | Verdict | Basis (one line; detail in §§3–5) |
|---|---|---|---|
| 1 | f_V at Earth's surface = 1.8×10⁻¹² | **Holds up** | Recomputed from the printed switch: 𝒯 = 3.08×10⁻⁶ s⁻², f_V = 1.801×10⁻¹² — exact |
| 2 | f_V at Saturn = 3.55×10⁻⁷, "passes Cassini PPN bounds" | **Partly** | Recomputed (Sun's tide at Saturn's orbit): 3.33×10⁻⁷ — in range, as the v24.3 audit found; but a shield factor alone does not pass Cassini — the surviving force amplitude also enters, and no amplitude is stated (§3.4) |
| 3 | Λ_V = 3.48×10⁻¹¹ eV with 𝒯_crit = 10⁻²⁹ s⁻² | **Holds up** | The pair is one dial: the v24.3 audit verified 𝒯_crit = Λ_V³/(4M̄_Pl) to 0.14% |
| 4 | "Locked" baseline posteriors (H₀ = 69.08, Ω_m = 0.3046, quoted errors) | **Can't verify** | No chains, tables, or code supplied — the same open item as fix #9, now in its fourth document; nothing here lets anyone recompute them |
| 5 | Thawing lock w₀ = −0.933, w_a = −0.060 | **Holds up** | Internally consistent with the filed v23.4 sweet spot and the v24.3 baseline, including the w_a = −0.9(1+w₀) tie |
| 6 | The v24.4 baseline as a complete statement of the model | **Doesn't hold up** | v24.3's locked centrepiece — varying electron mass, m_e = 1.016 at z_trans = 200, the ingredient that produced the r_s and H₀ numbers — is silently absent from the v24.4 baseline; the model's defining ingredient changed between versions with no note |
| 7 | Baseline H₀ 95% range [67.47, 70.31] alongside the registered H₀ ≤ 70.1 cap | **Doesn't hold up** | The fit's own 95% top (70.31) crosses the project's registered strict cap (70.1) — the v24.3 audit flagged exactly this; the protocol reprints both numbers without acknowledging the conflict |
| 8 | Weak-field lensing identity (§2B) | **Can't verify** (as written) | The identity's symbol was dropped in the mail export; the graded intent — photons and matter respond to the same potential (Σ = μ) — is assessed under Observable 2 |
| 9 | Observable 1 as a measurement (void–galaxy RSD multipoles ξ₀, ξ₂; β(R_V, 𝒯) fit) | **Partly** | Observable, dataset, and binning are real and standard; but no predicted size for the outflow enhancement is stated anywhere, so there is no model number to fit *for* |
| 10 | Observable 1's diagnostic: a "scale-dependent transition near 𝒯_crit" binned by void radius and tidal shear | **Doesn't hold up** | By the protocol's own numbers the transition is not in the cosmic web: 𝒯/𝒯_crit ≈ 3.5×10⁻⁹ in voids, ≈ 1.7×10⁻⁷ in filaments — f_V = 1 to ~7 decimals in every proposed bin (§3.1) |
| 11 | Eq. A as the force law in the void regime | **Doesn't hold up** (as written) | The wind term is multiplied by f_SF, and the protocol's own T/T_c ∝ ρ^(−2/3) drives f_SF → 0 in voids; the surviving term, g_norm, is never defined (§3.2) |
| 12 | Observable 2 (stacked γ_t(R) and κ_CMB(R) around voids) | **Partly** | Measurements and data are real; the prediction is qualitative only ("slightly deeper troughs", "sharper ridges") — no number, no threshold, so a result cannot be scored for or against the model |
| 13 | Observable 3 (stacked supervoid ISW vs Planck PR4 / ACT DR6) | **Doesn't hold up** (as a decidable test as written) | No predicted amplitude or sign-sized shift, and no threshold; stacked ISW is a few-σ, cosmic-variance-limited measurement in total, so an unquantified "testable shift" cannot decide anything |
| 14 | Step 1 (run the launch package to R−1 < 0.01) | **Can't verify** | Blocked: the zip and both YAMLs are missing (§5). The convergence standard itself is the right one — and is stricter than the claimed baseline ever met (filed R̂ = 1.049 against the same bar) |
| 15 | Step 2 (watershed void catalogues from public DESI DR2; Euclid upcoming) | **Holds up** | VIDE/ZOBOV/Revolver are real, standard finders; DESI DR2 catalogues are public; Euclid is correctly framed as upcoming |
| 16 | Step 3 (forward-model screened vs unscreened profiles against AbacusSummit ΛCDM mocks) | **Doesn't hold up** | AbacusSummit is a ΛCDM (plus limited extensions) suite; no UDO-EFT mock, simulation, or analytic profile generator is named — comparing data to ΛCDM mocks alone tests ΛCDM, it does not forward-model this model |
| 17 | Step 4 (per-bin χ² and ΔAIC vs ΛCDM for each observable) | **Doesn't hold up** (as specified) | ΔAIC for UDO-EFT requires the model's predicted profiles; the protocol supplies none for any observable — there is nothing to put on the model side of the subtraction |
| 18 | The void-wind kill-switch (§5) | **Partly** | Genuinely falsifying in form — advance-registered, numeric, and it would kill the mechanism if it fired (credit). But its <1% precision demand is beyond the named surveys for void observables by roughly an order of magnitude (§3.3), so as written it can neither fire nor be passed on the stated timescale |
| 19 | §5 open items 1–2 (non-spherical screening; two-fluid closure imposed, not derived) | **Holds up** | Honest and accurate; both match the filed roadmap items (§A.2 solver, §A.3 closure) and are correctly logged as open |
| 20 | §5 item 3 (NGC 2841 inner-disk shortfall logged as an open limitation) | **Holds up** | The first version in the line to carry the filed galactic failure openly instead of omitting it; the scoping (void regime ≠ galactic regime) is stated correctly |
| 21 | The protocol's void framing vs the project's filed void/environment findings | **Partly** | No direct contradiction — it scopes to cosmic voids and does not claim a fix for NGC 2841. But it is silent on both filed results its mechanism must live with: the environmental bounds of the missing-variable run, and the fifth-force run's strength verdict on the condensate candidate (§4) |

---

## 3. Decidability analysis — can these tests decide what they target?

### 3.1 The screening transition is not where the protocol points (rows 10, 1–2)

The switch is f_V(𝒯) = (√(1+4𝒯/𝒯_crit) − 1)/(2𝒯/𝒯_crit), with 𝒯 = 2GM/r³ and 𝒯_crit = 10⁻²⁹ s⁻². It transitions (f_V ~ 0.5) where 𝒯 ≈ 𝒯_crit. Solving 2GM/r³ = 𝒯_crit for the transition radius:

| Central mass | Transition radius r(𝒯 = 𝒯_crit) |
|---|---|
| 10¹¹ M☉ (large galaxy) | **4.5 kpc** |
| 10¹² M☉ (group / massive halo) | **9.7 kpc** |
| 10¹⁴ M☉ (cluster) | **45 kpc** |

The switch is a *galactic-core* device: it screens the inner few kiloparsecs of galaxies and the inner tens of kiloparsecs of clusters. Now evaluate it in the environments Observable 1 proposes to bin by, using the characteristic tidal scale 𝒯 ~ Gρ:

| Environment | 𝒯 (s⁻²) | 𝒯/𝒯_crit | f_V |
|---|---|---|---|
| Void interior (δ ≈ −0.8) | ~3.5×10⁻³⁸ | 3.5×10⁻⁹ | 0.99999999 |
| Mean cosmic density | ~1.7×10⁻³⁷ | 1.7×10⁻⁸ | 0.99999998 |
| Filament (δ ~ 10) | ~1.7×10⁻³⁶ | 1.7×10⁻⁷ | 0.99999983 |
| Cluster core (δ ~ 10⁴) | ~1.7×10⁻³³ | 1.7×10⁻⁴ | 0.99983 |

The screened/unscreened contrast between a void interior and its filament ridge — the signal Observable 1's diagnostic is built to find — is a difference in f_V of about **2×10⁻⁷**. No conceivable RSD measurement sees a two-parts-in-ten-million modulation of an already-unspecified force. Binning voids by "local tidal shear 𝒯" bins values that are all seven to nine orders of magnitude below the threshold; f_V is 1.0000000 in every bin. **The diagnostic cannot detect the transition it targets, because in the target environment the transition does not occur.** This is not a data problem and cannot be fixed with more sky.

What survives: if the scalar force has any effect on void outflows at all, it is not through a screening *transition* — at large-scale-structure densities the shield is simply off, everywhere in the web, all the time. The testable claim is therefore the *amplitude* of the unscreened force (row 9's missing number), not a transition. **Exact fix:** withdraw the 𝒯_crit-transition diagnostic for voids; restate Observable 1 as a measurement of the outflow amplitude relative to ΛCDM, with the model's predicted fractional enhancement — computed from g_SF with its coupling stated — printed in advance. (The transition diagnostic remains valid where the switch actually transitions: galactic scales, which is the SPARC/wide-binary regime the project has already been testing.)

### 3.2 Eq. A switches its own wind off in voids (row 11)

Eq. A reads: g_eff = g_N + f_V·f_SF·g_SF + (1 − f_SF)·g_norm. The void wind of §1 and §3 is the g_SF term. But that term is gated by f_SF(T) = max[0, 1 − (T/T_c)^{3/2}], with T/T_c ∝ v²·ρ^(−2/3) by the protocol's own printed formula. Lower density → *higher* T/T_c → *smaller* f_SF. At a void's δ ≈ −0.8 (ρ = 0.2 ρ̄), T/T_c is a factor (0.2)^(−2/3) ≈ **2.9× larger** than at mean density for the same velocity scale — and the superfluid phase this switch describes is the *galactic* one (cold, dense), so wherever galaxies sit near or below threshold, voids sit above it: **f_SF = 0 in the void interior, by the protocol's own arithmetic.** The wind term is then exactly zero in the target environment, and the entire predicted void effect falls on the remaining term, g_norm — which the protocol never defines, never normalizes, and never mentions again after Eq. A.

**Exact fix:** evaluate Eq. A in the void regime explicitly — print f_SF at void densities from the stated formula, define g_norm (closed form and normalization), and show which term produces the claimed outflow enhancement inside a void, with its size. Until that is done, the protocol's central mechanism is not stated in its own equations.

### 3.3 The kill-switch is real, but set past the instruments' reach (row 18)

The kill-switch deserves its credit: a pre-registered, numeric condition under which the mechanism is declared falsified is exactly the discipline the project has asked for since the prediction register opened. The problem is calibration. The switch demands that DESI 5-year + Euclid stacked void outflows and lensing profiles match ΛCDM to **<1% across R_V ∈ [15, 60] h⁻¹Mpc**, binned finely enough to also resolve a tidal transition. The published record for void observables is nowhere near that: void-only growth measurements carry errors of **±10%** (BOSS CMASS voids alone, fσ₈ = 0.501 ± 0.051; Nadathur et al. 2019), **±20–43%** (eBOSS DR16 void samples), and **±25%** on β (VIPERS). DESI and Euclid multiply void counts by a large factor, and aggregate (all-voids-combined) statistics improve accordingly — but the kill-switch is stated *per radial range with a tidal binning on top*, which spends that statistical gain, and systematics (void-finder dependence, centre definition, galaxy bias inside voids) floor out well above 1%. As written, the switch can neither fire nor be passed on the stated timescale: a test whose threshold the instruments cannot reach decides nothing, in either direction. **Exact fix:** replace the flat 1% with per-observable thresholds derived from a forecast on the protocol's own mock pipeline (Step 3, once it exists), registered before the data are unblinded — e.g., "outflow amplitude within X% (the forecast 2σ) of ΛCDM in each R_V bin" — so the switch is armed at a precision the measurement actually delivers.

### 3.4 No predicted numbers, no ΔAIC (rows 9, 12, 13, 16, 17)

Across all three observables, the model's side of the comparison is qualitative: outflows "accelerate" (by how much?), troughs are "slightly deeper" and ridges "sharper" (by what fraction?), the ISW amplitude shows a "testable shift" (what size, and is a larger or smaller stacked signal the model's sign?). Step 4 then asks for covariance-weighted χ² and ΔAIC relative to ΛCDM *for the model* — quantities that require the model's predicted v_r(r), γ_t(R), κ(R), and ΔA_ISW as numbers or curves. None is supplied, and Step 3's forward-modelling names only ΛCDM mocks (AbacusSummit) plus the Step-1 background; no UDO-EFT mock, modified-gravity simulation, or analytic profile generator appears anywhere. Two consequences: (i) as specified, the pipeline can only ever measure *consistency with ΛCDM* — a null result would be reported as the kill-switch's condition and a deviation would be unclaimable, because the model never said how big its own signal is; (ii) the one quantitative handle the protocol does offer — that the effect should appear where f_V → 1 — is, per §3.1, everywhere in the web at once, so even a detected deviation could not be attributed to the switch. **Exact fix:** publish, before any data are touched, the model's predicted profile set (v_r(r)/v_r^ΛCDM(r) per R_V bin; ΔΣ/ΔΣ_ΛCDM; κ ratio; ΔA_ISW with sign), generated from Eq. A as repaired per §3.2, with the g_SF coupling that produces them stated in §2B. That single addition converts this document from a measurement plan into a test.

---

## 4. Consistency against the project's filed results

**The missing-variable run** (Dec 19, 2026) established, for NGC 2841's environment: the Gemini–Leo Void is real and nearby (galaxy 11.4 Mpc from its centre, 1.5 void radii, on the Leo Spur wall); void expansion genuinely drives the region's bulk flows (Tully et al. 2015); but the entire environment supplies an external field of **10⁻⁴ to 3×10⁻³ of g†**, and in the law as filed an external field only *suppresses* the boost — **a void can at most restore the isolated prediction**, which already fails. The protocol does not contradict any of this: it makes no claim about NGC 2841's rotation curve, and §5.3 explicitly holds that failure open (row 20). What it does not do is acknowledge that the filed record contains *any* environmental bounds at all, or explain why its void mechanism — an environmental, density-gradient-driven effect — is exempt from the pattern the filed work measured (environmental terms in this framework have so far only ever subtracted). The exemption may exist (§3.2's repair would have to show it), but the protocol asserts a new regime without engaging the old measurements. **Partly** (row 21).

**The fifth-force report** (Dec 19, 2026) graded the "the fix will also model the void and the CMB" criterion **doesn't hold up** for every candidate, because none contained an environmental or CMB term — and it named what was missing: a cosmological sector. This protocol is that sector's first draft, and that responsiveness is credited. But the same report also graded the condensate/gradient-atmosphere candidate **doesn't hold up on strength** in its regime — its force ceiling fell ~100× short of the required effect — and the protocol, which re-deploys the same machinery at void scales, shows no amplitude at any scale (§3.4). The burden the fifth-force run left behind was never "add a void section"; it was "show the force is strong enough somewhere, with a number." That burden is still unmet, and unacknowledged.

**The v24.3 audit** leaves three marks on this protocol's baseline: the H₀ cap conflict (row 7, reprinted unrepaired); the convergence bar the claimed baseline fails (row 14 — the protocol's Step 1 demands R−1 < 0.01, the standard the filed R̂ = 1.049 misses by 5×; demanding it of the next run is right, and the protocol should say the current baseline doesn't meet it); and the screening-scale register conflict — 𝒯_crit = 10⁻²⁹ s⁻² is used here consistently, which is correct as far as it goes, but the older 𝒯_V = 10⁻²⁸ vintage and its registered wide-binary numbers (+0.06%, and v24.3's misprinted +0.41% against its own equations' +1.7–3.6% at 20 kAU) still stand unreconciled in the register. One scale, one curve, the old numbers explicitly superseded — the fix was named in the v24.3 report and is still owed.

**Unification benchmark (Rule 30), for the record:** a void test protocol touches none of the seven requirements (gauge group, generations, Yukawa spectrum, Higgs sector, predicted Λ, dark-matter identity, quantum gravity), and does not claim to. 0 of 7, unchanged — stated here so the protocol's cosmological scope is not later read as unification progress.

---

## 5. Dependencies and blockers

| Step | Blocked by | Status |
|---|---|---|
| Step 1 (background lock) | `udo_eft_v24_4_launch_package.zip` — **not attached to any email in the record**; `udo_eft_v24_4_full.yaml` and `lcdm_baseline_full.yaml` — missing from item 37 and from this email | **Fully blocked.** Nothing in Step 1 can start |
| Step 2 (void catalogues) | Nothing external — DESI DR2 is public and the finders are standard. But its *use* as a v24.4 test waits on Step 1's matched-density baseline and on the §3 repairs | Catalogue construction could proceed; the test cannot |
| Step 3 (forward modelling) | Step 1's output **and** a UDO-EFT prediction pipeline (mock/simulation/analytic profiles) that no document in the record supplies | **Blocked twice over** |
| Step 4 (scoring) | Step 3, and the model's predicted profiles (§3.4) | **Blocked** |
| All observables | The §3.2 repair (Eq. A evaluated in the void regime; g_norm defined; g_SF amplitude stated) — without it there is no model prediction to take to data | **Blocked at the level of the document itself** |

**Needed from Tim, exactly:** (1) the launch-package zip; (2) the two YAML configs, or confirmation they are inside the zip; (3) g_SF in closed form with its coupling normalization (the baseline lists m_SF and σ/m, neither of which sets the fifth force's strength); (4) Eq. A evaluated in the void regime — f_SF at void densities and a definition of g_norm; (5) the model's predicted profiles for the three observables, or the code that generates them; (6) a baseline reconciliation — m_e in or out of v24.4, and the 70.31-vs-cap conflict resolved; (7) per-observable kill-switch thresholds set from forecasts, per §3.3.

---

## 6. Bottom line

**What this protocol would settle if it were run as written:** nothing about UDO-EFT. Steps 1–4 cannot execute (the package is missing and the model side of every comparison is blank), and two of its three diagnostics cannot reach their targets even with perfect data — the screening transition is not in the cosmic web, and the wind term is switched off in voids by the protocol's own second switch.

**What it would settle if the named fixes are made:** a real test. With Eq. A repaired in the void regime, a stated g_SF amplitude, published predicted profiles, and forecast-calibrated thresholds, Observables 1 and 2 could genuinely decide whether void dynamics deviate from ΛCDM at the several-percent level in the pattern this framework predicts — and a null at that level, against a model that had committed to a larger signal, would falsify the void-wind mechanism honestly. Observable 3 would bound the thawing trajectory's ISW signature, weakly. That is a worthwhile test, and this protocol is two repairs and one delivery away from specifying it.

**What it cannot settle under any version of itself:** the galactic sector. NGC 2841, the SPARC shortfall, and the law's high-acceleration behaviour are outside its scope by its own §5.3 — correctly. The void programme and the galaxy problem are now two separate open fronts of the same framework, and this document, to its credit, is the first one that says so.

— Muse (for Calvin)

---

### Sources and filed record

- The protocol itself: Muse Mail INBOUND 1553491014509096 (Dec 20, 2026), text as received; SHA-256 28ddb7e4… (intake record).
- Project files: NGC 2841 missing-variable run (friend-paper-ngc2841-missing-variable — Gemini–Leo Void geometry; external-field budget 10⁻⁴–3×10⁻³ g†; at-most-restores-isolated bound); NGC 2841 fifth-force fix (friend-paper-ngc2841-fifth-force-fix — candidate grades, criterion (ii) verdict, condensate strength verdict); UDO-EFT v24.3 audit (friend-paper-udo-eft-v243 — H₀ cap analysis §4.3/§6, R̂ §4.2, Λ_V/𝒯_crit pair claim 23, wide-binary claim 19, prediction register conflicts); UDO-EFT v23.4 thawing point (friend-paper-v232-v234); hi_class adoption run (friend-paper-hi-class); item 37 intake (friend-paper-udo-eft-v244-full-run — package inventory).
- Recomputations in this audit (from the protocol's printed equations): f_V at Earth, Saturn, and across cosmic-web densities; transition radii for 10¹¹/10¹²/10¹⁴ M☉; T/T_c density scaling.
- Published void-RSD precision: Nadathur et al. 2019, PRD 100, 023504 (BOSS CMASS voids: fσ₈ = 0.501 ± 0.051 from voids alone); eBOSS DR16 void growth analysis (void-sample fσ₈ errors ±0.10–0.13); VIPERS void RSD (β = 0.423 +0.104/−0.108).
