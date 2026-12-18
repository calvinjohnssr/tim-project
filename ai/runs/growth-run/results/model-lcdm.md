# Stage 5 — ΛCDM (lcdm), base mode

Source: `stage5_lcdm_base.json` (dynesty nlive=600, dlogz=0.05 + Laplace at MAP; ncall = 38291). The pre-existing concurrent base run completed on its own — no re-run was needed. ΛCDM has no follow-on modes (narrow/freeex apply only to models with w0/wa or the exchange law), so none were run.

## Evidence — base mode

| Estimator | lnZ |
|---|---|
| dynesty | -38.342527934477 ± 0.1439450731991146 |
| Laplace at MAP | -42.01602885231564 |

**Estimator check — FLAGGED:** |lnZ_dynesty − lnZ_laplace| = 3.673500917838645, which exceeds the ~1–2 unit agreement expectation and the >2 flag threshold. The two estimators do **not** agree within tolerance for ΛCDM base.

## MAP parameters (theta_map)

| Parameter | MAP value |
|---|---|
| h | 0.690736736449723 |
| om | 0.1291414757422791 |
| s8 | 0.7773285202739937 |
| dSN | -0.12667747520245543 |

## Chi-squared at MAP

- chi2_map (total): 48.131489603884454

| Block | chi2 |
|---|---|
| BAO | 15.923638635857392 |
| SN | 29.18796828520917 |
| RSD | 1.4889286553575165 |
| S8 | 1.530954027460373 |

Additional MAP quantities from chi2_blocks_map: Om_m0 = 0.31753511156718195.

## MAP-derived S8

- S8_val (from chi2_blocks_map): 0.7997234893537962

## Reference-model statement

ΛCDM is the reference model for the registered ΔlnZ gate (framework ΔlnZ is computed against the CPL/ΛCDM family by the coordinator from all four cards).
