#!/usr/bin/env python3
"""MF-1 growth validation + fiducial predictions (registered before the
evidence run)."""
import sys
import numpy as np

sys.path.insert(0, '/home/hatch/workspace/tim-project/own-model/code')
sys.path.insert(0, '/home/hatch/workspace/tim-project/growth-run/code')
import medium as md
import growth_mf as gm
import backgrounds as bg
import growth as gr

H, OM0 = 0.674, 0.1430
S8_PLANCK_S80 = 0.8111          # Planck LCDM sigma8,0 (fiducial amplitude)

print('=== 1. LCDM limit (log10 n = 7) vs growth-run LCDM integrator ===')
mf = md.MediumBackground(h=H, omega_m0=OM0, log10_n=7.0, n_grid=1200)
gf_mf = gm.growth_mf(mf, k_hMpc=0.1)
lc = bg.Background('lcdm', h=H, omega_m_early=OM0 - md.OMEGA_B, n_grid=1200)
gf_lc = gr.growth_factors(lc, 'E')
a_q = np.array([0.05, 0.1, 0.2, 0.35, 0.5, 0.7, 1.0])
Dmf = gm.D_of_a(gf_mf, a_q) / gm.D_of_a(gf_mf, 1.0)
Dlc = gr.D_of_a(gf_lc, a_q) / gr.D_of_a(gf_lc, 1.0)
print('max |D_MF/D_LCDM - 1| (both normalised at a=1):',
      np.max(np.abs(Dmf / Dlc - 1)))

print()
print('=== 2. fast vs precise integrator (log10 n = 5) ===')
mf5 = md.MediumBackground(h=H, omega_m0=OM0, log10_n=5.0, n_grid=1200)
g_prec = gm.growth_mf(mf5, k_hMpc=0.1)
g_fast = gm.growth_mf_fast(mf5, k_hMpc=0.1)
Df = gm.D_of_a(g_fast, a_q) / gm.D_of_a(g_fast, 1.0)
Dp = gm.D_of_a(g_prec, a_q) / gm.D_of_a(g_prec, 1.0)
print('max |D_fast/D_precise - 1|:', np.max(np.abs(Df / Dp - 1)))

print()
print('=== 3. Fiducial predictions at Planck amplitude (k = 0.1 h/Mpc) ===')
print('sigma8,0^MF = 0.8111 * [D(1)/D(a_i)]_MF / [D(1)/D(a_i)]_LCDM, '
      'a_i = 0.01 (common early amplitude)')
gf_lc_full = gr.growth_factors(lc, 'E')
ratio_lc = gr.D_of_a(gf_lc_full, 1.0) / gr.D_of_a(gf_lc_full, 0.01)
Om_m0 = OM0 / H ** 2
for lk in (3.0, 4.0, 5.0, 6.0, 7.0):
    m = md.MediumBackground(h=H, omega_m0=OM0, log10_n=lk, n_grid=1200)
    g = gm.growth_mf(m, k_hMpc=0.1)
    ratio = gm.D_of_a(g, 1.0) / gm.D_of_a(g, 0.01)
    s8 = S8_PLANCK_S80 * ratio / ratio_lc
    S8 = s8 * np.sqrt(Om_m0 / 0.3)
    fs8 = {z: float(gm.fsigma8(g, z, s8)) for z in (0.38, 0.51, 0.61, 0.70)}
    print(f'logn={lk:.0f} cs2={m.cs2_const:.2e} boost={m.early_boost:.5f} '
          f'sigma8={s8:.4f} S8={S8:.4f} ' +
          ' '.join(f'fs8({z})={v:.3f}' for z, v in fs8.items()))

print()
print('=== 4. Jeans diagnostic: D(k,1)/D(k->0,1) at log10 n = 5, 6 ===')
for lk in (5.0, 6.0):
    m = md.MediumBackground(h=H, omega_m0=OM0, log10_n=lk, n_grid=1200)
    g0 = gm.growth_mf(m, k_hMpc=1e-4)
    row = []
    for k in (0.01, 0.02, 0.05, 0.1, 0.2):
        gk = gm.growth_mf(m, k_hMpc=k)
        row.append(f'k={k}: {gk["D"][-1]/g0["D"][-1]:.4f}')
    print(f'logn={lk:.0f} cs={np.sqrt(m.cs2_const):.2e}  ' + '  '.join(row))
