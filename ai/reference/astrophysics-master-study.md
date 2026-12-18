# Master Briefing: Current Astrophysics & Cosmology for Evaluating Alternative-Gravity / Dark-Sector / Unification Frameworks

**Use case:** a Horndeski disformal EFT with MOND-scale phenomenology, TeV-scale extra dimensions, and quintessence-type dark energy.  
**Date of record:** research performed 2026-12-15/16 CST; sources are mostly collaboration papers / PDG reviews retrieved via web index (flag: **index** — abstracts and search extracts, not full-text live re-analysis). Where a 2026 paper is cited, it was in the index as submitted/published by that date.  
**How to use:** §1–2 are hard gates. Any framework that fails them at the quoted precision is excluded irrespective of galaxy-scale successes. §3–5 are sector gates. §6 lists where the data genuinely leave room.

## Summary — Verdict in one page

- **ΛCDM still fits CMB+BAO+lensing jointly**, but with three persistent, independent stresses: (i) H₀: CMB/BAO ≈67–68.4 vs SH0ES ≈73.0–73.5 km s⁻¹ Mpc⁻¹ (5–6σ in most pairings); (ii) DESI DR2 + CMB + SNe prefer evolving dark energy w₀>−1, wₐ<0 at 2.8–4.2σ frequentist, **not** 5σ, and Bayesian evidence is weaker / prior-dependent; (iii) S₈ is now **probe-split**: KiDS-Legacy 0.815 agrees with Planck (<1σ), DES Y6 0.789 is ~2.4–2.7σ low vs combined CMB.
- **GW170817 is the single most lethal modified-gravity datum:** −3×10⁻¹⁵ ≤ c_T/c−1 ≤ 7×10⁻¹⁶. For a dominant Horndeski dark-energy scalar this forces, to that precision, G₄,ₓ≈0 and G₅≈const. Most self-accelerating Horndeski, TeVeS and “dark-matter emulator” disformal models are dead in their original form. Survivors: quintessence/k-essence (G₂ only), cubic Galileon-type G₃ (c_T unaffected), non-minimal G₄(φ) with G₄,ₓ=0, and DHOST/beyond-Horndeski tuned to c_T=1 — all must still pass α_M, α_B growth/lensing bounds.
- **MOND phenomenology on galaxies is real and tight** (RAR: g†=1.20×10⁻¹⁰ m s⁻², 2693 points, 153 SPARC galaxies), but **pure MOND without a dark component fails clusters (factor ~2 residual), CMB peaks, lensing offsets (Bullet, 8σ) and structure formation**. The only relativistic MOND completion currently claiming CMB+matter-power fit is AeST (Skordis–Złośnik 2021), and it does so with a field that behaves CDM-like cosmologically — i.e. a hybrid, not baryons-only.
- **TeV-scale gravity is heavily boxed:** ATLAS monojet ADD M_D >11.2 TeV (n=2), 7.1 TeV (n=4, cited in secondary compilation), 5.9 TeV (n=6); RS first KK graviton >4.5 TeV for k/M̄_Pl=0.1 (PDG 2023, ATLAS 139 fb⁻¹); SN1987A M_D >27 TeV (δ=2), >2.4 TeV (δ=3), and neutron-star heating M_D >1700 TeV (δ=2), >76 TeV (δ=3) if KK gravitons decay to photons/SM. A “TeV fundamental scale” with δ=2 is excluded by astrophysics by orders of magnitude; δ≥4–6, warped, or KK-decays-hidden variants are the only loopholes, and they must be stated explicitly.
- **WIMP CDM is not detected:** LZ 2025 strongest SI limit 2.2×10⁻⁴⁸ cm² at 40 GeV (90% CL). This does **not** exclude CDM (cross-section can be arbitrarily small); it excludes classic weak-scale SI WIMPs above that line. PBHs can be all DM only in the asteroid window ~10¹⁷–10²² g (monochromatic; narrowed for extended mass functions).
- **Quintessence cannot cross w=−1.** DESI’s favoured w₀wₐ trajectory crosses phantom at z~0.4. A single canonical quintessence, and a single Horndeski scalar with stable perturbations in the usual sense, cannot realise a genuine phantom crossing without ghost/gradient pathology or extra degrees — a decisive test for the use-case framework: if it claims to fit DESI by crossing, it must show the crossing mechanism; if it stays w≥−1, it fits DESI worse than w₀wₐ and must quote its own Δχ².

---

## 1. The Precision Cosmology Record (2024–2026)

### 1.1 CMB — Planck, ACT DR6, SPT-3G

| Probe | Headline ΛCDM values | Source |
|---|---|---|
| Planck 2018 (TT,TE,EE+lowE+lensing) | Ω_c h²=0.120±0.001, Ω_b h²=0.0224±0.0001, n_s=0.965±0.004, τ=0.054±0.007; derived H₀=67.4±0.5, Ω_m=0.315±0.007, σ₈=0.811±0.006 | https://arxiv.org/abs/1807.06209 |
| ACT DR6 + Planck + lensing + DESI DR1 BAO (“P-ACT”) | Ω_b h²=0.0226±0.0001, Ω_c h²=0.118±0.001, H₀=68.22±0.36, n_s=0.974±0.003, σ₈=0.813±0.005; with DESI DR2: H₀=68.43±0.27; P-ACT vs DESI DR2 agree at 1.6σ in ΛCDM | https://arxiv.org/abs/2503.14452v1 |
| ACT DR6 lensing alone / +Planck | A_lens=1.013±0.023 vs Planck ΛCDM; S₈^CMBL ≡ σ₈(Ω_m/0.3)^0.25 =0.818±0.022 (ACT alone), 0.813±0.018 (+Planck NPIPE) | search result for ACT DR6 lensing, cited in https://arxiv.org/abs/2503.14452v1 |
| SPT-3G 2019–20 pol. (Ge et al., PRD 111, 083534) | H₀=66.81±0.81 (SPT + Planck τ/cal priors), S₈=0.850±0.017; Σm_ν<0.075 eV (95%, combined CMB+BAO in that paper) | https://par.nsf.gov/servlets/purl/10608111 |
| SPT-3G D1 TT/TE/EE (Camphuis et al. 2025) | SPT alone H₀=66.66±0.60, 6.2σ from SH0ES; Planck+ACT+SPT combined H₀=67.24±0.35, σ₈=0.8137±0.0038; “CMB data alone show no evidence for physics beyond ΛCDM”; 2.8σ ΛCDM difference CMB vs DESI DR2 BAO, relaxed in extensions | https://arxiv.org/abs/2506.20707v1 |

**What they pin down / exclude:** θ_* (acoustic scale) to ~0.03%, Ω_b h² and Ω_c h² to ~0.5–1%. Any alternative must reproduce: (a) peak-height ratios requiring a non-baryonic, pressureless component at recombination — baryons-only predicts a low third peak / wrong damping; (b) N_eff consistent with 3.044 (Planck N_eff=2.99±0.17 quoted in PDG/BBN context; ACT DR6 extended-model papers give comparable, e.g. ~2.86±0.13 in secondary summaries — treat exact ACT number as model-combination dependent); (c) near-scale-invariant, adiabatic, Gaussian primordial spectrum n_s≈0.965–0.974 — note the Planck vs P-ACT n_s shift (~0.009) is itself a live systematic/model-degeneracy issue for inflation/EDE claims. Extra relativistic species, large early modified gravity, or a disformal coupling active at z~1100 that changes sound horizon / damping / lensing (A_lens≈1.01±0.02) are tightly limited.

### 1.2 DESI DR2 BAO and evolving dark energy

- Sample: >14 million galaxies/quasars, 3 yr, z≈0.1–2.1 (+ Lyα companion). Flat ΛCDM fit Ω_m=0.2975±0.0086 (secondary summary of Table/§IX). BAO-preferred parameters in **2.3σ tension** with CMB in ΛCDM, though consistent with Planck θ_*.
- w₀wₐCDM (w(a)=w₀+wₐ(1−a)): favoured quadrant **w₀>−1, wₐ<0**, phantom crossing at z≈0.4. Preference over ΛCDM: **3.1σ (DESI+CMB); 2.8σ (Pantheon+), 3.8σ (Union3), 4.2σ (DES-Y5)** when SNe added. No combination ≥5σ.
- Σm_ν <0.064 eV (95%, DESI+CMB, ΛCDM); <0.16 eV in w₀wₐCDM — model dependence is a factor ~2.5, crucial in §4.
- Source: https://arxiv.org/abs/2503.14738v1

**Excludes / stresses:** a pure Λ with Planck Ω_m is mildly disfavoured by BAO distances alone; conversely any model that changes BAO distances by ≳1% coherently across z must confront DESI’s systematic budget — DESI notes a coherent 1.5% shift in all D_V/r_d would ease tension but is 6–10× its systematic error (secondary summary ibid.).

### 1.3 Supernovae — Pantheon+, Union3, DES-Y5

- Pantheon+: 1701 light curves, 0.001<z<2.26 (as cited in comparative papers). Union3: 2087 SNe, presented as 22 binned points. DES-Y5/DES-SN5YR: 1635 DES SNe (0.10<z<1.13) +194 low-z =1829.
- In ΛCDM all prefer Ω_m≳0.30, vs DESI BAO Ω_m<0.29 in some combinations — that inter-dataset pull is a driver of the w₀wₐ preference (Lodha et al. / scalar-field fits, PRD 110, 103524): DESI scalar-field fit example (DESI+CMB+Union3 w₀wₐ) w₀=−0.64±0.11, wₐ=−1.27^{+0.40}_{−0.34}, but canonical quintessence fits only reach 95% preference over Λ with DES-Y5, not with Pantheon+.
- New “Unite” (Pantheon+ + DES-SN5YR, 2884 SNe): Ω_m=0.310^{+0.012}_{−0.011} alone (flat ΛCDM); with CMB+BAO w₀=−0.861^{+0.044}_{−0.042}, wₐ=−0.60^{+0.17}_{−0.19}, frequentist 3.3σ for evolving DE but **Bayesian evidence only weak** — an important calibration of headline σ.
- Sources: https://authors.caltechlibrary.dev/records/wc2xe-gqd91/files/PhysRevD.110.103524.pdf ; Unite abstract at https://export.arxiv.org/pdf/2609.05053 (index extract)

**Evaluator rule:** quote DESI significance **per SN sample**. A theory fitting DES-Y5 (4.2σ) but not Pantheon+ (2.8σ) has not explained a 4σ effect; it has fit the most discrepant calibrator. DES-Y5 photometric classification / calibration and low-z anchor are the contested systematics.

### 1.4 H₀ tension — status

| Camp | Value (km s⁻¹ Mpc⁻¹) |
|---|---|
| Planck ΛCDM | 67.4±0.5 |
| P-ACT+DESI DR2 ΛCDM | 68.43±0.27 |
| SPT-3G alone / all-CMB | 66.66±0.60 / 67.24±0.35 |
| DESI DR2 BAO+BBN (no CMB anisotropies) | ~68.5±0.6 (secondary summary) |
| SH0ES 2022 (42 SN hosts, Cepheids) | **73.04±1.04**, 5σ vs Planck — Riess et al. ApJL 934, L7, arXiv:2112.04510 as cited in https://icosmos.co.uk/hubble-tension/ |
| SH0ES + SMC 4th anchor (Breuval 2024) | 73.17±0.86 |
| SH0ES JWST/HST expanded 2025 | 73.49±0.93 (Cepheids); 73.18±0.88 (Cepheid+TRGB) — via secondary compilation https://www.nexthorizon.space/2026/09/hubble-tension-explained.html |
| CCHP TRGB (Freedman et al. 2025, ApJ 985, 203; arXiv:2408.06153) | **70.39±1.22(stat)±1.33(sys)±0.70(SN)**; JWST-only TRGB 68.81±1.79±1.32, JAGB 67.80±2.17±1.64 |
| TDCOSMO 2025 (8 lensed quasars, flat ΛCDM, Ω_m from Pantheon+) | 71.6^{+3.9}_{−3.3} |
| GW170817 standard siren | 70.0^{+12}_{−8} (too weak to arbitrate) |

JWST Cepheid check: Riess et al. 2024, >1000 Cepheids in NGC 4258 + 5 hosts / 8 SNe, HST−JWST distance difference −0.01±0.03 mag, crowding rejected as cause at 8.2σ (cited ibid.). **Interpretation:** tension is not “Planck vs one ladder”: early/BAO methods cluster 67–68.5, Cepheid ladders cluster ~73, TRGB/JAGB sit intermediate with larger systematics. A new-physics solution must raise CMB-inferred H₀ **without** breaking BAO (which now independently gives ~68.5 with BBN r_d) — i.e. it must shrink r_s *and* r_d consistently, the classic EDE requirement (§6).

### 1.5 S₈ — after KiDS-Legacy and DES Y6 (bifurcation)

- Planck ΛCDM: S₈=σ₈(Ω_m/0.3)^0.5 =0.832±0.013 (from §1.1 values).
- Combined CMB (Planck+ACT DR6+SPT-3G, as compiled in 2026 review): S₈=0.836^{+0.012}_{−0.013}. Source (review, treat as secondary): https://arxiv.org/html/2602.12238v1/
- **KiDS-Legacy (Wright et al. 2025, A&A 703, A158): S₈=0.815^{+0.016}_{−0.021}, 0.73σ from Planck.** Shift up from KiDS-1000 attributed by authors to improved redshift calibration, new area, IA model. Source: https://cris.unibo.it/retrieve/e318bd01-0c3c-4527-a4ca-8edf9620baaf/wright_cosmo_2025.pdf
- **DES Y6 3×2pt (Abbott et al. 2026): S₈=0.789±0.012, Ω_m=0.333^{+0.023}_{−0.028} (ΛCDM); wCDM w=−1.12^{+0.26}_{−0.20}.** Full-space difference vs combined CMB 1.8σ, S₈-projected ~2.6σ (v3 abstract wording varies by projection — quote both). Joint DES+CMB+low-z: S₈=0.806^{+0.006}_{−0.007}, w=−0.981±0.022. Source: https://arxiv.org/abs/2601.14559
- SPT-3G polarisation alone gives high S₈=0.850±0.017 — CMB lensing / primary CMB do **not** want low growth.

**Evaluator rule:** “the S₈ tension” is no longer a uniform low-z vs CMB offset. A model that suppresses growth by ~5% to fit DES Y6 will overshoot KiDS-Legacy and CMB lensing. Scale- and redshift-dependent suppression (e.g. massive ν, decaying DM, modified gravity with screening) must fit both lensing surveys simultaneously.

### 1.6 BBN and N_eff

PDG 2024 BBN review (Fields, Molaro & Sarkar): https://pdg.lbl.gov/2024/reviews/rpp2024-rev-bbang-nucleosynthesis.pdf
- η₁₀=6.143±0.190 consistent range; observed D/H_PDG=(2.547±0.025)×10⁻⁵ (later PDG average quoted in neutron-lifetime paper; Cooke et al. mean 2.527±0.030×10⁻⁵), Y_p=0.245±0.003, predicted (Planck η, N_eff=3.044) D/H≈(2.51±0.11)×10⁻⁵, Y_p=0.2470±0.0002.
- Standard Model N_eff=**3.044** (non-instantaneous decoupling). ΔY_p≈0.013 ΔN_eff — BBN+CMB jointly limit extra radiation / early expansion-rate changes at BBN (T~0.1–1 MeV) to ΔN_eff ≲0.3–0.5 depending on dataset.
- **⁷Li problem persists:** predicted ⁷Li/H≈(5.1±0.4)×10⁻¹⁰ vs Spite plateau ≈(1.6±0.3)×10⁻¹⁰, factor ~3, ~5σ (see §6).
- Any TeV-extra-dimension / early-modified-gravity model must keep expansion rate at BBN within these bounds — ADD “normalcy temperature” and KK-graviton overproduction are the usual failure modes (§4).

### 1.7 Cosmic chronometers

Model-independent H(z)=−(1+z)⁻¹ dz/dt from differential ages of passive galaxies. DESI DR1 CC (360k massive passive galaxies): H(z)=88.48±0.57(stat)±12.32(sys) at z=0.46; 119.45±6.39±16.64 at z=0.67; 108.28±10.07±15.08 at z=0.83 km s⁻¹ Mpc⁻¹ — **systematics-dominated (~14%)**, no significant tension with Planck ΛCDM. Source: https://academic.oup.com/mnras/article/544/4/3064/8316128?searchresult=1
**Rule:** CC cannot currently arbitrate H₀ or w at the precision claimed in some theory papers using older 30-point CC compilations without the full systematic covariance (stellar population synthesis, metallicity, progenitor bias).

---

## 2. Gravity Tests Across Scales

### 2.1 Solar System

- **Cassini Shapiro:** γ−1=(2.1±2.3)×10⁻⁵ (Bertotti, Iess & Tortora 2003). → Brans–Dicke ω_BD ≳4×10⁴; unscreened scalar with O(1) coupling excluded by ~5 orders. Source compilation: https://yolonomy.github.io/cosmo/modified_gravity/validation_GR/
- **Mercury perihelion:** GR advance 42.98″/century; PPN combination (2+2γ−β)/3 constrained at ~10⁻⁴–10⁻⁵ level by ephemerides (MESSENGER η_N=(−6.6±7.2)×10⁻⁵ in compilations).
- **MICROSCOPE WEP:** η(Ti,Pt)=(−1.5±2.3(stat)±1.5(sys))×10⁻¹⁵ (Touboul et al. 2022; combined quadrature ~±2.7×10⁻¹⁵ in some reviews). Any composition-dependent fifth force / disformal coupling to baryons must be <~10⁻¹⁵ in differential acceleration — disformal couplings that distinguish materials via electromagnetic binding energy are directly hit.
- **LLR:** Nordtvedt η_N=(−0.2±1.1)×10⁻⁴; |Ġ/G|≲10⁻¹³ yr⁻¹ (order; ephemeris-dependent, compilations give few×10⁻¹⁴–10⁻¹³); geodetic precession verified <0.3%. Sources: https://arxiv.org/pdf/2507.03983 ; https://beta.fermi.ai/wiki/aq-gr-lunar-laser-ranging
- **Implication for screening:** a Horndeski scalar driving cosmic acceleration must be screened in the Solar System by chameleon (thin-shell), Vainshtein (derivative), or k-mouflage to ≲10⁻⁵ in γ and ≲10⁻¹⁵ in WEP violation *simultaneously* — many “light scalar, no screening potential” quintessence-disformal models fail the second even if they pass the first.

### 2.2 Binary pulsars

- Hulse–Taylor B1913+16: orbital decay Ṗ_b observed / GR =0.9983±0.0016 (Weisberg & Huang 2016, after Galactic correction).
- Double Pulsar J0737−3039 (Kramer et al. 2021, 16 yr): quadrupole formula verified to **1.3×10⁻⁴**; multiple PK parameters, spin precession, Shapiro — strongest strong-field radiative test.
- PSR J0348+0432 (2.01±0.04 M⊙ pulsar + WD, P_b=2.46 h): orbital decay consistent with GR; asymmetric system constrains dipole radiation — scalar-tensor dipole flux ∝ (sensitivity difference)² is the key bound on scalar charges; J0348 + triple system J0337+1715 (SEP: |Δ|<~2×10⁻⁶ level in compilations) severely limit spontaneously scalarised / DEF-type models in the tested coupling window.
Sources: https://physicstoday.aip.org/news/extreme-binary-pulsar-shows-no-deviation-from-general-relativity ; https://ar5iv.labs.arxiv.org/html/1402.5594

### 2.3 Gravitational waves

- **Speed:** GW170817/GRB 170817A, Δt=1.7 s over ~40 Mpc: −3×10⁻¹⁵ ≤ c_T/c−1 ≤7×10⁻¹⁶. Source: https://ar5iv.labs.arxiv.org/html/1710.06394
- **LVK GWTC-3 TGR (15 O3b loud events, ~90 total in GWTC-3):** residuals consistent with noise; PN deformation coefficients consistent with GR (−1PN improved ×2); spin-induced quadrupoles consistent with Kerr; no non-GR polarisations (pure tensor favoured; up to 6 modes allowed in general metric theory, none detected); no echoes; ringdown QNM frequencies/damping consistent with Kerr. Graviton mass: preprint m_g ≤1.27×10⁻²³ eV/c² (90%); **published PRD 112, 084080 (2025) version m_g ≤2.42×10⁻²³ eV/c²** — quote the published number and note the version difference. Sources: https://authors.library.caltech.edu/records/1n47f-fna07/files/PhysRevD.112.084080.pdf ; https://dcc.ligo.org/LIGO-P2100275-v13/public
- **Standard sirens / modified propagation:** any disformal / extra-dimension model that changes GW luminosity distance vs EM distance (Ξ₀ parametrisation) is constrained by GW170817 (Ξ₀≈1 within ~tens of %) and increasingly by dark sirens; leakage into extra dimensions on ~100 Mpc scales would dim GWs — a direct test of TeV/large-extra-dimension unification claims.

### 2.4 Black-hole imaging and strong lensing

- EHT M87*: ring diameter 42±3 μas, mass (6.5±0.7)×10⁹ M⊙ at 16.8±0.8 Mpc; fractional shadow deviation δ=−0.01±0.17.
- Sgr A*: ring 51.8±2.3 μas (image) / shadow 48.7±7.0 μas; δ=−0.04^{+0.09}_{−0.10} (Keck prior), −0.08±0.09 (VLTI prior). Consistent with Kerr; deviations in shadow size ≳~10–20% excluded for these masses/spins, but accretion / calibration systematics mean EHT is **not** yet a %–level PPN test — do not let a paper claim EHT excludes (or requires) small Horndeski corrections.
Sources: https://www.edgepedia.org/event-horizon-telescope ; Yukawa compilation https://arxiv.org/pdf/2510.04210
- Strong lensing (galaxy/cluster, time-delay lenses): tests lensing potential (Φ+Ψ)/2 vs dynamical potential — in GR with no anisotropic stress Φ=Ψ. Modified gravity with gravitational slip η=Φ/Ψ≠1 or Σ≠1 is constrained at ~10% level by combined lensing+RSD (E_G statistic) — see §5 for EFT translation.

### 2.5 Galaxies — rotation curves, RAR, BTFR

- SPARC: 175 disk galaxies (catalogue), RAR analysis 153 galaxies, 2693 points: g_obs = g_bar/[1−exp(−√(g_bar/g†))], **g†=(1.20±0.02(rand)±0.24(sys))×10⁻¹⁰ m s⁻²**, rms scatter 0.13 dex, consistent with observational errors alone in original analysis. Desmond (2023) full inference: a₀=(1.19±0.04(stat)±0.09(sys))×10⁻¹⁰, intrinsic scatter σ_int=0.034±0.001 dex (assuming SPARC error model). Sources: https://pure.port.ac.uk/ws/portalfiles/portal/81209181/stad2762.pdf
- BTFR: M_b = A V_flat⁴, A=47±6 M⊙ km⁻⁴ s⁴ (McGaugh 2012); Lelli et al. 2019 slope 3.85±0.09 for V_flat sample. MOND predicts slope exactly 4 and normalisation from a₀ with no per-galaxy freedom — its cleanest a-priori success.
- **ΛCDM reading:** RAR/BTFR must emerge from baryon–halo coupling / feedback; simulations reproduce a RAR-like relation but whether intrinsic scatter is as low as 0.03 dex and whether a₀ is universal vs emergent remains disputed. Either way, **any framework must reproduce the RAR form and scatter, not just flat rotation curves.**

### 2.6 Wide binaries — Gaia (unresolved dispute)

- MOND+AQUAL with Galactic external field effect predicts boost γ=G_eff/G≈1.35–1.40 at g_N≲a₀ (velocity boost ~18–20%).
- **Chae (2023, 2024):** boost ~1.4 at a≲10⁻⁹ m s⁻², onset ~2000 AU, in samples up to 26,000 binaries / 2463 “pure” binaries. **Banik et al. (2024, MNRAS 527, 4573):** forward model with triples → Newtonian strongly preferred over MOND. Pittordis & Sutherland / Cookson et al. (2025–26) likewise Newtonian. Hernandez et al. argue selection/statistical choices drive discordance.
- Dispute hinges on: hidden triple fraction (f_trip ~0.15–0.5 depending on sample/cuts), eccentricity distribution, and estimator (median ṽ vs full likelihood). A 2026 estimator-forensics preprint (index) finds median estimators can manufacture γ≈1.08–1.13 from Newtonian+20–30% triples, and on Chae’s 81,088-pair sample robust estimators give γ=1.045 [1.025,1.068], rejecting 1.4 at ΔlnL≈129 — **preprint, not consensus**.
Sources: https://arxiv.org/pdf/2504.07569 ; https://blackhole.org/tests-of-gravity/wide-binary-gravity-tests/
**Status for evaluator: DO NOT treat wide binaries as settled for or against MOND. Gaia DR4 (scheduled Dec 2026 per ESA note in source) with radial velocities / triple identification is the decisive dataset. A paper claiming wide binaries “prove” MOND in 2024–25 is overstating; a paper claiming they “rule out MOND at 19σ” is model-dependent on triples.**

### 2.7 Clusters, Bullet, large-scale structure

See §3.1–3.2. Cluster mass discrepancy in MOND remains factor ~2 (Sanders; Angus et al.) even after MOND boost; lensing + X-ray + SZ + dynamics jointly require either dark matter or a relativistic field that clusters like it.

---

## 3. The Dark Sector — Evidence and Alternatives

### 3.1 Empirical case for CDM (numbers)

1. **CMB peaks:** Ω_c h²=0.120±0.001 vs Ω_b h²=0.0224±0.0001 — ratio ~5.4:1 non-baryonic:baryonic, measured at z=1100 before galaxies exist. Baryon loading / peak ratios + damping tail fix this independently of galaxy dynamics.
2. **BAO + matter power spectrum shape:** turnover scale (equality), BAO amplitude, and suppression of baryon-only oscillations require pressureless matter dominating at equality (z_eq≈3400).
3. **Lensing–baryon offsets:** Bullet Cluster 1E 0657-56 (z=0.296): lensing mass peaks follow galaxies, offset from X-ray gas (dominant baryons) at **8σ**, offsets ~150–250 kpc; Clowe et al. 2006 state it “cannot be explained with an alteration of the gravitational force law” (in the sense of a force law tied to baryons). Also bounds SIDM σ/m ≲1.25 cm² g⁻¹ (subcluster survival / offset, Randall et al. lineage). Source: https://www.researchgate.net/publication/1789220_A_Direct_Empirical_Proof_of_the_Existence_of_Dark_Matter (abstract) and compilation https://physicstoday.aip.org/news/collision-between-galaxy-clusters-unveils-striking-evidence-of-dark-matter?redirectedFrom=fulltext
4. **Structure formation:** δT/T~10⁻⁵ at recombination cannot grow to galaxies by today with baryons alone (Silk damping + late start after decoupling); CDM potential wells growing during radiation era are required in GR.
5. **Cluster / galaxy lensing masses, LSS RSD fσ₈, CMB lensing** all consistent with same Ω_m≈0.30–0.315.

### 3.2 MOND — successes and documented failures

**Successes:** flat rotation curves from baryons alone; BTFR slope/normalisation a priori; RAR universality (§2.5); Renzo’s rule / feature correspondence; prediction of large velocity dispersions in some dwarfs / low-surface-brightness behaviour before measurement (historical claims — evaluate per paper).
**Failures / costs:**
- Clusters: residual missing mass ~2× in cores even in MOND; MOND papers typically add e.g. 2 eV neutrinos (now excluded by Σm_ν<0.064–0.12 eV cosmology, §4) or unseen baryons.
- CMB / MPS: no baryons-only MOND cosmology fits Planck peaks + P(k). Needs relativistic completion (§3.3).
- Lensing: non-relativistic MOND says nothing; relativistic versions must engineer lensing = dynamics (TeVeS did, AeST claims to).
- Bullet / merging clusters: lensing peaks offset from dominant baryons is the geometric problem — a field tied to baryons must peak where baryons are not.
- External field effect is a unique, falsifiable MOND signature (violation of strong equivalence principle): claimed detections (RAR EFE, wide binaries) and non-detections both in literature — a framework with MOND phenomenology **must state its EFE prediction**.

### 3.3 Relativistic MOND completions

- **TeVeS (Bekenstein 2004): DEAD** in original form — (i) fails CMB angular spectrum (Skordis et al. 2006), (ii) c_GW≠c_EM, ruled out by GW170817 (Boran et al. 2018, “dark matter emulators” falsified). Source: https://academic.oup.com/mnras/article/531/1/272/7670620
- **AeST / RMOND (Skordis & Złośnik 2021, PRL 127, 161302): ALIVE but hybrid.** Single metric, c_GW=c_EM by construction, claims fit to Planck CMB + MPS while retaining MOND limit and lensing. 2024 quasistatic analysis finds three regimes (Newtonian / MOND / oscillatory “μ-domination”) — cluster and Solar-System phenomenology of the third regime is an open test, not a settled success. Criticism to apply: the scalar/vector sector energy density behaves like CDM in cosmology — evaluator should ask whether AeST *predicts* Ω_c h² or *fits* it with a new dark field, and what its cluster lensing, wide-binary EFE, and GW propagation predictions differ from ΛCDM+MOND phenomenology.
- Other: BIMOND, nonlocal MOND, superfluid DM (Berezhiani–Khoury) — superfluid must show phonon-mediated MOND force coexists with CDM-like halo behaviour and passes cluster lensing + CMB; none has a complete, widely replicated CMB+LSS fit comparable to AeST’s claim as of this record.

### 3.4 Dark-energy model classes after GW170817 + DESI DR2

| Class | w behaviour | Status |
|---|---|---|
| Λ | w=−1 exactly | Still acceptable fit; DESI tension 2.8–4.2σ depending on combo (§1.2) |
| Quintessence thawing (canonical, frozen → rolling) | w≥−1, w₀>−1, wₐ<0 qualitatively matches DESI quadrant at low z, **cannot cross −1** | Viable; best-fit Δχ² worse than w₀wₐ because DESI best fit crosses phantom. Only DES-Y5 combo gave >95% preference for quintessence over Λ in direct scalar fits (§1.3) |
| Quintessence freezing / tracking | w→−1 from above | Viable, more constrained by high-z DE fraction (CMB: Ω_DE(z~1100) ≲ few %) |
| Phantom (w<−1, ghost scalar / phantom Horndeski) | crosses / stays <−1 | As a fundamental single field: ghost or gradient instability unless beyond-Horndeski / non-minimal / interacting construction explicitly stabilises it. Effective phantom from modified gravity / interacting DE is not the same claim — demand perturbation stability (c_s²≥0, no ghost) proof |
| Kinetic braiding / cubic Horndeski (G₃) | c_T=1 automatically, braiding α_B≠0 changes growth | **Main Horndeski survivor class** (§5) |
| f(R) / scalaron DE | see §5 | Viable only for |f_R0|≲10⁻⁶-ish (screened); then indistinguishable from Λ in background, effects in growth |
| Interacting DE / coupled quintessence | effective w can cross | Must pass WEP / fifth-force / ΔG/G bounds (§5.3) |

---

## 4. High-Energy and Particle Astrophysics Bounds

### 4.1 Colliders — TeV gravity / extra dimensions

PDG 2023 Extra Dimensions review (140 fb⁻¹, 13 TeV legacy): https://pdg.lbl.gov/2023/reviews/rpp2023-rev-extra-dimensions.pdf
- **ADD monojet / mono-γ (real KK emission):** ATLAS 139 fb⁻¹ excludes **M_D <11.2 TeV (n=2), <7.1 TeV (n=4, secondary compilation), <5.9 TeV (n=6)** at 95% CL. Conventions matter (GRW vs HLZ vs Hewett M_S can differ ~TeV) — a paper must state convention. Source for ATLAS numbers: https://hub.valency.io/works/W_garefus9 (projection paper citing ATLAS Run-2) — treat as index-secondary; PDG review is primary for the framework.
- **ADD virtual exchange:** diphoton M_TT>6.1 TeV (ATLAS) / >7.0 TeV (CMS); dilepton >6.5 TeV (CMS) on the cutoff scale (PDG ibid.).
- **RS resonances:** ATLAS 139 fb⁻¹ diphoton: **first KK graviton m_G>4.5 TeV for k/M̄_Pl=0.1**; CMS dilepton excludes 2.47–4.78 TeV for k/M̄_Pl=0.01–0.1; CMS diphoton (36 fb⁻¹) 2.3–4.6 TeV for coupling 0.01–0.2. Bulk-RS (SM in bulk) suppresses γγ/ℓℓ couplings — bounds do not transfer.
- **Quantum black holes:** ATLAS lepton+jet 140 fb⁻¹ threshold M_th>9.2 TeV (ADD n=6 benchmark), >6.8 TeV (RS1) — benchmark-dependent, not a direct M_D bound.
**Rule:** “TeV-scale extra dimensions” with M_D≈1 TeV and n≤6 in ADD monojet benchmarks is excluded by colliders alone by factors 6–11; the model must be warped, bulk, supersymmetric-protected, or have suppressed KK couplings, explicitly.

### 4.2 SN1987A and neutron stars — by dimension (stronger than colliders for low δ)

PDG 2023 ibid., §85.2:
- SN1987A cooling (KK graviton emission stealing neutrino energy): **M_D >27 TeV (δ=2), >2.4 TeV (δ=3)** [refined analyses; older PDG 2004 gave >~10 TeV (δ=2) at T_SN=30 MeV with strong T dependence — quote temperature assumption].
- Neutron-star heating (trapped KK gravitons decaying to photons): **M_D >1700 TeV (δ=2), >76 TeV (δ=3)** — *evadable if KK gravitons decay mainly to non-SM states*, PDG explicitly notes this loophole.
- Diffuse γ background from relic KK decays: M_D>100 TeV (δ=2); overclosure M_D>7 TeV (δ=2). Same decay-channel caveat.
- Sub-mm torsion balance: for δ=2, R≲~30–40 μm scale tests of Newton’s law bound the compactification radius independently (Eöt-Wash; use PDG table in paper under evaluation).
**Evaluator consequence:** a disformal/extra-dimension unification that keeps KK gravitons coupled to SM must survive δ=2,3 astrophysical bounds, not just LHC. If it invokes invisible KK decays, it must then face BBN / diffuse background / dark-radiation bounds for those states.

### 4.3 Direct detection — WIMPs

- **LZ (2025, PRL 135, 011802; 4.2 t·yr in later compilations): strongest SI exclusion 2.2×10⁻⁴⁸ cm² at 40 GeV, 90% CL, median sensitivity 5.1×10⁻⁴⁸ cm²; world-leading for m≥9 GeV.** No excess.
- XENONnT (3.1 t·yr): min SI ~1.7×10⁻⁴⁷ cm² at 30 GeV. PandaX-4T comparable ~10⁻⁴⁷ at 30 GeV (2024–25 releases; low-mass PandaX results reach different regimes). Sources: https://profiles.lbl.gov/19012-kevin-lesko/publications (LZ PRL listing); compilation https://www.edgechat.ai/exclusion-limits-in-dark-matter-searches.
- **Neutrino fog:** SI cross-sections ~few×10⁻⁴⁹ cm² at 40 GeV (XLZD design goal 3×10⁻⁴⁹, 3σ evidence potential) is where solar/atmospheric CEνNS becomes an irreducible background (not a hard floor).
- Indirect detection: Fermi dwarf-spheroidal γ limits exclude thermal ⟨σv⟩≈3×10⁻²⁶ cm³ s⁻¹ for b-bbar below ~100 GeV (standard halo assumptions); antiproton / CMB energy-injection bounds are comparable and halo/model dependent — require any annihilating-DM claim to state J-factor / propagation model. (No new search performed for a single canonical number in this mission — flag as **could not verify to primary-source precision**, see below.)

### 4.4 Neutrino masses from cosmology

- Oscillation floor: Σm_ν ≥0.059 eV (normal ordering), ≥0.10 eV (inverted).
- DESI DR2+CMB: **<0.064 eV (95%, ΛCDM)** — i.e. inverted ordering is strongly disfavoured *in ΛCDM*, and normal ordering is squeezed to near its floor; **<0.16 eV in w₀wₐCDM** — the bound is cosmology-model-dependent, a key lever: evolving DE / modified gravity papers can relax Σm_ν, and conversely a tight Σm_ν claim assumes ΛCDM.
- SPT-3G combined (§1.1): <0.075 eV. DES Y6 joint: <0.14 eV.
- Tension watch: some background-only combinations push <0.043 eV (PRD 110, 103536, cited in CC search) — below oscillation floor, signalling dataset tension / prior (positive-mass prior) effects, not a detection of negative mass.

### 4.5 Primordial black holes

- Monochromatic PBHs can be **all** DM only in asteroid window **10¹⁷ g ≲ M ≲10²² g** (Carr et al. lineage). Gorton & Green 2024 (SciPost 17, 032): window narrows for extended mass functions but remains open for narrow ones; future evaporation+microlensing may close it. Source: https://inspirehep.net/files/68d1800fcf463ca0e4ecfbea3a6df9c8
- Outside: evaporation (M≲10¹⁷ g, γ/CMB/BBN), microlensing (M≳10²² g, EROS/OGLE/Subaru-HSC: f_PBH≲0.01–0.1 over much of 10⁻¹¹–10 M⊙ range), dynamical (wide binaries, UFD heating), accretion (CMB) bound f_PBH≪1. Memory-burden evaporation-suppression claims (2024) reopening M<10¹⁰ g are speculative quantum-gravity phenomenology, not established — flag any paper relying on them.

---

## 5. Modified Gravity Theory Landscape

### 5.1 Horndeski / EFT of DE — what survives

Horndeski = most general 4D scalar-tensor with 2nd-order EOM, functions G₂(φ,X), G₃, G₄, G₅. Linear cosmology encoded in α-functions (Bellini–Sawicki): α_K (kineticity), α_B (braiding), α_M (Planck-mass run rate, d ln M_*²/d ln a), α_T (tensor speed excess, c_T²=1+α_T), (+α_H beyond Horndeski).

- **GW170817:** α_T=0 to 10⁻¹⁵ at LIGO frequencies (z≈0.01). If α_T=0 at all scales/times (assumption — frequency dependence is the EFT-cutoff loophole, de Rham & Melville: bound applies at 10–100 Hz, EFT of DE cutoff may be ≪ that; a paper invoking this must show its UV completion restores luminal front velocity): → G₄,ₓ=0, G₅=const.
- **Surviving subclasses:** (i) quintessence / k-essence: G₂ only, α_B=α_M=α_T=0, α_K≠0 — gravity is GR, only background + sound speed differ; (ii) cubic Horndeski / kinetic braiding: G₃(X) (+G₄(φ)), α_B≠0, α_T=0; (iii) Brans–Dicke / f(R)-type: G₄(φ), α_M≠0, α_T=0, subject to γ_PPN + growth bounds; (iv) DHOST with c_T=1 tuning.
- **Killed / moribund as DE drivers:** quartic/quintic Galileons with G₄,ₓ, G₅,ₓ driving acceleration (self-accelerating Galileon, original DGP-like branches), most “Fabry–Pérot” Horndeski DE fits pre-2017.
- **α constraints (order of magnitude, parametrisation-dependent — demand the paper’s own parametrisation):** Planck+BOSS/RSD+lensing analyses with α_i ∝ Ω_DE or ∝a typically find α_B, α_M consistent with 0 at the **~0.1–0.5 level (95%)**, α_K essentially unconstrained by quasistatic probes (drops out), and stability (no-ghost: α_K+3α_B²/2>0; no-gradient: c_s²>0) cuts much of the remaining space. Planck 2018 modified-gravity (μ,Σ) results: μ₀, Σ₀ consistent with GR at ~10–20%. Recent BOSS full-shape + Planck + DESI BAO EFTofLSS work on Vainshtein-screened luminal Horndeski tightens further — exact numbers are pipeline/parametrisation specific and were **not extracted to primary precision in this mission** (see Could not verify).
- **Disformal special case (use-case!):** a purely disformal coupling (matter metric g̃_μν = C(φ)g_μν + D(φ)∂_μφ∂_νφ) with the gravitational metric Horndeski: (a) if photons and GWs couple to different metrics → c_T/c_EM shift, GW170817 kills O(1) disformal at low z; (b) disformal couplings are screened / suppressed for static sources in some frames but produce distinctive effects for relativistic / time-dependent systems and in cosmology (α_B, α_H-like signatures, modified GW propagation, WEP via composition-dependent D couplings). Bekenstein-type disformal MOND (TeVeS lineage) inherits §3.3 verdict. **A disformal paper must specify which metric each sector (photons, baryons, GWs, neutrinos) couples to, and compute c_T, γ_PPN, and η_Eötvös in that assignment.**

### 5.2 Screening mechanisms — strongest bounds

| Mechanism | How it hides | Best tests / bounds |
|---|---|---|
| Chameleon (field value / density; f(R) is β=1/√6 case) | Thin shell in deep potentials | Cluster X-ray vs lensing profiles (58 clusters, Terukina et al.): \|f_R0\|<6×10⁻⁵ (95%) on cosmological scales; cluster abundance (Cataneo et al. 2015): log₁₀\|f_R0\|<−4.79 i.e. \|f_R0\|<1.6×10⁻⁵ (Hu–Sawicki n=1, 95.4%); dwarf-galaxy / distance-indicator arguments: \|f_R0\|≲4×10⁻⁷ (cited in Cataneo as prior work, model-dependent on MW screening); Solar System requires MW itself screened → \|f_R0\|≲10⁻⁶ for unscreened-environment dwarfs to be the test bed. Atom interferometry / torsion lab tests bound chameleon coupling–mass plane independently. Sources: http://pure.port.ac.uk/ws/portalfiles/portal/4625227/1171.full.pdf ; https://link.aps.org/accepted/10.1103/PhysRevD.92.044009 |
| Symmetron (symmetry restoration in density) | Field →0 in high density | Similar cluster/lab bounds, typically weaker than chameleon; atom-interferometry and astrophysical (Cepheid/TRGB distance comparison in screened vs unscreened galaxies) tests bound coupling length ≲ Mpc / coupling at ~10% level — no single canonical number extracted here |
| Vainshtein (derivative; Galileon / DGP / massive gravity) | Nonlinear ∂²φ terms near sources, radius r_V∝(M/m²)^{1/3} | LLR precession of lunar orbit bounds cubic Galileon scale ~ Hubble scale; astrophysical: Vainshtein breaking *inside* stars (relativistic stars in beyond-Horndeski/DHOST) — main-sequence / red-giant structure bounds on α_H-type terms at ~percent–10% level (Koyama–Sakstein lineage); BOSS/DESI full-shape growth bounds on nDGP: crossover r_c ≳ Hubble scale (Ω_rc ≲0.1–0.2 level, parametrisation dependent) |
| k-mouflage (kinetic; low acceleration) | Nonlinear kinetic function at low a | Solar-System / LLR ephemeris bounds on the k-mouflage scale; cosmological growth bounds weaker than Vainshtein analogues; explicitly designed to screen at MOND-like accelerations — **directly relevant to use case: a k-mouflage MOND model must show it does not also screen the galaxy-scale MOND force it wants to keep** |

**General rule:** screening that is too efficient kills the cosmological modification the model was built for (the “screening dilemma”): quote both the local bound *and* the predicted unscreened signal (e.g. in voids, dwarf galaxies, or low-density lensing) — void lensing / void RSD are the cleanest unscreened-environment tests.

### 5.3 f(R), massive gravity, other

- **f(R):** viable Hu–Sawicki / designer models are ΛCDM-background mimics with |f_R0|≲10⁻⁵ (clusters) and phenomenologically interesting growth only for |f_R0|~10⁻⁴–10⁻⁶ (F4/F5/F6 benchmarks); F4 (10⁻⁴) is excluded by clusters, F6 (10⁻⁶) is near-indistinguishable. Solar-System + MW screening argument pushes to ≲10⁻⁶–10⁻⁷ if MW is self-screened.
- **Massive gravity (dRGT):** ghost-free, but flat FLRW self-accelerating solutions absent/unstable in original dRGT; graviton mass bound m_g≤2.42×10⁻²³ eV/c² (LVK published GWTC-3) is ~10 orders above the m_g~H₀~10⁻³³ eV needed for DE — GW bound does **not** kill massive-gravity DE, cosmology/stability does most of the work. Bimetric gravity remains more flexible, with its own BBN (extra radiation / modified expansion) and GW-oscillation bounds.
- **Nonlocal / degravitation, interacting DE, coupled quintessence:** ΔG/G_N <5.4×10⁻³ (Planck+BAO, scalar lighter than H₀) and <4.8×10⁻³ (+BOSS full shape) for a DM-coupled scalar (quoted in galactic-warp paper compilation) — coupled-quintessence fifth forces on DM only are bounded at sub-% cosmologically, ~7% astrophysically (Euler equation). Source: https://hub.valency.io/works/W_p4cc4v5g

---

## 6. Open Problems and Live Disputes (both sides, with numbers)

### 6.1 H₀ — §1.4. 
*New physics side:* multiple independent early probes (Planck, ACT, SPT) + BAO+BBN agree ~67–68.5; JWST rules out Cepheid crowding at 8.2σ. *Systematics side:* CCHP TRGB/JAGB give 67.8–70.4 with same JWST data; ladder zero-point (LMC, NGC 4258 maser, Gaia parallaxes) and SN standardisation remain ~1–2% systematics — exactly the size needed. No proposed model (EDE, ΔN_eff, interacting neutrinos, modified recombination) fits CMB+BAO+SH0ES+full-shape simultaneously at high significance without worsening S₈ or n_s.

### 6.2 S₈ — §1.5. Bifurcated: DES Y6 low (0.789±0.012), KiDS-Legacy concordant (0.815^{+0.016}_{−0.021}), CMB high (0.832–0.850). Possible causes: photo-z / shear calibration, IA modelling, baryonic feedback suppression of P(k) at lensing scales, or scale-dependent new physics. Not currently a clean argument for growth-suppressing modified gravity, because KiDS moved *toward* Planck with better calibration.

### 6.3 DESI evolving DE — significance and critics
- *For:* consistent quadrant across 3 SN samples + CMB+BAO alone at 3.1σ; non-parametric reconstructions show same crossing shape; alternative explanations (curvature, ν mass) do not remove it (DESI §VII).
- *Against / caution:* (i) Bayesian evidence: Ong, Yallup & Handley 2025 — DESI+CMB ln B=−0.57±0.26 **favours ΛCDM**; only +DES-Y5 reaches ~3.07σ Bayesian; preference driven by resolving a ~2.95σ DESI↔DES-Y5 tension *within* ΛCDM. Source: https://arxiv.org/abs/2511.10631v1 (ii) Prior dependence: w₀wₐ prior volume projects onto crossing quadrant; thawing-quintessence priors (which forbid crossing) show much weaker preference. (iii) SN calibration: Pantheon+ gives only 2.8σ. (iv) A physical crossing requires NEC violation / multi-field / modified gravity — w₀wₐ is a fit function, not a model.
**Evaluator rule: require any “DESI proves dynamical DE” claim to report Bayesian evidence or a physical-model Δχ² (e.g. thawing quintessence), not just w₀wₐ frequentist σ.**

### 6.4 Lithium problem
Predicted ⁷Li/H≈5×10⁻¹⁰ vs observed plateau ≈1.6×10⁻¹⁰ (factor ~3, ~5σ, PDG §1.6). Proposed: stellar depletion (diffusion/turbulence — can plausibly deplete ~0.3–0.5 dex, disputed uniformity), nuclear rate uncertainties (largely closed by LUNA etc.), or BBN-era new physics (decaying particles, modified expansion, varying constants — all bounded by D/H and Y_p agreement at % level, leaving little room). Unresolved after ~20 yr; **not** by itself evidence for a specific alternative-gravity model, and any BBN-era modification invoked for it must not spoil D/H=(2.53±0.03)×10⁻⁵.

### 6.5 Small-scale CDM — core-cusp, too-big-to-fail, diversity
- Sales et al. 2022 (Nat. Astron. review) consensus as summarised in Oman 2024/26: missing satellites **solved** (reionisation + feedback + survey completeness); too-big-to-fail **solved for MW/M31 satellites**, weak residual tension in the field; core-cusp **“uncertain”** — baryonic feedback (repeated SN outflows, Pontzen–Governato mechanism) demonstrably creates cores in FIRE/NIHAO-type simulations for M_*~10⁸–10¹⁰ M⊙ haloes, but the *diversity* problem (Oman et al. 2015: at fixed V_max, inner rotation curves vary more than simulations predict) remains the sharpest form. Oman argues kinematic systematics (non-circular motions, inclination, pressure support) inflate inferred diversity.
- SIDM alternative: σ/m~0.5–10 cm² g⁻¹ (velocity-dependent) creates cores; cluster bounds σ/m≲0.47 cm² g⁻¹ (95%, merging clusters, at cluster velocities ~1000 km/s) force velocity dependence.
Sources: https://durham-repository.worktribe.com/OutputFile/5754090 ; https://www.edgechat.ai/cusp-core-problem.
**Rule:** a 2017-style list (“CDM fails on small scales”) is out of date; equally, “feedback solves everything” overstates diversity. MOND’s RAR tightness (§2.5) is the galaxy-scale datum any feedback story must match quantitatively.

### 6.6 JWST early galaxies
- Early (2022–23) claim: Labbé et al. massive candidates at z~7–9 requiring star-formation efficiency ε_*→~1 (Boylan-Kolchin 2023: baryon conversion implausibly ~0.57–0.99 for extremes vs ~0.05–0.1 locally).
- Revisions: spectroscopic follow-up, AGN contamination, bursty SF / top-heavy IMF, and revised stellar masses reduced extremes by factors ~10–50 in some cases (Lu et al. 2025, MNRAS 536, 1018: pre-JWST ΛCDM galaxy-formation model matches UVLFs to z~10, and to z~14 with dust-growth timescale extension). Remaining genuine excess: UV-bright abundance at z≳12–14 is high vs most pre-JWST models; explanations within ΛCDM (burstiness σ_UV~0.8–1.3 mag, high ε_*~3–10% at high z, IMF) vs EDE-enhanced early structure both fit current UVLFs (Shen et al.: EDE benchmark fits z~12 spectroscopic UVLF with no extra calibration, ΛCDM struggles at z≳14).
Sources: https://academic.oup.com/mnras/article/536/1/1018/7909086 ; https://arxiv.org/html/2406.15548
**Status: strain on galaxy-formation models, not a falsification of ΛCDM cosmology. A paper claiming JWST “rules out ΛCDM” must use spectroscopic masses and show ε_*>1 after AGN/burst corrections.**

### 6.7 El Gordo / Bullet velocities
- Asencio, Banik & Kroupa 2021 (MNRAS 500, 5249): El Gordo (ACT-CL J0102-4915, z=0.87, M₂₀₀≈2–3×10¹⁵ M⊙, mass ratio ~3.6 (or 1.5 in other analyses), V_infall≈2500 km/s) — analogue probability in ΛCDM Jubilee simulation → **6.16σ** claim; Bullet at 2.78σ; combined 6.43σ; MOND+νHDM produces analogues more readily. Source: https://academic.oup.com/mnras/article/500/4/5249/5956544?guestAccessKey=82a69f32-f58f-4216-ac34-7f202334d24d
- Counter-arguments (standard in literature, not re-derived here): mass estimates for El Gordo span ~1–3×10¹⁵ M⊙ (lensing vs dynamics vs SZ disagree), infall velocity is model-inferred from hydro simulations (Zhang et al. range 2500–3000 km/s, timing/impact-parameter degenerate), survey-volume / look-elsewhere accounting is contested, and later ΛCDM analyses with lower mass find ~2–3σ rarity. **Status: disputed rarity calculation, sensitive to adopted mass; not a consensus falsification.** Bullet’s *lensing offset* (§3.1) is robust; Bullet’s *velocity rarity* is the contested part — do not conflate them.

### 6.8 Early dark energy for H₀ — ACT/SPT status
- Mechanism: f_EDE ~10% at z_c~3000–4000 shrinks r_s by ~7%, raising CMB H₀ toward ~71–73, at cost of higher Ω_c h² / n_s and higher S₈.
- Poulin et al. 2025 (ACT DR6+DESI DR2): ACT DR6 does **not** favour EDE over ΛCDM but allows larger f_EDE than Planck NPIPE; profile likelihood (with SH0ES-influenced combos) f_EDE=0.09±0.03, H₀=71.0±1.1, residual SH0ES tension ~2σ (down from 3.7σ); Bayesian analyses without SH0ES show prior-volume suppression. Source: https://arxiv.org/abs/2505.08051v1
- SPT-3G D1 AEDE (2026, PRD): CMB alone f_EDE<0.12 (95%, SPT alone), **f_EDE<0.070 (95%, SPT+ACT+Planck)**, tension remains 3.6σ for that combo; +DESI gives mild preference f_EDE=0.055^{+0.024}_{−0.047} (all CMB+DESI), tension 2.6σ; SPT+DESI alone f_EDE=0.081^{+0.037}_{−0.052}, tension 1.5σ. Source: https://doi.org/10.1103/8jjr-7hpb
**Status: EDE is alive but not detected; ground-based CMB has not closed it (contrary to 2021–22 claims based on ACT DR4 / Planck alone), and it does not fully resolve H₀ in CMB-only fits.**

---

## Checklist for the use-case framework (Horndeski disformal + MOND + TeV extra dims + quintessence)

1. c_T: compute at LIGO frequencies *and* cosmologically; state G₄,ₓ, G₅, disformal photon/GW metric assignment. Fail = excluded by 10⁻¹⁵ bound.
2. γ_PPN ≤2.3×10⁻⁵, β, η_N ≤10⁻⁴, MICROSCOPE η≤~3×10⁻¹⁵, Ġ/G≤10⁻¹³ yr⁻¹ — with screening shown, not asserted; give unscreened-environment prediction.
3. CMB: fit Planck+ACT+SPT peaks, lensing A_lens≈1.01±0.02, Ω_c h²≈0.118–0.120, N_eff≈3.044, n_s≈0.965–0.974.
4. BBN: D/H, Y_p at % level; state ΔN_eff at BBN and KK-graviton production.
5. MOND sector: reproduce RAR (g†, scatter ≤0.04 dex intrinsic claim), BTFR, EFE prediction; solve cluster factor-2 and Bullet lensing offset — name the extra clustering component if any.
6. Extra dimensions: state δ/n, M_D convention, KK decay channels; pass monojet (M_D>5.9–11.2 TeV by n), RS (>4.5 TeV at k/M̄=0.1 if applicable), SN1987A (27 / 2.4 TeV for δ=2/3) and NS heating (1700 / 76 TeV) or explicitly invoke and bound the loophole.
7. Dark energy: state w(z) — if w≥−1 (quintessence), quote fit vs DESI w₀wₐ best fit; if crossing, prove stability. Fit DESI DR2 distances to <1% across z=0.1–2.1.
8. Growth: fit S₈ for **both** KiDS-Legacy (0.815) and DES Y6 (0.789) and CMB lensing; give α_B, α_M, μ, Σ predictions.
9. Pulsars/GW: dipole radiation, GW luminosity-distance modification (extra-dim leakage), graviton mass / polarisations.
10. Neutrinos/PBH/DM: Σm_ν within the bound *for its own cosmology*; if DM is PBH/WIMP/field, state f_PBH window or σ_SI vs LZ 2.2×10⁻⁴⁸ cm² line.

## Could not verify / open questions

- Exact ACT DR6 N_eff central value and α_B/α_M posterior numbers for a *specific* parametrisation: literature values are parametrisation- and dataset-specific; this mission retrieved the framework and order-of-magnitude bounds from index extracts, not a single primary table. Do not quote a precise α_B bound without pulling the specific paper (e.g. ACT DR6 extended models, arXiv:2503.14454 lineage, or BOSS EFTofLSS Horndeski paper).
- A single canonical Fermi-LAT dwarf indirect-detection ⟨σv⟩ number and symmetron canonical bound were not extracted to primary-source precision; §4.3/§5.2 flag them as approximate.
- DES Y6 S₈ tension σ differs by projection (1.8σ full-space vs ~2.6σ S₈-only in different versions of arXiv:2601.14559); report.md quotes both.
- GWTC-3 graviton mass differs between preprint (1.27×10⁻²³) and published PRD 2025 (2.42×10⁻²³ eV/c²); both are noted.
- Wide-binary and El Gordo disputes are unresolved by design; no amount of additional index searching settles them — Gaia DR4 and a common blinded pipeline will.
- No pages instructed the agent to do anything outside the mission; no such instructions were followed.

## Sources (primary / authoritative first)

- Planck 2018 VI: https://arxiv.org/abs/1807.06209
- ACT DR6 power spectra & ΛCDM: https://arxiv.org/abs/2503.14452v1
- SPT-3G D1: https://arxiv.org/abs/2506.20707v1 ; SPT-3G lensing/EE PRD: https://par.nsf.gov/servlets/purl/10608111
- DESI DR2 BAO: https://arxiv.org/abs/2503.14738v1 ; Bayesian critique: https://arxiv.org/abs/2511.10631v1
- DES Y6: https://arxiv.org/abs/2601.14559 ; KiDS-Legacy: https://cris.unibo.it/retrieve/e318bd01-0c3c-4527-a4ca-8edf9620baaf/wright_cosmo_2025.pdf ; S₈ review (secondary): https://arxiv.org/html/2602.12238v1/
- PDG BBN 2024: https://pdg.lbl.gov/2024/reviews/rpp2024-rev-bbang-nucleosynthesis.pdf ; PDG Extra Dimensions 2023: https://pdg.lbl.gov/2023/reviews/rpp2023-rev-extra-dimensions.pdf
- GW170817 / Horndeski: https://ar5iv.labs.arxiv.org/html/1710.06394 ; LVK GWTC-3 TGR published: https://authors.library.caltech.edu/records/1n47f-fna07/files/PhysRevD.112.084080.pdf and https://dcc.ligo.org/LIGO-P2100275-v13/public
- Solar System / pulsars compilations: https://yolonomy.github.io/cosmo/modified_gravity/validation_GR/ ; https://ar5iv.labs.arxiv.org/html/1402.5594 ; https://arxiv.org/pdf/2507.03983
- SPARC RAR (Desmond 2023): https://pure.port.ac.uk/ws/portalfiles/portal/81209181/stad2762.pdf
- Wide binaries (Banik lineage): https://arxiv.org/pdf/2504.07569 ; status page: https://blackhole.org/tests-of-gravity/wide-binary-gravity-tests/
- AeST review/phenomenology: https://academic.oup.com/mnras/article/531/1/272/7670620
- f(R)/chameleon clusters: https://link.aps.org/accepted/10.1103/PhysRevD.92.044009 ; http://pure.port.ac.uk/ws/portalfiles/portal/4625227/1171.full.pdf
- PBH window: https://inspirehep.net/files/68d1800fcf463ca0e4ecfbea3a6df9c8
- EDE: https://arxiv.org/abs/2505.08051v1 ; SPT AEDE: https://doi.org/10.1103/8jjr-7hpb
- JWST: https://academic.oup.com/mnras/article/536/1/1018/7909086 ; https://arxiv.org/html/2406.15548
- El Gordo: https://academic.oup.com/mnras/article/500/4/5249/5956544?guestAccessKey=82a69f32-f58f-4216-ac34-7f202334d24d
- Cosmic chronometers DESI: https://academic.oup.com/mnras/article/544/4/3064/8316128?searchresult=1
- H₀ compilations (secondary, for CCHP/SH0ES 2025 values): https://icosmos.co.uk/hubble-tension/ ; https://www.nexthorizon.space/2026/09/hubble-tension-explained.html
- LZ listing: https://profiles.lbl.gov/19012-kevin-lesko/publications ; direct-detection compilation: https://www.edgechat.ai/exclusion-limits-in-dark-matter-searches.
- EHT compilation: https://www.edgepedia.org/event-horizon-telescope
