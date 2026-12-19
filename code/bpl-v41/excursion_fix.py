#!/usr/bin/env python3
"""Excursion integrals on self-consistent bases (fix for the closure artefact
in arithmetic.py, where forcing v4.1's printed Omega_DE0=0.701008 together with
its floated omegas over-closes the budget by 0.026 and drives Omega_DE<0 early).
Base B = v4.1 floated omegas with closure-derived Omega_DE0.
Base A = the v3.1/open-questions base (record value, for comparison)."""
import json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, '..', 'output')
def X_cpl(a):
    return a ** (-3 * (1 - 0.838 - 0.620)) * np.exp(3 * -0.620 * (a - 1))
def w_cpl(a):
    return -0.838 - 0.620 * (1 - a)
def run(Om_m0, Om_DE0, Om_r0, label):
    a = np.logspace(-3, 0, 60000); X = X_cpl(a)
    E2 = Om_m0 * a**-3 + Om_r0 * a**-4 + Om_DE0 * X
    OmDE = Om_DE0 * X / E2
    ac = 1 - 0.162 / 0.620
    out = {'label': label}
    for lo in (0.1, 0.01, 0.001):
        m = a >= lo
        out[f'unsigned_a>={lo}'] = float(np.trapezoid(np.sqrt(3*np.abs(1+w_cpl(a[m]))*OmDE[m]), np.log(a[m])))
    m = a >= ac
    out['canonical_nonphantom'] = float(np.trapezoid(np.sqrt(np.clip(3*(1+w_cpl(a[m]))*OmDE[m],0,None)), np.log(a[m])))
    return out
fac = 0.143 * 0.1562 / 2; deg = np.pi/180
res = {}
# Base B: v4.1 floated (h=0.6656, omb=0.02211, omcdm=0.12133, omnu=0.000644)
Om_m0_B = (0.02211 + 0.12133 + 0.000644) / 0.6656**2
res['baseB_v41_floated'] = run(Om_m0_B, 1 - Om_m0_B - 4.2e-5, 4.2e-5, 'v4.1 floated, closure OmDE0')
res['baseB_v41_floated']['Om_m0'] = Om_m0_B; res['baseB_v41_floated']['Om_DE0'] = 1 - Om_m0_B - 4.2e-5
# Base A: open-questions budget (record): Om_m0=0.2989134, OmDE0=0.7025, resid -0.001492245
a = np.logspace(-3, 0, 60000); X = X_cpl(a)
E2 = 0.29891339914269255 * a**-3 + 7.87e-5 * a**-4 + 0.7025 * X - 0.00149224503827039
OmDE = (0.7025 * X - 0.00149224503827039) / E2
res['baseA_record'] = {'unsigned_a>=0.1': float(np.trapezoid(np.sqrt(3*np.abs(1+w_cpl(a[a>=0.1]))*OmDE[a>=0.1]), np.log(a[a>=0.1])))}
for k in ('baseB_v41_floated',):
    for key in ('unsigned_a>=0.1', 'unsigned_a>=0.01'):
        res[k][f'beta_deg_from_{key}'] = fac * res[k][key] / deg
res['his_printed_Dphi'] = 0.4339
json.dump(res, open(os.path.join(OUT, 'excursion_results.json'), 'w'), indent=1)
print(json.dumps(res, indent=1)); print('EXCURSION FIX DONE')
