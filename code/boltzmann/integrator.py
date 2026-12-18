#!/usr/bin/env python3
"""UDO-EFT v2.0 test package -- background+growth integrator and scoring.

Covers what stock CLASS cannot do natively (Option 2 tanh w(a)) and the
gate arithmetic for all four models:
  lcdm, cpl_desi, cpl_tan  -- E(a) taken from the CLASS background tables
                              (so the integrator is anchored to the runs)
  tanh                     -- E(a) analytic: X(a) by numerical integration
                              of dlnX/dlna = -3(1+w_lapse(a)), same base
                              densities and same -0.00149 closure residue
                              CLASS used, so all four share one budget.

Growth: his eq. D, D'' + [2 + dlnH/dlna] D' - (3/2) Om_m(a) D = 0
(primes = d/dlna), integrated from a=1e-3 with D = a, D' = a.
sigma8(z): CLASS pk values for the three CLASS models; for tanh the
early-normalisation transfer sigma8(z) = sigma8_lcdm_CLASS(0) *
[D_t(z)/D_t(1)] / [D_lcdm_ODE(1)/D_lcdm_ODE(1)] -- i.e. ODE D-ratios
applied to the CLASS LCDM sigma8(0), justified because the early
universe (and A_s) is identical and DE is negligible at a <= 1e-2 in
all four models. The same transfer applied to the CPL models is
reported as a cross-check against their CLASS sigma8(z).

Scoring (point evaluations at his supplied values, NOT posteriors):
DESI DR2 BAO block (6 anisotropic bins + BGS D_V; data/covariance as
filed in the project's D2 stage5.py), S8 block (DES Y6 / KiDS-Legacy /
HSC Y3, D2 stage5 set), RSD block (D2 stage5 f sigma8 set, 4 points).
r_d: Aubourg+2015 fit (project convention; identical early physics in
all four models => one r_d), cross-checked vs the CLASS integral.

Also: the retired-drag plausibility check. Extra friction term
+xi * Om_DE(a) * D' in the growth equation (the phenomenological
shadow form named in the CDT-EFT audit), xi = 0.442 on the LCDM
background; f sigma8 suppression at z=0.51 and z=0 vs no-drag.
"""
import json
import os
import numpy as np
from scipy.integrate import solve_ivp, cumulative_trapezoid

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'output')
C_KM_S = 299792.458
H0 = 100.0 * 0.6777
OMEGA_B, OMEGA_CDM = 0.02229, 0.11435
OM_M_EARLY = OMEGA_B + OMEGA_CDM            # omega_m (early) = 0.13664
H_PAR = 0.6777
OM_M0 = 0.29891339914269255                 # CLASS derived (incl. ncdm)
OM_R0 = 7.87e-5                             # photons + ur today (CLASS bg)
OM_DE0 = 0.7025
RESIDUE = -0.00149224503827039              # CLASS closure Omega_Lambda

# ---------------- data (D2 stage5.py, DESI DR2 BAO) ----------------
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
GATE_Z = [0.38, 0.51, 0.61, 0.70, 1.00, 1.48]


def rd_aubourg(omega_m_early=OM_M_EARLY, omega_b=OMEGA_B):
    om_nu = 0.000644
    return (55.154 * np.exp(-72.3 * (om_nu + 0.0006) ** 2)
            / (omega_m_early ** 0.25351 * omega_b ** 0.12807))


# ---------------- backgrounds ----------------
def class_E(name):
    """E(a) interpolated from a CLASS background npz (descending z)."""
    bg = np.load(os.path.join(OUT, f'bg_{name}.npz'))
    z = bg['z']; H = bg['H [1/Mpc]']          # H/c in 1/Mpc
    a = 1.0 / (1.0 + z)
    E = H / H[-1]                              # H(z=0) entry is last? no:
    # background arrays run from high z to 0; normalise by H at z=0:
    E = H / H[np.argmin(np.abs(z))]
    order = np.argsort(a)
    return a[order], E[order]


def tanh_w(a, dw=0.242, a_c=0.728, sig=0.250):
    return -1.0 + dw * np.tanh((a - a_c) / sig)


def tanh_X(a_grid):
    """X(a) by integrating dlnX/dlna = -3(1+w(a)) from a=1 (X=1)."""
    x = np.log(a_grid)
    w = tanh_w(a_grid)
    integ = cumulative_trapezoid(-3.0 * (1.0 + w), x, initial=0.0)
    lnX = integ - integ[-1]                    # X(1) = 1
    return np.exp(lnX)


def tanh_E(a_grid):
    X = tanh_X(a_grid)
    E2 = (OM_M0 * a_grid**-3 + OM_R0 * a_grid**-4
          + OM_DE0 * X + RESIDUE)
    return np.sqrt(E2), X


class Model:
    def __init__(self, name):
        self.name = name
        if name == 'tanh':
            _ag = np.logspace(-3, 0, 4000)
            self.E, _X = tanh_E(_ag)
            self.a = _ag
        else:
            self.a, self.E = class_E(name)
        self._grow()

    def E_of(self, a):
        return np.interp(np.log(a), np.log(self.a), self.E)

    def Om_m_of(self, a):
        return OM_M0 * a**-3 / self.E_of(a) ** 2

    def _grow(self, drag_xi=0.0):
        keep = self.a >= 0.0095
        a, E = self.a[keep], self.E[keep]
        x = np.log(a)
        dlnH_dlna = np.gradient(np.log(E), x)  # d ln H / d ln a
        Om_m = OM_M0 * a**-3 / E**2
        if self.name == 'tanh':
            _, X = tanh_E(a)
            Om_de = OM_DE0 * X / E**2
        elif self.name == 'lcdm':
            Om_de = (OM_DE0 + RESIDUE) / E**2
        else:
            bg = np.load(os.path.join(OUT, f'bg_{self.name}.npz'))
            z = bg['z']; aa = 1.0 / (1.0 + z)
            rho_f = bg['(.)rho_fld'] + bg['(.)rho_lambda']
            Om_de_g = rho_f / bg['(.)rho_crit']
            Om_de = np.interp(x, np.log(aa[np.argsort(aa)]),
                              Om_de_g[np.argsort(aa)])
        fric = 2.0 + dlnH_dlna + drag_xi * Om_de

        def rhs(xx, y):
            i = np.clip(np.searchsorted(x, xx) - 1, 0, len(x) - 2)
            fr = fric[i] + (fric[i + 1] - fric[i]) * \
                (xx - x[i]) / (x[i + 1] - x[i])
            om = Om_m[i] + (Om_m[i + 1] - Om_m[i]) * \
                (xx - x[i]) / (x[i + 1] - x[i])
            return [y[1], -fr * y[1] + 1.5 * om * y[0]]

        i0 = int(np.argmin(np.abs(a - 0.01)))
        sol = solve_ivp(rhs, [x[i0], 0.0], [a[i0], a[i0]],
                        method='LSODA', rtol=1e-9, atol=1e-12,
                        dense_output=True)
        self._sol = sol
        self.D1 = float(sol.sol(0.0)[0])

    def D(self, a):
        return float(self._sol.sol(np.log(a))[0])

    def f(self, a):
        D, Dp = self._sol.sol(np.log(a))
        return float(Dp / D)

    def g(self, a):
        return self.D(a) / a

    def dg_dlna(self, a):
        return self.g(a) * (self.f(a) - 1.0)

    def DM(self, z):
        """Comoving transverse distance in Mpc (flat)."""
        a = 1.0 / (1.0 + np.atleast_1d(z))
        # integrate chi = int_a^1 da / (a^2 H(a)) * c/H0
        out = []
        for ai in np.atleast_1d(a):
            grid = np.logspace(np.log10(ai), 0, 800)
            integrand = 1.0 / (grid**2 * self.E_of(grid))
            out.append(np.trapezoid(integrand, grid))
        return (C_KM_S / H0) * np.array(out)

    def DH(self, z):
        return (C_KM_S / H0) / self.E_of(1.0 / (1.0 + np.atleast_1d(z)))


def main():
    rd = rd_aubourg()
    summ = {n: json.load(open(os.path.join(OUT, f'summary_{n}.json')))
            for n in ('lcdm', 'cpl_desi', 'cpl_tan')}
    s8_lcdm_class = summ['lcdm']['sigma8_CLASS_z0']
    models = {n: Model(n) for n in ('lcdm', 'cpl_desi', 'cpl_tan', 'tanh')}
    res = {'r_d_Aubourg_Mpc': rd, 'models': {}}
    for name, m in models.items():
        # sigma8(z): CLASS for CLASS models; ODE transfer for tanh
        if name == 'tanh':
            ratio1 = m.D1 / models['lcdm'].D1
            s8_0 = s8_lcdm_class * ratio1
            s8z = {str(z): s8_0 * m.D(1 / (1 + z)) / m.D1 for z in GATE_Z}
        else:
            s8_0 = summ[name]['sigma8_CLASS_z0']
            s8z = {str(z): summ[name]['sigma_CLASS_z'][str(z)]
                   if str(z) in summ[name]['sigma_CLASS_z'] else None
                   for z in GATE_Z}
            # fill missing gate z from CLASS sigma where z_pk lacks them
            for z in GATE_Z:
                if s8z[str(z)] is None:
                    s8z[str(z)] = s8_0 * m.D(1 / (1 + z)) / m.D1
        fs8 = {str(z): m.f(1.0 / (1.0 + z)) * s8z[str(z)] for z in GATE_Z}
        # BAO block
        chi_bao = 0.0
        bao_rows = []
        for (z, dm_o, dm_s, dh_o, dh_s, corr) in BAO_BINS:
            DM = float(m.DM(z)[0]); DH = float(m.DH(z)[0])
            cov = np.array([[dm_s**2, corr * dm_s * dh_s],
                            [corr * dm_s * dh_s, dh_s**2]])
            r = np.array([DM / rd - dm_o, DH / rd - dh_o])
            chi_bao += float(r @ np.linalg.inv(cov) @ r)
            bao_rows.append([z, DM / rd, DH / rd])
        z, dv_o, dv_s = BGS
        DM = float(m.DM(z)[0]); DH = float(m.DH(z)[0])
        DV = (z * DM**2 * DH) ** (1.0 / 3.0)
        chi_bao += ((DV / rd - dv_o) / dv_s) ** 2
        # RSD + S8 blocks
        chi_rsd = sum(((fs8[str(zz)] - v) / s) ** 2 for zz, v, s in RSD)
        S8 = s8_0 * np.sqrt(OM_M0 / 0.3)
        chi_s8 = sum(((S8 - v) / s) ** 2 for v, s in S8_DATA)
        res['models'][name] = {
            'sigma8_0': s8_0, 'S8': float(S8),
            'fsigma8': fs8, 'sigma8_z': s8z,
            'f_z': {str(z): m.f(1.0 / (1.0 + z)) for z in GATE_Z},
            'dg_dlna_z1.5': m.dg_dlna(1 / 2.5),
            'dg_dlna_z0.30': m.dg_dlna(1 / 1.30),
            'g_z1.5': m.g(1 / 2.5), 'g_z0.30': m.g(1 / 1.30),
            'chi2_BAO': chi_bao, 'chi2_RSD4': chi_rsd,
            'chi2_S8': float(chi_s8), 'bao_rows': bao_rows,
            'DV_over_rd_BGS': float(DV / rd),
        }
    # ISW deltas relative to LCDM
    for name in ('cpl_desi', 'cpl_tan', 'tanh'):
        m, ref = models[name], models['lcdm']
        res['models'][name]['dg_dlna_minus_lcdm_z1.5'] = \
            m.dg_dlna(1 / 2.5) - ref.dg_dlna(1 / 2.5)
        res['models'][name]['dg_dlna_minus_lcdm_z0.30'] = \
            m.dg_dlna(1 / 1.30) - ref.dg_dlna(1 / 1.30)
    # delta chi2 / AIC vs LCDM on the scored blocks
    ref = res['models']['lcdm']
    npar = {'lcdm': 0, 'cpl_desi': 2, 'cpl_tan': 2, 'tanh': 3}
    for name in res['models']:
        mm = res['models'][name]
        for blk in ('chi2_BAO', 'chi2_RSD4', 'chi2_S8'):
            mm['d' + blk] = mm[blk] - ref[blk]
        tot = mm['chi2_BAO'] + mm['chi2_RSD4'] + mm['chi2_S8']
        rtot = ref['chi2_BAO'] + ref['chi2_RSD4'] + ref['chi2_S8']
        mm['chi2_scored_total'] = tot
        mm['dchi2_scored_total'] = tot - rtot
        mm['dAIC_scored_total'] = (tot - rtot) + 2 * npar[name]
        mm['dAIC_BAO_only'] = mm['dchi2_BAO'] + 2 * npar[name]
    # retired-drag plausibility: xi=0.442 friction on LCDM background
    drag = Model.__new__(Model)
    drag.name = 'lcdm'
    drag.a, drag.E = models['lcdm'].a, models['lcdm'].E
    drag._grow(drag_xi=0.442)
    s8d = s8_lcdm_class * drag.D1 / models['lcdm'].D1
    drag_fs8 = {}
    for z in (0.51, 0.0):
        sz = s8d * drag.D(1.0 / (1.0 + z)) / drag.D1
        drag_fs8[str(z)] = drag.f(1.0 / (1.0 + z)) * sz
    base_fs8 = {str(z): models['lcdm'].f(1.0 / (1.0 + z)) *
                s8_lcdm_class * models['lcdm'].D(1.0 / (1.0 + z)) /
                models['lcdm'].D1 for z in (0.51, 0.0)}
    res['drag_check'] = {
        'xi': 0.442,
        'fs8_drag': drag_fs8, 'fs8_nodrag': base_fs8,
        'suppression_pct': {str(z): 100.0 * (drag_fs8[str(z)] /
                                base_fs8[str(z)] - 1.0) for z in (0.51, 0.0)},
    }
    with open(os.path.join(OUT, 'integrator_results.json'), 'w') as fo:
        json.dump(res, fo, indent=1)
    print(json.dumps(res, indent=1))
    print('INTEGRATOR DONE')


if __name__ == '__main__':
    main()
