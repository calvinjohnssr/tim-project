#!/usr/bin/env python3
"""UDO-EFT v24.3 — independent analytic recomputations from the document's own
constants. Every check uses the printed formulas and printed inputs only."""
import numpy as np

G = 6.67430e-11            # m^3 kg^-1 s^-2
C = 299792458.0            # m/s
MSUN = 1.98847e30          # kg
AU = 1.495978707e11        # m
KB = 1.380649e-23          # J/K
MP_KG = 1.67262192369e-27  # kg
HBAR_EV_S = 6.582119569e-16  # eV s
MPC_KM = 3.0856775814913673e19  # km per Mpc
TCRIT = 1.0e-29            # s^-2 (printed)
GDAG = 1.20e-10            # m/s^2, RAR scale as run in the SPARC pass

def fV(T):
    x = T / TCRIT
    return (np.sqrt(1.0 + 4.0 * x) - 1.0) / (2.0 * x)

print("=== Switch 1: f_V checks (T = 2GM/r^3, T_crit = 1e-29 s^-2) ===")
# Earth self-tide at surface
M_E, R_E = 5.9722e24, 6.371e6
T_E = 2 * G * M_E / R_E**3
print(f"Earth surface self-tide: T = {T_E:.4e} s^-2, f_V = {fV(T_E):.4e}   [printed 1.80e-12]")
# Sun's tide at Saturn's orbit (mean / perihelion / aphelion)
for name, r_au in [('mean 9.537 AU', 9.537), ('perihelion 9.041 AU', 9.041), ('aphelion 10.034 AU', 10.034)]:
    T_S = 2 * G * MSUN / (r_au * AU)**3
    print(f"Sun tide at Saturn ({name}): T = {T_S:.4e}, f_V = {fV(T_S):.4e}   [printed 3.55e-7]")
# Sun's own Vainshtein tidal radius r_T = (2GM/T_crit)^(1/3)
rT_sun = (2 * G * MSUN / TCRIT) ** (1/3)
print(f"r_T(Sun) = {rT_sun:.4e} m = {rT_sun/AU:.1f} AU")

print("\n=== Wide binaries: Switch 1 + Eq. A with the RAR law as run in the SPARC pass ===")
print("g_SF = g_RAR - g_N,  g_eff = g_N + f_V * g_SF (f_SF phase = 1),  dv/v = sqrt(g_eff/g_N) - 1")
for Mtot in (1.0, 2.0):
    for r_kau in (5.0, 10.0, 20.0):
        r = r_kau * 1e3 * AU
        M = Mtot * MSUN
        T = 2 * G * M / r**3
        fv = fV(T)
        gN = G * M / r**2
        gRAR = gN / (1.0 - np.exp(-np.sqrt(gN / GDAG)))
        gSF = gRAR - gN
        dvv = np.sqrt(1.0 + fv * gSF / gN) - 1.0
        print(f"M={Mtot:.0f} Msun r={r_kau:4.0f} kAU: T={T:.3e} f_V={fv:.4f} g_N={gN:.3e} "
              f"g_SF/g_N={gSF/gN:.3f} dv/v={100*dvv:+.3f}%   [printed: <= +0.41% at 20 kAU]")

print("\n=== Birefringence arithmetic ===")
cEM, dth = 0.0353, 0.2739
beta_rad = 0.5 * cEM * dth
print(f"beta = (c_EM/2)(Dtheta/M_Pl) = {beta_rad:.6e} rad = {np.degrees(beta_rad):.4f} deg  [printed 0.277]")
MPL_RED_GEV = 2.43528e18
print(f"g_phi_gamma = c_EM/M_Pl(red) = {cEM/MPL_RED_GEV:.4e} GeV^-1   [printed 1.45e-20]")

print("\n=== Clock field mass vs Hubble at z_trans = 200 ===")
H0, Om = 69.3, 0.3041
Hz = H0 * np.sqrt(Om * 201.0**3)          # km/s/Mpc, matter era
Hz_si = Hz / MPC_KM                        # s^-1
hbarH = HBAR_EV_S * Hz_si                  # eV
print(f"H(z=200) = {Hz:.1f} km/s/Mpc = {Hz_si:.4e} s^-1; hbar*H = {hbarH:.4e} eV")
print(f"m_chi printed 6.96e-30 eV -> m_chi / (hbar H) = {6.96e-30/hbarH:.3f}   (m = 3H convention)")

print("\n=== Fusion ladder: T_implied = tau_ign * alpha_v * mu * (m_p c^2 / k_B) ===")
mpc2_kB = MP_KG * C**2 / KB                # K
print(f"m_p c^2 / k_B = {mpc2_kB:.5e} K; alpha_v = 1.11")
rows = [('D', 1.35e-7, 0.61, '~1e6'), ('H', 1.35e-6, 0.61, '~(0.4-1)e7'),
        ('He', 6.20e-6, 4/3, '~1e8'), ('C', 2.89e-5, 12/7, '~(6-8)e8'),
        ('O', 6.95e-5, 16/9, '~(1.5-2)e9'), ('Si', 1.32e-4, 28/15, '~(2.8-3.5)e9')]
for sp, tau, mu, std in rows:
    print(f"{sp:>3}: tau={tau:.3e} mu={mu:.3f} -> T_implied = {tau*1.11*mu*mpc2_kB:.3e} K   [standard ignition {std}]")
tau_sun = G * MSUN / (6.957e8 * C**2)
print(f"tau_sig(Sun) recomputed = {tau_sun:.4e}   [printed 2.12e-6]")

print("\n=== Lambda_V <-> T_crit dictionary ===")
Lam = 3.48e-11  # eV
Tcrit_eV2 = TCRIT * HBAR_EV_S**2
print(f"T_crit = {Tcrit_eV2:.4e} eV^2;  Lambda_V^3/(4 M_Pl_red) = {Lam**3/(4*2.43528e27):.4e} eV^2; "
      f"ratio = {Tcrit_eV2/(Lam**3/(4*2.43528e27)):.4f}")

print("\n=== wa tie and Eq. C ===")
w0 = -0.933
print(f"wa = -0.90*(1+w0) = {-0.90*(1+w0):+.4f}   [printed -0.060]")

print("\n=== AIC parameter counting (printed numbers) ===")
print("vs LCDM: dchi2 = -4.14, dAIC = -2.14  -> implied dk = (dAIC-dchi2)/2 = +1.00")
print("vs w0waCDM: dchi2 = +0.06, dAIC = -1.93 -> implied dk = -0.995 (~-1)")
print("Document's own MCMC marginalises BOTH w0 (posterior printed) and m_e (posterior printed):")
print("dk >= +2 vs LCDM for that run -> compressed-run dAIC would be -2.10 + 2*2 = +1.90 (not quoted).")
print("Constants sheet calls w0=-0.933 'locked w/ Pantheon+' and m_e=1.016 the 'locked baseline':")
print("if both locked in the joint run, dk = 0 -> dAIC = dchi2 = -4.14 (not -2.14).")
