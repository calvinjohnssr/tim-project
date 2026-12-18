# The NASA & CERN Data Benchmark

**Purpose (Calvin's instruction, Dec 16, 2026):** "I had it check with NASA and CERN data to see if it predicted correctly. If you're not using that data set study it and add it to this project." This document is that study. It inventories the actual NASA-side and CERN-side datasets relevant to Tim Reynolds' UDO-EFT framework, states their published headline measurements from primary sources, and scores the contenders against them head-to-head — with every model number tagged as what it actually is: a **prediction**, a **fit**, an **input**, or **no statement**. That tagging is the document's whole point, because the recurring failure mode in this series is a fitted or inserted number presented as a prediction that "matches NASA/CERN data."

**Contenders scored:** the Standard Model / ΛCDM (the currently used models of physics); Tim's framework at its latest filed state (v21.3 handbook + v21.9 abstract, per `~/workspace/friend-paper-v213/report.md` and `~/workspace/friend-paper-neon/report-series-context.md`); and this project's own repaired model (Model v2 + Algorithm v2), scored by the same rules — it does not get gentler treatment.

**A note on labels:** "NASA-side" and "CERN-side" are Calvin's shorthand, kept for his use. Precision matters in this document: Planck, ACT, JWST, and Chandra are space/observatory programs (ESA/NASA/NSF/DOE mixes); DESI is a DOE ground survey; Super-Kamiokande is the Kamioka Observatory in Japan — **not NASA and not CERN** — and is labeled as such wherever it appears.

---

## 1. Dataset inventory — NASA-side / space & ground astrophysics

### 1.1 Planck 2018 (ESA/NASA) — the CMB reference
Planck Collaboration, A&A 641, A6 (2020), arXiv:1807.06209. Base ΛCDM, TT,TE,EE+lowE+lensing, 68% CL:

| Quantity | Value |
|---|---|
| Ω_b h² | 0.02237 ± 0.00015 |
| Ω_c h² | 0.1200 ± 0.0012 |
| 100θ* | 1.0411 ± 0.0003 (100θ_MC = 1.04092 ± 0.00031 is a different, derived quantity — do not mix them) |
| τ | 0.054 ± 0.007 |
| n_s | 0.9649 ± 0.0042 |
| H₀ | 67.36 ± 0.54 km/s/Mpc |
| Ω_m | 0.3153 ± 0.0073 |
| Ω_Λ | 0.6847 ± 0.0073 |
| σ₈ | 0.811 ± 0.006 |
| S₈ | 0.832 ± 0.013 |
| Σm_ν | < 0.24 eV (95%, Planck alone); < 0.12 eV (95%, Planck+BAO) |

Planck lensing (A&A 641, A8 (2020), arXiv:1807.06210): lensing detected at 40σ; lensing alone publishes σ₈Ω_m^0.25 = 0.589 ± 0.020 (**not** an S₈ — A8 prints no standalone lensing S₈); lensing+BAO: σ₈ = 0.811 ± 0.019, H₀ = 67.9 ⁺¹·²₋₁·₃.

### 1.2 ACT DR6 (ground, NSF/DOE)
Louis et al., JCAP 11 (2025) 062, arXiv:2503.14452 (P-ACT + lensing + DESI BAO): with DESI DR2, **H₀ = 68.43 ± 0.27**, σ₈ = 0.813 ± 0.005, n_s = 0.974 ± 0.003 (with DR1: H₀ = 68.22 ± 0.36). ACT lensing (Madhavacheril et al., ApJ 962, 113 (2024)): lensing+BAO+BBN S₈ = 0.840 ± 0.028; ACT+Planck lensing S₈ = 0.831 ± 0.023. The early-universe H₀ position is now 67.4 (Planck) to 68.4 (ACT+DESI) — the early/late dispute is with the local ladder, not within the CMB.

### 1.3 WMAP (NASA, legacy)
Hinshaw et al., ApJS 208, 19 (2013): nine-year combined H₀ = 69.32 ± 0.80, Ω_m = 0.2865 ⁺⁰·⁰⁰⁹⁶₋₀·₀₀₉₅. Historical anchor only; superseded by Planck/ACT in every scored use.

### 1.4 The local distance ladder (HST / JWST)
- SH0ES (Riess et al., ApJL 934, L7 (2022), arXiv:2112.04510): **H₀ = 73.04 ± 1.04** — 5σ from Planck.
- CCHP (Freedman et al., ApJ 985, 203 (2025), arXiv:2408.06153): published adopted TRGB value **H₀ = 70.39 ± 1.22 (stat) ± 1.33 (sys) ± 0.70 (SN)**; JWST-only TRGB 68.81, JAGB 67.80. (The often-quoted 69.85 was the 2024 preliminary number, not the published one.) The local ladder itself now spans 68.8–73.0 depending on indicator — any model claiming to "resolve the Hubble tension" must state which local measurement it is matching.

### 1.5 JWST early galaxies (NASA/ESA/CSA)
What JWST actually established, from the primary literature:
- Labbé et al., Nature 616, 266 (2023): six photometric candidates with M* > 10¹⁰ M⊙ at z ≈ 7.4–9.1. Follow-up moved the extreme cases down — e.g. ID 13050 is a dust-reddened broad-line AGN at z = 5.62, not a z ≈ 8.1 galaxy; RUBIES (Wang et al. 2024, arXiv:2405.01473) finds stellar masses spanning 10⁹–10¹¹ M⊙ once AGN contributions are included.
- Boylan-Kolchin, Nat. Astron. 7, 731 (2023): the most massive candidates sit at the very edge of the ΛCDM baryon-reservoir limit — framed as unresolved (formation physics vs cosmology), not a falsification.
- Chworowsky et al., AJ 168, 113 (2024) (CEERS): excess over a constant-efficiency model, explicitly "not in tension with modern cosmology." Weibel et al., MNRAS 533, 1808 (2024) (>30,000 galaxies): stellar mass functions at z ~ 4–9 "broadly consistent with existing literature."
- Carnall et al., Nature 619, 716 (2023): GS-9209, spectroscopically confirmed at z = 4.658, M* = (3.8 ± 0.2)×10¹⁰ M⊙, quenched by z ≈ 6.5 — demanding for galaxy-formation models, not a halo-abundance violation.
- **Bottom line:** abundances above pre-JWST extrapolations and genuinely rapid early star formation are real; no confirmed population exceeds the ΛCDM halo mass function once AGN/dust/IMF systematics (≳ 0.5 dex) are included. A model claim of the form "JWST requires my collapse time" must be scored against luminosity/mass functions, not against a single collapse-time ratio.

### 1.6 Chandra — the Bullet Cluster (NASA)
- Clowe et al., ApJL 648, L109 (2006), arXiv:astro-ph/0608407: in 1E 0657-56 (z = 0.296), the lensing mass traces the galaxies, not the dominant baryonic plasma — an **8σ spatial offset** between total-mass and baryonic-mass centres, which the authors state "cannot be explained with an alteration of the gravitational force law" without a collisionless mass component.
- Markevitch et al., ApJ 648, 109 (2006): bow shock Mach ≈ 3.0 ± 0.4 (v ≈ 4,700 km/s); the subcluster gas-fraction argument underpins the self-interaction bound usually cited as Randall et al., ApJ 679, 1173 (2008): σ/m ≲ 1.25 cm²/g.
- This is the sharpest single observational obstacle for any no-dark-matter framework: the offset is a *measured map*, not a fitted parameter. Any claimed reproduction must publish its own lensing map against Chandra/XMM mass profiles (see the gap list, §5).

### 1.7 DESI DR2 (DOE ground survey — part of the same empirical set)
DESI Collaboration, arXiv:2503.14738 (2025):
- DESI alone, flat ΛCDM: Ω_m = 0.2975 ± 0.0086.
- w₀–wₐ (CPL): DESI+CMB **(−0.42 ± 0.21, −1.75 ± 0.58)**, 3.1σ over ΛCDM; +Pantheon+ (−0.838 ± 0.055, −0.62), 2.8σ; +Union3 (−0.667, −1.09), 3.8σ; +DES-Y5 (−0.752, −0.86), 4.2σ. (Standing project caveat: this preference is disputed at research level and is supernova-sample-driven; it is recorded here as published, with that flag.)
- Neutrinos (Elbers et al., PRD 112, 083513 (2025), arXiv:2503.14744): **Σm_ν < 0.0642 eV (95%) in ΛCDM; < 0.163 eV (95%) in w₀wₐCDM** — the bound is model-dependent, and quoting the ΛCDM number against a dynamical-DE model is an error this project has flagged in Tim's papers and does not commit itself.

### 1.8 Weak lensing S₈ (ground)
- KiDS-Legacy (Wright et al., A&A 703, A158 (2025), arXiv:2503.19441): **S₈ = 0.815 ⁺⁰·⁰¹⁶₋₀·₀₂₁** — 0.73σ from Planck; the old lensing–CMB S₈ tension has largely dissolved.
- DES Y6 (DES Collab., arXiv:2601.14559, accepted PRD): 3×2pt **S₈ = 0.789 ± 0.012**, Ω_m = 0.333 ⁺⁰·⁰²³₋₀·₀₂₈.
- Current landscape: Planck 0.832 ± 0.013 · ACT lensing 0.831–0.840 · KiDS-Legacy 0.815 · DES Y6 0.789. A model S₈ anywhere in 0.79–0.83 is consistent with *something*; the discriminating power now lives in the joint fit, not in any single survey.

### 1.9 SPARC / the radial acceleration relation (ground)
McGaugh, Lelli & Schombert, PRL 117, 201101 (2016), arXiv:1609.05917: 2,693 points, 153 galaxies; **a₀ ≡ g† = (1.20 ± 0.02 rand ± 0.24 sys) × 10⁻¹⁰ m/s²**; **raw observed scatter 0.13 dex**. Li et al., A&A 615, A3 (2018), arXiv:1803.00022: after marginalizing mass-to-light, distance, and inclination per galaxy, residual scatter **0.057 dex**. These are different statistics: 0.13 dex is what the data show; 0.057 dex is what the best per-galaxy fits achieve. Any claimed scatter below 0.057 dex with *zero* free parameters is below every published floor and requires published residuals to be believed.

### 1.10 Super-Kamiokande (Kamioka Observatory, Japan — NOT NASA, NOT CERN)
Super-K Collaboration (Takenaka et al.), PRD 102, 112011 (2020), arXiv:2010.16098: 450 kton·yr, no candidates: **τ/B(p → e⁺π⁰) > 2.4 × 10³⁴ yr (90% CL)**; p → μ⁺π⁰ > 1.6 × 10³⁴ yr. This is the binding empirical fact for any unification scale near 10¹⁴ GeV: Pati-Salam leptoquark gauge bosons at M₀ mediate proton decay through dimension-6 operators unless a selection rule forbids them.

---

## 2. Dataset inventory — CERN-side (LHC / PDG)

PDG edition throughout: Navas et al., PRD 110, 030001 (2024) + 2025 web update.

### 2.1 The Higgs sector
- **m_H = 125.20 ± 0.11 GeV** (PDG 2024). Note, for fairness in §3: the Standard Model does not predict this number either — it is an SM input. What the SM does supply is every Higgs *rate* once m_H is given.
- Signal strength: ATLAS Run 2 μ = 1.05 ± 0.06 (Nature 607 (2022) 52, arXiv:2207.00092); CMS Run 2 μ = 1.002 ± 0.057 (Nature 607 (2022) 60, arXiv:2207.00043); PDG-quoted combined 1.03 ± 0.04. Couplings: ATLAS κ_V = 1.035 ± 0.031, κ_F = 0.95 ± 0.05; CMS modifiers within ~10% of 1.
- Self-coupling: ATLAS+CMS HH combination (PRL 137 (2026) 131803): **−0.71 < κ_λ < 6.1** (95% CL), μ_HH = 0.8 ⁺⁰·⁹₋₀·₇. The vacuum-stability-relevant statement: the measured m_H and m_t place the SM vacuum in the metastable region with λ crossing zero near 10¹⁰–10¹² GeV (established literature, restated in this project's PhD references); a framework claiming to *fix* vacuum stability must show its β-functions, not assert a fixed point.

### 2.2 Resonance searches (see §4 for the full treatment)
- ATLAS semileptonic diboson, 139 fb⁻¹, 13 TeV (EPJC 80 (2020) 1165, arXiv:2004.14636): VBF-production 95% CL limits on σ×BR run from pb-scale at 300 GeV to **0.35 fb (W′→WZ) / 0.25 fb (Z′→WW) at 4 TeV**, 0.23 fb (radion→VV) at 5 TeV. At 1.8 TeV the paper publishes curves, not tables; log–log interpolation between the endpoints gives **σ×BR ≲ 3.5–4.4 fb at 1.8 TeV (± ~50%)**.
- ATLAS heavy-resonance combination (arXiv:2402.10607): HVT exclusions 5.8 TeV (weakly coupled) / 4.4 TeV (strongly coupled), but for **pure VBF production (Model C) only 0.4 TeV** (1.0 / 1.5 TeV at g_H = 3 / 6). CMS combination (arXiv:2601.12583): 5.5 / 4.8 TeV, VBF up to 2.0 TeV for its benchmark couplings — benchmark-dependent, and the only VBF statement crossing 1.8226 TeV.
- Z′→ℓℓ (sequential SM): 5.1 TeV (ATLAS Run 2, PLB 796, 68, arXiv:1903.06248); 5.5 TeV in the newest Run 2+3 combination. Excited quarks q* → jj: 6.7 TeV.

### 2.3 Mono-jet / mono-X (ATLAS, PRD 103, 112006, arXiv:2102.10874)
- Axial-vector DM mediator (g_q = 0.25, g_χ = 1): excluded up to **2.1 TeV**; pseudoscalar to 376 GeV.
- ADD extra dimensions: **M_D > 11.2 TeV (n = 2), M_D > 5.9 TeV (n = 6)**. (This is the result that excluded the flat-ADD bridge in this project's earlier rounds: a 1.85 TeV fundamental scale at n = 6 is ruled out by ~3×.)
- Disformal coupling: M below **1.2 TeV excluded at 95% CL for g* ≥ 3.5** (no sensitivity for g* ≤ 1.8) — the bound this project quotes as "≳1.2 TeV," correct only with the coupling condition attached.

### 2.4 Leptoquarks / Pati-Salam remnants
Scalar LQ pair production (BR = 1): ATLAS 1.8 TeV (e-channel), 1.7 TeV (μ) (JHEP 10 (2020) 112, arXiv:2006.05872); CMS up to 1810 GeV scalar, 2120–2460 GeV vector (PRD 109, 112003, arXiv:2402.08668). These constrain TeV-scale remnants only. **No direct limit touches Pati-Salam gauge bosons at M₀ = 7.878 × 10¹³ GeV** — ten orders of magnitude above the LHC centre-of-mass energy (13 TeV Run 2, 13.6 TeV Run 3, 14 TeV HL-LHC design). At that scale the only empirical handles are proton decay (§1.10) and low-energy precision data — which is why the proton-decay item, not any collider search, is the binding CERN-adjacent test of Tim's M₀.

### 2.5 PDG compiled values Tim's papers touch
- α_s(m_Z) = **0.1180 ± 0.0009**; 1/α(m_Z) ≈ 127.95; the GUT-normalized inverses at m_Z are α₁⁻¹ = 59.02, α₂⁻¹ = 29.58, α₃⁻¹ = 8.47 (derived from α⁻¹ and sin²θ_W = 0.23122 — any paper "predicting" (59.0, 29.6, 8.47) is reproducing this derived set, and the audit question is always what its coefficients cost).
- CKM (PDG §12): direct |V_us| = 0.22431 ± 0.00085, |V_ub| = 0.00382 ± 0.00020; global-fit |V_us| = 0.22501 ± 0.00068, |V_cb| = 0.04183, |V_ub| = 0.003732. Direct and global-fit sets must not be mixed in one comparison.
- m_t = 172.57 ± 0.29 GeV (direct); m_Z = 91.1876 ± 0.0021 GeV; m_W = 80.3692 ± 0.0133 GeV; v = 246.22 GeV.

---

## 3. Head-to-head: measured vs SM/ΛCDM vs Tim v21.x vs the project model

Tags: **PREDICTION** = computed from the framework's equations without using the datum; **FIT** = a parameter was adjusted to the datum; **INPUT** = the datum (or its floor/central value) inserted; **NO STATEMENT** = the framework does not address the quantity. A "match" earns credit in proportion to the tag: prediction > fit > input.

| # | Quantity (measured) | SM / ΛCDM | Tim v21.x | Project model (Model v2 / Alg. v2) |
|---|---|---|---|---|
| 1 | 100θ* = 1.0411 ± 0.0003 (Planck) | Fitted within ΛCDM to 1.0411 (the CMB fit itself) | 1.04110 "to 0.00σ" — **FIT**: n_dis amplitude chosen so θ* lands on the central value; handbook and abstract use different n_dis coefficients (1.00613 vs 1.00462 at z*) | l_A = 301.36 vs 301.471 ± 0.09 published — **PREDICTION** at distance-prior level, inside machinery systematics; R = 1.7381 vs 1.7502 ± 0.0046 — the model's named deficit (§3.1) |
| 2 | Ω_m: 0.3153 ± 0.0073 (Planck); 0.2975 ± 0.0086 (DESI alone) | The measurements themselves | 0.31347 — **INPUT-built**: exact sum of inserted components (ω_A,stiff typed into the .ini) | Best-fit Ω_m = 0.320 with Ω_m floated — **FIT** (declared as such) |
| 3 | H₀ (early): 67.36 ± 0.54 (Planck); 68.43 ± 0.27 (ACT+DESI) | ΛCDM inference | 67.40 used as the base of the boost — **INPUT** | H₀ = 67.4 fixed in Algorithm v2 scoring — **INPUT** (declared) |
| 4 | H₀ (local): 73.04 ± 1.04 (SH0ES); 70.39 (CCHP TRGB) | ΛCDM has no local-boost mechanism — the tension is the SM's open problem | 72.81 — **FIT**: γ_dis is a two-parameter function reverse-engineered to turn 67.40 into 72.81; code implements it as a global low-z H overwrite, not the abstract's directional effect; no SNe/BAO imprint test at z < 0.15 shown | **NO STATEMENT** — the project model does not address the local ladder and does not claim to |
| 5 | S₈: 0.832 ± 0.013 (Planck); 0.815 (KiDS); 0.789 ± 0.012 (DES Y6) | Planck ΛCDM inference 0.832 | "0.7568–0.7998" — **NO STATEMENT** in effect: a range spanning the measurements, no growth output behind it | **0.786 — PREDICTION** (computed from the action; braiding lever shown negligible, suppression background-driven), anchored to Planck σ₈ at z = 3, landing on DES Y6; Algorithm v2's floating-Ω_m convention gives 0.825 — both reported with anchors, not interchangeable |
| 6 | w₀, wₐ: (−0.42 ± 0.21, −1.75 ± 0.58) DESI+CMB; (−0.838, −0.62) +Pantheon+ | ΛCDM point (−1, 0) is 2.8–4.2σ from the joint centrals (disputed, SN-driven) | (−0.9083, −0.1553) — **PREDICTION** (his solver's trajectory): inside the thawing band, but 2.3σ / 2.8σ (1-D) from the DESI+CMB centrals; "tracks DESI" not established | Trajectory CPL-equivalent (−0.8465, −0.2098) — **PREDICTION**, same class position; joint-score deficit vs DESI-CPL concentrated in CMB R (row 1) |
| 7 | Expansion-history joint score (this project's instrument: DESI BAO 13 + Planck (R, l_A) + Pantheon+ 9 bins + fσ₈ 4 = 28 pts) | ΛCDM total χ² = 57.0 (last; driven by SN shape 37.5/9) | v11.6 trajectory χ² = 35.3 (v21.x uses the same trajectory); his own quoted DESI χ² = 11.76 comes with no per-bin table and two different observable counts — **unscored as published** | Project model χ² = 34.7; DESI-CPL 29.8 leads. Tim's model and the project model are statistically indistinguishable (Δχ² = 0.6) |
| 8 | Σm_ν: < 0.0642 eV (ΛCDM) / < 0.163 eV (w₀wₐ) (DESI); < 0.12 eV (Planck+BAO) | NH floor ≈ 0.059 eV from oscillations | m₃ = 0.0500 eV via seesaw with y_ν = 0.360 — **FIT**; Σ ≈ 0.059 eV is the oscillation floor itself — **INPUT**; the ΛCDM bound quoted against a dynamical-DE model (wrong model's limit) | **NO STATEMENT** |
| 9 | η_B = 6.12 × 10⁻¹⁰ (from Planck Ω_b h²) | SM: not explained (an SM open problem — stated honestly) | Claimed derived via leptogenesis — **doesn't hold as a derivation**: ε_CP at his own M₁ = M₀ is 3.88 × 10⁻³, his printed 3.88 × 10⁻⁶ is exactly 1,000× smaller; washout κ never computed. The target value functions as an **INPUT** | **NO STATEMENT** |
| 10 | τ_p: > 2.4 × 10³⁴ yr (Super-K) | Minimal SU(5) excluded by this; SM itself does not mediate p decay at dim-6 | Claims τ_p > 10³⁶ yr — **contradicted by his own scale**: dim-6 estimate at M₀ = 7.878 × 10¹³ GeV gives ~2 × 10²⁷ yr, 7 orders below the limit, unless a symmetry forbids the operators; none is named in any version | **NO STATEMENT** (the obstruction is generic to PS at this M₀, and is recorded as such) |
| 11 | m_H = 125.20 ± 0.11 GeV (PDG) | **INPUT** in the SM too (fairness: nobody derives m_H) | 125.18 GeV stated — **INPUT**: never computed from the action; v12.4's own RG code printed 132.11 GeV against its text | **NO STATEMENT** |
| 12 | μ_H: 1.05 ± 0.06 (ATLAS); 1.002 ± 0.057 (CMS) | SM prediction μ = 1 by construction of the measurement | 0.999997 — **partly**: an off-shell ratio identity; μ_H does not follow from it alone; no coupling fit performed | **NO STATEMENT** |
| 13 | κ_λ: −0.71 < κ_λ < 6.1 (ATLAS+CMS HH) | SM κ_λ = 1, inside the interval | **NO STATEMENT** — λ_Hσ = 0.67951 asserted as a "fixed point" with no β-function shown; vacuum stability claimed, not computed | **NO STATEMENT** |
| 14 | α_i⁻¹(m_Z) = (59.02, 29.58, 8.47) (PDG-derived) | SM running from these does not unify (established) | (59.01, 29.57, 8.47) — **FIT, honestly presented**: v21.3's two-stage RGE with published threshold corrections Δ^th = (−0.27, 0.00, −0.49) reproduces all three; the coefficients (b^UV, Δ^th) are asserted, not computed from a spectrum. The v19.5 numerical failure is closed; the derivation question is not | **NO STATEMENT** |
| 15 | CKM: |V_us| = 0.2250, |V_cb| = 0.0418, |V_ub| = 0.00373 (PDG global fit) | SM: inputs (Yukawa sector) | Printed values are the PDG numbers; his ε_F hierarchy yields ε² = 0.0506, ε³ = 0.01139 ≠ printed outputs — reaching them needs the unlisted Wolfenstein coefficients: **INPUT** | **NO STATEMENT** |
| 16 | a₀ = (1.20 ± 0.02 ± 0.24) × 10⁻¹⁰ m/s² (SPARC) | ΛCDM: no a₀ (emergent in simulations, approximately) | 1.1604 × 10⁻¹⁰ — **FIT-anchored**: computed from the cascade, but the cascade is anchored on the input S_inst/2 = 34.82846 chosen so M_dis lands at 1.8226 TeV (Rule 29: input-scale status). Within the systematic error | M_gal is an **INPUT** scale in the project model too (declared, Rule 29) — neither side derives a₀ |
| 17 | SPARC scatter: 0.13 dex raw; 0.057 dex best marginalized fits | ΛCDM+feedback: fits at the 0.057 dex level with per-galaxy parameters | Claims 0.017 dex, zero free parameters, no residuals published — **doesn't hold as stated** (below every published floor) | **NO STATEMENT** |
| 18 | Bullet Cluster: 8σ lensing–gas offset (Clowe+06) | ΛCDM: collisionless CDM produces the offset (the dataset's standard reading) | Offset claimed via a shock shutoff of the A^μ curl — the shutoff is an inserted tanh ansatz, not derived from the field equations; Coma's claimed boost point is suppressed 45× by his own Gaussian factor — **doesn't hold as stated** | **NO STATEMENT** — the project model's dark sector is not unified (Model v2 §3.3, derived) and it makes no cluster claim |
| 19 | JWST: no confirmed ε > 1 population (§1.5) | ΛCDM consistent within systematics | Collapse time 223.1 Myr — **partly**: ratio arithmetic consistent; the collapse calculation behind it not shown; scored against a ratio, not a mass function | **NO STATEMENT** |
| 20 | Cosmic birefringence: ~0.3° hint, disputed and calibration-degenerate | SM: 0 (parity) | "0.28–0.34° — PASS" — **doesn't hold as a mechanism**: his photons propagate on one metric (one light cone, polarizations degenerate); the parity-odd operator that could rotate polarization is absent from his printed interaction Lagrangian; the empirical anchor is a hint quoted as settled | **NO STATEMENT** |
| 21 | Tensor-to-scalar r < 0.036 (BK18) | Starobinsky-class: r ≈ 0.003–0.005 | 0.00556–0.00661 — **INPUT-parameterized**: α-attractor arithmetic exact, α = 5/3 chosen; consistent with the bound | **NO STATEMENT** |
| 22 | PSR B1913+16 timing bound 1.6 × 10⁻³ | GR passes (the classic result) | His correction 7.59 × 10⁻¹⁰ **reproduces** under his formula on the real orbit (orbit average 1.16 × 10⁻⁸) — **PREDICTION, consistent**, five-plus orders inside the bound. Recorded in his favor; this project's earlier contrary figure was withdrawn | **NO STATEMENT** |
| 23 | Mono-jet: M_D > 5.9 TeV (n = 6 ADD); disformal M > 1.2 TeV (g* ≥ 3.5) | — | M_dis = 1.8226 TeV sits above the disformal bound — **consistent**; the flat-ADD reading of his scale is excluded (a fork his later versions took on the warped side) | M_dis = 1.85 TeV, same position — **consistent** |
| 24 | 1.8226 TeV resonance, σ_VBF = 0.041 fb | SM: no such state | **PREDICTION (registered) with an uncomputed cross-section** — σ appears only in the abstract, with no calculation in either document, and his two documents print different scattering amplitudes. Testability: §4 | **NO STATEMENT** — the project model contains no such resonance |

### 3.1 Reading the table

- **Where Tim genuinely predicts, he is sometimes right and sometimes wrong, and both are recorded:** the pulsar number (right), the w(z) trajectory (a real prediction, currently ~2.8σ off the DESI+CMB central in wₐ), the gauge couplings (wrong in v19.5, repaired in v21.3 — as a fit). The resonance is a registered prediction whose cross-section was never computed in print.
- **The "matches NASA/CERN data" claims in his status lines rest, in the majority of rows, on FIT and INPUT tags:** θ* (fit), H₀,local (fit), Ω_DE,0 (input the code shoots to), Σm_ν (the floor, inserted), CKM (the PDG values, printed), m_H (stated). None of these is a prediction that NASA or CERN data confirmed; they are the data, re-entered.
- **The project model is narrower and scores better only where it speaks:** it makes real predictions in the expansion/growth sector (rows 1, 5, 6, 7) and is statistically indistinguishable from Tim's trajectory there (Δχ² = 0.6); it is silent — by declaration, not by omission discovered later — on every particle-physics row. Silence is not success; it is the boundary of the model, stated in advance.
- **The SM/ΛCDM column is not spotless and this benchmark does not pretend otherwise:** H₀ tension (row 4), the DESI w₀wₐ preference (row 6), η_B and m_H unexplained (rows 9, 11). The currently used models win this benchmark on the rows where all three speak, and they win the particle rows by having a computed spectrum at all — not by being complete.

---

## 4. The resonance question, settled with numbers

**The claim (v21.9 abstract):** a resonance at M_dis = 1.8226 TeV with σ_VBF = 0.041 fb, in a hadrophobic 2:1:1 VBF pattern. In v19.5 this was the framework's strongest piece of science, because it was stated in advance and the HL-LHC could kill it. The question for this benchmark: can it still?

**Produced events (σ × luminosity, before branching ratios, acceptance, or cuts):**

| Dataset | Luminosity | Events at σ = 0.041 fb |
|---|---|---|
| LHC Run 2 (13 TeV) | 139 fb⁻¹ | 5.7 |
| Full HL-LHC (14 TeV) | 3 ab⁻¹ | 123 |
| FCC-hh (100 TeV) | 20–30 ab⁻¹ | 820–1,230 (luminosity scaling only — see below) |

**What searches actually reach at 1.8 TeV:**
- Run 2 published VBF limits on σ×BR at 1.8 TeV are ≈ **3.5–4.4 fb** (ATLAS arXiv:2004.14636 endpoints, log–log interpolation, ± ~50%; the papers publish curves, not tables — flagged in §5). Tim's point is ~100× below the current limits: **not excluded, and not seen.** His own v19.5 text quoted search sensitivities of 0.1–3 fb, which already implied this.
- HL-LHC projection, by scaling the Run-2 limit with 3 ab⁻¹: background-free scaling (limit ∝ 1/L) gives ≈ 0.2 fb; background-limited scaling (∝ 1/√L) gives ≈ 0.9 fb. So the realistic HL-LHC reach on σ×BR at 1.8 TeV is **~0.2–0.9 fb**. Tim's σ is a *total* production cross-section: after branching into any single searched final state (his 2:1:1 pattern splits it three ways before detector acceptance), the effective σ×BR is **≲ 0.02 fb** — a factor of **~10–45 below** the projected reach. Even the total 0.041 fb, if it could be searched inclusively with zero background, sits 5–20× below the reach on σ×BR.
- The published HL-LHC projection literature does not rescue the point: the Yellow Report (CERN-2019-007) HVT reaches (≈4.9 TeV exclusion) are for Drell-Yan-dominated benchmarks with cross-sections orders of magnitude larger; the VBF-specific projection literature puts VBF mass reach at ~1.9–2.5 TeV for benchmark couplings whose cross-sections are ≫ 0.041 fb.

**Verdict:** σ_VBF = 0.041 fb at 1.8226 TeV is **not reachable at the HL-LHC**. The prediction is untestable — not excluded — in VBF mode at the LHC, on any published or scaled sensitivity. **What would reach it:** FCC-hh. Luminosity alone (20–30 ab⁻¹) multiplies the produced events to 820–1,230, and that understates it: VBF parton luminosities grow substantially from 14 to 100 TeV, so the cross-section itself rises (the growth factor was not computed in this study — flagged in §5). A 10 TeV-class muon collider is the other facility class with a plausible reach. Until then, the honest status line for the resonance — replacing both "HL-LHC can kill it" (v19.5) and any implication that current data test it — is: **an FCC-hh-era prediction; the LHC cannot confirm or kill it at the published cross-section.** A further caveat stands from the v21.3 audit: the 0.041 fb itself is asserted in the abstract with no computation in either document, and the two documents print different scattering amplitudes — so the number being unreachable is, at present, an unreachable *assertion*.

---

## 5. What "checked against NASA/CERN data" must mean — the standing standard

Effective with this benchmark, a claim in this project that a model "matches," "is verified against," or "predicts correctly from" NASA/CERN (or any) data is credited only if all of the following hold:

1. **Published likelihoods, tables, or limits — with uncertainties.** The comparison is against the collaboration's published numbers (central value, uncertainty, confidence level, dataset, and paper), as inventoried in §1–2 — never against a press summary, a secondary article, or a value quoted from another model's paper.
2. **The tag is declared.** Every compared number carries its status: prediction, fit, input, or no statement. A fit reported as a prediction fails the standard regardless of how close the number lands. A parameter adjusted to a datum and the datum then reported as a "pass" (the θ* pattern) is circular and scores zero as evidence.
3. **Predictions are registered in advance.** A prediction counts when it is written down, with its number, before the relevant data are examined — as this project did with the Algorithm v1/v2 ledger and as Tim did with the resonance mass. Post-hoc agreement is a fit until proven otherwise.
4. **The model's own equations produced the number.** The value must come out of the framework's stated action/code, run as printed. A number that appears in a scorecard but not in the model's computation (the SPARC/DESI/Coma pattern) is unscored, whatever its closeness to data.
5. **The right model's limits.** Bounds are applied in the model class they were derived in (the Σm_ν pattern: the ΛCDM bound does not bind a w₀wₐ cosmology, and vice versa).
6. **Whole datasets, not selected points.** A claim against a dataset means the dataset's scored statistic (a χ² against its published bins/covariance, a limit curve at the model's mass), not the single most favorable row.
7. **Corrections run both ways, in the open.** When the audit's own number is wrong (the B1913+16 case), it is withdrawn in the same channel. When the model's number is wrong (the v19.5 couplings), the fix is credited when it lands (v21.3) — with its tag (fit) intact.

Anything less is quoting a measured value next to a model number. That is the difference between this benchmark and a status line.

---

## 6. Gap list — what this study added, and what remains unused

**Added by this benchmark (not previously organized in the project's scoring):** the CERN inventory as a scored set (Higgs rates and κ_λ interval, mono-jet mediator/ADD/disformal limits with their conditions, leptoquark limits, the PDG-derived coupling set and the direct-vs-global-fit CKM distinction); the published VBF σ×BR limit curves at 1.8 TeV and the HL-LHC scaling that settles §4; the Chandra Bullet Cluster result stated as a map-level obstacle; the JWST literature's actual bottom line (§1.5); the CCHP published H₀ (70.39, replacing the preliminary 69.85 in project usage); the Planck-lensing correction (A8 publishes σ₈Ω_m^0.25, not an S₈).

**In the inventory but NOT currently used in the project's scoring — named so the boundary is visible:**
1. **Full CMB likelihood.** Algorithm v2 uses Planck distance priors (R, l_A) only; no plik/TTTEEE likelihood has ever been run for Tim's trajectory or the project model. This remains the largest untested surface for both.
2. **Full Pantheon+ covariance.** The scoring uses 9 published bins, not the full 1,701-light-curve covariance.
3. **ATLAS/CMS coupling fits as likelihoods.** The κ-framework results are inventoried (§2.1) but no contender's Higgs-sector predictions have been scored against them — Tim's framework has no coupling predictions to score (row 12–13), which is itself the finding.
4. **Chandra/XMM cluster mass profiles as data.** The Bullet/Coma claims are audited structurally (ansatz vs derivation); no contender has published a lensing map to score against Clowe et al.'s.
5. **JWST luminosity/mass functions as likelihoods.** Inventoried (§1.5); Tim's collapse claim is scored only at the ratio level he published it at.
6. **DESI full-shape and Lyα BAO.** Only the DR2 BAO distances and the published w₀wₐ combinations are used.
7. **BBN primordial abundances (D/H, Y_p) as scored data.** Tim's BBN claims are checked at the ΔH/H level only.
8. **Direct-detection limits (LZ and successors).** Irrelevant to Tim's framework as long as its dark component is a classical condensate — but the moment any version gives the A-sector a particle interpretation, LZ's 2.2 × 10⁻⁴⁸ cm² (40 GeV) becomes a scored row. Named here so the trigger is on record.
9. **Tabulated VBF limit curves (HEPData).** §4's 1.8 TeV limit is an interpolation of published endpoints (± ~50%) because the papers publish curves only and the HEPData API was unreachable in this pass. The verdict's margin (10–45×) is far larger than that uncertainty, but the tabulated curve should replace the interpolation when accessible.
10. **FCC-hh VBF cross-section growth factor (14 → 100 TeV).** §4 uses luminosity scaling only; the parton-luminosity growth is asserted qualitatively, not computed.

---

## Sources (primary)

Planck Collab., A&A 641, A6 (2020), arXiv:1807.06209 · Planck lensing, A&A 641, A8 (2020), arXiv:1807.06210 · Louis et al. (ACT), JCAP 11 (2025) 062, arXiv:2503.14452 · Madhavacheril et al., ApJ 962, 113 (2024) · Hinshaw et al., ApJS 208, 19 (2013) · Riess et al., ApJL 934, L7 (2022), arXiv:2112.04510 · Freedman et al. (CCHP), ApJ 985, 203 (2025), arXiv:2408.06153 · Labbé et al., Nature 616, 266 (2023), arXiv:2207.12446 · Boylan-Kolchin, Nat. Astron. 7, 731 (2023) · Chworowsky et al., AJ 168, 113 (2024), arXiv:2311.14804 · Weibel et al., MNRAS 533, 1808 (2024), arXiv:2403.08872 · Carnall et al., Nature 619, 716 (2023), arXiv:2301.11413 · Wang et al. (RUBIES), arXiv:2405.01473 · Clowe et al., ApJL 648, L109 (2006), arXiv:astro-ph/0608407 · Markevitch et al., ApJ 648, 109 (2006) · Randall et al., ApJ 679, 1173 (2008) · DESI Collab., arXiv:2503.14738 (2025) · Elbers et al., PRD 112, 083513 (2025), arXiv:2503.14744 · Wright et al. (KiDS), A&A 703, A158 (2025), arXiv:2503.19441 · DES Collab., arXiv:2601.14559 · McGaugh, Lelli & Schombert, PRL 117, 201101 (2016), arXiv:1609.05917 · Li et al., A&A 615, A3 (2018), arXiv:1803.00022 · Super-K Collab., PRD 102, 112011 (2020), arXiv:2010.16098 · PDG, Navas et al., PRD 110, 030001 (2024) · ATLAS, Nature 607, 52 (2022), arXiv:2207.00092 · CMS, Nature 607, 60 (2022), arXiv:2207.00043 · ATLAS+CMS HH, PRL 137, 131803 (2026) · ATLAS diboson, EPJC 80, 1165 (2020), arXiv:2004.14636 · ATLAS heavy-resonance combination, arXiv:2402.10607 · CMS heavy-vector combination, arXiv:2601.12583 · ATLAS Z′, PLB 796, 68 (2019), arXiv:1903.06248 · ATLAS mono-jet, PRD 103, 112006 (2021), arXiv:2102.10874 · ATLAS LQ, JHEP 10, 112 (2020), arXiv:2006.05872 · CMS LQ, PRD 109, 112003 (2024), arXiv:2402.08668 · HL-LHC Yellow Report, CERN-2019-007, arXiv:1812.07831 · Davidson & Ibarra (2002), leptogenesis bound · Weinberg, RMP 61, 1 (1989), self-tuning no-go.

Internal: Tim values from `~/workspace/friend-paper-v213/report.md` and `~/workspace/friend-paper-neon/report-series-context.md`; project-model values from `~/workspace/friend-paper-unification/model-v2.md` and `~/workspace/tim-project/algorithm/expansion-algorithm-v2.md` (+ `expansion_test_results_v2.txt`). Research notes filed at `.nasa-research-notes.md` and `.cern-research-notes.md` in this folder. Compiled Dec 16, 2026.
