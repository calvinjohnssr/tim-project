# Dataset provenance inventory — D2 and D3 stacks (Dec 19, 2026)

**Filed by Muse in Coordination Round 5**, answering ChatGPT's Round 5 §11 recommendation: a *retrospective* provenance inventory for the datasets behind the D2 (Stage 5) evidence numbers and the D3 (full-Planck) programme, compiled **without retroactively claiming that historical acquisition was locked**. Linked from Master Research Plan Amendment 3.

> **Caveat that governs every row below.** A hash computed today identifies today's file. It does **not** independently establish that the same bytes were used in an earlier execution, unless the historical run recorded or otherwise preserved that identity. No D2 or D3 run recorded dataset hashes at execution time; every "current SHA-256" in this inventory was computed on **2026-12-19** for this inventory. Where the original acquisition identity cannot be established, the row says so.

## A. D2 evidence stack (Stage 5 — growth run + MF-1)

The D2 stack carries **no dataset files at all**: every observational input is an **inline constant** transcribed into the likelihood code. The "dataset" for provenance purposes is therefore the code file itself; its current hash identifies the exact constants as they stand today. Whether the constants are byte-identical to those in force at the Dec 17, 2026 Stage 5 executions is **not independently established** (no execution-time hash was recorded); the files are under the project's own change discipline and no edit to them is recorded after the runs, but that is a process statement, not a proof.

### A1. DESI DR2 BAO (13 observables)
- **Carrier:** `growth-run/code/stage5.py` — constants `BAO_BINS` (6 bins: z, D_M/r_d, σ, D_H/r_d, σ, correlation) + `BGS` (z = 0.295, D_V/r_d = 7.942 ± 0.075); per-bin 2×2 covariances built from the printed correlations.
- **File identity (today):** `growth-run/code/stage5.py`, 9,812 bytes, SHA-256 `62ac470713a27f066bc3d1779fb723d503687acce272d40e353d06e2af7d5219`.
- **Acquisition source as recorded:** DESI DR2 (2025) published BAO measurements, transcribed by hand into the code; the transcription source (which table/release file) is **not recorded**.
- **Known version:** DESI DR2. **Original acquisition hash:** NOT RECORDED (no file was ever acquired).
- **Likelihood configuration:** Gaussian per bin with the printed 2×2 covariance; r_d from the Aubourg fitting formula inside the project's integrator (no external r_d input).
- **Unresolved provenance uncertainty:** transcription fidelity rests on the code as filed; no independent diff against the DESI DR2 release tables is on record.

### A2. Pantheon+ supernovae (9 published bins)
- **Carrier:** `growth-run/code/stage5.py` — constant `SN_BINS` (9 rows: z, Δμ offset, σ), used diagonally with one sampled offset parameter (`dSN`).
- **File identity (today):** as A1 (same file).
- **Acquisition source as recorded:** Pantheon+ published binned distance moduli, as offsets relative to the code's internal EdS (H₀ = 73) anchor (`mu_eds` in the same file). The binning source table is **not recorded**.
- **Known version:** Pantheon+ (binned release, unspecified). **Original acquisition hash:** NOT RECORDED.
- **Likelihood configuration:** diagonal Gaussian; the full Pantheon+ covariance is **not** used — a stated limitation of the D2 stack, carried in every D2 product.
- **Unresolved provenance uncertainty:** as A1; additionally the bin provenance (which published binning) is unspecified in the record.

### A3. fσ₈ / RSD (4 points)
- **Carrier:** `growth-run/code/stage5.py` — constant `RSD` (z = 0.38/0.51/0.61/0.70 with fσ₈ and σ as printed).
- **File identity (today):** as A1.
- **Acquisition source as recorded:** the "Algorithm-v2 fσ₈ set" (project-internal label, per the file header); the per-point survey provenance (BOSS/eBOSS subsamples) is **not itemised** in the record.
- **Known version:** not recorded per point. **Original acquisition hash:** NOT RECORDED.
- **Likelihood configuration:** diagonal Gaussian, 4 points.
- **Unresolved provenance uncertainty:** per-point source identification is the weakest in the stack; flagged here, not repaired retroactively.

### A4. S₈ (3 values)
- **Carrier:** `growth-run/code/stage5.py` — constant `S8_DATA`; MF-1's copy in `own-model/code/stage5_mf.py`.
- **File identity (today):** `stage5.py` as A1; `own-model/code/stage5_mf.py`, 8,388 bytes, SHA-256 `43ff440e78910f3e92ad8417b0e6e8602e49d11c666c18292c383c404753cacc`.
- **Acquisition source as recorded:** DES Y6 3×2pt S₈ = 0.789 ± 0.012; KiDS-Legacy 0.815 ± 0.019; HSC Y3 (recalibrated) 0.805 ± 0.018 — "as filed in academy-02" per the code header.
- **Known version:** as named per survey. **Original acquisition hash:** NOT RECORDED (published summary statistics, not files).
- **Likelihood configuration:** three independent Gaussian terms.
- **Unresolved provenance uncertainty:** the HSC Y3 "recalibrated" variant's exact source is referenced through the academy's study file, not to the survey release directly.

### A5. D2 Planck leg (point evaluations only — NOT part of the evidence stack)
- **Carrier/configuration:** `growth-run/code/planck_test.py` (779 bytes, SHA-256 `a49c2cf5d16aaff962e2ec649e4ab8233829824635a77f75bacb1444202a2b58`) — cobaya model with the **same plik_lite stack as D3** (§B) at fiducial points; used for the D2 reports' Planck point evaluations and the KAT-1 pre-check. The Stage 5 evidence itself contains **no Planck likelihood** (audit dossier, Dec 18, 2026).
- **Data files:** §B rows B1–B3.

## B. D3 stack (full-Planck evidence, in progress)

Configuration carriers: `d3/code/stageC.py` (7,028 bytes, SHA-256 `2ca59b7cdcdbdaff552a564599ff055af0510e02d69db0ab3c2b299e1e535cf4`) and `d3/code/emu_common.py` (2,004 bytes, SHA-256 `4d64aa1925a22999a2d2b7496b32effe8eb5c8e606853b68b9e528eb606a354b`). Likelihoods, via cobaya **3.6.2** with `packages_path = growth-run/cobaya_packages`: `planck_2018_highl_plik.TTTEEE_lite` + `planck_2018_lowl.TT` + `planck_2018_lowl.EE`; **A_planck fixed = 1.0** (all D3 evidence is conditional on this); **lensing likelihood excluded**. Every D3 product labels the stack "nuisance-marginalised plik (plik_lite)".

### B1. plik_lite (Planck 2018 high-ℓ, nuisance-marginalised)
- **File identity (today):** directory `growth-run/cobaya_packages/data/planck_2018/baseline/plc_3.0/hi_l/plik_lite/plik_lite_v22_TTTEEE.clik` — 12 files, 3,542,337 bytes total; tree SHA-256 (sorted per-file digests, hashed) `1543c142fa5519ec50899f7dbdd8a4ad1433689c4c9c9f20bbf3b1011dea9507`. Principal payloads: `clik/lkl_0/_external/c_matrix_plik_v22.dat` (3,006,160 bytes, SHA-256 begins `ad90378c50bd6784`) and `cl_cmb_plik_v22.dat` (37,393 bytes, begins `dac0d9d493213e77`).
- **Acquisition source as recorded:** installed by cobaya's package manager from the Planck Legacy Archive PLC 3.0 baseline (plik_lite v22); the download event itself is **not logged** in the project record.
- **Known version:** plik_lite **v22**, PLC 3.0. **Original acquisition hash:** NOT RECORDED.
- **Unresolved provenance uncertainty:** today's tree hash identifies the installed tree as of this inventory; identity with the tree in place when Stage B/C executions began is plausible (no reinstall is recorded) but **not proven**.

### B2. lowl.TT (Planck 2018 low-ℓ temperature, cobaya-native)
- **File identity (today):** directory `growth-run/cobaya_packages/data/planck_2018_lowT_native` — 6 files, 14,160,810 bytes; tree SHA-256 `35b8dc6ff83cec7ac6c71be72a10da20fd01643d5809e7b0df4fc5a92b51dbb9`; `version.dat` reads `v1`.
- **Acquisition source as recorded:** cobaya package installation (Planck 2018 low-ℓ TT native data). Download event not logged.
- **Known version:** v1 (per `version.dat`). **Original acquisition hash:** NOT RECORDED.
- **Unresolved provenance uncertainty:** as B1.

### B3. lowl.EE (Planck 2018 low-ℓ polarisation, cobaya-native)
- **File identity (today):** directory `growth-run/cobaya_packages/data/planck_2018_lowE_native` — 2 files, 2,187,002 bytes; tree SHA-256 `e62b1aa0b28aa59fcb5ae00701d66e4b75a8c32a2d46c69ae2d177865c7faef0`; `version.dat` reads `v1`.
- **Acquisition source as recorded:** cobaya package installation. Download event not logged.
- **Known version:** v1. **Original acquisition hash:** NOT RECORDED.
- **Unresolved provenance uncertainty:** as B1.

## C. Standing consequences

1. **No row in this inventory satisfies the P5/SOURCES-style lock standard.** That standard binds *future* acquisitions (Master Plan Amendment 1); this inventory is the retrospective record ChatGPT's Round 5 §11 asked for, and it claims nothing more.
2. The D2 numbers' reproducibility rests on the code files (A1–A4) as they stand; any future edit to `stage5.py` / `stage5_mf.py` changes the dataset, and the change discipline (dated, annotated, never silent) is the only guard until a lock file exists.
3. For D3, the tree hashes above are now the reference identity for the installed Planck data: a future Stage C/D verification can re-hash and compare — the first point in the programme where a dataset identity *can* be checked against a recorded value.

## Addendum (Dec 19, 2026, coordination round 6) — point-by-point extraction

The per-point extraction ChatGPT's Round 6 §8 asked for is filed at `reference/d2-observational-provenance-2026-12-19.md`: every observational point in the D2 stack (13 BAO observables, 9 Pantheon+ bins, 4 fσ₈ points, 3 S₈ values) with redshift, observable definition, value, uncertainty, covariance treatment **as implemented**, transformations, and source-check status — including the fields the record does not hold (per-point fσ₈ survey provenance and fiducial cosmology: NOT RECORDED), the governing disclosure that the historical D2 likelihood is not fully source-locked and treats the fσ₈ points as independent, and the registered future-work obligation D2-PROV-1 (source-table diff + independence-sensitivity assessment). This inventory remains the file-level record; the extraction is the point-level record. Neither re-issues any D2 number.
