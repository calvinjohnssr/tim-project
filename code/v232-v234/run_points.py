#!/usr/bin/env python3
"""Reproduce what stock machinery can express for Tim's two Dec 19 documents:
(1) v23.4 thawing sweet spot (w0=-0.933, wa=-0.060, h=0.667, Planck omegas):
    DESI DR2 BAO chi2 on the project's D2 stack (growth-run stage5) + CLASS
    sigma8 / S8 / r_d.
(2) v23.2 checklist item 2 point (patched BPL block: h=0.6656, wb=0.02211,
    wc=0.12133, w0=-0.838, wa=-0.620): CLASS linear sigma8 / S8 (the 'exact
    linear-theory transfer-function S8' he asked to have verified) + BAO chi2
    on the same stack.
CLASS settings follow Tim's own Dec 18 package (A_s=2.1e-9, n_s=0.9649,
tau=0.0544). Neutrinos: run (a) CLASS defaults and (b) his Dec-18 spec
(N_ur=2.0328, 1 x 0.06 eV); the v4.1 audit found this classy build
mishandles explicit m_ncdm, so both are reported and cross-checked against
the project's Aubourg r_d (which matched the stock-CLASS integral to
0.04% in the Dec 18 Boltzmann run)."""
import sys, json
sys.path.insert(0, '/home/hatch/workspace/tim-project/growth-run/code')
import stage5
from classy import Class

OUT = {}

# ---- D2-stack BAO chi2 at the two points (project integrator + Aubourg rd)
for name, p in [
    ('thawing_v233', dict(h=0.667, om=0.1200, w0=-0.933, wa=-0.060, s8=0.81, dSN=0.0)),
    ('checklist_bpl', dict(h=0.6656, om=0.12133, w0=-0.838, wa=-0.620, s8=0.81, dSN=0.0)),
]:
    bl = stage5.chi2_blocks('cpl', p)
    OUT[name + '_stack'] = {k: bl[k] for k in ('BAO', 'S8_val', 'Om_m0')}

# ---- CLASS runs
def run_class(tag, h, wb, wc, w0, wa, nu_spec):
    cosmo = Class()
    om_nu = 0.06 / 93.14
    Om_fld = 1.0 - (wb + wc + om_nu) / h**2 - 9.2e-5
    params = {
        'h': h, 'omega_b': wb, 'omega_cdm': wc,
        'A_s': 2.1e-9, 'n_s': 0.9649, 'tau_reio': 0.0544,
        'Omega_fld': Om_fld,
        'w0_fld': w0, 'wa_fld': wa, 'cs2_fld': 1.0, 'use_ppf': 'yes',
        'output': 'mPk', 'z_max_pk': 2.0, 'P_k_max_1/Mpc': 2.0,
    }
    if nu_spec:
        params.update({'N_ur': 2.0328, 'N_ncdm': 1, 'm_ncdm': 0.06})
    cosmo.set(params)
    cosmo.compute()
    # r_d from the CLASS background (c_s/H integral to the EH98 drag z),
    # the Dec 18 run's fix_rd.py method, + the project's Aubourg convention.
    import numpy as np
    bgd = cosmo.get_background()
    z = bgd['z']; H = bgd['H [1/Mpc]']
    R = 3.0 * bgd['(.)rho_b'] / (4.0 * bgd['(.)rho_g'])
    cs = 1.0 / np.sqrt(3.0 * (1.0 + R))
    Om_t = cosmo.Omega_m(); Ob_t = wb / h**2
    b1 = 0.313 * Om_t**-0.419 * (1 + 0.607 * Om_t**0.674)
    b2 = 0.238 * Om_t**0.223
    z_d = 1291 * Om_t**0.251 / (1 + 0.659 * Om_t**0.828) * (1 + b1 * Ob_t**b2)
    m = z >= z_d
    rd_int = abs(float(np.trapezoid(cs[m] / H[m], z[m])))  # z grid descends
    om_nu2 = 0.000644
    rd_aub = float(55.154 * np.exp(-72.3 * (om_nu2 + 0.0006) ** 2)
                   / ((wb + wc) ** 0.25351 * wb ** 0.12807))
    s8 = cosmo.sigma8()
    Om = cosmo.Omega_m()
    OUT[tag] = {'rs_drag_integral': rd_int, 'rs_drag_aubourg': rd_aub,
                'z_drag': float(z_d), 'sigma8': s8,
                'S8': s8 * (Om / 0.3) ** 0.5, 'Omega_m': Om, 'h': cosmo.h()}
    cosmo.struct_cleanup(); cosmo.empty()

run_class('thawing_class_defaultnu', 0.667, 0.02237, 0.1200, -0.933, -0.060, False)
run_class('thawing_class_hisnu', 0.667, 0.02237, 0.1200, -0.933, -0.060, True)
run_class('checklist_class_defaultnu', 0.6656, 0.02211, 0.12133, -0.838, -0.620, False)
run_class('checklist_class_hisnu', 0.6656, 0.02211, 0.12133, -0.838, -0.620, True)
# LCDM reference at Planck-ish base for the rs comparison (his LCDM r_s = 147.10)
run_class('lcdm_ref', 0.6736, 0.02237, 0.1200, -1.0, 0.0, True)

print(json.dumps(OUT, indent=1))
with open('/home/hatch/workspace/friend-paper-v232-v234/output/run_points.json', 'w') as f:
    json.dump(OUT, f, indent=1)
