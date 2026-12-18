# Academy 04 — Statistical Method at Depth: Model Comparison, Look-Elsewhere, Blinding, Tension Metrics, and the Birefringence Worked Example

*Cluster 4 of the UDO-EFT project library. Companion to PhD-2 Study 07 (birefringence & parity) and PhD-2 Study 08 (computational cosmology), which this file extends rather than repeats: Study 07 established the empirical status of the β hint and Study 08 the computational stack; this file supplies the statistical theory that decides how much weight either can bear.*

*Standing project rules assumed throughout: validated data is the judge; predictions are registered in advance and scored when data arrives; every empirical claim is tagged PREDICTION / FIT / INPUT / NO STATEMENT; evidence comparisons fix priors across models and report prior sensitivity; "can't verify" is a terminal verdict, never upgraded without evidence.*

---

## 0. Why this file exists

The project's live questions are not, at bottom, physics questions yet. They are statistical questions:

1. A registered birefringence band, β ∈ [0.211°, 0.265°], sits inside the 1σ interval of a joint measurement quoted at 4.8σ nominal — but the measurement's own author writes that "unresolved systematics in the data must be understood before we can draw strong cosmological conclusions" (Eskilt 2026). How is the band to be scored, and when?
2. Algorithm v2 scored models on 28 compressed points: DESI-CPL χ² = 29.8, framework-lineage 34.7–35.3, ΛCDM 57.0, all at k = 3. What, if anything, does a χ² gap of that size on compressed statistics license one to say?
3. The DESI w₀–wₐ preference moves from 2.8σ to 4.2σ depending only on which supernova catalogue is attached (DESI DR2). Is that a discovery trajectory or a sample-dependence warning?
4. The planned "D2" Bayesian-evidence run must quote Δln Z with error bars and prior sensitivity. What does a defensible Δln Z actually require?

Each section below takes one methodological pillar, states the primary literature, marks where the literature itself disagrees, and ends by fixing the project's rule.

---

## 1. Model-comparison theory

### 1.1 The likelihood-ratio test and Wilks' theorem — and where it breaks

For nested models (the simpler model is a special case of the complex one, obtained by fixing parameters at interior values), Wilks' theorem (1938) says that under the null, −2Δln L is asymptotically χ²-distributed with degrees of freedom equal to the number of fixed parameters. This is the machinery behind DESI's headline significances: the w₀wₐCDM preference is a Δχ² (equivalently −2Δln L at the maxima) converted to a σ via the χ²₂ distribution, because ΛCDM is nested in CPL at (w₀, wₐ) = (−1, 0).

Three failure modes matter for cosmology, all documented:

- **Boundary parameters.** Wilks requires the null value to be interior. Protassov et al. (2002, ApJ 571, 545) showed the canonical astrophysical failure: testing for a line on a continuum, where the line amplitude's null (zero) is on the boundary and the line position is undefined under the null, the naive χ² calibration can be wrong by orders of magnitude. The cosmological analogues are everywhere: neutrino mass Σm_ν ≥ 0 with null at the boundary of the physical region (and the oscillation floor complicating "zero"), early-dark-energy fraction f_EDE ≥ 0, tensor-to-scalar ratio r ≥ 0, and any UDO-EFT coupling whose null is "coupling = 0" with the field's other parameters unidentified under the null. For such parameters a Δχ² → σ conversion quoted without simulation calibration is not a result; it is a guess.
- **Non-nested comparisons.** Wilks says nothing at all about non-nested models. UDO-EFT vs CPL is non-nested: neither is a parameter restriction of the other. A raw χ² difference between them (e.g., 34.7 vs 29.8 on the project's compressed set) is a *fit* comparison, not a significance. Turning it into a probability requires either a Vuong-type test (rarely used in cosmology), parametric bootstrap under each model, or Bayesian evidence. The project must never attach a σ to a non-nested Δχ².
- **χ² differences are not model probabilities.** Even when Wilks applies, Δχ² measures fit improvement at the best-fit point only. It contains no Occam penalty for the volume of parameter space the complex model wasted. That omission is precisely what drives the DESI frequentist/Bayesian divergence documented in §1.4.

### 1.2 AIC and BIC: what the penalties assume

Both criteria are penalised maximum likelihoods (Liddle 2004, MNRAS 351, L49, remains the standard cosmology introduction):

$$\mathrm{AIC} = -2\ln\mathcal{L}_{\max} + 2k, \qquad \mathrm{BIC} = -2\ln\mathcal{L}_{\max} + k\ln N$$

with k the parameter count and N the number of data points.

**AIC** (Akaike 1974) is an asymptotically unbiased estimate of the expected Kullback–Leibler divergence between the fitted model and the data-generating process — a *prediction* criterion. Its penalty of 2 per parameter assumes large N, a regular model, and that the candidate set need not contain the truth. Known pathology, proven not anecdotal: AIC is dimensionally inconsistent (Kashyap 1980) — as N → ∞ its probability of selecting an overparameterised model does not go to zero. Burnham & Anderson (2002), AIC's strongest advocates, accept this: AIC optimises predictive accuracy, not truth-identification. The small-sample correction AICc adds 2k(k+1)/(N−k−1), which is not small when N = 28 and k is a substantial fraction of it — a point that bites directly on the project's compressed scoring (§6).

**BIC** (Schwarz 1978) is a Laplace approximation to −2 ln Z (the log Bayesian evidence) under a specific "unit-information" prior. Its k ln N penalty is therefore an evidence approximation *with the prior already chosen for you* — a prior whose width scales with the Fisher information of a single data point. BIC is consistent (selects the true model as N → ∞ if it is in the set), but its implicit prior is rarely the prior any cosmologist would defend, and for cosmology its N is ill-defined: is N the number of CMB multipoles, bandpowers, galaxies, or independent modes? Liddle (2004) notes N ~ 10³ for then-current data; correlated data (a CMB power spectrum, a binned SN Hubble diagram with a full covariance) have no unique N, and BIC moves by k·Δln N under rebinning choices that leave the likelihood essentially unchanged. A criterion whose answer depends on how the data were binned cannot be the project's arbiter.

**Where both mislead for non-nested cosmology models specifically:**

1. They use only $\mathcal{L}_{\max}$. Two models with identical best fits but wildly different posterior volumes — one fine-tuned, one robust — receive identical AIC/BIC. Cosmology's interesting cases (a coupling that must sit in a narrow window vs one that works across its prior) are exactly the ones where this matters.
2. They count parameters, not *effective* parameters. A parameter the data do not constrain (prior-dominated) costs a full penalty in AIC/BIC but almost none in evidence, where the Occam factor is the ratio of posterior to prior volume actually used. Conversely a parameter with a highly non-Gaussian, data-carved posterior can cost more than either criterion charges. The Bayesian model dimensionality (Handley & Lemos 2019a) exists precisely to measure the effective count.
3. ΔAIC/ΔBIC interpretation scales (e.g., Burnham & Anderson's "ΔAIC > 10 essentially no support") are calibrations from ecology and general statistics practice, not theorems. They are routinely imported into cosmology papers without re-derivation. The project treats them as rhetoric, not evidence.

**Project position:** AIC/BIC may be reported as cheap diagnostics alongside a fit, never as the model-comparison verdict. The verdict instrument is Bayesian evidence with stated priors (§1.3), supplemented — for nested null tests — by simulation-calibrated likelihood ratios.

### 1.3 Bayesian evidence, the Occam factor, and the Lindley paradox

The evidence (marginal likelihood) of a model M is

$$\mathcal{Z} = p(D\,|\,M) = \int \mathcal{L}(\theta)\,\pi(\theta\,|\,M)\,d\theta,$$

and the Bayes factor B₁₀ = Z₁/Z₀ updates the model odds. Trotta (2008, Contemp. Phys. 49, 71) is the field's standard review. Writing Z ≈ $\mathcal{L}_{\max}$ × (posterior volume / prior volume) exposes the automatic Occam factor: a model is penalised by exactly the fraction of its prior volume the data rule out. This is the feature AIC/BIC imitate crudely with parameter counts, and it is bought at a price: **Z depends on the prior even in the infinite-data limit** for parameters the data constrain (the posterior washes the prior out of parameter *estimation*; it never washes it out of the evidence, because the Occam factor is a prior-to-posterior volume ratio).

**The Jeffreys scale and its caveats.** The conventional reading (Jeffreys 1961; Kass & Raftery 1995; Trotta 2008): |ln B| < 1 "not worth more than a bare mention" (odds < ~3:1), 1–2.5 "substantial" (~3–12:1), 2.5–5 "strong" to "very strong" (~12–150:1), > 5 "decisive" (> 150:1). Three caveats the project adopts as binding:

- The scale is a *convention for words*, not a calibration. ln B = 4.9 and 5.1 are not different kinds of knowledge. Report the number with its numerical error; attach scale words only secondarily.
- The scale presumes equal prior model odds. A Bayes factor updates odds; it is not itself a posterior probability of the model.
- A Δln Z without a numerical uncertainty is incomplete. Nested-sampling evidence errors are routinely ±0.1–0.5; the DESI-era reanalyses below quote ±0.06 to ±0.27, and several published "preferences" are within 2–3 numerical σ of zero even before prior sensitivity is considered.

**The Lindley paradox.** Lindley (1957): a result can be significant at fixed frequentist level (say p = 0.05, or a parameter excluded at 3σ) while the Bayes factor favours the null — increasingly so as the alternative's prior widens or the dataset grows. Parkinson, Mukherjee & Liddle (2006) and Trotta (2008) stress this is not a pathology but two different questions: the p-value asks how extreme the data are under the null; the Bayes factor asks which model *predicted* the data better, and a diffuse alternative predicts any particular dataset poorly. The paradox bites in the 2–4σ band — exactly where most cosmology "hints" live (n_s ≠ 1 in WMAP3 was the textbook case: 3–4σ by parameter estimation, only ~8:1 odds by evidence). **Practical consequence adopted here:** any project claim of the form "parameter X is excluded at nσ, therefore model M is preferred" is invalid as stated. Exclusion and preference are different statistics; the D2 run must report both, separately.

**Prior-volume effects are the dominant systematic of evidence work.** Doubling the prior width on a well-constrained extra parameter costs ≈ ln 2 ≈ 0.69 in ln Z for that model; widening w₀ from [−3, 1] to [−5, 1] and wₐ correspondingly can move ln B by more than the entire DESI signal. Hence the project's standing rule — priors fixed across models on shared parameters, sensitivity reported — is not pedantry; without it Δln Z is a dial, not a measurement. The honest format, following the recent DESI reanalyses, is a *table*: ln B under the collaboration prior, under a halved prior, under a doubled prior, each with numerical error. If the sign of the conclusion flips across that table, the conclusion is "prior-dominated — NO STATEMENT", in the project's own tagging.

### 1.4 The standard the field actually applies: DESI as the worked case

DESI's own practice is instructive because the collaboration and its Bayesian reanalysts, using the *same data*, reach different-worded conclusions — and both are internally correct.

- **DESI DR2 (collaboration, frequentist):** Δχ²_MAP-based preferences for w₀wₐCDM over ΛCDM of 2.8σ (Pantheon+), 3.8σ (Union3), 4.2σ (DES-SN5YR); 3.1σ for DESI+CMB alone. These are Wilks-type conversions of fit improvement for a nested model — legitimate as fit statements.
- **Bayesian reanalysis (Ong, Handley and collaborators, "The Bayesian view of DESI DR2", using the unimpeded nested-sampling database):** for DESI DR2 + Planck CMB, ln B = −0.57 ± 0.26 — i.e., the evidence *modestly favours ΛCDM*, the 3.1σ frequentist preference "eliminated entirely" by the Occam penalty. With DES-SN5YR (original calibration) added, ln B = +3.32 ± 0.27 (a 3.07 ± 0.10σ-equivalent preference) — the signal survives the Occam penalty. With the corrected DES-Dovekie recalibration, the triplet preference collapses (ln B = −0.30 ± 0.19 in the companion analysis) and the evidence "vanishes".
- **Independent check (the "Early against Late" harmonic-mean analysis):** background+CMB gives ln B_{ΛCDM, CPL} = 2.33 ± 0.06 — CPL moderately *disfavoured* — despite 2D posteriors showing a multi-σ displacement from (−1, 0). This is the Lindley pattern in live data: parameter displacement without model preference.
- **A further dissent:** a 2025–26 analysis of parameterisation bias argues the CPL form itself is biased toward apparent dynamics (the posterior volume of CPL concentrates away from the ΛCDM corner in a way symmetric alternatives do not), finding ln B ~ 2.65 in yet another direction under DESI's own wide priors — the authors' point being that the *parameterisation* is part of the prior, and changing it changes the verdict. The project need not adjudicate this dispute; it must inherit its lesson: **a model-comparison claim is a claim about (data, parameterisation, prior) jointly, and reporting any one without the other two is incomplete.**

The field's de facto standard, as actually practised by the strongest groups, is therefore: report Δχ² (fit), Δln Z ± numerical error (preference), the prior table, and a tension decomposition (§4) — and let the words be the weakest of the four. D2 is specified to that standard in §7.

---

## 2. Look-elsewhere effect and trials factors

### 2.1 Formalism: Gross–Vitells

When a signal's location (mass, scale, sky position, multipole range) is not fixed in advance, the probability of a fluctuation *somewhere* in the search range exceeds the probability at any fixed point. Gross & Vitells (2010, EPJC 70, 525; arXiv:1005.1891), building on Davies (1977, 1987), give the usable formalism. For a likelihood-ratio statistic q(θ) scanned over a nuisance location θ ∈ [L, U], with s the degrees of freedom at fixed θ:

$$P\big(q(\hat\theta) > c\big) \;\lesssim\; P(\chi^2_s > c) \;+\; \langle N(c_0)\rangle \left(\frac{c}{c_0}\right)^{\frac{s-1}{2}} e^{-(c-c_0)/2},$$

where ⟨N(c₀)⟩ is the expected number of *upcrossings* of the level c₀ by q(θ), estimated from a small set of background-only simulations at a low reference level c₀ and extrapolated to the observed c. The **trials factor** is the ratio p_global / p_local; asymptotically, for s = 1,

$$\text{trials factor} \;\approx\; 1 + \sqrt{\tfrac{\pi}{2}}\;\mathcal{N}\; Z_{\mathrm{fix}},$$

with $\mathcal{N}$ an effective number of independent search regions and Z_fix the local (fixed-location) significance. Two properties deserve emphasis: the trials factor *grows with the local significance itself* (a 5σ local excess is penalised more, in ratio terms, than a 3σ one), and $\mathcal{N}$ is a property of the search's correlation structure, not of how many bins were plotted. The Higgs discovery practice — local 5σ demanded precisely so that after the look-elsewhere correction over the search range the global significance remained at discovery level — is this formalism institutionalised.

### 2.2 The canonical evaporation: the 750 GeV diphoton excess

On 15 December 2015 ATLAS and CMS both reported an excess of diphoton events near 750 GeV in 13 TeV data: local significances ≈ 3.6σ (ATLAS, wide-width hypothesis) and ≈ 2.6σ (CMS). Neither reached 5σ locally; after look-elsewhere correction over the searched mass range the global significances were ≈ 2σ or below. Roughly 500 theory papers were written in eight months. In August 2016, with ~4–5× more data, both experiments reported the excess gone — combined significance ≈ 2σ and falling, consistent with a statistical fluctuation; a Bayesian reanalysis found the 2016 data turned the combined evidence *against* the resonance hypothesis (Fowlie 2017). No one had made an error: the 2015 datasets genuinely contained those events. The lessons the project codifies:

1. **Two experiments seeing the same fluctuation is not two independent confirmations of new physics** when both are scanning the same range with similar selections — and it is still not a discovery below the global threshold. (The birefringence analogue — two telescopes, one shared foreground sky and partially shared method — is treated in §5.)
2. **The theory-paper count is not evidence.** 500 papers measured the community's prior appetite, not the signal.
3. **The evaporation was cheap because the claim was registered sharply** (a mass, a channel, a rate). Sharp claims die cleanly; vague ones linger. This is the argument for the project's prediction-ledger practice (§3.3).

### 2.3 Cosmology's anomaly catalogue and its hidden trials factor

Cosmology cannot run the Gross–Vitells machinery as cleanly — the "search range" is the space of all statistics anyone might compute on a map — but the structure of the problem is identical, and the Planck-era anomaly catalogue is the standing exhibit:

- **Low quadrupole, quadrupole–octopole alignment ("axis of evil", Land & Magueijo 2005), hemispherical power asymmetry, Cold Spot, lack of large-angle correlation.** Individual a posteriori significances cluster at 2–3σ (p ~ 0.01–0.05 depending on statistic and mask); the Cold Spot is ~3σ by most constructions; Planck's own assessments repeatedly conclude no anomaly exceeds ~3σ once the a posteriori choice of statistic is accounted for, and a Bayesian model-selection reanalysis of the alignments returned only 94–98% — weaker than the frequentist numbers that generated the attention.
- **The hidden trials factor is the catalogue itself.** A survey tests, in effect, every statistic the community later finds interesting: alignments among ℓ = 2…5, spots of every radius at every position, hemispheric splits along every axis, parity statistics, lensing amplitudes, and so on. A conservative effective-trials estimate for "the most anomalous thing in the CMB sky" is in the hundreds; at N_eff ~ 300, a local 3σ fluctuation (p ≈ 0.0013 one-sided) is *expected* — p_global ≈ 1 − (1 − p)^N ≈ 0.33. This is why Planck's stance — anomalies as a posteriori statistics requiring an *independent* dataset or a *pre-registered* statistic on new data — is methodologically correct and not mere conservatism.
- **Where the literature disagrees:** a minority tradition holds that the persistence of several anomalies from WMAP to Planck (independent instruments) upgrades them. The counter, which the project adopts: WMAP and Planck observe *the same sky* — the same single realisation of the random field. Instrument independence removes instrumental systematics; it does nothing to the look-elsewhere factor, which is a property of the one sky we have. Persistence across instruments is a systematics check, not a trials correction.

**Project rule (binding):** any anomaly-style claim entering the project record must carry (i) the local significance, (ii) a stated search space and an estimated N_eff or Gross–Vitells-style upcrossing count, (iii) the resulting global significance, and (iv) the tag HINT unless the *statistic and dataset* were registered before the data were examined. A claim that cannot state its search space is tagged NO STATEMENT.

---

## 3. Blind analysis

### 3.1 What collaborations actually do

- **DESI (catalogue-level blinding).** Brieden et al. (2020) designed, and DESI DR1/DR2 implemented, blinding *in the data catalogue itself*: galaxy positions are shifted along the line of sight by an amount corresponding to a hidden offset in the Alcock–Paczyński parameters (α_∥, α_⊥), and weights are applied to shift the inferred growth rate f (RSD blinding); a separate weighting scheme blinds the scale-dependent-bias signature of local primordial non-Gaussianity f_NL (Chaussidon et al.; validated in Andrade et al., DESI 2024 Paper VIII). Analysts develop the full pipeline, pass a pre-agreed battery of tests on blinded data and mocks, and only then unblind — once. The DESI full-shape analysis (2024 Paper V) was the first DESI analysis blinded this way end-to-end.
- **DES (parameter/scale blinding).** DES blinded by shifting data vectors and by hiding cosmological parameter values during pipeline development (with a designated blinding officer), unblinding only after internal review froze the analysis choices.
- **Planck (partial, and instructively different).** Planck did not blind its primary cosmological parameters in the DESI sense; its protections were independent pipelines (multiple map-making and likelihood codes), extensive simulation-based systematics budgets, and staged internal releases. The Planck experience is the cautionary half of the lesson: the collaboration's own later reprocessings (PR3 → PR4/NPIPE) moved parameters by amounts comparable to quoted errors through *pipeline* improvements — a reminder that blinding protects against analyst bias, not against pipeline systematics, which only redundant independent pipelines address.

### 3.2 What blinding does and does not protect against

**Protects against:** confirmation bias in analysis choices (cuts, masks, outlier rejection, "one more systematic to check" pursued only when the answer moves the wrong way); stopping rules correlated with the result; post-hoc statistic selection *within* the blinded analysis.

**Does not protect against:** systematics unknown to the collaboration (blinding hides the answer, not the instrument); biases shared by all pipelines (a common calibration source, a common foreground model); the look-elsewhere effect *across* analyses and across the literature (each blinded analysis is internally clean while the ensemble still mines fluctuations); prior choices made before blinding; and — most relevant here — *interpretation* drift after unblinding, where a 2.8σ result is described with 4σ language.

### 3.3 The small-project protocol: the prediction ledger, assessed

A one-team project cannot blind a catalogue it did not produce, and cannot hide public data from itself. The available equivalent — and the project's actual practice — is the **registered prediction ledger**: predictions written down, timestamped, with the scoring rule fixed, before the deciding data are examined. Assessed against the collaboration standard, the ledger is:

- **Equivalent to blinding** in the one respect that matters most for this project's failure modes: it freezes the *statistic and the success criterion* before the answer is known. The β band [0.211°, 0.265°] with a pre-stated scoring rule (§5.5) is a blinded test in every way that affects inference.
- **Weaker than blinding** in that the analyst still sees intermediate data (the analyst cannot unsee the 0.277° headline). Mitigation, adopted here: the ledger entry must record *what was already public* at registration. The β band was derived from the framework's own constants (β₃ = 11/200 and the field excursion) — but the Planck PR4 hint (0.30 ± 0.11°) predates the registration in the public literature, so the honest tag for the band is not "prediction made in ignorance of the data." It is a **registered prediction against future, decisive data** (LiteBIRD-class), and a *postdiction-checked consistency* against current data. Both are valuable; they are not the same, and the ledger must say which. (Compare §5.5, where the scoring rule is written to keep the two separate.)
- **Stronger than blinding** in one respect: collaborations unblind once and publish; a ledger persists across datasets and forces the score to be *kept*, including the failures. The project's rule that scores are never revised retroactively — only superseded by a new, dated entry — is the ledger's core discipline.

**Protocol adopted (binding, §7):** every ledger entry states (1) the quantity and band/point prediction, (2) its derivation chain and tag (PREDICTION / FIT / INPUT), (3) what relevant data were already public at registration, (4) the deciding dataset and its expected precision, (5) the scoring rule for each outcome, written before that dataset is analysed, (6) a prohibition on band-editing after the deciding data are public — a revised band is a new prediction, scored from its own date.

---

## 4. Tension metrics

"Tension" is used in the literature for at least three different questions, and conflating them is the most common statistical error in current cosmology commentary:

- **Q1 (parameter difference):** do two datasets' posteriors for a shared parameter overlap?
- **Q2 (concordance):** is a joint fit acceptable — should these datasets be combined at all?
- **Q3 (model comparison):** does a model extension relieve the disagreement enough to pay its Occam cost? (This is §1, not a tension metric.)

### 4.1 Parameter-difference metrics

For one parameter with approximately Gaussian posteriors, the difference statistic

$$T = \frac{|\mu_A - \mu_B|}{\sqrt{\sigma_A^2 + \sigma_B^2}}$$

is the familiar "nσ tension". Its multi-dimensional generalisation uses the parameter-difference distribution: sample θ_A − θ_B from the two posteriors and compute the probability mass above the zero-difference density contour (the "parameter difference" / Q_DM family; Raveri & Hu 2019). **Assumptions:** shared parameterisation and priors (the posteriors must be over the same parameters with the same meaning); approximate Gaussianity for the simple form. **Failure modes:** (i) it is prior-sensitive through the posteriors when data are weak; (ii) it ignores directions the two datasets constrain differently — two datasets can agree on every 1D marginal and disagree jointly; (iii) quoting the *most* discrepant parameter out of many is itself a look-elsewhere act (§2) — the H₀ tension survives this correction easily; a 2.5σ discrepancy in the third-most-interesting parameter of a 30-parameter fit does not.

### 4.2 The evidence ratio R and why it fails with wide priors

Marshall, Rajguru & Slosar (2006) proposed the concordance Bayes factor R = Z_AB / (Z_A Z_B): if the joint evidence exceeds the product of separate evidences, the datasets prefer shared parameters. R's defect is structural: Z_A and Z_B each carry Occam factors for their own priors, so R depends on prior volume even when the data are decisive — widen an irrelevant prior and R moves. With cosmology's characteristically wide priors, R can report "tension" or "concordance" as a function of bookkeeping.

### 4.3 Bayesian suspiciousness

Handley & Lemos (2019b, PRD 100, 043504; see also 2019a on Bayesian model dimensionality) repair R by dividing out the information gain. Define the Kullback–Leibler divergence (information) D for each fit from its nested-sampling chains. Then

$$\ln S = \ln R - \ln I, \qquad \ln I = D_A + D_B - D_{AB},$$

where I is the information ratio. S — the **suspiciousness** — is, to leading order, prior-independent: the prior-volume terms in R and I cancel. Interpretation is calibrated by converting ln S to an effective number of σ via the Bayesian model dimensionality d: the probability p = P(χ²_d > d − 2 ln S) is mapped to a Gaussian-equivalent significance. **Assumptions:** nested-sampling evidences and KL divergences accurate enough that their *difference* is meaningful (evidence noise propagates directly into S); posteriors not grossly non-Gaussian for the σ calibration (the calibration is exact for Gaussians). **Failure modes:** (i) noisy evidences — S inherits the noise of three evidence computations; (ii) correlated datasets require the extension of Lemos et al. (2020, MNRAS 496, 4647), which handles P(A,B) ≠ P(A)P(B); naive application to overlapping datasets (e.g., two SN compilations sharing objects, or Planck vs ACT on shared sky) overstates independence; (iii) S answers Q2, not Q1: datasets can be suspicious (joint fit poor) with no single parameter dramatically displaced, and vice versa.

### 4.4 Application to the project's live tensions

- **H₀.** Planck 2018 ΛCDM: H₀ = 67.36 ± 0.54 km s⁻¹ Mpc⁻¹; SH0ES (Riess et al. 2022): 73.04 ± 1.04. Gaussian parameter difference ≈ 5σ (the canonical figure; the exact value moves between ~4.5σ and ~6σ with dataset vintage, which is itself a §4.1 warning). Suspiciousness-based and full-posterior treatments agree this is a genuine concordance failure, not a prior artefact — it is the one current tension that survives every metric. *Project relevance:* UDO-EFT claims bearing on H₀ must be scored against both the parameter difference and a concordance statistic, and any claim to "relieve" the tension must show the joint fit is acceptable, not merely that H₀'s marginal moved.
- **S₈.** Planck 2018: S₈ = 0.834 ± 0.016; KiDS-1000 + DES-Y3 combined lensing: S₈ ≈ 0.769–0.776 ± 0.016–0.017 — a ~3σ parameter difference at its peak. The subsequent history is the instructive part: the DES+KiDS joint reanalysis (2023) gave S₈ = 0.790 (+0.018/−0.014), and Planck PR4 moved to 0.819 ± 0.014, shrinking the difference to ≈ 1.3–2.2σ depending on pairing. **The S₈ "tension" has been deflating under reanalysis from both sides** — a live demonstration that a 3σ parameter difference between complex pipelines is a statement about pipelines as much as about the universe. Project rule: tension claims enter the record with dataset *vintages* attached, and a tension that exists only for one vintage pairing is tagged as such.
- **The DESI w₀–wₐ preference, decomposed.** The Bayesian DESI reanalysis (§1.4) ran five tension metrics across the dataset grid and located the engine of the 4.2σ headline: a ≈ 2.95 ± 0.04σ tension *between DESI DR2 and DES-SN5YR within ΛCDM*, which the extra (w₀, wₐ) freedom relieves — the model is preferred, in that combination, largely because it reconciles two datasets that disagree under ΛCDM. Under the corrected DES-Dovekie calibration the inter-dataset tension falls to ≈ 1.96 ± 0.04σ and the evidence for dynamics vanishes with it. This is the single most important statistical fact in the project's current landscape: **a model preference generated by relieving an inter-dataset tension inherits the full fragility of that tension, including its calibration systematics.** Any UDO-EFT score that improves by fitting DESI+SN jointly must be decomposed the same way before it is reported: how much of the improvement is fit to concordant data, and how much is arbitration between discordant datasets?

---

## 5. The worked example: cosmic birefringence, full methodological anatomy

This section extends Study 07 (which established the hint's empirical status and the R3 prediction) with the statistical anatomy the scoring decision requires.

### 5.1 The degeneracy, stated exactly

An isotropic cosmic birefringence angle β rotates CMB polarisation: the observed EB spectrum becomes C_ℓ^{EB,o} = ½ sin(4β)(C_ℓ^{EE} − C_ℓ^{BB}) (Lue, Wang & Kamionkowski 1999). An instrumental miscalibration angle α — an unknown offset between the detectors' polarisation-sensitive directions and sky coordinates — produces the *identical* rotation of everything the instrument sees. For CMB photons alone, every observable depends on the sum:

$$\beta \;\longrightarrow\; \alpha + \beta.$$

This is an exact degeneracy, not a nuisance correlation: with CMB data alone and no external information about α, β is unidentified. Any single-experiment "measurement of β" is a measurement of α + β plus a *prior* on α (from ground calibration, optical modelling, or celestial calibrators) — the quoted σ_β is then partly the width of that prior, a fact that must be visible in any honest reporting. Pre-foreground-method results illustrate the range: α + β constraints from WMAP (−0.36 ± 1.24°), Planck HFI self-calibration (0.31 ± 0.05°, a number whose error is dominated by the EB-nulling assumption itself), POLARBEAR (−0.61 ± 0.22°), SPTpol (0.63 ± 0.04°) — mutually scattered at levels showing the calibration systematics, not β, were being measured.

### 5.2 The Minami–Komatsu break, and its price

Minami & Komatsu (2019, PTEP 083E02; Minami et al. 2019) broke the degeneracy with the one asymmetry available: Galactic foreground photons are emitted nearby, so birefringence (accumulated over cosmological path length, for a slowly varying field) rotates them negligibly, while the instrument rotates them by the full α. Foreground EB therefore measures α; CMB EB measures α + β; the difference is β. The separation is achieved statistically, through the different multipole and frequency dependence of foreground and CMB spectra, fitting one global β and per-frequency α_ν simultaneously — with no prior knowledge of the foreground EE/BB spectra required. The price is a new assumption, and it is the crux of everything since: **the method assumes the intrinsic foreground EB correlation is zero (or, in later versions, modelled).** Galactic dust is now known to be capable of intrinsic EB (filamentary structures misaligned with the magnetic field generate it), so the degeneracy is not abolished — it is *traded*: (α, β) degeneracy exchanged for sensitivity to C_ℓ^{EB,fg}.

### 5.3 The published sequence

| Analysis | Data | β (68% CL) | Nominal excl. of 0 | Note |
|---|---|---|---|---|
| Minami & Komatsu 2020 | Planck 2018 (PR3), HFI | 0.35 ± 0.14° | 2.4σ (99.2% CL) | First foreground-broken measurement |
| Eskilt & Komatsu 2022 | WMAP + Planck PR3 | 0.342 (+0.094/−0.091)° | 3.6σ | Two instruments, shared foreground method |
| Diego-Palazuelos et al. 2022 (PR4) | Planck PR4/NPIPE | 0.30 ± 0.11° | ~2.7σ | β falls as Galactic mask grows; authors *decline* to assign cosmological significance pending foreground knowledge |
| Eskilt et al. 2022/2023 (PR4) | Planck PR4 | 0.30 ± 0.11° | — | Dust-EB modelling shifts central value; robustness studies (Eskilt, Komatsu et al.) show estimator robust to instrument systematics, *sensitive* to foreground EB |
| ACT DR6 (collaboration) | ACT DR6 | ⟨α+β⟩ ≈ 0.20 ± 0.08° per-band average | — | Reported as rotation angle with optics-model α priors |
| Eskilt 2026 (joint) | ACT DR6 × Planck PR4 cross-spectra | **0.277 ± 0.057°** | **4.8σ nominal** | 17 α's, 3 dust-EB parameters, 1 β sampled jointly; dust-mitigated variant 0.236 ± 0.067° (3.5σ); removing both instruments' α priors: 0.442 ± 0.098° |

Read the last row's variants carefully — they are the anatomy lesson. The headline 4.8σ takes "the reported instrumental priors at face value" (the paper's own words). The central value moves by +0.165° (nearly 3 headline-σ) when the α priors are removed, and by −0.041° under the dust-EB mitigation. The measurement is therefore *prior- and foreground-model-conditioned* in a way its single headline number conceals — the same disease as §1.3's evidence prior-sensitivity, in parameter-estimation clothing.

### 5.4 The critiques, both directions

**Against taking 4.8σ at face value:**
1. The dust-EB systematic is not bounded by the data that produce the signal; the Commander-template and filament-model mitigations disagree in detail, and PR4's own authors withheld cosmological significance for this reason. A robustness variant at 3.5σ is not a floor — it is one point in a model space of foreground treatments.
2. Cross-instrument agreement is weaker than it looks: ACT and Planck observe the *same foreground sky*, and the joint analysis's foreground-EB modelling is shared. The independence that multiplies significance applies to the instruments' α's (genuinely independent hardware) but not to the foreground term. The joint paper's own framing — recovering β = 0 "would require both the dust EB modeling and instrumental priors to fail simultaneously" — is correct but should be read symmetrically: the foreground model is a *single* point of failure shared by both legs.
3. A subsequent differential-calibration analysis (2026) confirms the *relative* α pattern across Planck detector sets is consistent with the Minami–Komatsu pattern (χ² = 8.18 for 7 dof, PTE = 0.32) — but its authors state precisely what it does not do: it is "an independent consistency check rather than an independent-data measurement of β", and a common-mode (absolute) rotation remains unconstrained by construction. Likewise, an independent ACT-based calibration-transfer analysis recovers total rotation angles consistent with Eskilt's while inferring different β decompositions, with one route giving a joint significance of 2.7σ rather than 4.8σ. The total rotation is solid; its decomposition into α and β is where the dispute lives.
4. Look-elsewhere, modest but real: β is one of a catalogue of parity/systematics statistics examined in CMB polarisation; the relevant trials factor is small (the statistic was theoretically pre-motivated since 1999, which is the strongest defence) — this is not the axis-of-evil situation. The project scores the LEE contribution here as minor; the dominant uncertainty is systematic, not statistical-trials.

**For the hint's seriousness:**
1. The statistic was predicted (a specific spectrum shape, C^{EB} ∝ C^{EE} − C^{BB}) decades before the measurement — a registered-statistic test, §3.3's gold standard.
2. The signal persists across PR3 → PR4 reprocessing and across two instruments with independent calibration chains, at a consistent central value (0.30–0.35° → 0.277°) as errors shrank — the trajectory of a real effect or of a *stable* systematic; the data cannot yet distinguish those, but "stable under reprocessing" rules out the cheapest class of fluke.
3. No identified instrumental systematic in the HFI simulation campaigns reproduces the signal (Eskilt et al. robustness study) — the surviving systematic candidate is astrophysical (dust EB), not instrumental.

**Verdict in project tags:** the hint is a HINT — specifically a *systematics-limited* hint whose nominal σ (4.8) must never be quoted without its conditioning ("at face-value α priors; 3.5σ under dust-EB mitigation; β unidentified without foreground assumptions"). Coverage quoting it as settled is wrong in a way the primary paper itself disavows.

### 5.5 How it gets settled, and the project's scoring rule

**The settling protocol (literature consensus):**
1. **Absolute calibration independent of the sky.** A calibration source whose polarisation angle is known from first principles/lab measurement rather than from EB-nulling — e.g., an artificial calibrated source (the CalSat concept), improved Crab Nebula (Tau A) polarisation modelling used as a transfer standard with quantified uncertainty, or wire-grid/optical metrology propagated to the focal plane with an end-to-end error budget ≲ 0.05°. This attacks α directly instead of statistically.
2. **LiteBIRD** (JAXA-led satellite, launch ~2032): full-sky, many frequency bands, designed so the foreground method and calibration programme deliver σ(β) ≈ 0.06–0.1° (Minami & Komatsu forecasts: ~0.1° CMB-dominated bands, ~0.06° all bands), with the reionisation-bump (ℓ ≲ 10) EB providing a second, epoch-separated angle.
3. **Tomography as the systematics-killer.** The difference Δβ = β_reionisation − β_recombination is measurable to ~0.05° (with delensing, 0.02–0.03°) by LiteBIRD-class data (Finelli–Galaverni lineage; Nakatsuka et al.; Zhai et al. 2022, MNRAS 520, 3298) and is *immune to any constant α* — a global miscalibration cancels in the difference. A nonzero Δβ with the right sign pattern is nearly impossible to fake instrumentally, and it discriminates field dynamics (late-rolling dark-energy-like field vs early/oscillating field) — the same discriminator the project registered as β(z ∼ 0.5) in Study 07's terms. Ground-based CMB-S4/SO contribute the high-ℓ (recombination) angle with independent α chains.
4. **Decision shape:** β is settled when (a) two instruments with independent absolute-calibration chains agree within errors, (b) the dust-EB contribution is measured (not modelled) at the required precision from the high-frequency bands, and (c) the tomographic difference is consistent with a single field history. Any one leg alone leaves a named loophole.

**Scoring rule for the registered band [0.211°, 0.265°] (binding; written before LiteBIRD-class data):**

The band's centre (0.238°) sits 0.68 headline-σ below the joint central value; the band overlaps the joint 1σ interval [0.220°, 0.334°] over [0.220°, 0.265°]. Current status: **CONSISTENT — NOT SCORED.** The present data are systematics-limited; scoring a systematics-limited measurement against a sharp band would manufacture either a fake confirmation or a fake exclusion. The score is deferred to the settling protocol above, and applied then as:

| Outcome (settled measurement β̂ ± σ, σ ≲ 0.06°, calibration-independent) | Score |
|---|---|
| β̂ within [0.211°, 0.265°] at ≤ 1σ, and tomographic profile consistent with the R3 excursion profile | **PREDICTION CONFIRMED** — R3's β₃ normalisation credited; the strongest single result in the framework's record |
| β̂ = 0 excluded ≥ 5σ but β̂ outside the band by ≥ 2σ (either side) | **PREDICTION FAILED (direction right, number wrong)** — parity violation exists but β₃ = 11/200 as normalised is excluded; no partial credit beyond registering that the framework pointed at the right phenomenon, recorded as such |
| β consistent with 0 (β̂ < ~0.1°, 0 within 2σ) with systematics retired | **PREDICTION FAILED (hint dissolved)** — R3 as constructed is excluded at the significance of the null measurement; the band becomes an exclusion, symmetric to the confirmation case |
| Settled σ still > 0.1°, or calibration independence not achieved | **UNSCORED — remains HINT**; the deferral extends; no interim score from systematics-limited data, however large the nominal σ |

Two anti-gaming clauses: (i) the band may not be widened, shifted, or re-derived from a different β₃ after settled data are public — a changed band is a new ledger entry scored only against later data; (ii) the tomographic condition is part of the prediction — a CMB-angle hit with the wrong β(z) profile scores as FAILED (number right, mechanism wrong), per Study 07's kill criteria.

---

## 6. Compressed-statistic scoring: what the 28 points can and cannot bear

### 6.1 What the compressions assume

Algorithm v2's 28 points combine DESI BAO distances, binned supernova distances, fσ₈ points, and CMB **distance priors** — the Chen–Huang–Wang (2019, JCAP 02, 028) compression of Planck 2018 into (R, ℓ_A, ω_b h²) with a covariance: the shift parameter R = √(Ω_m H₀²) D_M(z*), the acoustic scale ℓ_A = π D_M(z*)/r_s(z*), and the physical baryon density. The compression is derived from ΛCDM chains. Its validity conditions, stated in the primary literature and sharpened by Pedrotti, Giarè, Cheng & Di Valentino ("When, Why, and How CMB Compression Fails", 2026):

- **Compression is safe** when the tested model preserves the early-universe physics that fixes z*, r_s(z*), and the peak structure, and modifies only late-time geometry in ways the (R, ℓ_A) pair captures — smooth dark-energy extensions with standard matter content pass this test (CHW verified consistency vs full Planck likelihood for ΛCDM, wCDM, CPL).
- **Compression fails** — posterior centres shift, contours deform and rotate, constraints reorder — when the model changes the mapping between today's matter density and the matter density at CMB-relevant epochs: interacting or decaying dark matter, non-standard dark-sector evolution, early dark energy, anything altering perturbations (growth, lensing, ISW) that the full likelihood sees and the three numbers cannot. The failure is silent: the compressed χ² still computes, and can even improve, while no longer approximating the CMB's actual verdict on the model.

### 6.2 Application to the project's numbers — the uncomfortable part

UDO-EFT is, by construction, a dark-sector framework with an energy-exchange term Q(a) and a condensate with its own (w_A(a), c_s,A²(a), π_A) (Study 08). That is *precisely* the model class the compression-failure literature identifies: the dark matter sector's evolution is modified, so the (R, ℓ_A, ω_b) triple does not summarise what Planck says about it. Consequences for the v2 scores (DESI-CPL χ² 29.8; framework-lineage 34.7–35.3; ΛCDM 57.0; 28 points, k = 3 each):

1. **The ΛCDM number is the only one of the three the compression is certified for** — and ΛCDM is the model the compression was derived under, so its χ² = 57.0 on 28 points (a poor absolute fit, driven by whichever subset carries the inter-dataset tensions of §4.4) is at least a well-defined quantity.
2. **The CPL number is conditionally meaningful**: CPL is a late-time geometric extension with standard matter — inside the compression's validated class — so χ² = 29.8 vs ΛCDM's 57.0 is a real statement about *these compressed data*, though §4.4 warns how much of the gap is arbitration between discordant subsets rather than fit to concordant ones.
3. **The framework-lineage number (34.7–35.3) is not currently interpretable as a CMB-inclusive score.** Its CMB content enters through priors derived assuming the framework's own sector behaves like ΛCDM's at the relevant epochs — the assumption the framework denies. The honest tag for the v2 ranking is: **FIT (compressed, CMB leg not valid for the framework model) — NO STATEMENT about framework vs CPL on CMB-inclusive data.** This is not a counsel of despair: it is a precise statement of what the D2/full-likelihood upgrade (§6.3) has to fix, and it protects the project from its most dangerous available error — publishing a ranking whose middle entry is an artefact of the compression.
4. **Small-N pathologies compound.** With N = 28 and correlated points, χ² differences of ~5 (framework vs CPL) carry no calibrated significance for non-nested models (§1.1), AICc corrections are O(1) relative to the gaps, and BIC's ln N is undefined up to the binning. The compressed set can *screen* (a model off by Δχ² ~ 50 is in trouble on any reading) but it cannot *rank* close competitors.

### 6.3 The upgrade path to full likelihoods for a bespoke model

Following Study 08's stack, with the statistical gates made explicit:

1. **Solver patch with regression gate:** implement the condensate as a GDM fluid + explicit Q(a) exchange in background *and* perturbations in a CLASS fork; gate = Q → 0, c_s² → 0 reproduces ΛCDM spectra to solver precision. No score from an ungated patch.
2. **Full likelihoods, in order of discriminating power per unit effort:** Planck (or ACT+SPT) CMB likelihood (not distance priors) → DESI full-shape/BAO likelihood → SN likelihood with full covariance and calibration nuisance parameters marginalised (not binned points) → fσ₈/full-shape growth with the model's own perturbation equations.
3. **Emulator for speed, validated against the solver** on a held-out parameter grid, with emulator error added to the likelihood covariance (an unbudgeted emulator error is a hidden prior).
4. **Evidence by nested sampling** (PolyChord/UltraNest class) or validated learned-harmonic-mean from posterior samples, with the §7 reporting standard. Cross-check one headline Δln Z with a second estimator; the DESI reanalyses' harmonic-vs-UltraNest agreement to ≲ 0.25 in ln B is the current benchmark for "the number is the number".
5. **Simulation-based inference is not on this path** (Study 08): with a hand-patched solver as the only simulator, SBI's out-of-distribution failure mode is disqualifying at this stage.

---

## 7. Project use — binding protocols

**P1. Evidence reporting standard (for D2 and all future runs).** Every Δln Z reported by this project carries: (a) the value with numerical error from the sampler, (b) the full prior table, identical on shared parameters across compared models, (c) prior sensitivity: the value under halved and doubled widths on every non-shared parameter, (d) the estimator used and, for any headline claim, a second-estimator cross-check, (e) Jeffreys-scale words only after (a)–(d), and (f) the Lindley check: the corresponding parameter-exclusion σ reported separately and never converted into a preference claim. If prior sensitivity flips the sign, the reported verdict is "prior-dominated — NO STATEMENT".

**P2. Fit vs preference separation.** Δχ² (or ΔAIC/BIC as diagnostics) may be reported as FIT. Model *preference* language ("favoured", "preferred", "evidence for") is reserved for evidence-based statements meeting P1, or for simulation-calibrated likelihood-ratio tests in nested cases with boundary parameters handled per Protassov et al.

**P3. Prediction scoring.** The ledger protocol of §3.3 (six required fields; no retroactive band edits; public-data-at-registration disclosed). Scores use exactly four verdicts: CONFIRMED / FAILED / CONSISTENT–NOT SCORED / UNSCORED–HINT. "Can't verify" remains terminal until new evidence, per standing rule.

**P4. Birefringence.** The outcome table of §5.5 is the scoring rule for the [0.211°, 0.265°] band. Interim reporting of the hint must use the conditioned form: "0.277 ± 0.057° nominal at face-value calibration priors; 3.5σ under dust-EB mitigation; systematics-limited — DISPUTED HINT". The unconditioned "4.8σ" may not appear in project output as a characterisation of the evidence.

**P5. Tension reporting.** Every tension claim names its question type (Q1 parameter difference / Q2 concordance), the metric, the dataset vintages, and — for Q2 — suspiciousness or an equivalent prior-insensitive statistic where evidences exist. Model-preference claims arising from joint fits must be decomposed: fit-to-concordant-data vs arbitration-between-discordant-datasets (§4.4). A preference that vanishes under a documented recalibration of one input dataset (the DES-Dovekie precedent) is reported as calibration-driven, not as dynamics.

**P6. Look-elsewhere.** Anomaly claims carry local σ, stated search space, N_eff or upcrossing estimate, and global σ (§2.3). Pre-motivated statistics (β is the exemplar) may claim a small trials factor but must argue it, not assume it.

**P7. Compression limits.** Distance priors and binned compressions may be used for: screening (order-of-magnitude exclusion), and scoring models inside the validated class (standard matter sector, late-time geometric modifications). They may not be used for: any CMB-inclusive ranking of UDO-EFT or any model modifying dark-sector evolution, growth, or early physics. All compressed scores carry the tag FIT (compressed) plus the validity class of each model scored. The v2 28-point ranking is re-tagged per §6.2 accordingly in the project record.

**P8. Blinding-equivalent discipline for D2.** Before the D2 evidence run touches the full likelihoods: freeze the model definitions, priors, dataset versions, and the P1 reporting template in a dated ledger entry; run the full pipeline on ΛCDM and CPL first (known-answer tests reproducing §1.4's published values within errors); only then run UDO-EFT. Deviations from the frozen plan discovered necessary mid-run are logged as dated amendments, and any result depending on an amendment is reported with the amendment attached.

---

## 8. Frontier gaps

1. **Absolute polarisation calibration at the 0.02–0.05° level does not yet exist as a demonstrated end-to-end chain** for any operating CMB instrument. Until a CalSat-class source or an equivalently independent standard flies, every β measurement routes through foreground statistics or EB-nulling, and the degeneracy is managed, never abolished. This is the single measurement gap on which the project's flagship prediction waits.
2. **Dust EB is measured too poorly to retire the foreground systematic.** The intrinsic C_ℓ^{EB,fg} of Galactic dust — its amplitude, scale dependence, and sky variation — is constrained by the same data and models it contaminates. A dedicated high-frequency polarisation characterisation (or a dust-physics prediction of EB from filament/magnetic-field geometry validated on independent tracers) is missing from the literature.
3. **No agreed trials-factor accounting exists for survey anomaly catalogues.** Gross–Vitells is rigorous for a scanned scalar parameter; cosmology's anomaly space is an open set of statistics chosen by a community over decades. Effective-trials estimates vary by orders of magnitude between authors, and there is no collaboration-grade standard — each project (this one included) must state its own accounting and accept that it is partly conventional.
4. **Evidence computation for bespoke Boltzmann-patched models is validated only at the demonstration level.** CONNECT/harmonic-mean cross-checks exist for standard and mildly extended models; no published validation covers a hand-patched dark-sector solver of the UDO-EFT type, where patch artefacts and evidence errors could conspire. The project's Q → 0 regression gate mitigates but does not close this.
5. **Tension metrics for correlated, partially overlapping datasets are young.** The correlated-suspiciousness extension (Lemos et al. 2020) is little-used in practice; most published tension numbers still assume independence between datasets that share sky, objects, or calibration chains (SN compilations above all). The DESI×SN decomposition of §4.4 is currently doable only because one team chose to do it.
6. **The parameterisation-dependence of the w₀wₐ verdict is unresolved.** Whether CPL's apparent dynamics preference is partly an artefact of the parameterisation's prior geometry (§1.4) is an open dispute with competent work on both sides; a parameterisation-invariant formulation of "evidence for dynamics" (e.g., via functional reconstructions with controlled priors) exists in prototype but is not the field's standard. D2 inherits this gap for any CPL comparison it reports.
7. **β(z) tomography below z ~ 2 is forecast, not demonstrated.** Polarised radio-source and pSZ routes to low-z β carry degree-level forecast errors today; the LiteBIRD reionisation/recombination difference is the only sub-0.1° tomographic lever with a costed instrument behind it. The project's registered β(z ∼ 0.5) discriminator may wait longer than the CMB angle itself.

---

## Sources (primary and methodological literature)

- Akaike, H. (1974), IEEE Trans. Autom. Control 19, 716 — AIC. Schwarz, G. (1978), Ann. Stat. 6, 461 — BIC. Burnham, K. P. & Anderson, D. R. (2002), *Model Selection and Multimodel Inference*. Liddle, A. R. (2004), MNRAS 351, L49, "How many cosmological parameters?" — information criteria in cosmology, AIC inconsistency, BIC's N problem.
- Wilks, S. S. (1938); Protassov, V. et al. (2002), ApJ 571, 545 — boundary failure of the likelihood-ratio calibration.
- Jeffreys, H. (1961), *Theory of Probability*; Kass, R. E. & Raftery, A. E. (1995), JASA 90, 773 — Bayes-factor scales. Lindley, D. V. (1957), Biometrika 44, 187 — the paradox. Trotta, R. (2008), Contemp. Phys. 49, 71 — Bayesian model selection in cosmology; Parkinson, D., Mukherjee, P. & Liddle, A. R. (2006), PRD 74, 103503 — WMAP3 evidence and Lindley in practice.
- DESI Collaboration (2025), DR2 BAO and w₀wₐ results — frequentist significances 2.8σ/3.8σ/4.2σ by SN sample; 3.1σ DESI+CMB. Ong, Handley et al., "The Bayesian view of DESI DR2" / unimpeded reanalysis (2025–26) — ln B = −0.57 ± 0.26 (DESI DR2+CMB), +3.32 ± 0.27 with original DES-SN5YR, collapse under DES-Dovekie; inter-dataset tension 2.95 ± 0.04σ → 1.96 ± 0.04σ. "Early against Late" (2026) — harmonic-mean evidences, ln B_{ΛCDM,CPL} = 2.33 ± 0.06 with CMB. "Uncovering the bias in the evidence for dynamical dark energy" (2025–26) — CPL parameterisation-bias critique.
- Gross, E. & Vitells, O. (2010), EPJC 70, 525 (arXiv:1005.1891) — trial factors, upcrossings, Davies bound. Davies, R. B. (1977, 1987), Biometrika.
- ATLAS & CMS Collaborations (2015–2016), 750 GeV diphoton reports and ICHEP 2016 updates — local 3.6σ/2.6σ, disappearance in 2016 data; Fowlie, A. (2017) — Bayesian reanalysis turning evidence against the resonance.
- Land, K. & Magueijo, J. (2005), PRL 95, 071301 — axis of evil; Planck Collaboration isotropy-and-statistics papers (2013–2018) — anomaly assessments at ≲ 3σ after a posteriori accounting; Copi et al. — alignment statistics.
- Brieden, S. et al. (2020), JCAP — DESI catalogue-level blinding (AP + RSD); Chaussidon, E. et al. and Andrade, U. et al. (DESI 2024 Papers VI/VIII) — f_NL blinding and validation; DESI 2024 Paper V — first end-to-end blinded full-shape analysis; DES Collaboration blinding practice (data-vector and parameter shifts).
- Marshall, P., Rajguru, N. & Slosar, A. (2006) — evidence ratio R. Handley, W. & Lemos, P. (2019a), PRD 100, 043512 — Bayesian model dimensionality; (2019b), PRD 100, 043504 — suspiciousness; Lemos, P. et al. (2020), MNRAS 496, 4647 — suspiciousness for correlated datasets; Raveri, M. & Hu, W. (2019), PRD 99, 043506 — parameter-difference metrics.
- Planck Collaboration (2020), A&A 641, A6 — H₀ = 67.36 ± 0.54, S₈ = 0.834 ± 0.016; Riess, A. G. et al. (2022), ApJ 934, L7 — SH0ES H₀ = 73.04 ± 1.04; Heymans, C. et al. (2021, KiDS-1000) and DES Y3 — S₈ ≈ 0.759–0.776; DES & KiDS Collaborations (2023) joint reanalysis — S₈ = 0.790 (+0.018/−0.014); Tristram, M. et al. (2024, Planck PR4) — S₈ = 0.819 ± 0.014.
- Lue, A., Wang, L. & Kamionkowski, M. (1999), PRL 83, 1506 — CMB EB signature of birefringence. Minami, Y. et al. (2019), PTEP 083E02; Minami, Y. & Komatsu, E. (2020), PRL 125, 221301 — foreground-broken α/β separation, β = 0.35 ± 0.14°. Diego-Palazuelos, P. et al. (2022), PRL 128, 091302 — Planck PR4, β = 0.30 ± 0.11°, significance withheld. Eskilt, J. R. & Komatsu, E. (2022), PRD 106, 063503 — WMAP+Planck, β = 0.342 (+0.094/−0.091)°. Eskilt, J. R. et al. (2023) — robustness vs instrument systematics, sensitivity to foreground EB. Eskilt, J. R. (2026), arXiv:2608.06480 — joint ACT DR6 + Planck PR4, β = 0.277 ± 0.057° (4.8σ at face-value priors; 0.236 ± 0.067° dust-mitigated; 0.442 ± 0.098° priors removed). Differential-calibration consistency test (2026) — χ² = 8.18/7 dof on relative α pattern; common mode unconstrained.
- Minami, Y. & Komatsu, E. (2020) — LiteBIRD forecasts σ(β) ≈ 0.06–0.1°. Zhai, S. et al. (2022), MNRAS 520, 3298 — reionisation/recombination Δβ to ~0.05° (0.02–0.03° delensed), calibration-independent. Nakatsuka, H. et al. — birefringence tomography.
- Chen, L., Huang, Q.-G. & Wang, K. (2019), JCAP 02, 028 — Planck 2018 distance priors (R, ℓ_A, ω_b h²). Pedrotti, D., Giarè, W., Cheng, H. & Di Valentino, E. (2026), "When, Why, and How CMB Compression Fails" — validity class of compressed likelihoods; failure under modified dark-matter evolution.
- Project-internal: PhD-2 Study 07 (birefringence status, R3 band derivation from β₃ = 11/200); PhD-2 Study 08 (computational stack, Q(a) implementation path, SBI exclusion); Algorithm v2 record (28-point compressed scores: CPL 29.8, framework-lineage 34.7–35.3, ΛCDM 57.0, k = 3).
