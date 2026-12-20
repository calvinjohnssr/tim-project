# R4-P1 Frozen Scientific Reproduction Package — Manifest

**Frozen:** December 20, 2026, 07:31 CST (America/Chicago). **Purpose:** the frozen input package for R4-P1, the SPARC rotation-curve explorer (Six-Round Development Directive, Workstream E), assembled from the two filed passes — the SPARC three-galaxy run (Dec 19, 2026; `~/workspace/friend-paper-run-sparc/`) and the NGC 2841 examination (Dec 19, 2026; `~/workspace/friend-paper-ngc2841-examination/`). Every copied file is byte-exact: SHA-256 of each copy was compared against its source-pass original at freeze time and all match (see `manifest.json`).

**Evidentiary scope — read first.** Reproduction from this package establishes reproducibility of the *filed analysis from its extracted inputs*. It does **not** establish independent end-to-end verification of the upstream catalogue acquisition and extraction, because level (a) below is missing. These are distinct evidentiary levels (per ChatGPT's R4-P1 §3, adopted Dec 20, 2026).

---

## (a) Original upstream observational catalogue files — NOT RETAINED

The upstream source is the SPARC mass-model table: Lelli, McGaugh & Schombert 2016, AJ 152, 157, file `MassModels_Lelli2016c.mrt`, published at astroweb.cwru.edu/SPARC (now astroweb.case.edu/SPARC).

**The filed passes did not retain that file.** The SPARC pass's run record states: the CWRU server refused direct download from this machine (curl exit 52); the rows used were taken from the project's earlier fetch of the published file (crawled copy, 2026-12-16) and transcribed into the extracted dataset at level (b), spot-checked against the printed table structure. The only upstream-named artefact in the pass folder is `data/mm.mrt`, whose entire content is the 14-byte body `404: Not Found` — the residue of a failed download attempt. It is copied into this package at `upstream/mm.mrt` as documentary evidence of that failed retrieval, clearly labelled: **it is not data**.

Consequence, stated plainly: no claim in the explorer or its acceptance process may present this package as containing the original SPARC catalogue. A separate reacquisition attempt and comparison is recorded outside this package in `reference/r4-p1-upstream-comparison-2026-12-20.md`; nothing reacquired is ever substituted into this frozen package.

## (b) Extracted observational datasets

| File | Content |
|---|---|
| `data/sparc_3gal.csv` | The per-point dataset both passes actually used: 105 rows (DDO 154: 12, NGC 3198: 43, NGC 2841: 50). Columns: galaxy ID, D (Mpc), R (kpc), V_obs (km/s), e_Vobs (km/s), V_gas (km/s), V_disk (km/s, tabulated at Υ = 1), V_bul (km/s, tabulated at Υ = 1). V_gas includes the 1.33 helium factor (table note 2); V_disk/V_bul are for Υ = 1 M☉/L☉ at [3.6 µm] (table note 3). Header lines in the file carry this provenance. |

This is a *transcribed extract* of the published table for three galaxies, not the catalogue itself (see (a)). The examination pass used this same file (its code reads it from the SPARC pass folder); no second dataset exists.

## (c) Transformation / extraction code

**None exists in either pass.** The transcription from the project's fetched copy of the published table into `data/sparc_3gal.csv` was performed without a filed extraction script (per the SPARC run record: rows "taken from the project's fetch … and transcribed; spot-checked against the printed table structure"). The only other scripts in the pass folders are `build_pdf.py` files — report-rendering tooling, not data transformation — and they are excluded from this package as non-scientific artefacts. This gap is recorded, not papered over: the extraction step of the filed analysis is not itself reproducible from filed code.

## (d) Scientific model code

| File | Role |
|---|---|
| `code/sparc_run.py` | The three-galaxy run: baryonic construction, the four laws as run (baryons-only, additive, RAR, BK), χ²/RMS/RAR-plane metrics, deep-MOND enclosed-mass ceiling, DDO 154 Υ sensitivity grid. Reads `data/sparc_3gal.csv` relative to its own location. |
| `code/examine_ngc2841.py` | The NGC 2841 examination: failure anatomy, distance / inclination / Υ / g† sensitivity grids, subset tests, Li+2018 combined point, three-galaxy regime comparison; writes the per-point CSV. **Note:** as filed, it reads the dataset from the sibling SPARC pass folder via a hard-coded relative path (`../../friend-paper-run-sparc/data/sparc_3gal.csv` from its original location); inside this package that path does not resolve, so the reproduction check ran it in a mirror layout pointing at the package's copied dataset (see `REPRODUCTION-CHECK.md`). The file itself is unmodified. |

## (e) Derived numerical results

| File | Content |
|---|---|
| `output/sparc_results.json` | Full output of the three-galaxy run: per-galaxy, per-law χ², χ²_red (= χ²/N), RMS and max \|residual\| (km/s), RAR-plane scatter (dex); outermost-point ceilings; pooled 105-point RAR-plane scatter; DDO 154 baryons-only χ²_red vs Υ_disk grid. |
| `output/sparc_err.txt` | The run's stderr capture — empty (0 bytes) as filed. |
| `output/ngc2841_examination.json` | Full examination output: per-point anatomy, radial bands, distance/inclination/Υ grids, best-fit Υ solve, ceiling scale solve, Li+2018 point, subsets, g† = 1.44×10⁻¹⁰ edge, regime comparison, scenario summary. |
| `output/ngc2841_perpoint.csv` | Per-point table for NGC 2841 (51 lines: header + 50 points): R, V_obs, e_V, V_bar, g_bar, model velocities and RAR residuals per law, deep-MOND ceiling where applicable. |

## (f) Published reproduction targets

RAR law, fiducial inputs as filed (fiducial-parameters.md), RMS of velocity residuals as the code computes it:

| Galaxy | Target RMS (km/s) | Unrounded filed value (km/s) |
|---|---|---|
| DDO 154 | **4.43** | 4.4326817589800145 |
| NGC 3198 | **10.91** | 10.90540187957308 |
| NGC 2841 | **55.51** | 55.50775007231856 |

These are reproduction targets for the filed analysis — Muse-supplied values from the filed output, not independently recomputed results (ChatGPT's R4-P1 §4, adopted). The NGC 2841 value is an *unfavourable* result and carries the anti-concealment rule: it must remain visible in the explorer at full presentation quality.

## Provenance documents (not copied; cited)

- `~/workspace/friend-paper-run-sparc/report.md` and `run-record.md` — the three-galaxy report and its run record (intake, handling flag, conventions, forensics on the screenshots' 249.5 figure).
- `~/workspace/friend-paper-ngc2841-examination/report.md` and `run-record.md` — the examination report (claim-by-claim verdicts) and its run record.
- Acceptance specification: `reference/coordination-response-six-round-execution-2026-12-20.md` §4 (R4-P1 requirements A–H as adopted).
