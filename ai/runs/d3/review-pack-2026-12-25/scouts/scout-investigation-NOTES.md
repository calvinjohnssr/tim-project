# CPL scout covariance defect — investigation notes (Dec 22, 2026)

Scratch dir only. Production code and artefacts untouched. Scripts:
`analyze.py`, `validate_fix.py` (naive-floor dead end, kept for the
record), `validate_fix2.py`, `scout_patched.py`, `scout.py.patch`.

## Where it fails
- `scout_cpl.json` `cov` has a negative eigenvalue: **−2.7740e-4**.
- `gen_focused.py:67` `np.linalg.cholesky(cov + 1e-14 I)` raises
  "Matrix is not positive definite" on every resume → no
  `training/focused_cpl/sample.npy` → `train_emu.py` FileNotFound →
  no emulator → Stage C gate can never run → no CPL lnZ, ever.
  (The 1e-14 jitter is 10 orders of magnitude below the defect.)
- The summary phrase "FAILED VALIDATION at 30,000" belongs to the
  chain driver's gate language; the on-disk failure for CPL is this
  Cholesky, upstream of any training.

## Root cause (numbers)
- Stored H eigenvalues: **−3604.9**, 0.361, 4028, 12844, 1.178e5,
  1.147e6, 1.547e7, 1.897e8. Negative eigendirection:
  **wa +0.859, w0 −0.509**. cov bad direction is the same line.
- H rebuilt from `scout_cache_cpl.json` stencil values reproduces the
  stored H **exactly** (max diff 0.0; no stencil point missing; no
  1e6 penalty values) → no indexing/array bug, no contamination.
- The (w0, wa) 2×2 block alone is indefinite: H_w0wa = 31353.5,
  cross/sqrt(H_w0w0·H_wawa) = **1.179 > 1**; block eigs (−2553, 108123).
- Step/sigma ratios: shared params 0.30–1.05; **w0 = 11.70,
  wa = 11.94**. HSTEP (w0 0.15, wa 0.4) was an a-priori guess; the
  plik_lite surface at those offsets is a cliff (ΔlogL at the w0
  stencil points: +1351/+863; wa: +761/+389), so the mixed partial
  is differenced across cliff faces and is not a local curvature.
- Profile check: no cached point along the bad direction beats the
  MAP; logL falls as |t| grows → the MAP is a genuine local peak;
  the negative curvature is a finite-difference artefact, i.e.
  **the estimator is wrong for this surface at these steps — the
  design (model/prior) is not degenerate** (no pinned parameter:
  MAP is interior on all 8 axes; no exact collinearity in the data,
  only in the cliff-scale differences).
- scout.py's regulariser clips eigenvalues only from ABOVE
  (`np.minimum(w, width2)`); negatives pass through `pinv` into the
  stored cov. That asymmetry is the code defect that makes the
  numerical artefact fatal.

## Systemic, not CPL-only
- ΛCDM scout: min cov eig **+5.33e-9** (passed, barely), step/sigma
  ratios 0.86–1.03 — its HSTEP guesses happened to be ~1σ.
- FW-E scout (scout_fwE.json, Dec 22): min cov eig **−1.8204**,
  H min eig −5730.6, w0/wa step/sigma 16.2/16.1; gen_fwE.log shows
  the identical Cholesky failure. Same defect, worse.
- FW-M scout has not produced a JSON yet; if its scout runs under
  the unpatched scout.py it will very likely hit the same wall at
  gen_focused time.

## Fix (staged, not applied): `scout.py.patch`
Mirror negative covariance eigenvalues to |λ| after the existing
upper clip; positive eigenvalues untouched; disclose via a new
`eigvals_floored` JSON field (mirrors `eigvals_clipped`).
Validated offline on the stored CPL Hessian / covariance:
- new cov eigs all > 0 (min +5.27e-9, bad direction now +2.774e-4);
- gen_focused-form Cholesky passes;
- marginal sigmas: stiff directions unchanged to 4 dp; w0
  0.01283→0.01756, wa 0.03351→0.03915 (the broken inverse's w0/wa
  marginals were never meaningful — any PD replacement re-sets
  that plane's geometry);
- gen_focused `draw()` logic with the floored cov: full 30,000-pt
  pool in 2 batches, sane ranges (w0 [−0.979, −0.835],
  wa [−0.470, −0.167], omega_b inside its box).
- A naive floor of ALL eigenvalues at |λ_neg| was tested and
  REJECTED: it inflates σ(omega_b) 86× (1.9e-4 → 0.0167). The
  patch floors negatives only.
- Downstream meaning: cov feeds (i) the emulator training
  ellipsoid and (ii) Stage C's containment diagnostic
  (`pinv(cov)` d² — currently able to go negative). The evidence
  integral itself (dynesty over the frozen prior box, emulator
  loglike) never uses cov; Stage C's Laplace cross-check reads H
  directly and already self-protects (slogdet sign < 0 → no
  Laplace number). **The fix changes no scientific definition —
  it repairs the training-design ellipsoid.**

## Application path (needs Calvin's tap — see report)
Patch scout.py, then re-run `scout.py cpl` with SCOUT_SKIP_OPT=1:
MAP comes from the cache and all 128 stencil points are already
cached → **zero new CLASS evaluations**; scout_cpl.json is
regenerated with the floored cov + disclosure. Same for FW-E.
Optional, separately decided: adaptive HSTEP (recompute the
Hessian at ~0.5σ steps from a first pass) — better w0/wa
curvature, ~128 fresh evals per model, changes registered scout
outputs beyond the floor. Not required to unblock CPL.

## Not validated
- No chain was restarted; the emulator gate, Stage C sampling and
  the containment fraction under the floored cov are unrun — they
  are the pipeline's own next steps once the patch is applied.
- The true local width along the bad (w0, wa) direction is not
  measurable from the existing cache (no small-step stencil
  points); the mirror value is a disclosed placeholder of the
  same order as the neighbouring measured widths (0.0089, 0.0158),
  backstopped by the emulator validation gate and D3-P5
  containment reporting.

## Addendum (Dec 23, 2026): fix executed
Patch applied to production scout.py (pre-patch copy kept); CPL and
FW-E regenerated floored from cache; adaptive re-Hessian at 0.5-sigma
steps run on AWS: CPL's measured Hessian is positive definite
((w0, wa) block PD, ratio 0.9936) — the negative curvature was a
finite-difference artefact, confirmed by measurement. FW-E's (w0, wa)
block is PD too, but its full Hessian keeps one marginal negative
eigenvalue (-0.73), floored with disclosure. FW-M hit the Cholesky
wall on AWS before the patch landed; its recovery from cache is
verified end-to-end (0 new evals, Cholesky PASS). Full numbers:
d3/run-record.md entry of 2026-12-23 01:48–03:20 UTC.
