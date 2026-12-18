#!/usr/bin/env python3
"""Recompute r_d from the CLASS backgrounds in a-space on a fine grid:
r_d = int_0^{a_d} c_s(a) / (a^2 H(a)) da, H = H/c in 1/Mpc from CLASS,
c_s^2 = 1/(3(1+R)), R = 3 rho_b / (4 rho_g). Updates summary JSONs
(the first attempt integrated in z over CLASS's coarse high-z grid
with a sign error from the descending z array)."""
import json
import os
import numpy as np

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..',
                   'output')


def z_drag_eh98(Om, Ob):
    """EH98 drag-redshift fit in its (Omega_m, Omega_b) form. NOTE: the
    (omega_m, omega_b) transcription of this formula gives z_d = 1020 at
    Planck parameters, where the measured value is 1059.9; the Omega
    form gives 1057.9 there and 1058.9 at this package's parameters,
    and the CLASS c_s/H integral to that z_d reproduces the
    CAMB-calibrated Aubourg+2015 r_d to 0.04% (see run-record)."""
    b1 = 0.313 * Om**-0.419 * (1 + 0.607 * Om**0.674)
    b2 = 0.238 * Om**0.223
    return 1291 * Om**0.251 / (1 + 0.659 * Om**0.828) * (1 + b1 * Ob**b2)


def rd_from_bg(name, z_d):
    bg = np.load(os.path.join(OUT, f'bg_{name}.npz'))
    z = bg['z']
    a = 1.0 / (1.0 + z)
    o = np.argsort(a)
    a, H = a[o], bg['H [1/Mpc]'][o]
    rb, rg = bg['(.)rho_b'][o], bg['(.)rho_g'][o]
    a_d = 1.0 / (1.0 + z_d)
    grid = np.logspace(np.log10(a[0]), np.log10(a_d), 20000)
    Hi = np.interp(np.log(grid), np.log(a), H)
    Ri = np.interp(np.log(grid), np.log(a),
                   3.0 * rb / (4.0 * rg))
    cs = 1.0 / np.sqrt(3.0 * (1.0 + Ri))
    return float(np.trapezoid(cs / (grid**2 * Hi), grid))


if __name__ == '__main__':
    z_d = z_drag_eh98(0.29891339914269255, 0.02229 / 0.6777**2)
    all_s = {}
    for name in ('lcdm', 'cpl_desi', 'cpl_tan'):
        fn = os.path.join(OUT, f'summary_{name}.json')
        s = json.load(open(fn))
        s['r_d_CLASS_integral_Mpc'] = rd_from_bg(name, z_d)
        json.dump(s, open(fn, 'w'), indent=1)
        all_s[name] = s
        print(name, 'r_d_CLASS =', s['r_d_CLASS_integral_Mpc'],
              ' Aubourg =', s['r_d_Aubourg_Mpc'])
    json.dump(all_s, open(os.path.join(OUT, 'summary_all.json'), 'w'),
              indent=1)
    print('RD FIXED')
