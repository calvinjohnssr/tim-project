#!/usr/bin/env python3
"""UDO-EFT v24.3 locked baseline in hi_class v3.4.0.1 (the project's own install,
tim-project/.venv-hiclass) + matched LCDM control at identical densities.

v24.3 prints for the locked baseline ONLY: H0 = 69.3, m_e = 1.016, z_trans = 200,
thawing (w0, wa) = (-0.933, -0.060), x = (1,0,0,0). It does NOT print omega_b,
omega_cdm, A_s, n_s. Natural completion used here (stated in the report):
Omega_m = 0.3041 from the document's own constants sheet (its MCMC posterior),
omega_b = 0.02237 (the value in every other filed run of this series),
A_s = 2.1e-9, n_s = 0.9649, tau = 0.0544, one 0.06 eV neutrino (series standard).
omega_cdm = 0.3041 * 0.693^2 - 0.02237 = 0.123682.
The code's varying-m_e profile is a step at z_t (see adoption report sec.4);
z_t = 200 = his printed z_trans; recombination (z~1060) sits above the step,
as in his A(chi) profile (A = 1.016 at z_*, relaxing to 1 before z = 5).
"""
import json
import numpy as np
from hiclassy import HiClass

OUTJ = '/home/hatch/workspace/friend-paper-udo-eft-v243/output/run_v243.json'
OUTN = '/home/hatch/workspace/friend-paper-udo-eft-v243/output/spectra_v243.npz'
res, spec = {}, {}

BASE_HIS = {'A_s': 2.1e-9, 'n_s': 0.9649, 'tau_reio': 0.0544,
            'N_ur': 2.0328, 'N_ncdm': 1, 'm_ncdm': 0.06}
CL = {'output': 'tCl,lCl,mPk,mTk', 'lensing': 'yes', 'l_max_scalars': 2500,
      'z_max_pk': 2.0, 'P_k_max_1/Mpc': 2.0}
DENS = {'h': 0.693, 'omega_b': 0.02237, 'omega_cdm': 0.123682, **BASE_HIS}
OMSMG = 0.6944  # 1 - 0.3041 - 0.0015 (radiation+neutrino closure, series convention)


def save():
    with open(OUTJ, 'w') as f:
        json.dump(res, f, indent=1)
    if spec:
        np.savez(OUTN, **spec)


def grab(c, tag):
    o = {}
    for name, fn in [('sigma8', c.sigma8), ('S8', c.S8), ('rs_drag', c.rs_drag),
                     ('Omega_m', c.Omega_m), ('h', c.h)]:
        try:
            o[name] = float(fn())
        except Exception as e:
            o[name] = f'ERR {type(e).__name__}'
    try:
        d = c.get_current_derived_parameters(['100*theta_s'])
        o['100theta_s'] = float(d['100*theta_s'])
    except Exception as e:
        o['100theta_s'] = f'ERR {type(e).__name__}'
    try:
        raw = c.raw_cl()
        len_ = c.lensed_cl()
        spec[tag + '_ell'] = np.asarray(raw['ell'], dtype=float)
        spec[tag + '_tt_raw'] = np.asarray(raw['tt'], dtype=float)
        spec[tag + '_tt_lensed'] = np.asarray(len_['tt'], dtype=float)
        spec[tag + '_pp_raw'] = np.asarray(raw['pp'], dtype=float)
        o['cl_saved'] = True
    except Exception as e:
        o['cl_saved'] = f'ERR {type(e).__name__}: {str(e)[:200]}'
    res[tag] = o
    save()
    print(tag, o, flush=True)


def run(tag, params):
    c = HiClass()
    try:
        c.set(params)
        c.compute()
        grab(c, tag)
    except Exception as e:
        res[tag] = {'FAILED': f'{type(e).__name__}: {e}'}
        save()
        print(tag, 'FAILED', type(e).__name__, str(e)[:400], flush=True)
    finally:
        try:
            c.struct_cleanup(); c.empty()
        except Exception:
            pass


run('v243_locked', {**DENS, 'gravity_model': 'propto_omega', 'expansion_model': 'wowa',
                    'parameters_smg': '1.0, 0.0, 0.0, 0.0, 1.0',
                    'Omega_smg': OMSMG, 'expansion_smg': f'{OMSMG}, -0.933, -0.060',
                    'varying_fundamental_constants': 'instantaneous',
                    'varying_me': 1.016, 'varying_alpha': 1.0,
                    'varying_transition_redshift': 200.0, **CL})
run('v243_lcdm_matched', {**DENS, **CL})

# Second completion: the v23.4 density set (omega_b = 0.02282, omega_cdm = 0.1224)
# carried to h = 0.693 (gives Omega_m = 0.3038, within 0.1% of his sheet's 0.3041).
DENS2 = {'h': 0.693, 'omega_b': 0.02282, 'omega_cdm': 0.1224, **BASE_HIS}
run('v243_locked_alt', {**DENS2, 'gravity_model': 'propto_omega', 'expansion_model': 'wowa',
                        'parameters_smg': '1.0, 0.0, 0.0, 0.0, 1.0',
                        'Omega_smg': 0.6948, 'expansion_smg': '0.6948, -0.933, -0.060',
                        'varying_fundamental_constants': 'instantaneous',
                        'varying_me': 1.016, 'varying_alpha': 1.0,
                        'varying_transition_redshift': 200.0, **CL})

# ---- spectrum comparisons (v243 vs matched LCDM, same densities) ----
if 'v243_locked' in res and 'v243_lcdm_matched' in res and 'cl_saved' in str(res['v243_locked']):
    ell = spec['v243_locked_ell']
    tt_r = spec['v243_locked_tt_lensed'] / spec['v243_lcdm_matched_tt_lensed'] - 1.0
    pp_r = spec['v243_locked_pp_raw'] / spec['v243_lcdm_matched_pp_raw'] - 1.0

    def at(e, arr, x):
        return float(np.interp(x, e, arr))

    cmp_ = {
        'TT_lensed_pct_at_1500': 100 * at(ell, tt_r, 1500),
        'TT_lensed_maxabs_pct_ell_200_2500': float(100 * np.max(np.abs(tt_r[(ell >= 200) & (ell <= 2500)]))),
        'TT_lensed_maxabs_pct_ell_1000_2500': float(100 * np.max(np.abs(tt_r[(ell >= 1000) & (ell <= 2500)]))),
        'PP_raw_pct_at_540': 100 * at(ell, pp_r, 540),
    }
    res['comparison'] = cmp_
    save()
    print('comparison', cmp_, flush=True)
print('ALL DONE')
