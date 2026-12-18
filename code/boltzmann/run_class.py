#!/usr/bin/env python3
"""UDO-EFT v2.0 Boltzmann test package -- CLASS runs (stock classy v3.4.5,
pip build in ~/workspace/tim-project/.venv-d2; NOT the growth-run fork).

Runs, all at his .ini base parameters (h=0.6777, omega_b=0.02229,
omega_cdm=0.11435, 1 x 0.06 eV ncdm, A_s=2.10e-9, n_s=0.9649, tau=0.0544,
Omega_fld=0.7025, use_ppf=yes, cs2_fld=1):
  lcdm     : w0=-1,     wa=0       (identical reference his gates require)
  cpl_desi : w0=-0.838, wa=-0.620  (Option 1, DESI DR2-like)
  cpl_tan  : w0=-0.807, wa=-0.354  (Option 1, Lapse Tangent)

Saves per model: summary JSON (100theta_s, Omegas, sigma8(z)), Cls npz,
background npz, and r_d computed two ways (direct c_s/H integral over the
CLASS background to the EH98 drag redshift; Aubourg+2015 fit = the
project's D2 convention).
Outputs land in ../output/ as each model finishes (checkpointing).
"""
import json
import os
import numpy as np
from classy import Class

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'output')
os.makedirs(OUT, exist_ok=True)

BASE = {
    'h': 0.6777, 'omega_b': 0.02229, 'omega_cdm': 0.11435,
    'T_cmb': 2.7255, 'N_ur': 2.0328, 'N_ncdm': 1, 'm_ncdm': 0.06,
    'Omega_fld': 0.7025, 'use_ppf': 'yes', 'cs2_fld': 1.0,
    'A_s': 2.10e-9, 'n_s': 0.9649, 'tau_reio': 0.0544,
    'output': 'tCl,pCl,lCl,mPk', 'lensing': 'yes',
    'l_max_scalars': 2500, 'P_k_max_h/Mpc': 1.0, 'z_max_pk': 1.6,
}
ZPK = [0.0, 0.30, 0.51, 0.70, 1.00, 1.50]
MODELS = {
    'lcdm':     {'w0_fld': -1.0,   'wa_fld': 0.0},
    'cpl_desi': {'w0_fld': -0.838, 'wa_fld': -0.620},
    'cpl_tan':  {'w0_fld': -0.807, 'wa_fld': -0.354},
}
C_KM_S = 299792.458


def z_drag_eh98(Om, Ob):
    """Eisenstein & Hu 1998 drag-epoch redshift fit, (Omega_m, Omega_b)
    form -- see fix_rd.py for the calibration note."""
    b1 = 0.313 * Om**-0.419 * (1 + 0.607 * Om**0.674)
    b2 = 0.238 * Om**0.223
    return 1291 * Om**0.251 / (1 + 0.659 * Om**0.828) * \
        (1 + b1 * Ob**b2)


def rd_integral(bg, z_d):
    """r_d = int_{z_d}^{inf} c_s(z)/H(z) dz from a CLASS background dict.
    H column is H/c in 1/Mpc, so the integral is in Mpc.
    c_s^2 = 1 / (3 (1+R)), R = 3 rho_b / (4 rho_g)."""
    z = bg['z']
    H = bg['H [1/Mpc]']
    R = 3.0 * bg['(.)rho_b'] / (4.0 * bg['(.)rho_g'])
    cs = 1.0 / np.sqrt(3.0 * (1.0 + R))
    m = z >= z_d
    return float(np.trapezoid(cs[m] / H[m], z[m]))


def rd_aubourg(omega_m_early, omega_b=0.02229):
    """Project D2 convention (growth-run backgrounds.py): Aubourg+2015."""
    om_nu = 0.000644
    return (55.154 * np.exp(-72.3 * (om_nu + 0.0006) ** 2)
            / (omega_m_early ** 0.25351 * omega_b ** 0.12807))


def run(name, extra):
    p = dict(BASE); p.update(extra)
    c = Class(); c.set(p); c.compute()
    d = c.get_current_derived_parameters(['100*theta_s', 'Omega_m',
                                          'Omega_Lambda'])
    bg = c.get_background()
    z_d = z_drag_eh98(0.29891339914269255, 0.02229 / 0.6777**2)
    s8 = {str(z): float(c.sigma(8.0 / 0.6777, z)) for z in ZPK}
    lcl = c.lensed_cl(2500)
    rcl = c.raw_cl(2500)
    np.savez(os.path.join(OUT, f'cls_{name}.npz'),
             ell=lcl['ell'], tt=lcl['tt'], ee=lcl['ee'], te=lcl['te'],
             pp_lensed=lcl['pp'], pp_raw=rcl['pp'])
    keep = ['z', 'H [1/Mpc]', 'comov. dist.', 'ang.diam.dist.',
            '(.)rho_b', '(.)rho_cdm', '(.)rho_fld', '(.)rho_lambda',
            '(.)rho_ncdm[0]', '(.)rho_g', '(.)rho_ur', '(.)rho_crit']
    np.savez(os.path.join(OUT, f'bg_{name}.npz'),
             **{k: bg[k] for k in keep})
    summ = {
        'model': name, 'params': {k: p[k] for k in
                                  ('w0_fld', 'wa_fld', 'Omega_fld')},
        '100theta_s': float(d['100*theta_s']),
        'Omega_m_derived': float(d['Omega_m']),
        'Omega_Lambda_residue': float(d['Omega_Lambda']),
        'Omega_k': float(c.Omega_k()),
        'sigma8_CLASS_z0': float(c.sigma8()),
        'sigma_CLASS_z': s8,
        'z_drag_EH98': float(z_d),
        'r_d_CLASS_integral_Mpc': rd_integral(bg, z_d),
        'r_d_Aubourg_Mpc': float(rd_aubourg(0.02229 + 0.11435)),
    }
    with open(os.path.join(OUT, f'summary_{name}.json'), 'w') as f:
        json.dump(summ, f, indent=1)
    c.struct_cleanup(); c.empty()
    print(name, json.dumps(summ, indent=1), flush=True)
    return summ


if __name__ == '__main__':
    all_s = {}
    for name, extra in MODELS.items():
        all_s[name] = run(name, extra)
    with open(os.path.join(OUT, 'summary_all.json'), 'w') as f:
        json.dump(all_s, f, indent=1)
    print('ALL CLASS RUNS DONE')
