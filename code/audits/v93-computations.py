"""Recomputation of every checkable number in Tim Reynolds v9.3
Polarizable Vacuum & Optical-Metric Framework. CODATA 2022 values."""
import math

# CODATA 2022 / exact SI
c0 = 299792458.0
eps0 = 8.8541878188e-12  # CODATA 2022 (paper uses 8.854187817e-12, older)
mu0 = 1.25663706127e-6   # CODATA 2022 approx (paper 1.256637061e-6)
G = 6.67430e-11
hbar = 1.054571817e-34
h = 6.62607015e-34
e = 1.602176634e-19
m_e = 9.109383713e-31
m_e_eV = 0.51099895069e6  # eV
alpha = 7.2973525643e-3
alpha_inv = 137.035999177
kB = 1.380649e-23

print("="*78)
print("V9.3 RECOMPUTATIONS")
print("="*78)

print("\n--- 1.1  c0 from eps0*mu0 (paper's own rounded constants) ---")
eps0_p, mu0_p = 8.854187817e-12, 1.256637061e-6
print(f"paper constants give c = {1/math.sqrt(eps0_p*mu0_p):,.2f} m/s (exact c=299,792,458)")
print(f"CODATA eps0 gives c = {1/math.sqrt(eps0*mu0):,.2f} m/s")
print("NOTE: since 2019 SI, c, e, h are exact and eps0/mu0 are measured;")
print("c = 1/sqrt(eps0 mu0) is now a consistency relation, not a definition.")

print("\n--- 1.4  Schwinger critical fields ---")
Ecrit = m_e**2 * c0**3 / (e*hbar)
Bcrit = Ecrit/c0
Pcrit_form1 = m_e**4 * c0**5 / hbar**3  # as printed (no 1/4pi etc factors)
# energy density of Ecrit field: eps0*E^2/2 ; magnetic B^2/(2 mu0)
u_E = eps0*Ecrit**2/2
u_B = Bcrit**2/(2*mu0_p)
print(f"E_crit = {Ecrit:.4e} V/m   (paper: 1.323e18)  ratio {Ecrit/1.323e18:.4f}")
print(f"B_crit = {Bcrit:.4e} T    (paper: 4.414e9)   ratio {Bcrit/4.414e9:.4f}")
print(f"m_e^4 c^5 / hbar^3 = {Pcrit_form1:.4e} Pa  (paper: 1.42e24) ratio {Pcrit_form1/1.42e24:.3f}")
print(f"Actual EM energy density at Ecrit: eps0 E^2/2 = {u_E:.3e} Pa")
print(f"Actual EM energy density at Bcrit: B^2/2mu0  = {u_B:.3e} Pa")
print("-> Paper's P_vac,crit is ~5.5x SMALLER than the actual field energy density at Ecrit;")
print("   it is a dimensional scale (Compton pressure m^4c^5/hbar^3), not the field pressure. Order-of-magnitude OK, equality not exact.")
B_lab = math.sqrt(2*mu0_p*1e6)
print(f"B giving B^2/2mu0 = 1e6 Pa: B = {B_lab:.2f} T (strong lab magnet, plausible)")
# Delta K from Euler-Heisenberg weak field at B=2.5T (see below) ~1e-23 claim
print(f"1e6 Pa / Pcrit(paper scale) = {1e6/1.42e24:.2e}  (paper says perturb K by ~1e-23)")

print("\n--- Nuclear surface field: U/Pb nucleus ---")
# E at surface of Pb-208: Z=82, R~7.1 fm; U-238 Z=92 R~7.4fm; paper cites 172-Yb E=2.26e21
for name,Z,Rfm in [("Pb-208",82,7.1),("U-238",92,7.44),("Yb-172",70,6.9)]:
    R=Rfm*1e-15
    E = (1/(4*math.pi*eps0))*Z*e/R**2
    print(f"{name}: E_surf = {E:.3e} V/m  (E/Ecrit={E/Ecrit:.0f})")
print("Paper's 2.26e21 V/m for 172-Yb: recomputed point-charge value ~1.9e21 — same ballpark, OK as estimate.")
print(f"alpha/(3pi)*ln(E/Ecrit) for E=2.26e21: {alpha/(3*math.pi)*math.log(2.26e21/Ecrit):.4f}")
print("Paper claims Delta_K_QED ~1e-3 in this regime. ln term gives ~0.0058 = 5.8e-3. Same order, factor ~6 off the stated 1e-3.")
print("More importantly: Uehling is a potential correction ~alpha, range = electron Compton wavelength;")
print("it is NOT a refractive-index shift of 1e-3 applied to the metric. See report.")

print("\n--- 2.2/2.5  Exponential metric vs Schwarzschild (isotropic) ---")
print("Let u = GM/(rc^2). Paper: g00 = -exp(-2u), gij = exp(2u) delta.")
print("Expansion: exp(-2u)=1-2u+2u^2-4/3 u^3...; exp(2u)=1+2u+2u^2+...")
print("True Schwarzschild in ISOTROPIC coords: g00 = -[(1-u/2)/(1+u/2)]^2, gij=(1+u/2)^4 delta")
for u in [1e-6, 1e-2]:
    g00_paper = -math.exp(-2*u); gij_paper = math.exp(2*u)
    g00_true = -((1-u/2)/(1+u/2))**2; gij_true = (1+u/2)**4
    print(f" u={u:g}: paper g00={g00_paper:.10f} true={g00_true:.10f} diff={abs(g00_paper-g00_true):.2e}")
    print(f"         paper gij={gij_paper:.10f} true={gij_true:.10f} diff={abs(gij_paper-gij_true):.2e}")
print("Paper's printed g00 expansion: -(1-2u+2u^2) MATCHES true isotropic g00 through u^2. Good.")
print("Paper's printed gij expansion: (1+2u) only, O(u^2) dropped. True gij = 1+2u+3/2 u^2+...")
print("  Paper's own exp(2u) gives 1+2u+2u^2 — coefficient 2 vs true 3/2. So exponential metric")
print("  DIVERGES from Schwarzschild at 2PN in gij. At 1PN (through u in gij, u^2 in g00) it matches.")
print("  Consequence: Mercury perihelion needs g00 to u^2 AND gij to u (beta,gamma PPN).")
print("  Exponential metric has beta=1, gamma=1 -> gives correct 1PN perihelion 42.98. TRUE but it is")
print("  Yilmaz (1958) exponential metric, known to fail at 2PN / strong field / binary pulsars.")
# PPN: for exp metric beta=gamma=1 indeed.
print("\nAt horizon r=rs (u=1/2): paper K=exp(1)=e=2.718, g00=-1/e=-0.368 (finite, no horizon).")
print("Paper admits this in 6.1 — honest. But then it cannot describe black holes at all.")
# Earth / Sun K values
for name,M,r in [("Sun surface",1.98847e30,6.957e8),("Earth surface",5.9722e24,6.371e6),("GPS orbit r=26560km",5.9722e24,2.656e7)]:
    u = G*M/(r*c0**2)
    K = math.exp(2*u)
    print(f" {name}: u={u:.4e}, K-1={K-1:.4e}, clock factor exp(-u)={math.exp(-u):.10f}")

print("\n--- 1.3  Ruler scaling claim check ---")
print("Paper 1.3: L(r)=L0*K^(-1/2). In its own metric gij=K, proper length = sqrt(K)*coord length,")
print("so a fixed proper rod has coordinate length L0/sqrt(K) — statement is about COORDINATE length.")
print("Paper 2.5 prints gij=(1+2u) while 1.3's rescaling uses K^(-1/2) for BOTH clocks and rulers.")
print("Clocks: sqrt(-g00)=K^(-1/2) OK. This is standard isotropic-coordinate bookkeeping, not new physics.")

print("\n--- 2.3  Casimir term dimensions ---")
print("Term as printed: [(pi^2 hbar)/(360 c0 d^4)] * G_geom subtracted from dimensionless K.")
print("hbar/(c d^4) has units: (J s)/((m/s) m^4) = kg/m^3?? Let's check: hbar [kg m^2/s], /(c [m/s] * d^4 [m^4]) = kg/m^3.")
print("So the term has units of DENSITY, not dimensionless — cannot be subtracted from K unless G_geom")
print("carries units m^3/kg, never defined. The correct Casimir PRESSURE is pi^2 hbar c/(240 d^4) [Pa];")
print("the printed term looks like pressure/(360/240)/c^2 ... i.e. an energy-density/c^2 with wrong coefficient.")
print("Correct dimensionless Scharnhorst shift: Delta n ~ (something) alpha^2 (lambda_C/d)^4 — see below.")
for d in [1e-9, 1e-6, 1e-7]:
    Pcas = math.pi**2*hbar*c0/(240*d**4)
    print(f" d={d:g} m: Casimir pressure = {Pcas:.3e} Pa")
lamC = hbar/(m_e*c0)
print(f"Electron Compton wavelength (reduced) = {lamC:.3e} m")
# Scharnhorst: v = c[1 + k alpha^2 (hbar/(m c d))^4 ...] standard result: Delta n = -(44 alpha^2 /135) (lambda_bar/d)^4 ??? 
# Scharnhorst 1990: n_perp -1 = -(44/135) alpha^2 (hbar c /(m c^2 d))^4 * ... sign: speed INCREASES so n<1.
for d in [1e-9]:
    dn = (44/135)*alpha**2*(lamC/d)**4
    print(f"Scharnhorst |Delta n| at d=1nm, one common form (44/135) alpha^2 (lamBar/d)^4 = {dn:.2e}  (paper claims Delta_K ~ -1.6e-24)")
lam_full = h/(m_e*c0)
for d in [1e-9, 1e-6]:
    print(f" d={d:g}: alpha^2*(lam_full/d)^4 = {alpha**2*(lam_full/d)**4:.2e} (order-of-magnitude cross-check)")
print("Depending on polarization/coefficient conventions the Scharnhorst shift at 1nm is ~1e-18..1e-19,")
print("i.e. the paper's -1.6e-24 is ~5 orders of magnitude SMALLER, with no derivation shown for its number.")
print("At realistic gaps (0.1-1 micron) the shift falls as d^-4 to ~1e-30..1e-34 — utterly unmeasurable.")
print("Either way: the effect has NEVER been measured, and no d=1nm light-speed cavity test exists.")
print("Also d=1nm plates: Casimir pressure would be 1.3e9 Pa (~13,000 atm).")

print("\n--- 2.3  Weak-field Delta_K_QED (Euler-Heisenberg) vs PVLAS ---")
# EH: Delta n for B field: n_parallel -1 = (7 alpha/90pi)(B/Bcrit)^2 *2? Standard: 
# birefringence Delta n = (alpha/30pi)(B/Bcrit)^2 * (something) — QED: Delta n = 4e-24 at B=1T? Known: at 2.5T Delta_n_QED=2.5e-23 (paper). Check:
# Formula (Toll): Delta n = (alpha/45pi) (B/Bc)^2 * (7-4)... net coefficient gives:
for B in [1.0, 2.5]:
    dn_qed = 2.5e-23*(B/2.5)**2
    print(f" B={B}T: QED Delta_n ~ {dn_qed:.1e} (scaling paper's 2.5T value)")
# Paper's Delta_K formula: coeff*(B^2/mu0) with coeff=2 alpha^2 hbar^3/(45 m_e^4 c^5)
coeff = 2*alpha**2*hbar**3/(45*m_e**4*c0**5)
print(f"Paper coeff = {coeff:.4e} (units: 1/(energy density))")
for B in [2.5]:
    dK = coeff*(B**2/mu0_p)
    print(f" Paper Delta_K at B=2.5T (magnetic part only) = {dK:.3e}  vs claimed 2.5e-23. Ratio {dK/2.5e-23:.2f}x")
print(" -> Numerically the paper's formula lands within a factor ~3 of the QED birefringence number —")
print("    same ballpark. The real problem is conceptual: Delta_K (a single scalar mean-index shift)")
print("    is not Delta_n (birefringence = DIFFERENCE between two polarizations). Euler-Heisenberg vacuum")
print("    is birefringent; a single scalar K gives both polarizations the same index and predicts Delta_n = 0.")
print("    So the formula gets a similar-sized number for the wrong quantity. See report for EH coefficients.")
# What EH actually gives for average index: n-1 ~ (alpha/90pi)*(... )*(B/Bc)^2 order
print(f" (B/Bcrit)^2 at 2.5T = {(2.5/Bcrit)**2:.3e}; alpha*(that) = {alpha*(2.5/Bcrit)**2:.3e}")

print("\n--- 3.2  Delta_K_grav per nucleon ~1e-39? ---")
m_p = 1.67262192369e-27
for r in [5.29e-11, 1e-10, 1e-15]:
    u = G*m_p/(r*c0**2)
    print(f" proton at r={r:g} m: 2u = {2*u:.2e}")
print("At atomic radius ~1e-10, 2GM/rc^2 ~ 2.5e-43, not 1e-39. At nuclear 1e-15: ~2.5e-38.")
print("Paper's 1e-39 sits between — order-of-magnitude hand-wave, off by ~1e4 at the stated atomic scale.")

print("\n--- 4.2  Magnetic moments ---")
print("Fe atom free: 3d6 -> 4 unpaired -> spin-only 4.90 muB (sqrt(n(n+2))=4.90); paper says '4 muB' (counts unpaired, common shorthand).")
print("Metallic Fe measured moment: 2.22 muB/atom (band ferromagnet, NOT 4). Paper omits this — in the metal it teaches from, the number is 2.2.")
print("Gd: 4f7 -> 7 unpaired, measured ~7.55 muB (incl 5d). Nd 4f4 -> 4 unpaired, measured ~3.3 muB (orbital partially quenched/J mixing).")
print("Mn: half-filled 3d5, antiferromagnetic — Bethe-Slater placement correct qualitatively.")
print("Si bandgap: 1.12 eV at 300K — paper gives no number, just 'narrow'. OK.")
print(f"London moment coeff: 2 m_e/e = {2*m_e/e:.4e} (SI: T per rad/s). Formula B=-(2m/e)omega is the standard London moment. CORRECT.")
for lam in [50e-9, 500e-9]:
    print(f" lambda_L={lam:g}: fine, typical range 20-100nm for many; 500nm is high end (near Tc / cuprates). Broadly OK.")

print("\n--- 4.4  Superheavy 5g counting ---")
print("5g subshell: l=4 -> 2(2l+1)=18 electrons, 9 orbitals. Hund max unpaired = 9 (half-filled), not '6-9 around Z=124-126' as a peak:")
print("Z=121:5g1 ... Z=129:5g9 (half, max 9 unpaired) ... Z=139:5g18 full. So max unpaired at Z~129, and relativistic")
print("calculations (Fricke, Mann) put 5g/6f/7d/8p levels nearly degenerate — clean Hund filling is NOT predicted.")
print("Element 120 [Og]8s2 non-magnetic alkaline-earth-like: consistent with standard predictions. That part is fine — and standard.")

print("\n--- 5.1  Benchmarks ---")
# GPS
print("GPS: GR blueshift +45.7 us/day, SR redshift -7.2 us/day, net +38.5 us/day. Paper +38.6: CORRECT (standard).")
print("Mercury: 42.98\"/cy anomalous precession: CORRECT standard GR value.")
print("Solar deflection 1.75\": CORRECT (1.74-1.75).")
print("Lorentz invariance <1e-18: optical cavity tests reach ~1e-18 (e.g. Nagel et al 2015 ~ few e-18). Plausible/CORRECT as quoted.")
# Shapiro: no number given, can't check beyond qualitative.

print("\n--- 5.2 TEST2 null frame dragging 1e-8 rad/s ---")
print("Earth Lense-Thirring at GP-B: 39 mas/yr = ", 39e-3/206265 * (2*math.pi/ (360*3600)) , "— in rad/s:", (39e-3/3600)*(math.pi/180)/(365.25*86400))
print("GP-B measured frame-dragging 37.2±7.2 mas/yr (19% precision) — a DETECTION, not a 'null down to 1e-8 rad/s'.")
print("1e-8 rad/s = huge: Earth rotation is 7.27e-5 rad/s; 1e-8 rad/s over a year = 65 arcsec/yr. As a 'null bound' it is meaningless/vague.")
print("Tajmar claimed ~1e-8-ish anomalous couplings (2006) that were NOT replicated (Canterbury ring laser, etc. null). Paper conflates claim + nulls.")

print("\n--- 7.1  MOND numbers ---")
a0=1.2e-10
for M in [1e10*1.98847e30, 5e10*1.98847e30]:
    v=(G*M*a0)**0.25
    print(f" M_b={M/1.98847e30:.0e} Msun: v_flat=(GMa0)^1/4 = {v/1000:.0f} km/s (observed BTFR: correct relation, this IS Milgrom's law)")
print("v_flat formula is MOND's, quoted correctly. a0=1.2e-10 correct.")

print("\n--- DONE ---")

print("\n--- ADDENDUM: Scharnhorst with primary-literature prefactor ---")
# Chernodub review: dc/c = (11 pi^2/8100) alpha^2 (lamBar/d)^4
pref = 11*math.pi**2/8100 * alpha**2
print(f"prefactor 11pi^2/8100 * alpha^2 = {pref:.3e}")
for d in [1e-9, 10e-9, 1e-6]:
    print(f" d={d:g} m: dc/c = {pref*(lamC/d)**4:.3e}")
print("Paper claims Delta_K ~ -1.6e-24 at d=1nm. Primary formula gives ~1.6e-20 at 1nm;")
print("1.6e-24 is the value at d=10nm. Paper's number is off by 10^4 for its stated gap (or its gap is off by 10x).")
print("\n--- ADDENDUM: EH birefringence check ---")
for B in [2.5]:
    dn = alpha/(30*math.pi)*(B/Bcrit)**2
    print(f"Delta_n_QED = alpha/(30pi)*(B/Bcrit)^2 at B=2.5T = {dn:.3e} (PVLAS QED value 2.5e-23) MATCH")
print("PVLAS measured (12+/-17)e-23: uncertainty ~7x the QED signal -> NULL LIMIT, not a detection.")
