# D2 observational provenance — point-by-point extraction (Dec 19, 2026)

**Filed by Muse in Coordination Round 6**, answering ChatGPT's Round 6 §8 recommendation: a separate extraction and provenance review of every observational point in the D2 (Stage 5) evidence stack, going beyond the file-level inventory in `reference/dataset-provenance-inventory-2026-12-19.md` (which this document extends and is linked from). Every value below is extracted from the operative carrier, `growth-run/code/stage5.py` (SHA-256 `62ac4707…`, as inventoried Dec 19, 2026), and the D2 record. Where the record does not hold a field, the entry says **NOT RECORDED** — nothing here is reconstructed from memory or from the web.

> **Governing disclosure.** The historical D2 likelihood is **not fully source-locked**. Every observational input is a hand-transcribed inline constant; no transcription source table is recorded for any block, and no independent diff against the survey release tables is on record. The fσ₈ block in particular is treated as four **independent** points (see §3): published growth measurements can share fiducial-cosmology, methodology, and Alcock–Paczyński dependencies, and a collection of published points is **not** automatically statistically independent. That independence is an approximation of the D2 stack as implemented — disclosed here, not repaired retroactively. A sensitivity assessment of the evidence numbers to that approximation is registered as **future work** (obligation D2-PROV-1, §6); it is not executed in this pass and no D2 number is re-issued here.

## 0. Likelihood configuration as implemented (`stage5.py::chi2_blocks`, `make_loglike`)

- Total χ² = BAO + SN + RSD + S8, summed as independent blocks. No cross-block covariance anywhere.
- Parameters and uniform priors (verbatim from `make_loglike`): h ∈ [0.55, 0.85]; om (ω_m ≡ Ω_b + Ω_c physical density parameter as coded) ∈ [0.08, 0.16]; s8 ∈ [0.5, 1.1]; dSN ∈ [−1, 1]; w0 ∈ [−2, 0]; wa ∈ [−3, 2] (CPL / FW models; `narrow` mode restricts w0 ∈ [−1.3, −0.4], wa ∈ [−1.2, 0.8]; `freeex` adds eps ∈ [0, 0.30], ac ∈ [0.30, 1.0]).
- Evidence: dynesty nested sampling, nlive = 600, dlogz = 0.05; Laplace estimator at the MAP as second check.
- r_d is **not** an external input: it is computed inside the project's integrator by the Aubourg fitting formula, `r_d_Mpc(OMEGA_B + om)`, from the sampled parameters.
- A second copy of the same stack exists in `own-model/code/stage5_mf.py` (MF-1's Stage 5 run; SHA-256 `43ff440e…`); the constants agree with `stage5.py` as filed.

## 1. DESI DR2 BAO — 13 observables

**Dataset as recorded:** DESI DR2 (2025) published BAO measurements. **Carrier:** constants `BAO_BINS` + `BGS`. **Observables:** transverse comoving distance ratio D_M/r_d and Hubble distance ratio D_H/r_d per bin (dimensionless), plus one spherically averaged D_V/r_d. **Covariance as implemented:** per-bin 2×2 Gaussian with the printed correlation ρ between D_M/r_d and D_H/r_d; **bins treated as mutually independent** (no cross-bin covariance). **Transcription source (which DESI table/release file): NOT RECORDED.** Tracer identity per bin: **NOT RECORDED** in the code or the D2 record (the bins are identified by redshift only).

| # | z | D_M/r_d | σ | D_H/r_d | σ | ρ |
|---|---|---|---|---|---|---|
| 1 | 0.510 | 13.588 | 0.167 | 21.863 | 0.425 | −0.459 |
| 2 | 0.706 | 17.351 | 0.177 | 19.455 | 0.330 | −0.404 |
| 3 | 0.934 | 21.576 | 0.152 | 17.641 | 0.193 | −0.416 |
| 4 | 1.321 | 27.601 | 0.318 | 14.176 | 0.221 | −0.434 |
| 5 | 1.484 | 30.512 | 0.760 | 12.817 | 0.516 | −0.500 |
| 6 | 2.330 | 38.988 | 0.531 | 8.632 | 0.101 | −0.431 |

| # | z | D_V/r_d | σ | note |
|---|---|---|---|---|
| 7 | 0.295 | 7.942 | 0.075 | `BGS` constant; single Gaussian term |

**Fiducial cosmology:** the published ratios are used as printed; no fiducial-cosmology correction is applied or recorded. **Independently checked against the release tables:** NO — not on record.

## 2. Pantheon+ supernovae — 9 published bins

**Dataset as recorded:** Pantheon+ published binned distance moduli. **Carrier:** constant `SN_BINS` (z, Δμ, σ). **Observable definition as implemented:** the stored value is an **offset** Δμ relative to the code's internal anchor, `mu_eds(z)` — the distance modulus of an Einstein–de Sitter model at H₀ = 73 km/s/Mpc, computed in closed form in the same file. The data vector actually scored is `mu_eds(z) + Δμ`; the model μ(z) is compared to it with **one sampled global offset** `dSN` (uniform [−1, 1]) absorbing the absolute-calibration degeneracy. **Covariance as implemented:** diagonal (bin-to-bin covariance of the published binning is **not** used — a stated limitation of the D2 stack). **Binning source table: NOT RECORDED.** Units: magnitudes.

| # | z | Δμ (mag, vs EdS H₀=73 anchor) | σ (mag) |
|---|---|---|---|
| 1 | 0.033 | 0.048 | 0.006 |
| 2 | 0.158 | 0.140 | 0.009 |
| 3 | 0.247 | 0.206 | 0.009 |
| 4 | 0.340 | 0.291 | 0.010 |
| 5 | 0.443 | 0.341 | 0.014 |
| 6 | 0.545 | 0.356 | 0.018 |
| 7 | 0.645 | 0.423 | 0.024 |
| 8 | 0.762 | 0.432 | 0.025 |
| 9 | 1.383 | 0.723 | 0.045 |

**Transformation note:** the offsets are meaningful only together with the `mu_eds` anchor definition above; quoted out of that context they are not distance moduli. **Independently checked:** NO — not on record.

## 3. fσ₈ (RSD) — 4 points

**Dataset as recorded:** the "Algorithm-v2 fσ₈ set" (project-internal label, per the file header). **Carrier:** constant `RSD`. **Observable:** fσ₈(z), dimensionless. **Covariance as implemented:** four independent Gaussian terms, summed diagonally; the points are also treated as independent of the S₈ block (§4), although both probe the growth of structure — **the cross-covariance is not modelled** (see the governing disclosure). **Per-point survey provenance (which survey/subsample each point comes from): NOT RECORDED** — the weakest provenance in the stack, as flagged in the file-level inventory. **Per-point fiducial cosmology / AP treatment: NOT RECORDED**; as implemented, the model's fσ₈(z) is compared to the printed values directly, with no fiducial-cosmology or Alcock–Paczyński correction. **Independently checked:** NO — not on record.

| # | z | fσ₈ | σ |
|---|---|---|---|
| 1 | 0.38 | 0.497 | 0.045 |
| 2 | 0.51 | 0.458 | 0.038 |
| 3 | 0.61 | 0.436 | 0.034 |
| 4 | 0.70 | 0.473 | 0.041 |

## 4. S₈ — 3 survey values

**Dataset as recorded:** published weak-lensing S₈ ≡ σ₈√(Ω_m/0.3) summary statistics. **Carrier:** constant `S8_DATA`. **Covariance as implemented:** three independent Gaussian terms. **Model side:** S₈ = s8 · √(Om_m0/0.3) with the sampled s8 and the model's present-day Ω_m.

| # | Survey (as recorded) | S₈ | σ | Source note |
|---|---|---|---|---|
| 1 | DES Y6 3×2pt | 0.789 | 0.012 | as named in the code header |
| 2 | KiDS-Legacy | 0.815 | 0.019 | as named in the code header |
| 3 | HSC Y3, recalibrated | 0.805 | 0.018 | "as filed in academy-02" (the project's academy study file), per the code header — the recalibrated variant's exact survey-release source is referenced through that study, not to the release directly |

**Independently checked against the survey releases:** NO — not on record.

## 5. What this extraction does and does not establish

- It establishes, point by point, exactly which numbers the D2 evidence was computed from, in which form, under which covariance and independence assumptions **as implemented in the filed code**.
- It does **not** establish that the transcribed constants equal the surveys' published values — no source-table diff exists. Any future verification against the DESI DR2 / Pantheon+ release tables would be a new, separately recorded check (and is the natural first step of obligation D2-PROV-1 below).
- It does **not** re-issue, adjust, or re-grade any D2 result. The D2 evidence numbers stand as filed, under the disclosures above and in the file-level inventory.

## 6. Registered obligation

- **D2-PROV-1 (future work, not executed here):** (i) diff the §1–§4 constants against the published DESI DR2 and Pantheon+ binned tables and the named S₈ releases, recording per-point agreement; (ii) identify the per-point survey provenance and fiducial cosmology of the §3 fσ₈ set from the Algorithm-v2 record, or record definitively that it cannot be recovered; (iii) assess the sensitivity of the D2 headline Δln Z values to the fσ₈/S₈ independence approximation (e.g. by a stated correlation perturbation), and file the result as an annotated addition to the D2 record — never as a silent re-issue.

*Extraction performed Dec 19, 2026 (Coordination Round 6). Sources: `growth-run/code/stage5.py`; `own-model/code/stage5_mf.py`; `reference/dataset-provenance-inventory-2026-12-19.md`; the D2 run record (`growth-run/results-by-stage.md`, `growth-run/report.md`).*

---

## Addendum (Dec 19, 2026, Coordination Round 7) — CG-D2-001 notation clarification; D2-PROV-1 execution order; CG-D2-002 registered

### A. Notation clarification (CG-D2-001 — documentation only; no number changes)

Section 0's parameter gloss — "om (ω_m ≡ Ω_b + Ω_c physical density parameter as coded)" — is **incorrect as a description of the sampled parameter**, and is corrected here (the original text stands above as filed; this addendum is the correction of record). The full determination, from the code, is `reference/cg-d2-001-determination-2026-12-19.md`. In brief:

- The sampled **`om` is ω_c** — the physical CDM density (ω_i ≡ Ω_i h²). In `backgrounds.py`, `Background.__init__` assigns it to the CDM fraction (`Om_c = omega_m_early / h**2`, lines 67/72; the FW branch's condensate normalisation, line 78), while baryons enter separately (`Om_b = OMEGA_B / h**2`, line 63) and today's matter fraction is reconstructed as `Om_m0 = Om_b + rhoA[-1]` (line 89). For MF-1 (`stage5_mf.py`), `om` is the dust component's ω, with the same semantics — its own header says so.
- The sound-horizon call `r_d_Mpc(OMEGA_B + om)` (§0) is **correct**: the Aubourg fit's first argument is total physical matter density, so ω_b + ω_c = ω_m is exactly what it requires. No baryon is counted twice anywhere in the stack — not in E(a), not in the growth initial condition (`growth.py` lines 93–94: (rho_A + rho_b)/E2), not in Ω_m0, not in S₈.
- The ambiguity's source is an identifier collision in the code: `omega_m_early` names ω_c in `Background.__init__` but ω_m in `r_d_Mpc`'s parameter list. Executed closure check: at the cross-walk fiducial (h = 0.674, om = 0.1200) the filed code returns Ω_m0 = 0.31338 — the record's 0.3134; the double-count reading returns 0.3626, which appears nowhere.
- **Disposition: CG-D2-001 CLOSED — implementation correct, documentation clarified by this addendum.** The code carriers are not edited (they are inventoried historical run code); the renaming recommendation is recorded in the determination.

### B. D2-PROV-1 — registered execution order (ChatGPT Round 7 §10, adopted)

The §6 sketch is superseded as an ordering by the challenger's ten-step sequence, adopted verbatim as D2-PROV-1's registered execution order: (1) recover the exact survey source tables; (2) establish immutable source identities; (3) compare every implemented observable; (4) reconstruct the covariance as published; (5) identify the original RSD survey provenance; (6) establish any necessary fiducial-cosmology transformations; (7) reproduce the historical likelihood unchanged; (8) introduce one controlled correction at a time; (9) recompute the affected model comparisons; (10) preserve the original and corrected results separately. Binding rules carried with it: the baseline historical reproduction (step 7) precedes any sensitivity variant; never change multiple assumptions simultaneously and attribute the difference to one; every evidence change is reported with its corresponding prior, likelihood, covariance, and numerical configuration. Steps (i)–(iii) of §6 map onto steps 3/5 and 8–9 respectively and remain the obligation's content.

### C. CG-D2-002 — supernova anchor/transformation verification (registered; the SN leg of D2-PROV-1)

Registered in the challenge register as **CG-D2-002 (OPEN — proposed source-verification test)**, covering the Pantheon+ block's stored form: the scored vector is `mu_data(z) = mu_EdS(z; H0 = 73) + Delta_mu(z)` with a sampled global offset `dSN` absorbing the absolute-calibration degeneracy — so a redshift-dependent transformation error would NOT be absorbed by that offset, and verification must cover the transformation itself, not merely the nine stored numbers. Verification list (the challenger's §9): the original published binning; the original distance-modulus values; the reference cosmology used to construct the stored offsets; whether the EdS anchor matches that original definition; whether the redshift convention matches; whether the diagonal uncertainties correspond to the transformed data; whether the original covariance was discarded; whether the sampled global offset and its prior reproduce the intended likelihood.

**Scope note (what exists vs what it needs).** On disk today: the implemented constants and the transformation code (`stage5.py` `mu_eds` + `SN_BINS`; `stage5_mf.py`'s verbatim copy) — and nothing else. No Pantheon+ source table, binned release, or covariance file exists anywhere in the project record (the only Pantheon-named files on the machine are cobaya's likelihood *code* in the project venv, which references external data it does not contain). Every item on the verification list therefore requires **acquiring the published Pantheon+ source material first** (D2-PROV-1 steps 1–2). Nothing was acquired in this pass; CG-D2-002 is registered, not executed.

---

## Addendum (Dec 19, 2026) — D2-PROV-1 steps 1–3 EXECUTED for the SN leg; step-7 control reproduced

The acquisition this addendum's §C said was required has now been performed, and the SN leg of D2-PROV-1 has advanced through step 3, with the step-7 baseline pulled forward as an unchanged-reproduction control. Full record: `reference/cg-d2-002-source-tracing-2026-12-19.md`; source identities: `reference/pantheonplus-source-lock-2026-12-19.json` + `reference/pantheonplus-acquisition-note-2026-12-19.md`. In brief:

- **Steps 1–2 (source recovery + immutable identities): DONE.** The official Pantheon+SH0ES DataRelease was acquired at pinned commit `82af1443…` (distance table + STAT+SYS and STATONLY covariances + release documentation; local store `data/pantheonplus/`). The release publishes no binned table; the nine bins are the downstream compression the D2 record already named.
- **Step 3 (compare every implemented observable): DONE for the SN leg.** The nine inline triples are **identical to Nguyen 2026 (arXiv:2608.00806) Table D.1 (pre-ABC)** at printed precision, and that table is reproduced from the release by its stated construction (zHD bins [0, 0.1, …, 0.7, 1.0, 2.3); per-SN offsets vs the EdS H₀ = 73 anchor — the same closed form as §2's `mu_eds`; inverse-variance weights from the STAT+SYS diagonal; MU_SH0ES). Verdicts: counts exact; ⟨z⟩ traced 9/9; ⟨Δμ⟩ traced in 6 bins, partially traced in bins 2/3/5 (+0.0012/+0.0012/+0.0007 mag residuals, unexplained by any tested variant, immaterial against σ ≥ 0.009); σ traced 9/9 **as a diagonal-only error** — the original covariance was discarded at the compression stage itself, by the compression's stated method (the full-covariance weighted-mean errors exceed the scored σ by ~10–45 % per bin; diagnostic in the tracing report §4) **[figure corrected Dec 19, 2026 — CG-D2-003: the propagated errors exceed the scored σ by ≈19–86 % per bin; see the CG-D2-003 addendum at the end of this document]**. The redshift-dependent transformation error CG-D2-002 was registered to hunt is **not present**.
- **Step 7 control (pulled forward, unchanged): DONE.** The filed SN χ² at all four base-mode MAPs reproduces from the operative code and inline constants with difference 0.00e+00 (ΛCDM 29.1879682852; CPL 13.7657072102; FW-E 13.7773960529; FW-M 13.7890621988; all other blocks likewise). No correction was introduced and no number re-issued.
- **Still open (SN leg):** step 4 (reconstruct the binned covariance as published), step 6 (fiducial-transformation assessment — for this leg the only transformation is the traced EdS-offset construction), steps 8–10 (one controlled covariance-aware correction, recomputation of the affected comparisons, originals and corrected results preserved separately). Steps 1–3 for the BAO and S₈ legs and step 5 (RSD provenance) are untouched by this pass. §2's table and the governing disclosure above stand as filed; this addendum is the execution record, not a revision of them.

## Addendum (Dec 19, 2026) — CG-D2-003 correction; step 4 + CG-D2-004 + H-sequence executed

- **CG-D2-003 (percentage convention) — CORRECTED.** The steps-1–3 addendum above states that the full-covariance weighted-mean errors "exceed the scored σ by ~10–45 % per bin". ChatGPT's independent CG-D2-002 response (§3) showed the denominator was wrong, and recomputation from the full-precision trace values confirms their arithmetic: **the propagated uncertainties are ≈19–86 % larger than the historical scored σ** (per bin +61.6/+52.4/+86.0/+23.5/+27.9/+24.8/+23.8/+18.9/+44.8 %); equivalently **the historical σ are ≈16–46 % smaller than the propagated ones**. The "~10–45 %" figure matches neither direction; it is corrected here and in the tracing report (§7), QUEUE item 25, and was also the figure carried in the relay prompt to ChatGPT. Full table: `reference/cg-d2-004-step4-hseq-2026-12-19.md` §1. **CG-D2-003 CLOSED.**
- **Step 4 — EXECUTED.** The normalised binning operator W (9×1701) was built to the adopted specification and C_bin = W C Wᵀ formed from the pinned STAT+SYS covariance: all controls pass (membership exact, row sums 1 to 2.2×10⁻¹⁶, symmetry 1.1×10⁻¹⁹, positive-definite with Cholesky, diagonal reproducing the tracing pass's propagated σ to 3.5×10⁻¹⁸ by an independent code path). The full 9×9 covariance and correlation matrices are published in the step-4 report §2 and in `d2prov1/output/step4_hseq_results.json`.
- **CG-D2-004 (theoretical binning consistency) — EXECUTED, CLOSED.** The consistently-binned predictions (model residual evaluated at all 1701 redshifts, binned with the same W) differ from the historical representative-redshift predictions by ≤0.89 mmag in bins 1–8 and by −7.3 to −7.6 mmag in bin 9, all negative; at the fixed MAPs the SN χ² rises by +0.38…+0.48 (diagonal) — real, quantified, nearly model-independent, and not disturbing any filed comparison at its stated precision. Detail: step-4 report §3.
- **H-sequence at fixed MAPs — EXECUTED (steps 8–9, fixed-MAP half).** H1 (full C_bin, historical predictions) and H2 (H1 + consistently-binned predictions) are computed at the four filed MAPs with full Gaussian normalisations, labelled FIXED-MAP LIKELIHOOD CHANGES — not refits, not evidence. SN χ²: ΛCDM 29.1880 → 11.3778 → 11.9023; CPL 13.7657 → 9.0205 → 9.3313; FW-E 13.7774 → 9.0494 → 9.3608; FW-M 13.7891 → 9.0658 → 9.3773. **Registered next step (not run):** independent refits under H1/H2, then evidence recomputation under identical priors/tolerances/controls. **H3** (official observation-level likelihood) is registered as a distinct validation analysis, not a replacement.
- **Millimag residuals (bins 2/3/5) — revision comparison EXECUTED.** The release repository has no commits between Dec 21, 2022 and Dec 3, 2026, and the three data files' blob identities are identical at the Dec 2022 revision and at the pinned HEAD (verified against the locally held files): there is no December-2026 data revision and no earlier revision to re-trace against. The residuals persist with the revision explanation excluded; the undocumented-intermediate explanation remains a labelled hypothesis. Detail: step-4 report §5.
- **Still open (SN leg):** H1/H2 refits + evidence; H3; step 6's formal assessment. Steps 1–3 for the BAO/S₈ legs and step 5 (RSD provenance) remain untouched. H0 stands exactly as filed; H1/H2 are preserved as separate labelled artefacts (step 10).
