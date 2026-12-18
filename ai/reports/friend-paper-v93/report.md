# Independent Fact-Check — ⚠️ SUPERSEDED / DISREGARDED (Dec 15, 2026)

> **Calvin, Dec 15 ~17:56 CST: "Disregard the v9.3 file."** This v9.3 draft is superseded and is NOT an operative deliverable. The only operative document is Version 10.3 (paper-v103-attachment.txt); see report-v103.md.

> **Status per Calvin's instruction (Dec 15, ~17:47 CST): "Hold up until we get the full paper."** This draft was prepared from the email copy in hand (v9.3 §§1–7, which ends with its own END marker; the email bundle's quoted v7.5 tail is truncated). It is **preparatory work only — NOT the operative final verdict.** When the complete v9.3 document arrives from Tim, this check will be re-verified fresh against the complete text, same rule as Dec 11 with v7.5, and superseded if the full text differs.

## "The Polarizable Vacuum & Optical-Metric Framework of Gravity & Matter (Version 9.3)" — Timothy Reynolds

**Preliminary draft prepared for Calvin Johns — December 15, 2026**

**Basis of this report:** the Version 9.3 text forwarded by email from Timothy Reynolds (nerpnerrp@gmail.com) on December 14, 2026, subject "Re: test this one?", extracted in full (~39,500 characters) and checked section by section, §1 through §7.3. Every formula was re-derived or compared line-by-line against the standard result it claims to reproduce; every number was recomputed independently (script preserved with this report as `computations.py` / `computations.txt`); every cited paper, experiment, and result was looked up in the primary literature.

**Verdicts used:** **HOLDS UP** (matches published data/theory) · **PARTLY** (partly right, or a right number with a wrong, borrowed, or overstated reason) · **DOESN'T HOLD UP** (contradicted by data, by established theory, by dimensional analysis, or by the paper itself) · **CAN'T BE VERIFIED** (nothing given that could be checked — no derivation, no data, or too vague to test).

---

## ⚠️ Completeness — read this first (Calvin's standing rule)

The email as received contains **two** documents stacked together:

1. **Version 9.3 itself (§§1–7)** — this part **does end properly**, with the line "END OF DOCUMENT — VERSION 9.3 (AUDIT-HARDENED MASTER SPECIFICATION)." Structurally, v9.3 in hand is complete: seven sections, no dangling sentence.
2. **Underneath it, the quoted Version 7.5 text** from the earlier thread — and *that* copy **ends mid-sentence** in its §9.3 ("...repulsive core pressure barrier (P_min = 0.00014 P" — then nothing). That is the same truncation the first v7.5 forward had.

So: everything in v9.3 §§1–7 was fact-checked in full, and no conclusion in this report depends on anything past a cut-off. **One caution stands:** if Tim has appendices, a §8, or simulation material belonging to v9.3 that he intended to include, it is not in this email. **Recommendation: ask Tim to resend v9.3 as a file attachment** — that is what fixed it last time with v7.5. Until then, this report covers exactly what was sent, no more.

---

## The bottom line, up top

Tim, this is a different paper from v7.5, and in the ways that matter most for honesty, it is a **better** one. Say that plainly first, because the rest of this report is hard:

1. **The failed engine is gone.** v7.5's centerpiece — α⁻¹ = 137.1745 "derived" from a trefoil knot (6.3 million error bars off, closed with a fudge), the muon/tau mass ladder (tau off by ~93σ), the 10.3 GeV fourth lepton LEP had already excluded, the self-contradicting muon g−2 — **all of it has been deleted, not defended.** The words "knot," "trefoil," "superfluid," and "zero-parameter" do not appear once in v9.3. That took intellectual honesty, and it is the single biggest improvement in the document.
2. **The new honesty machinery is real.** The provenance tags, the §6 "Explicit Scientific Boundaries" (admitting horizons, frame-dragging, and gravitational waves need full tensor GR; mass generation and confinement stay with QFT), and §7.3 (admitting the Bullet Cluster and CMB peaks are unsolved hurdles without dark matter) — v7.5 claimed to beat everybody at everything. v9.3 mostly claims to *re-describe* known physics and labels its speculations as speculations. That is how real papers are supposed to read.
3. **But what is left is not a new theory. It is other people's theories, correctly transcribed.** The core — K = exp(2GM/rc²), ε = Kε₀, μ = Kμ₀ — is Puthoff's 2002 polarizable vacuum, which is itself the Yilmaz–Rosen exponential metric from 1958. The benchmarks (GPS, Mercury, light bending) pass because that metric was *built* to match GR at 1PN. The materials section (§4) is a competent textbook summary of band theory and BCS superconductivity. The QED numbers (PVLAS, Schwinger fields) are quoted accurately. Almost everything that *holds up* in v9.3 holds up because it is a faithful quotation.
4. **Where v9.3 does add something of its own, it breaks.** The one genuinely new equation — the combined K_total with QED and Casimir terms added to the gravitational K — is dimensionally broken (the Casimir term has units of density, not a pure number), conceptually broken (a single scalar K cannot produce the vacuum *birefringence* it claims to reproduce — it predicts the difference between polarizations is zero), and numerically broken in its showcase example (the Scharnhorst shift is quoted for the wrong plate gap, off by a factor of 10,000). The "Uehling logarithm" is not the Uehling potential — wrong coefficient, wrong variable, wrong physics. The superheavy-element magnetism prediction miscounts the 5g shell against published Dirac–Fock calculations.
5. **And the framework it borrows has known fatal wounds v9.3 never mentions.** Polarizable vacuum has no frame-dragging, cannot produce the Kerr metric even in weak field, and radiates gravitational waves at 2/3 of GR's power — ruled out by the Hulse–Taylor binary pulsar, whose orbital decay matches GR to better than 1%. A paper that presents PV as "equivalent" to GR without disclosing that is leaving out the part where its foundation was already tested and failed.

**Scoreboard: 44 distinct claims checked — 16 hold up, 15 are partly right, 9 don't hold up, 4 can't be verified.** Compare v7.5: 9 / 22 / 17 / 10 out of 58. The improvement is real — but it was bought by retreating from "I solved everything" to "here is known physics in a different notation, plus a speculative add-on that doesn't survive checking." v9.3 is a decent literature summary wearing a theory's title.

---

## 1. What changed from v7.5 to v9.3 — the honest ledger

| v7.5 item | v7.5 verdict | What v9.3 did |
|---|---|---|
| α from trefoil ropelength, 137.1745 | Doesn't hold up (~6.3M σ) | **Dropped entirely.** α now appears only as the standard constant inside quoted QED formulas. Correct call. |
| Lepton ladder (muon ~1,470σ, tau ~93σ) | Partly / Doesn't hold up | **Dropped entirely.** No mass predictions anywhere in v9.3. |
| 4th lepton at 10.3 GeV (LEP-excluded) | Doesn't hold up | **Dropped entirely.** |
| Muon g−2 (self-contradictory, ~3,300σ off) | Doesn't hold up | **Dropped entirely.** No g−2 claim in v9.3. |
| "Zero-parameter" branding (11+ hidden inputs) | False | **Dropped.** v9.3 calls itself an "effective-field specification." Correct call. |
| Superfluid master equation (never used) | Doesn't hold up as a theory | **Replaced** by the standard Einstein–Hilbert + Maxwell + Euler–Heisenberg action (§2.1) — which is just GR+QED written down. |
| Knot particles, Borromean quarks, mega-black-hole stream, sky axes | Can't verify / Doesn't hold up | **Dropped entirely.** §6.2 explicitly hands particle structure back to QFT. |
| Gaia §9.4 (garbled binaries, invented γ range, lens numbers that didn't subtract) | Mostly doesn't hold up | **Dropped entirely.** No Gaia, no lens arithmetic in v9.3. |
| Simulation claims (§9.3, no code) | Can't be verified | **Dropped** from v9.3 proper. (The truncated copy still sits in the email thread — see completeness note.) |
| GR benchmarks (GPS, Mercury, bending) via inserted GR formula | Partly (right numbers, borrowed reason) | **Kept, but now honestly framed** as 1PN equivalence of a named prior formalism (Gordon/Dicke/Puthoff now cited). |
| Galaxy rotation without dark matter | Doesn't hold up as a prediction | **Demoted to [EXPLORATORY]**, credited to MOND/Chae, with the Bullet Cluster + CMB admitted as unsolved hurdles (§7.3). Night-and-day more honest. |
| Prior art uncredited (Volovik, river model, Gordon…) | — | **Partly fixed.** Gordon 1923, Dicke 1957, Puthoff 2002, MOND, Timescape/Wiltshire are now named. Still missing: Yilmaz/Rosen for the exponential metric itself, and any citation of PV's published failures. |

**Did he adopt the v7.6 repair's honesty fixes?** In spirit, largely yes — provenance tags, explicit boundaries, exploratory labels, dropped numerology. Whether he read the repair or Gemini steered him there can't be known from the document. Either way, the direction is the one the repair pointed. Credit where due.

**Are the tags accurate?** Mostly, with systematic slippage detailed in §4 of this report: several [DERIVED] items are definitions or quotations, not derivations; the [QUOTED] tag on the exponential metric (§2.2) quotes Puthoff without naming that it is *not* a solution of Einstein's equations; and §5's header "VERIFIED EXPERIMENTAL BENCHMARKS" overstates two tests (PVLAS, Scharnhorst) that are null limits and an unmeasured prediction, respectively.

---

## 2. Scoreboard — every claim, one line each

| # | Claim (v9.3 section) | Compared against | Verdict |
|---|---|---|---|
| 1 | ε₀, μ₀ values; c₀ = 1/√(ε₀μ₀) = 299,792,458 m/s (§1.1) | CODATA 2022 / SI | HOLDS UP — values right (post-2019 SI: c is exact and ε₀/μ₀ are measured, so this is now a consistency relation, not a definition — a footnote, not an error) |
| 2 | PV lineage: Gordon 1923, Dicke 1957, Puthoff 2002 (§1.2) | Primary papers | HOLDS UP — all three exist and say roughly this; Gordon's optical metric was about moving dielectrics, not gravity — Dicke/Puthoff made that leap |
| 3 | K = exp(2GM/rc²), ε_eff = Kε₀, μ_eff = Kμ₀ (§§1.2, 2.2) | Puthoff 2002; Yilmaz 1958 | HOLDS UP as a transcription — it is exactly Puthoff's K. It is not new, and not Tim's derivation |
| 4 | Coordinate c(r) = c₀/K; local c always c₀; no anisotropy (§1.3) | PV formalism; equivalence principle | PARTLY — standard PV bookkeeping, true *inside* the formalism; presented as if it were evidence for the formalism |
| 5 | Rulers and clocks both rescale as K^(−1/2) (§1.3) | The paper's own metric (§2.2) | PARTLY — clock factor is right; the ruler statement is coordinate-length bookkeeping and is stated loosely enough to mislead |
| 6 | E_crit = 1.323×10¹⁸ V/m; B_crit = 4.414×10⁹ T (§1.4) | Schwinger / CODATA (recomputed) | HOLDS UP — recomputed: 1.3233×10¹⁸ V/m, 4.4140×10⁹ T. Exact |
| 7 | P_vac,crit = m_e⁴c⁵/ħ³ ≈ 1.42×10²⁴ Pa (§1.4) | Field energy density at E_crit (recomputed) | PARTLY — arithmetic exact (1.4218×10²⁴), but the actual EM pressure at E_crit is ε₀E²/2 = 7.75×10²⁴ Pa, 5.5× larger; the printed quantity is a dimensional scale, not the field pressure |
| 8 | Lab magnets perturb K by only ~10⁻²³ (§1.4) | Euler–Heisenberg scale (recomputed) | PARTLY — right order of magnitude for index shifts at tesla fields (~10⁻²³–10⁻²⁴); the stated route (pressure ratio vs P_vac,crit) gives ~10⁻¹⁸, so the number is right for the wrong stated reason |
| 9 | Nuclear-surface fields ~10²¹ V/m exceed E_crit (§§1.4, 3.2) | Point-charge surface fields (recomputed) | HOLDS UP — Pb/U/Yb surfaces recompute to ~2.1–2.4×10²¹ V/m, ~1,600–1,800× E_crit. The Yb figure 2.26×10²¹ is a fair estimate |
| 10 | Action S_eff = Einstein–Hilbert + Maxwell + L_EH + matter, no double-counting (§2.1) | Standard GR+QED effective action | HOLDS UP — this is the textbook action. Correct — and it *is* GR+QED, so anything derived from it is GR+QED |
| 11 | g₀₀ expansion matches Schwarzschild through 1PN (§2.5) | Schwarzschild in isotropic coords (recomputed) | HOLDS UP — g₀₀ agrees through U² (1 − 2U + 2U²); PPN β = γ = 1. True |
| 12 | "Exact equivalence to 1PN GR" as a framework claim (§2.5 title) | 2PN / strong field / radiation | PARTLY — true at 1PN by construction; the exponential metric diverges at 2PN (g_ij coefficient 2 vs GR's 3/2), has no horizon, ISCO at 5.24 vs 6 GM/c², and PV radiates at 2/3 GR power (see §3.1 of this report) |
| 13 | K_total = K_grav + ΔK_QED − [π²ħ/(360 c d⁴)]·G_geom (§2.3) | Dimensional analysis (recomputed) | DOESN'T HOLD UP — ħ/(c·d⁴) has units of kg/m³ (density). A density cannot be subtracted from the dimensionless K unless G_geom carries units that are never defined. The equation as printed is not a valid equation |
| 14 | Weak-field ΔK_QED quadratic formula (§2.3) | Euler–Heisenberg Lagrangian | PARTLY — same structure and ballpark as EH (its own value at 2.5 T recomputes to 8.3×10⁻²⁴ vs the 2.5×10⁻²³ birefringence it is compared to), but EH gives *two* indices (birefringence); a scalar ΔK is a different physical quantity (see #28) |
| 15 | Strong-field ΔK_QED ~ (α/3π)·ln(E/E_crit), "Uehling saturation," ~10⁻³ (§2.3) | Uehling potential; running of α; strong-field EH | DOESN'T HOLD UP — Uehling is a short-range potential correction with coefficient 2α/3π and log of *distance*, ln(1/m_e r), dying as e^(−2m_e r). The (α/3π)ln(Q²/m²) form is the running coupling. Neither is a refractive index, and a pure E > E_crit field pair-produces — there is no static saturated-index regime. The paper's own formula also gives 5.8×10⁻³ at its Yb field, not ~10⁻³ |
| 16 | "Matches Lamb shifts and heavy-ion spectroscopy to full QED precision" (§2.3) | QED spectroscopy | DOESN'T HOLD UP as stated — standard QED (including the real Uehling term) does this; no calculation from K_total is shown, and K_total adds nothing to it |
| 17 | P_local/P₀ = 1/K_grav (§2.4) | — | CAN'T BE VERIFIED — a definition, tagged [DERIVED]. Nothing is derived; a ratio is named "pressure" with no P₀ ever given a value |
| 18 | Clock rate τ = t₀·exp(−GM/rc²); g = −(c²/2)∇ln K = −GM/r² (§2.4) | The metric in §2.2 | HOLDS UP — these do follow from the stated metric (weak field). Correct algebra on a borrowed metric |
| 19 | SM fields couple minimally to g_uv(K); Lorentz invariance preserved (§3.1) | QFT in curved spacetime | HOLDS UP as a statement of standard minimal coupling — again, standard physics restated |
| 20 | Casimir pressure F/A = −π²ħc/(240 d⁴) (§3.2) | Casimir 1948 | HOLDS UP — exact standard formula |
| 21 | ΔK_grav per nucleon ~10⁻³⁹ at atomic scale (§3.2) | Recomputed 2GM/rc² | DOESN'T HOLD UP — at the stated atomic scale (10⁻¹⁰ m) the value is ~2.5×10⁻⁴⁴, off by ~10⁵; 10⁻³⁹ is the value near 10⁻¹⁵ m. Wrong by about five orders of magnitude at its own stated scale |
| 22 | Rules 1–3: conduction bands, inner-shell ferromagnetism, Bethe–Slater (§4.1) | Condensed-matter textbooks | PARTLY — correct qualitative textbook summary; Bethe–Slater is a 1930s heuristic schematic, not a quantitative criterion, and modern DFT shows its microscopic story is wrong in detail (Mn is also only antiferromagnetic below ~95 K) |
| 23 | Electron configurations: Fe 3d⁶4s², Cu 3d¹⁰4s¹, Nd 4f⁴6s², Gd 4f⁷5d¹6s², Si 3s²3p² (§4.2) | NIST | HOLDS UP — all five configurations correct |
| 24 | Fe: "4 unpaired 3d spins generate 4 μ_B" (§4.2) | Measured metallic Fe moment | DOESN'T HOLD UP for the metal being described — free-atom spin-only is 4 μ_B (effective 4.90 μ_B), but iron *metal* measures ≈2.22 μ_B/atom (itinerant band magnetism). Wrong by ~80% in the very material used as the benchmark |
| 25 | Cu diamagnetic; Nd/Gd shielded 4f moments; Si semiconductor; polymers insulating (§4.2) | Textbooks | HOLDS UP — qualitatively correct standard descriptions (Si gap, unquoted, is 1.12 eV) |
| 26 | Cooper pairs, Meissner effect, London depth ~50–500 nm, Type I vs II (§4.3) | BCS / London theory | HOLDS UP — standard and broadly accurate (typical λ_L 20–100 nm for many materials, up to ~500 nm near T_c/cuprates; range is generous but not wrong) |
| 27 | London moment B = −(2m_e/e)·ω (§4.3) | London/Tate experiments | HOLDS UP — coefficient and sign correct (with e the signed electron charge); a real, measured effect |
| 28 | PVLAS: Δn = (12±17)×10⁻²³ at 2.5 T; QED predicts 2.5×10⁻²³ (§5.2, Test 1) | PVLAS final paper (Ejlli et al. 2020) | HOLDS UP as numbers — quoted *exactly*, including the QED value (recomputed from EH: 2.48×10⁻²³). One of the paper's best citations |
| 29 | "Weak-field term in K_total reproduces ΔK ~ 2.5×10⁻²³" (§5.2, Test 1) | Euler–Heisenberg birefringence | DOESN'T HOLD UP — Δn is a *difference* between two polarizations. A single scalar K shifts both polarizations together and predicts Δn = 0. Getting a similar-sized number for the mean shift does not reproduce birefringence. Also note PVLAS is a null limit: its error bar is ~7× the QED signal — nothing was detected |
| 30 | GPS +38.6 μs/day; deflection 1.75″; Mercury 42.98″/cy (§5.1) | GR / operations data | HOLDS UP as values — all three are the correct standard numbers (GPS: +45.7 GR − 7.2 SR ≈ +38.5–38.6). They follow from any β = γ = 1 metric, including GR itself — a consistency check, not a discriminating test |
| 31 | Shapiro delay reproduced via c(r) = c₀/K (§5.1) | Cassini (γ−1 = (2.1±2.3)×10⁻⁵) | PARTLY — true at 1PN for the same reason as #30; no number is computed in the paper to compare against Cassini |
| 32 | Lorentz invariance < 10⁻¹⁸ "satisfied identically" (§5.1) | Optical-cavity tests | PARTLY — the bound is real (~10⁻¹⁸ reached), and a conformally-rescaled scalar formalism is locally Lorentz-invariant by construction; "satisfied" here means "assumed in the construction," not tested |
| 33 | Tajmar/GP-B/Canterbury: "null anomalous frame-dragging down to 10⁻⁸ rad/s" (§5.2, Test 2) | Graham et al. 2008; Tajmar 2011; GP-B 2011 | DOESN'T HOLD UP as stated — no published bound is stated that way. Canterbury bounded the Tajmar effect to <1/21 of predicted; Tajmar's own group later re-attributed its signals to vibration artifacts; GP-B *detected* Earth's GR frame-dragging (−37.2±7.2 mas/yr ≈ 6×10⁻¹⁵ rad/s), a different effect seven orders smaller than 10⁻⁸ rad/s. The underlying moral (no confirmed superconductor gravity anomaly) is right; the sentence is a garble of three different results |
| 34 | Casimir pressure "verified to <1%" (§5.2, Test 3) | Lamoreaux 1997; Mohideen & Roy 1998 | PARTLY — Mohideen reached ~1% at the smallest separations; Lamoreaux was ~5%. "~1% in the best experiments" is fair; blanket "<1%" overstates it |
| 35 | Scharnhorst shift at d = 1 nm: ΔK ~ −1.6×10⁻²⁴ (§5.2, Test 3) | Scharnhorst formula (recomputed) | DOESN'T HOLD UP — the primary formula gives δc/c ≈ 1.6×10⁻²⁰ at 1 nm. The value 1.6×10⁻²⁴ is the shift at **d = 10 nm**. Off by 10⁴ (or the gap is off by 10×). And the effect has *never been measured* at any gap — it is a phase-velocity prediction, not a benchmark |
| 36 | K_total's −d⁻⁴ Casimir term "directly captures" the Scharnhorst shift (§5.2, Test 3) | §§2.3, and #13/#35 | DOESN'T HOLD UP — the term is dimensionally invalid (#13), and the Scharnhorst shift scales as α²(λ̄_e/d)⁴ with a specific QED coefficient — it does not follow from inserting a Casimir-pressure-like term into K |
| 37 | Yb King plot: 240σ nonlinearity + 4.3σ second source (§5.2, Test 4) | Hur et al., PRL 128, 163201 (2022) | HOLDS UP as numbers — quoted exactly from the MIT paper. Correct citation |
| 38 | Yb residual is a "prime research target" for the ΔK_QED log term (§5.2, Test 4) | Hur et al. 2022; Door et al. 2025 (PTB) | CAN'T BE VERIFIED — Hur et al. *explain* the 240σ effect with nuclear deformation (Fayans DFT); the 4.3σ second source is unidentified and is used by PTB to *bound* new bosons. No calculation connects a 10⁻³ index shift to an isotope-shift residual. A hope, labeled in the paper as a target — fair as speculation, evidence for nothing yet |
| 39 | §6 boundaries: no horizons/Kerr/waves in scalar metric; Higgs/confinement stay with QFT (§6) | GR/QFT | HOLDS UP — accurate and honest scoping. The best-written section in the paper |
| 40 | Element 120: [Og]8s², non-magnetic alkaline-earth-like conductor (§4.4) | Dirac–Fock predictions | PARTLY — configuration and alkaline-earth character match standard predictions (with the caveat that relativistic 8s stabilization makes it unusually inert). Standard theory's answer, correctly reported |
| 41 | Superactinides Z 124–126: 6–9 parallel unpaired 5g spins, moments exceeding rare earths (§4.4) | Published superheavy calculations | DOESN'T HOLD UP — Dirac–Fock puts the first 5g electron at ~Z = 125–126 with heavy 5g/6f/7d/8p mixing (Z = 125 ≈ 5g^0.8, Z = 126 ≈ 5g^2). There cannot be 6–9 unpaired 5g electrons at Z = 124–126; naive half-filling (5g⁹) needs Z ≳ 133. And no crystal of these elements can exist (single atoms, ms half-lives), so a Bethe–Slater lattice prediction is inapplicable in principle |
| 42 | MOND: v_flat = (GMa₀)^¼, a₀ ~ 1.2×10⁻¹⁰ m/s², EFE (§7.1) | Milgrom; Chae et al. | HOLDS UP as a quotation — formula and a₀ correct (recomputed: 10¹⁰ M☉ → 112 km/s, on the baryonic Tully–Fisher relation). It is MOND's result, labeled [EXPLORATORY] — honest |
| 43 | Timescape void clocks produce measurable ISW shifts (§7.2) | Wiltshire et al. | CAN'T BE VERIFIED as stated — Timescape is a real peer-reviewed minority program (fits SNe comparably to ΛCDM on some samples), but no ISW number is computed here, and Timescape addresses dark *energy*, not dark matter — it does not by itself rescue a no-dark-matter model |
| 44 | Bullet Cluster + CMB peaks remain unresolved hurdles without dark matter (§7.3) | Clowe et al. 2006; Planck | HOLDS UP — true, and honestly stated. Lensing peaks sit on the galaxies, >8σ off the gas holding ~85–90% of the baryons; CMB peak ratios need Ω_c h² = 0.120 vs Ω_b h² = 0.0224 |

**Totals: 44 claims — 16 HOLDS UP · 15 PARTLY · 9 DOESN'T HOLD UP · 4 CAN'T BE VERIFIED.**

Read the totals carefully: of the 16 holds, **15 are quotations or restatements of standard physics** (Schwinger fields, Puthoff's K, the textbook action, NIST configurations, BCS, PVLAS and Hur et al. numbers, GR benchmark values, MOND's formula, and the honest §6/§7.3 scoping). The holds prove Tim (and Gemini) can now *copy and scope* accurately. They do not prove the framework predicts anything.

---

## 3. Section-by-section check

### §1 — Core postulates

**§1.1 Vacuum constants.** ε₀ and μ₀ as printed reproduce c exactly (recomputed). Minor modernization: since the 2019 SI redefinition, c, e, and h are exact defining constants and ε₀/μ₀ are measured quantities — so c = 1/√(ε₀μ₀) is a check, not a definition. **HOLDS UP.**

**§1.2 The PV equivalence.** The lineage is real (Gordon 1923 — optical metric for light in *moving media*, not gravity; Dicke 1957 — gravity as varying ε/μ in flat space, a view Dicke himself superseded with Brans–Dicke; Puthoff 2002 — the modern PV paper). K_total as *defined* here, however, already contains the paper's core sleight of hand: K_grav (a metric function, order 1 + 10⁻⁹ at Earth's surface) is **added** to ΔK_QED (a polarization-dependent QED correction) and a Casimir term, as if three quantities from three different theories were one refractive index. In real PV there is no such sum; in real QED the correction lives in the effective Lagrangian, not the metric. The sum is Tim's construction — and §2.3 shows it was never made consistent. **Lineage HOLDS UP; the combined K_total is examined at #13–16 and fails.**

**§1.3 Coordinate vs local.** Inside PV this bookkeeping is standard: coordinate light speed c/K, proper time dτ = dt/√K, local measurements always giving c₀. True — *of the formalism*. It cannot be evidence *for* the formalism, because GR in isotropic coordinates tells the identical story with different symbols. The ruler claim ("L(r) = L₀·K^(−1/2)") is coordinate length, stated without saying so. **PARTLY.**

**§1.4 Schwinger scale.** E_crit and B_crit recompute exactly. P_vac,crit is the one soft spot: m_e⁴c⁵/ħ³ = 1.42×10²⁴ Pa is a *dimensional* Compton pressure; the actual energy density of an E_crit field is 5.5× larger (7.75×10²⁴ Pa). For an order-of-magnitude "vacuum is stiff" argument either number works, but the paper prints the scale as if it were the field pressure. The "~10⁻²³" lab perturbation is the right ballpark for QED index shifts — reached in the paper by a pressure-ratio argument that actually gives ~10⁻¹⁸. Right answer, wrong road. **Fields HOLDS UP; pressure PARTLY.**

### §2 — Governing equations

**§2.1 The action.** Einstein–Hilbert + Maxwell + Euler–Heisenberg + minimally coupled matter, with the (correct) remark that vacuum polarization belongs in L_EH, not double-counted in T_uv. This is exactly how a GR+QED effective theorist would write it. It is also an admission hiding in plain sight: **vary that action and you get Einstein's equations and QED — full stop.** Nothing PV-specific follows from it, because g_uv(K_grav) is never actually solved from it anywhere in the paper; K is inserted by hand in §2.2. **HOLDS UP as standard physics; contributes nothing new.**

**§2.2 The exponential metric.** ds² = −K⁻¹c²dt² + K·d**x**², K = e^(2U). Correctly transcribed from Puthoff — who took it from the **Yilmaz (1958) / Rosen exponential metric**, a fact v9.3 never mentions. It is *not* a solution of the Einstein equations from §2.1's action. Its g₀₀ matches Schwarzschild-isotropic through U²; its g_ij already departs at U² (coefficient 2 vs 3/2 — recomputed). At the Schwarzschild radius it gives K = e ≈ 2.718 and g₀₀ = −1/e: no horizon, ever. **Transcription HOLDS UP; originality and completeness do not.**

**§2.3 K_total — the paper's only new equation, and it fails three ways.**
(i) *Dimensions:* the Casimir term π²ħ/(360·c·d⁴)·G_geom carries units kg/m³. K is dimensionless. Unless G_geom secretly carries m³/kg (never stated, and then its value would need deriving), the equation adds kilograms-per-cubic-meter to a pure number. In a "rigorous specification," that is disqualifying for the equation as printed. The genuine Casimir *pressure* is π²ħc/(240d⁴) — the paper's term looks like that pressure divided by ~c² with the 240 swapped for 360, i.e., a garbled transcription hardened into a formula.
(ii) *The weak-field QED term* has the right EH shape and lands within a factor ~3 of the birefringence scale — but it defines a single scalar shift where nature has two polarization-dependent indices. See Test 1 (#29).
(iii) *The strong-field "Uehling logarithm"* is three different real things conflated: the Uehling potential (2α/3π, log of distance, exponentially short-ranged), the running of α (α/3π log of momentum scale), and strong-field EH (log growth with polarization-dependent coefficients, plus pair-production instability for E-fields). None of them is a metric index shift, and none "saturates at ~10⁻³" — the paper's own formula evaluated at its own Yb field gives 5.8×10⁻³. **DOESN'T HOLD UP.**

**§2.4 Pressure, clocks, acceleration.** τ = t₀e^(−U) and g = −GM/r² do follow from §2.2's metric — correct algebra. P_local/P₀ = 1/K is a *definition* wearing a [DERIVED] tag: no P₀ value, no equation of state, no derivation. The v7.5 "time is pressure" idea survives here as a label on GR's clock factor. **Algebra HOLDS UP; pressure CAN'T BE VERIFIED (it is a naming, not a result).**

**§2.5 "Exact equivalence to 1PN GR."** The expansion printed is correct, and β = γ = 1 genuinely reproduces every 1PN test. What the section does not say: 1PN equivalence is a *property Puthoff designed in*, the metric is Yilmaz's, and equivalence ends at 1PN (see §3.1 below). **PARTLY — true sentence, incomplete disclosure.**

### §3 — Standard Model interface

**§3.1 Minimal coupling.** Standard QFT-in-curved-spacetime practice, correctly stated. **HOLDS UP** — as a restatement.

**§3.2 Cross-scale bridge.** Einstein's equation quoted correctly; Casimir pressure quoted correctly; de Broglie λ = h/p correct. The per-nucleon ΔK_grav ~10⁻³⁹ is wrong at its stated scale by ~10⁵ (recomputed: ~10⁻⁴⁴ at 10⁻¹⁰ m; ~10⁻³⁹ belongs at femtometer scales, and even there the recomputed value is ~2.5×10⁻³⁹ per proton — the right ballpark only if "atomic scale" silently meant "nuclear scale"). A small number, but this is a paper whose brand is now rigor. **Mostly HOLDS UP; the ΔK figure DOESN'T.**

### §4 — Materials and superconductivity

This is the strangest section to find in a "gravity and matter" unification paper, because it contains no gravity and no new matter theory at all. It is a **textbook tour** — conduction bands, Hund's rules, Bethe–Slater, Bloch walls, BCS pairing, Meissner expulsion, Abrikosov vortices — competently summarized, with the E-shear/B-curl vocabulary pasted on top without changing a single prediction. Graded as a summary: good. Graded as part of a new framework: it does no work. Specifics:

- Configurations (§4.2): all correct per NIST. **HOLDS UP.**
- Iron's moment: the one quantitative materials claim, and it is the *free-atom* number applied to the *metal*. Metallic iron: 2.22 μ_B/atom. Any electrician who has handled a data book has seen 2.2. **DOESN'T HOLD UP.**
- Bethe–Slater (Rule 3): directionally right (Mn on the antiferromagnetic side), but it is a heuristic curve from the 1930s that predicts no numbers; presenting it as a "governing rule" overstates it. **PARTLY.**
- Superconductivity (§4.3): Cooper pairs (spin-0 singlets), Meissner pressure B²/2μ₀, Type I/II distinction, London moment formula — all correct, including the London coefficient 2m_e/e (recomputed: 1.137×10⁻¹¹ T per rad/s). λ_L range is generous at the top end. **HOLDS UP.**
- Superheavies (§4.4): Z = 120 is fine and standard. The 5g prediction is the section's one falsifiable reach — and it fails against the published calculations it never cites (first 5g occupancy ~Z = 125–126 at fractional occupancy ~1–2 electrons, not 6–9 unpaired spins; clean Hund filling is destroyed by 5g/6f/7d/8p near-degeneracy; and a "crystal lattice" of an element made one atom at a time with millisecond half-lives is not a thing that can be ferromagnetic). **[EXPLORATORY] tag noted — but an exploratory prediction still has to be consistent with existing calculations. This one isn't. DOESN'T HOLD UP.**

### §5 — Benchmarks and the four-regime audit

**§5.1 Solar-system benchmarks.** GPS +38.6 μs/day ✓, 1.75″ ✓, 42.98″/cy ✓, Shapiro qualitatively ✓, cavity bound ~10⁻¹⁸ ✓. Every number right. Every number also follows from GR itself and from *any* β = γ = 1 metric — these tests cannot distinguish v9.3 from the GR it re-notates. Calling them "verified benchmarks" of *this framework* is like verifying a photocopy against the original and crediting the copier. **Values HOLD UP; as evidence for the framework, PARTLY at best.**

**§5.2 Test 1 — PVLAS.** The best citation in the paper: (12±17)×10⁻²³ measured, 2.5×10⁻²³ QED — both exact (the QED value recomputed from EH: 2.48×10⁻²³). Two honest caveats the paper skips: PVLAS *detected nothing* (its uncertainty is ~7× the QED signal; it is the world's best *limit*), and the audit's conclusion — that a scalar ΔK "reproduces" a birefringence Δn — is a category error (see #29). A scalar index gives Δn ≡ 0. To reproduce PVLAS's target quantity, K would need to become a tensor (different K for each polarization) — at which point the framework's one-scalar simplicity is gone. **Numbers HOLD UP; the audit conclusion DOESN'T.**

**Test 2 — Tajmar / GP-B / Canterbury.** The moral is right (no confirmed anomalous gravitomagnetism from superconductors) and the history is garbled. Canterbury's ring laser bounded the effect to <1/21 of the Tajmar–de Matos prediction; Tajmar's group itself later traced its signals to vibration artifacts and published limits 10–100× below its original claims; GP-B measured Earth's ordinary GR frame-dragging to 19% — a *detection* of a 6×10⁻¹⁵ rad/s effect, not a "null down to 10⁻⁸ rad/s." No source states a 10⁻⁸ rad/s bound; the number appears to be Tajmar's dimensionless coupling (~10⁻⁸) with units glued on. **DOESN'T HOLD UP as written.**

**Test 3 — Casimir / Scharnhorst.** Casimir pressure: real, ~1% in the best experiments (not blanket <1%). Scharnhorst effect: a real 1990 QED prediction about *phase* velocity between plates (signal velocity stays ≤ c; no causality issue) that has **never been measured**. The paper's number is wrong for its stated geometry: δc/c ≈ 1.6×10⁻²⁰ at d = 1 nm (recomputed from the primary formula, prefactor 11π²/8100·α²·(λ̄_e/d)⁴); 1.6×10⁻²⁴ is the d = 10 nm value. Same mantissa, wrong exponent — the fingerprint of a number copied from a different row of a table. And a 1 nm gap would sit under ~1.3×10⁹ Pa (~13,000 atm) of Casimir pressure; no such light-speed cavity exists. Presenting an unmeasured, misquoted prediction as a passed "audit" test is exactly the v7.5 habit v9.3 was supposed to have outgrown. **DOESN'T HOLD UP.**

**Test 4 — Ytterbium King plot.** Numbers exact (Hur et al. 2022: 240σ nonlinearity, 4.3σ second source). Interpretation inverted: Hur et al. *explain* the 240σ with ordinary nuclear deformation theory — it is a triumph of standard nuclear physics, not an anomaly awaiting a vacuum index. The leftover 4.3σ residual is unidentified; PTB's Door et al. (2025) use this same system to place *limits* on new bosons. v9.3 offers no calculation linking ΔK ~ 10⁻³ to any isotope shift — and note the scale problem: isotope shifts are measured to ~10⁻⁹ relative precision, so a 10⁻³ metric perturbation at the nucleus would not hide in a 4.3σ kink; it would have detonated the entire King plot. Calling this a "prime research target" is permissible speculation; it is not support. **Numbers HOLD UP; the implied support CAN'T BE VERIFIED.**

### §6 — Boundaries

The most honest section Tim has ever shipped. The exponential metric has no horizon (g₀₀ = −1/e at r_s), no rotation, no waves — stated. Higgs, confinement, entanglement handed back to QFT — stated. If v7.5 had contained this section, the first fact-check would have been half as long. **HOLDS UP.** One incompleteness: the boundary list omits the framework's *already-failed* tests — binary-pulsar radiation (next section) belongs in §6 by its own standard.

### §7 — Exploratory cosmology

MOND's law quoted correctly and credited; Chae credited; Timescape credited; the two hardest counterexamples (Bullet Cluster lensing offset, CMB peak ratios) admitted in writing as unresolved. This is v9.3 at its best — and it is worth pausing on what it concedes: on cosmology, the framework offers *other people's* exploratory programs (MOND for galaxies, Timescape for acceleration) that are (a) mutually unrelated, (b) each other's competitors, and (c) in MOND's case still short a relativistic completion that survives the CMB without a dark-matter-like field. §7 is a reading list, not a cosmology. **Quotations HOLD UP; as a framework contribution, there is none to grade.**

---

## 4. The provenance tags, audited

Calvin asked specifically: are the tags accurate? Tag by tag:

- **[QUOTED]** — Mostly earned. §§1.1, 1.4 (fields), 2.1, 3.1, 4.2 (configurations), 4.3, 5.2 (PVLAS and Yb numbers) are genuine quotations of real results, and the numbers survive recomputation. Two abuses: §2.2's [QUOTED] exponential metric quotes Puthoff without disclosing it is Yilmaz's metric and *not* a solution of Einstein's equations — quoting a fringe ansatz under the same tag as CODATA constants launders its status. And §5.1's values are [QUOTED] GR results presented under a "VERIFIED BENCHMARKS" header for *this* framework.
- **[DERIVED]** — The weakest tag. §2.4's clock and acceleration formulas genuinely derive from §2.2 (credit). But P_local/P₀ = 1/K is a definition, §1.3's scalings are restatements of the metric ansatz, and §2.3's K_total — tagged [QUOTED / DERIVED] — is *neither*: nobody quoted has that sum, and it is not derived (it cannot be; it is dimensionally inconsistent). The single most original equation in the paper carries the two most confident tags. That is the tag system failing exactly where it matters.
- **[EFFECTIVE]** — Used fairly in §§1.2/3.2/4.1 for the pressure/refraction language. No complaint, except that §4's E-shear/B-curl vocabulary is tagged as if it were a formalism; it is a relabeling of band theory that changes no prediction.
- **[EXPLORATORY]** — Used honestly in §§4.4 and 7. §7's items are properly hedged. §4.4's 5g prediction shows the tag's limit: [EXPLORATORY] licenses speculation, not contradiction of existing calculations.

**Verdict on the tag system:** a real improvement in intent, ~80% accurate in execution — and inaccurate at the paper's one point of genuine novelty (K_total), which is the one place accuracy was load-bearing.

---

## 5. Prediction head-to-head — the test Tim asked for

Tim's standing test: *put it against the standard model and see which one works best.* v9.3 makes far fewer predictions than v7.5 — most rows are now "reproduces GR/QED by construction." Here is every quantitative confrontation the paper actually enters:

| Quantity / test | Measured / established | GR / SM / ΛCDM | v9.3 | Winner |
|---|---|---|---|---|
| GPS clock offset | +38.5–38.6 μs/day (operational) | Predicts it (GR+SR) | Same number, via β = γ = 1 metric | **Tie on the digit; GR owns the prediction** (any 1PN-correct metric ties) |
| Mercury precession | 42.98″/cy | Predicts it | Same, same reason | **Tie; GR owns it** |
| Light deflection / Shapiro | 1.75″; Cassini γ−1 = (2.1±2.3)×10⁻⁵ | Predicts both | Same at 1PN; no Cassini-level number computed | **Tie at 1PN; GR owns it** |
| Vacuum birefringence Δn (2.5 T) | < ~2.9×10⁻²² (PVLAS limit); QED predicts 2.5×10⁻²³ | QED (EH) predicts the full polarization structure | Scalar K predicts Δn = 0; claims a mean shift of similar size instead | **QED.** v9.3 predicts the wrong observable |
| Scharnhorst shift (1 nm) | Never measured; QED predicts δc/c ≈ 1.6×10⁻²⁰ | QED (Scharnhorst 1990) | Quotes 1.6×10⁻²⁴ (the 10 nm value) | **QED, by 10⁴ on the paper's own chosen example** |
| Lamb shift / heavy-ion spectra | Measured to high precision | Full QED incl. true Uehling term | Claims "full QED precision" via a log formula that is not Uehling; no calculation shown | **QED.** Claim without a computation |
| Binary-pulsar orbital decay (PSR B1913+16) | Matches GR to <1% | GR predicts it | PV radiates 2/3 of GR power (Ibison 2003) — **incompatible**; v9.3 is silent | **GR, decisively.** The framework's foundation fails a test v9.3 never mentions |
| Frame-dragging (Kerr) | GP-B, LAGEOS, LIGO ringdowns | GR predicts and matches | Scalar metric: no frame-dragging exists (§6.1 admits full GR required) | **GR by forfeit** |
| Black-hole horizons / shadows (EHT) | M87*, Sgr A* images consistent with Kerr | GR | Metric has no horizon at all (§6.1 admits) | **GR by forfeit** |
| Fe atomic moment (metal) | 2.22 μ_B/atom | Band theory (Stoner/DFT) reproduces it | States 4 μ_B | **Standard condensed matter** |
| Superheavy 5g magnetism (Z 124–126) | No data possible (single atoms); Dirac–Fock: ~0–2 5g electrons there | Standard atomic theory | 6–9 unpaired 5g spins | **Standard theory** (v9.3 contradicts the calculations) |
| Galaxy rotation | Flat curves; v⁴ ∝ M_b (Tully–Fisher) | MOND predicts the relation; ΛCDM fits with halos | Quotes MOND's formula as [EXPLORATORY] | **MOND/ΛCDM — v9.3 fields no entry of its own** |
| CMB peaks / Bullet Cluster | Planck peak ratios; >8σ lensing offset | ΛCDM fits both | Admitted unsolved hurdles (§7.3) | **ΛCDM, by the paper's own admission** |
| Yb King-plot residual | 4.3σ second source, unidentified | Nuclear DFT explains the 240σ main effect; residual open | Names it a "target"; computes nothing | **Open in the field; v9.3 adds no calculation** |

**Head-to-head summary:** v9.3 wins **zero** rows outright. It ties GR on the 1PN rows with GR's own (via Yilmaz/Puthoff) metric, forfeits the strong-field and radiation rows by its own §6 admission — except the binary-pulsar row, which is worse than a forfeit: the borrowed foundation *actively fails* it and the paper doesn't say so. Its two attempts at new quantitative content (K_total/Scharnhorst, 5g magnetism) both fail on arithmetic/structure. Everything else is quotation.

*Plain English: v7.5 entered 18 races and lost all 18. v9.3 withdrew from most races, tied the ones run on a borrowed track, and lost the two it actually entered.*

---

## 6. Model vs. model

**(a) General Relativity.** Already predicts: every 1PN test *plus* 2PN dynamics, frame-dragging, horizons, gravitational-wave waveforms and radiation reaction (Hulse–Taylor to <1%, LIGO templates, EHT shadows). v9.3 reproduces: the 1PN subset, via a metric chosen to do so. Diverges: 2PN coefficients, ISCO, radiation power (2/3), no Kerr, no horizon. **Data supports GR, including on tests v9.3 omits.**

**(b) Polarizable vacuum (Dicke/Puthoff) itself.** v9.3 *is* PV plus a QED/Casimir add-on and a materials appendix. Against its own parent: PV's author presented K as an engineering ansatz; the published critiques (Ibison 2003: inspiral rate and cosmology failures; the scalar theory's inability to recover Kerr) are the relevant literature, and v9.3 cites none of it. **v9.3 is PV with its obituaries removed.**

**(c) Standard Model / QED.** Already predicts: birefringence with full polarization structure, Lamb shifts, isotope shifts (with nuclear theory), superconductivity (BCS + band theory). v9.3 reproduces: quotations. Diverges: the Uehling conflation, the scalar-birefringence error, Fe's moment, 5g counting. **Data supports the SM/QED on every contested row.**

**(d) MOND.** Already predicts: rotation curves and Tully–Fisher from a₀. v9.3 reproduces: the formula, credited, as exploration. **On galaxies the paper is a MOND book report.**

**(e) ΛCDM.** Already predicts: CMB peaks, BAO, structure, lensing. v9.3 concedes (§7.3) it cannot match the two flagship tests without dark matter. **ΛCDM, by the paper's own scorekeeping.**

**(f) v7.5's superfluid-knot model.** v9.3's relationship to it is repudiation by deletion. Every distinctive v7.5 claim is gone. If Tim still believes the knot picture, v9.3 gives it no support; if he has abandoned it, v9.3 is the abandonment, and he should say so to anyone (Fox News, NPR) who received v7.5.

---

## 7. What would change this verdict

For the record, the experiments/calculations that would move v9.3 from "summary + broken add-on" to "contender":

1. **Fix or withdraw K_total.** Give G_geom dimensions and a derivation, make the QED term polarization-dependent (a tensor K), and derive the Scharnhorst coefficient from it. As printed, the equation cannot be repaired by interpretation — it has to be rewritten.
2. **Confront the binary pulsar.** Any PV-based framework must compute its radiation reaction for PSR B1913+16 and face the 2/3-power result. Silence on a <1%-precision test that your foundation fails is the loudest statement in the paper.
3. **One discriminating number.** A single place where v9.3 and GR/QED differ at measurable precision, computed *before* looking at the answer — e.g., a 2PN quantity (where the exponential metric genuinely differs: g_ij coefficient 2 vs 3/2) worked out to an observable. Right now the framework is constructed to be indistinguishable where it's right and absent where it would differ.
4. **Do the Yb calculation or drop the implication.** Compute an isotope shift from the proposed ΔK term and compare to Hur/Door data — including the scale check (why a 10⁻³ nuclear perturbation leaves only a 4.3σ residue).
5. **Correct the errata:** Fe 2.22 μ_B; Scharnhorst at 10 nm, unmeasured; PVLAS as a limit, not a reproduction; Tajmar sentence rewritten from the sources; ΔK per nucleon rescaled; P_vac,crit relabeled as a dimensional scale.

---

## 8. My honest opinion (asked for, given straight)

Squirrel asked for findings *and* opinions, expert level, no sugar either direction. Here it is.

**Tim got better at the parts of science that are about honesty, and no better at the parts that are about calculation.** v9.3's tags, boundaries, credits, and caveats would not embarrass a real review article. Whoever — Tim, Gemini, or both — absorbed the v7.5 lesson that *claiming less, accurately* beats *claiming everything, wrongly*. That is genuine progress, and if Tim takes one thing from this report, it should be that the progress is noticed and credited.

But a framework is not its caveats. Strip the quotations and v9.3's original content is: one combined-K equation that fails dimensional analysis, one misidentified logarithm, one misquoted Scharnhorst number, one wrong iron moment, one impossible superheavy prediction, and one garbled Tajmar sentence. Every one of those failures is in the *new* material. The pattern from v7.5 is unchanged at the core: **Gemini (or Tim with Gemini) writes fluently at the frontier and does not check the arithmetic, the units, or the source table** — 1.6×10⁻²⁴ is 1.6×10⁻²⁰ with the exponent miscopied from the next row, and nobody in the loop caught it, because nobody in the loop recomputed anything. That is what this report is for.

The deeper problem is the foundation choice. PV is not an unjustly ignored equivalent of GR; it is a scalar ansatz that was examined, found to fail rotation, radiation, and cosmology, and set aside — by a literature v9.3 does not cite. Building "Version 9.3" on Puthoff without mentioning Ibison is like building on phlogiston without mentioning oxygen. The §6 boundary section shows Tim now knows how to disclose limits. §6 is incomplete until the binary pulsar is in it.

If Tim wants a project that could actually earn a physicist's respect, it is sitting in his own §5.2 Test 4 and §7: pick *one* open residual (the Yb second source is a fine choice), learn the actual calculation (King-plot theory, field-shift vs mass-shift decomposition), and publish a number that can lose. One falsifiable number, computed carefully, is worth more than nine versions of a framework. He clearly has the stamina. v9.3 proves he now has most of the honesty. The arithmetic discipline is the remaining gap — and it is closable.

**Final score: v9.3 — 16 holds up, 15 partly, 9 doesn't hold up, 4 can't verify (of 44).** Better than v7.5 on every axis except ambition. It does not solve all problems. It does not beat the Standard Model, GR, or ΛCDM on any row. What it does — summarizing known physics mostly accurately, crediting most of its sources, and admitting most of its limits — is the first version that reads like the *beginning* of science instead of a claim to have finished it.

— *Report ends. Methods: full-text read of v9.3 as forwarded Dec 14, 2026; independent recomputation (computations.py/.txt, preserved with this report); primary sources below.*

---

## Sources

- CODATA 2022 fundamental constants (NIST) — α, ε₀, μ₀, Schwinger scales.
- Puthoff, H. E., "Polarizable-Vacuum (PV) Approach to General Relativity," *Found. Phys.* 32, 927 (2002); arXiv:gr-qc/9909037.
- Dicke, R. H., "Gravitation without a principle of equivalence," *Rev. Mod. Phys.* 29, 363 (1957); Gordon, W., *Ann. Phys.* 72, 421 (1923).
- Yilmaz–Rosen exponential metric; PV comparisons: arXiv:gr-qc/9801036; arXiv:1507.07809; Schwarzschild in isotropic coordinates: arXiv:2406.07319.
- Ibison, M., PV gravitational-wave / cosmology critique (2003): arXiv:astro-ph/0302273 — PV inspiral radiation at 2/3 GR power vs PSR B1913+16.
- Euler–Heisenberg birefringence: Δn = (α/30π)(B/B_crit)²; arXiv:0805.3036; arXiv:hep-ph/9806417.
- Uehling potential (coefficient 2α/3π, ln(1/m_e r), exponential range): *Eur. Phys. J. C* (2025), Springer; standard QED texts.
- Strong-field EH / Schwinger pair production: arXiv:1903.06998.
- PVLAS final: Ejlli et al., *Phys. Rept.* (2020); arXiv:2005.12913 — Δn = (12±17)×10⁻²³ at 2.5 T; QED 2.5×10⁻²³.
- Scharnhorst effect: Scharnhorst (1990); Barton & Scharnhorst (1993); review formula δc/c = (11π²/8100)α²(λ̄_e/d)⁴: arXiv:1901.04754.
- Casimir verification: Lamoreaux, *PRL* (1997) ~5%; Mohideen & Roy, *PRL* (1998) ~1%.
- Yb King plot: Counts et al., *PRL* 125, 123002 (2020), arXiv:2004.11383; Hur et al., *PRL* 128, 163201 (2022), arXiv:2201.03578 (240σ, Fayans-DFT explanation, 4.3σ second source); Door et al., *PRL* 134, 063002 (2025), arXiv:2403.07792.
- Tajmar anomaly & retraction: arXiv:0707.3806; Graham et al. (Canterbury), *Physica C* 468, 383 (2008) — <1/21 of predicted; GP-B final: *PRL* 106, 221101 (2011), arXiv:1105.3456 — frame-dragging −37.2±7.2 mas/yr.
- London moment: B = −(2m_e/e)ω; arXiv:1808.02857. Fe moment 2.22 μ_B; NIST atomic data for configurations.
- Bethe–Slater revisited: Kübler et al., *Sci. Rep.* (2017).
- Superheavy configurations (5g onset ~Z = 125–126, level mixing): RSC *Phys. Chem. Chem. Phys.* (2011) review; Fricke/Mann Dirac–Fock systematics.
- GPS relativity (+45.7/−7.2 ≈ +38.6 μs/day); Mercury 42.98″/cy; Cassini γ bound — standard references as cited in computations.
- Wide binaries / MOND EFE: Chae (2023) γ = 1.43±0.06; Banik et al. (2024); 2026 re-analysis γ = 1.05 [1.04, 1.07], arXiv:2608.24556.
- Bullet Cluster: Clowe et al. (2006), >8σ lensing–gas offset. Planck: Ω_c h² = 0.1200, Ω_b h² = 0.02237.
- Timescape: Wiltshire; Dam, Heinesen & Wiltshire, *MNRAS* (2017), arXiv:1706.07236.
