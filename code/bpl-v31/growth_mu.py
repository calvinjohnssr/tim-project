#!/usr/bin/env python3
"""BPL-EFT v3.1 audit -- growth with mu(a) (item 5) + BS numerator (item 3).

Backgrounds (same budget as the Boltzmann / open-questions runs):
  Omega_m0 = 0.29891339914269255 (CLASS-derived, incl. ncdm), Omega_DE0 = 0.7025,
  closure residue -0.00149224503827039, Omega_r0 = 7.87e-5.
  CPL:  w(a) = -0.838 - 0.620 (1-a);  X(a) analytic.
  Refit tanh (v3.1's tanh benchmark): w(a) = -1 + 0.527 tanh((a-0.739)/0.800);
  X(a) by quadrature of dlnX/dlna = -3(1+w).

Growth: Tim's printed QS equation, D'' + [2 + dlnH/dlna] D' - (3/2) Om_m(a)
[1 + mu(a)] D = 0, primes d/dlna, from a = 0.01 with D = D' = a.
mu forms: (i) mu = 0; (ii) constant mu0 (labelled: v3.1 supplies mu(a) only
through alpha functions it does not give); (iii) DESI-form sensitivity:
mu(a) = mu0 * Om_DE(a)/Om_DE(1), the time dependence of the DESI 2024 VII
mu_0 posterior Tim compares against.
sigma8 transfer: sigma8(mu) = sigma8(mu=0 anchor) * D_mu(1)/D_0(1), both ODEs
on the same background (early-time normalisation identical; the anchor is the
CLASS value for CPL, 0.7916244, and the open-questions integrator value for
the refit tanh, 0.7914818).

Planck-base test: Omega_m0 = 0.3152, w = -1, Omega_DE0 = 1 - Om_m0 - Om_r0,
no residue; sigma8 by early-normalisation transfer from the DESI-base LCDM
ODE (D ratio), anchored to CLASS LCDM sigma8 = 0.7877503 -- labelled
approximate (same A_s, matter-era start).

BS numerator (alpha_M = alpha_T = 0, a = 1): two printed forms in the
literature differ by an explicit matter term; we evaluate both:
  form A: N = (2-aB)(-dH/H2 + aB/2) + adotB/H
  form B: N = form A - (3/2) Om_m(1)
with adotB = 0, and solve for the adotB/H that makes N equal the lock's
implied D*c_s^2 (mu0 = aB^2/(2 D c_s^2)) -- i.e. the consistency condition
among his three printed numbers (aB0, mu0, c_s^2 range).
Outputs: output/growth_results.json
"""
import json, os
import numpy as np
from scipy.integrate import solve_ivp, cumulative_trapezoid

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'output')
os.makedirs(OUT, exist_ok=True)

OM_M0 = 0.29891339914269255
OM_R0 = 7.87e-5
OM_DE0 = 0.7025
RES = -0.00149224503827039
RSD = [(0.38, 0.497, 0.045), (0.51, 0.458, 0.038),
       (0.61, 0.436, 0.034), (0.70, 0.473, 0.041)]
S8_DATA = [(0.789, 0.012), (0.815, 0.019), (0.805, 0.018)]
GATE_Z = [0.38, 0.51, 0.61, 0.70, 1.00, 1.48]

A_GRID = np.logspace(-3, 0, 6000)
X_GRID = np.log(A_GRID)


def X_cpl(a):
    w0, wa = -0.838, -0.620
    return a ** (-3 * (1 + w0 + wa)) * np.exp(3 * wa * (a - 1))


def w_cpl(a):
    return -0.838 - 0.620 * (1 - a)


def w_tanh_refit(a):
    return -1.0 + 0.527 * np.tanh((a - 0.739) / 0.800)


def X_tanh_refit(a):
    integ = cumulative_trapezoid(-3 * (1 + w_tanh_refit(A_GRID)), X_GRID, initial=0.0)
    lnX = integ - integ[-1]
    return np.exp(np.interp(np.log(a), X_GRID, lnX))


class Bg:
    def __init__(self, name, Xfun, om_m0=OM_M0, om_de0=OM_DE0, res=RES, wfun=None):
        self.name = name
        self.Xfun = Xfun
        self.wfun = wfun
        self.om_m0, self.om_de0, self.res = om_m0, om_de0, res

    def E(self, a):
        return np.sqrt(self.om_m0 * a**-3 + OM_R0 * a**-4
                       + self.om_de0 * self.Xfun(a) + self.res)

    def Om_m(self, a):
        return self.om_m0 * a**-3 / self.E(a)**2

    def Om_DE(self, a):
        return (self.om_de0 * self.Xfun(a) + self.res) / self.E(a)**2

    def dlnH_dlna(self, a):
        # analytic: d ln H / d ln a = [ -3 Om_m a^-3 - 4 Om_r a^-4
        #     + Om_DE0 X(a) * (-3 (1 + w(a))) ] / (2 E^2)
        # (wfun required; for LCDM w = -1 the DE term vanishes)
        w = self.wfun(a) if self.wfun is not None else -1.0
        num = (-3 * self.om_m0 * a**-3 - 4 * OM_R0 * a**-4
               + self.om_de0 * self.Xfun(a) * (-3 * (1 + w)))
        return num / (2 * self.E(a)**2)

    def dH_H2_today(self):
        # Hdot/H^2 = -(3/2)[Om_m + (1+w) Om_DE] at a=1 (radiation negligible)
        return self.dlnH_dlna(1.0)


def grow(bg, mu_fun):
    """Solve Tim's QS growth equation; return callable D(a), f(a)."""
    def rhs(x, y):
        a = np.exp(x)
        fr = 2.0 + bg.dlnH_dlna(a)
        src = 1.5 * bg.Om_m(a) * (1.0 + mu_fun(a))
        return [y[1], -fr * y[1] + src * y[0]]
    a0 = 0.01
    sol = solve_ivp(rhs, [np.log(a0), 0.0], [a0, a0], method='LSODA',
                    rtol=1e-10, atol=1e-13, dense_output=True)
    def D(a):
        return float(sol.sol(np.log(a))[0])
    def f(a):
        Dv, Dp = sol.sol(np.log(a))
        return float(Dp / Dv)
    return D, f


def score(bg, mu_fun, s8_anchor, om_m0_for_S8):
    D0, _ = grow(bg, lambda a: 0.0)
    Dm, fm = grow(bg, mu_fun)
    s8_0 = s8_anchor * Dm(1.0) / D0(1.0)
    S8 = s8_0 * np.sqrt(om_m0_for_S8 / 0.3)
    fs8 = {}
    for z in GATE_Z:
        a = 1 / (1 + z)
        fs8[str(z)] = fm(a) * s8_0 * Dm(a) / Dm(1.0)
    chi_rsd = sum(((fs8[str(z)] - v) / s) ** 2 for z, v, s in RSD)
    chi_s8 = sum(((S8 - v) / s) ** 2 for v, s in S8_DATA)
    return {'sigma8_0': s8_0, 'S8': float(S8), 'fsigma8': fs8,
            'chi2_RSD4': chi_rsd, 'chi2_S8': float(chi_s8),
            'growth_enhancement_D1_pct': 100.0 * (Dm(1.0) / D0(1.0) - 1)}


R = {}
cpl = Bg('CPL', X_cpl, wfun=w_cpl)
tanh = Bg('tanh_refit', X_tanh_refit, wfun=w_tanh_refit)

R['CPL_mu0'] = score(cpl, lambda a: 0.0, 0.7916244247217222, OM_M0)
R['tanh_mu0'] = score(tanh, lambda a: 0.0, 0.791481841211351, OM_M0)

cases = [
    ('CPL', cpl, 0.7916244247217222, [('v3.1 mu0=+0.0488 const', 0.0488),
                                      ('docA mu0=+0.114 const', 0.114)]),
    ('tanh', tanh, 0.791481841211351, [('v3.1 mu0=+0.0199 const', 0.0199),
                                       ('docA mu0=+0.143 const', 0.143)]),
]
for lab, bg, anchor, mus in cases:
    for mname, mu0 in mus:
        R[f'{lab} | {mname}'] = score(bg, lambda a, m=mu0: m, anchor, OM_M0)
        R[f'{lab} | {mname} [DESI-form mu(a)]'] = score(
            bg, lambda a, m=mu0, b=bg: m * b.Om_DE(a) / b.Om_DE(1.0), anchor, OM_M0)

# Planck-base test (approximate early-normalisation transfer)
lcdm_desi = Bg('lcdm_desi_base', lambda a: np.ones_like(np.atleast_1d(a)) if np.ndim(a) else 1.0)
# X=1 for LCDM; handle scalar/array uniformly:
def X_one(a):
    return np.ones_like(np.asarray(a, dtype=float)) if np.ndim(a) else 1.0
lcdm_desi = Bg('lcdm_desi', X_one, wfun=lambda a: -1.0)
planck = Bg('lcdm_planck_base', X_one, om_m0=0.3152,
            om_de0=1 - 0.3152 - OM_R0, res=0.0, wfun=lambda a: -1.0)
D_desi, _ = grow(lcdm_desi, lambda a: 0.0)
D_pl, _ = grow(planck, lambda a: 0.0)
s8_planck_anchor = 0.7877502728052206 * D_pl(1.0) / D_desi(1.0)
R['planck_base_mu0_approx'] = {'sigma8_anchor_transferred': s8_planck_anchor,
    **score(planck, lambda a: 0.0, s8_planck_anchor, 0.3152)}
R['planck_base_mu0.143_approx'] = score(planck, lambda a: 0.143, s8_planck_anchor, 0.3152)

# ---- item 3: BS numerator at a = 1 ----
R['BS_numerator'] = {}
lockDc2 = {'CPL': 0.8032786885245903, 'tanh': 0.907035175879397}
for lab, bg, aB in (('CPL', cpl, -0.280), ('tanh', tanh, -0.190)):
    dH = bg.dlnH_dlna(1.0)   # = Hdot/H^2
    NA = (2 - aB) * (-dH + aB / 2)
    NB = NA - 1.5 * bg.Om_m(1.0)
    R['BS_numerator'][lab] = {
        'Hdot_over_H2_today': dH, 'alpha_B0': aB,
        'N_formA_adotB0': NA, 'N_formB_adotB0': NB,
        'lock_D_times_cs2': lockDc2[lab],
        'adotB_over_H_needed_formA': lockDc2[lab] - NA,
        'adotB_over_H_needed_formB': lockDc2[lab] - NB,
        'cs2_if_D_from_lock_and_N_formA': None}
    # if D takes the value implied by the lock at cs2 in his range, what cs2
    # does the numerator give? cs2 = N/D with D = Dc2/cs2 -> cs2 = sqrt(N/Dc2)... solve:
    # D = N/cs2 and D*cs2 = Dc2  =>  N = Dc2 => only if consistent; report cs2 for
    # D at the two ends of the alpha_K band instead: D s.t. alphaK in [0.5, 3]:
    row = R['BS_numerator'][lab]
    for aK in (0.5, 1.0, 2.0, 3.0):
        D = aK + 1.5 * aB**2
        row[f'cs2_formA_alphaK={aK}'] = NA / D
        row[f'cs2_formB_alphaK={aK}'] = NB / D

with open(os.path.join(OUT, 'growth_results.json'), 'w') as f:
    json.dump(R, f, indent=1)
for k, v in R.items():
    if isinstance(v, dict) and 'sigma8_0' in v:
        print(f"{k:55s} s8={v['sigma8_0']:.4f} S8={v['S8']:.4f} "
              f"chiRSD={v['chi2_RSD4']:.3f} chiS8={v['chi2_S8']:.3f} "
              f"dD1={v['growth_enhancement_D1_pct']:+.2f}%")
print(json.dumps(R['BS_numerator'], indent=1))
print('GROWTH DONE')
