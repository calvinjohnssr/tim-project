# Academy 02 — Cluster 2: The Observational Frontier, Probe by Probe

**Project:** Tim Reynolds UDO-EFT audit library  
**Date compiled:** 16 December 2026 (America/Chicago)  
**Baseline extended:** `~/workspace/tim-project/reference/nasa-cern-benchmark.md`  
**Standard applied:** Every load-bearing number below is traced to a primary collaboration paper, arXiv record, or collaboration science-case document as published. Where a number could not be verified from a primary source in this pass, it is explicitly flagged **[UNVERIFIED — do not quote]**. Disputed results are reported both sides. Design sensitivities are *design* values from the collaborations' own documents, not achieved values, and are labelled as such.

---

## 0. What future data must judge — the five framework quantities

The UDO-EFT framework, as audited by this project, makes or requires statements about five quantities that upcoming data will decide. This study is organised so that each probe section ends by naming which of these it bites.

| # | Framework quantity | Project state at compilation |
|---|---|---|
| **Q1 — Expansion** | Thawing-scalar trajectory $w(z)$. Project compressed instrument (28 points: DESI BAO 13 + Planck $(R,\ell_A)$ + Pantheon+ 9 bins + $f\sigma_8$ 4): UDO-EFT / project-model $\chi^2 = 34.7$–$35.3$, DESI-CPL best fit $29.8$, $\Lambda$CDM $57.0$. Deficit concentrated in the Planck shift parameter $R$. CPL-equivalent of the project trajectory $\approx (-0.85, -0.21)$. |
| **Q2 — Growth** | Condensate is CDM-equivalent at linear order *except* a $Q(a)$ exchange bump: $w_A$ peaking $+0.029$ at $z\approx0.48$, $-7.4\%$ density deviation today. Its $S_8$ / $f\sigma_8(z)$ signature has **never been computed**. The project's "D2" run will compute it. This study states the precision D2 will be judged against. |
| **Q3 — Birefringence** | $\psi F\tilde F$ Chern–Simons prediction $\beta \in [0.211^\circ, 0.265^\circ]$, with tomographic discriminator $\beta(z\approx0.5)\in[0.10^\circ,0.17^\circ]$. |
| **Q4 — Resonance** | Scalar at $M = 1.8226$ TeV, $\sigma_{\rm VBF}=0.041$ fb (asserted in the abstract; no computation in the filed documents — see benchmark §4). Below HL-LHC reach ($\sim0.2$–$0.9$ fb on $\sigma\times{\rm BR}$); $820$–$1{,}230$ produced events at FCC-hh luminosities *by luminosity scaling only* (parton-luminosity growth not computed). |
| **Q5 — Proton lifetime** | Framework requires $\tau_p \gtrsim 10^{34}$ yr class bounds respected. Current binding limit: Super-Kamiokande $\tau/B(p\to e^+\pi^0) > 2.4\times10^{34}$ yr (90% CL). The audit's structural finding (benchmark row 10) is that a Pati–Salam scale $M_0 = 7.878\times10^{13}$ GeV gives a dimension-6 estimate $\sim2\times10^{27}$ yr unless a selection rule forbids the operators — none is named in any filed version. |

**Reading rule for this whole file.** A probe "decides" a quantity only if its *achieved* (not design) precision, after its dominant systematics, is smaller than the separation between the framework value and the $\Lambda$CDM / Standard Model value. Several sections below conclude that the advertised design precision would decide the question but the *funded, scheduled* instrument will not arrive on the advertised date. That distinction — design vs. funded reality — is the single largest change to the frontier since the benchmark was written, and §1.4 documents it.

---

## 1. Probe (a): The cosmic microwave background

### 1.1 Planck legacy (ESA, with NASA participation)

**Current best (as published).** Planck Collaboration, *A&A* 641, A6 (2020), arXiv:1807.06209, base $\Lambda$CDM, TT,TE,EE+lowE+lensing: $H_0 = 67.36\pm0.54$ km s$^{-1}$ Mpc$^{-1}$, $\Omega_m = 0.3153\pm0.0073$, $\sigma_8 = 0.811\pm0.006$, $S_8 = 0.832\pm0.013$, $n_s = 0.9649\pm0.0042$, $100\theta_* = 1.0411\pm0.0003$. Planck lensing (A&A 641, A8 (2020), arXiv:1807.06210): lensing detected at $40\sigma$; lensing alone publishes $\sigma_8\Omega_m^{0.25}=0.589\pm0.020$ (not an $S_8$). These are the benchmark's §1.1 numbers and remain the reference against which the framework's $R$ deficit is defined: the project model gives $R = 1.7381$ vs. published $1.7502\pm0.0046$.

**Dominant systematics.** Planck is a finished mission; its legacy systematics are frozen into the likelihoods: absolute calibration, beam transfer functions, foreground modelling at high $\ell$, and the low-$\ell$ polarisation ($\tau$) treatment. The PR4/NPIPE reprocessing shifts some parameters at the $\lesssim0.5\sigma$ level relative to PR3; birefringence analyses differ between PR3 and PR4 at a level comparable to the signal (§1.3) — a fact that matters directly for Q3.

**What Planck cannot do.** Planck's polarisation angle was not absolutely calibrated to the accuracy a birefringence measurement needs. Planck Collaboration XLIX (2016) quoted $\beta = 0.31^\circ \pm 0.05^\circ\,({\rm stat}) \pm 0.28^\circ\,({\rm sys})$, where "sys" is precisely the global polarisation-angle uncertainty. Any use of Planck alone to "confirm" $\beta\approx0.3^\circ$ without the foreground-calibration method of §1.3 is circular.

### 1.2 ACT DR6 (ground, NSF/DOE)

**Current best (as published).** Louis et al. (ACT), *JCAP* 11 (2025) 062, arXiv:2503.14452 (P-ACT: ACT DR6 power spectra + Planck + lensing + DESI BAO): with DESI DR2, $H_0 = 68.43\pm0.27$, $\sigma_8 = 0.813\pm0.005$, $n_s = 0.974\pm0.003$; with DESI DR1, $H_0 = 68.22\pm0.36$. ACT DR6 lensing (Madhavacheril et al., *ApJ* 962, 113 (2024), and the DR6 lensing power-spectrum paper, arXiv:2503.14453 suite): lensing amplitude measured at $2.3\%$ precision ($43\sigma$), $A_{\rm lens} = 1.013\pm0.023$ relative to the Planck 2018 best fit; $S_8^{\rm CMBL}\equiv\sigma_8(\Omega_m/0.3)^{0.25} = 0.818\pm0.022$ from ACT DR6 lensing alone, $0.813\pm0.018$ combined with Planck NPIPE lensing.

**Extended models.** ACT DR6 extended-model analysis (Calabrese et al., *JCAP* 11 (2025) 063, arXiv:2503.14454): $N_{\rm eff} = 2.86\pm0.13$ (ACT+Planck; $2.89\pm0.11$ with BBN), $\sum m_\nu < 0.082$ eV (95% CL, in $\Lambda$CDM — see §7.4 for why this number must not be applied to Q1's model class), running $dn_s/d\ln k = 0.0062\pm0.0052$, $w = -0.986\pm0.025$ (constant-$w$ fit), growth index $\gamma = 0.663\pm0.052$. Combined with BICEP/Keck, $r < 0.038$ (95% CL).

> **Supersession note vs. the benchmark.** The benchmark (§1.2) quoted ACT lensing $S_8 = 0.840\pm0.028$ (lensing+BAO+BBN) and $0.831\pm0.023$ (ACT+Planck lensing). Those remain correct *as published in 2024*, but the DR6 lensing power-spectrum paper's headline combination is now the $S_8^{\rm CMBL}$ quantity above ($0.813\pm0.018$), which is a different parameter combination ($\Omega_m^{0.25}$, not $\Omega_m^{0.5}$). The two must not be mixed in one $S_8$ ladder. The ordering primary-CMB $>$ CMB-lensing $>$ galaxy-lensing that a late-time growth suppression (Q2) would produce is *suggested* by the current numbers but is not established: the three tiers' errors still overlap.

**Dominant systematics.** Atmospheric loading and ground pickup at large scales (ACT cannot access the reionisation bump or the largest-scale $B$-modes), foregrounds (tSZ, CIB, radio sources) at high $\ell$, and polarisation-angle calibration — ACT's angles come from an optical model, which is exactly what makes its birefringence cross-check (§1.3) valuable and exactly what limits it.

**Status.** ACT has completed observations (the telescope was decommissioned in favour of the Simons Observatory). DR6 is the final ACT cosmology release. There is no "next ACT."

### 1.3 Cosmic birefringence — the current state, both sides

This is the observable for Q3, and it is **disputed**. Both sides are reported here; neither is quoted as settled.

**The hint.** Minami & Komatsu, *PRL* 125, 221301 (2020), arXiv:2011.11254, applied the foreground method — Galactic dust polarisation is rotated by the instrumental miscalibration angle $\alpha$ but (to excellent approximation) not by the cosmic angle $\beta$, so fitting CMB and foreground $EB$ spectra jointly separates them — to Planck PR3: $\beta = 0.35^\circ \pm 0.14^\circ$ (68% CL), excluding $\beta=0$ at 99.2% CL ($2.4\sigma$). Applied to Planck PR4: $\beta = 0.30^\circ \pm 0.11^\circ$. Planck+WMAP joint analyses give $\beta \approx 0.34^\circ \pm 0.09^\circ$ ($\sim3.6\sigma$). These values sit *above* the framework's Q3 interval $[0.211^\circ, 0.265^\circ]$ by roughly $0.5$–$1\sigma$ depending on dataset — the framework is not "confirmed" by the hint; it is at the hint's low edge.

**The counter-side.** (i) The method assumes the foreground $EB$ correlation is intrinsic to dust physics and correctly modelled; if Galactic dust has its own parity-odd $EB$ signal (e.g. from misaligned filamentary structure), it leaks directly into $\beta$. This foreground-$EB$ modelling is the dominant systematic and is not settled. (ii) Ground experiments that self-calibrate by nulling $EB$ measure $\alpha+\beta$, not $\beta$: published values scatter widely (POLARBEAR $-0.61^\circ\pm0.22^\circ$, SPTpol $0.63^\circ\pm0.04^\circ$ in the conventions tabulated by Minami & Komatsu's review of the literature) — that scatter is itself evidence that angle calibration, not cosmology, dominates at present. (iii) ACT DR6's own angle, derived from its optical model, is $\approx0.20^\circ\pm0.08^\circ$ and was **not** interpreted by the ACT collaboration as a birefringence detection; a reanalysis with angle priors (Diego-Palazuelos & Komatsu, 2025/2026) obtains $\beta = 0.215^\circ\pm0.074^\circ$ ($2.9\sigma$), which *does* fall inside the framework's Q3 interval. A joint Planck+ACT analysis (Eskilt, 2026) reports $\beta = 0.277^\circ\pm0.057^\circ$. **Status as published: a $2.4$–$3.6\sigma$ hint whose central value moves by $\sim0.1^\circ$ between datasets and methods — comparable to the full width ($0.054^\circ$) of the framework's predicted interval.** Present data therefore neither confirm nor exclude Q3; they establish that the question is worth a calibrated instrument.

**Anisotropic birefringence.** SPT-3G (Coerver et al., arXiv:2611.18876, Nov 2026; two years of SPT-3G data): rotation-angle power spectrum in six bins, $20<L<2048$, consistent with zero; scale-invariant amplitude $A_{\rm CB} < 0.027$ (95% CL) — the best such limit — implying $g_{\phi\gamma} < 1.7\times10^{-2}/H_I$ and $B_{1\,{\rm Mpc}} < 9.6$ nG under the respective single-source assumptions. A foreground-marginalised $BB$-likelihood analysis of SPT-3G D1 (Balkenhol et al., *Open J. Astrophys.* 8 (2025), arXiv:2510.07928) gives $A_{\rm CB} < 1.2\times10^{-4}$, tightening to $0.53\times10^{-4}$ with a lensing prior (note: this $A_{\rm CB}$ is a differently normalised $BB$-space amplitude — the two SPT numbers are not the same statistic and must not be compared directly). Q3 as filed is an *isotropic* prediction; the anisotropic limits constrain the field's fluctuation spectrum, which the framework has not published — a gap (§9).

**Tomography.** Sherwin & Namikawa, *MNRAS* 520, 3298 (2023): because CMB polarisation is generated at both recombination and reionisation, the *difference* of the two epochs' rotation angles is immune to a global miscalibration, and LiteBIRD-class data can measure that difference to $\sim0.05^\circ$. This is the published route to the framework's tomographic discriminator $\beta(z\approx0.5)\in[0.10^\circ,0.17^\circ]$ — but note carefully: the reionisation/recombination difference probes $z\sim1100$ vs. $z\sim8$, **not** $z\approx0.5$. A genuine $z\approx0.5$ tomographic point requires cross-correlation of the rotation field with a $z\approx0.5$ tracer (galaxy surveys) or polarised sources at that redshift. No collaboration science-case document located in this pass publishes a design sensitivity for $\beta(z\approx0.5)$ specifically. **[UNVERIFIED — the $z\approx0.5$ tomographic sensitivity has no published design number; the framework's discriminator currently has no named instrument that has committed to measuring it.]**

### 1.4 Next generation: LiteBIRD and CMB-S4 — design vs. reality

**LiteBIRD (JAXA-led space mission).** Design (LiteBIRD Collaboration, *PTEP* 2023, and arXiv:2406.02724): full-sky polarisation, 15 bands 34–448 GHz, $\sim2.0$–$2.2\,\mu$K-arcmin combined sensitivity, 3-year survey at L2. Science requirements as published: total uncertainty on the tensor-to-scalar ratio $\delta r < 0.001$ (including systematics and foreground-removal bias), i.e. $\sigma(r)\approx0.001$ class. For birefringence, forecast literature (not a collaboration requirement document): isotropic-$\beta$ $1\sigma$ sensitivity $\approx1.5$ arcmin $\approx 0.025^\circ$ (Pogosian et al.-class forecasts, *PRD* 100, 023507 (2019), Table V lineage: LiteBIRD $\sigma(\beta)\sim0.017^\circ$–$0.025^\circ$ depending on foreground assumptions). At $\sigma(\beta)\approx0.02^\circ$, the framework's Q3 interval (width $0.054^\circ$, centred $0.238^\circ$) would be tested decisively: $\beta=0$ would be excluded at $>10\sigma$ if the central value holds, and the interval itself would be resolved to $\sim\pm0.4$ of its width. **Schedule realism — supersession vs. the benchmark-era assumption of "~2032":** following KEK's October 2024 withdrawal from its hardware role and a reformation study, JAXA/ISAS cleared LiteBIRD to proceed in September 2025 toward a mission definition review planned for summer 2026, with launch now targeted for **Japanese fiscal year 2036** (JAXA/ISAS spacecraft page, updated Oct 2024). First cosmology results would follow in the late 2030s. Any project document that still says "LiteBIRD ~2032 decides Q3" is out of date.

**CMB-S4 (US ground, DOE/NSF).** Design (CMB-S4 Science Book / Snowmass lineage): $\sim$500,000 detectors at the South Pole and in Chile, $\sigma(r)\approx5\times10^{-4}$ (published design figures range $0.0005$–$0.001$ by configuration), $\sigma(N_{\rm eff})\approx0.02$–$0.03$, lensing $S_8$ at the $\sim1\%$ level, isotropic-$\beta$ forecast $\sigma(\beta)\sim0.1$ arcmin $\approx0.002^\circ$ in the 2019 forecast literature (CMB-S4-like configuration). **Status — this is the benchmark's largest supersession:** on **9 July 2025, DOE and NSF jointly announced they can no longer support the CMB-S4 project**; DOE FY2026 requested \$0 for it, and the March 2026 AAAC report reaffirmed the termination. The collaboration has explored a Chile-only descope (costed in 2025 at roughly \$389M–\$468M in the revised project plan) but **no funded carrier for the CMB-S4 design sensitivities exists as of compilation**. The design numbers remain useful as benchmarks of what the measurement *requires*; they must not be cited as upcoming data. The funded US ground programme is now the Simons Observatory ($\sigma(r)\approx0.003$ design; birefringence via its own angle calibration), BICEP Array, and SPT-3G's completed survey.

**What this means for the framework.** Q3's decisive test has moved from "~2030–2032" to **LiteBIRD, late 2030s**, with Simons Observatory + SPT-3G + ACT-successor analyses providing $\sigma(\beta)\sim0.05^\circ$–$0.08^\circ$ class incremental tests in the late 2020s — enough to strengthen or weaken the hint, not enough to resolve the framework's $0.054^\circ$-wide interval cleanly. Q1's $R$-deficit test via a full CMB likelihood (benchmark gap #1) gains nothing scheduled: no funded Stage-4 CMB experiment will re-measure the acoustic scale better than Planck+ACT+SO before the 2030s.

### 1.5 SPT-3G current state

SPT-3G D1 (Zebrowski et al. 2025): temperature and polarisation power spectra from 2019–2020 observations of the Main field, with cosmology consistent with Planck $\Lambda$CDM. The full SPT-3G survey (2019–2024) analysis is in progress; its lensing and $BB$ products are the near-term increment on both $S_8^{\rm CMBL}$ and anisotropic birefringence. Dominant systematics: beam and calibration transfer from Planck cross-correlation, foreground marginalisation in $BB$, and (for birefringence) the same angle-calibration degeneracy as every ground instrument.

---

## 2. Probe (b): BAO and redshift-space distortions — DESI and Euclid

### 2.1 DESI DR2 BAO (current best)

DESI Collaboration, arXiv:2503.14738 (2025), *PRD* (2025): $>14$ million galaxies and quasars, three years of operation. DESI alone, flat $\Lambda$CDM: $\Omega_m = 0.2975\pm0.0086$. CPL combinations (the numbers the framework's Q1 is scored against): DESI+CMB $(w_0,w_a) = (-0.42\pm0.21,\,-1.75\pm0.58)$, $3.1\sigma$ over $\Lambda$CDM; +Pantheon+ $(-0.838\pm0.055,\,-0.62)$, $2.8\sigma$; +Union3 $(-0.667,\,-1.09)$, $3.8\sigma$; +DES-Y5 $(-0.752,\,-0.86)$, $4.2\sigma$. **Disputed — both sides in §4.** The BAO distance precision per redshift bin is sub-percent to $\sim1\%$ across $0.1<z<2.3$ (galaxies/quasars) plus Ly$\alpha$ at $z\approx2.3$.

**Dominant systematics.** BAO: reconstruction modelling, fiducial-cosmology (Alcock–Paczyński) assumptions, and tracer-dependent observational systematics (imaging systematics for photometrically selected targets, fibre-assignment incompleteness). These are controlled below the statistical error in DR2 but are the floor for the final survey.

### 2.2 DESI full-shape programme (the Q2 instrument inside DESI)

DESI 2024 V (Adame et al., *JCAP* 09 (2025) 008, arXiv:2411.12021) and VII (*JCAP* 07 (2025) 028): DR1 full-shape (FS) analysis of $>4.7$ million galaxies/quasars, $0.1<z<2.1$, six bins, $\sim7{,}500$ deg², catalogue-level blinded. Compressed RSD amplitude precision: **4.7% combined** — one year of DESI matching twenty years of the previous generation. Direct $\Lambda$CDM fit (FS+BAO, BBN $\omega_b$ prior, weak $n_s$ prior): $\Omega_m = 0.296\pm0.010$, $H_0 = 68.63\pm0.79$, $\sigma_8 = 0.841\pm0.034$. FS+BAO+CMB: $\sigma_8 = 0.8121\pm0.0053$ (note: this tight error is CMB-driven). Modified-gravity parameters (FS+BAO+CMB+DES Y3): $\mu_0 = 0.04\pm0.22$, $\Sigma_0 = 0.044\pm0.047$ — GR-consistent. DR2 full-shape (including Ly$\alpha$ AP/RSD) was reported as unblinded and in preparation in collaboration presentations through 2026; as of compilation no DR2 FS cosmology paper has been published. **[Status flag: DR2 full-shape numbers must not be quoted until the collaboration paper appears.]**

**Final-survey reach.** DESI completed its planned five-year survey in **April 2026** with $>47$ million galaxies and quasars; full-survey dark-energy results are expected in **2027** (collaboration statements, 2026). Scaling DR1's 4.7% RSD precision by the $\sim$3$\times$ DR1→final volume gives a forecast combined $f\sigma_8$ precision of $\sim$2–3% overall and $\sim$3–5% per $\Delta z\approx0.2$ bin at $z\lesssim1$ — **[forecast by volume scaling, not a collaboration-published Fisher number; flagged as such]**. This is the precision D2 must be stated against (§8): a Q2 growth signature smaller than $\sim$2% in $f\sigma_8$ at $z\approx0.5$ will not be seen by DESI; a signature of 5% would be a $\sim2\sigma$ per-bin effect and a strong combined signal.

**Dominant systematics (FS/RSD).** Perturbation-theory modelling at $k_{\rm max}$ (EFT counterterms, bias expansion), fibre-assignment and imaging systematics propagating into the power spectrum, and covariance estimation. The FS programme's own validation papers are the authority; the modelling floor, not statistics, will set the final $f\sigma_8$ error.

### 2.3 Euclid spectroscopic survey

**Status.** Euclid (ESA) launched 1 July 2023. Q1 data release (March 2025): 63 deg², catalogues and first science (strong lenses, galaxy morphology) — **no cosmology**. DR1 ($\sim$1,900 deg² foundation data) was imminent at compilation with cosmology-grade products (shear maps, spectroscopic clustering) following; the collaboration's cosmology releases are scheduled progressively toward the wide survey's 14,000 deg² over the nominal 6-year mission. Euclid's 114-paper theory/forecast suite (Frusciante et al., Euclid Collaboration, *A&A* 2025/2026, arXiv:2512.09748 review) pre-registers the analysis framework.

**Design forecasts (collaboration's own, validated Fisher).** Euclid primary probes (weak lensing + photometric and spectroscopic galaxy clustering), flat $w_0w_a$CDM: dark-energy figure of merit **FoM $= 123$ (pessimistic) to $398$ (optimistic)** for WL+GC$_{\rm ph}$+GC$_{\rm sp}$; adding the WL×GC cross-correlation raises these substantially (review reports combined-probe FoMs up to $\sim1{,}257$ in its most complete combination — the exact configuration behind the largest number must be read in the review's tables before quoting). Spectroscopic clustering alone constrains the growth rate to $\sim$1–2% per bin at $0.9<z<1.8$ in the Red Book lineage forecasts. **[The per-bin spectroscopic $f\sigma_8$ design number is from the Euclid Red Book / Laureijs et al. (2011) lineage as carried in later forecast reviews; treat as design, not achieved.]**

**Dominant systematics.** Spectroscopic: redshift success rate and purity for H$\alpha$ emitters, slitless-spectroscopy contamination. Photometric/lensing: see §3.3. Euclid's unique leverage on Q1/Q2 is *redshift reach*: its spectroscopic sample lives at $0.9\lesssim z\lesssim1.8$, above DESI's galaxy sweet spot — exactly where a thawing trajectory's $w(z)$ and the tail of the Q2 bump ($z\approx0.48$ peak, declining by $z\sim1$) separate most cleanly from CPL mimics.

---

## 3. Probe (c): Weak lensing

### 3.1 Current best, survey by survey (as published)

| Survey | Result | Source |
|---|---|---|
| KiDS-Legacy (final) | $S_8 = 0.815\,^{+0.016}_{-0.021}$ (2-point); joint 2nd+3rd order: $S_8 = 0.806\,^{+0.025}_{-0.023}$, $\Omega_m = 0.297\,^{+0.056}_{-0.040}$ | Wright et al., *A&A* 703, A158 (2025), arXiv:2503.19441; KiDS-Legacy 3rd-order analysis (2026) |
| DES Y6 3×2pt | $S_8 = 0.789\pm0.012$, $\Omega_m = 0.333\,^{+0.023}_{-0.028}$; Y6 cosmic shear alone (NLA): $0.798\,^{+0.014}_{-0.015}$; DES-internal all-probe joint fit: $0.806\,^{+0.006}_{-0.007}$ | DES Collab., arXiv:2601.14559 (accepted *PRD*) and Y6 shear papers |
| HSC Y3 shear (power spectra) | $S_8 = 0.776\,^{+0.032}_{-0.033}$ (original); **recalibrated with DESI clustering redshifts: $S_8 = 0.805\pm0.018$** | Dalal et al., *PRD* 108, 123519 (2023), arXiv:2304.00701; Choppin de Janvry et al., arXiv:2511.18134 (2025/2026) |
| KiDS+DES+HSC combined shear | $S_8 = 0.813\,^{+0.009}_{-0.010}$ | Joint reanalysis reported 2026 **[secondary reporting of a combined analysis; verify against the joint paper before scoring use]** |

> **Supersession notes vs. the benchmark.** (1) The benchmark's DES Y6 number ($0.789\pm0.012$) stands as the 3×2pt headline, but the Y6 shear-alone and all-probe numbers now bracket it from above ($0.798$, $0.806$) — quoting $0.789$ alone as "the DES value" is no longer the full published picture. (2) HSC Y3's $0.776$ has been materially superseded *by a recalibration of the same data*: with DESI clustering-redshift calibration the central value moves to $0.805\pm0.018$, a $+0.9\sigma$-of-the-old-error shift driven entirely by photometric-redshift systematics. This is the cleanest published demonstration that photo-$z$ calibration — not statistics — is the weak-lensing systematic that moves $S_8$ at the level Q2 needs. Any D2 prediction stated to better than $\pm0.02$ in $S_8$ without a photo-$z$ systematics discussion is not yet a testable prediction.

**The $S_8$ "tension," stated honestly.** Planck primary CMB: $0.832\pm0.013$. Final Stage-III lensing: $0.79$–$0.82$ depending on survey and combination. The old $3\sigma$ lensing-vs-CMB tension has dissolved into a $\lesssim1$–$2\sigma$ spread whose *internal* scatter (DES Y6 3×2pt $0.789$ vs. KiDS-Legacy $0.815$) is now as informative as the CMB comparison. For Q2: the framework's project-model sibling computed $S_8 = 0.786$ (background-driven suppression, Planck-anchored at $z=3$; benchmark row 5) — inside the current spread. The Q2 *bump* (a non-monotonic, $z\approx0.5$-peaked deviation) is a **shape** signature, not an $S_8$ offset; single-number $S_8$ comparisons cannot test it. Tomographic $S_8(z)$ and $f\sigma_8(z)$ can.

### 3.2 Dominant systematics (all Stage-III/IV lensing)

Photometric-redshift calibration (mean redshift per tomographic bin; the HSC recalibration above is the cautionary tale), intrinsic alignments (NLA vs. TATT modelling moves DES Y6 shear by $\sim0.015$ in $S_8$), shear calibration (multiplicative bias), baryonic feedback suppression of the non-linear power spectrum (a 2026 LSST forecast study finds that marginalising over current baryon-feedback uncertainty *doubles* the LSST cosmic-shear $\sigma(S_8)$ and can erase the Y1→Y10 improvement unless feedback and photo-$z$ priors tighten — Heymans et al.-lineage forecast, arXiv 2026), and non-linear/bias modelling for 3×2pt.

### 3.3 Stage-IV design precision: Euclid and Rubin/LSST

**Design (collaboration science-case documents).** Euclid wide survey: 14,000 deg², $\sim1.5\times10^9$ galaxy shapes, space-based PSF; forecast $\sigma(S_8)\approx0.003$–$0.005$ and the §2.3 FoM range. Rubin LSST Y10: 18,000 deg², $\sim3\times10^9$ shapes; DESC forecast $\sigma(S_8)\approx0.003$ under design systematics assumptions. **Caveat carried from §3.2:** those $\sigma(S_8)$ values assume photo-$z$ and baryon-feedback control at levels not yet demonstrated; the 2026 LSST analysis-choice forecast shows the error can be $\sim2\times$ larger with present-day feedback uncertainty. The honest statement for project use: **Stage-IV lensing will deliver $\sigma(S_8)\approx0.003$ (design) to $\approx0.01$ (systematics-realistic), on a 2027–2034 cadence** (Euclid cosmology releases from $\sim$2027; Rubin Y1 cosmology $\sim$2027–2028, Y3/Y10 through the 2030s). Even the realistic end resolves a $\gtrsim3\%$ growth suppression at high significance — *if* D2 predicts one. If D2's bump integrates to a $\lesssim1\%$ $S_8$ effect, only the tomographic shape, not $S_8$, will carry the signal.

---

## 4. Probe (d): Supernovae — the systematics story behind Q1

### 4.1 The three samples as published

| Sample | $N$ | DESI DR2 combination $(w_0, w_a)$ | Preference over $\Lambda$CDM |
|---|---|---|---|
| Pantheon+ (Brout et al. 2022) | 1,701 light curves (1,550 unique SNe) | $(-0.838\pm0.055,\,-0.62\,^{+0.22}_{-0.19})$ | $2.8\sigma$ |
| Union3 (Rubin et al. 2023/2025) | 2,087 (UNITY Bayesian) | $(-0.667,\,-1.09)$ | $3.8\sigma$ |
| DES-SN5YR (DES Collab. 2024) | 1,829 (incl. low-$z$) | $(-0.752\pm0.057,\,-0.86\,^{+0.23}_{-0.20})$ | $4.2\sigma$ |

DESI+CMB *without* supernovae: $3.1\sigma$, $(-0.42\pm0.21,\,-1.75\pm0.58)$. The spread in the headline significance — $2.8$ to $4.2\sigma$ — is therefore **entirely a supernova-sample choice**. That is the single most important fact about the current $w_0$–$w_a$ preference, and it is why the benchmark flags the preference as disputed.

### 4.2 The dispute, both sides (2025–2026 developments)

**Side 1 — the preference is (partly) a systematics artefact.** Efstathiou (2025) compared the $\sim20\%$ of events common to Pantheon+ and DES-SN5YR and reported a $\sim0.04$ mag offset between their low- and high-redshift distance scales; subtracting such an offset reduces the evolving-DE preference. Separately, the DES Dovekie recalibration (Popovic et al. 2026) found a bug in the SNANA implementation of the Fitzpatrick (F99) reddening law (correcting it alone shifts DES-SN5YR $\Omega_m$ by $+1.0\sigma$) and a photometric recalibration shifting it by $-2.3\sigma$, net $-1.3\sigma$.

**Side 2 — the samples survive recalibration, and converge.** Vincenzi et al., *MNRAS* 541, 2585 (2025): the Efstathiou offset is mostly explained by legitimately different Malmquist-bias corrections (different selection functions and scatter models); re-running DES-SN5YR with Pantheon+ choices reduces the preference only from $3.9\sigma$ to $3.3\sigma$ (DESI DR1 combination), within the error budget; they do identify one underestimated term (host-property uncertainties, $+3\%$ on the error budget). Hoyt et al. (Union3.1), *ApJ* (2026), arXiv lineage / DOI 10.3847/1538-4357/aeb099: homogeneous host-mass remeasurement for $\sim2{,}000$ Union3 SNe (low-$z$ host masses had been overestimated in Union3, underestimated in Pantheon+) brings the two samples' low-$z$ distance moduli from $>0.03$ mag disagreement to $0.01$ mag agreement. Updated DESI DR2 combinations: **Union3.1: $(-0.719\pm0.084,\,-0.95\,^{+0.29}_{-0.26})$, $3.4\sigma$ (was $3.8\sigma$); Pantheon+ corrected: $(-0.813\pm0.055,\,-0.68)$, $3.2\sigma$ (was $2.8\sigma$); DES-SN Dovekie: $(-0.806\pm0.055,\,-0.73)$, $3.4\sigma$ (was $4.2\sigma$).**

**Net state at compilation.** The three recalibrated samples now cluster at $3.2$–$3.4\sigma$ with $(w_0,w_a)$ centrals within $\sim0.1$/$0.27$ of each other — *more* consistent than as originally published, at a slightly lower common significance. The preference for evolving dark energy is neither debunked nor a discovery; it is a $\sim3.3\sigma$ hint whose systematic floor is now measured to be $\sim0.03$ mag in cross-sample distance scale. **Consequence for Q1:** the framework trajectory (CPL-equivalent $\approx(-0.85,-0.21)$) sits $\sim1$–$2\sigma$ from the recalibrated centrals in $w_a$ (its thawing $w_a$ is too shallow) — the deficit pattern is the same one the project's $R$-driven $\chi^2$ gap shows, and supernovae alone will not resolve it; the resolution must come from BAO+CMB geometry (§2, §1) where the framework's deficit actually lives.

**Dominant systematics (standing).** Photometric calibration (zeropoints, the Dovekie lesson), dust/scatter modelling (SALT + intrinsic-scatter model choice), host-mass step and its redshift evolution, selection/Malmquist corrections, and low-$z$ sample peculiar velocities. The measured cross-sample floor ($\sim0.01$–$0.03$ mag) corresponds to $\Delta w_0\sim0.05$–$0.1$ — larger than the statistical error Rubin will achieve (§4.3), so **Rubin's SN cosmology will be systematics-limited unless calibration improves by the same factor as the statistics**.

### 4.3 Rubin SN projections

DESC forecast (Raghunathan et al. (LSST DESC), *ApJ* 1003, 246 (2026), arXiv:2603.09973): LSST Year-3 SN sample as simulated (5,784 SNe: 3,551 photometric + 2,233 spectroscopic, $\sim20\%$ at $z\geq1$) improves on DES-Y5 dark-energy constraints by a factor $2$–$2.5\times$; combined CMB + LSST-Y3 SN + DESI-DR3 BAO: $\sigma(w_0) = 0.028$, $\sigma(w_a) = 0.11$ in $w_0w_a$CDM (weakening 10–30% if $\sum m_\nu$ and curvature are freed), with a $2$–$3\sigma$ detection of $\sum m_\nu$ possible in the same combination. Rubin survey operations began in 2025–2026 (first images June 2025; LSST survey start 2026); a Y3-class SN cosmology result is a $\sim$2029–2030 product. At $\sigma(w_a)=0.11$, the separation between the framework's $w_a\approx-0.21$ and both $\Lambda$CDM ($0$) and the current central ($\approx-0.8$) is decisively resolved — *provided* the §4.2 calibration floor is beaten down, which is an instrument/programme requirement, not a statistical one.

---

## 5. Probe (e): Gravitational waves

### 5.1 What the framework does and does not predict here

The framework has $c_T = c$ **identically**. That quantity is already measured: GW170817/GRB 170817A (LIGO–Virgo, *ApJL* 848, L13 (2017)) bound $|c_{\rm GW}-c|/c \lesssim {\rm few}\times10^{-15}$ over $\sim40$ Mpc. The framework therefore *passes trivially and gains no credit* — $c_T=c$ is the GR value, inserted by construction. The GW-sector quantities that would actually test the framework are the ones $c_T=c$ does **not** fix:

1. **GW friction / modified propagation:** the ratio $\Xi(z) \equiv d_L^{\rm GW}(z)/d_L^{\rm EM}(z)$, equivalently the running Planck-mass function $\alpha_M(z)$. A scalar–vector dark sector that exchanges energy with matter (the Q2 $Q(a)$ coupling) generically sources $\alpha_M \neq 0$ *unless a cancellation is shown*. The framework has published no $\Xi(z)$ or $\alpha_M(z)$. **Until it does, GW propagation is an uncomputed prediction, not a passed test.**
2. **Extra polarisations:** a dynamical vector sector can carry vector/scalar GW polarisations. PTA and LVK polarisation searches (§5.3) bound these.
3. **The expansion history itself:** standard sirens measure $d_L(z)$ independently of the distance ladder and of BAO — a direct, systematics-orthogonal test of Q1's $w(z)$, and of the $H_0$ the framework's fits assume.
4. **A stochastic background** from the dark sector (phase transitions, condensate dynamics): no spectrum has been published by the framework; PTA data (§5.3) are the current constraint surface.

### 5.2 LVK: O4 state, GWTC-4.0, O5

**Current best.** GWTC-4.0 (LVK, 2025): O4a added 76 new events; the cosmology analysis uses 142 compact-binary sources. Dark-siren + galaxy-catalogue (GLADE+) + mass-feature methods give $H_0$ at the $\sim15\%$ level (catalogue-wide; GW170817 bright siren remains the single best event). Modified propagation: $\Xi_0 = 1.2\,^{+0.8}_{-0.4}$ (GWTC-4.0, $\Xi_0$–$n$ parametrisation with $n$ fixed in the headline analysis) — consistent with GR ($\Xi_0=1$), with an error ($\sim\pm0.5$) far larger than any plausible dark-sector friction signal that is also consistent with Q2's percent-level growth effects. O4 completed in 2025 with $>200$ public candidate events total. **O5** (A+/design-sensitivity era) is planned for the late 2020s–early 2030s after the post-O4 upgrade period; published O5-era forecasts give $\sigma(H_0)\sim$ few % (dark+bright sirens combined) and $\sigma(\Xi_0)\sim0.1$ class. **[O5 dates and sensitivities are programme-plan values; LVK run schedules have slipped historically — treat as plan, not commitment.]**

**Dominant systematics.** Detector calibration (strain amplitude → $d_L$), galaxy-catalogue incompleteness for dark sirens, the BBH mass-distribution model (spectral-siren method's $H_0$ is degenerate with assumed mass features), and selection effects.

### 5.3 Pulsar timing arrays

NANOGrav 15-year (Agazie et al., *ApJL* 951, L8 (2023), arXiv:2306.16213): evidence for a Hellings–Downs-correlated stochastic background, characteristic strain $A = 2.4\,^{+0.7}_{-0.6}\times10^{-15}$ at $f = 1\,{\rm yr}^{-1}$ (for the $f^{-2/3}$ supermassive-black-hole-binary spectrum), Bayes factor $>10^{14}$ vs. uncorrelated noise, $\sim3$–$4\sigma$ by frequentist statistics. EPTA DR2 (Antoniadis et al., *A&A* 678 (2023)): consistent amplitude $(2.5\pm0.7)\times10^{-15}$, with significance depending on dataset subset (Bayes factor 4 for the full 24.7-yr set, 60 for the modern 10.3-yr subset). PPTA and CPTA reported consistent evidence in June 2023. **Both sides:** the signal is *evidence for*, not a confirmed detection of, a GW background (no collaboration claimed $5\sigma$); its spectrum is consistent with SMBH binaries but requires population parameters at the favourable edge of expectations, and cosmological sources (including dark-sector phase transitions) are not excluded. Non-tensorial searches (Chen et al. and NANOGrav-collaboration analyses of the 15-yr set) find scalar-transverse correlations fit comparably to tensor-transverse in some analyses (Bayes factor $\sim2.5$ between them) while vector/scalar *longitudinal* modes are disfavoured — i.e. **PTA polarisation discrimination is not yet strong enough to test a vector sector's extra modes**; the combined IPTA DR3 (in preparation) is the next step. For the framework: a published stochastic-background spectrum or polarisation content would be testable here within $\sim$5 years; at present there is nothing to test (gap, §9).

### 5.4 Third generation: Einstein Telescope and Cosmic Explorer

**Design (collaboration science-case documents).** ET (10 km triangular underground interferometer, Europe) and CE (40 km + 20 km L-shaped, US): $10^4$–$10^5$ compact-binary detections per year, BBH to $z>2$ (ET design studies quote detections to $z\sim10+$ for high-mass systems), BNS to $z\sim2$–$3$. Cosmology design forecasts: $\sigma(H_0)\lesssim1\%$ (bright+dark sirens), $\Xi_0$ measured to $\sim10^{-2}$ (i.e. $\sim1\%$ GW-friction precision — two orders of magnitude beyond GWTC-4.0), and $w_0$ constraints at the $\sigma(w_0)\sim0.1$–$0.3$ level from sirens alone in published forecast studies (lensed-siren cosmography forecasts give comparable or better in optimistic configurations). **Status/realism:** neither facility is funded for construction. ET is on the ESFRI roadmap with site selection (Sardinia / Meuse-Rhine) in progress and a 2035+ construction horizon in programme documents; CE is in NSF-supported design study. Operations in the **late 2030s–2040s** is the realistic reading. These are the instruments that would test an $\alpha_M(z)$ at the level a Q2-coupled dark sector plausibly produces — and they are the furthest away of any probe in this study.

### 5.5 LISA

**Status.** Adopted by ESA on 25 January 2024 (construction authorised); three spacecraft, 2.5 million km arms, $0.1$ mHz–$1$ Hz; **launch planned 2035** on Ariane 6 (ESA/NASA adoption announcements, Jan 2024); nominal science operations 4.5 years (Red Book). **Science case relevant here (LISA Red Book, arXiv:2402.07571 lineage):** massive-black-hole-binary standard sirens to $z\sim10$; bright sirens (with EM counterparts) forecast to give $H_0$ to $\sim1$–$2\%$ and $\Xi(z)$ constraints reaching $\sim$1–few % at $z\sim1$–$5$ in the collaboration's science-requirements analyses — redshift leverage no ground detector matches, and the regime where a thawing scalar's friction, if any, accumulates. EMRIs test the gravity sector (multipole structure, polarisations) rather than the dark sector directly. **Dominant systematics:** counterpart identification and redshift completeness for bright sirens; weak-lensing magnification scatter on $d_L$ ($\sim$ few % per source at high $z$, beaten down statistically); waveform systematics for MBHB parameter estimation.

**Project use of the whole GW sector.** GWs will not bite this framework first. Their role is (i) an independent $d_L(z)$ verdict on Q1 in the 2030s (LISA) and 2040s (ET/CE) if the BAO/SN verdict remains systematics-contested, and (ii) the *only* planned test of GW friction $\Xi(z)$/$\alpha_M(z)$ — a quantity the framework must compute before LISA flies, or forfeit the sector.

---

## 6. Probe (f): Colliders — HL-LHC methodology and FCC-hh

### 6.1 How HL-LHC $\sigma\times{\rm BR}$ reach is actually projected (methodology)

Published HL-LHC projections (HL/HE-LHC Yellow Report, CERN-2019-007, arXiv:1812.07831, and the ATLAS/CMS TDR-era projection notes) use three methods, in decreasing order of reliability: (1) **full re-analysis projections** — Run-2 analyses re-run on simulated HL-LHC data (few channels); (2) **parametric scaling** — Run-2 expected limits rescaled to 3 ab$^{-1}$ and 14 TeV with upgraded-detector performance parametrisations, systematics either held fixed ("YR systematics" scenario) or scaled as $1/\sqrt{L}$ ("stat-only / improved" scenarios); (3) **theory-calculation projections** for benchmark models (e.g. Heavy Vector Triplet) with assumed acceptance. The benchmark's §4 numbers for Q4 come from method (2) applied transparently to the published Run-2 VBF limit curve (ATLAS, *EPJC* 80, 1165 (2020), arXiv:2004.14636: $\sigma\times{\rm BR}$ limits $0.35$ fb ($W'\to WZ$) / $0.25$ fb ($Z'\to WW$) at 4 TeV, pb-scale at 300 GeV; log–log interpolation to 1.8 TeV gives $\approx3.5$–$4.4$ fb $\pm\sim50\%$): background-free scaling ($\propto1/L$) → $\sim0.2$ fb; background-limited ($\propto1/\sqrt{L}$) → $\sim0.9$ fb at 3 ab$^{-1}$. **The framework's effective $\sigma\times{\rm BR}\lesssim0.02$ fb** (0.041 fb total split by its 2:1:1 pattern, before acceptance) **is a factor $\sim$10–45 below that reach.** Yellow Report HVT reaches ($\approx4.9$ TeV exclusion) are Drell–Yan-dominated benchmarks with cross-sections orders of magnitude larger and are irrelevant to a 0.041 fb VBF point — citing them for or against Q4 is an error this project has flagged before.

**Status/timeline.** HL-LHC: Long Shutdown 3 in the late 2020s, high-luminosity running from $\sim$2030 to $\sim$2041, 3 ab$^{-1}$ total per experiment (programme plan). Run 3 (13.6 TeV) is the current dataset; no Run-3 VBF resonance analysis yet improves on the Run-2 curve at 1.8 TeV by more than the luminosity ratio implies.

### 6.2 FCC-hh

**Design (FCC CDR, CERN-ACC-2018-0058 / *EPJC* 79, 474 (2019) and updates).** $pp$ at $\sqrt{s} = 100$ TeV (CDR baseline; current feasibility-study scenarios span 84–102 TeV for 14–17 T dipoles, with 100 TeV retained as the reference in most physics studies), 90.7 km ring, 20–30 ab$^{-1}$ over $\sim$25 years in the integrated programme (FCC-ee first, FCC-hh second; FCC-hh operations $\sim$2070 in the current integrated-programme timeline presented at FCC Week 2025). Direct discovery reach $\sim$40 TeV for strongly produced states; Higgs self-coupling to $\sim$3–5%.

**Q4 at FCC-hh — the numbers, with their limits stated.** At $\sigma_{\rm VBF} = 0.041$ fb *held fixed*, 20–30 ab$^{-1}$ produces $820$–$1{,}230$ events before branching ratios, acceptance, and cuts (benchmark §4). Two corrections, in opposite directions, are **not computed** and are flagged as gaps: (i) VBF parton luminosities grow substantially from 14→100 TeV, so the true $\sigma_{\rm VBF}(100\,{\rm TeV})$ for a 1.82 TeV state is expected to be *larger* — plausibly by an order of magnitude or more for weak-boson fusion topologies, but no calculation for this state exists; (ii) after the 2:1:1 branching split, detector acceptance at $\sim$1000 pileup, and analysis cuts, the *usable* event count falls by a factor of several. The CDR-era projection literature contains no analysis of a hadrophobic scalar at 1.8 TeV with fb-scale VBF cross-sections; **[no published FCC-hh $\sigma\times{\rm BR}$ reach curve at 1.8 TeV for VBF production was located in this pass — UNVERIFIED as a documented number]**. The defensible statement remains the benchmark's: **Q4 is an FCC-hh-era prediction. The LHC (including HL-LHC) cannot confirm or kill it at the published cross-section; FCC-hh produces $\mathcal{O}(10^3)$ raw events and is the first facility that plausibly can — subject to a cross-section calculation that does not yet exist.**

**Interim colliders.** A 10 TeV-class muon collider (IMCC design studies) would also reach fb-scale VBF cross-sections at 1.8 TeV via vector-boson fusion (its native production mode); it is at design-study stage with no approved timeline. HE-LHC (27 TeV) was not carried forward in the current European strategy process. Neither changes Q4's status this decade.

---

## 7. Probe (g): Proton decay and neutrinos

### 7.1 Super-Kamiokande current limits, by channel (as published)

Super-Kamiokande Collaboration, *PRD* 102, 112011 (2020), arXiv:2010.16098 (450 kton·yr, enlarged fiducial volume), and the PDG 2024 compilation (Navas et al., *PRD* 110, 030001 (2024)) for the remaining channels. All 90% CL lower limits on $\tau/B$:

| Channel | Limit (yr) | Note |
|---|---|---|
| $p\to e^+\pi^0$ | $>2.4\times10^{34}$ | 2020 result; zero candidates; the binding limit for Q5 |
| $p\to\mu^+\pi^0$ | $>1.6\times10^{34}$ | Same paper |
| $p\to\bar\nu K^+$ | $>5.9\times10^{33}$ (PDG-quoted $\approx0.59\times10^{34}$) | SUSY-GUT-favoured channel; kaon below Cherenkov threshold, tagged via decay chain |
| $p\to e^+ K^0$ | $>1.0\times10^{33}$ | PDG compilation |
| $p\to \eta e^+$ | $>1.4\times10^{34}$ | Super-K 2024 update (arXiv lineage) |
| $p\to\eta\mu^+$ | $>7.3\times10^{33}$ | Super-K 2024 update |

**Dominant systematics.** Atmospheric-neutrino backgrounds ($\sim0.3$–$0.7$ events per channel per 450 kton·yr for the $\pi^0$ modes), nuclear effects in oxygen (Fermi motion, pion absorption/final-state interactions — these set the efficiency, $\sim40\%$ for $e^+\pi^0$), and detector calibration. The $e^+\pi^0$ channel is nearly background-free, which is why its limit scales almost linearly with exposure.

**For Q5, plainly:** the framework does not need $\tau_p$ to be *near* the limit; it needs its mediating scale to be *consistent* with it. At $M_0 = 7.878\times10^{13}$ GeV with unsuppressed dimension-6 operators, the estimate ($\sim2\times10^{27}$ yr, benchmark row 10) is seven orders of magnitude below the $e^+\pi^0$ limit. No improvement in experimental sensitivity is needed to press this point — **current data already exclude the unsuppressed version; only a named selection rule (a symmetry forbidding the operators) can rescue it, and producing that rule is a theory task, not an observational one.** Future limits (§7.2) matter for frameworks whose scale sits at $10^{15}$–$10^{16}$ GeV; for this framework they only deepen an already-failed constraint *unless* the selection rule is supplied, in which case the predicted channel pattern becomes the testable output.

### 7.2 Hyper-Kamiokande projected reach

Hyper-Kamiokande (HK) Proto-Collaboration, arXiv:1805.04163 (design report): 187 kton fiducial (260 kton total) water Cherenkov, construction started 2020, **operations from 2028** (the design-report era date of 2027 has slipped by $\sim$1 year in current project statements — treat 2028 as the working date). Design sensitivities (3$\sigma$ discovery / 90% CL limit lineage from the design report and NNN-workshop updates): $p\to e^+\pi^0$: discovery sensitivity $\sim1\times10^{35}$ yr and limit $\sim2\times10^{35}$ yr class at 20 years; $\sim7.7\times10^{34}$ yr limit at 10 years in the commonly quoted projection table; $p\to\bar\nu K^+$: $\sim3\times10^{34}$ yr (3$\sigma$, 20 yr) — roughly an order of magnitude beyond Super-K in the $\pi^0$ channel. HK also determines the neutrino mass ordering to $>3.8\sigma$ (atmospheric+beam, 10 yr) and $\delta_{CP}$ to $7^\circ$–$20^\circ$.

### 7.3 DUNE and JUNO

**DUNE** (Fermilab LBNF): 40 kton liquid-argon TPC (far detector modules commissioning late 2020s; beam programme early 2030s in current schedules). Proton decay: LAr imaging identifies the kaon track in $p\to\bar\nu K^+$ directly — design sensitivity $\sim1.3\times10^{34}$ yr (90% CL, 400 kton·yr exposure, Abi et al. (DUNE), arXiv:2002.03005 lineage) — complementary to HK's water-Cherenkov strength in $\pi^0$ modes. Oscillation programme: mass ordering at $>5\sigma$ within the first years of beam running (for most parameter values), $\delta_{CP}$ precision $\sim5^\circ$–$15^\circ$ at full exposure.

**JUNO** (Jiangmen, China): 20 kton liquid scintillator, **began data-taking in 2025** (first results on reactor oscillation parameters, 2025). Mass ordering via reactor $\bar\nu_e$ interference: design $3$–$4\sigma$ in $\sim$6 years, systematics-dominated by energy-scale non-linearity and reactor-flux modelling. Proton decay $p\to\bar\nu K^+$ sensitivity $\sim10^{34}$ yr class (design, via kaon scintillation timing). JUNO also measures $\sin^2\theta_{12}$, $\Delta m^2_{21}$, $|\Delta m^2_{32}|$ to sub-percent precision, tightening the oscillation inputs from which $\sum m_\nu$ floors are derived (NH floor $\approx0.059$ eV, IH floor $\approx0.10$ eV).

### 7.4 The $\sum m_\nu$ lesson — carried explicitly

Cosmological neutrino-mass bounds are **model-dependent**, and quoting them across model classes is an error this project has flagged in the framework's own papers (benchmark row 8). The published pair that must always travel together: Elbers et al. (DESI), *PRD* 112, 083513 (2025), arXiv:2503.14744 — $\sum m_\nu < 0.0642$ eV (95% CL) in $\Lambda$CDM, but $< 0.163$ eV (95% CL) in $w_0w_a$CDM, from the *same data*. ACT DR6's $<0.082$ eV is likewise a $\Lambda$CDM-class number. The mechanism is understood: dynamical dark energy changes the late-time expansion and lensing amplitude, reopening the neutrino-mass degeneracy. **Project rule (reaffirmed):** for Q1's thawing model class, the applicable bound is the $w_0w_a$CDM-class one ($\sim0.16$ eV), which excludes nothing the oscillation floors require; conversely, if future data (DESI final + Euclid + CMB lensing) push the $w_0w_a$CDM-class bound below $\sim0.10$ eV, the *inverted* ordering would be excluded within that model class — a genuine framework-relevant verdict JUNO/DUNE will cross-check from the oscillation side. LSST-Y3 SN + DESI-DR3 + CMB forecasts (§4.3) even suggest a $2$–$3\sigma$ *detection* of $\sum m_\nu$ in combination — in $\Lambda$CDM-class analyses; the same model-dependence caveat applies to any such headline.

---

## 8. What the benchmark got superseded — consolidated list

For the library's integrity, every point where newer primary data have moved past `nasa-cern-benchmark.md`:

1. **CMB-S4 is cancelled** (DOE/NSF, 9 July 2025). The benchmark did not rely on CMB-S4, but any project text treating it as upcoming is now wrong. (§1.4)
2. **LiteBIRD launch: JFY2036**, not ~2032 (JAXA/ISAS, Oct 2024 update; reformation cleared Sept 2025). (§1.4)
3. **Supernova recalibrations (2026):** DESI-combined preferences moved from $(2.8\sigma, 3.8\sigma, 4.2\sigma)$ to $(3.2\sigma, 3.4\sigma, 3.4\sigma)$ for (Pantheon+, Union3.1, DES-Dovekie); centrals converged. The benchmark's "sample-dependence" flag stands, but the spread is now smaller and quantified. (§4.2)
4. **HSC Y3 $S_8$:** $0.776$ → $0.805\pm0.018$ under DESI clustering-redshift recalibration of the same data. (§3.1)
5. **DES Y6:** the $0.789\pm0.012$ 3×2pt headline now sits alongside Y6 shear-alone $0.798$ and an all-probe DES joint fit $0.806\,^{+0.006}_{-0.007}$. (§3.1)
6. **ACT DR6 lensing headline** is now $S_8^{\rm CMBL} = 0.813\pm0.018$ (ACT+Planck NPIPE lensing), a different parameter combination than the benchmark's $S_8$ values. (§1.2)
7. **DESI survey complete** (April 2026, $>47$M objects); final results expected 2027. DR2 full-shape still unpublished at compilation. (§2.2)
8. **KiDS-Legacy extended:** joint 2nd+3rd-order analysis gives $S_8 = 0.806\,^{+0.025}_{-0.023}$ with doubled $\Omega_m$–$S_8$ FoM. (§3.1)
9. **GWTC-4.0** supersedes GWTC-3 cosmology: $\Xi_0 = 1.2\,^{+0.8}_{-0.4}$, $H_0$ at $\sim15\%$ from 142 sources. (§5.2)
10. **Hyper-K start:** 2028 working date (design-report era: 2027). (§7.2)

Nothing in the benchmark's *scoring* (§3 table, §4 resonance verdict, §5 standard) is overturned by these updates; items 3–5 narrow the growth/expansion error bars the framework is scored against, and items 1–2 push two decision dates later.

---

## 9. Project use — which upcoming measurement decides which framework quantity

| Framework quantity | Deciding measurement(s) | Published precision it will be judged at | Date (as published / programme plan) |
|---|---|---|---|
| **Q1 expansion $w(z)$** | DESI final-survey BAO+FS (47M objects) | BAO distances $\lesssim0.5\%$/bin class; CPL errors shrink $\sim1.5$–$2\times$ vs DR2 **[scaling estimate]** | Results expected **2027** |
| Q1 | Euclid DR1→wide BAO+clustering + WL | Design FoM 123–398 (Euclid alone, validated Fisher) | Cosmology releases from **~2027**, wide survey through **early 2030s** |
| Q1 | Rubin LSST Y3 SN + DESI DR3 BAO + CMB | $\sigma(w_0)=0.028$, $\sigma(w_a)=0.11$ (DESC forecast) — *if* the $\sim0.01$–$0.03$ mag calibration floor is beaten | **~2029–2030** |
| Q1 (geometry, the $R$ deficit) | Full CMB likelihood on Planck+ACT+SO (project-side run; benchmark gap #1) | $R$ to $\pm0.0046$ (already published) — the deficit is decidable **now**, with existing data, by running the likelihood the project has not yet run | **No new data needed** |
| **Q2 growth bump** | **D2 (project run) must first produce $f\sigma_8(z)$ and $S_8(z)$ predictions.** Judged against: DESI DR1 FS (achieved: 4.7% RSD combined; $\sigma_8 = 0.841\pm0.034$ FS-only) | 4.7% now; $\sim$2–3% combined / 3–5% per bin forecast for DESI final **[volume-scaling forecast]** | DR1 published 2025; DESI final **2027** |
| Q2 | Euclid spectroscopic $f\sigma_8$ at $0.9<z<1.8$ + Stage-IV lensing tomography | Design $\sim$1–2% per bin (spec.); $\sigma(S_8)\approx0.003$ design / $\approx0.01$ systematics-realistic | **2027–2034** |
| Q2 (decision threshold) | — | A bump signature $<2\%$ in $f\sigma_8(z\approx0.5)$ is **invisible** to DESI final; $3$–$5\%$ is detectable per-bin at $\sim1$–$2\sigma$ and strongly in combination; an integrated $S_8$ shift $\gtrsim0.01$ is resolvable by Stage-IV lensing only tomographically (the bump is a shape, not an offset) | — |
| **Q3 birefringence $\beta$** | SO + SPT-3G-full + ACT-successor angle-calibrated analyses | $\sigma(\beta)\sim0.05^\circ$–$0.08^\circ$ class (incremental; cannot cleanly resolve the $0.054^\circ$-wide interval) | **Late 2020s** |
| Q3 | **LiteBIRD** | $\sigma(\beta)\approx0.017^\circ$–$0.025^\circ$ (forecast literature); reionisation–recombination difference to $\sim0.05^\circ$ | Launch **JFY2036**; results **late 2030s** |
| Q3 tomography $\beta(z\approx0.5)$ | **No committed instrument** (see §1.3) | No published design sensitivity | **Undated — gap** |
| **Q4 resonance** | HL-LHC (3 ab$^{-1}$) | $\sigma\times{\rm BR}$ reach $\sim0.2$–$0.9$ fb at 1.8 TeV vs framework $\lesssim0.02$ fb effective — **cannot decide** | Running **~2030–2041** |
| Q4 | FCC-hh (20–30 ab$^{-1}$, 100 TeV) | 820–1,230 raw events at fixed $\sigma$ (luminosity scaling only); no published VBF reach curve at this point | Operations **~2070** (integrated programme) |
| **Q5 proton decay** | Super-K (existing) | $>2.4\times10^{34}$ yr ($e^+\pi^0$) — **already excludes the unsuppressed-$M_0$ version**; the missing input is a theory-side selection rule, not data | **Now** |
| Q5 | Hyper-K | $\sim10^{35}$ yr class ($e^+\pi^0$, 20-yr design) | Operations from **2028** |
| Q5 / $\sum m_\nu$ context | JUNO (running), DUNE, HK ordering programmes | Ordering at $3$–$5\sigma$; cosmological bound applicable to this model class: $0.163$ eV ($w_0w_a$CDM), **not** $0.064$ eV | **2025–2035** |
| GW sector ($\Xi(z)$, $\alpha_M$) | LVK O5; LISA; ET/CE | $\sigma(\Xi_0)\sim0.1$ (O5 plan); $\sim$1–few % (LISA, $z\sim1$–$5$); $\sim10^{-2}$ (ET design) — **framework must publish $\Xi(z)$ first** | O5 late 2020s–early 2030s; LISA launch **2035**; ET/CE **2040s** |

**The three measurements that will bite hardest, in order of (severity × earliness):**

1. **DESI final-survey BAO + full-shape (2027), read together with a full Planck likelihood run on existing data.** Q1's deficit already lives in $R$; DESI-final geometry plus the never-run full CMB likelihood decide whether the thawing trajectory survives at all — with data that either exist now or arrive within a year. If D2 is not run before DESI-final lands, Q2 will be judged by default against FS $f\sigma_8$ at 2–3% with no framework prediction on record.
2. **Stage-IV growth tomography (Euclid + Rubin, 2027–2032) against D2.** The Q2 bump peaks at $z\approx0.48$ — the centre of the lensing/RSD tomographic range. At design-to-realistic precision ($\sigma(S_8)\sim0.003$–$0.01$, $f\sigma_8$ 1–3%/bin), any bump $\gtrsim2$–$3\%$ is seen and any bump $\lesssim1\%$ is excluded as observationally irrelevant. Either way, Q2 stops being an uncomputed quantity.
3. **LiteBIRD $\beta$ (late 2030s) — with the recalibrated-SN verdict on $w_a$ (~2030) as its near-term proxy.** Q3 is the framework's only *clean, single-number, high-significance* prospective test: $\sigma(\beta)\approx0.02^\circ$ against a $[0.211^\circ, 0.265^\circ]$ interval and a null at $>10\sigma$ distance. Its cost is time: the CMB-S4 cancellation and LiteBIRD's slip to JFY2036 make it the last of the three to land, and until then the $\beta\approx0.30^\circ\pm0.11^\circ$ hint sits $\sim1\sigma$ *above* the framework's interval — a position that incremental SO/SPT analyses in the late 2020s will either consolidate against the framework or relax toward it.

*Not in the top three, by design:* Q4 (no instrument can bite before FCC-hh, ~2070) and Q5 (already bitten — current Super-K limits exclude the unsuppressed version; what is missing is theory, not data).

---

## 10. Frontier gaps

1. **No published $\Xi(z)$ / $\alpha_M(z)$ for the framework.** The GW sector's only framework-specific observable is uncomputed. $c_T=c$ is not a substitute. (§5.1)
2. **No instrument has committed to $\beta(z\approx0.5)$.** The framework's tomographic discriminator has no published design sensitivity from any collaboration; the LiteBIRD reionisation/recombination difference probes different redshifts. A tracer-cross-correlation forecast (rotation field × Euclid/DESI galaxies at $z\approx0.5$) does not exist in the literature located. (§1.3)
3. **No anisotropic-birefringence prediction.** SPT-3G now bounds $A_{\rm CB}<0.027$ (95% CL); the framework publishes only the isotropic angle, so its field-fluctuation spectrum is untested by construction. (§1.3)
4. **No FCC-hh VBF reach curve at 1.8 TeV / fb-scale cross-sections** exists in the CDR or ESPP-update literature located, and **no $\sigma_{\rm VBF}(100\,{\rm TeV})$ calculation** exists for the framework's state. Q4's testability at FCC-hh is an event-count argument, not an analysis. (§6.2)
5. **D2 has no predecessor:** the Q2 bump's $f\sigma_8(z)$, $S_8(z)$, CMB-lensing, and ISW signatures are all uncomputed. Every growth number in §9 is a *target precision*, not a comparison. Until D2 runs, the framework's growth sector is unfalsifiable — which, under the benchmark's §5 standard, scores the same as silent.
6. **Full CMB likelihood still unrun** (benchmark gap #1, carried): Q1's $R$ deficit is stated at distance-prior level. Planck+ACT likelihoods exist now; this is a project-side compute gap, not a data gap.
7. **DESI DR2 full-shape unpublished** at compilation: the most current RSD dataset cannot yet be cited. Any growth scoring done before its appearance must use DR1 FS and say so.
8. **Stage-IV lensing design precisions assume systematics control not yet demonstrated** (photo-$z$, baryon feedback). The 2026 LSST forecast showing $\sigma(S_8)$ doubling under current feedback uncertainty is the standing warning; project scoring should use the systematics-realistic column of §9, not the design column, until Euclid DR1 demonstrates otherwise.
9. **PTA polarisation discrimination is too weak** to test a vector sector's extra modes, and the framework publishes no stochastic-background spectrum for PTAs to test. Both sides of this probe are currently empty. (§5.3)
10. **$\sum m_\nu$ headlines will keep arriving in $\Lambda$CDM.** Each must be re-derived or re-quoted in the $w_0w_a$CDM class before use against this framework (the $0.064$ vs $0.163$ eV lesson). No collaboration routinely publishes the dynamical-DE-class bound as its headline; the project must keep computing the applicable one itself.

---

## Sources (primary, as cited in text)

Planck Collab., A&A 641, A6 (2020), arXiv:1807.06209 · Planck lensing, A&A 641, A8 (2020), arXiv:1807.06210 · Louis et al. (ACT), JCAP 11 (2025) 062, arXiv:2503.14452 · Calabrese et al. (ACT DR6 extended), JCAP 11 (2025) 063, arXiv:2503.14454 · Madhavacheril et al., ApJ 962, 113 (2024) · Minami & Komatsu, PRL 125, 221301 (2020), arXiv:2011.11254 · Sherwin & Namikawa, MNRAS 520, 3298 (2023) · Coerver et al. (SPT-3G), arXiv:2611.18876 (2026) · Balkenhol et al., Open J. Astrophys. 8 (2025), arXiv:2510.07928 · Pogosian et al., PRD 100, 023507 (2019) (birefringence forecasts) · LiteBIRD Collab., PTEP 2023, arXiv:2406.02724; JAXA/ISAS LiteBIRD mission page (Oct 2024 update) · DOE/NSF joint statement on CMB-S4, 9 July 2025 · DESI Collab., arXiv:2503.14738 (2025) (DR2 BAO) · Adame et al. (DESI), JCAP 09 (2025) 008, arXiv:2411.12021; JCAP 07 (2025) 028 (DR1 full-shape) · Elbers et al., PRD 112, 083513 (2025), arXiv:2503.14744 · Euclid Collab. (Frusciante et al.), A&A (2025/2026), arXiv:2512.09748 · Wright et al. (KiDS), A&A 703, A158 (2025), arXiv:2503.19441 · DES Collab., arXiv:2601.14559 (Y6) · Dalal et al. (HSC), PRD 108, 123519 (2023), arXiv:2304.00701 · Choppin de Janvry et al., arXiv:2511.18134 (2025) · Brout et al. (Pantheon+), ApJ 938, 110 (2022) · Rubin et al. (Union3), ApJ 2023/2025 · DES Collab. (DES-SN5YR), ApJL 973, L14 (2024) · Vincenzi et al., MNRAS 541, 2585 (2025) · Efstathiou, MNRAS (2025) (SN comparison) · Popovic et al. (Dovekie), 2026 · Hoyt et al. (Union3.1), ApJ (2026), DOI 10.3847/1538-4357/aeb099 · Raghunathan et al. (LSST DESC), ApJ 1003, 246 (2026), arXiv:2603.09973 · LIGO–Virgo, ApJL 848, L13 (2017) (GW170817 speed) · LVK GWTC-4.0 cosmology release and LIGO science summary (2025) · Agazie et al. (NANOGrav), ApJL 951, L8 (2023), arXiv:2306.16213 · Antoniadis et al. (EPTA), A&A 678, A48/A49 (2023) · LISA adoption announcements, ESA/NASA, 25 Jan 2024; LISA Red Book, arXiv:2402.07571 · ET/CE design and forecast literature as cited in §5.4 (programme documents; no construction funding) · ATLAS, EPJC 80, 1165 (2020), arXiv:2004.14636 · HL/HE-LHC Yellow Report, CERN-2019-007, arXiv:1812.07831 · FCC CDR, CERN-ACC-2018-0058, EPJC 79, 474 (2019); FCC Week 2025 FCC-hh review (integrated-programme timeline) · Super-K Collab., PRD 102, 112011 (2020), arXiv:2010.16098 · PDG, Navas et al., PRD 110, 030001 (2024) · Hyper-K Proto-Collab., arXiv:1805.04163 · DUNE Collab., arXiv:2002.03005 · JUNO Collab. design and first-results releases (2025).

*Compiled for the Tim Reynolds UDO-EFT project library. Internal project values (Q1–Q5) are from the project context supplied for this study and the baseline benchmark; all external measurements are as published by the collaborations named. Items flagged [UNVERIFIED] or [forecast] must not be quoted as published results.*
