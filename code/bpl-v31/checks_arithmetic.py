#!/usr/bin/env python3
"""BPL-EFT v3.1 audit -- arithmetic checks (items 4, 6, 7, appendix).
All inputs are Tim's printed numbers or project reference values.
Outputs: output/arithmetic_results.json
"""
import json, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'output')
os.makedirs(OUT, exist_ok=True)
R = {}
deg = np.pi / 180.0

# ---------- item 4: master-coupling lock ----------
sol = {
    'CPL':  dict(aB=-0.280, mu0=0.0488, lam=0.1562, cEM=1/3, beta=0.343),
    'tanh': dict(aB=-0.190, mu0=0.0199, lam=0.0997, cEM=1/2, beta=0.296),
}
R['lock'] = {}
for k, s in sol.items():
    mu_from_lam = 2 * s['lam']**2
    Dc2 = s['aB']**2 / (2 * s['mu0'])          # D * c_s^2 implied by mu0 = aB^2/(2 D cs2)
    row = {'mu0_from_2lam2': mu_from_lam, 'mu0_printed': s['mu0'],
           'D_times_cs2_implied': Dc2}
    for cs2 in (0.52, 0.61):
        D = Dc2 / cs2
        row[f'D_if_cs2={cs2}'] = D
        row[f'alphaK_if_cs2={cs2}'] = D - 1.5 * s['aB']**2
    # implied field excursion from his beta: beta_rad = (cEM*lam/2)*Dphi
    row['Dphi_implied_by_his_beta_Mpl'] = (s['beta'] * deg) / (s['cEM'] * s['lam'] / 2)
    R['lock'][k] = row

# excursions from the open-questions computation (project record)
Dphi_nonphantom = {'CPL': 0.1081, 'tanh': 0.1105}   # refit tanh = v3.1's tanh benchmark
Dphi_formal = {'CPL': 0.4347, 'tanh': 0.4376}       # unsigned |1+w| integral, a in [0.1,1]
R['beta_from_our_excursions'] = {}
for k, s in sol.items():
    fac = s['cEM'] * s['lam'] / 2
    R['beta_from_our_excursions'][k] = {
        'beta_deg_nonphantom_excursion': fac * Dphi_nonphantom[k] / deg,
        'beta_deg_formal_unsigned_excursion': fac * Dphi_formal[k] / deg,
        'his_beta_deg': s['beta'],
        'Dphi_needed_for_reference_beta_0.277deg':
            (0.277 * deg) / fac,
    }

# ---------- item 6: empirical matrix ----------
his = {'lcdm': 14.20, 'cpl': 13.87, 'bpl': 5.94}
R['matrix'] = {}
R['matrix']['dchi2_bpl_vs_lcdm'] = his['bpl'] - his['lcdm']
R['matrix']['dAIC_bpl_vs_lcdm_k3'] = (his['bpl'] - his['lcdm']) + 2 * 3
R['matrix']['dAIC_cpl_vs_lcdm_k2'] = (his['cpl'] - his['lcdm']) + 2 * 2
R['matrix']['dAIC_bpl_vs_cpl'] = R['matrix']['dAIC_bpl_vs_lcdm_k3'] - R['matrix']['dAIC_cpl_vs_lcdm_k2']
R['matrix']['his_printed'] = {'dchi2': -8.25, 'dAIC_bpl': -2.25, 'dAIC_cpl': 3.68, 'dAIC_bpl_vs_cpl': -5.93}
# chi2_pol under his input beta = 0.30 +- 0.11
chi_pol_lcdm_his = (0.30 / 0.11) ** 2
chi_pol_bpl_cpl_his = ((0.343 - 0.30) / 0.11) ** 2
chi_pol_bpl_tanh_his = ((0.296 - 0.30) / 0.11) ** 2
R['matrix']['chi2_pol_his_input'] = {'lcdm': chi_pol_lcdm_his,
                                    'bpl_cpl_solution': chi_pol_bpl_cpl_his,
                                    'bpl_tanh_solution': chi_pol_bpl_tanh_his,
                                    'his_printed_lcdm': 7.44, 'his_printed_bpl': 0.16}
# no-birefringence concession test
nb = {'lcdm': his['lcdm'] - chi_pol_lcdm_his, 'cpl': his['cpl'] - chi_pol_lcdm_his,
      'bpl': his['bpl'] - chi_pol_bpl_cpl_his}
R['matrix']['no_birefringence'] = {'totals': nb,
    'dchi2_bpl_vs_lcdm': nb['bpl'] - nb['lcdm'],
    'dAIC_bpl_vs_lcdm_k3': (nb['bpl'] - nb['lcdm']) + 6}
# reference input beta = 0.277 +- 0.057 (ACT DR6 + Planck PR4 joint, project reference)
chi_pol_lcdm_ref = (0.277 / 0.057) ** 2
chi_pol_bpl_cpl_ref = ((0.343 - 0.277) / 0.057) ** 2
chi_pol_bpl_tanh_ref = ((0.296 - 0.277) / 0.057) ** 2
R['matrix']['chi2_pol_reference_input'] = {'lcdm': chi_pol_lcdm_ref,
    'bpl_cpl_solution': chi_pol_bpl_cpl_ref, 'bpl_tanh_solution': chi_pol_bpl_tanh_ref}
R['matrix']['totals_if_only_pol_term_swapped_to_reference'] = {
    'lcdm': his['lcdm'] - chi_pol_lcdm_his + chi_pol_lcdm_ref,
    'bpl_cpl_solution': his['bpl'] - chi_pol_bpl_cpl_his + chi_pol_bpl_cpl_ref}
# our excursions' beta under the reference measurement
R['matrix']['chi2_pol_our_excursion_beta_ref_input'] = {
    k: ((R['beta_from_our_excursions'][k]['beta_deg_nonphantom_excursion'] - 0.277) / 0.057) ** 2
    for k in sol}
# D2 stage-5 MAP components (project record, growth-run/results/stage5_*_base.json)
R['stage5_map_components'] = {
    'lcdm': {'BAO': 15.9236, 'SN': 29.1880, 'RSD': 1.4889, 'S8': 1.5310, 'total': 48.1315},
    'cpl':  {'BAO': 8.2189, 'SN': 13.7657, 'RSD': 2.0149, 'S8': 1.5585, 'total': 25.5580}}
R['matrix']['his_nonpol_totals'] = {'lcdm': his['lcdm'] - chi_pol_lcdm_his,
    'cpl': his['cpl'] - chi_pol_lcdm_his, 'bpl': his['bpl'] - chi_pol_bpl_cpl_his}

# ---------- item 7: kill gates ----------
c_kms = 299792.458
R['gates'] = {}
for h, lab in ((0.6777, 'his base h=0.6777'), (0.6736, 'Planck h=0.6736')):
    R['gates'][f'r_c_Mpc_{lab}'] = c_kms / (100 * h)
rc = c_kms / 67.77  # Mpc
Msun_pc = 2.95325e-3 / 3.085677581e16 * 1e3  # r_s(1 Msun) in pc: 2.953 km
rsun_pc = 2.95325 / 3.085677581e13  # 2.953 km in pc
def rV_pc(M_msun):
    rs = rsun_pc * M_msun
    return (rs * (rc * 1e6) ** 2) ** (1/3)
R['gates']['rV_1e12_Msun_Mpc'] = rV_pc(1e12) / 1e6
R['gates']['rV_1_Msun_pc'] = rV_pc(1.0)
AU_pc = 1.495978707e11 / 3.085677581e16
supp = (AU_pc / rV_pc(1.0)) ** 1.5
R['gates']['suppression_1AU'] = supp
for mu, lab in ((0.143, 'docA tanh mu=0.143'), (0.0488, 'v3.1 CPL mu=0.0488'),
                (0.0199, 'v3.1 tanh mu=0.0199'), (0.114, 'docA CPL mu=0.114')):
    R['gates'][f'gamma_minus_1_{lab}'] = mu * supp
R['gates']['cassini_ratio_docA'] = 2.3e-5 / (0.143 * supp)
R['gates']['LLR_ratio'] = 2.4e-11 / 1.35e-13
R['gates']['LHC_EoverLambda2'] = (13.6e3 / 1.56e19) ** 2
# horizon suppression r_s/r_c
for M, lab in ((6.5e9, 'M87* 6.5e9 Msun'), (4.3e6, 'SgrA* 4.3e6 Msun')):
    R['gates'][f'rs_over_rc_{lab}'] = (rsun_pc * M) / (rc * 1e6)
# fusion: our order-of-magnitude route
G_SI, mp, e2_4pie0 = 6.674e-11, 1.6726e-27, 2.3071e-28  # e^2/(4 pi eps0) in J m
grav_over_coul = G_SI * mp**2 / e2_4pie0
rs_proton_m = 2 * G_SI * mp / (299792458.0**2)
rc_m = rc * 1e6 * 3.085677581e16
rV_proton_m = (rs_proton_m * rc_m**2) ** (1/3)
supp_fm = (1e-15 / rV_proton_m) ** 1.5
R['gates']['fusion_route'] = {'Fgrav_over_Fcoul_protons': grav_over_coul,
    'rV_proton_m': rV_proton_m, 'screening_1fm': supp_fm,
    'product_with_mu0.0488': grav_over_coul * supp_fm * 0.0488,
    'his_printed': 1e-53}

# ---------- appendix: tidal quadrupole ----------
G = 6.674e-11; Msun_kg = 1.98892e30; Gly_m = 1e9 * 365.25 * 86400 * 299792458.0
L_H = rc_m  # horizon scale ~ c/H0
def tidal(M_msun, D_m):
    return 2 * G * M_msun * Msun_kg * L_H**2 / D_m**3 / (299792458.0**2)
R['appendix'] = {}
R['appendix']['point1_7.65e18Msun_93Gly'] = tidal(7.65e18, 93 * Gly_m)
R['appendix']['rs_point1_over_D'] = (2 * G * 7.65e18 * Msun_kg / 299792458.0**2) / (93 * Gly_m)
M2 = 2.55e54
rs2 = 2 * G * M2 * Msun_kg / 299792458.0**2
R['appendix']['point2_rs_m'] = rs2
R['appendix']['point2_rs_over_horizon'] = rs2 / L_H
D2_needed = (2 * G * M2 * Msun_kg * L_H**2 / (5.8e-7 * 299792458.0**2)) ** (1/3)
R['appendix']['point2_D_needed_for_same_tidal_m'] = D2_needed
R['appendix']['point2_D_needed_over_rs'] = D2_needed / rs2
R['appendix']['point2_tidal_at_93Gly'] = tidal(M2, 93 * Gly_m)

with open(os.path.join(OUT, 'arithmetic_results.json'), 'w') as f:
    json.dump(R, f, indent=1)
print(json.dumps(R, indent=1))
print('ARITHMETIC DONE')
