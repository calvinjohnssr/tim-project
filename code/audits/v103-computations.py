"""Recomputation of every checkable number in Tim Reynolds v10.3 (Dec 15, 2026)."""
import math
c0=299792458.0; G=6.67430e-11; hbar=1.054571817e-34; h=6.62607015e-34
e=1.602176634e-19; m_e=9.109383713e-31; eps0=8.8541878188e-12; mu0=1.25663706127e-6
alpha=7.2973525643e-3; Msun=1.98847e30; GeV_J=1.602176634e-10; hbarc=3.16152677e-26  # J*m

print("="*78); print("V10.3 RECOMPUTATIONS"); print("="*78)

print("\n--- S5 ladder ---")
Pplanck = c0**7/(hbar*G**2)
print(f"Planck pressure c^7/(hbar G^2) = {Pplanck:.4e} Pa  (paper P0=4.633e113, P_P=4.633e113) ratio {Pplanck/4.633e113:.4f}")
print("-> P0 IS the Planck pressure, exactly. A Planck unit, not a measured vacuum pressure.")
# QCD bag: B^(1/4)=145 MeV and 200 MeV
for b in [0.145,0.200]:
    B = (b*GeV_J)**4/(hbarc**3)  # wait: (E)^4/(hbar c)^3 gives J/m3? E in J: E^4/(hbarc)^3 has units J^4/(J^3 m^3)=J/m3 OK
    print(f" bag B^(1/4)={b*1000:.0f} MeV -> B = {B:.3e} Pa (paper B_QCD~1.000e34)")
# Nuclear Coulomb energy density Sm: u=eps0 E^2/2, E=k Z e/R^2 (surface, uniform-sphere interior differs O(1))
k=1/(4*math.pi*eps0)
for A,Z,Rfm,u_paper in [(148,62,6.063,2.84),(150,62,5.988,3.07),(152,62,5.786,3.75),(154,62,5.740,3.95)]:
    R=Rfm*1e-15; E=k*Z*e/R**2; u=eps0*E**2/2
    print(f" Sm-{A}: surface-field u_E={u:.3e} Pa = {u/1e31:.2f}e31 (paper {u_paper}e31) ratio {u/(u_paper*1e31):.2f}")
print(" (surface point-charge estimate; interior/uniform models shift O(1). Paper's u_E ladder is the right ballpark.)")
Bmag=1e11; print(f"Magnetar B=1e11 T: B^2/2mu0 = {Bmag**2/(2*mu0):.3e} Pa (paper 3.980e27) ratio {Bmag**2/(2*mu0)/3.980e27:.3f}")
Ecrit=m_e**2*c0**3/(e*hbar); print(f"P_vac,crit check: m_e^4 c^5/hbar^3 = {m_e**4*c0**5/hbar**3:.4e} (paper 1.418e24)")
print(f"mm clock step: g*1mm/c^2 = {9.80665*1e-3/c0**2:.3e} (paper +1.093e-19) ratio {9.80665e-3/c0**2/1.093e-19:.3f}")
# dark energy density: Planck rho_Lambda c^2 ~ 5.3e-10? Planck 2018: rho_de ~ 5.25e-10 J/m3? H0=67.4, OmegaL=0.685, rhoc c^2= 3H0^2 c^2/(8piG)
H0=67.4e3/3.085677581e22; rhoc=3*H0**2/(8*math.pi*G); print(f"rho_Lambda c^2 (Planck-like) = {0.685*rhoc*c0**2:.3e} J/m3 (paper 5.300e-10 Pa)")

print("\n--- S4 Regime 2: Tully-Fisher + wide binaries ---")
a0=1.2e-10; M=5e10*Msun; v=(G*M*a0)**0.25
print(f"v_flat=(GMa0)^1/4 for 5e10 Msun = {v/1000:.2f} km/s (paper 168.02) — MOND's law, arithmetic exact")
# unscreened MOND v_ratio 1.9701: at what gN? v_ratio=(a0/gN)^(1/4) in deep MOND -> gN = a0/ratio^4
print(f"Unscreened v_ratio 1.9701 implies gN = a0/1.9701^4 = {a0/1.9701**4:.3e} m/s^2 = {1.9701**-4:.3f} a0")
# EFE: with g_ext=1.8 a0, MOND+EFE boost ~ sqrt(1+...) quasi-Newtonian: expected gamma ~ 1+ (1/3)(a0/g_ext)... order 1.1-1.2 in accel -> v ~1.05-1.1 plausible
print("EFE-suppressed v_ratio 1.0489 is in the range MOND+EFE predicts (~1.05-1.19 velocity). The FORM is standard MOND+EFE phenomenology.")
print("Claimed 'Gaia DR4: 1.058 +/- 0.141': DR4 released Dec 2, 2026 — 13 days before this log. No DR4 wide-binary analysis can be established literature in 13 days; DR3 literature is SPLIT (Chae gamma_accel=1.43; Banik Newton 19sigma; 2026 reanalysis gamma=1.05).")

print("\n--- S4 Regime 1: dark energy numbers ---")
print("z_cross nonlinear 0.4960 vs CPL 0.3314: no formulas given for the 'nonlinear braiding' model -> cannot recompute. DESI DR2 w0wa CPL fits do show w crossing -1 at low z in central values (w0~-0.8, wa~-0.7..-1) — qualitative echo, numbers unverifiable as printed.")
print("mu(0)=Sigma(0)=1.0335 'zero slip': no derivation shown; cannot recompute.")

print("\n--- S4 Regime 3: PPN + dipole ---")
print("|gamma-1|=2.88e-12, |beta-1|=1.44e-12: far below Cassini (2.3e-5) and LLR bounds — consistent but unfalsifiable-by-current-data small; no derivation shown.")
print("P_dipole/P_GR=1.60e-18 for J1738+0333: scalar dipole in shift-symmetric theories is suppressed; number not derivable from anything given.")

print("\n--- S6 Sm proposal: wavelengths, frequencies, kink scaling ---")
for lab,wn,kink in [("alpha",7524.86,-92.28),("beta",8578.70,-105.20),("gamma",9410.00,-115.40)]:
    lam_nm=1e7/wn; nu=c0/(lam_nm*1e-9)
    print(f" {lab}: 1e7/{wn} = {lam_nm:.3f} nm (paper matches), nu0 = {nu/1e12:.3f} THz, kink/nu0 = {kink/(nu):.4e}")
print("Kink ratios kink/nu0 are IDENTICAL (4.091e-13) for all three lines -> kinks were generated as nu0 * 4.091e-13, i.e. a single fractional shift DeltaK=4.091e-13 was assumed.")
print("\nNow test the paper's own generating formula: DeltaK_EM = 2*u_E / M_dis^4, with the 150->152 jump Du_E = +0.68e31 Pa, M_dis=1.85 TeV.")
# Convert M_dis^4 to an energy density in Pa: (M c^2)^4 / (hbar c)^3
Mdis_J = 1.85e12*e  # 1.85 TeV in J (1 eV = e J)
Mdis4_Pa = Mdis_J**4/(hbarc**3)
print(f"M_dis^4 as energy density = {Mdis4_Pa:.3e} Pa")
for u,tag in [(0.68e31,'jump Du_E'),(3.75e31,'full u_E(152)'),(2.84e31,'full u_E(148)')]:
    dK=2*u/Mdis4_Pa
    print(f" 2*{tag}/M_dis^4 = DeltaK = {dK:.3e} -> kink on line alpha = {dK*225.590e12:.3e} Hz")
print(f"Paper needs DeltaK=4.091e-13. Formula gives ~5.6e-20 (jump) — short by a factor ~{4.091e-13/(2*0.68e31/Mdis4_Pa):.2e}.")
# What M_dis would reproduce 92.28 Hz from the jump?
need = (2*0.68e31/4.091e-13)**0.25  # in Pa^(1/4)... convert back: M^4(Pa) needed
Mneed_Pa = 2*0.68e31/4.091e-13
Mneed_J = (Mneed_Pa*(hbarc**3))**0.25
print(f"M_dis that WOULD give the printed kinks: {Mneed_J/e/1e9:.1f} GeV (paper says 1850 GeV) — off by ~{1850/(Mneed_J/e/1e9):.0f}x in mass, ~1e7 in the shift.")
print("\nFalsification-threshold check: paper says null <1.5 Hz rules out M_dis <= 5.2 TeV.")
print("Scaling kink ~ M^-4: from (1.85 TeV, 92.28 Hz), kink=1.5 Hz at M = 1.85*(92.28/1.5)^(1/4) =", 1.85*(92.28/1.5)**0.25, "TeV (paper 5.2) — internal scaling consistent GIVEN the (wrong) normalization.")
print("Significance claims: 92.28/0.5 = ", 92.28/0.5, "sigma (abstract says >130 sigma; S4 of proposal says >180 sigma for alpha: 92.28/0.5=185 — abstract and body disagree with each other).")

print("\n--- S6 Null theorem linear algebra ---")
print("M_ij = sum over 3 SM terms: M = A(3x3 transitions x K,F,G) . B(terms x 3 pairs).")
print("det(M) = det(A)det(B), generically NONZERO for 3x3. A 3x3 determinant does NOT vanish identically.")
print("Standard GKP logic: nonlinearity tests need MORE data than parameters (extra transitions/pairs give over-determined system);")
print("with exactly 3 transitions x 3 pairs and 3 SM basis functions the SM fits EXACTLY and det != 0 in general.")
print("The printed 'rank <= 3 -> zeta=0 identically' confuses rank of the 3-row basis with vanishing of a square determinant. UNSOUND as stated.")
print("Also S4 claims zeta_GKP^SM = 0.000e+00 'exact algebraic cancellation' from a SIMULATOR — a numerical code returning exactly 0.000e+00 for a determinant of measured-style inputs indicates the cancellation was imposed, not computed.")

print("\n--- S3 generation ceiling arithmetic ---")
print("Paper: modes >=3 nodes 'exceed M_dis=1.85 TeV'. No mass for ANY mode is computed anywhere in the log.")
print("Known masses: Gen3 heaviest = top 172.5 GeV = 0.093 * M_dis. A 4th radial node costing >10x the 3rd mode's mass needs a spectrum formula; none given.")
print("B_QCD ~1e34 Pa vs mode energy density: no mode energy is ever computed, so 'exceeds B_QCD' is untestable as printed.")

print("\n--- S1 benchmark count ---")
names=["Eot-Wash","MICROSCOPE","LHC Run-3","SN 1987A","NIST Sm II","Gaia DR4","LIGO O4b GW250114","EHT M87*","DESI DR2 BAO+CMB","Planck CMB"]
print(f"Paper says 'all 12 empirical benchmarks' but lists {len(names)} names: {names}")
print("'NIST Sm II' cannot be a PASSED benchmark: the Sm+ measurement is the paper's own un-run proposal (S6).")
print("\n--- DONE ---")
