# Standalone v2 recomputations for the "Neon A.I." paper (UDO-EFT v21.9 abstract).
# Every number computed from the paper's own stated constants; literature values
# (Planck/DESI/PDG/Super-K/ATLAS-CMS via the NASA-CERN benchmark) used only as
# comparison targets and labelled as such.
import numpy as np

c = 2.99792458e8            # m/s
hbar_GeVs = 6.582119569e-25 # GeV s
pc = 3.085677581e16         # m
Mpl = 2.435e18              # GeV (paper input 01)
M0  = 7.878e13              # GeV (paper input 02)
S   = 34.82846              # S_inst/2 (paper input 03)
gPS = 0.53785
mZ  = 91.1876               # GeV (PDG)

print("=== A. Derived scales D1-D7 ===")
Mdis = Mpl*np.exp(-S)
print(f"D1 M_dis = Mpl*exp(-34.82846) = {Mdis:.2f} GeV = {Mdis/1e3:.4f} TeV (paper 1.8226 TeV)")

E = Mdis**4/Mpl**3
a0 = (1/3)*(c/hbar_GeVs)*E
print(f"D2 a0 = (1/3)(c/hbar)(Mdis^4/Mpl^3) = {a0:.5e} m/s^2 (paper 1.1604e-10)")
print(f"   SPARC g_dagger = 1.20e-10 +-0.02 stat +-0.24 sys -> a0 is {(1.20e-10-a0)/0.24e-10:.2f} sigma_sys below central")

base = (4*np.pi/np.sqrt(3))*(Mdis**8/Mpl**4)
print(f"D3 rho_DE closed form with C_1loop=1: {base:.5e} GeV^4 ; paper prints 2.5239e-47")
print(f"   required C_1loop = {2.5239e-47/base:.5f}  (value never printed in the paper)")
for H0v, OmL, lab in [(67.36,0.6847,'Planck 2018'),(67.40,0.6847,'paper H0 + Planck OmL')]:
    H0_GeV = H0v*1e3/3.085677581e22*hbar_GeVs
    rho_c = 3*H0_GeV**2*Mpl**2
    print(f"   observed rho_DE ({lab}): rho_c={rho_c:.4e}, OmL*rho_c={OmL*rho_c:.4e} GeV^4")

print(f"D6 v_dis = 2*M_dis = {2*Mdis/1e3:.4f} TeV (paper 3.6452 TeV)")
print(f"Eq3 Gamma_dis = M_dis/(16 pi) = {Mdis/(16*np.pi):.2f} GeV (paper 36.26 GeV)")

print()
print("=== B. Determinant / clock algebra (symbolic check by evaluation) ===")
rng = np.random.default_rng(1)
for trial in range(3):
    psidot = rng.uniform(0, 0.5)*Mdis**2     # psidot^2 < Mdis^4/2 keeps prefactor real
    X = -psidot**2
    Om = (1-2*X/Mdis**4)**(-0.25)
    det_bracket = -(1+2*psidot**2/Mdis**4)  # Sylvester, det g = -1
    det_tilde = Om**4*det_bracket
    g00_tilde = Om*(-1-2*psidot**2/Mdis**4)
    print(f"  psidot^2/Mdis^4={psidot**2/Mdis**4:.3f}: det(g_tilde)={det_tilde:.6f} (claim -1); "
          f"g00_tilde={g00_tilde:.4f} vs -(1+2psidot^2/Mdis^4)^(3/4)={-(1+2*psidot**2/Mdis**4)**0.75:.4f}")

print()
print("=== C. Screening: r_V, solar system, wide binaries ===")
GMsun = 1.32712440018e20; TV = 1e-28
rV = (GMsun/TV)**(1/3)
print(f"r_V(1 Msun) = {rV/pc:.3f} pc (paper 0.36 pc)")
rAU = 1.495978707e11; TAU = GMsun/rAU**3; gN_AU = GMsun/rAU**2
print(f"1 AU: T = {TAU:.3e} s^-2, T/T_V = {TAU/TV:.3e}, screen factor = {1/(1+TAU/TV):.3e}")
for aEFE in [1.2e-10, 1.96e-10]:
    x = aEFE/gN_AU; dg = (np.sqrt(0.25+x)-0.5)/(1+TAU/TV)
    print(f"   a_EFE={aEFE:.2e} (Galactic field at Sun): Delta g/g_N = {dg:.2e} (paper ~5e-23)")
print("Wide binaries (M=1 Msun), implicit solve g_tot = g_N[1 + S*(sqrt(1/4 + a_EFE/g_tot)-1/2)], a_EFE=1.2e-10:")
for rpc in [0.01, 0.02, 0.05, 0.077, 0.1, 0.2, 0.36]:
    r = rpc*pc; T = GMsun/r**3; Scr = 1/(1+T/TV); gN = GMsun/r**2
    g = gN
    for _ in range(200):
        g = gN*(1 + Scr*(np.sqrt(0.25+1.2e-10/g)-0.5))
    print(f"   s={rpc:5.3f} pc: T/T_V={T/TV:9.3g}, screened fraction={100*(1-Scr):6.2f}%, boost={100*(g/gN-1):+8.3f}%")
print(f"   99%-screened separation: s = r_V/99^(1/3) = {rV/99**(1/3)/pc:.3f} pc (wider systems are LESS than 99% screened)")
# galaxy/cluster unscreened check
for name, M_Msun, r_kpc in [("MW @ solar circle", 1e11, 8), ("cluster core", 1e14, 250)]:
    GM = GMsun*M_Msun; r = r_kpc*1e3*pc; T = GM/r**3
    print(f"   {name}: T={T:.2e} s^-2, T/T_V={T/TV:.2e} -> unscreened fraction {100/(1+T/TV):.2f}% (paper: >99.5% unscreened)")

print()
print("=== D. Equation 2: exchange solution, w_A(a), void lapse, refraction ===")
eps, ac = 0.08, 1/1.48
def rhoA(a): return a**-3*np.exp(-eps*(1-np.exp(-(a/ac)**3)))
for a in [0.01, 0.3, 0.676, 1.0]:
    u = (a/ac)**3
    ana = -3 - 3*eps*u*np.exp(-u)
    num = (np.log(rhoA(a*1.0001))-np.log(rhoA(a*0.9999)))/(np.log(a*1.0001)-np.log(a*0.9999))
    print(f"   a={a}: dlnrho_A/dlna analytic={ana:.5f} numeric={num:.5f}")
print(f"   max total transfer = 1-exp(-0.08) = {100*(1-np.exp(-eps)):.2f}% of rho_A")
print("   effective w_A(a) = eps*u*exp(-u), u=(a/a_c)^3 (from the paper's own rho_A):")
for a in [0.3, 0.5, 0.676, 1.0]:
    u = (a/ac)**3; print(f"     a={a}: w_A = {eps*u*np.exp(-u):+.4f}   (never negative; max eps/e = {eps/np.e:.4f} at a=a_c)")
gam = (1-0.4087*0.35)**-0.5
print(f"gamma_dis(0, delta_v=-0.35) = {gam:.5f}; 67.40*gamma = {67.40*gam:.2f} (paper local H0 72.81)")
print(f"   SH0ES 73.04+-1.04: paper value is {(73.04-72.81)/1.04:.2f} sigma below. CCHP TRGB 70.39 (benchmark).")
print(f"n_dis: 1+Delta n0 = {1+0.004634:.6f} but paper prints n_dis(1090)=1.004623 -> suppression factors must supply "
      f"{0.004623/0.004634:.5f} (Theta functions never specified)")

print()
print("=== E. DESI CPL crossing redshifts (benchmark sec.1.7 central values) ===")
for lab,(w0,wa) in [("DESI+CMB",(-0.42,-1.75)),("DESI+CMB+Pantheon+",(-0.838,-0.62)),
                    ("DESI+CMB+Union3",(-0.667,-1.09)),("DESI+CMB+DES-Y5",(-0.752,-0.86))]:
    f = (-1-w0)/wa; z = f/(1-f)
    print(f"   {lab}: (w0,wa)=({w0},{wa}) -> CPL crossing z = {z:.2f} (paper claims its own crossing at 0.48; paper prints no w(z))")

print()
print("=== F. MHD: Bullet Cluster and dwarfs ===")
kB = 1.380649e-16; mp = 1.6726e-24
n_e, Tgas = 1e-3, 1e8
rho = n_e*mp*1.17  # approx total mass density per electron density
for B_uG in [1,2,3]:
    B = B_uG*1e-6
    pB = B**2/(8*np.pi); pgas = 2*n_e*kB*Tgas
    vA = B/np.sqrt(4*np.pi*rho); cs = np.sqrt(5/3*kB*Tgas/(0.6*mp))
    print(f"   B={B_uG} uG: p_B/p_gas={pB/pgas:.4f} (beta={pgas/pB:.0f}), v_A={vA/1e5:.0f} km/s, c_s={cs/1e5:.0f} km/s")
B=1e-6; vA=B/np.sqrt(4*np.pi*rho); cs=np.sqrt(5/3*kB*Tgas/(0.6*mp))
vms = np.sqrt(cs**2+vA**2)
print(f"   magnetosonic speed = {vms/1e5:.0f} km/s; paper M_ms=2.54-2.94 -> v_rel = {2.54*vms/1e5:.0f}-{2.94*vms/1e5:.0f} km/s")
print(f"   published (benchmark sec.1.6): shock Mach 3.0+-0.4, v ~ 4700 km/s (Markevitch+06)")
pram = rho*(4.7e8)**2; print(f"   p_B/p_ram at B=1uG, v=4700 km/s: {(1e-12/(8*np.pi))/pram:.2e}")
print("   Dwarf magnetic support term |grad(B^2/8pi)|/rho, as fraction of a0:")
for B_uG, n_cm3, L_kpc in [(1,0.01,1),(1,0.06,3),(2,0.03,2),(5,0.06,1),(5,0.01,3),(5,0.01,1)]:
    B = B_uG*1e-6; rho_d = n_cm3*mp; L = L_kpc*3.086e21
    aB = ((B**2/(8*np.pi))/L)/rho_d*0.01  # cm/s^2 -> m/s^2
    print(f"     B={B_uG} uG, n={n_cm3} cm^-3, L={L_kpc} kpc: a_B = {aB:.2e} m/s^2 = {100*aB/1.1604e-10:5.1f}% of a0")

print()
print("=== G. PSR B1913+16 drag factor, incl. eccentric-orbit average ===")
G = 6.674e-11; Mtot = 2.83*1.98892e30; Pb = 0.323*86400; ecc = 0.617
a_orb = (G*Mtot*Pb**2/(4*np.pi**2))**(1/3)
gN = G*Mtot/a_orb**2; vorb = np.sqrt(G*Mtot/a_orb)
f_sa = (1.2e-4/gN)**2.5*(vorb/c)**-2
print(f"   a = {a_orb:.3e} m, g_N(a) = {gN:.1f} m/s^2, v_rel(a) = {vorb/1e3:.0f} km/s")
print(f"   factor at semi-major axis = {f_sa:.3e} (paper: 7.59e-10)")
th = np.linspace(0, 2*np.pi, 200001)
r_th = a_orb*(1-ecc**2)/(1+ecc*np.cos(th))
g_th = G*Mtot/r_th**2
v_th = np.sqrt(G*Mtot*(2/r_th-1/a_orb))
f_th = (1.2e-4/g_th)**2.5*(v_th/c)**-2
w_th = r_th**2  # dt proportional to r^2 dtheta (Kepler II)
avg = np.trapz(f_th*w_th, th)/np.trapz(w_th, th)
print(f"   time-averaged factor over e=0.617 orbit = {avg:.3e} (benchmark quotes 1.16e-8); timing bound 1.6e-3")

print()
print("=== H. Equation 3: amplitude growth scan and event counts ===")
v_dis, M_d = 2*Mdis, Mdis
a2 = 0.5; g2 = (1-a2)/(v_dis/M_d)**2
print(f"   a_sigma^2=0.5 -> g_rho^2 = {g2:.4f}")
Gam = M_d/(16*np.pi)
def Mamp(s, theta):
    t = -s/2*(1-np.cos(theta)); u = -s/2*(1+np.cos(theta))
    return (s/v_dis**2 - a2/v_dis**2 * s**2/(s-M_d**2+1j*M_d*Gam)
            - g2/(3*M_d**2)*(t*(s-u)/(t-M_d**2) + u*(s-t)/(u-M_d**2)))
for sqrts_TeV in [2, 5, 10, 20]:
    s = (sqrts_TeV*1e3)**2
    print(f"   sqrt(s)={sqrts_TeV} TeV, theta=90deg: M = {Mamp(s, np.pi/2):.4f} (O(s) growth must cancel -> ~constant)")
sig = 0.041  # fb, paper's sigma_VBF
for lab, L in [("Run 2, 139 fb^-1",139),("HL-LHC, 3 ab^-1",3000),("FCC-hh, 20 ab^-1",20000),("FCC-hh, 30 ab^-1",30000)]:
    print(f"   {lab}: produced events = {sig*L:.0f} total; WW {0.5*sig*L:.0f} / ZZ {0.25*sig*L:.0f} / hh {0.25*sig*L:.0f} (before BR/acceptance)")
print(f"   HL-LHC ZZ->4l (BR~0.0045): {0.25*sig*3000*0.0045:.2f} events in the full HL-LHC programme")
print(f"   HL-LHC WW->lnulnu (BR~0.047): {0.5*sig*3000*0.047:.1f} events before acceptance/efficiency")
print("   Benchmark sec.4: Run-2 VBF limits on sigma x BR at 1.8 TeV ~ 3.5-4.4 fb; HL-LHC reach ~0.2-0.9 fb;")
print(f"   paper per-channel sigma x BR <= {0.5*sig:.4f} fb -> factor {0.2/(0.5*sig):.0f}-{0.9/(0.5*sig):.0f} below projected reach")

print()
print("=== I. Equation 4: implied RGE coefficients; seesaw; proton decay; eta_B ===")
aPSinv = 4*np.pi/gPS**2
lnUV = np.log(M0/Mdis); lnSM = np.log(Mdis/mZ)
print(f"   alpha_PS^-1 = 4pi/g_PS^2 = {aPSinv:.3f}; ln(M0/M_dis) = {lnUV:.3f}; ln(M_dis/m_Z) = {lnSM:.3f}")
bSM = np.array([41/10, -19/6, -7.0])   # SM 1-loop, in the paper's sign convention
targets = np.array([59.01, 29.57, 8.47])
sm_term = bSM/(2*np.pi)*lnSM
need = targets - aPSinv - sm_term
bUV_implied = need*(2*np.pi)/lnUV
print(f"   SM-stage terms (b^SM/2pi)ln(Mdis/mZ) = {np.round(sm_term,3)}")
print(f"   required UV-stage + threshold total = {np.round(need,3)}")
print(f"   implied b^UV if Delta^th=0: {np.round(bUV_implied,3)}  (paper prints neither b^UV, b^SM, nor Delta^th)")
print(f"   PDG-derived targets (benchmark sec.2.5): (59.02, 29.58, 8.47); paper prints (59.01, 29.57, 8.47)")
y_nu = np.sqrt(2*M0*0.05e-9)/246.22
print(f"   seesaw: m3=0.0500 eV requires y_nu = {y_nu:.4f} (never stated); sqrt(Delta m^2_atm)= sqrt(2.5e-3) = {np.sqrt(2.5e-3):.4f} eV")
m2 = np.sqrt(7.42e-5)
print(f"   minimal NH sum with m1=0: Sigma m_nu = {0+m2+0.05:.4f} eV; DESI bounds: <0.0642 (LCDM) / <0.163 (w0wa) eV (benchmark)")
tau_GeV = M0**4/((gPS**2/(4*np.pi))**2 * 0.938**5)   # dim-6 estimate, order of magnitude
tau_yr = tau_GeV*hbar_GeVs/3.15576e7
print(f"   proton decay at M0 (dim-6, OOM): tau_p ~ {tau_yr:.1e} yr vs Super-K > 2.4e34 yr -> short by {2.4e34/tau_yr:.0e}")
epsDI = (3/(16*np.pi))*M0*0.05e-9/246.22**2
print(f"   Davidson-Ibarra eps_CP^max at M1=M0: {epsDI:.2e}; eta_B=6.12e-10 then needs washout kappa ~ {6.12e-10/(1e-2*epsDI):.1e} (nowhere computed)")

print()
print("=== J. Birefringence requirement ===")
beta_rad = np.deg2rad(0.30)
print(f"   isotropic rotation beta=0.30 deg needs g_(psi gamma) * Delta psi = 2*beta = {2*beta_rad:.4f} (dimensionless);")
print("   the paper prints no parity-odd operator, no coupling value, and no Delta psi.")
print("   Data (benchmark/v1 sources): ACT DR6 beta=0.215+-0.074 deg; Planck PR4 0.342 +0.094/-0.091; joint 0.277+-0.057 — a hint, calibration-degenerate.")

print()
print("=== K. Benchmark-tagged headline consistencies ===")
print(f"   omega_A,stiff=0.11944 vs Planck Omega_c h^2=0.1200+-0.0012: {(0.1200-0.11944)/0.0012:.2f} sigma")
print(f"   m_H: paper 125.18 vs PDG 125.20+-0.11 -> {(125.20-125.18)/0.11:.2f} sigma; paper cites 'PDG 2026: 125.13' — PDG 2024 published value is 125.20+-0.11 (benchmark sec.2.1)")
print(f"   mu_H: paper 0.999997 vs ATLAS 1.05+-0.06 / CMS 1.002+-0.057 / PDG comb 1.03+-0.04 (benchmark sec.2.1): consistent, uncomputed")
print(f"   kappa_lambda interval (ATLAS+CMS HH): -0.71 < k_l < 6.1; paper's lambda_Hsigma=0.67951 is not related to kappa_lambda by any printed equation")
