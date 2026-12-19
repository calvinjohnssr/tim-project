#!/usr/bin/env python3
"""BPL-EFT v4.1 audit -- stability trajectories + implied mu(a) + growth.

v4.1 files, for the first time, alpha trajectories:
    alpha_B(a) = -0.280 * Omega_DE(a),  alpha_K(a) = 1.400 * Omega_DE(a),
    alpha_M = alpha_T = 0,
on the CPL background (w0 = -0.838, wa = -0.620). Two readings:
  (N) normalised -- alpha_i(a) = alpha_i0 * Omega_DE(a)/Omega_DE(1), the
      hi_class propto_omega convention of his own Section 5 block
      (alpha_B(1) = -0.280, alpha_K(1) = 1.400);
  (L) literal -- as printed (alpha_B(1) = -0.280*Omega_DE(1)).
Background: v4.1's floated BPL base (h = 0.6656, omega_b = 0.02211,
omega_cdm = 0.12133, omega_nu = 0.000644 -> Omega_m0 = 0.325229,
Omega_DE0 = 0.674729 by closure, Omega_r0 = 4.2e-5). A second pass on the
v3.1-era record base (Omega_m0 = 0.298913) checks base sensitivity.

c_s^2 via the Bellini-Sawicki numerator in the two printed forms used by
the v3.1 audit (project precedent):
  form A: N = (2-aB)(-Hdot/H^2 + aB/2) + adotB/H
  form B: N = form A - (3/2) Omega_m(a)
  c_s^2 = N / D,  D = alpha_K + (3/2) alpha_B^2,  Q_s ~ D/(1+alpha_B)^2.
mu(a) = alpha_B^2 / (2 D c_s^2) (quasi-static, his formula).
Growth: Tim's printed QS equation with the implied mu(a) (form A,
normalised), sigma8 by early-normalisation transfer from a stock-CLASS
run of the same background (A_s = 2.10e-9, the Boltzmann package value).
Outputs: output/stability_growth_results.json
"""
import json, os
import numpy as np
from scipy.integrate import solve_ivp

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'output')
os.makedirs(OUT, exist_ok=True)
RSD = [(0.38, 0.497, 0.045), (0.51, 0.458, 0.038),
       (0.61, 0.436, 0.034), (0.70, 0.473, 0.041)]
S8_DATA = [(0.789, 0.012), (0.815, 0.019), (0.805, 0.018)]

W0, WA = -0.838, -0.620

def make_bg(Om_m0, Om_DE0, Om_r0=4.2e-5):
    def X(a):
        return a ** (-3 * (1 + W0 + WA)) * np.exp(3 * WA * (a - 1))
    def w(a):
        return W0 + WA * (1 - a)
    def E2(a):
        return Om_m0 * a**-3 + Om_r0 * a**-4 + Om_DE0 * X(a)
    def Om_m(a):
        return Om_m0 * a**-3 / E2(a)
    def Om_DE(a):
        return Om_DE0 * X(a) / E2(a)
    def dlnH_dlna(a):
        num = (-3 * Om_m0 * a**-3 - 4 * Om_r0 * a**-4
               + Om_DE0 * X(a) * (-3 * (1 + w(a))))
        return num / (2 * E2(a))
    def dlnOmDE_dlna(a):
        return -3 * (1 + w(a)) - 2 * dlnH_dlna(a)
    return dict(X=X, w=w, E2=E2, Om_m=Om_m, Om_DE=Om_DE,
                dlnH_dlna=dlnH_dlna, dlnOmDE_dlna=dlnOmDE_dlna)

def trajectories(bg, reading):
    OmDE1 = bg['Om_DE'](1.0)
    def scale(a):
        return bg['Om_DE'](a) / OmDE1 if reading == 'N' else bg['Om_DE'](a)
    def aB(a):
        return -0.280 * scale(a)
    def aK(a):
        return 1.400 * scale(a)
    def adotB_H(a):
        # d alpha_B / d ln a = alpha_B0 * d(scale)/dlna ; scale ~ Om_DE(a) in both readings
        return -0.280 * bg['Om_DE'](a) * bg['dlnOmDE_dlna'](a) / (OmDE1 if reading == 'N' else 1.0)
    return aB, aK, adotB_H

def analyse(bg, reading, label):
    aB, aK, adotB_H = trajectories(bg, reading)
    a = np.logspace(np.log10(0.05), 0, 4000)
    D = aK(a) + 1.5 * aB(a)**2
    NA = (2 - aB(a)) * (-bg['dlnH_dlna'](a) + aB(a) / 2) + adotB_H(a)
    NB = NA - 1.5 * bg['Om_m'](a)
    csA, csB = NA / D, NB / D
    muA = aB(a)**2 / (2 * D * csA)
    muB = aB(a)**2 / (2 * D * csB)
    i1 = -1
    out = {'label': label, 'reading': reading,
           'alpha_B_today': float(aB(1.0)), 'alpha_K_today': float(aK(1.0)),
           'D_today': float(D[i1]), 'D_min_on_[0.05,1]': float(D.min()),
           'D_positive_everywhere': bool((D > 0).all()),
           'one_plus_alphaB_min': float((1 + aB(a)).min()),
           'cs2_formA_today': float(csA[i1]), 'cs2_formB_today': float(csB[i1]),
           'mu_formA_today': float(muA[i1]), 'mu_formB_today': float(muB[i1]),
           'his_printed_mu0': 0.0488, 'his_printed_cs2_band': [0.52, 0.61],
           'cs2_formA_min_a>=0.3': float(csA[a >= 0.3].min()),
           'cs2_formA_max_a>=0.3': float(csA[a >= 0.3].max()),
           'cs2_formA_at_a=0.1': float(csA[np.argmin(np.abs(a - 0.1))]),
           'cs2_formA_positive_everywhere': bool((csA > 0).all()),
           'cs2_formB_positive_everywhere': bool((csB > 0).all()),
           'cs2_formB_min': float(csB.min()), 'cs2_formB_max_a>=0.3': float(csB[a >= 0.3].max()),
           'mu_formA_profile': {f'a={av}': float(muA[np.argmin(np.abs(a - av))])
                                for av in (0.3, 0.5, 0.7, 0.9, 1.0)},
           'adotB_over_H_today': float(adotB_H(1.0)),
           'Hdot_H2_today': float(bg['dlnH_dlna'](1.0))}
    return out, (a, muA)

R = {}
bgB = make_bg(0.32522889989367604, 0.6747291001063239)   # v4.1 floated base, closure
bgA = make_bg(0.29891339914269255, 0.701007755)           # record base (closure-corrected)
for bg, bl in ((bgB, 'baseB_v41'), (bgA, 'baseA_record')):
    for reading in ('N', 'L'):
        out, _ = analyse(bg, reading, f'{bl}_{reading}')
        R[f'{bl}_{reading}'] = out

# ---- growth with the implied mu(a): form A, normalised, base B ----
bg = bgB
aB, aK, adotB_H = trajectories(bg, 'N')
def mu_traj(a):
    a = np.asarray(a, dtype=float)
    D = aK(a) + 1.5 * aB(a)**2
    NA = (2 - aB(a)) * (-bg['dlnH_dlna'](a) + aB(a) / 2) + adotB_H(a)
    return aB(a)**2 / (2 * NA)          # mu = aB^2/(2 D cs2) = aB^2/(2 N)
def grow(mu_fun):
    def rhs(x, y):
        av = np.exp(x)
        fr = 2.0 + bg['dlnH_dlna'](av)
        src = 1.5 * bg['Om_m'](av) * (1.0 + float(mu_fun(av)))
        return [y[1], -fr * y[1] + src * y[0]]
    sol = solve_ivp(rhs, [np.log(0.01), 0.0], [0.01, 0.01], method='LSODA',
                    rtol=1e-10, atol=1e-13, dense_output=True)
    return sol
# stock-CLASS anchor for the same background (mu = 0 physics of stock CLASS CPL)
from classy import Class
cosmo = Class()
cosmo.set({'h': 0.6656, 'omega_b': 0.02211, 'omega_cdm': 0.12133,
           'A_s': 2.10e-9, 'n_s': 0.9649, 'tau_reio': 0.0544,
           'Omega_fld': 0.6747291001063239 - 0.000644 / 0.6656**2 * 0 + 0.0,
           'w0_fld': W0, 'wa_fld': WA, 'cs2_fld': 1.0, 'use_ppf': 'yes',
           'Omega_ncdm': 0.000644 / 0.6656**2, 'm_ncdm': 0.06, 'N_ncdm': 1,
           'output': 'mPk', 'P_k_max_1/Mpc': 3.0, 'z_pk': '0, 0.38, 0.51, 0.61, 0.70'})
cosmo.compute()
s8_anchor = cosmo.sigma8()
R['classy_anchor'] = {'sigma8_mu0_stockCLASS_CPL_baseB': float(s8_anchor),
                      'Omega_m_classy': float(cosmo.Omega_m()),
                      'note': 'A_s = 2.10e-9 (Boltzmann package value); stock CLASS, cs2_fld=1, PPF'}
sol0 = grow(lambda av: 0.0)
solm = grow(mu_traj)
D0 = float(sol0.sol(0.0)[0]); Dm = float(solm.sol(0.0)[0])
s8 = s8_anchor * Dm / D0
Om_m0 = 0.32522889989367604
S8 = s8 * np.sqrt(Om_m0 / 0.3)
fs8 = {}
for z, v, s in RSD:
    av = 1 / (1 + z)
    Dv, Dp = solm.sol(np.log(av))
    fs8[z] = float(Dp / Dv) * s8 * float(Dv) / Dm
chi_rsd = sum(((fs8[z] - v) / s) ** 2 for z, v, s in RSD)
chi_s8 = sum(((S8 - v) / s) ** 2 for v, s in S8_DATA)
R['growth_trajectory_mu'] = {
    'sigma8': float(s8), 'S8': float(S8), 'fsigma8': {str(k): v for k, v in fs8.items()},
    'chi2_RSD4': float(chi_rsd), 'chi2_S8': float(chi_s8),
    'growth_enhancement_D1_pct': 100.0 * (Dm / D0 - 1),
    'his_printed_at_his_point': {'S8': 0.7897, 'chi2_RSD_block': 2.17, 'chi2_S8_block': 2.50},
    'implied_sigma8_from_his_S8_and_Om_m': 0.7897 / np.sqrt(0.3247 / 0.3)}
cosmo.struct_cleanup(); cosmo.empty()
with open(os.path.join(OUT, 'stability_growth_results.json'), 'w') as f:
    json.dump(R, f, indent=1)
print(json.dumps(R, indent=1))
print('STABILITY+ GROWTH DONE')
