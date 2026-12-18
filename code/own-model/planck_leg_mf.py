#!/usr/bin/env python3
"""MF-1 Planck leg -- point Delta-chi2 evaluation, growth-run method
(cobaya + classy, plik TTTEEE_lite + lowl TT + lowl EE, A_planck = 1).

MF-1 is evaluated in the SPLIT REPRESENTATION (labelled, not hidden):
stock CLASS has no power-law k-essence species, so the medium is split as
  CDM : density matched to the medium's dust part at the drag epoch,
        omega_c^split = rho_dust(a_d) a_d^3 / h^2 * h^2  [omega units]
  fld : rho_DE,eff(a) = rho_med(a) - rho_c^split(a), with (w0, wa)
        least-squares fitted to the derived w_eff(a) on a in [0.05, 1],
        cs2_fld = c_s^2(MF-1) = 1/(2n-1) (the medium's own sound speed).
The split reproduces MF-1's background E(a) to the accuracy printed by
this script; its perturbations differ from MF-1's by the dust part's
sound-speed suppression, < 1% at the MAP n (checked against P-23's
profile). Reference: growth-run LCDM TOTAL chi2 = 1026.86; FW-E fiducial
+61.93. This is a point evaluation, NOT an evidence calculation.

Usage: planck_leg_mf.py H OMEGA_DUST LOG10N   (defaults: MAP from the
stage5_mf base JSON if it exists, else the fiducial 0.674/0.12064/6).
"""
import sys
import json
import os
import numpy as np

sys.path.insert(0, '/home/hatch/workspace/tim-project/own-model/code')
import medium as md

OM = '/home/hatch/workspace/tim-project/own-model'
PP = '/home/hatch/workspace/tim-project/growth-run/cobaya_packages'

if len(sys.argv) == 4:
    H, OMEGA_DUST, LOGN = float(sys.argv[1]), float(sys.argv[2]), \
        float(sys.argv[3])
    SRC = 'explicit arguments'
else:
    fn = os.path.join(OM, 'results', 'stage5_mf_base.json')
    if os.path.exists(fn):
        with open(fn) as f:
            res = json.load(f)
        tm = res['theta_map']
        H, OMEGA_DUST, LOGN = tm['h'], tm['om'], tm['logn']
        SRC = 'stage5_mf base MAP'
    else:
        H, OMEGA_DUST, LOGN = 0.674, 0.12064, 6.0
        SRC = 'fiducial fallback'

b = md.MediumBackground(h=H, omega_m0=OMEGA_DUST + md.OMEGA_B,
                        log10_n=LOGN, n_grid=8000)
a_d = 1.0 / 1060.0
rho_dust_d = b.Om_dust0 * a_d ** (-b.dust_exp)
omega_c_split = rho_dust_d * a_d ** 3 * H ** 2      # omega units
C_d = rho_dust_d * a_d ** 3                          # Omega units, a^-3 coeff
rho_de_eff = b.rho_med - C_d * b.a_grid ** -3
la = np.log(b.a_grid)
w_eff = -1.0 - np.gradient(np.log(np.maximum(rho_de_eff, 1e-300)), la) / 3.0
sel = (b.a_grid >= 0.05) & (b.a_grid <= 1.0)
A = np.vstack([np.ones(sel.sum()), 1.0 - b.a_grid[sel]]).T
(w0, wa), *_ = np.linalg.lstsq(A, w_eff[sel], rcond=None)
w_fit = w0 + wa * (1.0 - b.a_grid[sel])
w_resid = np.max(np.abs(w_fit - w_eff[sel]))
# background fidelity of the split: E_split vs E_MF
Om_c_s = omega_c_split / H ** 2
Om_fld0 = 1.0 - b.Om_r - b.Om_b - Om_c_s
rho_fld = Om_fld0 * b.a_grid ** (-3 * (1 + w0 + wa)) \
    * np.exp(3 * wa * (b.a_grid - 1))
E2_split = b.rhoR + b.rhoB + Om_c_s * b.a_grid ** -3 + rho_fld
E_rel = np.max(np.abs(np.sqrt(E2_split / b.E2) - 1.0))

from cobaya.model import get_model
info = {
    'params': {'omega_b': 0.02236, 'omega_cdm': float(omega_c_split),
               'h': H, 'A_s': 2.1e-9, 'n_s': 0.9649, 'tau_reio': 0.054,
               'A_planck': 1.0},
    'theory': {'classy': {'extra_args': {
        'output': 'tCl,lCl', 'lensing': 'yes', 'non linear': 'halofit',
        'Omega_Lambda': 0.0, 'w0_fld': float(w0), 'wa_fld': float(wa),
        'cs2_fld': float(b.cs2_const)}}},
    'likelihood': {'planck_2018_highl_plik.TTTEEE_lite': None,
                   'planck_2018_lowl.TT': None,
                   'planck_2018_lowl.EE': None},
    'packages_path': PP,
}
model = get_model(info)
loglikes, derived = model.loglikes({})
tot = -2 * sum(loglikes)
lines = [f'# MF-1 Planck leg (split representation) -- point evaluation',
         f'',
         f'Parameters ({SRC}): h = {H:.4f}, omega_dust = {OMEGA_DUST:.5f}, '
         f'log10 n = {LOGN:.3f} (c_s^2 = {b.cs2_const:.3e}, '
         f'early boost = {b.early_boost:.5f})',
         f'Split: omega_c = {omega_c_split:.5f}; fld (w0, wa) = '
         f'({w0:.4f}, {wa:.4f}), max |w_fit - w_eff| = {w_resid:.2e} on '
         f'a in [0.05,1]; cs2_fld = {b.cs2_const:.3e}; '
         f'max |E_split/E_MF - 1| = {E_rel:.2e}.',
         f'',
         f'| likelihood | chi2 |',
         f'|---|---|']
for (k, v) in zip(model.likelihood, loglikes):
    lines.append(f'| {k} | {-2*v:.2f} |')
lines.append(f'| **TOTAL** | **{tot:.2f}** |')
lines.append(f'')
lines.append(f'Delta chi2 vs growth-run LCDM reference (1026.86): '
             f'{tot - 1026.86:+.2f}. FW-E fiducial was +61.93.')
out = '\n'.join(lines) + '\n'
with open(os.path.join(OM, 'results', 'planck-leg-mf.md'), 'w') as f:
    f.write(out)
print(out)
