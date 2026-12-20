# Pantheon+ source acquisition note — D2-PROV-1 steps 1–2 (Dec 19, 2026)

**Filed by Muse** executing steps 1–2 of obligation **D2-PROV-1** for its supernova leg (**CG-D2-002**): recover the exact survey source tables and establish their immutable identities. Machine-readable companion: `reference/pantheonplus-source-lock-2026-12-19.json` (per-file SHA-256, git blob SHA-1, byte sizes). Local store: `~/workspace/tim-project/data/pantheonplus/` (data files are working material, not site content).

## 1. Source

- **Official source:** the Pantheon+SH0ES Data Release repository, **https://github.com/PantheonPlusSH0ES/DataRelease** — the release named by the Pantheon+ paper (Brout et al. 2022, arXiv:2202.04077) and the SH0ES paper (Riess et al. 2022, arXiv:2112.04510); the folder README inside the release names both papers as the source of the tables.
- **Revision acquired:** branch `main` at commit **`82af1443540fa9e046c317545c9b93cbbad573f8`** (2026-12-03). Files were fetched individually at that pinned commit; every downloaded byte size matches the Git tree listing at the same commit exactly. (The repository also carries later SH0ES-2025 material under `SH0ES_Data/`; nothing outside the Pantheon+ release files listed in the lock was acquired, and no mirror or third-party copy was used.)
- **Licence:** the repository carries **no LICENSE file** at the pinned commit (GitHub API licence field: null). The data are the published release tables of the two papers above; citation of those papers is the release's stated condition of use. No stronger licence claim is recorded.

## 2. What was acquired (the likelihood-relevant release files)

| File (repo path under `Pantheon+_Data/4_DISTANCES_AND_COVAR/`) | Bytes | SHA-256 (head) | Content |
|---|---|---|---|
| `Pantheon+SH0ES.dat` | 579,283 | `1cb0fc37…` | The distance table: 1,701 rows, one per light curve |
| `Pantheon+SH0ES_STAT+SYS.cov` | 33,284,960 | `abf806d9…` | Full statistical + systematic covariance |
| `Pantheon+SH0ES_STATONLY.cov` | 31,827,416 | `9f177129…` | Statistical-only covariance (acquired for weight-variant testing) |
| `README` | 4,056 | `e2b0d262…` | Release documentation and column definitions |

Plus the release's own CosmoSIS likelihood (`5_COSMOLOGY/cosmosis_likelihoods/Pantheon+SH0ES_cosmosis_likelihood.py`) and the two layout READMEs, as convention references. Full hashes and blob identities are in the lock file.

**No official binned product exists in the release.** The `5_COSMOLOGY` folder carries chains and likelihood code that consume the unbinned table + covariance; there is no published 9-bin (or any-bin) table in the release. The nine D2 bins are a downstream compression — published as Table D.1 of Nguyen 2026 (arXiv:2608.00806) — and are traced against the unbinned release in the companion report, `reference/cg-d2-002-source-tracing-2026-12-19.md`.

## 3. Table schema (`Pantheon+SH0ES.dat`)

Space-separated, header row, 1,701 data rows. Columns (release README definitions, abridged to the ones this project uses or records): `CID` (candidate ID), `IDSURVEY` (survey code), **`zHD`** (Hubble-diagram redshift, CMB- and peculiar-velocity-corrected), `zHDERR`, `zCMB` (CMB-frame redshift), `zCMBERR`, `zHEL` (heliocentric redshift), `zHELERR`, `m_b_corr` (Tripp-standardised magnitude), `m_b_corr_err_DIAG`, **`MU_SH0ES`** (distance modulus with the absolute magnitude set by the SH0ES 2021 Cepheid host distances), `MU_SH0ES_ERR_DIAG`, `CEPH_DIST`, `IS_CALIBRATOR`, `USED_IN_SH0ES_HF`, then the SALT2 fit parameters (`c`, `x1`, `mB`, `x0` and errors/covariances), sky and host columns, `VPEC`/`VPECERR`, `MWEBV`, host mass, fit-quality columns, and the bias-correction columns. The release README warns that the `*_ERR_DIAG` columns are for plotting only and cosmological fitting must use the full covariance — recorded here because the D2 compression's published errors are, by the compression's own construction, diagonal-derived (see the tracing report, §4).

## 4. Redshift conventions (as documented)

Three redshifts are carried per row. **zHD** — the Hubble-diagram redshift with CMB-frame and peculiar-velocity corrections applied — is the release's distance redshift: the compression paper's data statement specifies "Columns used: zHD, zHEL, MU_SH0ES" with "the comoving distance evaluated using Hubble-diagram redshift," its binning is defined on zHD intervals, and the release's own likelihood code follows the same convention. zCMB is the CMB-frame redshift before peculiar-velocity correction; zHEL is heliocentric. The tracing report tests the zCMB and zHEL variants numerically as falsification checks (both fail; §3 of that report).

## 5. Covariance (as documented, verified on disk)

- Format (release README): the first line gives N (= 1,701); the matrix then follows as N×N values read sequentially (row-major). Verified on disk: each acquired `.cov` file has 2,893,402 lines (the N line plus one value per line), and the values reshape to exactly 1701×1701.
- **Ordering:** matrix indices follow the row order of `Pantheon+SH0ES.dat`.
- **STAT+SYS** includes all systematic covariance between SNe and the Cepheid-host covariance; **STATONLY** carries the statistical distance uncertainties only, including intrinsic-scatter off-diagonal terms for the same SN observed by different surveys. Per-systematic group matrices exist in the release under `sytematic_groupings/` (not acquired; not needed for steps 1–3).

## 6. Status

Steps 1–2 of D2-PROV-1 are **executed for the SN leg** as of this note: source tables recovered from the official release, identities pinned in the lock file. Step 3 (comparison of every implemented observable) is executed in the tracing report. Steps 4–6 and 8–10 remain open and are listed there.

## 7. Licence and custody note (added Dec 19, 2026)

The release repository carries **no LICENSE file**. That absence is **not** a redistribution grant, and this project does not treat it as one. Accordingly: the acquired data files (`Pantheon+SH0ES.dat`, both `.cov` files, release READMEs, the CosmoSIS likelihood) are **held locally only** (`data/pantheonplus/`) and are **not published on the project websites or in the public repository**. What is published is limited to: the files' identities (names, sizes, SHA-256 and git blob SHA-1 hashes, in the lock file), schema and convention metadata, and this project's own derived products (the traced nine-bin comparison and the 9×9 binned covariance/correlation of step 4). Anyone needing the data itself is directed to the official release. (Recorded at ChatGPT's §2 reminder in their independent CG-D2-002 response, Dec 19, 2026 — adopted without change.)

*Acquisition performed Dec 19, 2026. Sources: the release repository at the pinned commit; Nguyen 2026 (arXiv:2608.00806v2), Appendices D/G and data statement (captured copies hashed in the lock file).*
