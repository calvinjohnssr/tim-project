#!/usr/bin/env python3
"""BPL-EFT v4.1 audit -- Section 5 table reproduction attempt.

His stack is named but not defined ("Planck compressed CMB + DESI BAO +
DESI RSD + S8", floated (h, omega_b, omega_cdm)). This attempt uses the
project's standard reconstruction of that stack, stated in full:
  Planck compressed: (R, l_A, omega_b) = (1.7502 +/- 0.0046,
    301.471 +/- 0.089, 0.02236 +/- 0.00015), diagonal (Planck 2018);
    theory from stock-CLASS derived parameters (z_rec, rs_rec, da_rec).
  DESI BAO: the growth-run stage-5 set (6 correlated (DM/rd, DH/rd) bins
    + BGS DM/rd), r_d = CLASS rs_drag.
  RSD: the 4-point f sigma8 set; S8: DES Y6 / KiDS-Legacy / HSC Y3.
Fixed throughout: A_s = 2.10e-9, n_s = 0.9649, tau_reio = 0.0544,
-- the Boltzmann package values. Neutrino bookkeeping: this environment's
classy build mishandles an explicit m_ncdm = 0.06 (it inflates H(z*) by
~1.7% and shrinks rs_rec by ~3.5%, inconsistent with the project's own
stock-CLASS .ini runs, whose r_d matched Aubourg to 0.2%); the fit
therefore runs with the standard massless-neutrino background and
omega_nu = 0 in the floated budget -- a 0.15% Omega_m bookkeeping offset,
immaterial against 2-decimal chi2 blocks, and disclosed here.
v4.1 does not print A_s, so exact reproduction is impossible in principle
and this is a ballpark test, labelled as such.
Models: LCDM; CPL (w0 = -0.838, wa = -0.620 fixed, stock CLASS PPF);
BPL = CPL background + growth with mu(a) implied by v4.1's filed alpha
trajectories (normalised reading, BS numerator form A), via the QS ODE
transfer from the CLASS sigma8 at the same point.
Each model's result is checkpointed to output/fit_<model>.json as it lands.
"""
import json, os, sys
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import minimize
from classy import Class

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'output')
os.makedirs(OUT, exist_ok=True)
CKPT = os.path.join(HERE, '..', 'checkpoints')
CK = 299792.458
BAO_BINS = [(0.510, 13.588, 0.167, 21.863, 0.425, -0.459),
            (0.706, 17.351, 0.177, 19.455, 0.330, -0.404),
            (0.934, 21.576, 0.152, 17.641, 0.193, -0.416),
            (1.321, 27.601, 0.318, 14.176, 0.221, -0.434),
            (1.484, 30.512, 0.760, 12.817, 0.516, -0.500),
            (2.330, 38.988, 0.531, 8.632, 0.101, -0.431)]
BGS = (0.295, 7.942, 0.075)
RSD = [(0.38, 0.497, 0.045), (0.51, 0.458, 0.038),
       (0.61, 0.436, 0.034), (0.70, 0.473, 0.041)]
S8_DATA = [(0.789, 0.012), (0.815, 0.019), (0.805, 0.018)]
PLANCK_C = [(1.7502, 0.0046), (301.471, 0.089), (0.02236, 0.00015)]
W0, WA = -0.838, -0.620
OM_NU = 0.0   # massless-nu bookkeeping in classy (see header note)

def run_classy(model, h, omb, omcdm):
    cosmo = Class()
    p = {'h': h, 'omega_b': omb, 'omega_cdm': omcdm,
         'A_s': 2.10e-9, 'n_s': 0.9649,
         'tau_reio': 0.0544, 'output': 'mPk', 'P_k_max_1/Mpc': 3.0,
         'z_pk': '0, 0.38, 0.51, 0.61, 0.70'}
    if model in ('CPL', 'BPL'):
        Om_m = (omb + omcdm + OM_NU) / h**2
        Om_r = 4.15e-5
        Om_r = 4.15e-5
        p['Omega_fld'] = 1.0 - Om_m - Om_r
        p.update({'w0_fld': W0, 'wa_fld': WA, 'cs2_fld': 1.0, 'use_ppf': 'yes'})
    cosmo.set(p)
    cosmo.compute()
    return cosmo

def theory_at(model, h, omb, omcdm):
    cosmo = run_classy(model, h, omb, omcdm)
    Om_m = float(cosmo.Omega_m())
    der = cosmo.get_current_derived_parameters(['z_rec', 'rs_rec', 'da_rec'])
    zr = float(der['z_rec']); r_com = (1 + zr) * float(der['da_rec'])
    R_par = np.sqrt(Om_m) * 100 * h * r_com / CK
    l_A = np.pi * r_com / float(der['rs_rec'])
    chi_pl = float(((R_par - PLANCK_C[0][0]) / PLANCK_C[0][1])**2
                   + ((l_A - PLANCK_C[1][0]) / PLANCK_C[1][1])**2
                   + ((omb - PLANCK_C[2][0]) / PLANCK_C[2][1])**2)
    rd = float(cosmo.rs_drag())
    chi_bao = 0.0
    for (z, dm_o, dm_s, dh_o, dh_s, corr) in BAO_BINS:
        DM = (1 + z) * float(cosmo.angular_distance(z))
        DH = 1.0 / float(cosmo.Hubble(z))   # classy Hubble(z) is in 1/Mpc -> DH = c/H in Mpc
        x = np.array([DM / rd - dm_o, DH / rd - dh_o])
        cov = np.array([[dm_s**2, corr * dm_s * dh_s], [corr * dm_s * dh_s, dh_s**2]])
        chi_bao += float(x @ np.linalg.inv(cov) @ x)
    z, dm_o, dm_s = BGS
    DM = (1 + z) * float(cosmo.angular_distance(z))
    chi_bao += float(((DM / rd - dm_o) / dm_s) ** 2)
    s8_0 = float(cosmo.sigma8())
    if model in ('LCDM', 'CPL'):
        fs8 = {z: float(cosmo.scale_independent_f_sigma8(z)) for z, v, s in RSD}
        s8 = s8_0
    else:
        s8, fs8 = bpl_growth(cosmo, h, omb, omcdm, s8_0)
    chi_rsd = float(sum(((fs8[z] - v) / s) ** 2 for z, v, s in RSD))
    S8 = s8 * np.sqrt(Om_m / 0.3)
    chi_s8 = float(sum(((S8 - v) / s) ** 2 for v, s in S8_DATA))
    out = {'h': h, 'omega_b': omb, 'omega_cdm': omcdm, 'Omega_m': Om_m,
           'R': float(R_par), 'l_A': float(l_A), 'rd_Mpc': rd,
           'sigma8': float(s8), 'S8': float(S8),
           'blocks': {'Planck': chi_pl, 'BAO': float(chi_bao),
                      'RSD': chi_rsd, 'S8': chi_s8},
           'total': float(chi_pl + chi_bao + chi_rsd + chi_s8)}
    cosmo.struct_cleanup(); cosmo.empty()
    return out

def bpl_growth(cosmo, h, omb, omcdm, s8_anchor):
    Om_m0 = (omb + omcdm + OM_NU) / h**2
    Om_DE0 = 1.0 - Om_m0 - 4.15e-5
    Om_r0 = 4.15e-5
    def X(a):
        return a ** (-3 * (1 + W0 + WA)) * np.exp(3 * WA * (a - 1))
    def E2(a):
        return Om_m0 * a**-3 + Om_r0 * a**-4 + Om_DE0 * X(a)
    def Om_m(a):
        return Om_m0 * a**-3 / E2(a)
    def Om_DE(a):
        return Om_DE0 * X(a) / E2(a)
    def dlnH(a):
        num = (-3 * Om_m0 * a**-3 - 4 * Om_r0 * a**-4
               + Om_DE0 * X(a) * (-3 * (1 + W0 + WA * (1 - a))))
        return num / (2 * E2(a))
    OmDE1 = Om_DE(1.0)
    def mu(a):
        aB = -0.280 * Om_DE(a) / OmDE1
        aK = 1.400 * Om_DE(a) / OmDE1
        dOmDE = Om_DE(a) * (-3 * (1 + W0 + WA * (1 - a)) - 2 * dlnH(a))
        adotB = -0.280 * dOmDE / OmDE1
        N = (2 - aB) * (-dlnH(a) + aB / 2) + adotB
        return aB**2 / (2 * N)
    def grow(mu_fun):
        def rhs(x, y):
            av = np.exp(x)
            return [y[1], -(2.0 + dlnH(av)) * y[1]
                    + 1.5 * Om_m(av) * (1.0 + float(mu_fun(av))) * y[0]]
        return solve_ivp(rhs, [np.log(0.01), 0.0], [0.01, 0.01],
                         method='LSODA', rtol=1e-10, atol=1e-13, dense_output=True)
    s0 = grow(lambda av: 0.0); sm = grow(mu)
    D0 = float(s0.sol(0.0)[0]); Dm = float(sm.sol(0.0)[0])
    s8 = s8_anchor * Dm / D0
    fs8 = {}
    for z, v, s in RSD:
        av = 1 / (1 + z)
        Dv, Dp = sm.sol(np.log(av))
        fs8[z] = float(Dp / Dv) * s8 * float(Dv) / Dm
    return s8, fs8

HIS = {'LCDM': dict(h=0.6649, Om=0.3260, tot=33.86, blocks=[1.31, 25.26, 2.69, 4.57]),
       'CPL': dict(h=0.6639, Om=0.3270, tot=24.36, blocks=[1.42, 17.29, 2.75, 2.87]),
       'BPL': dict(h=0.6656, Om=0.3247, tot=21.92, blocks=[0.89, 16.37, 2.17, 2.50])}
results = {}
for model in ('LCDM', 'CPL', 'BPL'):
    hp = HIS[model]
    omb0 = 0.02211 if model == 'BPL' else 0.02236
    omcdm0 = hp['Om'] * hp['h']**2 - omb0 - OM_NU
    at_his = theory_at(model, hp['h'], omb0, omcdm0)
    at_his['his_printed'] = {'total': hp['tot'], 'blocks_Planck_BAO_RSD_S8': hp['blocks'],
                             'S8': {'LCDM': 0.7830, 'CPL': 0.7882, 'BPL': 0.7897}[model]}
    def neg(x):
        h, omb, omcdm = x
        if not (0.55 < h < 0.85 and 0.018 < omb < 0.026 and 0.08 < omcdm < 0.16):
            return 1e6
        try:
            return theory_at(model, h, omb, omcdm)['total']
        except Exception:
            return 1e6
    best = None
    for x0 in ((hp['h'], omb0, omcdm0), (0.6736, 0.02236, 0.1200)):
        r = minimize(neg, x0, method='Nelder-Mead',
                     options={'maxiter': 90, 'xatol': 1e-4, 'fatol': 1e-3})
        if best is None or r.fun < best.fun:
            best = r
    bf = theory_at(model, *best.x)
    bf['his_printed'] = at_his['his_printed']
    results[model] = {'at_his_point': at_his, 'our_bestfit': bf}
    with open(os.path.join(OUT, f'fit_{model}.json'), 'w') as f:
        json.dump(results[model], f, indent=1)
    with open(os.path.join(CKPT, f'fit-{model}.json'), 'w') as f:
        json.dump(results[model], f, indent=1)
    print(model, 'at-his total %.2f (his %.2f) | our bestfit total %.2f at h=%.4f Om=%.4f'
          % (at_his['total'], hp['tot'], bf['total'], bf['h'], bf['Omega_m']), flush=True)
with open(os.path.join(OUT, 'fit_results.json'), 'w') as f:
    json.dump(results, f, indent=1)
print('FIT ATTEMPT DONE')
