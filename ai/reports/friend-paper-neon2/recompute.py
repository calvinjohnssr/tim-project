#!/usr/bin/env python3
"""
CDT-EFT (Neon, Dec 17 2026) -- independent recompute of the 20-point scorecard.

Datasets are the project's verified sets (Algorithm v2 / D2 growth run):
  * DESI DR2 BAO, Table IV of arXiv:2503.14738: 6 bins x (DM/rd, DH/rd, corr)
    + BGS DV/rd  -> the document's "13 points".
  * RSD fsigma8: BOSS DR12 / eBOSS DR16 compilation used in Algorithm v2.
  * S8: DES Y6 0.789+-0.012, KiDS-Legacy 0.815+-0.019, HSC Y3 0.805+-0.018.

Tests:
  A. Where does the document's LCDM BAO chi2 = 76.75 come from?
     Score plain LCDM at (i) the Planck point, (ii) the document's own
     baseline (Om0=0.2930, h=0.674) with rd frozen at 147.09 Mpc,
     (iii) the same baseline with its SELF-CONSISTENT rd (Aubourg+15),
     (iv) the same baseline with rd profiled (best-fit scale).
  B. Gate 5 arithmetic: S8 chi2 at the document's S8 values; LCDM growth
     (printed growth eq. at beta_tilde=0 limit) at the document baseline.
  C. CDT-EFT background: integrate the printed action's field in the
     document's apparent normalisation (psi in units of psi_void, densities
     in rho_crit,0, V = V0 (psi^2-1)^2, V0 shot so rho_psi(1)=0.707),
     for K = (M_Pl/psi_void)^2 in {0.3, 1, 3, 10}; score BAO in both rd
     modes; integrate the printed growth equation (xi_drag=0,
     G_eff/G = 1 + 2 beta_tilde^2 psi^2) and score RSD + S8.
"""
import numpy as np
from scipy.integrate import solve_ivp, cumulative_trapezoid
from scipy.optimize import brentq

C_KMS = 299792.458
H0 = 67.4                      # document baseline h = 0.674
WB = 0.02236                   # document baseline omega_b
OMR = 9.15e-5                  # document baseline Omega_r

# ---------------- data ----------------
BAO = [(0.510, 13.588, 0.167, 21.863, 0.425, -0.459),
       (0.706, 17.351, 0.177, 19.455, 0.330, -0.404),
       (0.934, 21.576, 0.152, 17.641, 0.193, -0.416),
       (1.321, 27.601, 0.318, 14.176, 0.221, -0.434),
       (1.484, 30.512, 0.760, 12.817, 0.516, -0.500),
       (2.330, 38.988, 0.531,  8.632, 0.101, -0.431)]
BGS = (0.295, 7.942, 0.075)
RSD = [(0.38, 0.497, 0.045), (0.51, 0.458, 0.038),
       (0.61, 0.436, 0.034), (0.70, 0.473, 0.041)]
S8DATA = [(0.789, 0.012), (0.815, 0.019), (0.805, 0.018)]

def rd_aubourg(om_h2, wb=WB, wnu=0.00064):
    """Aubourg et al. 2015 CAMB-calibrated drag-epoch sound horizon [Mpc]."""
    return (55.154 * np.exp(-72.3 * (wnu + 0.0006) ** 2)
            / (om_h2 ** 0.25351 * wb ** 0.12807))

def bao_chi2(E_of_z, rd, h=H0 / 100.0):
    """chi2 over the 13 DESI DR2 points for expansion history E(z)=H/H0."""
    ch = C_KMS / (100.0 * h)   # c/H0 in Mpc
    chi2 = 0.0
    for (z, dm_o, dm_s, dh_o, dh_s, corr) in BAO:
        zz = np.linspace(0.0, z, 400)
        DM = ch * np.trapezoid(1.0 / E_of_z(zz), zz)
        DH = ch / E_of_z(np.array([z]))[0]
        r = np.array([DM / rd - dm_o, DH / rd - dh_o])
        cov = np.array([[dm_s ** 2, corr * dm_s * dh_s],
                        [corr * dm_s * dh_s, dh_s ** 2]])
        chi2 += float(r @ np.linalg.inv(cov) @ r)
    z, dv_o, dv_s = BGS
    zz = np.linspace(0.0, z, 400)
    DM = ch * np.trapezoid(1.0 / E_of_z(zz), zz)
    DH = ch / E_of_z(np.array([z]))[0]
    DV = (z * DM ** 2 * DH) ** (1.0 / 3.0)
    chi2 += ((DV / rd - dv_o) / dv_s) ** 2
    return chi2

def lcdm_E(om0):
    return lambda z: np.sqrt(OMR * (1 + z) ** 4 + om0 * (1 + z) ** 3
                             + (1.0 - om0 - OMR))

def growth(om_of_a, geff_of_a, xi_ompsi=None, a_ini=1e-3):
    """Solve the printed growth eq. (primes = d/d ln a):
       D'' + [2 + H'/H + xi*Omega_psi] D' - 1.5 Om_m(a) Geff D = 0,
       on a pure-LCDM-like background caller-supplied via om_of_a(a)
       and the Hubble drag from E(a) reconstructed by quadrature.
       Returns D(a) normalised D(1)=1 and f(a)=dlnD/dlna."""
    # We integrate in ln a with E(a) from om_of_a closure:
    # E^2 = Om_m,0 a^-3 ... caller passes E_of_a instead. See growth2.
    raise NotImplementedError

def growth2(E_of_a, om_m_of_a, geff_of_a, drag_of_a=None, a_ini=1e-3):
    lna = np.linspace(np.log(a_ini), 0.0, 4000)
    a = np.exp(lna)
    E = E_of_a(a)
    dlnE = np.gradient(np.log(E), lna)
    omm = om_m_of_a(a)
    geff = geff_of_a(a)
    drag = drag_of_a(a) if drag_of_a is not None else np.zeros_like(a)
    def rhs(x, y):
        D, Dp = y
        i = np.clip(np.searchsorted(lna, x) - 1, 0, len(a) - 2)
        f = (x - lna[i]) / (lna[i + 1] - lna[i])
        dl = dlnE[i] * (1 - f) + dlnE[i + 1] * f
        om = omm[i] * (1 - f) + omm[i + 1] * f
        ge = geff[i] * (1 - f) + geff[i + 1] * f
        dr = drag[i] * (1 - f) + drag[i + 1] * f
        return [Dp, -(2.0 + dl + dr) * Dp + 1.5 * om * ge * D]
    sol = solve_ivp(rhs, [lna[0], 0.0], [a_ini, a_ini],
                    t_eval=lna, rtol=1e-9, atol=1e-12, method="DOP853")
    D, Dp = sol.y
    return a, D / D[-1], (Dp / D)

def s8_chi2(s8):
    return sum(((s8 - v) / s) ** 2 for v, s in S8DATA)

def rsd_chi2(a, D, f, sig8_0):
    chi2 = 0.0
    fs8 = []
    for (z, v, s) in RSD:
        az = 1.0 / (1.0 + z)
        i = np.argmin(np.abs(a - az))
        val = f[i] * sig8_0 * D[i]
        fs8.append(val)
        chi2 += ((val - v) / s) ** 2
    return chi2, fs8

print("=" * 78)
print("A. THE LCDM BAO BASELINE -- WHERE DOES 76.75 COME FROM?")
print("=" * 78)
h = H0 / 100.0
om_doc = 0.2930
wm_doc = om_doc * h ** 2
wm_planck = WB + 0.1200
om_planck = wm_planck / h ** 2
print(f"document baseline: Om0={om_doc}, h={h} -> omega_m = {wm_doc:.5f}")
print(f"Planck point     : omega_c=0.1200 -> Om0 = {om_planck:.4f}")
print(f"Aubourg rd(Planck omega_m incl. nu) = {rd_aubourg(wm_planck):.2f} Mpc"
      f"   (Planck published 147.09)")
print(f"Aubourg rd(document omega_m incl. nu) = {rd_aubourg(wm_doc):.2f} Mpc")
print(f"ratio = {rd_aubourg(wm_doc)/rd_aubourg(wm_planck):.4f}")

E_doc = lcdm_E(om_doc)
E_pl = lcdm_E(om_planck)
print(f"\n(i)   LCDM Planck point, rd=147.09 frozen : chi2_BAO = "
      f"{bao_chi2(E_pl, 147.09):7.2f}")
print(f"      LCDM Planck point, rd self-consist. : chi2_BAO = "
      f"{bao_chi2(E_pl, rd_aubourg(wm_planck)):7.2f}")
print(f"(ii)  LCDM doc baseline, rd=147.09 frozen : chi2_BAO = "
      f"{bao_chi2(E_doc, 147.09):7.2f}   <-- document claims 76.75")
print(f"(iii) LCDM doc baseline, rd self-consist. : chi2_BAO = "
      f"{bao_chi2(E_doc, rd_aubourg(wm_doc)):7.2f}")
# profiled rd: chi2 is quadratic-ish in 1/rd; scan
rds = np.linspace(140.0, 158.0, 361)
vals = [bao_chi2(E_doc, r) for r in rds]
i = int(np.argmin(vals))
print(f"(iv)  LCDM doc baseline, rd profiled      : chi2_BAO = "
      f"{vals[i]:7.2f} at rd = {rds[i]:.1f} Mpc")
vals_pl = [bao_chi2(E_pl, r) for r in rds]
j = int(np.argmin(vals_pl))
print(f"      LCDM Planck point, rd profiled      : chi2_BAO = "
      f"{vals_pl[j]:7.2f} at rd = {rds[j]:.1f} Mpc")

print()
print("=" * 78)
print("B. GATE 5 ARITHMETIC (document's own S8 values, project S8 data)")
print("=" * 78)
print(f"S8 chi2 at LCDM 0.8136 (document) : {s8_chi2(0.8136):.2f}"
      f"   (document: 4.45)")
print(f"S8 chi2 at CDT  0.7964 (document) : {s8_chi2(0.7964):.2f}"
      f"   (document: 1.57)")
print(f"S8 chi2 at Planck LCDM 0.832     : {s8_chi2(0.832):.2f}")
print(f"S8 chi2 at D2 fiducial LCDM 0.8415: {s8_chi2(0.8415):.2f}")

# LCDM growth at the document baseline, sigma8 fixed by document S8=0.8136
sig8_doc = 0.8136 / np.sqrt(om_doc / 0.3)
E2 = lambda a: np.sqrt(OMR * a ** -4 + om_doc * a ** -3 + (1 - om_doc - OMR))
omm = lambda a: om_doc * a ** -3 / E2(a) ** 2
one = lambda a: np.ones_like(np.asarray(a, dtype=float))
a, D, f = growth2(E2, omm, one)
c, fs8 = rsd_chi2(a, D, f, sig8_doc)
print(f"\nLCDM growth at doc baseline (Om={om_doc}, sigma8={sig8_doc:.4f}):")
print(f"  fsigma8(z) = {[round(x,3) for x in fs8]}")
print(f"  RSD chi2 = {c:.2f}   (document claims LCDM RSD = 1.53)")
print(f"  => LCDM growth total (RSD+S8) = {c + s8_chi2(0.8136):.2f}"
      f"   (document Gate 5: 5.98)")

# G_eff size at the calibrated point
bt = 0.02
print(f"\nG_eff/G - 1 at psi=psi_void : {2*bt**2:.2e}")
print(f"G_eff/G - 1 at psi=1.46 psi_void: {2*bt**2*1.46**2:.2e}")
print(f"Gate 4 check: 2 beta_tilde^2 psi_SS^2 at psi_SS=3.3e-5 = "
      f"{2*bt**2*(3.3e-5)**2:.2e}  (document: gamma-1 = 8.89e-13)")

print()
print("=" * 78)
print("C. CDT-EFT BACKGROUND FROM THE PRINTED ACTION (normalised units)")
print("=" * 78)
print("psi in units of psi_void; densities in rho_crit,0; V = V0 (psi^2-1)^2;")
print("K = (M_Pl/psi_void)^2 sets the field mass; V0 shot so rho_psi(1)=0.707;")
print("psi(a=1e-3)=1.46, psi'=0; matter-coupling source included (beta_t=0.02).")

def cdt_background(K, om0=om_doc):
    omr, omm0 = OMR, om0
    def equations(lna, y, V0):
        x, xp = y
        a = np.exp(lna)
        V = V0 * (x * x - 1.0) ** 2
        Vp = 4.0 * V0 * x * (x * x - 1.0)
        kin = xp * xp / (6.0 * K)          # rho_kin/E^2 piece needs E; use E2 below
        # E^2 = omr a^-4 + omm0 a^-3 + rho_psi ; rho_psi = E^2 xp^2/(6K) + V
        # => E^2 = (omr a^-4 + omm0 a^-3 + V) / (1 - xp^2/(6K))
        E2v = (omr * a ** -4 + omm0 * a ** -3 + V) / max(1.0 - xp * xp / (6.0 * K), 1e-6)
        rho_psi = E2v * xp * xp / (6.0 * K) + V
        return E2v, rho_psi, V
    def rhs(lna, y, V0):
        x, xp = y
        a = np.exp(lna)
        E2v, rho_psi, Vv = equations(lna, y, V0)
        Vp = 4.0 * V0 * x * (x * x - 1.0)
        om_a = omm0 * a ** -3 / E2v
        # dlnE/dlna from Friedmann: -(3/2)(1 + w_tot); w_tot from components
        w_psi = (E2v * xp * xp / (6.0 * K) - Vv) / max(rho_psi, 1e-30) if rho_psi > 0 else -1.0
        w_tot = (omm0 * a ** -3 * 0.0 + (omr * a ** -4) / 3.0 + w_psi * rho_psi) / E2v
        dlnE = -1.5 * (1.0 + w_tot)
        coup = 3.0 * K * bt ** 2 * om_a * x   # (beta/2) rho_m psi^2 in V_eff, x-eq form
        dxp = -(3.0 + dlnE) * xp - (3.0 * K * Vp + coup) / E2v
        return [xp, dxp]
    def rho_psi_today(V0):
        sol = solve_ivp(rhs, [np.log(1e-3), 0.0], [1.46, 0.0], args=(V0,),
                        rtol=1e-8, atol=1e-11, method="DOP853")
        x, xp = sol.y[:, -1]
        E2v, rho_psi, _ = equations(0.0, [x, xp], V0)
        return rho_psi, sol
    lo, hi = 0.05, 3.0
    try:
        V0 = brentq(lambda v: rho_psi_today(v)[0] - 0.707, lo, hi, xtol=1e-4)
    except Exception as e:
        return None, f"V0 shooting failed: {e}"
    _, sol = rho_psi_today(V0)
    lna = sol.t; a = np.exp(lna); x, xp = sol.y
    V = V0 * (x * x - 1.0) ** 2
    E2v = (OMR * a ** -4 + om_doc * a ** -3 + V) / (1.0 - xp * xp / (6.0 * K))
    rho_psi = E2v * xp * xp / (6.0 * K) + V
    E = np.sqrt(E2v)
    return (V0, a, x, xp, E, rho_psi, V), None

for K in (0.3, 1.0, 3.0, 10.0):
    out, err = cdt_background(K)
    if out is None:
        print(f"K={K}: {err}")
        continue
    V0, a, x, xp, E, rho_psi, V = out
    E_of_z = lambda z: np.interp(z, (1.0 / a - 1.0)[::-1], E[::-1])
    chi_frozen = bao_chi2(E_of_z, 147.09)
    chi_self = bao_chi2(E_of_z, rd_aubourg(wm_doc))
    w0 = (E[-1] ** 2 * xp[-1] ** 2 / (6 * K) - V[-1]) / rho_psi[-1]
    print(f"K={K:>4}: V0={V0:.4f}  psi(1)={x[-1]:.3f}  w_psi(0)={w0:+.3f}  "
          f"rho_psi(a=0.01)={rho_psi[np.argmin(np.abs(a-0.01))]:.3f}  "
          f"chi2_BAO(rd=147.09)={chi_frozen:8.2f}  "
          f"chi2_BAO(rd self-cons)={chi_self:8.2f}")
    # growth with the printed equation on this background
    E2f = lambda av: np.interp(np.log(av), np.log(a), E)
    omf = lambda av: om_doc * np.asarray(av) ** -3 / E2f(av) ** 2
    geff = lambda av: 1.0 + 2.0 * bt ** 2 * np.interp(np.log(av), np.log(a), x) ** 2
    aa, DD, ff = growth2(E2f, omf, geff)
    # sigma8(0): scale the document-baseline LCDM sigma8 by the ratio of
    # un-normalised growth factors D(1)/D(a_ini) = 1 / D_returned(a_ini).
    EL = lambda av: np.sqrt(OMR * np.asarray(av) ** -4 + om_doc * np.asarray(av) ** -3 + (1 - om_doc - OMR))
    omL = lambda av: om_doc * np.asarray(av) ** -3 / EL(av) ** 2
    aL, DL, fL = growth2(EL, omL, one)
    i0 = np.argmin(np.abs(aa - 1e-3)); i0L = np.argmin(np.abs(aL - 1e-3))
    ratio = (1.0 / DD[i0]) / (1.0 / DL[i0L])
    sig8_cdt = sig8_doc * ratio
    s8_cdt = sig8_cdt * np.sqrt(om_doc / 0.3)
    cr, fs8c = rsd_chi2(aa, DD, ff, sig8_cdt)
    print(f"      growth: D-ratio vs LCDM-baseline = {ratio:.4f} -> "
          f"sigma8 = {sig8_cdt:.4f}, S8 = {s8_cdt:.4f}")
    print(f"      RSD chi2 = {cr:.2f} (doc CDT: 1.73), "
          f"S8 chi2 = {s8_chi2(s8_cdt):.2f} (doc CDT: 1.57), "
          f"growth total = {cr + s8_chi2(s8_cdt):.2f} (doc CDT: 3.29)")
    print(f"      fsigma8 = {[round(v,3) for v in fs8c]}")
