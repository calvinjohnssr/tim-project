#!/usr/bin/env python3
"""Stage 3 verification gates for the growth integrator.
Gate A: integrator LCDM D(z), f(z), f sigma8(z) vs stock CLASS (classy).
Gate B: Q->0 -- FW(eps=0) growth vs CPL (same psi trajectory), and
        FW(eps=0, w=-1) vs LCDM, integrator-internal exactness.
Gate C: cross-code uncoupled check -- integrator CPL vs CLASS with fld.
Gate D: IC sensitivity (a_ini variation).
Gate E: scale dependence of CLASS growth (justifies single-k integrator).
"""
import numpy as np
from classy import Class
import backgrounds as bg
import growth as gr

H = 0.674
RSD_Z = [0.38, 0.51, 0.61, 0.70]


def classy_run(params):
    c = Class()
    c.set(params)
    c.compute()
    return c


def sigma8_of_z(c, z):
    """sigma8(z) from classy P(k,z) with a top-hat filter, R = 8/h Mpc."""
    h = c.h()
    k = np.geomspace(1e-4, 5.0, 400)          # h/Mpc
    pk = np.array([c.pk(kk * h, z) for kk in k])   # (Mpc/h)^3 -> use k in 1/Mpc
    # classy.pk expects k in 1/Mpc and returns Mpc^3
    R = 8.0 / h
    x = k * h * R
    W = 3.0 * (np.sin(x) - x * np.cos(x)) / x**3
    integrand = k**2 * pk * W**2 / (2 * np.pi**2)
    return np.sqrt(np.trapezoid(integrand, k * h) * h**3 / h**3 * 1.0) \
        if False else np.sqrt(np.trapezoid(integrand * h, k) * 1.0)


def sigma8_z(c, z):
    h = c.h()
    k = np.geomspace(2e-4, 3.0, 300)              # 1/Mpc
    pk = np.array([c.pk(kk, z) for kk in k])      # Mpc^3
    R = 8.0 / h                                    # Mpc
    x = k * R
    W = 3.0 * (np.sin(x) - x * np.cos(x)) / x**3
    var = np.trapezoid(k**2 * pk * W**2, k) / (2 * np.pi**2)
    return np.sqrt(var)


base = {'output': 'mPk', 'h': H, 'omega_b': 0.02236, 'omega_cdm': 0.1200,
        'A_s': 2.1e-9, 'n_s': 0.9649, 'tau_reio': 0.054,
        'P_k_max_h/Mpc': 5.0, 'z_max_pk': 3.0}

print("=== Gate A: LCDM integrator vs CLASS ===")
lcdm_class = classy_run(base)
s8_0 = sigma8_z(lcdm_class, 0.0)
print(f"CLASS sigma8(0) = {s8_0:.4f}")
b_l = bg.Background('lcdm', h=H, omega_m_early=0.1200)
gf_l = gr.growth_factors(b_l, 'E')
for z in RSD_Z:
    a = 1 / (1 + z)
    s8z = sigma8_z(lcdm_class, z)
    # CLASS f from sigma8 slope
    dz = 0.02
    s8p = sigma8_z(lcdm_class, z - dz)
    s8m = sigma8_z(lcdm_class, z + dz)
    f_class = -(1 + z) * (np.log(s8p) - np.log(s8m)) / ((1/(1+z-dz)) - (1/(1+z+dz))) \
        * 1.0
    # cleaner: f = d ln D / d ln a, D ~ sigma8(z)
    aa = np.array([1/(1+z-dz), 1/(1+z+dz)])
    f_class = (np.log(s8p) - np.log(s8m)) / (np.log(aa[0]) - np.log(aa[1]))
    fs8_class = f_class * s8z
    fs8_mine = gr.fsigma8(gf_l, z, s8_0)
    D_class = s8z / s8_0
    D_mine = gr.D_of_a(gf_l, a) / gr.D_of_a(gf_l, 1.0)
    print(f"z={z}: D mine {D_mine:.5f} CLASS {D_class:.5f} "
          f"({100*(D_mine/D_class-1):+.2f}%) | fs8 mine {fs8_mine:.4f} "
          f"CLASS {fs8_class:.4f} ({100*(fs8_mine/fs8_class-1):+.2f}%)")

print("\n=== Gate B: Q->0 exactness (integrator internal) ===")
b_fw0 = bg.Background('fw', h=H, omega_m_early=0.11944, w0=-0.850, wa=-0.198,
                      eps=0.0)
b_cpl = bg.Background('cpl', h=H, omega_m_early=0.11944, w0=-0.850, wa=-0.198)
g_fw0 = gr.growth_factors(b_fw0, 'E')
g_cpl = gr.growth_factors(b_cpl, 'E')
aa = np.array([0.4, 0.6, 0.8, 1.0])
r = (gr.D_of_a(g_fw0, aa) / gr.D_of_a(g_fw0, 1.0)) / \
    (gr.D_of_a(g_cpl, aa) / gr.D_of_a(g_cpl, 1.0))
print("FW(eps=0)/CPL D ratios:", np.round(r, 8))
b_fwL = bg.Background('fw', h=H, omega_m_early=0.1200, w0=-1.0, wa=0.0, eps=0.0)
g_fwL = gr.growth_factors(b_fwL, 'E')
r2 = (gr.D_of_a(g_fwL, aa) / gr.D_of_a(g_fwL, 1.0)) / \
     (gr.D_of_a(gf_l, aa) / gr.D_of_a(gf_l, 1.0))
print("FW(eps=0,w=-1)/LCDM D ratios:", np.round(r2, 8))

print("\n=== Gate C: CPL integrator vs CLASS fld ===")
cpl_params = dict(base)
cpl_params.update({'Omega_fld': 0.68655, 'w0_fld': -0.850, 'wa_fld': -0.198,
                   'cs2_fld': 1.0})
cpl_params.pop('Omega_Lambda', None)
cpl_class = classy_run(cpl_params)
s8_0_c = sigma8_z(cpl_class, 0.0)
b_c2 = bg.Background('cpl', h=H, omega_m_early=0.1200, w0=-0.850, wa=-0.198)
g_c2 = gr.growth_factors(b_c2, 'E')
for z in RSD_Z:
    s8z = sigma8_z(cpl_class, z)
    D_class = s8z / s8_0_c
    D_mine = gr.D_of_a(g_c2, 1/(1+z)) / gr.D_of_a(g_c2, 1.0)
    print(f"z={z}: D mine {D_mine:.5f} CLASS-fld {D_class:.5f} "
          f"({100*(D_mine/D_class-1):+.2f}%)")

print("\n=== Gate D: IC sensitivity (FW-E) ===")
b_fw = bg.Background('fw', h=H, omega_m_early=0.11944, w0=-0.850, wa=-0.198)
for ai in [0.005, 0.01, 0.02]:
    g = gr.growth_factors(b_fw, 'E', a_ini=ai)
    print(f"a_ini={ai}: D(0.5)/D(1) = "
          f"{gr.D_of_a(g, 0.5)/gr.D_of_a(g, 1.0):.6f}  f(0.5)={gr.f_of_a(g, 0.5):.5f}")

print("\n=== Gate E: CLASS growth scale dependence (LCDM) ===")
for k_h in [0.01, 0.05, 0.1, 0.3]:
    p0 = lcdm_class.pk(k_h * H, 0.0)
    pz = lcdm_class.pk(k_h * H, 1.0)
    print(f"k={k_h} h/Mpc: D(z=1) from P(k) = {np.sqrt(pz/p0):.5f}")
print(f"D(z=1) from sigma8: {sigma8_z(lcdm_class, 1.0)/s8_0:.5f}")
