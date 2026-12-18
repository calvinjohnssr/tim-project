#!/usr/bin/env python3
"""Standalone recomputation for the UDO-EFT V4 Revised Specification check.
Every number recomputed from the document's own printed constants."""
import numpy as np

print("=" * 70)
print("1. gamma(r)-1 = -3.0e-6 * beta^(6/5) * (r/AU)^(8/5)")
Rsun_AU = 0.00465047
for name, r in [("Cassini b=1.6 Rsun", 1.6 * Rsun_AU), ("Mercury", 0.38710), ("1 AU", 1.0)]:
    print(f"   beta=1, {name:20s} r={r:.5f} AU -> gamma-1 = {-3.0e-6 * r**1.6:+.3e}   (doc: -1.2e-9 / -6.5e-7 / -3.0e-6)")
b = 4e-8
print(f"   beta=4e-8, 1 AU -> gamma-1 = {-3.0e-6 * b**1.2:+.3e}   (doc: ~-4e-15)")

print("=" * 70)
print("2. Oklo bound: beta * (psidot/Mpl) * 1.8 Gyr < 2e-9, psidot/Mpl = 2.7e-11/yr")
print(f"   beta_max = {2e-9 / (2.7e-11 * 1.8e9):.3e}   (doc: 4e-8)")

print("=" * 70)
print("3. Closed form (4pi/sqrt3) * M_dis^8 / M_Pl^4, M_dis = 1822.6 GeV")
Mdis = 1822.6
for name, Mpl in [("reduced 2.435e18", 2.435e18), ("unreduced 1.2209e19", 1.2209e19)]:
    v = (4 * np.pi / np.sqrt(3)) * Mdis**8 / Mpl**4
    print(f"   M_Pl {name:20s} -> {v:.4e} GeV^4   (doc: 2.513e-47)")
hbar_GeV_s = 6.582119569e-25
for name, H0_kmsMpc, Ode in [("Planck18 H0=67.36 OmL=0.6847", 67.36, 0.6847),
                             ("doc OmDE=0.68645, H0=67.4", 67.4, 0.68645)]:
    H0_GeV = H0_kmsMpc * 1e3 / 3.085677581e22 / 1.0 * hbar_GeV_s / hbar_GeV_s  # placeholder
    H0_si = H0_kmsMpc * 1e3 / 3.085677581e22  # s^-1
    H0_GeV = H0_si * hbar_GeV_s
    rho_c = 3 * (2.435e18)**2 * H0_GeV**2
    rho_de = Ode * rho_c
    print(f"   rho_DE ({name}) = {rho_de:.4e} GeV^4; closed form 2.513e-47 is {(2.513e-47/rho_de - 1)*100:+.2f}% from it")
print(f"   C_1loop^4 for C=1.00436: {1.00436**4:.5f} (a factor on rho if C scales rho^(1/4))")

print("=" * 70)
print("4. Portal: dV ~ (lambda_Hs / 16 pi^2) * m_H^4, lambda=0.67951, m_H=125.13 GeV")
dV = (0.67951 / (16 * np.pi**2)) * 125.13**4
print(f"   dV = {dV:.4e} GeV^4 = {dV / 2.513e-47:.3e} rho_DE   (doc: ~4e52)")

print("=" * 70)
print("5. GDM table: w_A = eps * u * exp(-u), u=(a/ac)^3, eps=0.08, ac=0.676")
print("   rho_A deviation from a^-3: exp(-eps*(1-exp(-u))) - 1")
eps, ac = 0.08, 0.676
for a in [0.3, ac, 1.0]:
    u = (a / ac)**3
    w = eps * u * np.exp(-u)
    dev = np.exp(-eps * (1 - np.exp(-u))) - 1
    print(f"   a={a:.3f}: w_A = {w:+.4f} (doc +0.006/+0.029/+0.010), dev = {dev*100:+.2f}% (doc -0.67/-4.93/-7.40)")

print("=" * 70)
print("6. CPL equivalence: w(a) = -0.8465 - 0.2098*(1-a) vs printed w(z)")
for z, wp in [(0, -0.848), (0.5, -0.917), (1, -0.954), (2, -0.981)]:
    a = 1 / (1 + z)
    wc = -0.8465 - 0.2098 * (1 - a)
    print(f"   z={z}: CPL {wc:+.4f} vs printed {wp:+.3f}  (residual {wc-wp:+.4f})")

print("=" * 70)
print("7. DESI DR2 + CMB pulls, published combination (w0, wa) = (-0.42 +- 0.21, -1.75 +- 0.58)")
print(f"   w0 pull: model -0.8465 -> {abs(-0.8465 + 0.42)/0.21:.2f} sigma   (doc: 2.33)")
print(f"   wa pull: model -0.2098 -> {abs(-0.2098 + 1.75)/0.58:.2f} sigma   (doc: 2.75)")
print(f"   distance of w0=-0.8465 from LambdaCDM (-1) in units of 0.21: {abs(-0.8465+1)/0.21:.2f} sigma (doc: <1)")

print("=" * 70)
print("8. Planck pressure P_Pl = c^7/(hbar G^2)")
c, hbar, G = 299792458.0, 1.054571817e-34, 6.67430e-11
print(f"   P_Pl = {c**7 / (hbar * G**2):.3e} Pa   (doc: 4.63e113)")

print("=" * 70)
print("9. cs,A^2 denominator pole: c14*(2+3*c2) = 0 -> c2 =", -2/3, " (doc: pole at c2 = -2/3)")
