#!/usr/bin/env python3
"""Low-ell ISW + lensing gate: fractional Cl differences of the two
Option-1 CPL runs vs the identical LCDM reference (CLASS lensed Cls)."""
import json
import os
import numpy as np

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..',
                   'output')


def frac(a, b):
    return (a - b) / b


def band_stats(ell, f, lo, hi):
    m = (ell >= lo) & (ell <= hi)
    return {'band': [lo, hi], 'mean_pct': float(100 * np.mean(f[m])),
            'max_abs_pct': float(100 * np.max(np.abs(f[m]))),
            'rms_pct': float(100 * np.sqrt(np.mean(f[m] ** 2)))}


def main():
    ref = np.load(os.path.join(OUT, 'cls_lcdm.npz'))
    out = {}
    for name in ('cpl_desi', 'cpl_tan'):
        d = np.load(os.path.join(OUT, f'cls_{name}.npz'))
        ell = d['ell']
        res = {}
        for key in ('tt', 'pp_lensed', 'pp_raw', 'ee'):
            f = frac(d[key], ref[key])
            if key == 'tt':
                bands = [(2, 10), (2, 30), (31, 100), (101, 500)]
            elif key.startswith('pp'):
                bands = [(2, 100), (101, 400), (401, 1000)]
            else:
                bands = [(2, 100)]
            res[key] = [band_stats(ell, f, lo, hi) for lo, hi in bands]
        out[name] = res
    with open(os.path.join(OUT, 'cl_analysis.json'), 'w') as fo:
        json.dump(out, fo, indent=1)
    print(json.dumps(out, indent=1))
    print('CL ANALYSIS DONE')


if __name__ == '__main__':
    main()
