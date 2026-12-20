#!/usr/bin/env python3
"""Independent recomputation of the textbook/arithmetic claims in
Tim's v23.2 verification PDF (magnetic-force table) and v23.4 summary
(beta, CAST margin, healing lengths, origins Rs, closure arithmetic).
All constants CODATA/SI exact where applicable."""
import json
from math import pi, sqrt

e = 1.602176634e-19      # C (exact)
c = 299792458.0          # m/s (exact)
hbar = 1.054571817e-34   # J s
m_e = 9.1093837015e-31   # kg
m_mu = 1.883531627e-28   # kg
m_p = 1.67262192369e-27  # kg
G = 6.67430e-11
Msun = 1.98847e30        # kg
Mpl_red_GeV = 2.435e18   # reduced Planck mass, GeV
out = {}

# ---------- 1. Muon g-2 ring ----------
B = 1.45
F = e * c * B
out['g2_F_L_N'] = F                                  # his 6.97e-11
p_SI = 3.09e9 * e / c                                # 3.09 GeV/c in kg m/s
r = p_SI / (e * B)
out['g2_ring_radius_m'] = r                          # his 7.11
a_mu = 0.00116592090
omega_a = a_mu * e * B / m_mu
out['g2_omega_a_rad_s'] = omega_a                    # his 1.439e6
gamma = 29.3
v = c * sqrt(1 - 1/gamma**2)
a_c = v**2 / r
out['g2_a_c_m_s2'] = a_c                             # his 1.24e16
out['g2_a_c_in_g'] = a_c / 9.80665                   # his 1.26e15 g
tau0_mu = 2.1969811e-6
out['g2_tau_dilated_us'] = gamma * tau0_mu * 1e6     # his 64.4

# ---------- 2. LHC dipoles ----------
B_lhc = 8.33
out['lhc_F_L_N'] = e * c * B_lhc                     # his 4.00e-10
Bc_e = m_e**2 * c**2 / (e * hbar)                    # Schwinger field in tesla (= E_c/c)
Bc_mu = Bc_e * (m_mu / m_e)**2
Bc_p = Bc_e * (m_p / m_e)**2
out['Bc_electron_T'] = Bc_e                          # his 4.414e9
out['Bc_muon_T'] = Bc_mu                             # his 1.89e14
out['Bc_proton_T'] = Bc_p
out['lhc_B_over_Bc_electron'] = B_lhc / Bc_e         # his 1.89e-9 (labelled in proton row)
out['lhc_B_over_Bc_proton'] = B_lhc / Bc_p

# ---------- 3. v23.4 birefringence ----------
cEM, dphi = 0.0353, 0.2739
beta_deg = (cEM * dphi / 2.0) * 180.0 / pi
out['beta_deg'] = beta_deg                           # his 0.277
g_phigamma = cEM / Mpl_red_GeV
out['g_phigamma_GeV^-1'] = g_phigamma                # his 1.45e-20
out['CAST_margin'] = 6.6e-11 / g_phigamma            # his 4.55e9

# ---------- 4. Healing lengths ----------
def mass_eV(xi, cs):
    m_kg = hbar / (sqrt(2) * xi * cs)
    return m_kg / 1.78266192e-36
out['heal_bohr_c'] = mass_eV(5.29e-11, c)            # his 2.64 keV
out['heal_bohr_100kms'] = mass_eV(5.29e-11, 1.0e5)   # his 7.91 MeV
out['heal_proton_c'] = mass_eV(8.41e-16, c)          # his 166 MeV
out['heal_proton_100kms'] = mass_eV(8.41e-16, 1.0e5) # his 497 GeV

# ---------- 5. Origins Rs ----------
def Rs_Gly(M_msun):
    Rs_m = 2 * G * M_msun * Msun / c**2
    return Rs_m / 9.4607e24                          # 1 Gly in m
out['Rs_2.55e54_Gly'] = Rs_Gly(2.55e54)              # his D ~ 2 Rs ~ 1.59e33 Gly
out['Rs_7.65e18_Gly'] = Rs_Gly(7.65e18)

# ---------- 6. Closure arithmetic ----------
# v23.2 block A (BPL-EFT v4.1 patch): h=0.6656, wb=0.02211, wc=0.12133, first smg entry 0.674771
h = 0.6656
Om_A = (0.02211 + 0.12133) / h**2
out['blockA_Omega_m'] = Om_A                         # checklist item 2 says 0.3247
out['blockA_sum_with_0.674771'] = Om_A + 0.674771    # claims exactly 1.000000
out['blockA_Omega_DE_needed'] = 1.0 - Om_A
# v23.4 locked set: h=0.701, wb=0.02282, wc=0.1224, m_ncdm=0.06
h = 0.701
om_nu = 0.06 / 93.14
out['v234_Omega_m_no_nu'] = (0.02282 + 0.1224) / h**2
out['v234_Omega_m_with_nu'] = (0.02282 + 0.1224 + om_nu) / h**2  # his 0.2965
# v23.2 block B: m_B = sqrt(2 lambda_B) * M_B ?
out['blockB_mB_check'] = sqrt(2 * 1.0) * 2.435e15    # his 3.444e15 GeV

# ---------- 7. Sweep-table internal checks ----------
# sigma distances of the claimed v4.1 exclusion
out['S8_0.8623_vs_DESY6_sigma'] = (0.8623 - 0.789) / 0.012
out['S8_0.8623_vs_Planck_sigma'] = (0.8623 - 0.832) / 0.013

print(json.dumps(out, indent=1))
with open('/home/hatch/workspace/friend-paper-v232-v234/output/checks_arithmetic.json', 'w') as f:
    json.dump(out, f, indent=1)
