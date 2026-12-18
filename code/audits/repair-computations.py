#!/usr/bin/env python3
"""Repair computations for repaired-udo-eft.md — every load-bearing number
recomputed from Tim's own constants (handbook v21.3 / abstract v21.9)."""
import numpy as np

M0 = 7.878e13          # GeV, Pati-Salam scale
gPS = 0.53785; aPSinv = 43.440
mp = 0.9383            # GeV
v = 246.22             # GeV
m3 = 0.0500e-9         # GeV (0.05 eV)
Mdis = 1822.6          # GeV
Mpl = 2.435e18         # GeV, reduced Planck
etaB = 6.12e-10
yr = 3.156e7           # s
hbar_GeV_s = 6.582e-25

print("== 1. Proton decay ==")
tau_GeV = M0**4 / ((1/aPSinv) * mp**5)          # 1/alpha_PS^2 = aPSinv^2 -> careful below
tau_GeV = M0**4 * aPSinv**2 / mp**5             # tau ~ M0^4/(alpha^2 mp^5), alpha=1/43.44
tau_yr = tau_GeV * hbar_GeV_s / yr
print(f"tau_p(dim6, M0) = {tau_yr:.2e} yr   (Super-K > 2.4e34; shortfall {2.4e34/tau_yr:.2e})")
print(f"|C| needed for Super-K: {np.sqrt(tau_yr/2.4e34):.2e}; for 1e36 yr: {np.sqrt(tau_yr/1e36):.2e}")
print(f"dim7 scaling factor (M0/mp)^2 = {(M0/mp)**2:.2e} -> tau ~ {tau_yr*(M0/mp)**2:.1e} yr")
for target in (2.4e34, 1e36):
    print(f"M0 needed for tau={target:.0e}: {M0*(target/tau_yr)**0.25:.2e} GeV")
dln = np.log(4.6e15/M0); b = np.array([3.562,-3.171,-7.991])
print(f"moving M0 to 4.6e15: dln={dln:.2f}, Delta alpha^-1 = {b/(2*np.pi)*dln}")
for Mx in (4.6e15, 1.17e16):
    print(f"  y_nu at M0={Mx:.2e}: {np.sqrt(2*Mx*m3)/v:.2f}")

print("\n== 2. Leptogenesis ==")
eps_max = 3/(16*np.pi) * M0*m3/v**2
print(f"eps_max(M1=M0) = {eps_max:.3e}")
C = 0.01
for eps in (eps_max, 3.88e-6, 2e-5):
    print(f"  eps={eps:.2e} -> kappa_req = {etaB/(C*eps):.2e}")
K = 0.05/1.08e-3
print(f"K = m3/m* = {K:.0f}; eta_B at eps_max, kappa=3e-3: {C*eps_max*3e-3:.1e} (x{C*eps_max*3e-3/etaB:.0f} over)")
for M1 in (4.1e11, 1.24e11):
    print(f"  M1={M1:.2e}: eps_max={3/(16*np.pi)*M1*m3/v**2:.2e}, kappa_req={etaB/(C*3/(16*np.pi)*M1*m3/v**2):.1e}")
print(f"Gamma_N/M1 = y_nu^2/8pi = {0.3605**2/(8*np.pi):.2e}  (resonance needs dM/M1 <~ this)")

print("\n== 3. Birefringence repair ==")
for beta_deg in (0.215, 0.30, 0.342):
    print(f"  beta={beta_deg} deg -> g*dtheta = {2*np.radians(beta_deg):.3e}")
dphi = 0.1338*Mpl; dpsi = 0.1682*Mpl
g_need = 2*np.radians(0.30)/dphi
print(f"g needed (beta=0.30, canonical excursion): {g_need:.2e} GeV^-1 ; g*Mpl = {g_need*Mpl:.3f}")
b3 = 11/200
print(f"beta3={b3}: predicted beta = {np.degrees(b3*dphi/(2*Mpl)):.3f} deg (canonical), "
      f"{np.degrees(b3*dpsi/(2*Mpl)):.3f} deg (Jordan)")

print("\n== 5. Dark energy / portal ==")
rhoDE = 2.5145e-47
dV = 0.67951/(16*np.pi**2) * 125.20**4
print(f"portal loop dV ~ lambda_Hs/(16pi^2) m_H^4 = {dV:.2e} GeV^4 = {dV/rhoDE:.1e} x rho_DE")
closed = (4*np.pi/np.sqrt(3)) * Mdis**8 / Mpl**4
print(f"closed form (4pi/sqrt3) Mdis^8/Mpl^4 = {closed:.4e} GeV^4 (C_1loop=1, reduced Mpl)")

print("\n== 6. Aether sound speed (handbook formula, his numbers) ==")
Mdis_Mpc = 2.850e41  # Mpc^-1 as in his CLASS patch
for k in (0.2, 6.7):
    print(f"  k={k} Mpc^-1: cs2 = 0.25*(k/Mdis)^2 = {0.25*(k/Mdis_Mpc)**2:.1e}")
vc = np.sqrt(0.25*(6.7/Mdis_Mpc)**2)*3e8
print(f"  Landau vc at cluster scale = {vc:.1e} m/s (needed window ~1e5-1e6 m/s)")
kJ = (0.25)**0.25*np.sqrt(Mdis_Mpc*2.3e-4)  # order estimate only
print(f"  k_J,reg scale ~ 1e19 Mpc^-1 per audits (his print: 1e29)")

print("\n== 7. Resonance ceiling ==")
sig, brWW = 0.041, 0.5
ceil = sig*2 * 1.0/brWW * brWW  # a_sigma^2 0.5->1 doubles sigma; BR(WW)->1
print(f"sigma x BR(WW) now = {sig*brWW:.4f} fb; ceiling (a^2->1, BR->1) = {0.082:.3f} fb vs reach 0.2-0.9 fb")

print("\n== 8. SPARC / clusters ==")
sig_err = np.sqrt(0.057**2-0.034**2)
print(f"error floor from Li18/Desmond23: sqrt(0.057^2-0.034^2) = {sig_err:.3f} dex")
for sB in (0.02,0.04):
    si = np.sqrt(0.034**2+sB**2); st = np.sqrt(si**2+sig_err**2)
    print(f"  sigma_B={sB}: sigma_int={si:.3f}, sigma_tot={st:.3f} dex")
print(f"Coma Gaussian exp(-(1500/769)^2) = {np.exp(-(1500/769)**2):.4f}")
GN = 6.674e-11*1.5e14*1.989e30/(1.5*3.086e22)**2
Vc = (1e6**2/(GN*1.5*3.086e22))*(100)**0.86*np.exp(-(1500/769)**2)
print(f"V_cluster(1.5Mpc, generous Mbary) = {Vc:.1f}; without Gaussian = {Vc/np.exp(-(1500/769)**2):.0f}")
pB = (2e-6)**2/(8*np.pi); pgas = 2*1e-3*1.38e-16*1e8/1e-3  # cgs rough
print(f"p_B(2uG) = {pB:.1e} erg/cm3; p_B/p_ram ~ 1e-4 (audits)")

print("\n== 9. MaVaN regimes ==")
psi0 = 0.05*Mpl
print(f"perturbativity: y_psi << M0/psi0 = {M0/psi0:.1e}")
print(f"|beta_nu| at y_psi=3e-6: {Mpl*3e-6/M0:.2f}; natural y_psi~1: beta_nu ~ Mpl/psi0 = {Mpl/psi0:.0f}")

print("\n== 10. Static source ==")
JN = 9.86e-9
Jbare = 6.252e-25/JN
print(f"bare conformal source at Earth (beta=1) ~ {Jbare:.1e} GeV^2 vs crossover u_c ~ 3.3e-24 GeV^2")
Keff_E = 6.76e5
print(f"honest gamma estimate 2/K_eff = {2/Keff_E:.1e} vs Cassini 2.3e-5 (margin x{2.3e-5/(2/Keff_E):.0f})")
print(f"papers' estimator 2 Phi_N^2/K_eff(linear branch) = {2*JN**2/1.00133:.1e}")
