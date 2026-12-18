#!/usr/bin/env python3
"""Independent recomputation of every checkable number in
'The Superfluid Pressure & Geometric Knot Model of Space-Time (Version 7.5 Final)'.
All formulas taken from the paper itself; constants from CODATA 2018 / PDG 2024."""
import math

def pct_err(got, ref):
    return 100.0 * (got - ref) / ref

print("=" * 78)
print("PHASE 1 - INDEPENDENT ARITHMETIC CHECK OF THE PAPER'S OWN FORMULAS")
print("=" * 78)

# ---------------------------------------------------------------- alpha
print("\n--- 1. Geometric fine-structure constant (paper Sec. 6.3) ---")
L_tref = 16.374
alpha_inv_geom = (8 * math.pi / 3) * L_tref
print(f"(8*pi/3) * 16.374            = {alpha_inv_geom:.4f}   (paper claims 137.1745)")
CODATA_ALPHA_INV = 137.035999084
print(f"CODATA alpha^-1 (2018)       = {CODATA_ALPHA_INV}")
print(f"Percent error                = {pct_err(alpha_inv_geom, CODATA_ALPHA_INV):+.4f} %")
print(f"Paper's own rounded claim vs CODATA: {pct_err(137.1745, CODATA_ALPHA_INV):+.4f} %")
# CODATA relative uncertainty of alpha^-1 is ~1.5e-10
print(f"CODATA relative uncertainty  ~ 1.5e-10  -> paper's miss is ~ "
      f"{abs(pct_err(alpha_inv_geom, CODATA_ALPHA_INV))/100/1.5e-10:.2e} times the experimental error bar")

# ---------------------------------------------------------------- lepton ladder
print("\n--- 2. Lepton mass ladder E_n = m_e*[1 + (3/2)*alpha^-1 * sum k^4] (paper Sec. 6.3) ---")
m_e = 0.51099895000  # MeV
MUON = 105.6583755   # MeV (PDG)
TAU = 1776.86        # MeV (PDG)
for label, ainv in [("paper alpha_geom^-1 = 137.1745", 137.1745),
                    ("recomputed (8pi/3)*16.374", alpha_inv_geom),
                    ("real CODATA alpha^-1", CODATA_ALPHA_INV)]:
    print(f" Using {label}:")
    for n, real, name in [(1, MUON, "muon"), (2, TAU, "tau"), (3, None, "4th gen")]:
        s = sum(k**4 for k in range(1, n + 1))
        E = m_e * (1 + 1.5 * ainv * s)
        if real:
            print(f"   n={n} ({name}): E = {E:10.3f} MeV  vs measured {real} MeV  -> {pct_err(E, real):+.4f} %")
        else:
            print(f"   n={n} ({name}): E = {E:10.3f} MeV  (no such particle observed)")

# ---------------------------------------------------------------- ropelength ratios
print("\n--- 3. Ropelength mass ratios m ~ (L/R)^(4/3), trefoil baseline (paper Sec. 6.1) ---")
for name, LR, claimed in [("Figure-eight 4_1", 21.17, 1.41), ("Cinquefoil 5_1", 23.55, 1.62),
                          ("Stevedore 6_1", 28.30, 2.07)]:
    ratio = (LR / L_tref) ** (4 / 3)
    print(f" {name}: ({LR}/16.374)^(4/3) = {ratio:.4f}   (paper claims {claimed})")
print(" PDG quark masses: m_d ~ 4.67 MeV, m_u ~ 2.16 MeV -> m_d/m_u ~ 2.16")
print(f" Paper's 6_1 ratio 2.07 vs 2.16 -> {pct_err(2.07, 2.16):+.2f} % off")

# ---------------------------------------------------------------- solar
print("\n--- 4. Solar numbers (paper Sec. 3.1 & 9.1) ---")
G = 6.67430e-11
M_sun = 1.98847e30
R_sun = 6.957e8
c = 299792458.0
x = 2 * G * M_sun / (R_sun * c**2)
print(f" 2GM/(R c^2) for the Sun = {x:.6e} = {x*1e6:.4f} ppm   (paper: pressure drop 4.2412 ppm)")
print(f" Half of it (sqrt approx, clock rate) = {x*1e6/2:.4f} ppm   (paper: 2.1206 ppm)")
r_s = 2 * G * M_sun / c**2
print(f" Schwarzschild radius of Sun = {r_s:.2f} m   (paper: 2,953.34 m)")

# ---------------------------------------------------------------- a_e
print("\n--- 5. Electron anomalous magnetic moment (paper Sec. 7.1 & 9.1) ---")
alpha = 1 / CODATA_ALPHA_INV
a_e_lead = alpha / (2 * math.pi)
A_E_EXP = 0.00115965218059
print(f" alpha/(2*pi) (real alpha)   = {a_e_lead:.11f}")
print(f" alpha_geom/(2*pi)           = {(1/137.1745)/(2*math.pi):.11f}")
print(f" Experiment                  = {A_E_EXP}")
print(f" Paper's claimed value       = 0.00116024  -> error {pct_err(0.00116024, A_E_EXP):+.4f} %")
print(f" Plain alpha/(2pi) error     = {pct_err(a_e_lead, A_E_EXP):+.4f} %")
print(" Full QED (5-loop, 12,672 diagrams) agrees with experiment to ~1 part in 10^12.")

# ---------------------------------------------------------------- a_mu
print("\n--- 6. Muon anomalous magnetic moment (paper Sec. 7.1 & 9.1) ---")
A_MU_FERMILAB = 0.001165920705
for v, lab in [(0.0011664, "paper Sec 9.1 headline value"), (0.001165920705, "paper-quoted 'Fermilab' value")]:
    print(f" {lab}: {v} -> error vs Fermilab final {pct_err(v, A_MU_FERMILAB):+.4f} %")
print(f" Paper's claimed Delta a_mu ~ +6.2e-6 added to a_e-like base would give "
      f"{0.00116024 + 6.2e-6:.8f} -> error {pct_err(0.00116024 + 6.2e-6, A_MU_FERMILAB):+.4f} %")

# ---------------------------------------------------------------- LHC
print("\n--- 7. LHC proton gamma (paper Sec. 9.2) ---")
gamma = 7000.0 / 0.93827208816  # 7 TeV beam, proton rest 938.272 MeV
print(f" gamma at 7 TeV = {gamma:.1f}   (paper claims ~7,460)")
print(f" 1/gamma^2 = {1/gamma**2:.3e}   (paper claims P_local ~ 1.8e-8 P0)")
print(f" Paper's formula: 1 - v^2/c^2 = 1/gamma^2 exactly in SR, so the paper's "
      f"'P_local' number is just the SR identity restated.")
v_over_c = math.sqrt(1 - 1 / gamma**2)
print(f" v/c at 7 TeV = {v_over_c:.12f}  (paper says 0.999999991)")

# ---------------------------------------------------------------- galaxy
print("\n--- 8. Milky Way rotation at 50 kpc (paper Sec. 9.1) ---")
# Newtonian speed from baryonic mass ~ 6e10 Msun inside 50 kpc (generous)
for M in [5e10, 6.5e10, 1e11]:
    r = 50e3 * 3.085677581e16
    v = math.sqrt(G * M * M_sun / r) / 1000
    print(f" Baryonic M={M:.1e} Msun inside 50 kpc -> Newtonian v = {v:.1f} km/s")
print(" Paper claims Newtonian 71.8 km/s and total 231.4 km/s with v_vortex=220 km/s:")
print(f" sqrt(71.8^2 + 220^2) = {math.sqrt(71.8**2 + 220**2):.1f} km/s  (arithmetic checks out,")
print(" but v_vortex=220 km/s is asserted, not derived - it IS the observed flat speed.)")

# ---------------------------------------------------------------- Berry phase / writhe
print("\n--- 9. Trefoil writhe (paper Sec. 6.2) ---")
print(" Paper says ideal trefoil writhe Wr = 3. Published ideal-trefoil writhe is ~3.41")
print(" (Fuller 1978; Cantarella et al.). More importantly Lk = Wr + Tw constrains a")
print(" ribbon's linking, not a 720-degree rotation requirement; spin-1/2 comes from")
print(" the double cover of SO(3) (SU(2)), not from knot writhe.")

# ---------------------------------------------------------------- Q_beta
print("\n--- 10. Neutron beta-decay Q value (paper Sec. 7.2) ---")
print(" (m_n - m_p - m_e)c^2 = (939.56542052 - 938.27208816 - 0.51099895) MeV")
print(f" = {939.56542052 - 938.27208816 - 0.51099895:.4f} MeV   (paper: 0.7823 MeV - correct quotation)")
print(" But in the paper's own knot scheme the neutron is a Borromean braid, and the")
print(" Q value comes from PDG masses, not from any knot energy the paper computes.")

print("\nDone.")

print("\n=== ADDENDUM (scope expansion) ===")
# Axis separations (headless axes: angle and 180-angle equivalent)
import math as _m
def _vec(l,b):
    l,b=_m.radians(l),_m.radians(b)
    return (_m.cos(b)*_m.cos(l), _m.cos(b)*_m.sin(l), _m.sin(b))
def _sep(a,b):
    va,vb=_vec(*a),_vec(*b)
    d=sum(x*y for x,y in zip(va,vb))
    ang=_m.degrees(_m.acos(max(-1,min(1,d))))
    return min(ang,180-ang)
A=(280.0,-15.0); B=(174.6,4.8); C=(260.0,60.0)
print("Axis separations recomputed: A-B %.1f  A-C %.1f  B-C %.1f  (paper: 73.9, 76.7, 83.5)"%(_sep(A,B),_sep(A,C),_sep(B,C)))
# CMS contact-interaction scale -> equivalent distance hbar*c/Lambda
hbarc=1.973269804e-16 # GeV m
for Lam_TeV in (17,24,37):
    print(f"CMS Lambda={Lam_TeV} TeV -> distance scale hbar*c/Lambda = {hbarc/(Lam_TeV*1000):.2e} m")
# Neutron: lifetime vs half-life
print("Neutron half-life if mean life 878.4 s: t_1/2 = 878.4*ln2 = %.1f s"%(878.4*_m.log(2)))

print("\n=== ADDENDUM 2 (sigma distances) ===")
# How many experimental error bars (sigma) is each headline number off by?
print("alpha^-1: miss 0.1011 pct vs CODATA-2022 rel. unc. 1.6e-10 -> %.2e sigma"%(1.011e-3/1.6e-10))
print("muon mass: |105.655-105.6583755| / 0.0000023 = %.0f sigma"%(abs(105.655-105.6583755)/0.0000023))
print("tau mass: |1787.96-1776.86| / 0.12 = %.0f sigma"%(abs(1787.96-1776.86)/0.12))
print("a_e: |0.00116024-0.00115965218059| / 1.3e-13 = %.2e sigma"%(abs(0.00116024-0.00115965218059)/1.3e-13))
import math as _m2
amu_unc=_m2.hypot(114e-12,91e-12)
print("a_mu: |0.0011664-0.001165920705| / %.2e = %.0f sigma"%(amu_unc, abs(0.0011664-0.001165920705)/amu_unc))
print("a_mu needed delta over paper base 0.00116024: %.2e (paper claims +6.2e-6)"%(0.001165920705-0.00116024))
# Higgs vs W lifetimes from widths: tau = hbar/Gamma, hbar=6.582e-25 GeV s
for name,G in (("W",2.085),("Z",2.495),("top",1.33),("Higgs",0.0041)):
    print(f"{name}: tau = hbar/Gamma = {6.582e-25/G:.1e} s")
# MW angular speed at 50 kpc for v=220 km/s
print("Omega at 50 kpc, v=220 km/s: %.2e rad/s"%(220e3/(50*3.086e19)))

print("\n=== ADDENDUM 3 (v2: complete document, Sec. 9.3 completion + Sec. 9.4) ===")
import math as _m3
# Lens split: paper's own two numbers vs its claimed difference
d = 0.3954 - 0.3943
print("Lens split: 0.3954 - 0.3943 = %.4f arcsec = %.3f mas  (paper claims 1.159 mas)" % (d, d*1000))
print("Measured separations: B0218+357 = 0.335 arcsec (335 mas); PKS 1830-211 ~ 1.0 arcsec")
print("Paper's 0.3954 arcsec matches NEITHER system (off B0218 by %.1f%%)" % (100*(0.3954-0.335)/0.335))
# Wide-binary boost bookkeeping: gamma is a GRAVITY (acceleration) boost; velocity boost = sqrt(gamma)
for g in (1.41, 1.43, 1.60, 2.07):
    print("gamma=%.2f -> velocity boost sqrt(gamma)=%.3f (+%.1f%%); gamma-1 = +%.0f%%" % (g, _m3.sqrt(g), 100*(_m3.sqrt(g)-1), 100*(g-1)))
# Paper's '19-41 percent velocity boost' = sqrt(1.41)-1 ... 1.41-1: the two conventions mixed
print("Paper's '19-41%%' range = [sqrt(1.41)-1, 1.41-1] = the SAME gamma quoted two different ways")
# Published gamma values: Chae 2023 1.43+-0.06; Chae et al. 2026 1.60 (+0.24/-0.14); MOND+EFE predicts ~1.35-1.40
print("Highest published gamma (Chae+ 2026, upper 1-sigma) = 1.60+0.24 = 1.84 < paper's 2.07")
# Acceleration at 3000 AU for a 1 Msun binary (paper's threshold check)
G=6.674e-11; Msun=1.989e30; AU=1.496e11
a = G*Msun/(3000*AU)**2
print("Newtonian accel. of 1-Msun binary at 3000 AU: %.2e m/s^2 (paper: <1.2e-10; MOND a0 = 1.2e-10)" % a)
# Dark matter inside a wide-binary orbit: local DM density ~0.01 Msun/pc^3 -> mass within r=3000 AU sphere
r_pc = 3000*AU/3.086e16
m_dm = 0.01 * (4/3*_m3.pi*r_pc**3)
print("DM mass inside a 3000-AU orbit: %.2e Msun (vs ~1-2 Msun of star) -> DM cannot move wide binaries" % m_dm)
# Galactic shear across a wide binary: differential rotation across 3000 AU at solar circle
# dV/dr ~ -V/R (flat curve shear ~ V/R per unit length), V=220 km/s, R=8 kpc
shear = (220e3/(8e3*3.086e16)) * (3000*AU)  # velocity difference across the binary, m/s
print("Galactic differential-rotation shear across 3000 AU: %.3f m/s (binary orbital speeds are ~200-400 m/s)" % shear)

print("\n=== ADDENDUM 4 (head-to-head digits + word-level sweep numbers) ===")
# Compton frequencies (paper Sec. 3.1: particles oscillate ~1e20-1e24 Hz)
h=6.62607015e-34; eV=1.602176634e-19; c=299792458.0
for name,m_MeV in (("electron",0.51099895),("muon",105.6583755),("proton",938.27208816),("top quark",172690.0)):
    print("%s Compton frequency mc^2/h = %.2e Hz" % (name, m_MeV*1e6*eV/h))
print("1e24 Hz corresponds to E = hf = %.2f GeV" % (h*1e24/eV/1e9))
# Electron g-2 digit comparison
print("a_e experiment 0.00115965218059(13); QED theory 0.001159652181643(764); paper 0.00116024")
print("paper - experiment = %.2e -> paper agrees only to ~%.0f significant figures" % (0.00116024-0.00115965218059, 4))
# Muon g-2: SM 2025 prediction vs experiment vs paper
print("a_mu: SM(2025 WP) 0.00116592033(62) vs experiment 0.001165920705(148): diff 3.8e-10 = 0.6 sigma")
print("a_mu: paper 0.0011664 vs SM 0.00116592033: diff %.2e (paper is ~770 sigma of theory unc. away)" % (0.0011664-0.00116592033))
# Earth orbital speed fraction
print("Earth orbital speed 29.78 km/s = %.4f%% of c (paper: 30 km/s, 0.01%%)" % (100*29.78/299792.458))
