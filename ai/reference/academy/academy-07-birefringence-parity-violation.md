# Academy 07 — Cosmic Birefringence and Parity Violation in Full

## Scope and evidentiary standard

This file covers cluster (7) for the Tim Reynolds UDO-EFT project: every
claimed detection or measurement of isotropic cosmic birefringence, the
systematics that can fake it, anisotropic birefringence, the full model
space that can produce a parity-violating rotation of light or of
gravitational waves, axiogenesis in depth, laboratory and astrophysical
bounds on the same operators, and the forecasts that will decide the
question.

Evidentiary standard, as ordered for the whole academy series: primary
sources only (peer-reviewed papers and arXiv preprints identified by
arXiv number or DOI), numbers as published, and disputed results given
on **both sides with numbers**. Where a sign convention differs between
papers, that is stated explicitly rather than silently harmonised.
Sign convention note that runs through the entire ledger: most recent
papers (Minami & Komatsu 2020 onward) quote β positive for a clockwise
rotation on the sky in the CMB convention. Some reviews (e.g. the
GR110 review, arXiv:2502.07743) tabulate the same physical results with
the opposite (IAU) sign, so a Planck result appears there as
−0.35° where the original paper says +0.35°. The magnitudes and errors
agree; the sign flip is convention, not disagreement. All values below
use the original papers' own convention unless flagged.

Project anchor, stated once here so the rest of the file can be read
against it. The project repaired the UDO-EFT birefringence sector by
adding a genuine Chern–Simons operator ψF F̃ with coupling
g = β₃/M_Pl, β₃ = 11/200 (Tim's own listed constant), which with the
field's own excursion predicts β = 0.211°–0.265° — a registered
prediction, made before this study. The empirical anchor against which
it is judged is the joint ACT DR6 + Planck PR4 result
β = 0.277° ± 0.057° (Eskilt 2026, arXiv:2608.06480,
Phys. Rev. D 114, 043553), which is a hint, not a detection, for
reasons documented in §3. Nothing in this file retro-fits the
prediction; the "Project use" section (§9) states what would confirm
or kill it.

## 1. What cosmic birefringence is, in one page

In ΛCDM plus the Standard Model, the CMB's parity-odd cross-spectra
vanish: C_ℓ^TB = C_ℓ^EB = 0. A pseudoscalar field φ coupled to
electromagnetism through the Chern–Simons term

  L ⊃ −(g_φγ/4) φ F_μν F̃^μν

makes the two circular polarisation states of a photon propagate at
different phase velocities. Linear polarisation is a superposition of
the two, so its plane rotates during propagation. For a field that
varies slowly compared with the photon travel time, the rotation is
topological — it depends only on the field values at the endpoints
(Harari & Sikivie 1992):

  β = (g_φγ/2) [ φ(t₀) − φ(t_LSS) ] = (g_φγ/2) ∫_{t_LSS}^{t₀} dt φ̇ .

The observed spectra become, for a uniform (isotropic) β,

  C_ℓ^{EB,o} = (1/2) sin(4β) ( C_ℓ^{EE} − C_ℓ^{BB} ),
  C_ℓ^{TB,o} = sin(2β) C_ℓ^{TE},

with EE ≫ BB, so EB is the sensitive channel: a β of 0.3° is a
~1% leakage of EE into EB (2β ≈ 1.05 × 10⁻² rad × (1/2)... precisely,
(1/2) sin(4β) ≈ 2β ≈ 0.0105 for β = 0.30°). Three properties make the
effect identifiable in principle and treacherous in practice:

1. **Achromatic.** The Chern–Simons rotation is independent of photon
   frequency. Faraday rotation from magnetic fields scales as ν⁻².
   Eskilt (2022, arXiv:2203.07015 companion analyses; see §2) tested
   30–353 GHz and found no frequency dependence, disfavouring a
   Faraday origin. The radio-galaxy tomography work (§5.4) now gives
   the tightest late-time spectral-index constraint,
   d = −0.11^{+0.39}_{−0.33} for β ∝ ν^d, excluding Faraday's d = −2
   at more than 5σ (Naokawa & Namikawa 2026, arXiv:2612.25071).
2. **Endpoint-only.** β measures Δφ, not the path. Two models with the
   same Δφ between last scattering and today are indistinguishable in
   the CMB monopole of β; they differ in β(z) at intermediate redshift
   and in the ℓ-dependence (recombination vs reionisation weighting).
   That is the whole subject of tomography (§5).
3. **Exactly degenerate with instrument miscalibration in CMB-only
   data.** A global detector polarisation-angle error α rotates the
   measured polarisation by α. In every CMB-only spectrum, β appears
   only as α + β. This degeneracy, stated precisely in §3.1, is the
   single fact that decides the epistemic status of the entire field.

## 2. Measurement ledger — isotropic β

All errors are 68% C.L. unless stated. "Method" states how the
α–β degeneracy was handled, because the number is meaningless without
it. Self-calibrated results (EB-nulling) measure α + β by construction
and are **not** measurements of β; they are listed separately in §2.2
precisely so they are never conflated with β measurements.

### 2.1 Results that claim to separate β from α

| # | Data | β (deg) | Signif. | Method / degeneracy handling | Source |
|---|------|---------|---------|------------------------------|--------|
| 1 | Planck PR3 (2018), HFI | 0.35 ± 0.14 | 2.4σ; β=0 excluded at 99.2% C.L. | Minami–Komatsu (MK): Galactic foreground EB used as calibrator; per-frequency α_ν fitted jointly | Minami & Komatsu 2020, PRL 125, 221301; arXiv:2011.11254 |
| 2 | Planck PR4 (NPIPE), near full sky | 0.30 ± 0.11 | 2.7σ | MK; two independent dust-EB mitigations; authors explicitly decline to assign cosmological significance pending better foreground knowledge | Diego-Palazuelos et al. 2022, PRL 128, 091302; arXiv:2201.07682 |
| 3 | WMAP 9-yr + Planck PR4, 23–353 GHz, f_sky = 0.92 | 0.342^{+0.094}_{−0.091} | 3.6σ; β=0 excluded at 99.987% C.L. | MK generalised; dust EB parametrised as C_ℓ^{EB,dust} = A_ℓ C_ℓ^{EE,dust} sin(4ψ_ℓ), marginalised | Eskilt & Komatsu 2022, PRD 106, 063503; arXiv:2205.13962 |
| 4 | Planck PR4, LFI+HFI variants | 0.37 ± 0.11 (HFI+LFI); 0.35 ± 0.70 (LFI+WMAP, low-freq only) | — | MK variants tabulated in the GR110 review (IAU sign flipped there) | Eskilt 2022, PRD 106, 063502 and related; via arXiv:2502.07743 Table 1 |
| 5 | ACT DR6 (2017–2022, 19,000 deg²) | 0.215 ± 0.074 | 2.9σ; 99.6% C.L. | **No dust.** Priors on per-array-band α_i from the ACT optics model, marginalised in a Bayesian EB+TB fit | Diego-Palazuelos & Komatsu 2026, PRD 113, L101302; arXiv:2509.13654; DOI 10.1103/pbc3-t52s |
| 6 | ACT DR6, collaboration's own angle | 0.20 ± 0.08 (mean rotation angle) | not claimed as β | ACT DR6 release (Louis et al. 2025) reported the angle but did **not** interpret it as birefringence | Louis et al. 2025 (ACT DR6), as cited in Diego-Palazuelos & Komatsu 2026 |
| 7 | **Joint ACT DR6 + Planck PR4** | **0.277 ± 0.057** | **4.8σ** | Joint fit: 17 miscalibration angles + 3 dust-EB parameters + 1 β; cross-spectra between the two telescopes included; reported instrumental priors taken at face value | **Eskilt 2026, PRD 114, 043553; arXiv:2608.06480** |
| 8 | Joint ACT+Planck, dust-mitigation robustness test | 0.236 ± 0.067 | 3.5σ | 30% Galactic cut, small scales only, dust-dominated Planck maps dropped | Eskilt 2026, ibid. |
| 9 | Joint, Planck α priors removed | 0.280 ± 0.059 | — | Sensitivity test inside the joint paper | Eskilt 2026, ibid. |
| 10 | Joint, both Planck and ACT α priors removed | 0.442 ± 0.098 | — | Shows how much of the 4.8σ is carried by the priors: without them the fit reverts toward the Planck-only, dust-calibrated value with nearly double the error | Eskilt 2026, ibid. |
| 11 | Joint, Planck-only subset inside joint pipeline | 0.387 ± 0.094 | — | Internal split: Planck alone prefers a larger β than ACT alone (~0.21°) — mild internal tension, see §3.5 | Eskilt 2026, via secondary summary of its Fig. 4 splits |
| 12 | Planck PR3, scale-dependence reanalysis | β ≃ 0.30 ± 0.05 (statistical only, no systematic/calibration error) | — | Commander component-separated maps; also fits an ℓ-power-law index n for β_ℓ | arXiv:2507.16714 (Planck scale-dependence study) |
| 13 | Planck detector-set cross-check | 0.37 ± 0.12 (conditional) | — | Differential estimator on 8 Planck detector-set maps; common rotation cancels by construction, so this value is obtained only after borrowing the MK zero point. χ² = 8.18 for 7 dof on the relative angles; no residual above 1.8σ; dust frequency-scaling bias estimated < 0.01° | Lonappan, Keating & Arnold 2026, ApJ Letters |
| 14 | Radio galaxies, RFC + CLASS, 2,111 sources with redshift | μ_β = +0.2 ± 1.0 (Gaussian-population mean); ±0.6° after multi-band stacking | consistent with 0 and with 0.3° | Jet position angle vs polarisation position angle; no CMB, no α degeneracy of the CMB kind; scatter σ_β = 14.7 ± 1.1° per source is the limit | Battye, Jackson & Browne 2026, PRL 137, 061001; DOI 10.1103/5j64-ybm5 |
| 15 | Radio galaxies, POSSUM (ASKAP), ~30,000 sources | +0.48 ± 0.35 | — | Two-population (parallel/perpendicular) test | Brüegen et al. 2026, as compiled in arXiv:2612.25071 |
| 16 | Radio galaxies, SPICE-RACS (ASKAP), ~250,000 sources | +0.09 ± 0.16 (optimal weighting) | — | Two-population test; the statistically strongest radio result; consistent with both 0 and the CMB hint within ~1.3σ of the joint CMB value | Jackson et al. 2026, as compiled in arXiv:2612.25071 |

Reading of the ledger. Every CMB entry that separates α from β lands
between 0.21° and 0.39°, and the two genuinely different calibration
philosophies — Galactic dust (Planck/WMAP line) and instrument optics
modelling (ACT line) — agree within their errors. That concordance is
the strongest argument that the hint is not one pipeline's artefact.
The radio-galaxy line, which shares neither the instruments nor the
calibration problem, is not yet precise enough to confirm or refute
0.28° (best error 0.16°), but its central values are positive in all
three 2026 compilations and it already kills frequency-dependent
(Faraday) explanations of a late-time signal.

### 2.2 Self-calibrated α + β values — not β measurements

Ground-based B-mode experiments historically "self-calibrate" by
nulling EB, which **assumes** β = 0 and absorbs any true β into α.
Their published angles are α + β sums. From Minami & Komatsu (2020),
Table context, and the GR110 review (signs as in the originals;
reviews differ by convention):

- WMAP: α + β = −0.36 ± 1.24° (statistical), with ground-calibration
  systematic σ_syst(α) = 1.5°.
- Planck (pre-MK, collaboration): β = 0.31 ± 0.05 (stat) ± 0.28 (sys),
  the systematic being the ground-based absolute-angle uncertainty
  that the MK method was invented to remove.
- POLARBEAR: α + β = −0.61 ± 0.22° in the Minami & Komatsu quoting
  (the GR110 review tabulates +0.61 ± 0.22° under the opposite sign
  convention).
- SPTpol: α + β = +0.63 ± 0.04° (Minami & Komatsu quoting; −0.63 in
  the review's convention).
- ACT (earlier releases): α + β = 0.12 ± 0.06° and 0.09 ± 0.09° in two
  analyses quoted by Minami & Komatsu; a later ACT analysis with
  optical modelling gave β = −0.07 ± 0.09 (stat) ± 0.10 (sys) in the
  review's tabulation — i.e. consistent with zero before DR6.
- BICEP1: −2.77 ± 0.86 (stat) ± 1.3 (sys)° (dielectric-sheet
  calibration; Kaufman et al. 2014). BICEP2-era joint fits with SPTpol
  and POLARBEAR BB spectra bounded the rms rotation
  (⟨α⟩² + ⟨δα²⟩)^{1/2} < 1.97° (arXiv:1404.1701).

These numbers scatter around zero with errors dominated by absolute
calibration — exactly what one expects if the true β ≈ 0.3° is buried
under per-experiment α errors of 0.3°–1.5°. They neither support nor
contradict the MK/ACT results; they are the reason the MK method
mattered.

### 2.3 The pre-history, briefly

Claims of ~degrees-level rotation from radio-galaxy UV polarisation
(di Serego Alighieri and collaborators) and a ~6° claim in early CMB
analyses did not survive: by the WMAP7/BOOMERanG/QUaD era all methods
sat at ~1° accuracy with 3σ upper limits of a few degrees
(Gluscevic et al.; Kaufman et al. 2014 review tables). The field's
modern era begins only when errors dropped below ~0.3° — i.e. with
Minami & Komatsu 2020. Any model (including UDO-EFT's) that had
predicted β ≳ 1° is already dead; β ≈ 0.2°–0.3° is the only window
the data have ever left open at interesting significance.


## 3. Systematics — why this is a hint and not a detection

### 3.1 The α–β degeneracy, stated precisely

For CMB data alone, every occurrence of β in the observed spectra is
in the combination α + β, where α is the experiment's global
polarisation-angle miscalibration. No re-analysis of CMB maps, however
clever, can separate them: the likelihood is exactly flat along
α + β = const. There are exactly three ways out, and every credible
entry in the ledger uses one of them:

1. **Foreground calibration (Minami–Komatsu).** Galactic foreground
   photons travel ~kpc, not ~14 Gpc. If φ varies slowly, they acquire
   negligible β but the full α. The observed foreground EB is therefore
   rotated by α_ν alone (per frequency ν), while the CMB EB is rotated
   by α_ν + β. Fitting all frequencies jointly, with the foreground's
   different spectral behaviour supplying the leverage, determines
   {α_ν} and the single achromatic β simultaneously (Minami et al.
   2019; Minami & Komatsu 2020). The price: the method needs the
   foreground's **intrinsic** EB to be known or modelled (§3.2).
2. **Instrument-based calibration.** An optics model, a wire-grid or
   dielectric-sheet calibrator, Tau A, or a drone/balloon source gives
   α (or a prior on it) from hardware, not from the sky. ACT DR6's
   optics-model priors are the current exemplar; Simons Observatory's
   sparse wire grid targets a systematic error of 0.08° (arXiv:
   2309.02035), and the SO requirement for its r science is already
   ~0.1° — a factor 5–10 better than previous external calibrations
   (arXiv:1810.04633).
3. **Differential / relative calibration.** Compare detector sets
   against each other: the common (α_common + β) cancels, leaving
   relative α differences. This validates the *pattern* of α's without
   touching the absolute zero point (Lonappan, Keating & Arnold 2026;
   ledger #13). It is a consistency test, not an independent β
   measurement — the authors say so themselves, and the UC San Diego
   release repeats it.

Eskilt's joint analysis is powerful precisely because it combines
routes 1 and 2 on partly independent data **and** adds the ACT×Planck
cross-spectra, in which the two instruments' α's are independent
while β is common. Its own caveat, verbatim in substance: the 4.8σ
holds "taking the reported instrumental priors at face value," and
"unresolved systematics in the data must be understood before we can
draw strong cosmological conclusions." Ledger rows 9–10 quantify the
prior-dependence: drop both prior sets and β moves to
0.442° ± 0.098° — the significance survives mainly because the dust
route still separates α, but the central value moves by ~2.9σ of the
headline error. Anyone quoting "4.8σ detection" without that sentence
is misquoting the paper.

### 3.2 Galactic foreground EB — the dust problem

The MK method's Achilles heel is that polarized Galactic dust may have
its own intrinsic, parity-odd EB correlation, which the method would
otherwise attribute to α and hence leak into β.

- **Why dust EB should exist.** Planck measured positive dust TB.
  In the filament picture, thermal dust emission comes from elongated
  grains aligned with the local magnetic field; density filaments are
  preferentially aligned (or misaligned) with the field. A systematic
  misalignment angle ψ between filament axes and the field generates
  EB ∝ sin(4ψ)-type correlations alongside the observed TE and TB
  (Zaldarriaga 2001; Clark et al. 2015; Huffenberger et al. 2020;
  "The origin of parity violation in polarized dust emission,"
  ApJ 2021, DOI 10.3847/1538-4357/ac0e35). Idealised filaments at 0° or
  90° to the field give pure E; a distribution skewed toward ~45°
  misalignment gives B and EB.
- **How the analyses handle it.** Diego-Palazuelos et al. (2022)
  used two independent mitigations and watched β **decrease as the
  Galactic mask grew** — the signature expected if part of the
  full-sky signal is foreground — and on that basis refused to assign
  cosmological significance. Eskilt & Komatsu (2022) parametrised
  C_ℓ^{EB,dust} with per-ℓ-bin amplitudes A_ℓ and a misalignment
  spectrum, marginalised over them, and recovered stability across
  masks. Eskilt (2026) samples three dust-EB parameters jointly; his
  dust-mitigated robustness test still excludes β = 0 at 3.5σ, and he
  notes that recovering β = 0 would require the dust-EB modelling
  **and** the instrumental priors to fail simultaneously.
- **Filament-model cross-check.** Hervías-Caimapo & Huffenberger
  (2022), extended in arXiv:2408.06214, built a filament model
  calibrated on Planck × H I 21-cm cross-correlations: ~56% of
  filaments with positive misalignment, predicting
  D_ℓ^{EB} ~ a few μK² at 353 GHz. Applied to Planck, the model's
  correction moves β by less than 0.83σ relative to the standard
  results — reassuring, but the model is calibrated on the same sky
  it corrects.
- **Simulation verdict.** Diego-Palazuelos et al. (2023,
  arXiv:2210.07655, "Robustness of cosmic birefringence measurement
  against Galactic foreground emission and instrumental systematics")
  ran the MK estimator on realistic Planck HFI simulations: it is
  robust against angle miscalibration itself, intensity-to-polarisation
  leakage, beam leakage and cross-polarisation — but it **is**
  sensitive to foreground EB, and correcting that bias with current
  component-separated templates (e.g. Commander) is limited by how
  well dust is characterised beyond a modified blackbody. Their
  conclusion is the field's honest position: high-precision data plus
  a dust model beyond the modified-blackbody paradigm are needed for
  a *definitive* measurement.
- **Synchrotron.** No intrinsic parity violation has been detected in
  synchrotron EB; the low-frequency (WMAP/LFI) channels are therefore
  the cleaner MK lever arm, at the cost of larger errors
  (ledger #4: 0.35° ± 0.70°).

### 3.3 Other instrumental systematics

- **Bandpass mismatch** between detectors with different spectral
  responses leaks foreground intensity/polarisation into spurious
  polarisation with a foreground-like spectrum; PR4/NPIPE analyses
  track it through detector-set splits (the null test in Diego-
  Palazuelos et al. 2022 gives β = −0.009° ± 0.003° on foreground-
  removed simulations, i.e. the pipeline itself does not manufacture
  the signal at anything like 0.3°).
- **Beam leakage and I→P leakage** are covered by the simulation
  study above: subdominant for the MK estimator.
- **ACT-specific unknowns.** Diego-Palazuelos & Komatsu (2026) state
  plainly that "there remain systematics in the ACT data that are not
  understood." The TB channel gives a consistent β ≃ 0.2°, which
  limits how large an EB-specific systematic can be, but the ACT
  collaboration itself has not claimed β (ledger #6).
- **The relative-network critique (2026).** A December 2026 analysis
  of "absolute polarization calibration in a relative network"
  (Maley) re-derived the ACT–Planck comparison and showed that
  Eskilt's joint result and the Lonappan et al. transfer analysis can
  share nearly identical *total* rotation for a given Planck map
  (e.g. 0.391° vs 0.393° for 143 GHz set A) while implying different
  β's, because the split between α and β depends on which subset of
  bands carries the absolute reference: e.g. Planck totals transferred
  from ACT via 90+220 GHz give −0.328° ± 0.176° ± 0.066°, while via
  150+220 GHz they give +0.130° ± 0.109° ± 0.069° — a −0.458° ± 0.176°
  route difference — and the joint ACT-optics-prior total is
  0.200° ± 0.036° ± 0.064° at 2.7σ rather than 4.8σ. This is a
  preprint-level methodological critique, not a refutation, but it is
  the sharpest current statement of the sceptical side: **the network
  of relative angles is solid; the absolute zero point is one
  assumption deep.** Both sides, with numbers, as required.

### 3.4 Self-calibration circularity

Any pipeline that nulls EB to set α has assumed the answer. This
matters beyond birefringence: the same 0.1°-level angle errors leak E
into B and bias the tensor-to-scalar ratio r, which is why SO, BICEP
and LiteBIRD all now treat absolute angle calibration as a hardware
deliverable rather than a data product. A birefringence claim that
rests on a self-calibrated dataset is void; none of the ledger's
§2.1 entries does.

### 3.5 Internal tensions worth watching

1. Planck-only (inside the joint pipeline) 0.387° ± 0.094° vs
   ACT-only ~0.21°: a ~1.7σ-level pull in opposite directions around
   the joint 0.277°. Not damning, not nothing.
2. β falls as the Galactic mask grows in PR4 (Diego-Palazuelos et
   al. 2022) but is mask-stable once dust EB is parametrised
   (Eskilt & Komatsu 2022). The difference is the dust model, again.
3. The no-prior joint fit (0.442° ± 0.098°) sits high compared with
   every prior-regularised result, suggesting the dust route alone
   prefers a somewhat larger β than the optics route.

## 4. Anisotropic birefringence

If φ has spatial fluctuations — inevitably, if it was light during
inflation — the rotation is direction-dependent, β(n̂) = β̄ + δβ(n̂).
Anisotropic rotation (i) mode-couples E and B, enabling quadratic-
estimator reconstruction of a rotation field α(n̂), (ii) sources BB
power beyond lensing, and (iii) correlates with temperature if φ
correlates with the inflaton or with structure. Status:

- **Planck 2018 (Gruppuso et al. 2020, JCAP 11, 066;
  arXiv:2008.10334):** no evidence. Scale-invariant amplitude
  A^{αα} ≡ ℓ(ℓ+1)C_ℓ^{αα}/2π < 0.104 deg² (95% C.L.), tightening to
  < 0.085 deg² when the αT cross-amplitude is sliced to zero;
  A^{αT} = 1.50^{+2.41}_{−4.10} μK·deg (95% C.L.). Recast as a
  primordial-magnetic-field (Faraday) bound: B_{1 Mpc} < 26.9 nG
  (marginalised) / 24.3 nG (sliced), 95% C.L.
- **ACT (two seasons, 456 deg²; Namikawa et al. 2020, PRD 101,
  083527):** birefringence spectrum consistent with zero; tightest
  limits at the time over 5′–9° scales, improving scale-invariant
  upper limits by a factor 2–3; equivalent to g_{aγ} H_I < 4.0 × 10⁻²
  (2σ) for a nearly massless axion present during inflation (in the
  paper's normalisation, a bound on the Chern–Simons coupling times
  the inflationary Hubble scale).
- **B-mode route, exact treatment (Lonappan et al. 2025,
  arXiv:2504.13154):** using the exact (beyond thin-LSS) BB spectrum
  from anisotropic birefringence, SPTpol + ACT + POLARBEAR + BICEP
  give A_CB = 0.42^{+0.40}_{−0.34} × 10⁻⁴, consistent with zero
  within 2σ, 95% upper bound A_CB < 1 × 10⁻⁴. No single experiment
  dominates; robust to including an isotropic angle.
- **Time-dependent (oscillating) anisotropy's cousin:** for ALP dark
  matter with m_φ ~ 10⁻²²–10⁻¹⁸ eV the rotation at Earth oscillates
  with period hours–years. ACT DR6's time-domain search (2026,
  arXiv:2610.19049) over 2.5 × 10⁻²³–4.8 × 10⁻²⁰ eV finds nothing and
  sets g_{φγ} < 1.1 × 10⁻¹¹ (m_φ/10⁻²¹ eV) GeV⁻¹ (95%), assuming ALPs
  are all of the dark matter with a stochastically distributed local
  amplitude. Repeating-FRB polarisation arrays give complementary
  oscillation limits g_{aγγ} ≲ 10⁻¹²·⁶–10⁻⁷·⁹ GeV⁻¹ across
  10⁻²³–10⁻¹⁸ eV (arXiv:2609.24085).

Consequence for model-building: an isotropic-only signal with a null
anisotropic sector is a real constraint. A light field present during
inflation generically predicts δβ fluctuations of order
(g_φγ/2)(H_I/2π) per logarithmic interval; the Planck/ACT nulls bound
g_φγ H_I and push viable birefringence fields either to be heavy
during inflation, to have suppressed fluctuations (e.g. a large
effective decay constant during inflation), or to start moving only
after inflation — all three options reappear in §6 and §7.


## 5. Tomography — beta(z), and early vs late origins

The CMB measures one number, beta accumulated from recombination
(plus a reionisation-weighted contribution). Everything else is
inference. The discriminating questions are: when did the field
move, and how much of the rotation is late (z <~ 10), where
independent probes exist?

### 5.1 The mass windows

With beta = (g/2)[phi(0) - phi(z)], the field mass relative to the
Hubble rate at each epoch decides the profile:

- m <~ 1e-33 eV (<~ H0): dark-energy-like. The field is frozen until
  very late, then slow-rolls today. Rotation accumulates almost
  entirely at z <~ a few. Predicts equal beta for recombination and
  reionisation polarisation, and a substantial beta(z) at low z
  measurable with radio galaxies. Quintessence-like ALPs live here.
- 1e-33 to 1e-31 eV: transitional. The field starts moving before
  reionisation. The reionisation bump (l <~ 10) and recombination
  peak (l ~ 100s) then see different effective beta — an
  l-dependent EB shape. This is the CMB-internal tomography of
  Nakatsuka, Namikawa and Komatsu, "Is cosmic birefringence due to
  dark energy or dark matter? A tomographic approach"
  (arXiv:2203.08560): m >~ 1e-32 eV is distinguishable from dark
  energy by a full-sky satellite; m >~ 1e-28 eV makes the field
  oscillate during recombination itself, imprinting a distinctive
  high-l EB shape measurable from the ground, with the bonus that
  the shape measurement is far less calibration-sensitive than the
  amplitude.
- 1e-28 to 1e-24 eV: oscillating dark-matter-like. The endpoint
  formula still applies but phi(z_LSS) oscillates rapidly; the
  effective beta is suppressed/stochastic, and the strong constraints
  come from the anisotropic and time-domain searches of Section 4
  (Sigl and Trivedi 2018, arXiv:1811.07873, derived
  g <~ 1e-17 to 1e-12 GeV^-1 for m ~ 1e-27 to 1e-24 eV from
  Delta-alpha <~ 1 degree — the classic demonstration that
  birefringence is the leading probe in this window).
- m >~ 1e-20 eV: oscillation periods drop below survey cadences;
  FRB and pulsar polarisation arrays and laboratory oscillation
  searches take over (Sections 4 and 8).

### 5.2 The universal late-time profile

For a slow-rolling dark-energy field, Naokawa, Namikawa and
collaborators showed the normalised profile beta(z)/beta_CMB is
universal — independent of the potential's details — because the
field's late evolution is governed by the dark-energy equation of
state rather than microphysics: the rotation accrues predominantly
at z <~ 10 along a fixed curve ("Universal profile for cosmic
birefringence tomography with radio galaxies," arXiv:2504.06709).
A dark-matter-like field gives the opposite signature: beta(z)
approx 0 at low z, all of it early. Distinguishing the two profiles
needs 1e5 to 1e6 polarised radio sources — ASKAP-scale now,
SKA-scale routinely.

### 5.3 What the radio data already say

Battye, Jackson and Browne (2026) give a low-z population mean of
+0.2 +/- 1.0 deg; POSSUM gives +0.48 +/- 0.35 deg; SPICE-RACS gives
+0.09 +/- 0.16 deg. Naokawa and Namikawa (2026, arXiv:2612.25071)
fold these into the dark-energy profile test: the n-pi-ambiguity
branches with nonzero integer n (models whose ALP excursion winds
by extra multiples of pi, predicting large low-z rotations) are
rejected; the n = 0 branch gives beta_CMB = -0.3 +/- 1.3 deg from
radio data alone — consistent with zero and with the CMB hint. The
companion paper (arXiv:2610.39449) excludes |n| >= 1 at more than
2 sigma for log10(m/eV) <~ -30.7. Net: radio tomography has begun
to bite on large-excursion models while remaining insensitive at
the 0.3-degree level. Any model whose beta(z) profile puts >~1 deg
of rotation at z <~ 10 is already excluded; a model whose rotation
is all at z >~ 100 is untouched by radio data and lives or dies by
the CMB l-shape test.

### 5.4 Frequency dependence as a model filter

Chern-Simons beta is achromatic; Faraday beta scales as nu^-2; some
Lorentz-violating operators give beta scaling as nu or nu^2
(Section 6.2). Current status: no frequency dependence across
23-353 GHz (Eskilt and Komatsu 2022); late-time spectral index
d = -0.11 (+0.39, -0.33) for beta proportional to nu^d, Faraday
excluded at more than 5 sigma (Naokawa and Namikawa 2026). A future
detection of any |d| >~ 0.5 would kill the pure psi-F-Ftilde
interpretation outright — including UDO-EFT's repaired sector,
which is achromatic by construction.

## 6. Model space

### 6.1 The standard mechanism: axion-like field plus Chern-Simons term

The operator -(g/4) a F Ftilde, with g = (alpha_em/2pi)(c_gamma/f_a)
in axion models (c_gamma an order-unity anomaly coefficient, f_a
the decay constant) or a free EFT coupling for generic ALPs.
Requirements to hit beta = 0.28 deg = 4.9e-3 rad:

  g * Delta-a = 2 beta = 9.8e-3, i.e. Delta-a / f_a approx 1.3/c_gamma
  for a QCD-like normalisation — an order-unity field excursion in
  units of f_a, or a proportionally larger coupling.

This single equation is the model space's centre of mass: every
viable model is a way of supplying Delta-a ~ f_a (or g Delta-a
~ 1e-2) without violating Section 4's anisotropy limits, Section
8's coupling limits, or structure formation. Early-dark-energy ALPs
(m ~ 1e-27 eV, rolling near recombination), quintessence ALPs
(m <~ 1e-33 eV), and multi-field constructions (e.g. multi-ALP dark
matter, arXiv:2512.21888, where the observed beta fixes
(1/2) g phi_obs at the observer) are all points in this space,
distinguished by their beta(z) and anisotropic signatures per
Sections 5 and 4.

### 6.2 Carroll-Field-Jackiw and the SME: the constant-coefficient limit

Carroll, Field and Jackiw (1990) wrote the dimension-3 CPT-odd term
(k_AF) eps A F — equivalently a Chern-Simons term with a constant
external vector, i.e. a field rolling at constant rate. It produces
frequency-independent rotation Delta-phi = (1/2) k_AF^0 L over path
L. In the Standard-Model Extension this is the CPT-odd photon
coefficient; its birefringent components are bounded at
|k_AF| ~ 1e-43 GeV (Kostelecky and Mewes data tables; reviewed in
arXiv:2001.04706 and arXiv:1812.01702) — numerically of order H0,
i.e. the bound is "less than about one radian across the observable
universe," saturated almost exactly by the beta = 0.3 deg hint
interpreted as a constant k_AF^0 ~ 2 beta / t0 ~ 1e-43 GeV. The
CPT-even k_F coefficients' ten birefringent components are bounded
at 1e-32 to 1e-37 by the absence of energy-dependent vacuum
birefringence in GRB/AGN polarimetry. Two cautions: (i) a
fundamental constant k_AF breaks Lorentz invariance explicitly and
has known unitarity/stability pathologies for timelike k_AF unless
regulated (the massive-CFJ literature exists precisely to patch
this); a rolling dynamical field with the same low-energy effect is
the healthy version, and it is what every modern model, including
the project's psi, actually uses. (ii) SME bounds assume the
coefficient is constant in a Sun-centred frame over the photon
path; a late-time-turning-on field evades the naive application of
GRB bounds because high-z GRB photons traverse mostly the early,
un-rolled field — one more reason beta(z) tomography, not a single
bound, is the right language.

### 6.3 Chern-Simons-modified gravity and chiral gravity

A different operator, theta R Rtilde (gravitational Chern-Simons,
Jackiw and Pi 2003), does not rotate photon polarisation in
propagation. Instead it makes primordial gravitational waves chiral
— unequal left/right amplitudes (amplitude birefringence of GWs) —
sourcing intrinsic TB/EB at last scattering. Gluscevic and
Kamionkowski-line analyses (arXiv:1002.1308) showed the two
mechanisms' TB/EB shapes are highly orthogonal: a propagation
rotation gives C_EB proportional to (C_EE - C_BB) at all l, while
chiral tensors give TB/EB tied to the tensor TE/EE shape,
concentrated at large scales and scaling with r. With r < 0.032
(current BICEP/Keck plus Planck bound), the chiral-gravity
contribution to the observed EB is negligible unless the chirality
parameter is maximal and r saturates its bound — and even then
Planck plus BICEP/Keck likelihood analyses find the chirality
effectively unconstrained yet incapable of mimicking a uniform
0.3-degree rotation (Gerbino et al. 2016: "no hope" for a clean
chirality detection from angular power spectra at allowed r).
Verdict for the ledger: if the beta hint is real, it is a
propagation effect (electromagnetic Chern-Simons), not primordial
chiral gravity. The discriminator is already in hand and will
sharpen with any r detection.

### 6.4 SU(2) gauge fields: gauge-flation and chromo-natural inflation

An isotropic SU(2) background with an axion coupled as
chi F^a Ftilde^a (chromo-natural inflation, Adshead and Wyman 2012;
gauge-flation is the (F Ftilde)^2 cousin) violates parity in the
perturbation action and produces chiral, sourced gravitational
waves plus parity-odd CMB correlations (Adshead, Martinec and Wyman
2013, arXiv:1301.2598). The original models are ruled out by Planck
scalar/tensor data; spectator-axion descendants survive in corners.
Their relevance to beta is indirect but real: (i) they are the
existence proof that parity-violating sectors can hide in the
tensor sector while leaving photon propagation untouched — a model
can have large gravitational parity violation and beta = 0;
(ii) through the gravitational anomaly they generate lepton number
(gravi-leptogenesis, and its SU(2) realisation, arXiv:1208.2807) —
the gravitational cousin of axiogenesis (Section 7), sharing its
logic of converting a parity-odd background rotation into the
baryon asymmetry. For UDO-EFT the lesson is taxonomic: a psi-F-Ftilde
term and a psi-R-Rtilde term are different claims with different
decisive datasets (EB shape versus GW chirality), and conflating
them in a generic "parity violation" claim is an error referees of
this literature will catch.

### 6.5 Nieh-Yan, teleparallel and nonmetricity parity violation

Beyond Riemannian geometry there are three more parity-odd
gravitational densities, each with an axion-like coupling:

- Nieh-Yan modified teleparallel gravity (NYTG): coupling of a
  pseudoscalar to the Nieh-Yan density built from torsion. Produces
  velocity birefringence of GWs (left/right propagate at different
  speeds, equal damping) and is ghost-free — the unique ghost-free
  point in the general parity-violating teleparallel family: adding
  the second quadratic torsion invariant reintroduces ghost
  instabilities in scalar and vector perturbations (Li et al. 2022,
  Phys. Lett. B 834, 137395; arXiv:2201.02357).
- Parity-violating symmetric teleparallel (nonmetricity) gravity:
  scalar couplings to parity-odd invariants quadratic in the
  nonmetricity tensor generically carry a ghost in vector
  perturbations; ghost-free only under a special coefficient
  condition (arXiv:2203.06912).
- Parity-violating scalar-nonmetricity at cubic order: GWs show
  both amplitude and velocity birefringence, with a 1/k phase term
  that makes one helicity gradient-unstable on large scales
  (arXiv:2212.14362) — a model-building warning label.

None of these rotates CMB photons by itself; all are constrained by
GW propagation (GW170817-class speed bounds bite directly on
velocity birefringence) and by the absence of GW birefringence in
LIGO-Virgo catalogues. They belong in this file because a unified
"parity-violating sector" claim — the shape of Tim's proposal —
must state which density it uses; the observational fates of the
four densities (F Ftilde, R Rtilde, torsion Nieh-Yan, nonmetricity)
are completely different.

### 6.6 Also in the space, briefly

- 3-form dark energy (Kamada and Manton 2026, arXiv:2608.05296): a
  dimension-4 photon coupling can yield beta ~ 0.3 deg but ties the
  photon mass to within a few orders of H0 in the decoupling limit;
  a dimension-6 operator needs an extreme coupling and excites the
  longitudinal photon. Its universal beta(z) profiles can mimic or
  differ from an ALP's depending on initial conditions.
- Neutrino-current birefringence: a coupling of photons to the
  cosmic neutrino asymmetry current was proposed as a non-axion
  origin; its gauge-invariant completion is dual to a massless axion
  whose induced electron coupling, fixed by the signal at
  Lambda_* approx 10 TeV, is about 5e-12 GeV^-1 and is excluded by
  the electron g-2 combined with light-shining-through-walls and by
  stellar evolution (2026, arXiv:2611.07578). Closed, on current data.
- Faraday rotation from primordial magnetic fields: excluded as the
  beta origin by achromaticity (Section 5.4) and bounded
  independently by the anisotropic analysis (B_1Mpc < 26.9 nG,
  Section 4).
- Lorentz-violating dimension-5+ operators give energy-dependent
  rotation; GRB polarimetry bounds them far below relevance to a
  0.3-degree achromatic signal.

## 7. Axiogenesis in depth

### 7.1 The original mechanism (Co and Harigaya 2020)

Axiogenesis (Co and Harigaya, PRL 124, 111602, 2020;
arXiv:1910.02080) generates the baryon asymmetry from the rotation
of the QCD axion. The Peccei-Quinn (PQ) symmetry is explicitly
broken in the early universe (e.g. by a higher-dimensional operator
or by quantum-gravity effects), kicking the PQ-charged complex
scalar into coherent rotation in its angular (axion) direction.
That rotation is a PQ charge asymmetry, n_PQ = theta-dot f_a^2.
Through the QCD anomaly the rotating axion background biases QCD
sphaleron transitions, transferring the asymmetry into quark chiral
asymmetries; electroweak sphalerons then convert chiral asymmetry
into B+L. Schematically, the baryon-to-entropy ratio is set by the
axion angular velocity at the weak scale,
eta_B proportional to theta-dot(T_ws), with T_ws approx 130 GeV the
temperature below which electroweak sphalerons switch off. In the
minimal model the required theta-dot is achieved with a relatively
small decay constant, tying the scenario to collider-accessible
physics and to axion dark matter from the same rotation (kinetic
misalignment). Two ingredients are essential and generic: (1) a
coherently rotating pseudoscalar; (2) an anomalous coupling that
lets the rotation bias a number-violating equilibrium process.

### 7.2 The birefringence extension (Co, Hall, Harigaya and Lee 2026)

"Cosmic Birefringence and Axiogenesis" (arXiv:2609.25202, submitted
21 Sep 2026; status: preprint) asks whether the same rotating
axion-like field can also be the field of Section 6.1. Their setup:
an ALP phi, the angular mode of a complex scalar P with approximate
global U(1), decay constant f, coupled to photons with anomaly
coefficient c_gamma. If the rotation, initiated early, persists
down to recombination, the accumulated field change rotates CMB
polarisation by beta = (c_gamma alpha_em / 4 pi) times the angular
excursion — in their normalisation written through the yield
Y_theta of the rotation's angular momentum, with the paper's
benchmark relation beta = 0.003 c_gamma [(-Y_theta/f^2) /
(8.7e-9 GeV^-2)] in radians-scaled units as printed (their Eq. for
beta in terms of Y_theta/f^2). The headline results:

1. **Sign prediction.** The minimal setup predicts a positive beta,
   fixed by the sign of the observed baryon asymmetry: the rotation
   direction that overproduces baryons rather than antibaryons is
   the direction that rotates polarisation positively in the CMB
   convention. This is a genuine, falsifiable correlation — a future
   firm measurement of beta < 0 at the 0.3-degree level kills the
   minimal model outright, with no parameter to adjust.
2. **Why the rotation is large enough.** Birefringence at
   0.3 degrees needs a large accumulated angular momentum — larger
   than vanilla Affleck-Dine rotation supplies in much of the
   parameter space. The paper introduces an exponential enhancement
   of the Affleck-Dine angular momentum via a generalised
   Kim-Nilles-Peloso (clockwork/alignment) mechanism.
3. **Cosmological price tag, stated as a prediction.** Getting both
   eta_B and beta right requires an early period of matter
   domination followed by kination domination (the rotating field's
   kinetic energy redshifting as a^-6), ending at a temperature of
   order 3-50 MeV — just above BBN. That era is falsifiable:
   it alters the expansion history probed by BBN abundances and the
   CMB damping tail, and the matter-kination transition sources a
   characteristic stochastic gravitational-wave background with a
   distinctive spectral shape, in reach of future detectors in
   parts of the parameter space.
4. **Parameter space.** The free quantities are f, c_gamma, the
   ALP mass (which must be small enough that the field rotates
   rather than oscillates through recombination, i.e. effectively
   the light end of Section 5.1's windows), and the initial
   rotation yield. The observed eta_B = 6.1e-10 (Planck/BBN value)
   plus beta approx 0.3 deg over-determine the system by one
   combination, which is what makes the sign and the
   3-50 MeV ending temperature predictions rather than fits.

### 7.3 Testable correlates, collected

- beta > 0 (sign correlation with eta_B > 0).
- A matter+kination era ending at T ~ 3-50 MeV: BBN and
  N_eff-adjacent probes, plus a GW spectral feature.
- The field must still be rotating (not oscillating away) at
  recombination, constraining m_phi to the light windows of
  Section 5.1 and thereby fixing the expected beta(z) shape:
  an axiogenesis field does most of its angular travel early, so
  its low-z beta(z) contribution is comparatively small — the
  radio-galaxy profile test (Section 5.3) therefore discriminates
  axiogenesis-style early rotation from quintessence-style late
  rotation.
- No new collider signal is required by the birefringence version
  (unlike the original QCD-axion axiogenesis with its small f_a);
  the ALP here can have a large f, with c_gamma carrying the
  photon coupling.

### 7.4 What axiogenesis is not

It is not a measurement. It is a preprint (Sep 2026) that takes the
2-4 sigma hint as input. Its value to this project is structural:
it is the only published construction in which one rotating
pseudoscalar simultaneously fixes the sign and rough magnitude of
beta and the baryon asymmetry. Whether UDO-EFT's psi can be
imported into that structure is a sharp question, answered in
Section 9.3 — the short version is no, not without structural
change, for reasons that were flagged by the project before this
study and are confirmed by the paper's own requirements: Tim's psi
is a dark-energy-like scalar with a Chern-Simons coupling fixed by
beta_3 = 11/200, whereas axiogenesis needs a complex scalar with a
(nearly) conserved U(1) charge, a rotation sustained from above
the weak scale to recombination, an anomalous coupling to the SM
fermion/sphaleron sector (not only to photons), and a
matter-kination era. A real scalar slow-rolling at late times
supplies none of those four.

## 8. Laboratory and astrophysical bounds on the same operators

The birefringence operator does not live alone; g_a-gamma is one of
the most bounded couplings in physics. The bounds below are the
ones a psi-F-Ftilde model must clear, with the crucial caveat that
most of them constrain g at masses far above the ultra-light window
where birefringence lives — they bind the coupling's UV completion,
not the ultra-light field directly.

- **CAST helioscope:** g < 0.66e-10 GeV^-1 (95% C.L.) for
  m_a <~ 0.02 eV (CAST Collaboration, Nature Phys. 13, 584, 2017;
  arXiv:1705.02290). Horizontal-branch stars give a comparable
  bound, about 0.34e-10 GeV^-1 from globular-cluster star counts in
  some analyses. IAXO aims an order of magnitude deeper.
  Birefringence needs g * Delta-phi ~ 1e-2 with Delta-phi <~ M_Pl,
  i.e. g >~ 1e-21 GeV^-1 — eleven orders below CAST. No tension;
  conversely, CAST-class experiments will never test the
  birefringence coupling directly.
- **Light-shining-through-walls and (g-2):** decisive only in
  combination, as in the neutrino-current closure of Section 6.6,
  where a second coupling is fixed by the first.
- **Atomic parity violation and cosmic-field searches:** APV in Cs
  measures the weak charge Q_W = -72.11 +/- 0.27 (exp) +/- 0.89
  (theory) in the classic determination, testing the electroweak
  sector, not the photon Chern-Simons term. The relevant laboratory
  channel for cosmic pseudoscalar/vector backgrounds is oscillating
  or static parity-odd effects in atoms: Roberts and Flambaum-line
  calculations (arXiv:1409.2564) convert Cs, Dy, Yb and Tl PNC data
  into limits on a static pseudovector cosmic field's temporal
  component, the strongest being |b_0^e| < 7e-15 GeV from Dy, with
  proton/neutron limits |b_0^p| < 4e-8 GeV and |b_0^n| < 2e-7 GeV
  from Cs anapole data. These bound SME-type fermion-sector
  coefficients, complementary to the photon-sector k_AF bound of
  Section 6.2; a model that generates one generically radiatively
  generates the others, which is why the full SME table, not a
  single bound, is the consistency check.
- **Astrophysical polarimetry:** GRB and AGN polarisation bounds
  the energy-dependent (k_F and dimension-5+) coefficients at
  1e-32 to 1e-37 (Section 6.2); radio-galaxy and quasar alignment
  statistics bound achromatic rotation at degree level historically,
  now superseded at low z by Section 5.3's sub-degree compilations.
- **Domain walls, strings, isocurvature — collateral constraints on
  the axion sector.** If the birefringence field is the angular
  mode of a U(1) broken after inflation, cosmic strings form; when
  the potential tilts, domain walls attach: for domain-wall number
  N_DW >= 2 the walls are stable and overclose the universe — the
  classic domain-wall problem — unless a bias term annihilates
  them (with its own axion-emission and GW signatures); N_DW = 1
  walls are bounded by strings and collapse (Hiramatsu et al.;
  reviewed in arXiv:1305.5338). If the U(1) is broken during
  inflation, there are no defects in our patch, but the light field
  acquires inflationary fluctuations delta-phi ~ H_I/2pi, sourcing
  CDM isocurvature if the field is (part of) the dark matter —
  Planck isocurvature limits then force roughly H_I <~ 1e-5 f_a
  (in the standard quadratic estimate) — and sourcing anisotropic
  birefringence delta-beta, bounded in Section 4. A birefringence
  model must declare its branch: post-inflation breaking (defects,
  stochastic beta across patches, possible wall/string GW and CMB
  signatures) or pre-inflation breaking (isocurvature and
  anisotropic-beta budget). Silence on this point is not a third
  option, and it applies to any UDO-EFT completion that gives psi a
  periodic potential or a complex parent field.

## 9. Forecasts — what will decide it

Forecast sensitivities are quoted as published; they split into two
families that must not be averaged together: Fisher forecasts that
assume calibration is solved, and end-to-end forecasts that carry a
calibration prior. The gap between them is the whole ballgame.

- **Gluscevic et al. 2019 (PRD 100, 023507; arXiv:1904.07855),**
  Fisher-style, current 1-sigma bound 30 arcmin: LiteBIRD 1.5
  arcmin (0.025 deg), Simons Observatory 0.6 arcmin (0.010 deg),
  CMB-S4-like and PICO approx 0.1 arcmin (0.0017 deg) on isotropic
  rotation. In the same paper's tabulated form: sigma(beta) approx
  0.017 deg (LiteBIRD), 0.007 deg (SO), 0.0025 deg (CMB-S4-like),
  0.0015 deg (PICO). Anisotropic scale-invariant amplitude improves
  by 1, 2 and 3 orders of magnitude for LiteBIRD, SO, CMB-S4/PICO
  respectively; the axion bound from anisotropic birefringence
  tightens from f_a >~ 50 H_I to >~ 500 H_I (SO) and a few 1e3 H_I
  (CMB-S4/PICO).
- **Planck scale-dependence study forecasts (arXiv:2507.16714):**
  with a fiducial beta = 0.30 deg, LiteBIRD, SO-LAT and CMB-S4 each
  recover beta_0 to +/- 0.01 to 0.02 deg and the l-dependence index
  n to +/- 0.05 to 0.07 — roughly a factor 5-7 improvement on
  current errors, enough to run the Section 5.1 tomography test.
- **Calibration-carrying forecast (Jost, Errard and Stompor 2022,
  arXiv:2212.08007):** a component-separation framework that needs
  no foreground-EB assumption: with per-channel calibration priors
  sigma(alpha_i) = 0.1 deg, an SO-like set of three small-aperture
  telescopes reaches sigma(beta) = 0.07 deg (0.1 deg in the
  single-channel-prior variant) — enough to confirm or refute
  0.35 deg at 3-5 sigma. This, not the Fisher numbers, is the
  realistic near-term decision threshold.
- **Simons Observatory hardware:** wire-grid calibrator systematic
  0.08 deg (arXiv:2309.02035); a June-Nov 2026 line of work
  (Rigouzzo et al.; SO calibration-transfer analysis,
  arXiv:2611.31235) shows SAT-to-LAT and SAT-to-Planck calibration
  transfer with relative-angle uncertainty approx 0.1 deg at
  l_max 300 improving to approx 0.04 deg at l_max 600, and that the
  LAT l-range can separate scale-independent (dark-energy) from
  scale-dependent (axion dark-matter) rotation in C_EB for a
  fiducial beta = 0.3 deg.
- **LiteBIRD (JAXA, 2030s):** full-sky, 15 bands 40-402 GHz,
  2.2 muK-arcmin combined sensitivity; cosmic-variance-limited
  large-scale E-modes. It is the only planned instrument that runs
  the reionisation-versus-recombination tomography cleanly and the
  only one whose foreground lever arm covers both dust and
  synchrotron from space. Its beta reach (above) turns the current
  hint into either a >10 sigma detection or a <0.05-degree null.
- **Radio/SKA tomography:** 1e5 sources gives approx 0.1-degree
  low-z sensitivity (Battye et al. 2026 estimate); POSSUM is already
  at 0.35 deg with 3e4 sources, SPICE-RACS at 0.16 deg with 2.5e5.
  SKA-era samples (1e6+) push low-z beta(z) errors toward
  0.03-0.05 deg — the decisive range for the universal profile.

Timeline honesty: SO first birefringence-grade results are a
late-2020s prospect; LiteBIRD is a 2030s prospect. Between now and
then, the field advances by reanalysis (better dust models, better
priors, cross-experiment transfers), not by new sky.

## 10. Empirical status — synthesis

For the hint (beta approx +0.28 deg is real):
1. Four semi-independent CMB determinations (PR3, PR4, WMAP+PR4,
   ACT DR6) agree in sign and magnitude, 0.21 to 0.39 deg, using
   two different degeneracy-breaking principles (dust; optics).
2. The joint ACT+Planck analysis, including cross-spectra between
   two instruments with independent miscalibrations, gives
   0.277 +/- 0.057 deg (4.8 sigma at face-value priors), and its
   dust-mitigated variant still excludes zero at 3.5 sigma.
3. The signal is achromatic across 23-353 GHz and across the
   radio/CMB frequency gap (d = -0.11 +0.39/-0.33), excluding the
   known frequency-dependent impostor (Faraday rotation).
4. Planck's relative detector angles are corroborated by an
   estimator that does not use the dust model (Lonappan et al.),
   with dust-scaling bias < 0.01 deg.
5. Independent radio-galaxy statistics give positive central values
   in all three 2026 compilations, the tightest (SPICE-RACS)
   0.09 +/- 0.16 deg.

Against, or rather, limiting the claim:
1. No single dataset reaches 5 sigma on its own; the headline 4.8
   sigma is a joint, prior-dependent number, and removing both
   prior sets moves the central value to 0.442 +/- 0.098 deg.
2. Every dust-route result inherits the foreground-EB model; the
   PR4 central value demonstrably moves with Galactic masking
   before dust-EB parametrisation, and the simulation literature
   (Diego-Palazuelos et al. 2023) states a definitive measurement
   needs dust physics beyond a modified blackbody.
3. ACT's own collaboration has not claimed beta, and its analysts
   report not-understood systematics in DR6.
4. The relative-network reanalysis (Maley 2026) shows the absolute
   zero point is carried by assumptions whose variation moves
   inferred beta by tenths of a degree between calibration routes.
5. Planck-only and ACT-only splits pull in opposite directions
   (0.387 vs approx 0.21 deg) at the approx 1.7 sigma level.
6. The anisotropic sector — a generic companion signal — is null
   everywhere, constraining (not killing) the model space.

Verdict in the project's evidentiary language: a 3-4 sigma-class
hint with two independent calibration philosophies in concordance,
one identified systematic (dust EB) that is modelled but not
measured from first principles, and no absolute-calibration
measurement yet at the 0.05-degree level. It is the strongest
parity-violation hint in cosmology and it is not a detection. The
registered UDO-EFT prediction (0.211-0.265 deg) sits inside the
joint result's 1-sigma band and inside every individual §2.1
determination's 2-sigma band except none — it is consistent with
all of them; consistency at this precision is necessary and very
far from sufficient.

## 11. Project use — exact questions armed

### 11.1 Questions the repaired psi sector must answer, with deciders

Q1. What beta(z) profile does the repaired sector predict?
The repair fixes g = beta_3/M_Pl with beta_3 = 11/200 and the
field's own excursion, yielding beta = 0.211-0.265 deg integrated to
z_LSS. The profile is not optional: it is beta(z) = (g/2)[psi(0) -
psi(z)] evaluated on the model's own background solution. If psi is
dark-energy-like (frozen until late), the universal-profile test
applies: most rotation at z < 10, radio-galaxy beta(low-z) should
equal a large, calculable fraction of beta_CMB. If psi moves early,
beta(z < 10) approx 0 and the CMB l-shape carries the signal.
Deliverable required from the model: a plotted/tabulated beta(z)
at z = 0.1, 0.5, 1, 2, 5, 10, 100, 1100 and the reionisation-vs-
recombination beta split. Deciders: POSSUM/SPICE-RACS now
(0.16-0.35 deg at low z — already excludes a profile putting
>~1 deg at low z), SKA-era radio tomography (0.03-0.05 deg), SO LAT
l-shape and LiteBIRD low-l/high-l split (Section 5.1).

Q2. What is psi's mass, stated against the Section 5.1 windows?
The windows are the taxonomy: <~1e-33 eV (dark energy), 1e-32
(transitional, LiteBIRD-decidable), >~1e-28 (oscillating during
recombination, ground-decidable). A UDO-EFT psi whose effective
mass is not placed in one window has not yet made a birefringence
prediction, only a number. Decider: the EB l-shape (forecast index
errors +/- 0.05-0.07, Section 9).

Q3. What anisotropic beta and isocurvature does the sector imply?
With g fixed by beta_3, delta-beta ~ (g/2) delta-psi. If psi was
light during inflation, delta-psi ~ H_I/2pi per e-fold and the
Planck bound A_alpha-alpha < 0.104 deg^2 (95%) plus the B-mode
bound A_CB < 1e-4 become direct constraints on the model's H_I and
on any mechanism suppressing delta-psi. The model must state its
Section 8 branch (broken during vs after inflation) and its
domain-wall number if psi is periodic or has a complex parent.
Deciders: Planck/ACT anisotropic nulls now; LiteBIRD/CMB-S4
anisotropic improvements (1-3 orders of magnitude).

Q4. Is the sign right, and is it predicted or fitted?
The empirical hint is positive in the CMB convention. Axiogenesis
(Section 7) shows what a sign prediction looks like: the sign is
forced by an independent observable (eta_B). If UDO-EFT's
beta = +0.211 to +0.265 deg obtains its sign from the sign of the
excursion psi(0) - psi(LSS), the model should state what fixes
that sign; an excursion whose sign is a free initial condition
predicts |beta|, not beta.

Q5. Frequency independence.
The sector is achromatic by construction; the current constraint
d = -0.11 (+0.39, -0.33) already excludes Faraday-like behaviour
at >5 sigma. Any UDO-EFT term beyond psi-F-Ftilde that contributes
frequency-dependent rotation must be shown subdominant against
this bound.

Q6. Which dataset decides the registered prediction?
Ranked: (1) SO with wire-grid absolute calibration at
0.08-0.1 deg — first dataset able to confirm/refute 0.24 deg at
3-5 sigma without foreground-EB assumptions (Jost et al. forecast
sigma(beta) = 0.07 deg). (2) LiteBIRD — definitive amplitude plus
tomography. (3) Continued ACT x Planck cross-work with improved
priors — incremental. The prediction 0.211-0.265 deg is falsified
by a calibration-grade measurement of beta < 0.10 deg or
beta > 0.40 deg at 3 sigma, or by a confirmed negative sign.
It is not confirmed by further dust-route reanalyses of Planck,
which share the hint's existing systematic.

### 11.2 Can axiogenesis be structurally imported into UDO-EFT?

Assessment, following Section 7.4. Import requires four structural
elements Tim's psi does not currently have: (i) a complex scalar
whose angular mode is psi, carrying a nearly conserved U(1) charge
so that "rotation" and a yield Y_theta exist; (ii) rotation
sustained from above the weak scale (T >~ 130 GeV) to
recombination, i.e. psi's dynamics are early-universe dynamics,
not late-time quintessence; (iii) an anomalous coupling of the
rotation to the SM sphaleron sector (QCD/electroweak), in addition
to psi-F-Ftilde — the photon coupling alone produces beta but no
baryons; (iv) the matter-kination era ending at 3-50 MeV, with its
BBN and GW consequences accepted as predictions of the combined
model. If all four are added, the import is legitimate and buys
two things: a predicted sign for beta (from eta_B) and an
independent falsification channel (the kination GW signature).
If any of (i)-(iii) is missing, the correct statement is the one
the project already uses: axiogenesis is a lead and an analogy,
not a component of UDO-EFT. Note also the quantitative check an
import must pass: with g fixed at beta_3/M_Pl (beta_3 = 11/200),
the axiogenesis relation between Y_theta/f^2 and beta
(Co et al. 2026) determines the required rotation yield; whether
that yield simultaneously returns eta_B = 6.1e-10 is a computation,
not an assumption, and it either closes or it does not.

### 11.3 Frontier gaps

1. **No absolute polarisation calibration at the 0.05-degree level
   exists for any CMB dataset.** Every beta number in this file is
   one calibration assumption deep (dust model, optics model, or
   borrowed zero point). SO's wire grid (0.08 deg systematic) is
   the first hardware attempt at the required level; until it (or
   a POLOCALC-class source at approx 0.01 deg) flies/operates, the
   field cannot convert its hint into a detection. This is the
   top frontier gap.
2. **Foreground EB is modelled, not measured.** The dust EB
   spectrum's amplitude and l-shape rest on the filament-
   misalignment ansatz calibrated on the same Planck sky it
   corrects. An independent dust-EB measurement (e.g. from
   starlight polarisation plus H I filament statistics off the CMB
   sky) does not yet exist at the needed precision.
3. **beta(z) is unmeasured between z = 0 and z = 1100 at the
   0.3-degree level.** Radio tomography is at 0.16 deg (low z,
   population mean) and the CMB at one integrated number; the
   entire early-vs-late discrimination — the question that decides
   which model class (and which UDO-EFT background solution) is
   viable — awaits SKA-scale samples and LiteBIRD's l-split.
4. **The anisotropic sector's nulls are not yet folded into most
   birefringence model papers.** Models are routinely fit to the
   isotropic number alone; a joint isotropic+anisotropic+
   isocurvature likelihood standard does not exist in the
   literature as a community tool.
5. **Axiogenesis' kination era (ending 3-50 MeV) sits in a
   poorly probed expansion-history window** — below CMB primary
   sensitivity, above/at BBN — where the GW signature is
   model-dependent; a dedicated probe forecast for that specific
   era is missing.
6. **Sign conventions remain a live source of literature error**
   (IAU vs CMB flips in review tables, Section 2 preamble). Any
   future meta-analysis, including this project's, must re-derive
   signs from the original estimators rather than copying tables.

## References (primary sources cited)

- Minami & Komatsu 2020, PRL 125, 221301; arXiv:2011.11254.
- Diego-Palazuelos et al. 2022, PRL 128, 091302; arXiv:2201.07682.
- Eskilt & Komatsu 2022, PRD 106, 063503; arXiv:2205.13962.
- Diego-Palazuelos & Komatsu 2026, PRD 113, L101302;
  arXiv:2509.13654; DOI 10.1103/pbc3-t52s.
- Eskilt 2026, PRD 114, 043553; arXiv:2608.06480.
- Lonappan, Keating & Arnold 2026, ApJ Letters (Planck detector-set
  relative calibration).
- Diego-Palazuelos et al. 2023, arXiv:2210.07655 (robustness
  simulations).
- Hervias-Caimapo & Huffenberger 2022; arXiv:2408.06214 (filament
  dust-EB model). Clark et al. 2015; Huffenberger et al. 2020;
  ApJ 2021, DOI 10.3847/1538-4357/ac0e35 (dust TB/EB origin).
- Gruppuso et al. 2020, JCAP 11, 066; arXiv:2008.10334 (Planck
  anisotropic).
- Namikawa et al. 2020, PRD 101, 083527 (ACT anisotropic).
- Lonappan et al. 2025, arXiv:2504.13154 (anisotropic B-mode bound).
- ACT DR6 time-domain ALP search 2026, arXiv:2610.19049; FRB array,
  arXiv:2609.24085; Sigl & Trivedi 2018, arXiv:1811.07873.
- Nakatsuka, Namikawa & Komatsu, arXiv:2203.08560 (tomography);
  Naokawa & Namikawa et al., arXiv:2504.06709 (universal profile);
  Naokawa & Namikawa 2026, arXiv:2612.25071 and arXiv:2610.39449
  (radio tomography constraints).
- Battye, Jackson & Browne 2026, PRL 137, 061001;
  DOI 10.1103/5j64-ybm5 (radio sources).
- Carroll, Field & Jackiw 1990; Kostelecky & Mewes SME data
  tables; arXiv:2001.04706; arXiv:1812.01702.
- Gluscevic, Kamionkowski & Cooray / Gluscevic et al.,
  arXiv:1002.1308 (chiral gravity vs birefringence);
  Gerbino et al. 2016, arXiv:1605.09357 (chirality, "no hope").
- Adshead, Martinec & Wyman 2013, arXiv:1301.2598 (chromo-natural);
  arXiv:1208.2807 (SU(2) leptogenesis).
- Li et al. 2022, PLB 834, 137395; arXiv:2201.02357 (Nieh-Yan
  ghost analysis); arXiv:2203.06912 (nonmetricity PV);
  arXiv:2212.14362 (scalar-nonmetricity GW polarisation).
- Kamada & Manton 2026, arXiv:2608.05296 (3-form); arXiv:2611.07578
  (neutrino-current closure).
- Co & Harigaya 2020, PRL 124, 111602; arXiv:1910.02080
  (axiogenesis). Co, Hall, Harigaya & Lee 2026, arXiv:2609.25202
  (birefringence and axiogenesis) — preprint.
- CAST Collaboration 2017, Nature Phys. 13, 584; arXiv:1705.02290.
- Roberts & Flambaum et al., arXiv:1409.2564 (atomic PNC cosmic
  fields). Hiramatsu et al.; arXiv:1305.5338 (domain walls and
  isocurvature review).
- Gluscevic et al. 2019, PRD 100, 023507; arXiv:1904.07855
  (forecasts); arXiv:2507.16714 (scale dependence and forecasts);
  Jost, Errard & Stompor 2022, arXiv:2212.08007 (SO forecast with
  calibration priors); arXiv:2309.02035 (SO wire grid);
  arXiv:1810.04633 (SO calibration strategies); arXiv:2611.31235
  (SO calibration transfer, 2026 preprint).
- GR110 review of cosmic polarisation rotation, arXiv:2502.07743
  (used for cross-checking tabulated values; sign convention
  differs from originals as noted).
- Maley 2026, "Absolute polarization calibration in a relative
  network" (preprint; sceptical reanalysis of the ACT-Planck
  calibration comparison).

*End of Academy 07.*
