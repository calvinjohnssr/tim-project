#!/usr/bin/env python3
"""MF-1 Stage 5 -- joint likelihood + Bayesian evidence on the IDENTICAL
stack as the growth run's stage5.py (DESI DR2 BAO 13 obs + Pantheon+ 9
published bins + Algorithm-v2 f sigma8 (4) + S8 DES Y6 / KiDS-Legacy /
HSC Y3), so lnZ is directly comparable to the growth run's base-mode
numbers: LCDM -38.343 +/- 0.144, CPL -32.233 +/- 0.166, FW-E -32.016,
FW-M -32.028.

Usage: stage5_mf.py MODE   MODE in {base, stiff}
  base : log10 n in (1, 7)   -- the model's full prior
  stiff: log10 n in (3, 7)   -- prior-sensitivity run (P-protocols)
Sampled 'om' is omega_dust (the clustering-matter omega), the same
semantic as stage5's 'om' for LCDM/CPL (there omega_c); omega_m0 for the
background is om + omega_b. Growth from MF-1's own equations at
k = 0.1 h/Mpc (growth_mf_fast; validated vs the DOP853 integrator to
9.4e-5 and vs the growth-run LCDM integrator to 0.26% in the n->inf
limit). r_d from the Aubourg fit at the model's DERIVED drag-epoch
effective matter density omega_m_early_eff (P-24).
Evidence: dynesty (nlive=600, dlogz=0.05 -- standard not lowered) +
Laplace at the MAP, checkpointed every 60 s with resume (Calvin's
checkpoint rule; the growth run's dill-pickler fix is carried over).
"""
import sys
import os
import json
import numpy as np
from scipy.integrate import cumulative_trapezoid
from scipy.optimize import minimize

sys.path.insert(0, '/home/hatch/workspace/tim-project/own-model/code')
import medium as md
import growth_mf as gm

C_KM_S = 299792.458
OM_DIR = '/home/hatch/workspace/tim-project/own-model'

# ---------------- data (verbatim from growth-run stage5.py) ----------------
BAO_BINS = [(0.510, 13.588, 0.167, 21.863, 0.425, -0.459),
            (0.706, 17.351, 0.177, 19.455, 0.330, -0.404),
            (0.934, 21.576, 0.152, 17.641, 0.193, -0.416),
            (1.321, 27.601, 0.318, 14.176, 0.221, -0.434),
            (1.484, 30.512, 0.760, 12.817, 0.516, -0.500),
            (2.330, 38.988, 0.531, 8.632, 0.101, -0.431)]
BGS = (0.295, 7.942, 0.075)
SN_BINS = [(0.033, 0.048, 0.006), (0.158, 0.140, 0.009), (0.247, 0.206, 0.009),
           (0.340, 0.291, 0.010), (0.443, 0.341, 0.014), (0.545, 0.356, 0.018),
           (0.645, 0.423, 0.024), (0.762, 0.432, 0.025), (1.383, 0.723, 0.045)]


def mu_eds(z, H0eds=73.0):
    dL = (2.0 * C_KM_S / H0eds) * (1 + z) * (1 - (1 + z) ** -0.5)
    return 5.0 * np.log10(dL) + 25.0


SN_Z = np.array([b[0] for b in SN_BINS])
SN_MU = np.array([mu_eds(b[0]) + b[1] for b in SN_BINS])
SN_SIG = np.array([b[2] for b in SN_BINS])
RSD = [(0.38, 0.497, 0.045), (0.51, 0.458, 0.038),
       (0.61, 0.436, 0.034), (0.70, 0.473, 0.041)]
S8_DATA = [(0.789, 0.012), (0.815, 0.019), (0.805, 0.018)]


# ---------------- theory ----------------
def distances(bkg, h, zarr):
    a = bkg.a_grid
    integrand = 1.0 / (a**2 * np.sqrt(bkg.E2))
    G = cumulative_trapezoid(integrand, a, initial=0.0)
    F = G[-1] - G
    az = 1.0 / (1.0 + np.asarray(zarr, dtype=float))
    return (C_KM_S / (100.0 * h)) * np.interp(az, a, F)


def theory(p):
    h = p['h']
    b = md.MediumBackground(h=h, omega_m0=p['om'] + md.OMEGA_B,
                            log10_n=p['logn'], n_grid=1200)
    gf = gm.growth_mf_fast(b, k_hMpc=0.1)
    rd = md.r_d_Mpc(b.omega_m_early_eff)
    return {'b': b, 'gf': gf, 'rd': rd}


def chi2_blocks(p):
    th = theory(p)
    b, gf, rd = th['b'], th['gf'], th['rd']
    h = p['h']
    out = {}
    zall = np.array([bb[0] for bb in BAO_BINS] + [BGS[0]] + list(SN_Z))
    DMall = distances(b, h, zall)
    DM_bao, DM_bgs, DM_sn = DMall[:6], DMall[6], DMall[7:]
    chi = 0.0
    for i, (z, dm_o, dm_s, dh_o, dh_s, corr) in enumerate(BAO_BINS):
        DM = DM_bao[i]
        DH = (C_KM_S / (100.0 * h)) / b.E(1.0 / (1.0 + z))
        cov = np.array([[dm_s**2, corr * dm_s * dh_s],
                        [corr * dm_s * dh_s, dh_s**2]])
        r = np.array([DM / rd - dm_o, DH / rd - dh_o])
        chi += float(r @ np.linalg.inv(cov) @ r)
    z, dv_o, dv_s = BGS
    DM = DM_bgs
    DH = (C_KM_S / (100.0 * h)) / b.E(1.0 / (1.0 + z))
    DV = (z * DM**2 * DH) ** (1.0 / 3.0)
    chi += ((DV / rd - dv_o) / dv_s) ** 2
    out['BAO'] = chi
    DM = DM_sn
    mu = 5.0 * np.log10((1.0 + SN_Z) * DM) + 25.0
    out['SN'] = float(np.sum(((mu + p['dSN'] - SN_MU) / SN_SIG) ** 2))
    chi = 0.0
    for (z, v, s) in RSD:
        chi += ((gm.fsigma8(gf, z, p['s8']) - v) / s) ** 2
    out['RSD'] = chi
    S8 = p['s8'] * np.sqrt(b.Om_m0 / 0.3)
    out['S8'] = float(sum(((S8 - v) / s) ** 2 for v, s in S8_DATA))
    out['S8_val'] = S8
    out['Om_m0'] = b.Om_m0
    return out


def make_loglike(mode):
    names = ['h', 'om', 'logn', 's8', 'dSN']
    bounds = {'h': (0.55, 0.85), 'om': (0.08, 0.16), 's8': (0.5, 1.1),
              'dSN': (-1.0, 1.0),
              'logn': (1.0, 7.0) if mode == 'base' else (3.0, 7.0)}
    lo = np.array([bounds[n][0] for n in names])
    hi = np.array([bounds[n][1] for n in names])

    def loglike(theta):
        p = dict(zip(names, theta))
        try:
            bl = chi2_blocks(p)
        except Exception:
            return -1e100
        chi2 = bl['BAO'] + bl['SN'] + bl['RSD'] + bl['S8']
        if not np.isfinite(chi2):
            return -1e100
        return -0.5 * chi2

    def prior_transform(u):
        return lo + u * (hi - lo)

    return names, lo, hi, loglike, prior_transform


def main():
    mode = sys.argv[1]
    names, lo, hi, loglike, ptform = make_loglike(mode)
    ndim = len(names)
    rng = np.random.default_rng(1234)
    best = None
    starts = [0.5 * (lo + hi)] + [lo + (hi - lo) * rng.random(ndim)
                                   for _ in range(6)]
    for s in starts:
        r = minimize(lambda t: -loglike(t), s, method='Nelder-Mead',
                     options={'maxiter': 4000, 'xatol': 1e-4,
                              'fatol': 1e-4})
        if best is None or r.fun < best.fun:
            best = r
    theta_map = best.x
    logpost_map = -best.fun
    p_map = dict(zip(names, theta_map))
    blocks = chi2_blocks(p_map)
    H = np.zeros((ndim, ndim))
    step = 1e-3 * (hi - lo)
    for i in range(ndim):
        for j in range(i, ndim):
            ei = np.zeros(ndim); ei[i] = step[i]
            ej = np.zeros(ndim); ej[j] = step[j]
            fpp = -loglike(theta_map + ei + ej)
            fpm = -loglike(theta_map + ei - ej)
            fmp = -loglike(theta_map - ei + ej)
            fmm = -loglike(theta_map - ei - ej)
            H[i, j] = H[j, i] = (fpp - fpm - fmp + fmm) / (4 * step[i]
                                                           * step[j])
    sign, logdet = np.linalg.slogdet(H)
    lnZ_lap = (logpost_map + 0.5 * ndim * np.log(2 * np.pi)
               - 0.5 * logdet) if sign > 0 else float('nan')
    import dynesty, dynesty.utils
    import dill
    dynesty.utils.pickle_module = dill
    ckdir = os.path.join(OM_DIR, 'checkpoints')
    os.makedirs(ckdir, exist_ok=True)
    ckpt = os.path.join(ckdir, f'stage5_mf_{mode}.save')
    sampler = None
    if os.path.exists(ckpt) and os.path.getsize(ckpt) > 0:
        try:
            sampler = dynesty.NestedSampler.restore(ckpt)
            sampler.run_nested(dlogz=0.05, print_progress=False,
                               checkpoint_file=ckpt, checkpoint_every=60,
                               resume=True)
        except Exception:
            sampler = None
    if sampler is None:
        sampler = dynesty.NestedSampler(loglike, ptform, ndim, nlive=600,
                                        bound='multi', sample='unif')
        sampler.run_nested(dlogz=0.05, print_progress=False,
                           checkpoint_file=ckpt, checkpoint_every=60)
    res = sampler.results
    out = {'model': 'mf1', 'mode': mode, 'names': names,
           'theta_map': dict(zip(names, theta_map.tolist())),
           'chi2_blocks_map': {k: v for k, v in blocks.items()},
           'chi2_map': float(sum(v for k, v in blocks.items()
                                 if k in ('BAO', 'SN', 'RSD', 'S8'))),
           'lnZ_dynesty': float(res.logz[-1]),
           'lnZ_dynesty_err': float(res.logzerr[-1]),
           'lnZ_laplace': float(lnZ_lap),
           'ncall': int(np.sum(res.ncall))}
    fn = os.path.join(OM_DIR, 'results', f'stage5_mf_{mode}.json')
    with open(fn, 'w') as f:
        json.dump(out, f, indent=1)
    print(json.dumps(out, indent=1))


if __name__ == '__main__':
    main()
