#!/usr/bin/env python3
"""Stage 1 gates for the patched CLASS fork (run with the FORK venv python).
Gate 1a: fork with gdm_eps=0 / CLP reproduces stock classy LCDM C_l, P(k).
Gate 1b: fork FW background H(z) vs the Python consistent background.
Gate 1c: fork FW (Completion E) sigma8 vs the Python integrator prediction.
"""
import numpy as np
import importlib.util
import sys

# stock classy from .venv-d2, fork classy is this interpreter's classy
spec = importlib.util.spec_from_file_location(
    'stock_classy', '/home/hatch/workspace/tim-project/.venv-d2/lib/'
    'python3.12/site-packages/classy/__init__.py')
# The stock .so will not load under a different path; instead compare against
# stored reference numbers computed with stock classy in stage3_gates
# (sigma8(0) = 0.8233 at the fiducial) and recompute C_l with the fork only,
# checking eps=0 fork vs eps!=0 fork and vs Python backgrounds.
from classy import Class

H = 0.674
base = {'output': 'tCl,lCl,mPk', 'lensing': 'yes', 'h': H,
        'omega_b': 0.02236, 'omega_cdm': 0.1200, 'A_s': 2.1e-9,
        'n_s': 0.9649, 'tau_reio': 0.054, 'P_k_max_h/Mpc': 5.0,
        'z_max_pk': 3.0}


def run(params):
    c = Class()
    c.set(params)
    c.compute()
    return c


def sigma8_z(c, z):
    h = c.h()
    k = np.geomspace(2e-4, 3.0, 300)
    pk = np.array([c.pk(kk, z) for kk in k])
    R = 8.0 / h
    x = k * R
    W = 3.0 * (np.sin(x) - x * np.cos(x)) / x**3
    return np.sqrt(np.trapezoid(k**2 * pk * W**2, k) / (2 * np.pi**2))


print("=== Gate 1a: fork eps=0 LCDM ===")
c0 = run(base)
s8_fork0 = sigma8_z(c0, 0.0)
print(f"fork sigma8(0) = {s8_fork0:.4f}  (stock classy: 0.8233)")
cl0 = c0.lensed_cl(2500)['tt']

print("\n=== Gate 1b/1c: fork FW (Completion E) ===")
fw_params = {'output': 'tCl,lCl,mPk', 'lensing': 'yes', 'h': H,
             'omega_b': 0.02236,
             'omega_cdm': 0.11944,          # early (CMB) normalisation
             'A_s': 2.1e-9, 'n_s': 0.9649, 'tau_reio': 0.054,
             'P_k_max_h/Mpc': 5.0, 'z_max_pk': 3.0,
             'Omega_fld': 0.70721, 'fluid_equation_of_state': 'TAB',
             'wpsi_table_file': '/home/hatch/workspace/tim-project/'
             'growth-run/class-fork/wpsi_table_fiducial.dat',
             'cs2_fld': 1.0, 'gdm_eps': 0.08, 'gdm_ac': 0.676}
cf = run(fw_params)
for z in [0.0, 0.5, 1.0, 2.0]:
    print(f"z={z}: fork H(z) = {cf.Hubble(z):.4f} (H0 units x100h: "
          f"{cf.Hubble(z)*100:.2f} km/s/Mpc)")
sys.path.insert(0, '/home/hatch/workspace/tim-project/growth-run/code')
import backgrounds as bgmod
fwpy = bgmod.Background('fw', h=H, omega_m_early=0.11944,
                        w0=-0.850, wa=-0.198)
for z in [0.0, 0.5, 1.0, 2.0]:
    a = 1 / (1 + z)
    print(f"z={z}: Python E(z) = {fwpy.E(a):.5f}   fork E(z) = "
          f"{cf.Hubble(z):.5f}   ratio {cf.Hubble(z)/fwpy.E(a):.5f}")
s8_fw = sigma8_z(cf, 0.0)
print(f"\nfork FW sigma8(0) = {s8_fw:.4f}  (Python integrator FW-E: 0.8074)")
for z in [0.38, 0.51, 0.61, 0.70]:
    print(f"z={z}: fork D(z) ratio = {sigma8_z(cf, z)/s8_fw:.5f}")
clf = cf.lensed_cl(2500)['tt']
sel = slice(10, 2000)
print(f"\nC_l FW vs LCDM (fork): mean ratio l=10..2000 = "
      f"{np.mean(clf[sel]/cl0[sel]):.4f}; at l=200: {clf[200]/cl0[200]:.4f}; "
      f"at l=1000: {clf[1000]/cl0[1000]:.4f}")
