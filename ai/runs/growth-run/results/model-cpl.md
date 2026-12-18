# Stage 5 — CPL (cpl; DESI w0/wa parametrisation), base + narrow modes

Sources: `stage5_cpl_base.json` and `stage5_cpl_narrow.json` (dynesty nlive=600, dlogz=0.05 + Laplace at MAP). Run history: the original concurrent base run was killed by a VM restart at ~05:33 UTC (empty log, no JSON, no traceback) and was re-run with the identical command; the first narrow run was likewise killed by a second VM restart at ~07:37 UTC and re-run identically. Both JSONs below are from the successful re-runs. ncall: base = 78434, narrow = 69403.

## Evidence — base mode (priors w0 ∈ (-2.0, 0.0), wa ∈ (-3.0, 2.0))

| Estimator | lnZ |
|---|---|
| dynesty | -32.23265578651988 ± 0.1660868983044209 |
| Laplace at MAP | -33.50360883979561 |

**Estimator check:** |lnZ_dynesty − lnZ_laplace| = 1.27095305327573 — within the >2 flag threshold; the two estimators agree for CPL base.

## Evidence — narrow mode (priors shrunk to w0 ∈ (-1.3, -0.4), wa ∈ (-1.2, 0.8))

| Estimator | lnZ |
|---|---|
| dynesty | -30.34141211323094 ± 0.15683884813863844 |
| Laplace at MAP | -33.50352152048799 |

**Estimator check — FLAGGED:** |lnZ_dynesty − lnZ_laplace| = 3.16210940725705, which exceeds the >2 flag threshold. The two estimators do **not** agree within tolerance for CPL narrow. (Cause, as coded: the Laplace estimate in stage5.py carries no prior-volume term, so it is insensitive to the prior shrink — see the spread note below — while dynesty lnZ rises with the smaller prior volume. The dynesty number is the prior-scan quantity.)

## Prior-scan spread (lnZ_narrow − lnZ_base)

| Estimator | Spread |
|---|---|
| dynesty | +1.89124367328894 |
| Laplace at MAP | +0.00008731930762 (≈ 0, by construction — no prior-volume term in the coded Laplace estimator) |

Sanity check on the dynesty spread: pure prior-volume scaling predicts ln[(2.0 × 5.0) / (0.9 × 2.0)] = ln(5.556) ≈ +1.715; the measured +1.891 is consistent with that within the combined dynesty errors (± ~0.23). The CPL evidence gain under the narrow prior is therefore a prior-volume effect, not a likelihood improvement — the MAP and chi2 are unchanged (below).

## MAP parameters (theta_map)

Base and narrow MAPs are identical to ~1e-5 (the base MAP lies well inside the narrow box), so one table serves both; narrow values in parentheses where they differ at all.

| Parameter | MAP value (base) |
|---|---|
| h | 0.6700412810020291 (narrow: 0.6700399303878106) |
| om | 0.11939636246792595 (narrow: 0.11939602176379327) |
| w0 | -0.8033545902218309 (narrow: -0.803357923683348) |
| wa | -0.5592960408146663 (narrow: -0.5592553789769948) |
| s8 | 0.7801898354417063 (narrow: 0.78018995591546) |
| dSN | -0.16859480441704844 (narrow: -0.16859891503934593) |

## Chi-squared at MAP

- chi2_map (total): base 25.558041548722642; narrow 25.558041530772744 (identical fit).

| Block | chi2 (base) | chi2 (narrow) |
|---|---|---|
| BAO | 8.218908126406639 | 8.21884576533257 |
| SN | 13.765707210227514 | 13.76570849501964 |
| RSD | 2.014938450145171 | 2.014961395583067 |
| S8 | 1.5584877619433188 | 1.5585258748374629 |

Additional MAP quantities from chi2_blocks_map: Om_m0 = 0.31574715056607683 (base), 0.3157476645991956 (narrow).

## MAP-derived S8

- S8_val (from chi2_blocks_map): base 0.8004042399163439; narrow 0.8004050150363011.
