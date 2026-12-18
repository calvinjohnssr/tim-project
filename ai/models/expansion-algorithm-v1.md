# Algorithm v1 — Empirical Expansion-History Test

**Built:** December 15, 2026, under Calvin's method: *validated empirical data is the judge, despite the explanation.* An equation earns its place by surviving measured data and by predicting where there is no data yet.

## The algorithm

For any candidate expansion model giving E(z) = H(z)/H₀ (from a theory, a parametrization, or a numerical solver):

1. **Distances.** D_H(z) = (c/H₀)/E(z); D_C(z) = (c/H₀)∫₀^z dz′/E(z′); D_M = D_C (flat); D_V = [z·D_C²·D_H]^(1/3).
2. **One honest scale.** BAO measures distances in units of the sound horizon r_d. Each model gets exactly one fitted scale, s = (c/H₀)/r_d — no other freedom.
3. **Score against the data as published.** χ² against DESI DR2 Table IV (arXiv:2503.14738): six (D_M/r_d, D_H/r_d) pairs with their published correlations r_M,H, plus the BGS D_V/r_d point — 13 measurements, systematics included in the published errors.
4. **Extrapolate and register predictions.** Where models disagree outside the data, write the predictions down *before* the data arrives (ledger below).

## The test — three models, same data, same rules

| Model | E(z) source | χ² (13 pts) | implied r_d (H₀ = 67.4) |
|---|---|---|---|
| ΛCDM | Planck Ω_m = 0.315, w = −1 | 14.6 | 148.8 Mpc |
| DESI CPL best fit | w₀ = −0.838, wₐ = −0.62, Ω_m = 0.310 | 9.9 | 148.3 Mpc |
| Tim v11.4 thawing | **his own solver's w(z)**, Ω_m = 0.30 | **9.3** | 148.8 Mpc |

**Result, data despite the explanation:** DESI DR2 BAO distances *alone* do not exclude Tim's thawing trajectory — they fit it marginally better than DESI's own CPL centrals and clearly better than ΛCDM. The case against his trajectory comes only from *joint* fits (CMB + supernovae), where the DESI paper's CPL preference reaches 2.8–4.2σ. Any honest statement of his model's status must carry both halves. (Caveats: BAO-only, Ω_m fixed per model as published/stated, no CMB acoustic-scale or supernova likelihood — those are v2 of this algorithm.)

## Prediction ledger (registered Dec 15, 2026 — to be scored when data arrives)

| Quantity | ΛCDM | DESI CPL | Tim v11.4 |
|---|---|---|---|
| D_C(z = 5)/(c/H₀) | 1.786 | 1.795 | 1.801 |
| Age of universe | 13.79 Gyr | 13.80 Gyr | 13.86 Gyr |
| H(z = 5)/H₀ | 8.29 | 8.20 | 8.10 |
| w(z ≈ 0.4) | −1 | crosses −1 | ≈ −0.97, never crosses |

The models differ by <1% in high-z distances and <0.1 Gyr in age — the sharp discriminators are w(z) at z = 0.3–1 (crossing vs never) and sub-% H(z) at z ~ 2–3: DESI full-survey and Euclid territory. When those land, this ledger gets scored, in public, whichever way it falls.

*Files: `expansion_test_results.txt` (full run output). Data: DESI DR2 Table IV, arXiv:2503.14738. Tim's w(z): extracted from pv_v11_4_verifier.py, run verbatim.*
