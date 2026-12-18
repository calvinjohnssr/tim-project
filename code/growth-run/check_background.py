#!/usr/bin/env python3
"""Stage-2 background gate: reproduce the deeper-pass exchange table and the
total-conservation identity from the constructed FW background."""
import numpy as np
import backgrounds as bg

print("=== Exchange law checks (deeper pass section 5 table) ===")
for a, dev_ref, w_ref in [(0.3, -0.67, 0.006), (0.676, -4.93, 0.029),
                          (1.0, -7.40, 0.010)]:
    dev = 100 * (bg.transfer_factor(a) - 1)
    w = bg.wA_eff(a)
    print(f"a={a:5.3f}  dev={dev:+.2f}% (ref {dev_ref:+.2f}%)   "
          f"w_A={w:.4f} (ref {w_ref})")
print(f"asymptote: {100*(np.exp(-0.08)-1):+.2f}% (ref -7.69%)")

fw = bg.Background('fw', h=0.674, omega_m_early=0.11944,
                   w0=-0.850, wa=-0.198)
print("\n=== FW fiducial (h=0.674, omega_A,CMB=0.11944, psi CPL -0.850/-0.198) ===")
print(f"Omega_m(0)   = {fw.Om_m0:.5f}   (omega_m(0) = {fw.Om_m0*0.674**2:.5f})")
print(f"Omega_psi(0) = {fw.Om_psi0:.5f}")
print(f"rho_A(0)/rho_A,CMB-normalised a^-3 = {bg.transfer_factor(1.0):.5f}")
for a in [0.2, 0.4, 0.6, 0.8, 1.0]:
    print(f"a={a:.1f}  E={fw.E(a):.4f}  w_psi^eff={fw.w_psi_eff(a):+.4f}  "
          f"rho_psi={fw.rho_psi(a):.5f}  rho_A={fw.rho_A(a):.5f}")

print("\n=== Total conservation identity (tabulated densities) ===")
a = fw.a_grid
la = np.log(a)
rho_tot = fw.E2
# pressures: p_r = rho_r/3, p_b = p_A^intrinsic = 0, p_psi = w_psi^eff rho_psi
dlnr = np.gradient(np.log(np.maximum(fw.rhoPsi, 1e-300)), la)
wpsi = -1.0 - dlnr / 3.0
p_tot = (fw.Om_r * a**-4) / 3.0 + wpsi * fw.rhoPsi
drho_dlna = np.gradient(rho_tot, la)
resid = drho_dlna + 3.0 * (rho_tot + p_tot)
sel = (a > 0.02) & (a < 0.999)
print(f"max |d rho_tot/dln a + 3(rho+p)| / rho_tot on 0.02<a<1: "
      f"{np.max(np.abs(resid[sel]/rho_tot[sel])):.2e}")

print("\n=== Reference models at the same h ===")
for kind, kw in [('lcdm', dict(omega_m_early=0.1200)),
                 ('cpl', dict(omega_m_early=0.1200, w0=-0.850, wa=-0.198))]:
    m = bg.Background(kind, h=0.674, **kw)
    print(f"{kind}: Omega_m(0)={m.Om_m0:.4f}  E(0.5)={m.E(0.5):.4f}  "
          f"E(0.667)={m.E(2/3):.4f}")
print(f"fw  : Omega_m(0)={fw.Om_m0:.4f}  E(0.5)={fw.E(0.5):.4f}  "
      f"E(0.667)={fw.E(2/3):.4f}")
print(f"\nr_d (Aubourg): LCDM om=0.14236 -> {bg.r_d_Mpc(0.14236):.2f} Mpc; "
      f"FW early om=0.14180 -> {bg.r_d_Mpc(0.14180):.2f} Mpc")
