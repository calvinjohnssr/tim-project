#!/usr/bin/env python3
"""v3 re-research: FRESH recomputation of every load-bearing number in the
UDO-EFT v21.9 'Neon A.I.' abstract, from the abstract's own printed constants.
Written from zero for the Rule-20 re-research (Dec 16, 2026). No code or
verdict inherited from recompute.py / recompute2.py / recompute-v2.py /
recompute-neon.py / recompute-v213.py."""
import numpy as np
from scipy.integrate import quad, solve_ivp

# ---------- constants (SI unless noted) ----------
c   = 2.99792458e8          # m/s
G   = 6.674e-11             # SI
hbar= 1.054571817e-34       # J s
Msun= 1.989e30              # kg
pc  = 3.085677581e16        # m
AU  = 1.495978707e11        # m
yr  = 365.25*86400          # s
mp_kg = 1.67262192e-27      # kg
kB  = 1.380649e-23          # J/K
GeV_in_J = 1.602176634e-10

# ---------- the paper's own printed constants ----------
M_Pl   = 2.435e18           # GeV (Input 01)
M0     = 7.878e13           # GeV (Input 02)
g_PS   = 0.53785
Shalf  = 34.82846           # S_inst/2 (Input 03)
beta3  = 11/200
lam_Hs = 0.67951
eps_ex, ac = 0.08, 1/1.48
alpha_v, zt, dv = 0.4087, 0.085, -0.35
Dn0    = 0.004634
TV     = 1.0e-28            # s^-2
g_screen = 1.20e-4          # m/s^2
aEFE   = 1.2e-10            # m/s^2 (standard Galactic external field)
mZ     = 91.1876            # GeV
vEW    = 246.22             # GeV

def show(label, val, note=""):
    print(f"{label:58s} {val}  {note}")

print("="*100); print("1. CASCADE (abstract sec.3 A/B/D)"); print("="*100)
Mdis = M_Pl*np.exp(-Shalf)
show("M_dis = M_Pl*exp(-34.82846) [GeV]", f"{Mdis:.4f}", "paper: 1822.6 GeV = 1.8226 TeV")
show("v_dis = 2*M_dis [TeV]", f"{2*Mdis/1e3:.4f}", "paper: 3.6452")
show("Gamma_dis = M_dis/(16 pi) [GeV]", f"{Mdis/(16*np.pi):.4f}", "paper: 36.26")
# a0 = (1/3)(c/hbar)(Mdis^4/Mpl^3) in SI: energies in GeV -> use natural-unit accel = E^2/(Mpl) style:
# a0 [m/s^2] = (1/3) * Mdis^4/Mpl^3 [GeV] * (GeV in J) / (hbar) ... do it dimensionally:
# accel = energy/(mass*length); in natural units a0_nat = Mdis^4/Mpl^3 [GeV]; convert: a = E_nat * c / hbar * (1/GeV->) :
a0_nat = Mdis**4/M_Pl**3                       # GeV
a0 = (1/3)*a0_nat*GeV_in_J/(hbar) / (1.0)      # J/(J s) = 1/s * ... -> multiply by c? check via known route below
# cleaner: acceleration = (energy^2)/(hbar c * mass) ... use: a [m/s^2] = a0_nat[GeV] * (c^2) / (hbar c / GeV-length):
# 1 GeV of 'natural acceleration' = c^2 / (hbar c / E) ... simplest: a = E_nat * c / hbar has units 1/s^2 * m? Let's do:
# In natural units acceleration has dimension of energy. a_SI = a_nat * c^2 / (hbar c in GeV*m) * GeV... 
hbarc_GeVm = 1.973269804e-16  # GeV m
a0_si = (1/3)*a0_nat * c**2 / hbarc_GeVm * 1.0  # (GeV)*(m^2/s^2)/(GeV m) = m/s^2
show("a0 = (1/3)(c/hbar)(Mdis^4/Mpl^3) [m/s^2]", f"{a0_si:.5e}", "paper: 1.1604e-10")
gdag, gdag_sys = 1.20e-10, 0.24e-10
show("a0 vs SPARC g_dag: (gdag-a0)/sys [sigma_sys]", f"{(gdag-a0_si)/gdag_sys:.3f}", "standalonev2 said 0.17")
# rho_DE closed form
rhoDE_C1 = (4*np.pi/np.sqrt(3))*Mdis**8/M_Pl**4
show("rho_DE(C_1loop=1) [GeV^4]", f"{rhoDE_C1:.5e}", "standalone v1/v2: 2.5129e-47")
show("C_1loop required for printed 2.5239e-47", f"{2.5239e-47/rhoDE_C1:.5f}", "standalone: 1.00436 ; v213/series (handbook print): 1.00438")
rho_c = 3.6724e-47; OmL = 0.6847
show("Planck rho_DE = OmL*rho_c [GeV^4]", f"{OmL*rho_c:.5e}")
show("|C=1 value - Planck| / Planck", f"{abs(rhoDE_C1-OmL*rho_c)/(OmL*rho_c)*100:.3f} %")
show("|printed - Planck| / Planck", f"{abs(2.5239e-47-OmL*rho_c)/(OmL*rho_c)*100:.3f} %")

print("="*100); print("2. CONDENSATE DENSITY vs PLANCK CDM"); print("="*100)
show("(0.1200-0.11944)/0.0012 [sigma]", f"{(0.1200-0.11944)/0.0012:.2f}", "standalonev2: 0.47")

print("="*100); print("3. EXCHANGE SYSTEM (Eq.2): ODE check, deviations, w_A(a)"); print("="*100)
def rhoA_print(a): return a**-3*np.exp(-eps_ex*(1-np.exp(-(a/ac)**3)))
# integrate d rho/d lna = -3 rho + Q/H with Q = -3H rho eps (a/ac)^3 exp(-(a/ac)^3) -> d rho/dlna = -3 rho -3 rho eps u e^-u... careful sign: Qdot eq: rhodot + 3H rho = +Q, Q<0 => d rho/dlna = -3 rho + Q/H = -3 rho (1 + eps u e^{-u})
def f(lna, y):
    a = np.exp(lna); u = (a/ac)**3
    return [-3*y[0]*(1+eps_ex*u*np.exp(-u))]
sol = solve_ivp(f, [np.log(1e-3), 0.0], [rhoA_print(1e-3)], dense_output=True, rtol=1e-10, atol=1e-12)
for a in [0.3, ac, 1.0]:
    num = sol.sol(np.log(a))[0]; ana = rhoA_print(a)
    show(f"rho_A({a:.4f}): ODE {num:.6f} vs printed-form {ana:.6f}", f"rel.diff {abs(num-ana)/ana:.2e}")
    show(f"   deviation from a^-3 at a={a:.3f}", f"{(ana/a**-3-1)*100:+.2f} %")
for a in [0.3, ac, 1.0]:
    u = (a/ac)**3; wA = eps_ex*u*np.exp(-u)
    show(f"w_A(a={a:.3f}) = eps*u*e^-u", f"{wA:+.4f}", "standalonev2: +0.006 / +0.029 / +0.010")
show("max transfer fraction 1-exp(-0.08)", f"{1-np.exp(-0.08):.4f}", "7.7%")
show("z_c = 1/a_c - 1", f"{1/ac-1:.2f}", "paper: 0.48")

print("="*100); print("4. VOID LAPSE / LOCAL H0"); print("="*100)
gam = (1-alpha_v*abs(dv))**(-0.5)
show("gamma_dis(0) = [1-0.4087*0.35]^-1/2", f"{gam:.5f}", "reports: 1.08024/1.08025")
show("67.40 * gamma", f"{67.40*gam:.2f}", "paper: 72.81")
show("alpha_v*|dv|", f"{alpha_v*abs(dv):.5f}", "handbook gamma amplitude: 0.14306")
show("(73.04-72.81)/1.04 [sigma vs SH0ES]", f"{(73.04-67.40*gam)/1.04:.2f}", "standalonev2: 0.2")

print("="*100); print("5. TIDAL SCREEN: r_V and unscreened fractions"); print("="*100)
rV = (G*Msun/TV)**(1/3)
show("r_V(1 Msun) [pc]", f"{rV/pc:.4f}", "paper: ~0.36")
def unscreened(M_msun, r_m):
    T = G*M_msun*Msun/r_m**3
    return 1/(1+T/TV), T/TV
for name, M, r in [("binary self-tide 20,000 AU", 1.0, 20000*AU),
                   ("galaxy 1e11 Msun @ 10 kpc", 1e11, 10e3*pc),
                   ("solar circle 1e11 Msun @ 8 kpc", 1e11, 8e3*pc),
                   ("cluster 1e15 Msun @ 1 Mpc", 1e15, 1e6*pc)]:
    u, ratio = unscreened(M, r)
    show(f"unscreened {name}", f"{u*100:.2f} %", f"T/TV={ratio:.3e}")
show("0.0198 * 6.18% (series-context composition)", f"{0.0198*6.18:.3f} %", "series: +0.122% vs claimed +0.06%")
show("implied unscreened boost for +0.06%: 0.06/0.0198", f"{0.06/0.0198:.2f} %", "series: +3.03%")

print("="*100); print("6. WIDE BINARIES: self-consistent solution of abstract Eq.1 (V_cluster=0)"); print("="*100)
def boost(s_pc, M=1.0):
    r = s_pc*pc; gN = G*M*Msun/r**2; T = G*M*Msun/r**3
    scr = 1/(1+T/TV)
    g = gN  # fixed-point iterate on g_tot inside the bracket
    for _ in range(200):
        g_new = gN*(1 + (np.sqrt(0.25 + aEFE/g) - 0.5)*scr)
        if abs(g_new-g) < 1e-16*gN: g = g_new; break
        g = g_new
    return (g/gN - 1)*100, scr, T/TV
for s in [0.01, 0.02, 0.03, 0.05, 0.077, 0.10, 0.20, 0.356]:
    b, scr, ratio = boost(s)
    show(f"s={s:6.3f} pc: boost", f"{b:+.3f} %", f"screened {(1-scr)*100:.2f}%, T/TV={ratio:.3g}")
show("v1 table: +0.3%@0.05, +5%@0.1 ; v2 table: +0.29%@0.05, +1.8%@0.077, +5.2%@0.1, +62%@0.2, +259%@rV", "")

print("="*100); print("7. SOLAR SYSTEM Delta g/g_N at 1 AU"); print("="*100)
gN_1AU = G*Msun/AU**2
T_earth = G*Msun/AU**3
scr_abs = 1/(1+T_earth/TV)
bracket = np.sqrt(0.25 + aEFE/gN_1AU) - 0.5
show("abstract Eq.1: bracket*(1+T/TV)^-1", f"{bracket*scr_abs:.3e}", "abstract: ~5e-23 ; standalone: 5.1e-23")
for ae in [1.2e-10, 2.0e-10]:
    show(f"  with a_EFE={ae:.1e}", f"{(np.sqrt(0.25+ae/gN_1AU)-0.5)*scr_abs:.3e}", "standalonev2 range 5.1-8.3e-23")
# handbook variant: screen (1+g_tot/g_screen)^-1 on the same bracket (approx, g_tot~g_N)
scr_hb = 1/(1+gN_1AU/g_screen)
show("handbook-style screen on bracket", f"{bracket*scr_hb:.3e}", "handbook prints 3.88e-10")

print("="*100); print("8. PSR B1913+16 DRAG FACTOR (paper's Eq.1 drag formula)"); print("="*100)
Pb = 7.75194*3600; Mtot = 2.828*Msun; ecc = 0.617
a_orb = (G*Mtot*(Pb/2/np.pi)**2)**(1/3)
gN_a = G*Mtot/a_orb**2; v_a = np.sqrt(G*Mtot/a_orb)
def drag(gN, v): return (g_screen/gN)**2.5 * (v/c)**-2
show("semi-major axis a [m]", f"{a_orb:.4e}", "reports: 1.95e9")
show("g_N(a) [m/s^2], v_rel(a) [km/s]", f"{gN_a:.1f}, {v_a/1e3:.0f}", "reports: 98.8, 439")
show("drag factor at a", f"{drag(gN_a, v_a):.3e}", "paper: 7.59e-10")
for nm, r in [("periastron", a_orb*(1-ecc)), ("apastron", a_orb*(1+ecc))]:
    v = np.sqrt(G*Mtot*(2/r - 1/a_orb)); gN = G*Mtot/r**2
    show(f"drag at {nm}", f"{drag(gN, v):.3e}", "v213: 1.5e-12 / 3.5e-8")
# time average over eccentric orbit: dt proportional to r^2 d(nu) / sqrt(1-e^2)... use eccentric anomaly: dt = (1-e cosE) dE / n
n_ang = 2*np.pi/Pb
def integrand(E):
    r = a_orb*(1-ecc*np.cos(E))
    v = np.sqrt(G*Mtot*(2/r - 1/a_orb)); gN = G*Mtot/r**2
    return drag(gN, v)*(1-ecc*np.cos(E))
avg = quad(integrand, 0, 2*np.pi)[0]/(2*np.pi)
show("eccentric-orbit time average", f"{avg:.3e}", "standalonev2: 1.15e-8 ; v213/benchmark: 1.16e-8")
show("average / semi-major value", f"{avg/drag(gN_a, v_a):.1f}", "v213: ~15x")

print("="*100); print("9. SMBH CHAIN (2e8 Msun equal binary)"); print("="*100)
Mbb = 2e8*Msun; m1 = m2 = 1e8*Msun
for r_pc in [1.0, 0.01]:
    r = r_pc*pc; gN = G*Mbb/r**2; v = np.sqrt(G*Mbb/r)
    show(f"r={r_pc} pc: g_N, drag factor", f"{gN:.3e}, {drag(gN, v):.3e}", "paper chain: 2.79e-5, 4.02e6 @1pc ; 4.02e-6 @0.01pc")
r_screen = np.sqrt(G*Mbb/g_screen)
show("r_screen (g_N = g_screen) [pc]", f"{r_screen/pc:.3f}", "paper: 0.482")
r = 1.0*pc
tGW = (5/256)*c**5*r**4/(G**3*m1*m2*Mbb)
show("Peters t_GW at 1 pc [yr]", f"{tGW/yr:.3e}", "v19.5 report: 2.91e14")
show("t_GW / drag(1pc) [Myr]", f"{tGW/drag(G*Mbb/r**2, np.sqrt(G*Mbb/r))/yr/1e6:.1f}", "paper: 72.4")

print("="*100); print("10. BULLET CLUSTER MHD — BOTH density conventions"); print("="*100)
ne = 1e-3*1e6  # m^-3
Tgas = 1e8
for B_uG in [1.0, 3.0]:
    B = B_uG*1e-10  # Tesla
    pB = B**2/(2*4*np.pi*1e-7)  # SI: B^2/(2 mu0)
    for label, ntot in [("n_tot = n_e only", ne), ("n_tot = 1.92 n_e (ions+electrons)", 1.92*ne)]:
        pgas = ntot*kB*Tgas
        show(f"B={B_uG} uG, {label}: p_B/p_gas, beta", f"{pB/pgas*100:.2f} %, {pgas/pB:.0f}")
rho_e = 1.17*mp_kg*ne; rho_mp = mp_kg*ne
for label, rho in [("rho = 1.17 m_p n_e", rho_e), ("rho = m_p n_e", rho_mp)]:
    vA = B if False else None
    B = 1e-10; vA = B/np.sqrt(4*np.pi*1e-7*rho)
    show(f"v_A (B=1uG, {label}) [km/s]", f"{vA/1e3:.0f}", "v2: 64 ; series: 69")
cs = np.sqrt((5/3)*kB*Tgas/(0.6*mp_kg))
show("c_s (mu=0.6) [km/s]", f"{cs/1e3:.0f}", "reports: ~1514")
vA = 1e-10/np.sqrt(4*np.pi*1e-7*rho_e)
cms = np.sqrt(cs**2+vA**2)
for Mms in [2.54, 2.94]:
    show(f"v_rel for M_ms={Mms} [km/s]", f"{Mms*cms/1e3:.0f}", "v2: 3850-4460")
show("M_ms vs M at v=4700 km/s", f"{4700e3/cms:.3f} vs {4700e3/cs:.3f}", "series: 3.10 vs 3.11")
show("p_B/p_ram (v=4700, rho=1.17 mp ne)", f"{(1e-10**2/(2*4*np.pi*1e-7))/(rho_e*4700e3**2):.2e}", "series: 1.1e-4 ; v1: ~9e-5")

print("="*100); print("11. DWARF MHD ENVELOPE"); print("="*100)
def magacc(B_uG, n_cm3, L_kpc):
    B = B_uG*1e-6  # Gauss (cgs)
    pB = B**2/(8*np.pi)  # dyn/cm^2
    rho = n_cm3*1.6726e-24
    L = L_kpc*3.0857e21
    return pB/(rho*L)/100  # cm/s^2 -> m/s^2 (divide by 100)
lo = magacc(1, 0.06, 3)/1.1604e-10*100; hi = magacc(5, 0.01, 1)/1.1604e-10*100
show("envelope min/max [% of a0]", f"{lo:.1f} % / {hi:.0f} %", "v1: 4-55% ; v2: 0.4-166%")
vA_dw = 5e-6/np.sqrt(4*np.pi*0.5*1.6726e-24)
show("series fiducial v_A (B=5uG, n=0.5) [km/s]", f"{vA_dw/1e5:.1f}", "series: 15.4")
show("(v_A/50 km/s)^2", f"{(vA_dw/1e5/50)**2*100:.1f} %", "series: 9.5%")

print("="*100); print("12. EQUATION 4 RGE — implied coefficients (abstract) and handbook two-stage"); print("="*100)
alphaPS_inv = 4*np.pi/g_PS**2
ln1 = np.log(M0/Mdis); ln2 = np.log(Mdis/mZ)
show("alpha_PS^-1 from g_PS=0.53785", f"{alphaPS_inv:.3f}", "v2: 43.440")
show("ln(M0/Mdis), ln(Mdis/mZ)", f"{ln1:.3f}, {ln2:.3f}", "v2: 24.490, 2.995")
bSM = np.array([41/10, -19/6, -7.0])
sm_stage = bSM/(2*np.pi)*ln2
show("SM-stage contributions", f"{np.round(sm_stage,3)}", "v2: (+1.954, -1.510, -3.337)")
target = np.array([59.01, 29.57, 8.47])
uv_needed = target - alphaPS_inv - sm_stage
show("required UV+threshold totals", f"{np.round(uv_needed,3)}", "v2: (+13.616, -12.360, -31.633)")
show("implied b^UV if Dth=0", f"{np.round(uv_needed/(ln1/(2*np.pi)),3)}", "v2: (3.493, -3.171, -8.116)")
bUV_hb = np.array([3.562, -3.171, -7.991]); Dth = np.array([-0.27, 0.0, -0.49])
out = alphaPS_inv + bUV_hb/(2*np.pi)*ln1 + Dth + sm_stage
show("handbook two-stage output", f"{np.round(out,3)}", "v213: (59.008, 29.571, 8.467) vs printed (59.01, 29.57, 8.47)")
y_nu = np.sqrt(2*M0*0.05e-9)/vEW
show("implied y_nu for m3=0.0500 eV", f"{y_nu:.4f}", "reports: 0.3605")

print("="*100); print("13. LEPTOGENESIS: Davidson-Ibarra and the kappa conventions"); print("="*100)
eps_max = (3/(16*np.pi))*M0*0.05e-9/vEW**2
show("eps_CP^max at M1=M0 [DI]", f"{eps_max:.3e}", "all reports: 3.88e-3")
show("M1 implied by his 3.88e-6 [GeV]", f"{M0*3.88e-6/eps_max:.3e}", "reports: 7.88e10")
for pref, nm in [(0.01, "eta_B = 0.01 eps kappa"), (0.026, "eta_B = 0.026 eps kappa")]:
    show(f"kappa needed at eps_max ({nm})", f"{6.12e-10/(pref*eps_max):.2e}")
    show(f"kappa needed at his eps ({nm})", f"{6.12e-10/(pref*3.88e-6):.2e}")
show("v213 printed: 6e-6 (at eps_max), 6e-3 (at his) ; v19.5: ~1e-5 ; standalonev2/repair: 1.6e-5", "")
show("eta_B at eps_max, kappa=3e-3, pref 0.01 -> overproduction x", f"{0.01*eps_max*3e-3/6.12e-10:.0f}", "repair: ~190x")

print("="*100); print("14. PROTON DECAY dim-6 at M0"); print("="*100)
alphaPS = g_PS**2/(4*np.pi); mp_GeV = 0.93827
tau_GeVinv = M0**4/(alphaPS**2 * mp_GeV**5)
tau_yr = tau_GeVinv * 6.582119569e-25 / yr
show("tau_p ~ M0^4/(alpha_PS^2 m_p^5) [yr]", f"{tau_yr:.2e}", "reports: ~2e27 ; Super-K > 2.4e34")
show("orders below Super-K", f"{np.log10(2.4e34/tau_yr):.2f}")
show("|C| bound for order-1 operator", f"{np.sqrt(tau_yr/2.4e34):.2e}", "repair: <2.9e-4")
show("M0 needed for Super-K [GeV]", f"{M0*(2.4e34/tau_yr)**0.25:.2e}", "repair: 4.6e15")
dln = np.log(4.6e15/M0)
show("Delta alpha^-1 if M0 -> 4.6e15", f"{np.round(bUV_hb/(2*np.pi)*dln,2)}", "repair: (+2.31, -2.05, -5.17)")

print("="*100); print("15. BIREFRINGENCE NUMBERS"); print("="*100)
show("g*dpsi needed for beta=0.30 deg [rad]", f"{2*np.radians(0.30):.4f}", "standalonev2: 0.0105")
for dphi, nm in [(0.1338, "canonical"), (0.168, "Jordan (implied)")]:
    show(f"repair [R3]: beta = beta3*dphi/2 ({nm}) [deg]", f"{np.degrees(beta3*dphi/2):.3f}", "repair: 0.211 / 0.265")
show("g for beta=0.30, dpsi=0.1338 Mpl [GeV^-1]", f"{2*np.radians(0.30)/(0.1338*M_Pl):.2e}", "repair: 3.2e-20")

print("="*100); print("16. DESI CPL CROSSINGS + his (w0,wa) distances"); print("="*100)
for nm, (w0, wa) in [("DESI+CMB", (-0.42, -1.75)), ("+Pantheon+", (-0.838, -0.62)),
                     ("+Union3", (-0.667, -1.09)), ("+DES-Y5", (-0.752, -0.86))]:
    f_ = (-1-w0)/wa; z = f_/(1-f_)
    show(f"crossing z ({nm})", f"{z:.2f}", "standalonev2: 0.50/0.35/0.44/0.41")
show("his w0 distance [sigma]", f"{abs(-0.9083+0.42)/0.21:.1f}", "v213/benchmark: 2.3")
show("his wa distance [sigma]", f"{abs(-0.1553+1.75)/0.58:.1f}", "v213/benchmark: 2.8")

print("="*100); print("17. MISCELLANEOUS"); print("="*100)
show("Coma Gaussian exp(-(1500/769)^2)", f"{np.exp(-(1500/769)**2):.4f}", "reports: 0.022 (45x)")
for N in [55, 60]:
    show(f"alpha-attractor r = 12*(5/3)/N^2, N={N}", f"{12*(5/3)/N**2:.5f}", "handbook: 0.00661/0.00556")
show("a0/(c*H0,local=72.81)", f"{a0_si/(c*72.81e3/3.085677581e22):.4f}", "reports: 0.1640")
show("n_dis: 1 + 0.004634*0.997633", f"{1+Dn0*0.997633:.6f}", "abstract prints 1.004623")
show("n_dis: 1 + 0.00614454*0.997633", f"{1+0.00614454*0.997633:.6f}", "handbook prints 1.006130")
show("1 + Dn0 (no screen)", f"{1+Dn0:.6f}", "standalonev2 wrinkle: 1.004634")
show("HL-LHC events at 0.041 fb, 3 ab^-1", f"{0.041*3000:.0f}", "benchmark: 123")
show("Run-2 events, 139 fb^-1", f"{0.041*139:.1f}", "benchmark: 5.7")
show("ZZ->4l events: 31 * (0.0673)^2", f"{31*0.0673**2:.2f}", "standalonev2: 0.14")
show("WW->lnulnu events: 62 * (0.216)^2", f"{62*0.216**2:.1f}", "standalonev2: 2.9")
show("repair ceiling: 0.041 * 2 (a_sig^2 0.5->1), BR->1", f"{0.041*2:.3f} fb", "repair: <=0.082 fb")
dV = lam_Hs/(16*np.pi**2) * 125.20**4
show("portal delta V [GeV^4] and /rho_DE", f"{dV:.2e}, {dV/2.5145e-47:.1e}", "repair: 1.1e6 GeV^4, ~4e52 rho_DE")
show("omega sum: 0.02242+0.11944+0.00054", f"{0.02242+0.11944+0.00054:.5f}", "handbook: 0.14240")
show("flatness: 0.31347+0.00008+0.68645", f"{0.31347+0.00008+0.68645:.5f}", "handbook: 1.00000")
show("M_dis in Mpc^-1", f"{Mdis*1.5637e38:.3e}", "v213: 2.85e41")
csA2 = 0.25*(0.2*0.674/2.85e41)**2
show("c_s,A^2 regulator at k=0.2h/Mpc, a=1", f"{csA2:.1e}", "v213/repair: ~1e-85 (order)")
H233 = 67.4*np.sqrt(0.315*(1+2.33)**3+0.685)  # km/s/Mpc
kJ = np.sqrt(2.85e41 * (H233/2.99792458e5))
show("k_J,reg at z=2.33 [Mpc^-1]", f"{kJ:.1e}", "v213: 1.5e19 ; handbook printed ~1e29")
