#!/usr/bin/env python3
"""
V4 computations (Dec 16, 2026).
Every number printed here is either (a) computed fresh below, or (b) traced in
v4.md to a filed computation (repair-computations.py, deeper-pass-computations.py,
recompute-v3.py, recompute-v231.py). Nothing is inherited without one of those two.

Sections:
 1. R3 birefringence: band edges from beta_3 and the two filed excursions;
    pulls vs the joint ACT DR6 + Planck PR4 measurement; band/1-sigma overlap.
 2. Excursion fraction on the adopted (Model v2 / repair S2.11) trajectory:
    f = Dpsi(z<0.5)/Dpsi(total), and the sharpened beta(z~0.5) sub-band.
    The trajectory shape is the filed Model v2 w(z) (repair S2.5):
    w = -0.848, -0.917, -0.954, -0.981 at z = 0, 0.5, 1, 2, freezing to -1
    at high z ((1+w) decaying as (1+z)^-3 beyond z=2, normalized at z=2).
 3. PPN profile (deeper pass S2): gamma(r)-1 = -2.96e-6 * beta^(6/5) * (r/AU)^(8/5)
    at beta = 1 and at the Oklo bound beta_max = 4.1e-8 (deeper pass S1).
 4. R1 proton-lifetime channel scalings from the dim-6 anchor at M0.
"""
import numpy as np
from scipy.integrate import quad

deg = 180.0/np.pi

print("="*72)
print("1. R3 birefringence band from beta_3 = 11/200 and the filed excursions")
beta3 = 11/200
for name, dpsi in [("canonical", 0.1338), ("Jordan", 0.1682)]:
    beta_ang = beta3*dpsi/2.0          # radians
    print(f"   {name:9s} Dpsi = {dpsi:.4f} M_Pl -> beta = {beta_ang*deg:.4f} deg")
band = np.array([beta3*0.1338/2*deg, beta3*0.1682/2*deg])
meas, sig = 0.277, 0.057
print(f"   band = [{band[0]:.3f}, {band[1]:.3f}] deg ; joint ACT+Planck = {meas} +- {sig}")
for lab, v in [("lower edge", band[0]), ("midpoint", band.mean()), ("upper edge", band[1])]:
    print(f"   pull {lab:10s}: {abs(meas-v)/sig:.2f} sigma ; chi2 = {((meas-v)/sig)**2:.2f}")
lo, hi = meas-sig, meas+sig
overlap = max(0.0, min(band[1], hi)-max(band[0], lo))
print(f"   measurement 1-sigma interval [{lo:.3f},{hi:.3f}]; overlap = {overlap:.3f} deg"
      f" = {100*overlap/(band[1]-band[0]):.0f}% of the band")

print("="*72)
print("2. Excursion fraction on the adopted trajectory (Model v2 w(z), repair S2.5)")
zpts = np.array([0.0, 0.5, 1.0, 2.0])
wpts = np.array([-0.848, -0.917, -0.954, -0.981])
Om0, Ode0 = 0.31355, 0.68645

def oneplusw(z):
    if z <= 2.0:
        # linear interpolation in ln(1+z) through the filed points
        x = np.log1p(z); xp = np.log1p(zpts)
        return np.interp(x, xp, 1.0+wpts)
    return (1.0+wpts[-1]) * ((1.0+z)/3.0)**-3

def rhoDE(z):
    # rho_DE(z)/rho_DE(0) = exp(3 * int_0^z (1+w)/(1+z') dz')
    val, _ = quad(lambda zp: oneplusw(zp)/(1.0+zp), 0, z, epsabs=1e-12)
    return np.exp(3*val)

def integrand(z):
    rde = rhoDE(z)
    Om_psi = Ode0*rde/(Ode0*rde + Om0*(1+z)**3)
    return np.sqrt(3*Om_psi*oneplusw(z))/(1+z)   # (1/M_Pl) dpsi/dz

tot, _  = quad(integrand, 0, 30, epsabs=1e-10, limit=200)
low, _  = quad(integrand, 0, 0.5, epsabs=1e-12)
f = low/tot
print(f"   shape integral: Dpsi(total) = {tot:.4f} M_Pl (shape normalization only),")
print(f"   Dpsi(z<0.5) = {low:.4f} M_Pl -> excursion fraction f = {f:.3f}")
print(f"   (registered envelope from the deeper pass: f in [0.45, 0.65])")
b05 = f*band
print(f"   sharpened beta(z~0.5) = f x band = [{b05[0]:.3f}, {b05[1]:.3f}] deg")
print(f"   registered scored envelope (deeper pass S3): [0.10, 0.17] deg")

print("="*72)
print("3. PPN profile gamma(r)-1 = -2.96e-6 * beta^(6/5) * (r/AU)^(8/5)")
for beta_c, lab in [(1.0, "beta = 1 (excluded by Oklo)"), (4.1e-8, "beta = beta_max = 4.1e-8")]:
    for r, rl in [(0.00744, "Cassini ray b=1.6 R_sun"), (0.387, "Mercury orbit"), (1.0, "1 AU")]:
        g = -2.96e-6 * beta_c**1.2 * r**1.6
        print(f"   {lab:28s} {rl:24s}: gamma-1 = {g:+.2e}")
    print(f"   {'':28s} force ratio F_psi/F_N (1 AU) = {2.96e-6*beta_c**1.2:.2e}")

print("="*72)
print("4. R1 proton lifetime: channel scalings from the dim-6 anchor at M0")
M0, mp = 7.878e13, 0.938
tau6 = 2.1e27
print(f"   dim-6 at M0 (mediator forbidden by Z3^B charge separation): {tau6:.1e} yr (excluded channel)")
print(f"   dim-7: x (M0/m_p)^2 = {(M0/mp)**2:.2e} -> tau ~ {tau6*(M0/mp)**2:.1e} yr")
print(f"   Planck-suppressed dim-6 (deeper-pass-computations.py S5): tau ~ 1.9e45 yr  <- the floor")
print(f"   Super-K bound 2.4e34 yr -> floor is ~{1.9e45/2.4e34:.0e} x the bound (~11 orders)")
