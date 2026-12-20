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
