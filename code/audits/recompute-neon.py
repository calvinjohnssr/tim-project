#!/usr/bin/env python3
"""Independent recomputation for the v21.9 'Neon A.I.' abstract check.
All inputs are the abstract's own stated constants. Dec 16, 2026."""
import numpy as np

c = 2.99792458e8          # m/s
hbar_SI = 1.054571817e-34 # J s
G = 6.67430e-11           # SI
Msun = 1.98847e30         # kg
pc = 3.085677581e16       # m
AU = 1.495978707e11       # m
GeV4_to_SI = 1.0

print("=== A. UV cascade (abstract S3) ===")
Mpl = 2.435e18            # GeV
S = 34.82846
Mdis = Mpl*np.exp(-S)
print(f"M_dis = M_Pl*exp(-34.82846) = {Mdis:.1f} GeV = {Mdis/1e3:.4f} TeV  (claimed 1.8226 TeV)")
# a0 = (1/3)(c/hbar)(M_dis^4/M_Pl^3) in natural units: a0[GeV] = (1/3) M_dis^4/M_Pl^3,
# convert GeV -> m/s^2 : a = E/(hbar) * c  ... a[1/s * m/s]: E/hbar = freq; a = c * E/hbar
E_a0_GeV = (1/3)*Mdis**4/Mpl**3
a0 = c * E_a0_GeV*1.602176634e-10 / hbar_SI   # GeV->J
print(f"a0 = (1/3)(c/hbar)(M_dis^4/M_Pl^3) = {a0:.4e} m/s^2  (claimed 1.1604e-10)")
print(f"v_dis = 2*M_dis = {2*Mdis/1e3:.4f} TeV  (claimed 3.6452)")
print(f"Gamma_dis = M_dis/(16 pi) = {Mdis/(16*np.pi):.2f} GeV  (claimed 36.26)")

print("\n=== B. rho_DE closed form (D3) ===")
C1 = 1.00438
rho = (4*np.pi/np.sqrt(3))*C1*Mdis**8/Mpl**4
rho_noC = (4*np.pi/np.sqrt(3))*Mdis**8/Mpl**4
print(f"rho_DE with C_1loop=1.00438: {rho:.4e} GeV^4  (claimed 2.5239e-47)")
print(f"rho_DE without C_1loop     : {rho_noC:.4e} GeV^4  -> Omega_DE scales by 1/1.00438: {0.68645/1.00438:.5f}")

print("\n=== C. Vainshtein tidal screen (abstract Eq.1, E6) ===")
TV = 1.0e-28
rV = (G*Msun/TV)**(1/3)
print(f"r_V(1 Msun) = (GM/T_V)^(1/3) = {rV/pc:.3f} pc  (claimed 0.36)")
r = 20000*AU
T_bin = G*Msun/r**3
frac = 1/(1+T_bin/TV)
print(f"binary self-tide at 20,000 AU: T = {T_bin:.3e} s^-2, T/T_V = {T_bin/TV:.1f}, unscreened frac = {frac:.4f}")
print(f"  residual boost if unscreened boost is handbook's +6.18%: {6.18*frac:+.3f}%  (abstract claims +0.06%)")
print(f"  residual boost if unscreened boost is +3.03%:           {3.03*frac:+.3f}%")
Mgal = 1e11*Msun; rgal = 10e3*pc
T_gal = G*Mgal/rgal**3
print(f"galaxy tide (1e11 Msun, 10 kpc): T/T_V = {T_gal/TV:.5f}, unscreened = {100/(1+T_gal/TV):.2f}%  (claimed >99.5%)")
Mcl = 1e15*Msun; rcl = 1e6*pc
T_cl = G*Mcl/rcl**3
print(f"cluster tide (1e15 Msun, 1 Mpc): T/T_V = {T_cl/TV:.6f}, unscreened = {100/(1+T_cl/TV):.2f}%")

print("\n=== D. Directional void lapse (E4) ===")
alpha_v, dv = 0.4087, -0.35
x = alpha_v*abs(dv)
gamma = (1-x)**-0.5
print(f"alpha_v*|delta_v| = {x:.5f}  (handbook's gamma_dis amplitude: 0.14306)")
print(f"gamma_dis(0) = (1-{x:.5f})^-1/2 = {gamma:.5f};  67.40*gamma = {67.40*gamma:.2f}  (claimed 72.81)")

print("\n=== E. Aether refraction, abstract coefficient (E5) ===")
screen = 0.997633  # handbook's screen factor at z=1090, verified in v21.3 check
print(f"abstract: n_dis(1090) = 1 + 0.004634*{screen} = {1+0.004634*screen:.6f}  (claimed 1.004623)")
print(f"handbook: n_dis(1090) = 1 + 0.00614454*{screen} = {1+0.00614454*screen:.6f}  (handbook's 1.00613000)")

print("\n=== F. Q(a) exchange spot check (E3) ===")
eps, ac = 0.08, 1/1.48
for a in (0.3, ac, 1.0):
    print(f"  a={a:.3f}: rho_A deviation from a^-3 = exp(-eps*(1-exp(-(a/ac)^3)))-1 = {np.exp(-eps*(1-np.exp(-(a/ac)**3)))-1:+.4f}")
print(f"  z_c = 1/a_c - 1 = {1/ac-1:.2f}  (claimed 0.48)")

print("\n=== G. MHD magnitudes (abstract Eq.1 new terms) ===")
# Bullet Cluster ICM: B ~ 1 uG, n ~ 1e-3 cm^-3, T ~ 1e8 K, shock v ~ 4700 km/s
B = 1e-10            # T (1 uG)
n = 1e3              # m^-3 (1e-3 cm^-3)
kB = 1.380649e-23; T = 1e8
p_gas = n*kB*T
p_B = B**2/(2*4*np.pi*1e-7)
rho = n*1.6726e-27
v_sh = 4700e3
p_ram = rho*v_sh**2
print(f"Bullet ICM: p_B = {p_B:.2e} Pa, p_gas = {p_gas:.2e} Pa, beta = {p_gas/p_B:.0f}")
print(f"  p_B/p_gas = {p_B/p_gas:.4f};  p_B/p_ram = {p_B/p_ram:.2e}")
cs = np.sqrt(5/3*kB*T/(0.6*1.6726e-27))
vA = B/np.sqrt(4*np.pi*1e-7*rho)
print(f"  c_s = {cs/1e3:.0f} km/s, v_A = {vA/1e3:.1f} km/s, M_ms at 4700 km/s = {v_sh/np.sqrt(cs**2+vA**2):.2f} (canonical shock Mach ~3)")
# gas-rich dwarf ISM: B ~ 5 uG, n ~ 0.5 cm^-3
B2 = 5e-10; n2 = 5e5; rho2 = n2*1.6726e-27
vA2 = B2/np.sqrt(4*np.pi*1e-7*rho2)
print(f"dwarf ISM: v_A = {vA2/1e3:.1f} km/s; (v_A/v_rot)^2 at v_rot=50 km/s = {(vA2/50e3)**2*100:.1f}%  (claimed shift -3% to -7%, as standard-MHD support)")

print("\n=== H. VBF event count at HL-LHC ===")
print(f"sigma_VBF = 0.041 fb x 3000 fb^-1 = {0.041*3000:.0f} raw events before cuts/efficiency (his own benchmark line: ATLAS+CMS limits 0.1-3 fb)")

print("\n=== I. Determinant / clock algebra (abstract S2) ===")
print("conformal factor (1+2 psi_dot^2/M^4)^(-1/4) x bracket g00 factor -(1+2 psi_dot^2/M^4)")
print("  -> g~_00 = -(1+2 psi_dot^2/M^4)^(3/4)  [matches printed exponent 3/4]")
print("  det: (conf)^4 x det(bracket) = (1+2x)^(-1) x (-(1+2x)) = -1  [doubly-unimodular holds for homogeneous psi]")
