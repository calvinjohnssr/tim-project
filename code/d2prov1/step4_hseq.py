#!/usr/bin/env python3
"""CG-D2-003 verification + D2-PROV-1 step 4 + CG-D2-004 + H-sequence.

Executed Dec 19, 2026, in response to ChatGPT's independent CG-D2-002
response (their sections 3, 5, 6, 8). Everything here is a FIXED-MAP
evaluation at the filed base-mode MAP points. Nothing is refit; no
evidence is computed; the historical likelihood (H0) is not modified.

  (1) CG-D2-003: recompute the percentage conventions for the
      full-covariance vs historical sigma comparison, both directions,
      from the full-precision trace values.
  (2) Step 4: build the normalised binning operator W (9x1701) from
      the pinned release (weights = STAT+SYS diagonal inverse
      variances, normalised per bin; traced zHD binning) and form
      C_bin = W C W^T, with the full control battery.
  (3) CG-D2-004: for each model at its filed MAP, evaluate the model
      residual at EVERY observation redshift, apply the same W, and
      compare the consistently-binned prediction t_b against the
      historical representative-redshift prediction.
  (4) H-sequence at fixed MAPs: H0 (historical, cited from the
      step-7 control), H1 (H0 residuals, C_bin in place of the
      diagonal), H2 (H1 + consistently-binned predictions). Full
      Gaussian normalisations reported for both constructions.
"""
import json
import sys

import numpy as np

sys.path.insert(0, '/home/hatch/workspace/tim-project/growth-run/code')
import stage5  # noqa: E402

DATA = '/home/hatch/workspace/tim-project/data/pantheonplus'
RES = '/home/hatch/workspace/tim-project/growth-run/results'
TRACE = json.load(open('/home/hatch/workspace/tim-project/d2prov1/output/'
                       'trace_sn_results.json'))
REPRO = json.load(open('/home/hatch/workspace/tim-project/d2prov1/output/'
                       'reproduce_sn_results.json'))
EDGES = [0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 1.0, 2.3]
MODELS = ['lcdm', 'cpl', 'fwE', 'fwM']

out = {}

# ---------------------------------------------------------------- (1)
paper = TRACE['zHD|STAT+SYS diag (paper)']
s_full = np.array([r['s_fullcov'] for r in paper])
s_hist = np.array([b[2] for b in stage5.SN_BINS])
pct_larger = (s_full / s_hist - 1.0) * 100.0     # denominator: historical
pct_smaller = (1.0 - s_hist / s_full) * 100.0    # denominator: propagated
out['cg_d2_003'] = dict(
    s_propagated_full_precision=s_full.tolist(),
    s_historical_filed=s_hist.tolist(),
    pct_propagated_larger_than_historical=pct_larger.tolist(),
    pct_historical_smaller_than_propagated=pct_smaller.tolist(),
    range_larger=[float(pct_larger.min()), float(pct_larger.max())],
    range_smaller=[float(pct_smaller.min()), float(pct_smaller.max())])
print('CG-D2-003: propagated larger by (%)',
      [round(x, 1) for x in pct_larger])
print('CG-D2-003: historical smaller by (%)',
      [round(x, 1) for x in pct_smaller])

# ---------------------------------------------------------------- load
dat = np.genfromtxt(f'{DATA}/Pantheon+SH0ES.dat', names=True)
zHD = dat['zHD']
mu_obs = dat['MU_SH0ES']
with open(f'{DATA}/Pantheon+SH0ES_STAT+SYS.cov') as f:
    n = int(f.readline().split()[0])
C = np.loadtxt(f'{DATA}/Pantheon+SH0ES_STAT+SYS.cov',
               skiprows=1).reshape(n, n)
assert n == len(zHD) == 1701, (n, len(zHD))
diagC = np.diag(C).copy()
invvar = 1.0 / diagC

# ---------------------------------------------------------------- (2)
member = np.zeros(n, dtype=int)   # bin index (1..9) per obs, -1 if none
for i, z in enumerate(zHD):
    for b in range(9):
        lo, hi = EDGES[b], EDGES[b + 1]
        if (lo <= z < hi) or (b == 8 and lo <= z <= hi):
            member[i] = b + 1
            break
    else:
        member[i] = -1
counts = np.array([int((member == b + 1).sum()) for b in range(9)])
W = np.zeros((9, n))
for b in range(9):
    sel = member == b + 1
    W[b, sel] = invvar[sel] / invvar[sel].sum()
C_bin = W @ C @ W.T
rowsum = W.sum(axis=1)
sym_err = float(np.abs(C_bin - C_bin.T).max())
eig = np.linalg.eigvalsh(C_bin)
try:
    chol = np.linalg.cholesky(C_bin)
    chol_ok, chol_diag_min = True, float(np.diag(chol).min())
except np.linalg.LinAlgError:
    chol_ok, chol_diag_min = False, None
sig_bin = np.sqrt(np.diag(C_bin))
corr = C_bin / np.outer(sig_bin, sig_bin)
out['step4'] = dict(
    counts=counts.tolist(),
    counts_match_trace=bool(np.array_equal(
        counts, np.array([r['N'] for r in paper]))),
    n_unassigned=int((member == -1).sum()),
    W_rowsums=rowsum.tolist(),
    W_rowsum_max_dev=float(np.abs(rowsum - 1.0).max()),
    C_bin=C_bin.tolist(),
    C_bin_corr=corr.tolist(),
    C_bin_diag_sigma=sig_bin.tolist(),
    diag_matches_trace_s_fullcov_max_dev=float(
        np.abs(sig_bin - s_full).max()),
    symmetry_max_abs_dev=sym_err,
    eigenvalues=eig.tolist(),
    min_eigenvalue=float(eig.min()),
    positive_definite=bool(eig.min() > 0),
    cholesky_ok=chol_ok,
    cholesky_diag_min=chol_diag_min,
    all_finite=bool(np.isfinite(C_bin).all()),
    logdet_C_bin=float(np.linalg.slogdet(C_bin)[1]),
    logdet_diag_hist=float(np.sum(np.log(s_hist ** 2))))
print('step4: counts', counts.tolist(), 'rowsum dev',
      out['step4']['W_rowsum_max_dev'],
      'diag dev vs trace', out['step4']['diag_matches_trace_s_fullcov_max_dev'],
      'min eig', out['step4']['min_eigenvalue'], 'chol', chol_ok)

# data vector under the same W (full precision), and its control
dmu_i = mu_obs - stage5.mu_eds(zHD)
y_bin = W @ dmu_i
dbar_trace = np.array([r['dbar'] for r in paper])
out['step4']['y_bin_full_precision'] = y_bin.tolist()
out['step4']['y_bin_vs_trace_dbar_max_dev'] = float(
    np.abs(y_bin - dbar_trace).max())
print('step4: y_bin vs trace dbar max dev',
      out['step4']['y_bin_vs_trace_dbar_max_dev'])

# ---------------------------------------------------------------- (3)+(4)
dmu_filed = np.array([b[1] for b in stage5.SN_BINS])
lognorm_full = out['step4']['logdet_C_bin'] + 9 * np.log(2 * np.pi)
lognorm_diag = out['step4']['logdet_diag_hist'] + 9 * np.log(2 * np.pi)
res = {}
for model in MODELS:
    filed = json.load(open(f'{RES}/stage5_{model}_base.json'))
    p = filed['theta_map']
    th = stage5.theory(model, p)
    b = th['b']
    h = p['h']
    dSN = p['dSN']
    # historical representative-redshift prediction, in Delta-mu space
    DM_b = stage5.distances(b, h, stage5.SN_Z)
    mu_b = 5.0 * np.log10((1.0 + stage5.SN_Z) * DM_b) + 25.0
    hist_pred = mu_b - stage5.mu_eds(stage5.SN_Z)
    # consistently-binned prediction: model residual at every obs z
    DM_i = stage5.distances(b, h, zHD)
    mu_i = 5.0 * np.log10((1.0 + zHD) * DM_i) + 25.0
    t_bin = W @ (mu_i - stage5.mu_eds(zHD))
    diff = t_bin - hist_pred
    # residuals and chi-squares (dSN held at its MAP value throughout)
    r0 = hist_pred + dSN - dmu_filed          # H0 / H1 residual
    r2 = t_bin + dSN - dmu_filed              # H2 residual (filed data)
    r2y = t_bin + dSN - y_bin                 # H2 variant (full-prec data)
    chi0_diag = float(np.sum((r0 / s_hist) ** 2))
    chi_t_diag = float(np.sum((r2 / s_hist) ** 2))
    sol0 = np.linalg.solve(C_bin, r0)
    sol2 = np.linalg.solve(C_bin, r2)
    sol2y = np.linalg.solve(C_bin, r2y)
    chi1 = float(r0 @ sol0)
    chi2h = float(r2 @ sol2)
    chi2y = float(r2y @ sol2y)
    tot0 = REPRO[model]['TOTAL']['filed']
    sn0 = REPRO[model]['SN']['filed']
    res[model] = dict(
        theta_map={k: float(v) for k, v in p.items()},
        hist_pred_dmu=hist_pred.tolist(),
        t_binned_dmu=t_bin.tolist(),
        per_bin_diff=(diff).tolist(),
        max_abs_diff=float(np.abs(diff).max()),
        chi2_SN_H0_diag=chi0_diag,
        chi2_SN_H0_diag_vs_filed=chi0_diag - sn0,
        chi2_SN_binnedpred_diag=chi_t_diag,
        dchi2_binnedpred_diag=chi_t_diag - chi0_diag,
        chi2_SN_H1_fullcov=chi1,
        neg2logL_H0=chi0_diag + lognorm_diag,
        neg2logL_H1=chi1 + lognorm_full,
        chi2_SN_H2_fullcov=chi2h,
        neg2logL_H2=chi2h + lognorm_full,
        chi2_SN_H2_fullprec_data=chi2y,
        total_stage5_H0=tot0,
        total_stage5_H1=tot0 - sn0 + chi1,
        total_stage5_H2=tot0 - sn0 + chi2h)
    print(f"{model}: max|t-hist|={res[model]['max_abs_diff']:.5f} mag  "
          f"chi2 diag {chi0_diag:.4f} -> binned {chi_t_diag:.4f}  "
          f"H1 {chi1:.4f}  H2 {chi2h:.4f} (filed-data)  "
          f"H2y {chi2y:.4f}")
out['models'] = res
out['lognorm'] = dict(full_cov=lognorm_full, diag_hist=lognorm_diag,
                      note='-2 ln L = chi2 + ln det C + 9 ln(2 pi); '
                           'dSN held at its filed MAP value in all of '
                           'H0/H1/H2 (fixed-MAP evaluation, no profiling, '
                           'no refit, no evidence).')
with open('/home/hatch/workspace/tim-project/d2prov1/output/'
          'step4_hseq_results.json', 'w') as f:
    json.dump(out, f, indent=1)
print('wrote d2prov1/output/step4_hseq_results.json')
