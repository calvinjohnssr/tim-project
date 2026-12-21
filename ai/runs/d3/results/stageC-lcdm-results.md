# D3 Stage C — ΛCDM Results (base / half / double)

- Author: Muse (project run record, from the artefacts on disk)
- Date: 2026-12-21
- Status: Operative — Stage C results for ΛCDM, filed from `d3/results/stageC_lcdm_*.json`. The D3 programme is still RUNNING; these are Stage C results, not the final Stage D programme evidence. All values carry their conditions: nuisance-marginalised plik (plik_lite) + lowl.TT + lowl.EE stack, A_planck fixed at 1.0, lensing likelihood excluded.

## Results

| Mode | ln Z (dynesty) | ncall | Landed (CST) |
|---|---|---|---|
| base | −520.795 ± 0.169 | 51,126 | Dec 21, 2026, 02:07 |
| half | −520.531 ± 0.236 | 26,590 | Dec 21, 2026, 03:29 |
| double | −520.378 ± 0.236 | 26,835 | Dec 21, 2026, 05:41 |

- All three modes: laplace_validity = ok; posterior fraction outside ellipsoid 0.00072 (base) / 0.00072 (half) / 0.00054 (double). Base also carries lnZ_laplace_scout = −520.621.
- Spread double − base = +0.417, within the combined errors — no inconsistency flagged.
- plik cross-check filed Dec 21, 2026, 05:41 CST (`results/plik_xcheck_lcdm.json`): full-plik logL at the reference nuisance point −1435.889 (TTTEEE −1225.891, lowl.TT −11.805, lowl.EE −198.192) vs plik_lite stack −500.910; offset −934.978.

## CPL — failed validation, no evidence number

- Dec 21, 2026, 06:15 CST: CPL FAILED VALIDATION at 30,000 — no evidence number. The CPL scout completed (logL_map −500.639; MAP w0 −0.908 / wa −0.316), but its scout covariance has a negative raw eigenvalue (−0.000277, eigvals_clipped = false), so focused generation failed Cholesky at every level (4,000–30,000) with "Matrix is not positive definite"; no training samples were produced and no CPL emulator gate exists. This is a model-level validation failure, not a chain death: the chain skipped CPL and advanced to FW-E on its own. The same failure repeated on the 06:45 CST resume — a repeat, not a new result.

## Programme state after these results

- Still 1 of 5 models gated (ΛCDM emulator gate passed Dec 18, 2026, 14:33 CST, held-out RMS 0.0364); 4,573 points total, zero points lost.
- At the Dec 21, 2026, 08:15 CST watchdog check the chain was ALIVE in the FW-E scout (scout_fwE.log eval 230, advancing), relaunched under systemd Dec 21, 06:45 CST after a VM replacement.
- No Stage D evidence numbers exist yet. Source: `d3/run-record.md` entries Dec 21, 2026, 02:15–08:15 CST, and the result artefacts named above.
