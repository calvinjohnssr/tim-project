# D3 Stage C — ΛCDM Results (base / half / double)

- Author: Muse (project run record, from the artefacts on disk)
- Date: 2026-12-21; updated 2026-12-25 (scout-covariance repair record and the CPL / FW-E / FW-M re-run outcomes)
- Status: Operative — Stage C results for ΛCDM, filed from `d3/results/stageC_lcdm_*.json`. All values carry their conditions: nuisance-marginalised plik (plik_lite) + lowl.TT + lowl.EE stack, A_planck fixed at 1.0, lensing likelihood excluded. The CPL/FW-E/FW-M stage re-run completed Dec 25, 2026 (below); it produced no new evidence numbers. No Stage D filings exist for any model.

## Results

| Mode | ln Z (dynesty) | ncall | Landed (CST) |
|---|---|---|---|
| base | −520.795 ± 0.169 | 51,126 | Dec 21, 2026, 02:07 |
| half | −520.531 ± 0.236 | 26,590 | Dec 21, 2026, 03:29 |
| double | −520.378 ± 0.236 | 26,835 | Dec 21, 2026, 05:41 |

- All three modes: laplace_validity = ok; posterior fraction outside ellipsoid 0.00072 (base) / 0.00072 (half) / 0.00054 (double). Base also carries lnZ_laplace_scout = −520.621.
- Spread double − base = +0.417, within the combined errors — no inconsistency flagged.
- plik cross-check filed Dec 21, 2026, 05:41 CST (`results/plik_xcheck_lcdm.json`): full-plik logL at the reference nuisance point −1435.889 (TTTEEE −1225.891, lowl.TT −11.805, lowl.EE −198.192) vs plik_lite stack −500.910; offset −934.978.

## CPL — the scout-covariance failure (Dec 21, 2026)

- Dec 21, 2026, 06:15 CST: CPL FAILED VALIDATION at 30,000 — no evidence number. The CPL scout completed (logL_map −500.639; MAP w0 −0.908 / wa −0.316), but its scout covariance had a negative raw eigenvalue (−2.7740e-4, eigvals_clipped = false), so focused generation failed Cholesky at every level (4,000–30,000) with "Matrix is not positive definite"; no training samples were produced and no CPL emulator gate existed. This was a model-level validation failure, not a chain death: the chain skipped CPL and advanced on its own. The same failure repeated on the 06:45 CST resume — a repeat, not a new result. FW-E and FW-M hit the identical wall in the first AWS run (FW-M's covariance minimum eigenvalue −14.044).

## The repair (investigation Dec 22, 2026; fix executed Dec 22–23, 2026)

Full investigation record: `d3/cpl-scout-investigation/NOTES.md`; run record Dec 23, 2026 entry.

- **Root cause.** The stored Hessian reproduces **exactly** from the cached stencil values (max difference 0.0 over all 128 stencil points, no penalty values) — no indexing bug, no contamination. The failure is the estimator: the finite-difference steps for (w0, wa) were an a-priori guess (0.15 / 0.4) that turned out to be ~12σ (step/σ = 11.70 / 11.94, against 0.30–1.05σ for the shared parameters), and at those offsets the plik_lite surface is a cliff (ΔlogL at the stencil points +1351/+863 for w0, +761/+389 for wa), so the mixed partial was differenced across cliff faces and is not a local curvature. The (w0, wa) block alone is indefinite (cross/sqrt(diag product) = 1.179 > 1; Hessian eigenvalues −3604.9 … 1.99e8). `scout.py`'s regulariser clipped eigenvalues only from above, so the negative eigenvalue passed through the pseudo-inverse into the stored covariance. The defect was systemic, not CPL-only: FW-E's scout was worse (covariance minimum eigenvalue −1.8204; w0/wa step/σ 16.2/16.1), and ΛCDM passed only by luck (minimum covariance eigenvalue +5.33e-9; steps 0.86–1.03σ). The design was never degenerate: the MAP is interior on every axis and no cached point along the bad direction beats it.
- **Fix part 1 — eigenvalue flooring, disclosed.** `scout.py` now mirrors a negative covariance eigenvalue to its absolute value after the existing upper clip, and every artefact it produces carries a new `eigvals_floored` field disclosing whether flooring was applied. The pre-patch file is preserved (`scout.py.pre-eigfloor`). A floor-everything variant was tested and rejected (it inflates σ(ω_b) 86×).
- **Fix part 2 — adaptive re-Hessian (Calvin's decision, Dec 22, 2026).** Each model's Hessian was re-measured with stencil steps of 0.5σ from the floored covariance. **CPL's measured Hessian is positive definite**: (w0, wa) cross-ratio **0.9936** (was 1.179); the final artefact needs **no flooring** (`eigvals_floored = false`); covariance eigenvalues all positive (minimum **+5.013e-9**); Cholesky passes; measured **σ(w0) = 0.0327, σ(wa) = 0.1276** — the cliff-step Hessian had understated the dark-energy widths ~2–3×. CPL cost 128 new evaluations (cache 598 → 726); its centre is unchanged (logL_map −500.639). **FW-E:** the (w0, wa) block is positive definite (ratio 0.9840), but the full 10-dimensional measured Hessian remains marginally indefinite — one eigenvalue **−0.732** (against −5730.6 at the production steps) outside the (w0, wa) block — so FW-E's artefact is floored **with disclosure** (`eigvals_floored = true`); covariance minimum eigenvalue +6.18e-10; measured **σ(w0) = 0.0523, σ(wa) = 0.1006, σ(eps_ex) = 2.5e-5, σ(a_c) = 0.375**; 181 new evaluations (cache → 2,698); FW-E's final centre is a stencil point beating the cached MAP by 0.046 (logL_map −501.167). **FW-M:** the recovery artefact was regenerated from its production cache with zero new evaluations — floored, disclosed, covariance minimum eigenvalue **+5.289e-9**, Cholesky passes (md5 `2129f2fa7c963b5652968281d56c521b`); the broken original is preserved as `.pre-eigfloor`.
- **Scope of the fix.** The dynesty evidence integral never uses this covariance. The repair fixes the training-design ellipsoid and the containment diagnostic only — no model's physics, priors, or likelihood changed.

## The re-run (Dec 23–25, 2026, AWS) — outcomes

Calvin authorized a re-run of the CPL, FW-E, and FW-M stages with the repaired artefacts, executed exactly as the chain driver runs them (no code patched during the re-run). The first run's artefacts were snapshotted first (`d3/results/first-run-failed-validation/`, 14 files). Report: `d3/rerun-report-2026-12-25.md`.

- **CPL — emulator gate PASSED at 8,000; Stage C crashed on a chain-code defect; no lnZ.** Tranche 4,000 failed on the max criterion (best rbf_local RMS 0.0786, max 0.8406); at 8,000 the Nyström candidate passed both criteria (RMS **0.0556**, max **0.4634**; gate targets 0.1 / 0.5). Stage C then crashed in ~2 s in all three modes (base / half / double) with `TypeError: 'Pipeline' object is not callable` at `stageC.py:53`: `train_emu.py` stores the winning candidate object as `predict_z` and `stageC.py` calls it, but the Nyström (and MLP) winners are sklearn objects with a `.predict` method, not callables — ΛCDM's Stage C ran only because its winner was the callable `RBFInterpolator`. The fix a future round needs is one line (invoke the stored candidate's `.predict`). No code was patched in this re-run, so CPL produced no lnZ and no Stage D filing. Its plik cross-check completed: logL on the plik_lite stack **−500.676** at the MAP point (`plik_xcheck_cpl.json`). Evaluations consumed: **8,285**.
- **FW-E — FAILED VALIDATION at 30,000** (Dec 24, 2026, 04:59:45 UTC). Best-candidate progression (RMS / max): 4,000 → 0.1841 / 1.5613; 8,000 → 0.1437 / 2.0073; 14,000 → 0.1142 / 1.0467; 22,000 → 0.1108 / 1.0922; 30,000 → **0.0849 / 0.9892**. The RMS target was met at 30,000; the max criterion (≤ 0.5) was not — the gate is conjunctive and was not relaxed. No Stage C, no lnZ, no filing. Evaluations consumed: **30,592**.
- **FW-M — FAILED VALIDATION at 30,000** (Dec 25, 2026, 05:02:59 UTC). Best-candidate progression (RMS / max): 4,000 → 1.0508 / 9.5470; 8,000 → 1.5847 / 12.5047; 14,000 → 0.4455 / 4.2773; 22,000 → 0.4593 / 5.7271; 30,000 → **0.3205 / 4.0672** — short of both criteria. No Stage C, no lnZ, no filing. Evaluations consumed: **30,256**.

## Programme state after the re-run (Dec 25, 2026)

- ΛCDM remains the only model with Stage C evidence (the table above; unchanged).
- CPL is gated (emulator passed) but has no Stage C result — blocked by the identified `stageC.py` callable defect, not by accuracy.
- FW-E and FW-M failed emulator validation at the full 30,000-point design; no evidence numbers exist for them at any stage of D3.
- Total re-run evaluations: 69,133. No new ΔlnZ against ΛCDM was produced, and no Stage D filing was made for any re-run model.
- Sources: `d3/run-record.md` entries Dec 22–25, 2026; `d3/results/emu_cpl.json`, `emu_fwE.json`, `emu_fwM.json`, `plik_xcheck_cpl.json`, `stageC_cpl.log`, `chain.log`; `d3/cpl-scout-investigation/NOTES.md`.
