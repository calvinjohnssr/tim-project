# Academy 04 — The Dark Sector's Full Taxonomy: Every Dark-Matter Candidate Class, Every Dark-Energy Class, and the Interacting Sector, Scored Against the Data as They Stand in Late 2026

**Project:** Tim Reynolds UDO-EFT — research-frontier study series
**Cluster:** (4) The dark sector's full taxonomy
**Date of writing:** 16 December 2026 (America/Chicago)
**Companion clusters:** NASA/CERN benchmark, unified dark sector basics, coupled scalars, superfluid/BEC dark matter (covered in depth elsewhere in this library — cross-referenced here, not duplicated)

---

## 1. Scope, method, and the evidentiary standard

### 1.1 What this document is for

UDO-EFT makes two composition claims about the total dark sector:

1. **No particle dark matter** — in the project's notation, $M_{\rm DM}=0$ as a claim about the *total* sector: the phenomena normally attributed to a cold, collisionless particle species are instead produced by a condensate medium.
2. **Dark energy from a thawing scalar with $\Lambda = 0$** — the cosmological constant is not a fundamental input (it appears, if at all, as an integration constant), and the acceleration is driven by a scalar field that was frozen by Hubble friction at early times ($w \simeq -1$) and has only recently begun to roll ($w > -1$ today, evolving).

Neither claim can be judged in isolation. A claim that "there is no particle" is a claim against *every* particle candidate class simultaneously, each of which has its own experimental programme, its own null results, and its own surviving parameter space. A claim that "a thawing scalar does it" is a claim that must be ranked against $\Lambda$, against freezing quintessence, against phantom and crossing models, against coupled models, against modified gravity, and against early dark energy — on the *same* data, with the *same* scoring.

This document therefore builds the complete competitive landscape:

- **Section 3** — every dark-matter (DM) candidate class, what would count as evidence for it, what has actually been searched, and its status in late 2026.
- **Section 4** — every dark-energy (DE) class, and its *scored* status against DESI DR2 BAO + Planck CMB + Type Ia supernovae (SNe Ia), the combination that currently drives the field.
- **Section 5** — interacting dark-sector models proper: coupled quintessence, phenomenological DM–DE energy exchange, and unified models (Chaplygin gas and descendants), including their perturbation-level fate.
- **Section 6** — the synthesis scoreboard: the empirical status of the whole dark sector as it stands in late 2026.
- **Section 7** — project use: the exact questions this landscape arms for UDO-EFT, and the frontier gaps where the literature does not yet give a verdict.

### 1.2 Sources and rules

The standard applied throughout, per the project rules, is:

- **Primary sources only** for numbers: DESI Collaboration papers, Planck Collaboration papers, Particle Data Group (PDG) reviews, and the experimental collaborations themselves (LZ, XENON, PandaX, ADMX, CAST, MicroBooNE, KATRIN, ACT, SPT). Where a number comes from an independent re-analysis rather than the collaboration, it is labelled as such.
- **Numbers as published.** No number in this document has been re-derived, rescaled, or "improved." Where two published analyses disagree, both are given.
- **Disputed results get both sides.** This matters most for (i) the DESI preference for evolving dark energy — its statistical significance *and* its dependence on which supernova compilation is used, including the published systematics critiques and the collaborations' replies; and (ii) early dark energy, where Bayesian and profile-likelihood analyses of the same data reach visibly different conclusions because of prior-volume effects.
- **Background fits are not perturbation fits.** A model that matches the expansion history $H(z)$ but fails the growth of structure, the CMB anisotropy spectrum, or the matter power spectrum is recorded as failed, not as viable. This is the lesson of the Chaplygin gas (Section 5.3) and it applies with full force to any unified or condensate model, including UDO-EFT itself.

### 1.3 The reference datasets

Four data pillars recur in every scored comparison below. Their published headline numbers are collected here so that later sections can cite them compactly.

**DESI DR2 BAO** (DESI Collaboration, *DESI DR2 Results II*, arXiv:2503.14738, Phys. Rev. D 2025). Baryon acoustic oscillation (BAO) distances from more than 14 million galaxies and quasars over three years of operation, plus DESI Ly$\alpha$ forest BAO. In flat $\Lambda$CDM, DESI DR2 BAO gives $\Omega_m = 0.2975 \pm 0.0086$, with $H_0 = 68.51 \pm 0.58\ {\rm km\,s^{-1}\,Mpc^{-1}}$ in the collaboration's combined summary. The BAO-preferred parameters are in **mild, $2.3\sigma$ tension** with those determined from the CMB under $\Lambda$CDM, although DESI is consistent with the acoustic angular scale $\theta_*$ measured by Planck. That internal tension is the engine of almost everything in Section 4: extra freedom in the dark-energy sector is, in large part, being used to reconcile BAO with the CMB.

**Planck CMB** (Planck Collaboration 2018 results, PR3; increasingly supplemented by the NPIPE/PR4 reprocessing, and by ACT DR6 and SPT-3G at small angular scales). Planck fixes the early-universe side of every fit: the sound horizon $r_d$, the physical matter density, and — through lensing and the integrated Sachs–Wolfe effect — part of the late-time growth.

**Supernovae Ia.** Three compilations are used by DESI, and *they do not agree with each other at the level the dark-energy question now requires*:

| Compilation | Construction | DESI DR2 + CMB preference for CPL over $\Lambda$CDM |
|---|---|---|
| Pantheon+ (Scolnic et al. 2022) | 1,550 spectroscopically confirmed SNe, heterogeneous surveys, carefully cross-calibrated | $2.8\sigma$ |
| Union3 (Rubin et al. 2023) | 2,087 SNe, Bayesian hierarchical (UNITY) treatment, largely the same underlying supernovae as Pantheon+ | $3.8\sigma$ |
| DES Y5 / DES-SN5YR (DES Collaboration 2024) | 1,635 photometrically classified SNe from one homogeneous survey (DES) plus a low-redshift external anchor sample | $4.2\sigma$ |

The spread $2.8$–$4.2\sigma$ for *the same BAO and CMB data* is the single most important caveat in the current dark-energy literature, and Section 4.9 treats the dispute in full.

**Growth / redshift-space distortions ($f\sigma_8$).** Expansion history alone cannot distinguish many of the models in this document. The growth rate of structure — measured through redshift-space distortions, weak lensing, and CMB lensing — is the second axis. The project scores models on a 28-point instrument combining DESI DR2 BAO + Planck priors + Pantheon+ + $f\sigma_8$ (see §1.4).

### 1.4 The project's own scoring instrument — and how it differs from the literature's

The project scores the expansion history on a fixed 28-point instrument (DESI DR2 BAO distance points + Planck priors + Pantheon+ supernova distances + $f\sigma_8$ points), obtaining:

| Model, on the project's 28-point instrument | $\chi^2$ |
|---|---|
| DESI CPL best fit ($w_0 w_a$CDM) | 29.8 |
| Project / UDO line | 34.7–35.3 |
| $\Lambda$CDM | 57.0 |

Three cautions must travel with this table wherever it is used:

1. **These are project-instrument numbers, not DESI-published numbers.** DESI's own model comparisons are made with full likelihoods (thousands of supernovae, full CMB power spectra, full BAO covariance), and are quoted as $\Delta\chi^2$ or as a Gaussian-equivalent significance for the two extra CPL parameters. The 28-point instrument is a compressed, transparent scoring device — useful precisely because every model can be run through the identical points — but its absolute $\chi^2$ values cannot be compared with collaboration $\chi^2$ values, and its *differences* are systematically larger than full-likelihood differences because compression discards the data combinations in which $\Lambda$CDM does well.
2. **The ordering is the robust part.** On the project instrument, as in the full likelihoods, CPL fits better than the UDO line, and the UDO line fits much better than $\Lambda$CDM. The *gap* UDO-to-CPL ($\approx 5$–$5.5$ in $\chi^2$ on the instrument) is the quantity the project must close or explain; the gap UDO-to-$\Lambda$CDM ($\approx 22$) is not, by itself, evidence for UDO over any other dynamical model, because *every* model with the right kind of freedom gains most of that improvement (Section 4).
3. **A background-only score is a necessary, not sufficient, condition.** No entry in the table above has yet earned anything until it also passes perturbations: CMB anisotropies at the spectrum level, matter power spectrum shape, and $f\sigma_8$ as a function of redshift — not merely as compressed points. Section 7 turns this into explicit questions.

### 1.5 One-paragraph summary of the whole landscape

As of late 2026: **no dark-matter particle has been detected by any method** — direct, indirect, or collider — despite four decades of searching and, for WIMPs, sensitivity improvements of more than three orders of magnitude past the original "miracle" target. The null landscape is now itself a measurement: it excludes the simplest WIMP models, squeezes axions into ever-narrower scanned windows (while leaving most of the QCD axion band unscanned at benchmark sensitivity), confines primordial black holes (under standard Hawking evaporation) essentially to one asteroid-mass window, pushes fuzzy dark matter's canonical mass up by roughly two orders of magnitude, and closes the simplest eV-scale sterile-neutrino story. Simultaneously, the *gravitational* evidence for a dark sector has only strengthened. On the dark-energy side, $\Lambda$CDM still fits every individual dataset acceptably, but the *combination* of DESI BAO with the CMB prefers — at $3.1\sigma$ without supernovae, $2.8$–$4.2\sigma$ with them — an equation of state that evolves and, in the CPL parametrisation, crosses $w=-1$. No single-field canonical scalar can cross $w=-1$; that one theoretical fact is what makes the current moment interesting, and it is the opening through which coupled, multi-field, modified-gravity, and condensate models — UDO-EFT among them — must make their case. None has yet done so decisively: the best physical (non-phenomenological) models recover roughly two-thirds to nine-tenths of CPL's improvement over $\Lambda$CDM, and none is *required* by the data.

---

## 2. What any dark-sector claim must first survive: the gravitational evidence

Before the taxonomy, the fixed points. These are not model-dependent interpretations; they are the observations that eliminated "no dark sector at all" long ago, and any replacement for particle DM — condensate, modified inertia, or anything else — must reproduce *all* of them, at the precision stated, simultaneously.

- **CMB acoustic peaks (Planck).** The relative heights of the acoustic peaks measure the baryon density and the total matter density separately. Planck gives $\Omega_b h^2 \approx 0.0224$ and $\Omega_c h^2 \approx 0.120$ — i.e. roughly five times as much non-baryonic as baryonic matter — from the physics of the photon–baryon plasma at $z \approx 1100$, before any galaxies existed. A model with only baryons cannot fit the peak structure at any parameter choice.
- **BAO scale and shape.** The same sound horizon appears as a standard ruler in galaxy clustering from $z \approx 0.1$ to $z \approx 4$ (DESI DR2), with the amplitude and broadband shape requiring the same matter budget.
- **Big Bang nucleosynthesis.** Deuterium and helium abundances independently cap the baryon density at the Planck value, closing the "the dark matter is just dim baryons" exit for the bulk of the sector (MACHO microlensing surveys closed most of the compact-baryonic-object version separately — see §3.7).
- **Gravitational lensing, including dissociative mergers.** In the Bullet Cluster (1E 0657-56) and a sample of similar mergers, the lensing mass peaks are spatially offset from the X-ray-emitting gas (which contains most of the baryons) and coincident with the galaxies. Whatever carries the mass passed through the collision nearly collisionlessly while the gas was ram-pressure stripped. This single observation class constrains both modified-gravity-only explanations (which must still put the lensing where the baryons are not) and self-interacting models (§3.8).
- **Structure growth.** The observed matter power spectrum, from CMB lensing through galaxy surveys to the Ly$\alpha$ forest at $z \sim 2$–$5$, requires a component that was already clustering before recombination and that clusters on all scales down to at least $\sim$100 kpc with very small pressure or free-streaming suppression — quantified per candidate in Section 3.
- **Galaxy rotation curves and the baryonic Tully–Fisher / radial-acceleration relations.** Extended, flat rotation curves and the tight correlation between the baryonic distribution and the total acceleration are the small-scale face of the same evidence. These relations are the strongest *phenomenological* argument of the modified-inertia school and, equally, a precision target any condensate medium must reproduce rather than merely gesture at.

**The asymmetry that defines 2026:** the gravitational evidence is at discovery-level significance many times over, while the particle evidence is exactly zero. Every class below lives in the space between those two facts.

---

## 3. Dark-matter taxonomy: every candidate class and its experimental status

### 3.0 Master status table

Status key: **Excluded as all of DM** = the class, in its standard form, cannot constitute the whole dark sector; **Squeezed** = viable only in a narrowed window; **Open** = largely untested at the relevant sensitivity; **Null** = searched, no signal, search continuing.

| # | Class | Canonical mass / scale | Primary search channels | Status, late 2026 |
|---|---|---|---|---|
| 1 | WIMPs (thermal relic, weak-scale) | $\sim$1 GeV – 100 TeV | Direct (Xe/Ar TPCs), collider, indirect | **Null + squeezed.** Simplest models excluded; neutrino fog reached at low mass |
| 2 | Sub-GeV / light DM (dark-photon etc. mediators) | keV – GeV | Electron recoils, absorption, accelerators | **Null + open.** Large model space, rapidly improving limits |
| 3 | QCD axion | $\sim\mu$eV – meV | Haloscopes (ADMX…), helioscopes (CAST) | **Null + open.** Benchmark sensitivity over $\sim$2.7–5.4 $\mu$eV only |
| 4 | ALPs (generic) | $10^{-33}$ eV – GeV+ | Haloscopes, helioscopes, LSW, astrophysics | **Null + open.** Vast plane, thin coverage |
| 5 | Fuzzy / ultralight scalar DM | $\sim 10^{-22}$ eV canonical | Ly$\alpha$, subhalo counts, stellar dynamics | **Canonical window excluded as all of DM**; survives heavier or as a fraction |
| 6 | Sterile neutrinos — keV (DM) | $\sim$1–50 keV | X-ray lines, Ly$\alpha$, phase space | **Squeezed hard.** Non-resonant production essentially closed; resonant windows remain |
| 7 | Sterile neutrinos — eV (oscillation anomalies) | $\sim$1 eV | Short-baseline oscillations, $\beta$-decay kinks | **Single-sterile explanation excluded (2025)**; anomalies themselves partly unresolved |
| 8 | Primordial black holes | $10^{17}$–$10^{22}$ g (asteroid window) | Microlensing, evaporation, dynamics, GWs | **Excluded as all of DM except the asteroid window** (standard evaporation) |
| 9 | Self-interacting DM (SIDM) | any, with $\sigma/m \sim 0.1$–$10\ {\rm cm^2\,g^{-1}}$ at dwarf velocities | Cluster mergers, halo shapes, core sizes | **Viable only velocity-dependent**; constant $\sigma/m \gtrsim 0.5\ {\rm cm^2\,g^{-1}}$ at cluster velocities excluded |
| 10 | Warm DM (generic thermal relic) | $\gtrsim$ few keV | Ly$\alpha$ forest, satellite counts | **Squeezed.** $m \gtrsim 5$ keV-class lower bounds (analysis-dependent) |
| 11 | Superfluid / BEC DM | $\sim$eV-scale boson, condensate in halos | Rotation curves, lensing, mergers | *Cross-reference only — covered in the superfluid/BEC cluster of this library* |
| 12 | Composite / dark-sector DM (dark atoms, nuggets, Q-balls, mirror matter…) | model-dependent, keV – macroscopic | Direct (non-standard recoils), astrophysics, CMB | **Open, fragmented.** No flagship constraint; bounded case-by-case |
| 13 | Non-particle alternatives (modified inertia/gravity) | — | All gravitational probes | Must reproduce §2 in full; dissociative-merger lensing remains the hardest test |

The rest of this section expands each row with the published numbers.

### 3.1 WIMPs: the flagship candidate, and the post-LZ landscape

**The idea.** A stable particle with mass near the electroweak scale and interactions of roughly weak strength, produced thermally in the early universe, automatically freezes out with approximately the observed relic density — the "WIMP miracle." Benchmark spin-independent (SI) WIMP–nucleon cross-sections for the classic supersymmetric realisations sat around $10^{-44}$–$10^{-46}\ {\rm cm^2}$.

**Direct detection — the headline numbers (PDG 2026 review of WIMP and DM searches; collaboration papers).** Three liquid-xenon dual-phase time-projection chambers now dominate:

| Experiment | Site / target | Published SI limit (90% CL) | Notes |
|---|---|---|---|
| LZ (LUX-ZEPLIN) | SURF, USA; 7 t active Xe | $2.2 \times 10^{-48}\ {\rm cm^2}$ at $40\ {\rm GeV}$ (2024 result, 280 live days, 4.2 t·yr, PRL 135, 011802 (2025)) | World-leading above $\sim$9 GeV in that release |
| LZ, Dec 2025 release | 417 live days (Mar 2023–Apr 2025) | World's best limits above $\sim$5 GeV; first LZ search extending down to 3 GeV | No signal. First detection of $^8$B solar neutrinos via CE$\nu$NS at $4.5\sigma$ — the neutrino fog arriving in data, not in projection |
| XENONnT | LNGS, Italy; 5.9 t Xe | $\sim 1.7 \times 10^{-47}\ {\rm cm^2}$ at $\sim$30 GeV (earlier runs); $\sim 1.06 \times 10^{-47}\ {\rm cm^2}$ at 28 GeV in the 2023–2025 compilation | Also reports $^8$B CE$\nu$NS at $2.73\sigma$ |
| PandaX-4T | Jinping, China; 4 t Xe | $\sim 1.4 \times 10^{-47}\ {\rm cm^2}$ at $\sim$30 GeV | $^8$B CE$\nu$NS at $2.64\sigma$ |

Argon (DarkSide-50, and the 20-tonne DarkSide-20k under construction), cryogenic crystals (SuperCDMS, CRESST, EDELWEISS — leading at sub-GeV masses), and bubble chambers (PICO, leading for spin-dependent proton couplings) fill in the mass and coupling planes. **Every search is null.** The spin-dependent and inelastic planes are less constrained than the SI plane but equally signal-free.

**The neutrino fog.** Solar ($^8$B), atmospheric, and diffuse-supernova neutrinos scatter coherently off target nuclei (CE$\nu$NS) and produce nuclear recoils indistinguishable event-by-event from WIMP recoils. The cross-section at which neutrino events accumulate to roughly one per kg per year — $\sigma_{\rm SI} \sim 10^{-49}\ {\rm cm^2}$ at $m_\chi \sim 30$ GeV — was long called the "neutrino floor"; the modern term is **fog**, because with sufficient exposure, spectral and (eventually) directional information, experiments can in principle push *into* it at diminishing returns rather than hitting a hard wall. The operational facts for 2026: (i) LZ is within roughly an order of magnitude of the fog at its best mass; (ii) all three xenon experiments have now *detected* the $^8$B component of the fog; (iii) the planned XLZD/DARWIN-class 40–60 t detector is designed to reach $\sim 10^{-49}\ {\rm cm^2}$ in the 2030s and would then be fog-limited across much of its mass range. Directional detection (CYGNUS and related concepts) is the proposed route through the fog; it is not yet at competitive exposure.

**Collider status.** LHC searches for DM (mono-jet, mono-$X$, mediator resonances, disappearing tracks, long-lived particles) are null across the board. Their limits are powerful for specific mediator models but are *not* model-independent exclusions of thermal WIMPs: for heavy or weakly coupled mediators the collider reach falls well short of the direct-detection reach, and vice versa. The honest statement is complementarity with no signal in either.

**Indirect detection.** Gamma rays (Fermi-LAT dwarf spheroidals — the cleanest channel — plus H.E.S.S./MAGIC/CTA on the Galactic centre), antiprotons and positrons (AMS-02), and neutrinos (IceCube, Super-Kamiokande) are all null for DM annihilation or decay at the thermal-relic cross-section $\langle\sigma v\rangle \approx 3\times10^{-26}\ {\rm cm^3\,s^{-1}}$ over most of the $\sim$10 GeV – few TeV range for the classic annihilation channels. The long-standing Galactic-centre GeV excess remains disputed between DM and unresolved millisecond-pulsar interpretations; it is not a detection. The AMS-02 antiproton and positron spectra likewise have published DM interpretations and published astrophysical interpretations; neither is accepted as a signal.

**The post-LZ mood — stated precisely.** It is *not* correct to say "WIMPs are ruled out." It is correct to say:

- The *specific* models that motivated the first generation of searches — minimal supersymmetric neutralinos with standard cosmology and standard halo assumptions — are excluded over most of their natural parameter space.
- Surviving WIMP space is real but structured: heavier masses (TeV-scale and above, where direct-detection rates fall as $1/m_\chi$), suppressed couplings (Higgsino- and wino-like states with loop-level SI cross-sections near or in the fog), inelastic or momentum-suppressed scattering, and non-standard cosmologies all remain open.
- The field's centre of gravity has measurably shifted: toward sub-GeV DM, toward axions, toward wave-like DM, and toward accepting that the next xenon generation may be the *last* decisive one for the classic SI WIMP.

**Project relevance.** A no-particle-DM claim does *not* get credit for the WIMP nulls beyond this: the nulls exclude particular particles, not the particle hypothesis. What the nulls do establish — and what UDO-EFT may fairly cite — is that after sensitivity gains of $>10^3$ past the original target, the *simplest* particle story has failed every direct test, so the prior on "the sector is something else" is no longer negligible. The burden remains symmetric: the condensate must still reproduce §2.

### 3.2 Sub-GeV and light dark matter

Below $\sim$1 GeV, nuclear recoils fall below detector thresholds and the search moves to electron recoils, absorption, and the Migdal effect (XENONnT, LZ, PandaX electron-recoil and Migdal analyses; SENSEI, DAMIC-M, SuperCDMS silicon; DarkSide-50 argon). PDG 2026 lists, for example, XENONnT light-DM limits explicitly described as probing "near the edge of the neutrino fog" at MeV–GeV masses. Accelerator and fixed-target programmes (NA64, LDMX (proposed), Belle II, MiniBooNE-DM) probe the mediator side. Status: entirely null, but this is the *least* explored of the particle planes — limits improve by orders of magnitude per experimental generation, and large regions (especially for freeze-in production, where couplings are far below thermal targets) are in practice untestable by any funded experiment. A no-particle claim cannot be falsified from this corner, and cannot draw support from it either; it is simply open.

### 3.3 The QCD axion: haloscopes, helioscopes, and the unscanned band

**The idea.** The Peccei–Quinn solution to the strong-CP problem predicts a light pseudoscalar. If the Peccei–Quinn symmetry broke after inflation, lattice-informed estimates concentrate the DM axion mass in the $\mathcal{O}(1$–$100)\ \mu$eV range; if before inflation, the mass is set by the initial misalignment angle and can range far wider ($\sim\mu$eV–meV commonly quoted). Two benchmark photon couplings bracket the model line: KSVZ (hadronic, larger $|g_{a\gamma\gamma}|$) and DFSZ (grand-unified, smaller).

**Haloscope status — ADMX (the flagship).** A haloscope converts halo axions to photons in a strong magnetic field inside a tuned resonant cavity (Sikivie). ADMX (7.6–7.8 T, dilution-refrigerated, near-quantum-limited amplifiers) has reached *benchmark-model sensitivity* — the first and still the only technique to do so — but only over the frequencies it has scanned:

- **3.27–3.34 $\mu$eV** (792–807 MHz): DFSZ axions excluded at 90% CL assuming axions are 100% of the local halo density $\rho_a = 0.45\ {\rm GeV\,cm^{-3}}$ (Goodman et al., ADMX, PRL 134, 111002 (2025), arXiv:2408.15227).
- **4.54–5.41 $\mu$eV** (1.10–1.31 GHz): sensitivity *better than KSVZ* across the range; KSVZ axions excluded at 90% CL throughout, including at fractional halo densities (Carosi et al., ADMX, PRL 135, 191001 (2025), arXiv:2504.07279).
- Cumulative ADMX coverage at DFSZ-to-KSVZ depth now spans roughly **2.7–5.4 $\mu$eV**, with gaps at cavity mode crossings.

Complementary haloscopes cover other windows at or approaching benchmark depth in places: HAYSTAC (higher masses, $\sim$17–24 $\mu$eV region, quantum-enhanced), CAPP (Korea, multiple cavities, $\sim$10–14 $\mu$eV region), ORGAN (Australia, $\sim$60–110 $\mu$eV, pathfinding), RADES, CAST-CAPP, and the dielectric haloscope MADMAX (designed for $\sim$40–120 $\mu$eV, in development). The defining problem is *scan rate*: sensitivity at fixed coupling scales brutally with frequency and volume, so the full post-inflation band $1$–$100\ \mu$eV at DFSZ depth is a multi-decade programme even with all current efforts combined. **Status: null, genuinely open, and the most "alive" of the classic particle programmes** — because unlike the WIMP, the axion's benchmark parameter space has been only fractionally tested.

**Helioscopes.** CAST (CERN, 9 T LHC dipole tracking the Sun) sets the best laboratory limit on solar axions: $g_{a\gamma\gamma} < 5.8 \times 10^{-11}\ {\rm GeV^{-1}}$ at 95% CL for $m_a \lesssim 0.02$ eV (CAST, PRL 133, 221005 (2024), arXiv:2406.16840) — comparable to the horizontal-branch-star astrophysical bound ($g_{10} \lesssim 0.66$, i.e. $\approx 6.6\times10^{-11}\ {\rm GeV^{-1}}$). The next-generation IAXO (with BabyIAXO under construction as its pathfinder) targets a few $\times 10^{-12}\ {\rm GeV^{-1}}$, an order of magnitude-plus deeper, and would probe a substantial slice of QCD-axion model space in the meV range as well as generic ALPs. Helioscopes test *production in the Sun*, not the halo, so a helioscope null never excludes axion DM by itself — a distinction project documents should keep exact.

**Light-shining-through-walls** (ALPS II and successors) probes photon-coupled ALPs independently of any astrophysical assumption; ALPS II's first science run (2024) set limits roughly twenty times stronger than previous LSW results for $m_a \lesssim 0.1$ meV. Null.

### 3.4 Axion-like particles (ALPs) in general

Dropping the QCD relation between mass and coupling opens a two-dimensional plane spanning $m_a \sim 10^{-33}$ eV to GeV scales. Constraints are a patchwork: haloscopes and helioscopes (photon coupling), stellar cooling (photon and electron couplings), CMB and large-scale structure (ultralight end — §3.5), gamma-ray propagation (photon coupling at neV–$\mu$eV), and laboratory experiments. No region of the generic ALP plane is "the" prediction in the way the QCD axion band is; consequently ALPs are simultaneously the hardest class to exclude and the weakest as an *explanation* — a point that cuts both ways for UDO-EFT, whose scalar sector must be careful not to drift into the same unfalsifiability (see §7).

### 3.5 Fuzzy / ultralight dark matter: the canonical window closes

**The idea.** A boson so light ($m \sim 10^{-22}$ eV) that its de Broglie wavelength in galactic halos is $\sim$kpc. Quantum pressure then suppresses structure below that scale and produces solitonic cores in halo centres — originally advertised as solving the small-scale puzzles of cold DM (missing satellites, cusp–core, too-big-to-fail) while behaving as CDM on large scales. It is a *wave* DM model: the field is a classical condensate on galactic scales — which is precisely why this section matters to a condensate-based project, and why its fate is a warning as much as an opportunity.

**The bounds (as published):**

- Iršič et al. (PRL 119, 031302 (2017)), Ly$\alpha$ forest + hydrodynamic simulations: $m > 2.0 \times 10^{-21}$ eV (2$\sigma$, combined XQ-100 + HIRES/MIKE), rising to $3.75\times10^{-21}$ eV under a smoother IGM thermal history. Masses $1$–$10 \times 10^{-22}$ eV — the entire advertised window — "ruled out at high significance."
- Rogers & Peiris (PRL 126, 071302 (2021)), Ly$\alpha$ with a robust IGM modelling method: $m_a > 2 \times 10^{-20}$ eV at 95% credibility for ultralight axions constituting *all* the DM — an order of magnitude stronger, disfavouring the canonical $10^{-22}$–$10^{-21}$ eV range at $>99.7\%$ credibility.
- Independent pressure from the subhalo mass function ($m \gtrsim 2.1\times10^{-21}$ eV), Milky Way satellite counts, stellar-stream and dwarf-galaxy dynamics, and (for the lightest masses, $\lesssim 10^{-23}$ eV) Planck CMB limits on the fraction.

**Status.** Pure fuzzy DM at $10^{-22}$ eV is **excluded as the whole dark sector** by multiple independent probes. The class survives in three reduced forms: (i) at higher mass, $m \gtrsim 10^{-20}$ eV, where it becomes observationally nearly indistinguishable from CDM on currently probed scales (and correspondingly loses its original motivation); (ii) as a *subdominant fraction* of the DM (bounds weaken roughly with the fraction); (iii) in multi-field "axiverse" mixtures. **Lesson for any condensate model, recorded here because it is the closest historical analogue to UDO-EFT's DM side:** a wave/condensate medium does not get to choose only its successes. The same wave dynamics that produces cores also sets a Jeans scale, suppresses the high-redshift matter power spectrum, and alters subhalo abundances — and those side-effects, not the cores, are what the data killed first. Any condensate DM proposal must publish its effective Jeans scale and its linear power spectrum and submit to the Ly$\alpha$ bound in its own variables (§7, Q3).

### 3.6 Sterile neutrinos: two different candidates sharing one name

The literature's "sterile neutrino" covers two almost unrelated hypotheses, and conflating them is a common error. They are separated here.

**(a) keV-scale sterile neutrinos as DM.** A right-handed neutrino with mass $\sim$keV, produced in the early universe by mixing with active neutrinos. Non-resonant (Dodelson–Widrow) production ties the relic abundance to the mixing angle, which is then bounded from above by X-ray searches (the radiative decay $\nu_s \to \nu + \gamma$ produces a line at $E = m_s/2$; NuSTAR, XMM-Newton, Chandra, INTEGRAL all null) and from below by structure formation (the particle is warm — §3.10: Ly$\alpha$ bounds translate to $m_s \gtrsim 24$–$28$ keV for the non-resonant momentum distribution). The two bounds have essentially **closed the Dodelson–Widrow window**. Resonant production (Shi–Fuller, requiring a large lepton asymmetry) and production from scalar decays reopen parameter space at lower mixing; those windows are squeezed but not closed. The claimed 3.5 keV X-ray line (2014, from stacked clusters and M31) was not confirmed by subsequent observations (including dedicated blank-sky and Hitomi-era analyses) and is treated by the field as not established — a model case of an anomaly that died under scrutiny rather than under a single decisive experiment. Tremaine–Gunn phase-space bounds from dwarf galaxies add a model-independent floor of order $m_s \gtrsim$ a few hundred eV–keV depending on assumptions.

**(b) eV-scale sterile neutrinos and the short-baseline anomalies.** For thirty years, four anomalies suggested a $\sim$1 eV sterile state: LSND (appearance excess), MiniBooNE (appearance excess, combined LSND+MiniBooNE significance once quoted at $6.0\sigma$), the reactor antineutrino anomaly (a flux deficit), and the gallium anomaly (a source deficit, reaffirmed by BEST in 2022 at a rate ratio $0.80 \pm 0.05$, combined gallium significance $>5\sigma$, best fit $\sin^2 2\theta_{ee} \approx 0.34$, $\Delta m^2 \approx 1.25\ {\rm eV^2}$). The fate of each leg, as of late 2026:

- **Reactor anomaly: largely dissolved by flux re-evaluation.** Revised reactor flux models (conversion and summation calculations through 2021) reduced the deficit to roughly $1\sigma$. Dedicated short-baseline reactor experiments (DANSS, NEOS, PROSPECT, STEREO) see no oscillation pattern. (A 2026 re-analysis using the 2023 summation model revives a $\sim 2.2\sigma$ deficit — recorded here for completeness; it does not restore an oscillation signal, which is what a sterile neutrino requires.)
- **LSND/MiniBooNE appearance: the single-sterile explanation was excluded in December 2025.** MicroBooNE, using a liquid-argon TPC in *two* Fermilab beams simultaneously (breaking the appearance/disappearance degeneracy), excluded the single light sterile-neutrino interpretation of LSND and MiniBooNE at **95% CL** (MicroBooNE Collaboration, *Nature*, 3 December 2025, doi:10.1038/s41586-025-09757-7), and excluded a notable portion of the gallium-anomaly parameter space as well. Crucially, MicroBooNE excluded the *explanation*, not the *observation*: the MiniBooNE electron-like excess remains in the data, unexplained by a single sterile neutrino. The Short-Baseline Neutrino programme (SBND now taking data, ICARUS operating) tests multi-sterile and other exotic explanations.
- **Gallium / Neutrino-4: independently attacked by KATRIN.** KATRIN's search for a kink in the tritium $\beta$-decay spectrum (36 million electrons, campaigns KNM1–KNM5) found no sterile signal (*Nature*, December 2025): the Neutrino-4 best-fit point ($\Delta m^2_{41} = 7.3\ {\rm eV^2}$, $m_4 \approx 2.7$ eV) is **rejected at 99.99% CL**, and the combined gallium (BEST/GALLEX/SAGE) best fit is excluded at **96.56% CL**.

**Status.** The eV sterile neutrino as the explanation of the short-baseline anomalies is, in its single-state form, **closed** — the cleanest "anomaly lifecycle completed" story in the sector. keV sterile DM survives only in non-minimal production channels. Neither version currently competes with UDO-EFT; both are recorded because a "full taxonomy" that omitted the field's most instructive rise-and-fall would mislead the project's sense of how anomalies actually die: slowly, by flux recalculation and degeneracy-breaking experiments, not by headlines.

### 3.7 Primordial black holes: one window, and one speculative reopening

**The idea.** Black holes formed from large primordial density fluctuations in the first second are DM without any new particle. They are constrained across $\sim$20 decades of mass by: evaporation products (extragalactic gamma-ray background, BBN, CMB spectral distortions and anisotropies) at low mass; microlensing (MACHO/EROS/OGLE, Subaru-HSC, and now Roman-era surveys) from $\sim 10^{-11}\ M_\odot$ upward; dynamical effects (wide binaries, dwarf-galaxy heating, globular clusters); accretion signatures in the CMB at high mass; and gravitational-wave merger rates.

**The standard result** (Carr et al. 2021 and updates; Gorton & Green, *SciPost Phys.* 2024, "How open is the asteroid-mass primordial black hole window?"): for a monochromatic mass function, PBHs can constitute all of the DM ($f_{\rm PBH}=1$) **only in the asteroid-mass window**

$$10^{17}\ {\rm g} \lesssim M_{\rm PBH} \lesssim 10^{22}\ {\rm g} \qquad (\sim 10^{-16}\text{–}10^{-11}\ M_\odot).$$

Gorton & Green (2024) add the essential refinement: for *extended* mass functions, current constraints narrow the window but leave it open unless the mass function is wider than expected; prospective evaporation and microlensing constraints could close it entirely, depending on the mass function's width and tails. Everywhere else, $f_{\rm PBH}$ is capped at percent-to-tens-of-percent levels or far below.

**The speculative reopening — flagged as such.** The low-mass exclusion rests on semiclassical Hawking evaporation. Dvali's "memory burden" proposal holds that evaporation slows dramatically after roughly half the mass is lost, extending lifetimes enormously. Alexandre, Dvali & Koutssangelas (2024, arXiv:2402.14069) and related work show that *if* this effect operates with the assumed strength, BBN/CMB constraints largely relax and a new window opens for PBHs as all of DM at $M \lesssim 10^{9}$–$10^{10}$ g (formal range quoted $10^6$–$10^{14}$ g). The authors themselves state there is "no precise understanding of the evaporation process beyond the semiclassical regime yet" and that results are "a rough guide." **Project treatment:** the asteroid window is the established result; the memory-burden window is a theory-dependent possibility to be listed in frontier gaps (§7), never to be scored against UDO-EFT as if it were data.

**Status.** PBHs are the one "candidate" that is certainly a real class of object (black holes exist; primordial ones may or may not). As *the* dark matter, they are confined to one narrow window under standard physics — and that window makes sharp, near-term-testable predictions (microlensing event rates, evaporation backgrounds), which is more than most classes offer.

### 3.8 Self-interacting dark matter: the cross-section ledger

**The idea.** DM particles scatter off each other through a (typically light) mediator, with cross-section per unit mass $\sigma/m$ large enough in dwarf galaxies ($\sim$0.1–$10\ {\rm cm^2\,g^{-1}}$ at $v \sim 30$ km/s) to thermalise halo centres and produce cores, addressing the small-scale puzzles from within the particle paradigm.

**The bounds (as published):**

- **Bullet Cluster, classical:** Markevitch et al. (2004) $\sigma/m < 5\ {\rm cm^2\,g^{-1}}$ (analytic calibration); Bradač et al. (2008, strong lensing) $< 1.25\ {\rm cm^2\,g^{-1}}$; Randall et al. (2008) $\lesssim 1.25$–$2$ depending on method; Harvey et al. (2015, HST sample of mergers) $< 0.47\ {\rm cm^2\,g^{-1}}$ at $v \sim 1000$ km/s.
- **Bullet Cluster, JWST (Cha et al. 2025, arXiv:2503.21870):** free-form lensing reconstruction from JWST strong+weak lensing; BCG–DM-centroid offsets of $4.09 \pm 0.63$ kpc (strong-lensing only) and $17.78 \pm 0.66$ kpc (combined) translate, under the classical offset formalism, to 68% upper limits $\sigma/m \lesssim 0.2$ and $0.5\ {\rm cm^2\,g^{-1}}$ respectively. The paper itself notes the offset formalism is challenged by simulations — the numbers are method-dependent and are quoted here with that caveat attached, as the authors attach it.
- **Ensemble/simulation analyses (2024):** cluster-merger simulations (Sirks et al., MNRAS 530, 3160 (2024)) show individual merger offsets are weak probes but that $\sim$100 well-chosen mergers could detect $\sigma/m = 0.1\ {\rm cm^2\,g^{-1}}$ at 95% confidence via the mean "bulleticity" lag.

**Status.** A *velocity-independent* $\sigma/m \gtrsim 0.5\ {\rm cm^2\,g^{-1}}$ is excluded at cluster velocities. A *velocity-dependent* cross-section — large ($\sim$1–$10\ {\rm cm^2\,g^{-1}}$) at dwarf velocities, small ($\lesssim 0.1$–$0.5$) at cluster velocities, as a Yukawa interaction with a $\sim$MeV–GeV mediator naturally gives — remains fully viable and is the standard modern SIDM. The class's open problems are internal: gravothermal core collapse in some halos predicts *denser* centres than observed in others, and the diversity of rotation curves requires the baryon–DM interplay to work out halo-by-halo. **Relevance to UDO-EFT:** SIDM is the particle paradigm's own "medium-like" modification — a reminder that the data's small-scale behaviour can be matched by interaction physics as well as by condensate physics, and that cluster-merger offsets bound *any* model in which the dark medium has an effective collisionality, including a condensate with excitations that scatter (see §7, Q4).

### 3.9 Composite and dark-sector dark matter

A fragmented family: dark atoms (a dark proton/electron bound by a dark photon, with a fraction of the DM atomic), dissipative DM (a subcomponent that can cool and form dark disks — bounded by disk thickness and local density arguments), quark nuggets and Q-balls, mirror matter, asymmetric DM (relic density tied to the baryon asymmetry, favouring $\sim$5 GeV masses — squarely in the region LZ now leads on, and null), and macroscopic candidates (bounded by microlensing, seismic and detector-track searches, and CMB constraints on baryon interactions). Common constraints: CMB limits on DM–baryon scattering (which exclude large interaction cross-sections for the bulk component across wide mass ranges), the Bullet-Cluster requirement of near-collisionlessness for the dominant component, and direct-detection limits adapted per model. **Status:** no member of this family has a positive signal; no member is excluded as a *subcomponent* at the few-percent level; several are excluded as the whole sector in their simplest forms. For the taxonomy's purpose, the family demonstrates the sheer size of the un-falsified model space — which is why §7 insists that UDO-EFT's competitive claim must be *scored superiority on shared data*, not mere survival.

### 3.10 Warm dark matter: the Lyman-alpha wall

**The idea.** A thermal relic (or sterile neutrino, §3.6a) with keV-scale mass free-streams out of small perturbations, erasing structure below a characteristic scale. Once proposed to solve the same small-scale puzzles as fuzzy DM and SIDM, from the opposite (particle-velocity) direction.

**The bounds.** The Ly$\alpha$ forest flux power spectrum is the decisive probe, and its published lower bounds on a thermal-relic mass have climbed steadily with data quality and simulation fidelity: from $\sim$2 keV (early SDSS-era combined analyses) through $m_X > 4.09$ keV (95% CL, Ly$\alpha$ alone; Baur et al. 2016-era analysis of SDSS-III/BOSS, translating to $m_s > 24.4$ keV for non-resonantly produced sterile neutrinos), to the $\gtrsim 5$ keV-class bounds of the most recent high-resolution analyses. The exact number is analysis-dependent (IGM thermal history is the controlling systematic, exactly as for fuzzy DM), but the direction is unambiguous and has been stable for a decade: **pure warm DM light enough to matter for the small-scale puzzles ($m \sim 1$–$2$ keV) is excluded**; what survives ($m \gtrsim 5$ keV) is, like heavy fuzzy DM, nearly indistinguishable from CDM where it can be tested. Mixed cold+warm models relax the bounds roughly in proportion to the warm fraction.

### 3.11 The null-result landscape, overall

Stepping back from the classes, the experimental situation in late 2026 has a definite shape:

1. **Zero confirmed signals, in every channel, after $\sim$40 years.** Direct, indirect, collider, oscillation, lensing, and line searches have produced anomalies — DAMA/LIBRA's annual modulation (unreplicated and in strong tension with xenon/argon results under standard assumptions), the 3.5 keV line, the Galactic-centre excess, the short-baseline anomalies — and every one is either refuted, unreplicated, or (MiniBooNE's excess) left without its proposed explanation. The field's anomaly survival rate is, empirically, very low. Any future claim — including any claimed signature of a condensate — should be priced accordingly.
2. **The exclusions are nevertheless *structured*, not total.** What is excluded is specific: SI WIMP cross-sections above $\sim 10^{-48}\ {\rm cm^2}$ at tens of GeV; the Dodelson–Widrow sterile; pure $10^{-22}$ eV fuzzy DM; PBHs outside the asteroid window; constant-$\sigma$ SIDM at cluster scale; sub-$\sim$5 keV thermal warm DM. What remains open is also specific: the axion band beyond $\sim$5 $\mu$eV at benchmark depth; WIMPs in the fog and above the TeV scale; sub-GeV and freeze-in sectors; resonant sterile production; velocity-dependent SIDM; subdominant fractions of almost everything.
3. **The next decade is genuinely decisive for several classes at once:** XLZD-class xenon (fog-limited WIMP verdict), ADMX-G2 completion plus MADMAX/CAPP (much of the post-inflation axion band), IAXO (solar axions an order of magnitude deeper), Roman microlensing (the PBH asteroid window's high-mass edge), and DESI/Euclid/Rubin growth measurements (SIDM, warm/fuzzy fractions, and every DE model in Section 4). The taxonomy in this document is therefore a *snapshot with an expiry date* — several of its "open" cells will be resolved, one way or the other, within the project's planning horizon.

---

## 4. Dark-energy taxonomy: every class and its scored status vs DESI DR2 + Planck + supernovae

### 4.0 Master status table

The comparison standard throughout is DESI DR2 BAO + Planck CMB, with SNe added per compilation. "$\Delta\chi^2$ vs $\Lambda$CDM" is quoted as published by the cited analysis; negative is better. CPL's full-likelihood improvement over $\Lambda$CDM corresponds to the $2.8$–$4.2\sigma$ preferences of §1.3 (for two extra parameters, $\Delta\chi^2 \approx -15$ to $-21$ depending on the SN sample, in round terms).

| # | Class | $w(z)$ behaviour | Scored status, late 2026 |
|---|---|---|---|
| 1 | $\Lambda$ (cosmological constant) | $w=-1$ exactly, always | Still fits each dataset alone; disfavoured in BAO+CMB(+SN) combination at $2.8$–$4.2\sigma$ (CPL comparison). Not excluded |
| 2 | Quintessence, thawing | $w\simeq-1$ early, rising to $w_0>-1$ | Fits better than $\Lambda$CDM; cannot reproduce the CPL best fit's phantom past; recovers part of CPL's gain. Exponential potential: $3.3$–$3.8\sigma$ preference over $\Lambda$CDM in one full analysis (§4.2) |
| 3 | Quintessence, freezing / tracking | $w$ falls toward $-1$ | Disfavoured relative to thawing by DESI-era fits; wrong direction for the preferred $w_a<0$ quadrant in most potentials |
| 4 | k-essence | Non-canonical kinetic term; $w$ either side of $-1$ possible in branches, crossing generically unstable | No competitive DESI-era fit; heavily constrained by gravitational-wave speed and stability where it modifies gravity |
| 5 | Phantom (single ghost field) | $w<-1$ always | Wrong shape alone (data want phantom *past*, quintessence-like *present*); catastrophic quantum instability in fundamental form |
| 6 | Quintom / crossing models (two-field, non-minimal, modified gravity) | Crosses $w=-1$ | Matches the CPL-preferred shape by construction; crossing significance itself $3.1$–$5.2\sigma$ depending on combination (§4.6). No unique model selected |
| 7 | Coupled / interacting DE | Effective $w$ can cross $-1$ with a healthy field | Recovers 64–92% of CPL's $\Delta\chi^2$ gain in the best 2026 tests; coupling bounded $|\beta|<0.073$ (95%) in those tests (§5.1) |
| 8 | Modified-gravity DE ($f(R)$, Horndeski, braneworld…) | Effective $w$ from geometry; crossing natural | $c_T = c$ (GW170817) eliminated most of the Horndeski space; survivors fit comparably to quintessence-class models; no DESI preference *for* modified gravity per se |
| 9 | Early dark energy (EDE) | $\sim$10% energy fraction near recombination, then dilutes | No evidence in Planck+ACT+lensing baseline: $f_{\rm EDE}<0.070$–$0.091$ (95%); profile-likelihood analyses keep a Hubble-tension-motivated window alive (§4.8) |
| 10 | CPL parametrisation itself | $w(a)=w_0+w_a(1-a)$ | **Phenomenology, not a theory.** Best-fitting two-parameter description; its phantom crossing may be partly an artefact of the linear form (§4.9) |

### 4.1 $\Lambda$: the incumbent, wounded but standing

The cosmological constant is one number, $\Lambda$, with $w=-1$ identically, no perturbations of its own, and two notorious theoretical problems that are *not* observational: the vacuum-energy naturalness problem (field-theory estimates overshoot by up to $\sim$120 orders of magnitude) and the coincidence problem (why $\Omega_\Lambda \sim \Omega_m$ now). Observationally its record, dataset by dataset, remains clean: DESI DR2 states the BAO results "are well described by a flat $\Lambda$CDM model" — the challenge arises only in *combination*, from the $2.3\sigma$ $\Omega_m$–$r_d h$ offset between BAO and CMB, which evolving DE absorbs. The correct late-2026 statement is: **$\Lambda$CDM is challenged by the combination of datasets, not by any one of them; the challenge is at the $3\sigma$ class level, below any discovery threshold, and is entangled with supernova systematics (§4.9).** Every alternative below must be judged against that — not against a caricature of a model already refuted.

A further point the project must internalise: UDO-EFT's $\Lambda = 0$ is a *theoretical* virtue claim (no fundamental constant with an absurd value), not an observational one. Observationally, an integration constant that behaves exactly like $\Lambda$ until late times and then thaws is *more* constrained, not less, than $\Lambda$ itself, because it must reproduce $\Lambda$'s successes in every early-universe probe while deviating only where the data invite deviation.

### 4.2 Quintessence — thawing: UDO-EFT's own class, ranked honestly

**Definition.** A canonical, minimally coupled scalar $\phi$ with potential $V(\phi)$, $\rho_\phi + p_\phi = \dot\phi^2 \ge 0$, hence $w_\phi \ge -1$ always. **Thawing** models (Caldwell–Linder classification): the field is held at rest by Hubble friction while $H \gg m_\phi$, so $w \simeq -1$ through most of history; as $H$ falls to $\sim m_\phi$ at late times the field begins to roll and $w$ rises above $-1$. **Freezing** models: the field rolls early and decelerates onto a shallow region, $w$ *falling* toward $-1$. DESI's preferred CPL quadrant ($w_0 > -1$, $w_a < 0$) is, in its *late-time* behaviour, thawing-like — $w$ was more negative in the past, is less negative now — which is why thawing is the most studied physical class of the DESI era, and why UDO-EFT's choice of a thawing scalar is aligned with the data's direction of travel. Alignment is not victory, for two published reasons:

**(i) Thawing quintessence cannot reach the CPL best fit.** The CPL best fits have $w < -1$ at $z \gtrsim 0.5$ — genuinely phantom in the past — which no canonical scalar reproduces. Non-crossing quintessence fits are therefore compromises: they gain over $\Lambda$CDM at low redshift and give back part of the gain at higher redshift. Dedicated 2025–2026 analyses quantify this from both sides. On the favourable side, a full Bayesian analysis of exponential-potential quintessence, $V = V_0 e^{-\lambda\phi}$, against DESI DR2 + CMB + SNe (Akrami et al. 2025, "Has DESI detected exponential quintessence?", arXiv:2504.04226) finds the model fits **significantly better than $\Lambda$CDM, at $\sim 3.3\sigma$ (flat) to $\sim 3.8\sigma$ (with curvature free)**, with $\lambda = 0.698^{+0.173}_{-0.202}$ (68% CL) — a $\sim 3.5\sigma$ preference for $\lambda \neq 0$, i.e. for a rolling field over a constant. On the unfavourable side, the "phantom-crossing and the $\Omega_m$ tug-of-war" analysis (2026, arXiv:2603.22406) shows that the preference for *crossing* over quintessence is driven by BAO+CMB consistency, not by supernovae: fitting quintessence ($w \ge -1$) actually *worsens* the $\Omega_m^{\rm BAO} < \Omega_m^{\rm CMB}$ discrepancy relative to $\Lambda$CDM, while phantom-crossing models relieve it — so in joint fits, a measurable part of CPL's advantage is structurally unavailable to any $w\ge-1$ model, UDO-EFT's scalar included, *unless* the model's other sectors (coupling, condensate contributions to the effective densities) change the $\Omega_m$ bookkeeping. That conditional is the single most important sentence in this section for the project (§7, Q1).

**(ii) The phantom half of the signal may not be real.** Quintessence-and-phantoms analyses (e.g. "Quintessence and phantoms in light of DESI 2025", arXiv:2506.21542) conclude there is "compelling evidence for dark energy to be decaying in the late universe, but the evidence for phantom behaviour, i.e. $w<-1$ at some redshift, is less significant," with non-phantom models compatible at the $2\sigma$ level. If that reading survives, thawing quintessence is not a compromise at all — it is the right shape, and CPL's crossing is the artefact. §4.9 details why the question is open.

**Where thawing ranks, in one line:** among *physical* (Lagrangian-level, stable, single-field) DE models, thawing quintessence is currently the best-scoring simple class — better than $\Lambda$CDM by a $\Delta\chi^2$ that several independent groups find significant at the $\sim 3\sigma$ level, worse than the phenomenological CPL fit by an amount that is itself only $\sim 2\sigma$-ish significant and may be a parametrisation artefact. UDO-EFT's DE side therefore starts from the strongest available physical position — and inherits its exact known weakness.

### 4.3 Quintessence — freezing and tracking

In freezing models the field is already rolling at early times (often on a tracker attractor that follows the background density, softening the initial-conditions problem) and slows as the potential flattens, so $w$ decreases toward $-1$. The DESI-preferred direction — $w$ *increasing* away from $-1$ at late times in the CPL reading — is the opposite motion, and freezing potentials accordingly score worse in DESI-era comparisons; field-theoretic QCDM analyses of DESI DR2 likewise report that the data prefer the thawing equation of state and disfavour the scaling-freezing branch. Freezing models remain viable in the statistical sense (they are not excluded at high significance; they fit *less well*), and tracker behaviour remains theoretically attractive for naturalness. But as a competitive matter in late 2026, freezing is ranked below thawing, and any UDO variant whose effective $w(a)$ freezes rather than thaws would be swimming against the current data.

### 4.4 k-essence

k-essence replaces the canonical kinetic term with a general function $K(X)$, $X = \tfrac12(\partial\phi)^2$, allowing $w$ dynamics driven by kinetic rather than potential energy, and in some branches $w<-1$ without an explicit ghost. Its scored status is poor for structural reasons: (i) models in which the kinetic structure also modifies gravitational propagation are cut down by the gravitational-wave speed measurement $c_T = c$ from GW170817/GRB 170817A, which eliminated the broad class of modified-gravity/k-essence hybrids with $c_T \neq c$ at the $10^{-15}$ level; (ii) crossing $w=-1$ in single-field k-essence generically encounters gradient or ghost instabilities at the crossing surface (the same no-go family as §4.6); (iii) no k-essence model has produced a DESI DR2 fit competitive with thawing quintessence or CPL in the published literature surveyed. It survives as a logical possibility, not as a ranked competitor.

### 4.5 Phantom energy as a standalone class

A fundamental phantom field (wrong-sign kinetic term) gives $w<-1$ permanently, ends the universe in a Big Rip for constant $w$, and carries a catastrophic quantum instability (the vacuum decays into phantom quanta plus ordinary particles) that forces any such field to be an effective description below a very low cutoff. As a *fit*, a constant-$w$ phantom does worse than CPL because the data's preferred shape is phantom only in the past. The class's real role in 2026 is as one half of the crossing problem: the data (read through CPL) ask for phantom behaviour *somewhere*, and fundamental phantom fields are the most direct and least healthy way to supply it. Effective phantom behaviour — from coupling (§5.1), from modified gravity (§4.7), from a second field (§4.6), or from a condensate whose *effective* equation of state is not the equation of state of any fundamental field — is where all serious current work sits. UDO-EFT should note the pattern: **the field has already decided that if $w$ crosses $-1$, the crossing is effective, not fundamental.** A condensate model is natively in the "effective" category, which is a genuine structural advantage — provided the effective crossing is actually derived from the model's equations rather than asserted (§7, Q2).

### 4.6 The phantom divide and the single-field no-go: the theoretical centre of the current moment

**The no-go.** For a canonical scalar, $\rho + p = \dot\phi^2 \ge 0$, so $w \ge -1$ whenever $\rho > 0$. Vikman's no-go theorem (2005) generalises the obstruction: in a broad class of single-field models (including general $K(X)$ k-essence with standard assumptions), a stable crossing of $w=-1$ is impossible — at the crossing point the perturbation kinetic term or sound speed passes through zero or infinity, producing ghost/gradient instability or a singular perturbation theory. The known escape routes are exhaustive and each has a price:

1. **Two fields (quintom):** one quintessence-like, one phantom-like; the *total* $w$ crosses. Price: the phantom half's instability must be managed (usually by treating the model as effective).
2. **Non-minimal coupling / modified gravity:** the *effective* DE density and pressure defined by moving terms across the Einstein equations can cross freely, because they are bookkeeping, not a fluid. Price: the full modified-gravity constraint set (§4.7).
3. **Interaction with DM:** the effective $w$ inferred *under the false assumption of separate conservation* crosses, while the true field never does. Price: a coupling that other probes bound (§5.1). This is currently the most economical escape.
4. **Beyond-standard kinetic structures** (ghost condensate, Galileons with Vainshtein screening, DHOST): crossing possible in corners; price: stability and $c_T$ constraints prune hard.
5. **The crossing is not in the data at all** — it is in the parametrisation (§4.9).

**How significant is the crossing itself?** Özülker, Di Valentino & Giarè (Phys. Rev. D 114, 103535 (2026), "Quantifying and testing the evidence for a phantom crossing") performed the dedicated test: across CMB+BAO+SNe combinations, the probability of *no* crossing within the expansion history is excluded at **$3.1\sigma$–$5.2\sigma$**, and — importantly — they constructed crossing-forbidden CPL variants (capturing thawing and freezing behaviour) and found standard CPL still fits best in essentially all combinations, with only a *freezing phantom-like* non-crossing variant occasionally comparable. The counterweight, from the same literature: Monte Carlo tests on a fiducial *non-crossing* quintessence cosmology ("Could we be fooled about phantom crossing?", 2025) find that in **3.2% of realisations**, noise alone produces a CPL crossing fit that beats the true model by more than the real data's $\Delta\chi^2$ — i.e. the crossing's apparent significance is inflated by of order the amount that separates "intriguing" from "established." Both results are published, both are correct as far as they go, and the honest synthesis is: **dynamical DE is the robust part of the DESI signal; the crossing is its contested frontier.** UDO-EFT's thawing scalar bets on exactly the robust part and declines the contested part — a defensible position that must be argued in precisely those terms.

### 4.7 Modified-gravity dark energy

Here acceleration comes from changing the gravitational law on cosmological scales rather than adding a component: $f(R)$ gravity, scalar–tensor/Horndeski theories, massive gravity, and braneworld models (DGP and its "ghost-free phantom braneworld" descendants). Status:

- **GW170817 was a massacre.** The simultaneous gravitational-wave and gamma-ray arrival from a neutron-star merger at $\sim$40 Mpc fixed $c_T/c - 1 \lesssim 10^{-15}$, eliminating the Horndeski subclasses in which the scalar changes the tensor speed — which were most of the phenomenologically active ones. Surviving Horndeski/DHOST corners have $c_T = c$ by construction.
- **$f(R)$** survives in chameleon-screened forms (e.g. Hu–Sawicki with $|f_{R0}| \lesssim 10^{-5}$–$10^{-6}$ from cluster, lensing, and dwarf-galaxy tests), where it is close to $\Lambda$CDM in the background and distinguishable mainly in growth — where it generically predicts *enhanced* growth, the opposite direction from the mild $S_8$ suppression some lensing data prefer.
- **DESI's own modified-gravity analyses** (DR1 full-shape + DR2 era) find results consistent with General Relativity; there is no published DESI preference *for* a modified-gravity model over dynamical-DE-in-GR. Braneworld constructions can be engineered to reproduce the CPL crossing shape with $\chi^2$ close to CPL's (e.g. the 2025 thawing-on-a-braneworld fits) — demonstrating again that the crossing shape is easy to *mimic* geometrically, which lowers the evidential weight of matching it.
- **Screening is the class's tax:** every viable model must hide its extra force in the Solar System and in galaxies (chameleon, symmetron, or Vainshtein mechanisms), and each screening mechanism generates its own astrophysical signatures (e.g. galactic warps from equivalence-principle violation in the dark sector, which now bound $\Delta G/G_N$ at the $\sim 10^{-3}$ level in unscreened regimes — comparable to or stronger than the cosmological fits that occasionally *favour* a dark fifth force at a few $\times 10^{-3}$ of gravity; see §5.1).

For UDO-EFT, modified gravity is a competitor in a specific sense: if the condensate's effects can be rewritten as a modification of the effective gravitational coupling for the dark sector, then the modified-gravity constraint literature (growth, warps, $c_T$, screening tests) applies to it wholesale, whether or not the project uses that language.

### 4.8 Early dark energy: the Hubble-tension candidate that Planck and ACT keep on a leash

**The idea.** A scalar (typically axion-like, $V \propto (1-\cos\theta)^n$) that contributes a fraction $f_{\rm EDE} \sim 10\%$ of the total energy density shortly before recombination ($z_c \sim 3000$–$5000$), then dilutes faster than matter. Shrinking the sound horizon $r_d$ raises the CMB-inferred $H_0$ toward the local distance-ladder value (SH0ES, $H_0 \approx 73$), addressing the Hubble tension at its root rather than at late times. EDE is *not* a competitor for the DESI late-time signal — it addresses a different tension — but it competes for the same "one more scalar" budget and is a standing alternative explanation whenever BAO–CMB offsets are discussed, so its scored status belongs in this taxonomy.

**The scored status — both sides, because this is the field's clearest case of method-dependent conclusions:**

- **Bayesian headline (no SH0ES prior): no evidence.** Qu et al. (arXiv:2404.16805), Planck CMB + ACT DR6 lensing + Planck lensing + DESI BAO: $f_{\rm EDE} < 0.091$ (95% CL) baseline; Planck + lensing alone gives the strongest bound, $f_{\rm EDE} < 0.070$ (95%). The ACT Collaboration's own P-ACT analysis gives $f_{\rm EDE} < 0.12$ (95%). SPT-3G D1 combined with ACT and Planck: $f_{\rm EDE} < 0.070$ (95%), Hubble tension still $3.6\sigma$. Since resolving the tension needs $f_{\rm EDE} \approx 0.10$, the Bayesian reading is that the allowed region barely touches the required one.
- **Profile-likelihood counter-reading: the window is alive.** Poulin et al. (arXiv:2505.08051), on ACT DR6 + DESI DR2: ACT DR6 *allows significantly larger* $f_{\rm EDE}$ than Planck NPIPE analyses despite better small-scale precision; EDE raises $H_0 r_s$ and *improves* CMB–DESI consistency; the residual SH0ES tension falls to $\sim 2\sigma$ for Planck($\ell<1000$)+ACT DR6+lensing+Pantheon++DESI DR2 (from $3.7\sigma$ in the NPIPE+SDSS comparison); and a profile-likelihood (frequentist) treatment — which is immune to the prior-volume effects that suppress EDE in Bayesian marginalisation when SH0ES is excluded — gives $f_{\rm EDE} = 0.09 \pm 0.03$ and $H_0 = 71.0 \pm 1.1\ {\rm km\,s^{-1}\,Mpc^{-1}}$. Including SH0ES, the preference exceeds $5\sigma$ with $\Delta\chi^2 = -35.4$. SPT+DESI alone gives $f_{\rm EDE} = 0.081^{+0.037}_{-0.052}$ (68%) with the tension at $1.5\sigma$.

**Synthesis.** EDE is neither detected nor excluded; it is *prior- and dataset-sensitive* in a way the field openly acknowledges. Two structural costs persist in all analyses: EDE worsens the $S_8$/growth side unless compensated (it raises the required matter density and clustering amplitude), and its axion-like potential needs a decay constant and initial misalignment in mild tension with standard expectations. For the project: EDE demonstrates, in a mature literature, exactly how a scalar-sector claim lives or dies on (a) full CMB spectra rather than compressed priors, and (b) honest treatment of prior-volume effects — the two disciplines §7 demands of UDO-EFT's own scoring.

### 4.9 CPL: phenomenology vs theory, and the supernova dispute in full

**What CPL is.** $w(a) = w_0 + w_a(1-a)$ is the first-order Taylor expansion of $w(a)$ about today, elevated to a fitting function. It has no Lagrangian, no perturbations of its own (analyses attach them by prescription, usually a sound speed $c_s^2 = 1$ and no anisotropic stress), no stability conditions, and no obligation to behave sanely outside the fitted redshift range (at high $z$ it extrapolates linearly to $w \to w_0 + w_a$, which is where its "phantom past" lives). DESI uses it — correctly — as a *compression of the expansion history's information content*: if even this crude two-parameter family beats $\Lambda$CDM by $3$–$4\sigma$, the data contain time-dependence worth explaining. What CPL cannot do is tell us the *form* of the explanation. Three published cautions define the gap between CPL-as-evidence and CPL-as-theory:

1. **Higher-order terms weaken the inference.** Extending the expansion beyond linear order and marginalising over the extra coefficients significantly weakens the constraints on $(w_0, w_a)$ (noted in the exponential-quintessence analysis and elsewhere): the tight CPL ellipse is partly a property of the truncation.
2. **The crossing can be a noise artefact at non-negligible rate** — the 3.2% Monte Carlo result of §4.6.
3. **The significance is supernova-sample-dependent** — the dispute detailed next.

**The supernova dispute, both sides.**

*The critics' case.* Efstathiou (2024, "Evolving dark energy or supernovae systematics?") showed the evidence ranges from $\sim 3.9\sigma$ (DES Y5, DR1-era numbers) down to $\sim 2.5\sigma$ (Pantheon+); that Pantheon+ *alone* is consistent with Planck $\Lambda$CDM and shows no preference for evolving DE; and that supernovae common to DES Y5 and Pantheon+ show an offset of $\sim 0.04$ mag between low- and high-redshift subsets — a systematic of exactly the size needed to manufacture the signal. A second analysis (2025, arXiv:2502.04212) localised the problem: the *external low-redshift anchor sample* combined with DES-SN shows a $\sim 0.043$ mag discrepancy in the magnitude–redshift intercept ($-5a_B$) relative to the high-redshift DES sample; correcting for it, or dropping the low-$z$ sample, reduces the dynamical-DE preference to $<2\sigma$. A third line notes that the DESI LRG1/LRG2 BAO points at $z \approx 0.5$–$0.7$ are the BAO-side drivers of the preference, concentrating the "signal" in a small number of measurements on both sides.

*The collaborations' case.* The DES Collaboration's response rejects the claim that the offset is an unaccounted systematic, arguing the comparison conflates different selection and calibration treatments and that the DES Y5 cosmology analysis propagates its calibration uncertainties through a full covariance. The DESI Collaboration's DR2 paper itself reports the preference *without* supernovae at $3.1\sigma$ (BAO+CMB), which no supernova systematic can manufacture — the SN dispute modulates the significance between $\sim 2.8$ and $4.2\sigma$; it does not create the BAO–CMB tension that sits underneath. Independent support: the preference persists (at reduced significance) under non-parametric reconstructions and under alternative parametrisations in the DESI extended analyses, and the 2026 crossing-quantification study (§4.6) found the crossing preference survives replacing DESI BAO with a SH0ES prior.

*The 2026 recalibration.* The DES Collaboration's re-analysis of its five-year sample with revised (Dovekie) photometric calibration and standardisation reduced the DES Y5-based preference from $4.2\sigma$ to $\approx 3.2\sigma$ — movement in the critics' direction, from inside the collaboration, by recalibration rather than by new data. A September 2026 follow-up study progressively removing low-redshift supernovae found the preference with the recalibrated sample diminishes rapidly, while with Pantheon+ and the original DES Y5 a $\sim 2\sigma$ residual persists even excluding all $z \le 0.12$ supernovae — leaving, in that study's own framing, two live possibilities: real evolution, or a standardisation issue that calibration alone does not fix. A further proposed systematic — a correlation between supernova luminosity (after standardisation) and progenitor age (Son, Lee & Chung 2025) — would, if confirmed at the claimed size, bias *all* compilations' distance–redshift relations in the direction of apparent evolution; it is disputed and unresolved.

**Verdict for project use.** The defensible summary in late 2026 is: *dynamical dark energy is preferred at roughly the $3\sigma$ level by the best current data combinations, with an honest uncertainty band of about $\pm 1\sigma$ driven by supernova calibration; the specific CPL best-fit point and its phantom crossing carry additional, larger uncertainties.* Any project document that quotes "$4.2\sigma$" without the band, or "$<2\sigma$" without the BAO+CMB-only $3.1\sigma$, is misrepresenting the literature in one direction or the other.

---

## 5. The interacting dark sector proper

Sections 3 and 4 treated the two components separately. This section treats models in which they exchange energy or momentum, and models in which they are one thing. These are UDO-EFT's nearest neighbours in model space — a condensate medium plus a thawing scalar is, structurally, an interacting/unified construction whether or not it uses those words — so the bounds here are the ones most likely to apply to the project directly.

### 5.1 Coupled quintessence: the energy-exchange channel, and its price list

**Setup.** The scalar couples to DM, conventionally through a DM mass that depends on the field, $m(\phi)$, with constant coupling $\beta = d\ln m/d\phi$ (in Planck units). The conservation equations become

$$\dot\rho_{\rm DM} + 3H\rho_{\rm DM} = +Q, \qquad \dot\rho_\phi + 3H(1+w_\phi)\rho_\phi = -Q, \qquad Q = \frac{\beta}{M_{\rm Pl}}\,\dot\phi\,\rho_{\rm DM}$$

(sign conventions vary by paper — a recurring source of confusion in this literature, flagged again below). Two unavoidable consequences follow, and they are the price list any coupled model pays:

1. **A fifth force between DM particles**, of strength $\Delta G/G_N = 2\beta^2$ relative to gravity, mediated by the scalar with range $\lambda_C \sim m_\phi^{-1}$. For $\beta \sim 0.05$, $\Delta G/G_N \sim 5\times10^{-3}$.
2. **An apparent phantom crossing for free.** An observer who fits the expansion history assuming separate conservation infers an *effective* DE density that can grow with time — because DM is losing mass into the field — and hence an effective $w_{\rm eff} < -1$ in the past, crossing to $w_{\rm eff} > -1$ today, while the true $w_\phi \ge -1$ always and no instability exists anywhere. This is the cleanest known mechanism for the DESI-preferred shape.

**The scored status (2026 literature).** The dedicated test — "Can coupled thawing quintessence reproduce DESI DR2?" (October 2026, arXiv:2610.23497) — confronts two thawing potentials (cosine; double-exponential hilltop) with DESI DR2 BAO + Planck PR4 + all three SN compilations:

- Both potentials improve on $\Lambda$CDM by $\Delta\chi^2 = 5$–$15$ (sign and sample dependent), **recovering 64–92% of the improvement achieved by $w_0w_a$CDM** — the best recovery fraction of any healthy single-mechanism physical model tested against DR2 in this survey.
- The coupling is bounded: $|\beta| < 0.073$ at 95% CL, with the two potentials agreeing to $0.15\sigma$.
- The posterior is **bimodal**, with modes at $\beta \simeq \pm 0.05$; only the negative mode (in that paper's convention) produces the apparent crossing, and it is the higher mode in every data combination. Verdict in the authors' words: "the data favour the coupled quintessence phantom crossing but do not yet require it."
- The coupled models track the CPL equation of state at $z \lesssim 0.4$ but cross later, at $z \simeq 1$ rather than CPL's $z \simeq 0.4$–$0.5$ — a *distinguishing prediction* that better low-redshift data can test.

**A potential-independent floor under the coupling.** A companion 2026 result (arXiv:2611.12792) converts the crossing from a fit into an accounting identity: to produce the DESI DR2 best-fit expansion histories via coupling, DM must have **lost 5–7% of its mass since recombination by $z \simeq 0.8$**, and because the mass can change only as fast as the field rolls, the coupling obeys a potential-independent lower bound $\beta_{\rm min} = 0.047$–$0.058$ for the best fits (95% lower limits $|\beta| > 0.025$–$0.038$ from the public DR2 chains). Combined with the upper bound above, a coupled-quintessence explanation of the *full* CPL signal lives in a narrow corridor, roughly $0.04 \lesssim |\beta| \lesssim 0.07$, and the corridor has observable consequences the same paper derives: a DM fifth force of at least a few $\times 10^{-3}$ of gravity, and a **lensing-versus-clustering mismatch of at least a few percent** (the scalar mediates force between DM particles but does not itself lens like matter). That last item is a *prediction the next survey generation will measure* — and it is the template for what a serious interacting-sector claim looks like: a number, in advance, that can kill it.

**The wider coupling literature — and its disarray, recorded honestly.** Published significances for a non-zero coupling on DESI-era data range from $\sim 2\sigma$ to $>5\sigma$, and the analyses disagree on the treatment of the coupling's sign (most impose one-sided priors, $\beta \ge 0$ in their own conventions, which differ between papers). Momentum-exchange-only models (pure momentum transfer, no energy exchange in the background) behave differently again: essentially unconstrained by the CMB background, they can suppress late-time growth (addressing $S_8$) and — in the exponential-potential analysis of Pourtsidou (2025, arXiv:2509.15091) against DESI DR2 + Planck + DES Y5 — they rehabilitate steep potentials ($\lambda \ge \sqrt{2}$, the range string-theory conjectures favour and uncoupled quintessence excludes), with the data preferring the negative-coupling (growth-suppressing) branch. Galactic-warp constraints on dark-sector equivalence-principle violation bound the long-range fifth force at $\Delta G/G_N \lesssim {\rm few}\times10^{-3}$ for unscreened light scalars — already in mild tension with the *upper* part of the "favoured" range from some cosmological fits ($\Delta G/G_N \approx 0.004$–$0.007$ at $1.8$–$3.1\sigma$ in DESI full-shape analyses), a cross-probe friction the coupled sector has not yet resolved.

**Bottom line for §5.1.** Coupled quintessence is the current *best physical explanation candidate* for the full DESI signal shape — and it is bounded from above *and* below, testable by lensing/clustering comparisons within the decade, and internally inconsistent across published analyses at the level of its headline significance. All three properties should be read as good news about the state of the science and as a standard to meet.

### 5.2 Phenomenological DM–DE energy exchange: what the bounds actually constrain

A large literature parametrises the exchange directly, $Q = 3H\xi\,\rho_{\rm DE}$, $Q \propto \rho_{\rm DM}$, or similar, without a Lagrangian. Its collective findings, stable across a decade of Planck-era analyses and confirmed in DESI-era updates:

- Couplings are consistent with zero; typical 95% bounds are at the $|\xi| \lesssim 0.1$–$0.3$ level for $Q \propto \rho_{\rm DE}$ forms (the exact number is form-dependent to a degree that makes cross-paper comparison treacherous — the single most common error in this literature is comparing bounds on differently-defined couplings).
- Energy transfer DM $\to$ DE at late times mimics phantom DE (same mechanism as §5.1) and is the direction the DESI shape prefers; transfer DE $\to$ DM mimics a *smaller* effective matter density at late times and interacts with the $\Omega_m$ tug-of-war in the opposite sense.
- **Perturbation stability is the hidden gate.** Several popular $Q$ forms are violently unstable at the perturbation level for parts of their parameter space (the "early-time blow-up" of DE perturbations when $w$ and the coupling conspire), and background-only fits to those regions are meaningless. The doom-factor/stability analyses in the literature exist precisely because phenomenology-first papers kept publishing fits inside unstable regions. Any UDO-EFT exchange term must pass the same stability screen *before* its $\chi^2$ is quoted (§7, Q5).

### 5.3 Unified models — the Chaplygin gas and its descendants: the perturbation verdict

**The original idea.** The (generalised) Chaplygin gas, $p = -A/\rho^\alpha$ ($\alpha = 1$ original; Bento–Bertolami–Sen generalised), is a single fluid whose density evolves as $\rho(a) = \left[A + B\,a^{-3(1+\alpha)}\right]^{1/(1+\alpha)}$: dust-like ($\rho \propto a^{-3}$) at early times, $\Lambda$-like ($\rho \to$ const) at late times. As a *background* it unifies DM and DE in one component with two parameters — the most economical unification ever proposed, and the direct ancestor of every subsequent unified model, including, structurally, any single-medium UDO construction.

**The fate.** Sandvik, Tegmark, Zaldarriaga & Waga, "The end of unified dark matter?" (2002/2004, arXiv:astro-ph/0212114): the fluid's sound speed, $c_s^2 = -\alpha w$, is negligible early but grows as the fluid becomes DE-like; the resulting perturbations either oscillate with large amplitude or blow up exponentially, wrecking the matter power spectrum. For the generalised Chaplygin gas, **99.999% of the previously allowed parameter space is excluded, leaving essentially only the $\Lambda$CDM limit** ($\alpha \to 0$). WMAP-era analyses concurred (Chaplygin as unified DM excluded at $>99.99\%$ CL; as pure DE with separate CDM, $\alpha < 0.2$). The flaw is *generic*, not specific to the Chaplygin form: a single adiabatic fluid that transitions from matter-like to $\Lambda$-like necessarily develops a sound speed that destroys the structure it was supposed to create. 

**The descendants, and how each tried to escape:**

- **Non-adiabatic / entropic unified models:** give the fluid an independent perturbation sector (an entropy mode that cancels the adiabatic sound-speed disaster). Viable in principle; the cancellation must be arranged, and the model then has effectively as much freedom as a two-component model — the unification becomes bookkeeping.
- **Bulk-viscous unified models:** pressure from viscosity rather than an equation of state; constrained hard by the same power-spectrum and ISW data, and by causality/stability of the viscous theory.
- **Scalar-field unifications (k-essence-type "quartessence", tachyon/DBI forms):** the Chaplygin gas *is* a DBI scalar in disguise, so these inherit the analysis; non-canonical kinetic structures can keep $c_s^2$ small while $w \to -1$ (that is the one real escape hatch), at the cost of the §4.4 constraints.
- **Two-component "unified" models in name only:** a condensate that *sources* both a CDM-like and a DE-like effective component (the superfluid-DM family, cross-referenced to its own cluster in this library) — these survive the Chaplygin argument precisely because their perturbation sector is not a single adiabatic fluid: the phonons, the condensate, and the baryons perturb semi-independently. The lesson generalises and is stated as a project rule in §7: **unification survives at the background level only if it *fails* to be unified at the perturbation level — the model must exhibit at least two independently-perturbing effective components with the right sound speeds in the right epochs.**

**What DESI DR2 + CMB add in 2026.** Nothing that rescues the simple unified fluid — the modern data are far more constraining than the 2002 data that already excluded it — but something important in the other direction: the DESI-preferred *background* (matter-like early, evolving-DE late, with an apparent crossing) is exactly the background shape unified models were built to produce. The unified programme's problem was never its background; it is, and remains, its perturbations. Any revived unified model — UDO-EFT included — will be judged, first and fastest, on $P(k)$, the CMB spectra, and $f\sigma_8(z)$, not on $H(z)$.

### 5.4 What DESI DR2 + CMB say about interactions, in one place

Collecting §5.1–§5.3 into the direct answer:

1. **An interaction is allowed, mildly favoured in specific constructions, and not required.** Zero coupling ($\Lambda$CDM-like separate conservation, up to the DE dynamics question) remains within $\sim 2\sigma$ of every coupled fit.
2. **If the interaction is to explain the phantom-crossing shape, it cannot be arbitrarily small:** $|\beta| \gtrsim 0.04$ (best-fit level) with a corresponding $\ge$5% DM mass loss since recombination — a claim about the *matter sector's history* that is independently testable through the lensing/clustering comparison and through the redshift-dependence of the effective matter density.
3. **If the interaction is large, other probes object:** $|\beta| \lesssim 0.07$–$0.1$ from the cosmological fits themselves; $\Delta G/G_N \lesssim$ few $\times 10^{-3}$ from galactic warps for unscreened light mediators; cluster dynamics and halo shapes bound any long-range dark force that also operates at $v \sim 1000$ km/s.
4. **Momentum-only exchange is the least constrained channel** and the one most aligned with the (itself tentative) $S_8$ direction — a genuinely open niche.
5. **No unified single-fluid model survives.** Unification must be perturbative-plural (§5.3).

---

## 6. Empirical status: the scoreboard as it stands, late 2026

### 6.1 The dark-matter scoreboard

| Question | Answer, late 2026 | Confidence character |
|---|---|---|
| Does a non-baryonic dark sector exist gravitationally? | Yes — CMB peaks, BAO, BBN, lensing, growth all require it | Overwhelming, multi-probe |
| Has any particle candidate been detected? | No — every channel null | Exact statement of fact |
| Simplest WIMP (SI, $\sim$10–100 GeV, $\sigma \sim 10^{-45}$)? | Excluded by $\sim$3 orders of magnitude | Robust (LZ/XENONnT/PandaX) |
| QCD axion? | Alive; benchmark-tested only over $\sim$2.7–5.4 $\mu$eV | Open, programme ongoing |
| Fuzzy DM at $10^{-22}$ eV as all of DM? | Excluded (Ly$\alpha$: $m > 2\times10^{-20}$ eV, Rogers & Peiris) | Strong, IGM-systematics caveated |
| PBHs as all of DM? | Only the asteroid window $10^{17}$–$10^{22}$ g (standard evaporation) | Strong; window narrowing |
| keV sterile (Dodelson–Widrow)? | Effectively closed (X-ray vs Ly$\alpha$ pincer) | Strong |
| eV sterile (single-state, anomalies)? | Explanation excluded (MicroBooNE 95% CL; KATRIN 99.99% on Neutrino-4 point) | Strong; MiniBooNE excess itself unexplained |
| Constant-$\sigma$ SIDM at cluster scale? | Excluded above $\sim 0.5\ {\rm cm^2\,g^{-1}}$ | Moderate–strong, method-caveated |
| Warm DM below $\sim$5 keV (thermal)? | Excluded as all of DM | Strong, analysis-dependent edge |
| Composite / sub-GeV / subdominant exotica? | Largely open | Weak constraints, by fragmentation |

### 6.2 The dark-energy scoreboard

| Question | Answer, late 2026 | Confidence character |
|---|---|---|
| Is the expansion accelerating? | Yes | Exact |
| Is DE exactly $\Lambda$? | Challenged in combination: BAO+CMB prefer evolving DE at $3.1\sigma$; $+2.8$–$4.2\sigma$ with SNe | $\sim 3\sigma$ class; SN-calibration uncertainty $\sim\pm1\sigma$ |
| Does $w$ evolve? | Preferred direction: $w_0 > -1$, $w_a < 0$ (thawing-like at late times) | Moderate |
| Does $w$ cross $-1$? | CPL fits say yes ($z_c \sim 0.4$–$1$); dedicated tests: no-crossing excluded at $3.1$–$5.2\sigma$; noise-artefact rate $\sim$3% in MC tests | Contested frontier |
| Best physical model class? | Thawing quintessence (incl. coupled variant, 64–92% of CPL's gain) | No model required; $\Lambda$ within $\sim 2\sigma$ of all |
| Early DE for the Hubble tension? | $f_{\rm EDE} < 0.070$–$0.12$ (95%, Bayesian); profile likelihood keeps $f_{\rm EDE} \approx 0.09$ alive | Method-dependent; unresolved |
| Modified gravity preferred over GR + DE? | No | DESI MG analyses consistent with GR |
| Project instrument (28-pt) ranking | CPL 29.8 < UDO 34.7–35.3 $\ll$ $\Lambda$CDM 57.0 | Project-internal; background-level only (§1.4) |

### 6.3 The synthesis in prose

The dark sector in late 2026 is a sector with **ironclad gravitational evidence, zero particle detections, a wounded-but-standing standard model, and a $\sim 3\sigma$ hint that its energy component is dynamical in a way no single healthy field can fully mimic.** Each clause is load-bearing. Drop the first and one underrates what a replacement must reproduce; drop the second and one underrates the room for replacement; drop the third and one overstates the crisis; drop the fourth and one misses the only genuinely new empirical fact of the decade. The field's centre of mass — judged by where the scored improvements actually sit — is: *thawing dynamics, possibly with a dark-sector coupling, with the phantom-crossing question explicitly unresolved pending better supernova calibration and DESI's remaining releases.* That is, not coincidentally, the neighbourhood UDO-EFT occupies. Neighbourhood is not identity, and the distance between "the right neighbourhood" and "the right model" is measured in the perturbation-level fits that, for UDO-EFT, remain to be published. Section 7 specifies them.

---

## 7. Project use: the questions this landscape arms, and the frontier gaps

### 7.1 Exact questions armed

**Q1 — The $\Omega_m$ tug-of-war question (for the thawing scalar).** Published result (§4.2): pure thawing quintessence *worsens* the BAO–CMB $\Omega_m$ discrepancy that drives CPL's advantage. Exact question for UDO-EFT: *Does the UDO background, fitted to DESI DR2 BAO + Planck separately and jointly, reduce or increase the $\Omega_m^{\rm BAO}$ vs $\Omega_m^{\rm CMB}$ offset relative to $\Lambda$CDM — and if it reduces it, which sector of the model does the work: the scalar's $w(a)$, the condensate's contribution to the effective matter density, or an exchange term?* A UDO fit that cannot answer this has not yet engaged the actual DESI signal, whatever its compressed $\chi^2$ says.

**Q2 — The crossing question.** *Does UDO-EFT claim an effective phantom crossing, or not?* If yes: the crossing must be shown to be *effective* (coupling, condensate bookkeeping, or multi-component), with the derivation exhibited, and the model then inherits the coupled-sector price list — a minimum effective coupling/mass-transfer (§5.1: $\sim$5–7% DM-sector mass/energy bookkeeping change since recombination for the full CPL signal, scaled to whatever fraction of the signal UDO claims) and its lensing-vs-clustering consequence. If no: the model stands with pure thawing quintessence, must accept recovering only part of CPL's gain, and should argue the §4.9 case (crossing as parametrisation/systematics artefact) explicitly rather than leaving the gap unexplained. Either answer is defensible; the absence of an answer is not.

**Q3 — The Jeans-scale question (the fuzzy-DM lesson).** *What is the condensate's effective sound speed / Jeans scale as a function of redshift, and what linear matter power spectrum $P(k)$ does the model predict at $z = 2$–$5$?* The published wall: Ly$\alpha$ excludes order-unity suppression of small-scale power at the level that killed $10^{-22}$ eV fuzzy DM ($m_{\rm eff} \gtrsim 2\times10^{-20}$ eV-equivalent if the condensate behaves as a canonical wave). UDO-EFT must state its equivalent bound in its own variables and show it is on the surviving side — or show why its perturbation physics differs (e.g. a much smaller effective sound speed in the relevant epoch), with the mechanism named.

**Q4 — The collisionality question (the SIDM/Bullet lesson).** *In a dissociative cluster merger, where does the condensate's lensing mass sit relative to its galaxies and its gas?* If the medium has any effective collisionality, the Bullet-Cluster ledger (§3.8: $\sigma/m \lesssim 0.2$–$0.5\ {\rm cm^2\,g^{-1}}$ at $v\sim1000$ km/s, method-caveated) applies in translated form. If the medium is exactly collisionless in mergers, the model must say what carries the galaxy-scale phenomenology (cores, rotation-curve relations) instead — and that mechanism then has its own observational ledger.

**Q5 — The stability question (the phenomenological-interaction lesson).** *For every coupling/exchange term in the UDO equations: are the perturbations stable (no ghost, no gradient blow-up, $0 \le c_s^2 \le 1$) across the whole fitted parameter region, including at any effective crossing surface?* Background fits inside unstable regions are void (§5.2). This check precedes any quoted $\chi^2$ in project documents.

**Q6 — The Chaplygin question.** *How many independently-perturbing effective components does UDO-EFT have at the perturbation level, and what is each one's sound speed in the matter era and in the acceleration era?* If the honest answer is "one adiabatic component," the model is in the class Sandvik et al. excluded at 99.999% of parameter space, and no background score can rescue it. If the answer is "two or more" (condensate + scalar + baryons perturbing semi-independently), the model should say so proudly and precisely — that structure, not the word "unified," is what survival requires (§5.3).

**Q7 — The no-particle-DM survival list.** A claim of $M_{\rm DM} = 0$ for the total sector must survive, in 2026, all of the following simultaneously — this is the checklist the taxonomy was built to produce:
 (a) Planck peak structure with $\Omega_c h^2 \approx 0.120$ of *something* non-baryonic clustering before recombination;
 (b) a matter power spectrum matching Ly$\alpha$ at $z\sim2$–$5$ and CMB lensing, with no unobserved small-scale suppression (Q3);
 (c) dissociative-merger lensing offsets (Q4);
 (d) halo phenomenology across $10^7$–$10^{15}\ M_\odot$ — satellite abundances, core/cusp diversity, the radial-acceleration relation — at least as well as CDM+baryons, since "at least as well as the incumbent on its best data" is the operative standard;
 (e) consistency with the *nulls as nulls*: the model should predict no signal in LZ/XENONnT/PandaX, ADMX, and the collider programme — trivially satisfied by a no-particle claim, but the project should state it, because it converts forty years of nulls from an embarrassment for the field into a (weak, shared-with-many-models) consistency check for UDO;
 (f) a stated position on the surviving particle windows (axion band beyond 5 $\mu$eV; asteroid-mass PBHs): does UDO predict those searches will *also* be null (a falsifiable commitment), or is it agnostic (a weaker claim)? The taxonomy shows these are the two windows where a *positive* particle-sector detection in the next decade is most plausible — and either would directly contradict a strict total-sector $M_{\rm DM}=0$. The project should decide, in writing, before the data do.

**Q8 — The ranking question (where the thawing scalar actually stands).** On current full-likelihood data, the honest ranking of DE explanations is: (1) CPL phenomenology (best fit, not a theory); (2) coupled thawing quintessence (64–92% of CPL's gain, healthy, bounded corridor $|\beta| \sim 0.04$–$0.07$ if it claims the whole signal); (3) uncoupled thawing quintessence (significant $\sim 3$–$3.8\sigma$ preference over $\Lambda$CDM in the exponential-potential analysis; structurally unable to claim the crossing part of the signal); (4) $\Lambda$CDM (within $\sim 2\sigma$ of everything, zero extra parameters); (5) freezing quintessence, modified-gravity constructions, EDE (for the late-time signal), k-essence, fundamental phantom — in that rough order, all either disfavoured in direction or not scored competitively. *UDO-EFT's thawing scalar enters at tier (3) by construction and can only be promoted by its condensate/coupling sectors doing Q1/Q2 work.* Project documents should present the ranking this way — it is both the truth and, properly framed, a strong position: the project's DE side is in the top physical tier before any of its distinctive machinery is switched on.

**Q9 — The scoring-hygiene question.** *Has every UDO $\chi^2$ quoted by the project been labelled with its instrument (28-point compressed vs full likelihood), its perturbation status (background-only vs spectrum-level), and its SN sample (Pantheon+ in the project instrument — the compilation that gives the* weakest *dynamical-DE preference, hence the conservative choice)?* The §4.9 dispute is the standing demonstration of what happens to claims that skip these labels.

### 7.2 Frontier gaps — where the literature does not yet give a verdict

1. **The supernova calibration gap (the field's #1 open item).** The $\sim$0.04 mag low-$z$/high-$z$ offset question, the Dovekie recalibration's final effect, and the progenitor-age claim are all unresolved as of late 2026. Until they close, every dynamical-DE significance carries a $\sim\pm1\sigma$ systematic uncertainty that no amount of BAO data removes. DESI's final releases plus Rubin/LSST supernovae are the expected resolution path.
2. **The crossing's reality.** Dedicated crossing tests and Monte Carlo artefact studies disagree at the level that matters (§4.6). A parametrisation-independent, systematics-controlled verdict awaits DESI DR3/final BAO, Euclid, and the SN resolution above.
3. **The coupled-sector corridor.** $|\beta|$ is bounded above ($<0.073$) and, conditionally, below ($\gtrsim 0.04$), by analyses whose sign conventions and priors disagree and whose significances span $2$–$5\sigma$. A single community-standard coupled-quintessence analysis — agreed conventions, both signs, full Planck + DESI + all SN samples, with the lensing/clustering prediction attached — does not yet exist. This is a gap a project with UDO-EFT's structure could plausibly help fill, and filling it would be a contribution independent of whether UDO itself survives.
4. **The memory-burden PBH window.** Whether Hawking evaporation slows after half-decay is a quantum-gravity question with no current empirical handle; the reopened low-mass PBH window (§3.7) is therefore a theoretical frontier gap, not a data gap. It should be tracked, not scored.
5. **The MiniBooNE excess.** A $>4\sigma$ electron-like excess now has no accepted explanation, sterile or otherwise. Whatever explains it (exotic interactions, mis-modelled backgrounds, or something new) is unknown physics sitting in published data — a reminder that the anomaly ledger is not empty, merely unexplained.
6. **The neutrino fog as a floor or a fog.** Whether directional detection can restore WIMP sensitivity inside the fog is an open experimental question that decides whether the classic WIMP programme has a next chapter or only an epilogue (XLZD).
7. **EDE's prior-volume problem.** The Bayesian-vs-profile-likelihood divergence (§4.8) is a *methods* gap as much as a physics one: the field lacks a settled convention for reporting evidence in models with strong prior-volume effects. Any project quoting significances for its own multi-parameter model inherits this gap and should report both treatments, as the EDE literature now does at its best.
8. **Growth data at the precision of the background data.** $f\sigma_8$ and lensing measurements still trail BAO in precision; several of the discriminations this document relies on (coupled vs uncoupled, EDE vs late-time, condensate sound speed) will be decided by DESI full-shape, Euclid, and Rubin growth measurements rather than by distances. The project's 28-point instrument, which already includes $f\sigma_8$, is correctly aimed; its growth side is where additional points will bite first.
9. **A scored, perturbation-level UDO-EFT fit does not yet exist in the literature — or, as of this writing, in the project library.** Every other entry in this taxonomy has one. Producing it (CLASS/CAMB-level implementation; Planck spectra, not priors; $P(k)$ and $f\sigma_8(z)$ published alongside $H(z)$) is the single highest-value next step this study identifies, because it converts UDO-EFT from a background-level claimant — where it currently sits mid-pack in a crowded field — into a model that can win or lose on the data that actually discriminate.

### 7.3 Sources (primary and collaboration literature cited)

- DESI Collaboration, *DESI DR2 Results II: Measurements of Baryon Acoustic Oscillations and Cosmological Constraints*, arXiv:2503.14738, Phys. Rev. D (2025). — BAO distances, $\Omega_m = 0.2975\pm0.0086$, $3.1\sigma$ (BAO+CMB) and $2.8$–$4.2\sigma$ (with SNe) preference for $w_0w_a$CDM over $\Lambda$CDM; $\sum m_\nu < 0.064$ eV ($\Lambda$CDM) / $<0.16$ eV ($w_0w_a$).
- Planck Collaboration, *Planck 2018 Results VI: Cosmological Parameters*, A&A 641, A6 (2020). — $\Omega_b h^2$, $\Omega_c h^2$, $\theta_*$.
- Particle Data Group, *WIMP and Dark Matter Searches* and *Axions and Other Similar Particles* reviews (2025 update; 2026 listings). — Direct-detection limit compilations; CAST $g_{a\gamma\gamma} < 5.8\times10^{-11}\ {\rm GeV^{-1}}$.
- LZ Collaboration, PRL 135, 011802 (2025) (280 live days; $\sigma_{\rm SI} < 2.2\times10^{-48}\ {\rm cm^2}$ at 40 GeV); LZ December 2025 release (417 live days; best limits above 5 GeV; $^8$B CE$\nu$NS at $4.5\sigma$).
- ADMX Collaboration: Goodman et al., PRL 134, 111002 (2025), arXiv:2408.15227 (DFSZ excluded 3.27–3.34 $\mu$eV); Carosi et al., PRL 135, 191001 (2025), arXiv:2504.07279 (KSVZ excluded 4.54–5.41 $\mu$eV).
- CAST Collaboration, PRL 133, 221005 (2024), arXiv:2406.16840 (helioscope limit above).
- Iršič et al., PRL 119, 031302 (2017), arXiv:1703.04683; Rogers & Peiris, PRL 126, 071302 (2021) (fuzzy/ultralight Ly$\alpha$ bounds).
- Baur et al. and successors (warm DM / sterile Ly$\alpha$ bounds: $m_X > 4.09$ keV; $m_s > 24.4$ keV, non-resonant).
- MicroBooNE Collaboration, *Nature* (3 Dec 2025), doi:10.1038/s41586-025-09757-7 (single sterile excluded at 95% CL); KATRIN Collaboration, *Nature* (Dec 2025) (Neutrino-4 point rejected at 99.99% CL; gallium best fit excluded at 96.56% CL).
- Gorton & Green, *SciPost Phys.* (2024), arXiv:2403.03839 (PBH asteroid window, extended mass functions); Alexandre, Dvali & Koutssangelas, arXiv:2402.14069 (2024) (memory-burden window — speculative).
- Markevitch et al. (2004); Bradač et al. (2008); Harvey et al. (2015) ($\sigma/m < 0.47\ {\rm cm^2\,g^{-1}}$); Cha et al. (2025), arXiv:2503.21870 (JWST Bullet Cluster, $\sigma/m \lesssim 0.2$–$0.5$); Sirks et al., MNRAS 530, 3160 (2024) (SIDM merger ensemble).
- Sandvik, Tegmark, Zaldarriaga & Waga, arXiv:astro-ph/0212114 (Chaplygin/unified exclusion, 99.999%).
- Akrami et al., arXiv:2504.04226 (2025) (exponential quintessence vs DESI DR2: $3.3$–$3.8\sigma$ over $\Lambda$CDM; $\lambda = 0.698^{+0.173}_{-0.202}$).
- Özülker, Di Valentino & Giarè, Phys. Rev. D 114, 103535 (2026) (crossing excluded-no-crossing at $3.1$–$5.2\sigma$); "Could we be fooled about phantom crossing?" (2025) (3.2% MC artefact rate); "Phantom-crossing dark energy and the $\Omega_m$ tug-of-war," arXiv:2603.22406 (2026).
- Coupled thawing quintessence vs DESI DR2, arXiv:2610.23497 (Oct 2026) ($\Delta\chi^2 = 5$–$15$; 64–92% of CPL gain; $|\beta| < 0.073$ at 95%; bimodal $\beta \simeq \pm 0.05$); coupled-DE lower bound, arXiv:2611.12792 (Nov 2026) ($\beta_{\rm min} = 0.047$–$0.058$; 5–7% DM mass loss); Pourtsidou, arXiv:2509.15091 (2025) (momentum coupling, $\lambda \ge \sqrt{2}$ rehabilitated).
- Qu et al., arXiv:2404.16805 ($f_{\rm EDE} < 0.091$ baseline; $<0.070$ Planck+lensing); Poulin et al., arXiv:2505.08051 ($f_{\rm EDE} = 0.09\pm0.03$ profile likelihood; residual tension $\sim2\sigma$); ACT P-ACT ($f_{\rm EDE} < 0.12$); SPT-3G D1, arXiv:2507.23355 ($f_{\rm EDE} < 0.070$ combined CMB).
- Efstathiou, arXiv:2408.07175 ($\sim$0.04 mag SN offset critique); low-$z$ DES Y5 systematics analysis, arXiv:2502.04212 (0.043 mag intercept discrepancy; preference $<2\sigma$ corrected); DES Collaboration responses and the 2026 DES-Dovekie recalibration ($4.2\sigma \to \approx 3.2\sigma$).
- Vikman, Phys. Rev. D 71, 023515 (2005) (single-field crossing no-go); Caldwell & Linder (thawing/freezing classification).

*End of Academy 04.*
