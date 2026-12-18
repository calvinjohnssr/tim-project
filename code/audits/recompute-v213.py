#!/usr/bin/env python3
"""Independent recomputation of UDO-EFT v21.3 handbook + v21.9 abstract claims.
All inputs taken from the documents' own constants. Run Dec 16, 2026."""
import numpy as np
from scipy.integrate import quad

GeV = 1.0
Mpl = 2.435e18          # reduced Planck mass, GeV (his input 01)
M0  = 7.878e13          # Pati-Salam scale, GeV (his input 02)
gPS = 0.53785
S2_new = 34.82846       # v21.3 S_inst/2
S2_old = 34.8285        # v19.5 S_inst/2
mZ  = 91.1876           # GeV
hbar_c_Mpc = 6.395e-39  # hbar*c in GeV*Mpc  (1 GeV^-1 = 6.395e-39 Mpc... check below)
# 1 GeV^-1 = 1.97327e-16 m = 6.395e-39 Mpc? 1.97327e-16 / 3.0857e22 = 6.395e-39. Yes.

print("="*70)
print("1. TRANSMUTATION CASCADE")
Mdis_new = Mpl*np.exp(-S2_new); Mdis_old = Mpl*np.exp(-S2_old)
print(f"  M_dis (S/2=34.82846) = {Mdis_new:.1f} GeV   (claimed 1822.6)")
print(f"  M_dis (S/2=34.8285 ) = {Mdis_old:.1f} GeV")
c = 2.99792458e8; hbar = 1.054571817e-34
Mdis = Mdis_new
# a0 = (1/3)(c/hbar)(Mdis^4/Mpl^3) in natural units: M^4/Mpl^3 is an energy; a0 = c/hbar * E * (hbar in J s)...
# (c/hbar)*E has units: E [GeV] -> convert: a0 = (1/3) * E_GeV * (GeV in J) * c / hbar_Js  / ... simpler: a [m/s^2] = E[GeV]*1.602e-10 J/GeV * c / hbar
E = Mdis**4/Mpl**3  # GeV
a0 = (1/3)*E*1.602176634e-10*c/hbar
print(f"  a_0 = {a0:.4e} m/s^2   (claimed 1.1604e-10)")
C1 = 1.00438
rhoDE = (4*np.pi/np.sqrt(3))*C1*Mdis**8/Mpl**4
rhoDE_noC = (4*np.pi/np.sqrt(3))*Mdis**8/Mpl**4
print(f"  rho_DE (with C_1loop=1.00438) = {rhoDE:.4e} GeV^4  (claimed 2.5239e-47)")
print(f"  rho_DE (C_1loop=1)            = {rhoDE_noC:.4e} GeV^4")
H0 = 67.40  # km/s/Mpc
H0_GeV = H0*1e3/3.085677581e22 * 6.582119569e-25  # km/s/Mpc -> 1/s -> GeV
rho_crit = 3*H0_GeV**2*Mpl**2
print(f"  rho_crit(h=0.674) = {rho_crit:.4e} GeV^4 -> Omega_DE = {rhoDE/rho_crit:.5f} (claimed 0.68645)")
print(f"  Gamma_dis = M_dis/(16 pi) = {Mdis/(16*np.pi):.2f} GeV (claimed 36.26)")
print(f"  v_dis = 2*M_dis = {2*Mdis/1e3:.4f} TeV (claimed 3.6452)")
print(f"  omega_m,eff = 0.02242+0.11944+0.00054 = {0.02242+0.11944+0.00054:.5f} (claimed 0.14240)")
print(f"  Omega_m,eff = 0.14240/0.6740^2 = {0.14240/0.6740**2:.5f} (claimed 0.31347)")
print(f"  flatness: 0.31347+0.00008+0.68645 = {0.31347+0.00008+0.68645:.5f}")
print(f"  a0/(c*H0_local): cH0(72.81) = {c*72.81e3/3.085677581e22:.4e} -> ratio {a0/(c*72.81e3/3.085677581e22):.4f} (claimed 0.1640; 1/2pi={1/(2*np.pi):.4f})")

print("="*70)
print("2. GAUGE COUPLINGS")
aPS_inv = 4*np.pi/gPS**2
print(f"  alpha_PS^-1 from g_PS=0.53785: {aPS_inv:.3f} (handbook uses 43.440)")
# v19.5 single-stage re-test (his old numbers): alpha^-1 = aPS^-1 + b/(2pi) ln(M0/mZ)
ln195 = np.log(M0/mZ)
b_old = np.array([3.4933,-3.1712,-8.1159])
res_old = aPS_inv + b_old/(2*np.pi)*ln195
print(f"  v19.5 single-stage with his b_eff: {res_old} (he claimed 59.01, 29.57, 8.47; v19.5 audit found 58.72, 29.57, 7.94)")
# required b for exact, single stage:
need = (np.array([59.01,29.57,8.47])-aPS_inv)*2*np.pi/ln195
print(f"  v19.5 required b_eff for exact: {need} (v19.5 audit said 3.5595 and -7.994)")
# v21.3 two-stage
ln1 = np.log(M0/Mdis); ln2 = np.log(Mdis/mZ)
bUV = np.array([3.562,-3.171,-7.991]); dth = np.array([-0.27,0.00,-0.49]); bSM = np.array([41/10,-19/6,-7])
res21 = 43.440 + bUV/(2*np.pi)*ln1 + dth + bSM/(2*np.pi)*ln2
print(f"  ln(M0/Mdis)={ln1:.4f}  ln(Mdis/mZ)={ln2:.4f}")
print(f"  v21.3 two-stage result: {res21} (claimed 59.01, 29.57, 8.47)")
res21b = aPS_inv + bUV/(2*np.pi)*ln1 + dth + bSM/(2*np.pi)*ln2
print(f"  v21.3 with alpha_PS^-1={aPS_inv:.3f} instead of 43.440: {res21b}")

print("="*70)
print("3. LEPTOGENESIS (Davidson-Ibarra)")
vEW = 246.22
eps_max = (3/(16*np.pi))*(M0*0.05e-9)/vEW**2
print(f"  eps_CP^max at M1=M0=7.878e13, m3=0.05 eV, v=246.22: {eps_max:.3e} (he claims 3.88e-6)")
print(f"  ratio claimed/true = {3.88e-6/eps_max:.2e}; with his extra sin(2th)=0.50: eps={0.5*eps_max:.3e}")
M1_implied = 3.88e-6*(16*np.pi/3)*vEW**2/0.05e-9
print(f"  M1 implied by eps=3.88e-6: {M1_implied:.3e} GeV")
print(f"  eta_B ~ 0.025*eps*kappa: eps_true -> kappa needed for 6.12e-10: {6.12e-10/(0.025*eps_max):.2e}")
print(f"                          eps_his  -> kappa needed: {6.12e-10/(0.025*3.88e-6):.2e}")
# y_nu implied by m3
ynu = np.sqrt(2*M0*0.05e-9/vEW**2)
print(f"  y_nu implied by m3 = y^2 v^2/(2 M0) = 0.05 eV: y_nu = {ynu:.4f} (v19.5 noted 0.360, a fitted input)")

print("="*70)
print("4. PROTON DECAY (dim-6 at M0)")
alphaPS = gPS**2/(4*np.pi); mp = 0.93827
tau_GeVinv = M0**4/(alphaPS**2*mp**5)
tau_yr = tau_GeVinv*6.582119569e-25/3.15576e7
print(f"  tau_p ~ M0^4/(alpha_PS^2 m_p^5) = {tau_yr:.2e} yr (he claims >1e36; Super-K limit 2.4e34)")

print("="*70)
print("5. GAMMA_DIS / H0")
g0 = (1-0.14306)**-0.5
print(f"  gamma_dis(0) = {g0:.5f} (claimed 1.08025); 67.40*gamma = {67.40*g0:.2f} (claimed 72.81)")
print(f"  abstract alpha_v*|delta_v| = 0.4087*0.35 = {0.4087*0.35:.5f} (handbook constant: 0.14306)")

print("="*70)
print("6. n_dis(z) AT RECOMBINATION AND BBN (both documents' coefficients)")
Om, Or, Ode = 0.31347, 0.00008, 0.68645
def Hz(z): return np.sqrt(Om*(1+z)**3 + Or*(1+z)**4 + Ode)
Hlow, Hhigh = Hz(20.0), Hz(5.0e4)
for z in [1090.0, 4.0e8, 0.0]:
    TA, Tl, Th = 3*Hz(z), 3*Hlow, 3*Hhigh
    f = np.exp(-Tl/TA)*(Th**2/(TA**2+Th**2))
    print(f"  z={z:g}: screen factor={f:.8f}  n_dis(coef 0.00614454, handbook)={1+0.00614454*f:.8f}   n_dis(coef 0.004634, abstract)={1+0.004634*f:.8f}")
print("  handbook claims n_dis(1090)=1.00613000, n_dis(BBN)=1.0000000000000000")
print("  abstract claims n_dis(1090)=1.004623 (Delta n0=0.004634)")

print("="*70)
print("7. PSR B1913+16 DRAG CORRECTION (his formula, real orbit)")
G = 6.674e-11; Msun = 1.98847e30
Mtot = 2.828*Msun; Pb = 7.751938773*3600; ecc = 0.617134
a = (G*Mtot*Pb**2/(4*np.pi**2))**(1/3)
gscreen = 1.20e-4
def corr(gN, v): return (gscreen/gN)**2.5*(v/c)**-2
vrel_a = np.sqrt(G*Mtot/a); gN_a = G*Mtot/a**2
print(f"  a={a:.3e} m, v_rel(a)={vrel_a/1e3:.0f} km/s, g_N(a)={gN_a:.1f} m/s^2 -> corr={corr(gN_a,vrel_a):.2e} (he prints 7.59e-10)")
rp, ra = a*(1-ecc), a*(1+ecc)
vp = np.sqrt(G*Mtot*(2/rp-1/a)); va = np.sqrt(G*Mtot*(2/ra-1/a))
print(f"  periastron: g={G*Mtot/rp**2:.0f}, v={vp/1e3:.0f} km/s -> {corr(G*Mtot/rp**2,vp):.2e}")
print(f"  apastron : g={G*Mtot/ra**2:.0f}, v={va/1e3:.0f} km/s -> {corr(G*Mtot/ra**2,va):.2e}")
# time-weighted orbit average (Kepler)
ths = np.linspace(0, 2*np.pi, 200001)
r = a*(1-ecc**2)/(1+ecc*np.cos(ths))
vv = np.sqrt(G*Mtot*(2/r-1/a)); gg = G*Mtot/r**2
dtda = (r**2/np.sqrt(1-ecc**2))  # proportional to dt/dnu
w = dtda/np.trapz(dtda, ths)
avg = np.trapz(w*corr(gg, vv), ths)
print(f"  orbit-averaged correction = {avg:.2e}  (timing bound 1.6e-3)")

print("="*70)
print("8. SMBH INSPIRAL CHAIN (re-verify)")
Mbb = 2e8*Msun; r0 = 3.085677581e16
gN1 = G*Mbb/r0**2; v1 = np.sqrt(G*Mbb/r0)
B0 = (gscreen/gN1)**2.5*(v1/c)**-2
print(f"  g_N(1pc)={gN1:.3e} (his 2.79e-5), B0={B0:.3e} (his 4.02e6), t=2.91e14/B0={2.91e14/B0/1e6:.1f} Myr (his 72.4)")
rscreen = np.sqrt(G*Mbb/gscreen)/3.085677581e16
print(f"  r_screen = {rscreen:.3f} pc (his 0.482)")
r001 = 0.01*3.085677581e16; gN001 = G*Mbb/r001**2; v001 = np.sqrt(G*Mbb/r001)
print(f"  at 0.01 pc: g_N={gN001:.3f} (his 0.279), factor={corr(gN001,v001):.2e} (his 4.02e-6)")

print("="*70)
print("9. COMA GAUSSIAN + CLUSTER FACTORS")
print(f"  exp(-(1500/769)^2) = {np.exp(-(1500/769)**2):.4f} (vorticity suppression at the 11.07x point)")
print(f"  (1500/15)^0.86 = {(1500/15)**0.86:.1f};  (250/15)^0.86 = {(250/15)**0.86:.2f}")
print(f"  exp(-(150/769)^2) = {np.exp(-(150/769)**2):.4f} (Bullet core point, r_core=769 kpc assumed)")

print("="*70)
print("10. AETHER PERTURBATION SCALES")
Mdis_Mpcinv = Mdis*1.5637e38
for k in [0.02, 0.2, 1.0]:
    print(f"  c_s,A^2 at k={k} h/Mpc (a=1, c_ratio=0.25): {0.25*(k/Mdis_Mpcinv)**2:.2e}  (handbook text claims ~1e-58)")
H0inv_GeV = H0_GeV
kJ = np.sqrt(Mdis*3.4*H0inv_GeV)*1.5637e38
print(f"  k_J,reg = sqrt(a M_dis H) at z=2.33: {kJ:.2e} Mpc^-1 (handbook claims ~1e29 h/Mpc)")
print(f"  M_dis in Mpc^-1 = {Mdis_Mpcinv:.3e}; code uses 1.8226e3*1.5637e38 = {1.8226e3*1.5637e38:.3e}")

print("="*70)
print("11. INFLATION r (alpha-attractor)")
for N in [55, 60]:
    print(f"  N={N}: r = 12*(5/3)/N^2 = {12*(5/3)/N**2:.5f} (claimed range 0.00556-0.00661); n_s=1-2/N={1-2/N:.4f}")

print("="*70)
print("12. VAINSHTEIN (abstract Eq.1) NUMBERS")
TV = 1.0e-28
rV = (G*Msun/TV)**(1/3)/3.085677581e16
print(f"  r_V(1 Msun) = {rV:.3f} pc (claimed 0.36)")
r_wb = 20000*1.495978707e11
T_wb = G*Msun/r_wb**3
print(f"  binary self-tide at 20000 AU: T={T_wb:.2e} s^-2, T/T_V={T_wb/TV:.1f}, unscreened fraction={(1+T_wb/TV)**-1:.3f} -> boost +6.18% x that = {6.18*(1+T_wb/TV)**-1:.3f}% (abstract claims +0.06%)")
T_gal = G*1e11*Msun/(10*3.085677581e19)**3
print(f"  galaxy tide (1e11 Msun, 10 kpc): T={T_gal:.2e}, T/T_V={T_gal/TV:.1e} -> unscreened {(1+T_gal/TV)**-1:.4f} (abstract: >99.5% unscreened)")

print("="*70)
print("13. Q(a) EXCHANGE CONSISTENCY (abstract Eq.2)")
eps_ex, ac = 0.08, 1/1.48
def rhoA(a): return a**-3*np.exp(-eps_ex*(1-np.exp(-(a/ac)**3)))
for a in [0.3, 0.676, 1.0]:
    h=1e-6
    dlnr_dlna = (np.log(rhoA(a+h))-np.log(rhoA(a-h)))/(np.log(a+h)-np.log(a-h))
    lhs = dlnr_dlna + 3  # (rho_dot + 3H rho)/(H rho)
    Q_over_Hrho = -3*eps_ex*(a/ac)**3*np.exp(-(a/ac)**3)
    print(f"  a={a}: (rho_dot+3H rho)/(H rho) from rho_A(a) = {lhs:+.5f}; printed Q/(H rho_A) = {Q_over_Hrho:+.5f}")
print(f"  a_c=1/1.48={ac:.4f} -> z_c={1/ac-1:.2f} (claimed 0.48)")
w0, wa = -0.9083, -0.1553
print(f"  DESI DR2+CMB (w0,wa)=(-0.42+-0.21,-1.75+-0.58): his point is {(w0+0.42)/0.21:.2f} sigma in w0, {(wa+1.75)/0.58:.2f} sigma in wa (1-D)")

print("="*70)
print("14. CASSINI 1 AU SCREENING ARITHMETIC (handbook Eq.1)")
g_earth_orbit = G*Msun/(1.495978707e11)**2
boost = (np.sqrt(0.25 + 1.1604e-10/g_earth_orbit)-0.5)/(1+g_earth_orbit/gscreen)
print(f"  g_N(solar,1AU)={g_earth_orbit:.3e}; Delta g/g_N = {boost:.3e} (claimed 3.88e-10)")

print("="*70)
print("15. ABSTRACT AMPLITUDE SUM RULE (spot check, fixed-angle s>>M^2)")
a2 = 0.5; v_over_M = 2.0
gr2 = (1-a2)/v_over_M**2
print(f"  sum rule a_s^2 + g_r^2 (v/M)^2 = 1 with a_s^2=0.5, v=2M -> g_rho^2 = {gr2:.3f}")
print(f"  sigma_VBF=0.041 fb at 3000 fb^-1 HL-LHC -> expected events = {0.041*3000:.2f}")
