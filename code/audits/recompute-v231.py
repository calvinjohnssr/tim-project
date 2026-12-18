#!/usr/bin/env python3
"""
Independent recomputation for the UDO-EFT v23.1 fact-check.
All inputs are the document's own printed constants (or primary-source
values cited inline). Written for this check; nothing inherited.
"""
import sympy as sp

print("=" * 72)
print("1. PRINTED SCALE ARITHMETIC")
print("=" * 72)
# Document prints: V0^(1/4) ~ 2.25 meV ~ 4.04 * Lambda_a, Lambda_a = 5.568e-4 eV
Lam_a = 5.568e-4          # eV
V014 = 2.25e-3            # eV
print(f"V0^(1/4)/Lambda_a = {V014/Lam_a:.4f}   (printed: 4.04)")

# Planck rho_DE fourth root (Planck 2018: H0=67.36, Omega_L=0.6847)
hbar = 6.582119569e-25    # GeV s
H0 = 67.36 * 1e3 / 3.0856775814913673e22   # s^-1
Mpl = 2.435e18            # GeV (reduced, document's value)
rho_c = 3 * (hbar * H0)**2 * Mpl**2       # GeV^4
rho_DE = 0.6847 * rho_c
print(f"rho_DE = {rho_DE:.4e} GeV^4 ; rho_DE^(1/4) = {rho_DE**0.25*1e12:.3f} meV"
      f"   (printed V0^(1/4): 2.25 meV -- the measured scale restated)")

# a0 pairing: document prints Lambda_a with a0 = 1.16e-10 m/s^2, no formula.
# In natural units the acceleration is E_a0 = hbar*a0/c. Test candidate
# relations between Lambda_a and a0.
c = 2.99792458e8
a0 = 1.16e-10
E_a0 = 6.582119569e-16 * a0 / c           # eV
Mpl_eV = 2.435e27
print(f"hbar*a0/c = {E_a0:.4e} eV ; Lambda_a^2/M_Pl = {Lam_a**2/Mpl_eV:.4e} eV"
      f" ; ratio = {E_a0/(Lam_a**2/Mpl_eV):.4f}")
print("  -> printed pair is consistent with hbar*a0/c = 2*Lambda_a^2/M_Pl,"
      " a formula the document does not print.")
# SPARC comparison (benchmark 1.9): g_dagger = (1.20 +- 0.02 +- 0.24)e-10
print(f"a0 vs SPARC central: {(1.20e-10-1.16e-10)/0.24e-10:.2f} sigma (sys)")

print()
print("=" * 72)
print("2. B_mu SECTOR: QUADRATIC FLUCTUATION ANALYSIS (from the printed L_B)")
print("   L_B = -1/4 F^2 - (lam/4)(B^2 + M_B^2)^2,  signature -,+,+,+")
print("=" * 72)
lam, MB = sp.symbols('lambda_B M_B', positive=True)
b0, bx, by, bz = sp.symbols('b0 bx by bz')
Bbar = sp.Matrix([MB, 0, 0, 0])           # timelike VEV, Bbar^2 = -M_B^2
b = sp.Matrix([b0, bx, by, bz])
eta = sp.diag(-1, 1, 1, 1)
B = Bbar + b
Bsq = (B.T * eta * B)[0]
V = lam / 4 * (Bsq + MB**2)**2
H = sp.hessian(V, (b0, bx, by, bz)).subs({b0: 0, bx: 0, by: 0, bz: 0})
print("Hessian of the potential at the condensate minimum (basis b0,bx,by,bz):")
sp.pprint(H)
print("Eigenvalues:", H.eigenvals())
print("-> Rank one: only the norm (b0, rest-frame) direction is massed.")
print("   (1/2) m^2 = lambda_B*M_B^2  =>  m^2 = 2*lambda_B*M_B^2,")
print("   i.e. the document's m_B = sqrt(2 lambda_B) M_B is the mass of the")
print("   AUXILIARY norm direction. Transverse bx,by (and bz) get NO mass")
print("   term at quadratic order: transverse photons are exactly massless")
print("   at tree level. Confirmed by direct expansion.")

print()
print("--- Longitudinal (khronon) dispersion ---")
w, k, m2 = sp.symbols('omega k m2', real=True)
b0s, bLs = sp.symbols('b0 bL')
# Quadratic Lagrangian (Fourier, mode along z):
#   L = 1/2 (w bL + k b0)^2 - 1/2 m2 b0^2 ,  m2 = 2 lambda_B M_B^2
# EOMs: d/db0: k(w bL + k b0) - m2 b0 = 0 ; d/dbL: w(w bL + k b0) = 0
M = sp.Matrix([[k**2 - m2, k * w], [k * w, w**2]])
print("EOM matrix [[k^2-m_B^2, k*w],[k*w, w^2]] ; determinant =",
      sp.factor(M.det()))
print("-> det = -m_B^2 * omega^2 : nontrivial solutions exist ONLY at")
print("   omega = 0. The scalar/longitudinal sector has NO propagating mode")
print("   at quadratic order (no massive wave, no ghost pole): the khronon")
print("   gradient term is absent because F^(B) vanishes identically on a")
print("   pure gradient. The constraint degenerates (pole in b0 response)")
print("   at k = m_B -- a strong-coupling locus, not a 'ghost threshold'.")

print()
print("--- Khronon kinetic term via tau = t + pi ---")
pi = sp.symbols('pi')
Yplus1 = -2 * sp.Symbol('pidot')  # leading term of (dtau)^2 + 1
pidot = sp.Symbol('pidot')
Vquad = lam / 4 * MB**4 * (2 * pidot)**2
print("V_quad(pi) =", Vquad, " -- depends on pidot only through the")
print("auxiliary b0 = -M_B*pidot; pi itself carries NO (grad pi)^2 term at")
print("quadratic order: c_s(khronon) = 0 identically in this action.")

print()
print("=" * 72)
print("3. OPTICAL METRIC: WEAK-FIELD POTENTIALS (linear order)")
print("   g_tilde = exp(-2phi) g - 2 sinh(2phi) A A,  A_mu = (-1,0,0,0)")
print("=" * 72)
phi, PhiN = sp.symbols('phi Phi_N')
g00 = -(1 + 2 * PhiN)
gij = (1 - 2 * PhiN)
gt00 = sp.exp(-2 * phi) * g00 - 2 * sp.sinh(2 * phi) * (-1) * (-1)
gtij = sp.exp(-2 * phi) * gij
s00 = sp.series(gt00, phi, 0, 2).removeO()
sij = sp.series(gtij, phi, 0, 2).removeO()
print("g_tilde_00 =", sp.expand(s00), " -> Phi_tilde = Phi_N + phi")
print("g_tilde_ij =", sp.expand(sij), " -> Psi_tilde = Phi_N + phi")
print("-> Phi_tilde = Psi_tilde at linear order: the document's weak-field")
print("   lensing claim HOLDS for the metric as written (Bekenstein form).")

print()
print("=" * 72)
print("4. BULLET CLUSTER MAGNETIC PRESSURE (canonical set, cf. v3 ledger O-4)")
print("=" * 72)
B_mu = 1e-6            # G
pB = B_mu**2 / (8 * 3.141592653589793)          # erg/cm^3
mu_e, ne, mp = 1.136, 1e-3, 1.6726e-24          # cgs
rho = mu_e * ne * mp
v = 4700e5                                       # cm/s (Markevitch+06)
p_ram = rho * v**2
print(f"p_B = {pB:.3e} erg/cm^3 ; p_ram = {p_ram:.3e} ; "
      f"p_B/p_ram = {pB/p_ram:.2e}")
print("-> Magnetic pressure is ~1e-4 of ram pressure: 'MHD braking' cannot")
print("   be the agent that separates gas from galaxies; ram pressure /")
print("   collisional hydrodynamics is, as in the standard reading.")

print()
print("=" * 72)
print("5. DESI DR2 POSITION OF THE SERIES TRAJECTORY (for the PARTIAL line)")
print("   (v23.1 prints no w(z) of its own; the series trajectory is the")
print("    handbook's (w0, wa) = (-0.9083, -0.1553), DESI+CMB centrals")
print("    (-0.42 +- 0.21, -1.75 +- 0.58), arXiv:2503.14738)")
print("=" * 72)
print(f"w0 distance: {abs(-0.9083 + 0.42)/0.21:.2f} sigma ; "
      f"wa distance: {abs(-0.1553 + 1.75)/0.58:.2f} sigma")

print()
print("=" * 72)
print("6. WHAT CANNOT BE COMPUTED FROM THE DOCUMENT (input audit)")
print("=" * 72)
missing = [
    "M_B (condensate VEV magnitude) -- never valued; only M_Pl and m_B ~ M_Pl",
    "lambda_B -- never valued (m_B ~ M_Pl needs M_B ~ M_Pl AND lambda_B ~ 1)",
    "m_Phi -- never valued: dust-phase perturbation sound speed, free-",
    "   streaming / subhalo survival, and the superfluid core all depend on it",
    "lambda_4, lambda_6, M_* -- never valued: no equation of state in",
    "   either phase can be formed",
    "T_c -- no formula: 'set to' the virial scale; no finite-temperature",
    "   effective potential, no order-parameter analysis",
    "v (decay constant in Phi = (rho/sqrt2) exp(i psi/v)) -- never valued;",
    "   psi is simultaneously Phi's phase and the argument of V(psi) and of",
    "   phi_tilde, with no periodicity discussion (phase vs thawing field)",
    "beta, phi_max -- never valued: no static solution, no gamma_PPN, no",
    "   Cassini number, no shadow shift can be computed",
    "f in V(psi) = V0 f(beta psi / M_Pl) -- unspecified function: no w(z)",
    "Omega_Phi h^2 -- never printed: the CMB 'PASS' has no density to check",
    "D_mu acting on Phi -- gauge group unstated",
]
for line in missing:
    print("  -", line)
