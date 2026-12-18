#!/usr/bin/env python3
"""Debug: is delta-rho of the medium tracked correctly in the LCDM limit?
Compare rho_med*delta_med (MF-1, logn=7) against rho_c*delta_c (growth-run
LCDM), same early amplitude, baryons included in both totals."""
import sys
import numpy as np

sys.path.insert(0, '/home/hatch/workspace/tim-project/own-model/code')
sys.path.insert(0, '/home/hatch/workspace/tim-project/growth-run/code')
import medium as md
import growth_mf as gm
import backgrounds as bg
import growth as gr

H, OM0 = 0.674, 0.1430
mf = md.MediumBackground(h=H, omega_m0=OM0, log10_n=7.0, n_grid=1200)
g = gm.growth_mf(mf, k_hMpc=1e-4)
lc = bg.Background('lcdm', h=H, omega_m_early=OM0 - md.OMEGA_B, n_grid=1200)
gl = gr.growth_factors(lc, 'E')

print(f"{'a':>6} {'drho_med':>12} {'drho_cdm':>12} {'ratio':>8} "
      f"{'d_med':>9} {'w':>7} {'ca2':>9}")
for a_q in (0.01, 0.05, 0.1, 0.2, 0.35, 0.5, 0.7, 1.0):
    i = np.argmin(np.abs(g['a'] - a_q))
    a = g['a'][i]
    drho_mf = mf.rho_med_of(a) * g['delta_med'][i] \
        + mf.rho_b(a) * g['delta_b'][i]
    Dl = gr.D_of_a(gl, a)
    # growth.py D is rho-weighted total; reconstruct drho ~ D*(rho_c+rho_b)
    drho_lc = Dl * (lc.rho_A(a) + lc.rho_b(a))
    print(f"{a:6.3f} {drho_mf:12.5f} {drho_lc:12.5f} "
          f"{drho_mf/drho_lc:8.4f} {g['delta_med'][i]:9.4f} "
          f"{mf.w_of(a):7.3f} {mf.ca2_of(a):9.2e}")
print()
print('w_d =', mf.w_d, ' cs2 =', mf.cs2_const)
print('ca2 at a=0.01, 0.5, 1.0:',
      [float(mf.ca2_of(x)) for x in (0.01, 0.5, 1.0)])
