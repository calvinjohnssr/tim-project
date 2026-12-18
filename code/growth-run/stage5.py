#!/usr/bin/env python3
"""Stage 5 -- joint likelihood + Bayesian evidence on the dataset the local
stack honestly carries: DESI DR2 BAO (13 observables) + Pantheon+ 9 published
bins + the Algorithm-v2 f sigma8 set (4) + S8 (DES Y6 3x2pt 0.789+/-0.012;
KiDS-Legacy 0.815+/-0.019; HSC Y3 recalibrated 0.805+/-0.018, as filed in
academy-02). Planck enters separately via the patched-CLASS plik evaluation
(stage5_planck.py); distance priors are NOT used for the framework
(Amendment 3 / academy-04 Correction 2).

Usage: stage5.py MODEL MODE
  MODEL in {lcdm, cpl, fwE, fwM}; MODE in {base, narrow, freeex}
Evidence: dynesty (primary) + Laplace at the MAP (second estimator, P1-P8).
"""
import sys
import json
import numpy as np
from scipy.integrate import cumulative_trapezoid
from scipy.optimize import minimize
import backgrounds as bg
import growth as gr

C_KM_S = 299792.458

# ---------------- data ----------------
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
    """DM(z) in Mpc for the background: (c/H0) int_0^z dz'/E."""
    a = bkg.a_grid
    integrand = 1.0 / (a**2 * np.sqrt(bkg.E2))
    G = cumulative_trapezoid(integrand, a, initial=0.0)   # int_{a_min}^{a}
    F = G[-1] - G                                          # int_{a}^{1}
    az = 1.0 / (1.0 + np.asarray(zarr, dtype=float))
    return (C_KM_S / (100.0 * h)) * np.interp(az, a, F)


def theory(model, p):
    """p: dict of parameters. Returns dict of predictions + background."""
    h = p['h']
    NG = 1200
    if model == 'lcdm':
        b = bg.Background('lcdm', h=h, omega_m_early=p['om'], n_grid=NG)
        gf = gr.growth_factors_fast(b, 'E')
    elif model == 'cpl':
        b = bg.Background('cpl', h=h, omega_m_early=p['om'],
                          w0=p['w0'], wa=p['wa'], n_grid=NG)
        gf = gr.growth_factors_fast(b, 'E')
    elif model in ('fwE', 'fwM'):
        kw = {}
        if 'eps' in p:
            kw = {'eps': p['eps'], 'a_c': p['ac']}
        b = bg.Background('fw', h=h, omega_m_early=p['om'],
                          w0=p['w0'], wa=p['wa'], n_grid=NG, **kw)
        gf = gr.growth_factors_fast(b, 'E' if model == 'fwE' else 'M')
    else:
        raise ValueError(model)
    rd = bg.r_d_Mpc(bg.OMEGA_B + p['om'])
    return {'b': b, 'gf': gf, 'rd': rd}


def chi2_blocks(model, p):
    th = theory(model, p)
    b, gf, rd = th['b'], th['gf'], th['rd']
    h = p['h']
    out = {}
    zall = np.array([bb[0] for bb in BAO_BINS] + [BGS[0]] + list(SN_Z))
    DMall = distances(b, h, zall)
    DM_bao, DM_bgs, DM_sn = DMall[:6], DMall[6], DMall[7:]
    # BAO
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
    # SN (offset sampled)
    DM = DM_sn
    mu = 5.0 * np.log10((1.0 + SN_Z) * DM) + 25.0
    out['SN'] = float(np.sum(((mu + p['dSN'] - SN_MU) / SN_SIG) ** 2))
    # RSD f sigma8
    chi = 0.0
    for (z, v, s) in RSD:
        chi += ((gr.fsigma8(gf, z, p['s8']) - v) / s) ** 2
    out['RSD'] = chi
    # S8
    S8 = p['s8'] * np.sqrt(b.Om_m0 / 0.3)
    out['S8'] = float(sum(((S8 - v) / s) ** 2 for v, s in S8_DATA))
    out['S8_val'] = S8
    out['Om_m0'] = b.Om_m0
    return out


def make_loglike(model, mode):
    if model == 'lcdm':
        names = ['h', 'om', 's8', 'dSN']
    elif model == 'cpl':
        names = ['h', 'om', 'w0', 'wa', 's8', 'dSN']
    else:
        names = ['h', 'om', 'w0', 'wa', 's8', 'dSN'] + \
            (['eps', 'ac'] if mode == 'freeex' else [])
    bounds = {'h': (0.55, 0.85), 'om': (0.08, 0.16), 's8': (0.5, 1.1),
              'dSN': (-1.0, 1.0), 'w0': (-2.0, 0.0), 'wa': (-3.0, 2.0),
              'eps': (0.0, 0.30), 'ac': (0.30, 1.0)}
    if mode == 'narrow':
        bounds['w0'] = (-1.3, -0.4)
        bounds['wa'] = (-1.2, 0.8)
    lo = np.array([bounds[n][0] for n in names])
    hi = np.array([bounds[n][1] for n in names])

    def loglike(theta):
        p = dict(zip(names, theta))
        try:
            bl = chi2_blocks(model, p)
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
    model, mode = sys.argv[1], sys.argv[2]
    names, lo, hi, loglike, ptform = make_loglike(model, mode)
    ndim = len(names)
    # MAP via multi-start Nelder-Mead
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
    blocks = chi2_blocks(model, p_map)
    # Laplace evidence: Hessian of -logpost at MAP (interior points only)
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
    # dynesty (checkpointed: the VM restarts every ~2h and killed five
    # freeex attempts minutes from completion; checkpoint_every=60s +
    # restore makes the SAME computation -- nlive/dlogz/priors unchanged
    # -- resume where it left off instead of restarting from zero)
    import dynesty, dynesty.utils, os
    # dynesty checkpoints pickle the sampler, whose loglikelihood is a
    # closure (make_loglike.<locals>.loglike) that stdlib pickle cannot
    # serialise -- the first checkpointed attempt crashed at the first
    # save with "Can't pickle local object". dynesty.utils exposes its
    # pickler for replacement (utils.py: "To allow replacing of the
    # pickler"); dill serialises closures. Statistics unchanged.
    import dill
    dynesty.utils.pickle_module = dill
    ckdir = ('/home/hatch/workspace/tim-project/growth-run/results/'
             'checkpoints')
    os.makedirs(ckdir, exist_ok=True)
    ckpt = os.path.join(ckdir, f'stage5_{model}_{mode}.save')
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
    out = {'model': model, 'mode': mode, 'names': names,
           'theta_map': dict(zip(names, theta_map.tolist())),
           'chi2_blocks_map': {k: v for k, v in blocks.items()},
           'chi2_map': float(sum(v for k, v in blocks.items()
                                 if k in ('BAO', 'SN', 'RSD', 'S8'))),
           'lnZ_dynesty': float(res.logz[-1]),
           'lnZ_dynesty_err': float(res.logzerr[-1]),
           'lnZ_laplace': float(lnZ_lap),
           'ncall': int(np.sum(res.ncall))}
    fn = f'/home/hatch/workspace/tim-project/growth-run/results/' \
         f'stage5_{model}_{mode}.json'
    with open(fn, 'w') as f:
        json.dump(out, f, indent=1)
    print(json.dumps(out, indent=1))


if __name__ == '__main__':
    main()
