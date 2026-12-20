#!/usr/bin/env python3
"""CG-D2-002 / D2-PROV-1 steps 1-3 (SN leg): trace the nine inline Pantheon+
bins in growth-run/code/stage5.py (SN_BINS) against the official
Pantheon+SH0ES data release and the published compression they came from
(Nguyen 2026, arXiv:2608.00806, Table D.1, pre-ABC).

Published construction (paper, Appendices D/G + data statement):
  data file Pantheon+SH0ES.dat, columns zHD / MU_SH0ES;
  covariance Pantheon+SH0ES_STAT+SYS.cov, weights = inverse variances
  from its diagonal; bins on zHD in [lo, hi) with edges
  0.0,0.1,...,0.7,1.0,2.3; <z> and <Dmu> inverse-variance weighted,
  Dmu_i = MU_SH0ES_i - mu_EdS(zHD_i; H0=73).

This script tests that construction and its near variants against the
nine published (z, Dmu, sigma) triples and the inline constants, with
every number shown. It changes nothing and scores nothing.
"""
import json
import numpy as np

DATA = '/home/hatch/workspace/tim-project/data/pantheonplus'
C = 299792.458

# ---- published Table D.1 (Nguyen 2026, pre-ABC), extracted from the
# ---- arXiv HTML v2 on Dec 19, 2026
EDGES = [0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 1.0, 2.3]
PUB = [  # (N, <z>, <Dmu>, sigma)
    (741, 0.033, 0.048, 0.006), (207, 0.158, 0.140, 0.009),
    (259, 0.247, 0.206, 0.009), (186, 0.340, 0.291, 0.010),
    (98, 0.443, 0.341, 0.014), (81, 0.545, 0.356, 0.018),
    (54, 0.645, 0.423, 0.024), (50, 0.762, 0.432, 0.025),
    (25, 1.383, 0.723, 0.045)]
INLINE = [(0.033, 0.048, 0.006), (0.158, 0.140, 0.009), (0.247, 0.206, 0.009),
          (0.340, 0.291, 0.010), (0.443, 0.341, 0.014), (0.545, 0.356, 0.018),
          (0.645, 0.423, 0.024), (0.762, 0.432, 0.025), (1.383, 0.723, 0.045)]


def mu_eds(z, H0=73.0):
    dL = (2.0 * C / H0) * (1 + z) * (1 - (1 + z) ** -0.5)
    return 5.0 * np.log10(dL) + 25.0


def load_cov(path):
    with open(path) as f:
        n = int(f.readline().split()[0])
    m = np.loadtxt(path, skiprows=1).reshape(n, n)
    return m


def main():
    dat = np.genfromtxt(f'{DATA}/Pantheon+SH0ES.dat', names=True)
    zHD, zCMB = dat['zHD'], dat['zCMB']
    mu = dat['MU_SH0ES']
    cov_ss = load_cov(f'{DATA}/Pantheon+SH0ES_STAT+SYS.cov')
    cov_so = load_cov(f'{DATA}/Pantheon+SH0ES_STATONLY.cov')
    diag_ss = np.diag(cov_ss).copy()
    diag_so = np.diag(cov_so).copy()
    print(f'rows={len(zHD)}  cov shape={cov_ss.shape}')

    weight_sets = {
        'STAT+SYS diag (paper)': 1.0 / diag_ss,
        'STATONLY diag': 1.0 / diag_so,
        'MU_SH0ES_ERR_DIAG': 1.0 / dat['MU_SH0ES_ERR_DIAG'] ** 2,
    }
    results = {}
    for zname, z in [('zHD', zHD), ('zCMB', zCMB)]:
        dmu = mu - mu_eds(z)
        for wname, w in weight_sets.items():
            rows = []
            for b in range(9):
                lo, hi = EDGES[b], EDGES[b + 1]
                sel = (z >= lo) & (z < hi) if b < 8 else (z >= lo) & (z <= hi)
                wb, zb, db = w[sel], z[sel], dmu[sel]
                n = int(sel.sum())
                zbar = float(np.sum(wb * zb) / np.sum(wb))
                dbar = float(np.sum(wb * db) / np.sum(wb))
                s_invvar = float(1.0 / np.sqrt(np.sum(wb)))
                # full-covariance variance of the same weighted mean
                Cb = cov_ss[np.ix_(sel, sel)]
                s_fullcov = float(np.sqrt(wb @ Cb @ wb) / np.sum(wb))
                # weighted scatter of the mean (diagonal, effective N)
                s_scat = float(np.sqrt(np.sum(wb * (db - dbar) ** 2) / np.sum(wb)
                                       / (np.sum(wb) ** 2 / np.sum(wb ** 2))))
                rows.append(dict(bin=b + 1, N=n, zbar=zbar, dbar=dbar,
                                 s_invvar=s_invvar, s_fullcov=s_fullcov,
                                 s_scat=s_scat))
            results[f'{zname}|{wname}'] = rows

    # score each variant against the published table
    print('\n=== variant scores: max |calc - published| over the 9 bins ===')
    print(f"{'variant':34s} {'N ok':>4s} {'<z>':>8s} {'<Dmu>':>8s} "
          f"{'s_inv':>8s} {'s_full':>8s} {'s_scat':>8s}")
    for key, rows in results.items():
        nok = all(r['N'] == PUB[i][0] for i, r in enumerate(rows))
        dz = max(abs(r['zbar'] - PUB[i][1]) for i, r in enumerate(rows))
        dd = max(abs(r['dbar'] - PUB[i][2]) for i, r in enumerate(rows))
        dsi = max(abs(r['s_invvar'] - PUB[i][3]) for i, r in enumerate(rows))
        dsf = max(abs(r['s_fullcov'] - PUB[i][3]) for i, r in enumerate(rows))
        dss = max(abs(r['s_scat'] - PUB[i][3]) for i, r in enumerate(rows))
        print(f'{key:34s} {str(nok):>4s} {dz:8.4f} {dd:8.4f} '
              f'{dsi:8.4f} {dsf:8.4f} {dss:8.4f}')

    best = results['zHD|STAT+SYS diag (paper)']
    print('\n=== paper construction, per bin (calc vs published) ===')
    print(f"{'bin':>3s} {'N':>4s} {'<z> calc':>9s} {'pub':>6s} {'<Dmu> calc':>10s} "
          f"{'pub':>6s} {'s_inv':>7s} {'s_full':>7s} {'pub s':>6s}")
    for i, r in enumerate(best):
        print(f"{r['bin']:3d} {r['N']:4d} {r['zbar']:9.4f} {PUB[i][1]:6.3f} "
              f"{r['dbar']:10.4f} {PUB[i][2]:6.3f} {r['s_invvar']:7.4f} "
              f"{r['s_fullcov']:7.4f} {PUB[i][3]:6.3f}")

    print('\n=== inline SN_BINS vs published Table D.1 ===')
    for i, (a, b) in enumerate(zip(INLINE, PUB)):
        print(f'bin {i+1}: inline {a}  published (z,Dmu,s) = '
              f'{(b[1], b[2], b[3])}  identical={a == (b[1], b[2], b[3])}')

    with open('/home/hatch/workspace/tim-project/d2prov1/output/'
              'trace_sn_results.json', 'w') as f:
        json.dump(results, f, indent=1)
    print('\nwrote d2prov1/output/trace_sn_results.json')


if __name__ == '__main__':
    main()
