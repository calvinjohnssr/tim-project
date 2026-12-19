#!/usr/bin/env python3
"""BPL-EFT v4.1 audit -- arithmetic checks.

Items: Lambda_3 scale; Solar-System kill-gate table (g_N, F_SF, a_SF, a_KGB,
|gamma-1|); SPARC two-point claims vs his own formula + deep-MOND ceiling;
beta_pol arithmetic + excursion recompute at v4.1's floated base; Section 5
table sums / dAIC / hi_class block internal consistency; pressure ladder;
(E/Lambda)^2; origins tidal routes + mass budget.
All inputs are Tim's printed numbers or project reference values.
Outputs: output/arithmetic_results.json
"""
import json, os
import numpy as np
from scipy.integrate import cumulative_trapezoid

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'output')
os.makedirs(OUT, exist_ok=True)
R = {}
deg = np.pi / 180.0
G = 6.674e-11; c = 299792458.0; Msun = 1.98892e30
pc = 3.085677581e16; AU = 1.495978707e11; kpc = 1e3 * pc
ly = 365.25 * 86400 * c

# ---------------- Lambda_3 ----------------
Mpl_GeV = 2.435e18
H0_s = 67.77 * 1e3 / (1e6 * pc)          # his base h = 0.6777
hbar_GeV_s = 6.582119569e-25
H0_GeV = H0_s * hbar_GeV_s
Lam3_GeV = (Mpl_GeV * H0_GeV**2) ** (1/3)
R['Lambda3'] = {'value_GeV': Lam3_GeV, 'value_eV': Lam3_GeV * 1e9,
                'note': '(M_Pl H0^2)^(1/3) at h=0.6777, reduced M_Pl'}

# ---------------- Solar System table ----------------
# r_V for the Sun from v3.1-verified formula r_V = (r_s r_c^2)^(1/3), r_c = c/H0
rc_Mpc = (c / 1e3) / (100 * 0.6777)
rc_m = rc_Mpc * 1e6 * pc
rs_sun = 2 * G * Msun / c**2
rV_sun_m = (rs_sun * rc_m**2) ** (1/3)
R['solar'] = {'r_c_Mpc': rc_Mpc, 'rV_sun_pc': rV_sun_m / pc}
gcrit = 1.0e-6; a0 = 1.20e-10; mu0 = 0.0488
gN_1AU = G * Msun / AU**2
his_solar = {  # name: (r_AU, his g_N, his a_SF, his a_KGB, his |gamma-1|)
    'Earth':   (1.0,  5.93e-3, 0.00,     2.26e-15, 3.81e-13),
    'Saturn':  (9.5,  6.57e-5, 0.00,     7.32e-16, 1.11e-11),
    'Neptune': (30.0, 6.59e-6, 1.67e-29, 4.12e-16, 6.25e-11),
    'Pluto':   (40.0, 3.71e-6, 1.30e-16, 3.57e-16, 1.31e-10),
}
rows = {}
for name, (rAU, hg, hsf, hkgb, hgam) in his_solar.items():
    r = rAU * AU
    gN = G * Msun / r**2
    F = np.exp(-(gN / gcrit) ** 2)
    aSF_raw = -0.5 * gN + np.sqrt(0.25 * gN**2 + a0 * gN)   # his phonon formula at g_bar = g_N
    aSF = F * aSF_raw
    aKGB = mu0 * gN * (r / rV_sun_m) ** 1.5
    gam = (aSF + aKGB) / gN
    rows[name] = {'r_AU': rAU, 'gN_ours': gN, 'gN_his': hg,
                  'exp_suppression_factor': float(F),
                  'aSF_unsuppressed': float(aSF_raw), 'aSF_ours': float(aSF),
                  'aSF_his': hsf, 'aKGB_ours': float(aKGB), 'aKGB_his': hkgb,
                  'gamma_minus_1_ours': float(gam), 'gamma_minus_1_his': hgam}
R['solar']['rows'] = rows
R['solar']['saturn_margin_vs_1e-14'] = 1e-14 / rows['Saturn']['aKGB_ours']
R['solar']['gcrit_over_typical_inner_galaxy_2.86e-10'] = gcrit / 2.86e-10
R['solar']['radius_where_gN_equals_gcrit_AU'] = float(np.sqrt(G * Msun / gcrit) / AU)
R['solar']['cassini_bound_gamma'] = 2.3e-5   # Bertotti et al. 2003 sigma

# ---------------- SPARC two-point claims ----------------
def sparc(Mb_msun, r_kpc, his_vN, his_vBPL):
    M = Mb_msun * Msun; r = r_kpc * kpc
    vN = np.sqrt(G * M / r)
    gbar = G * M / r**2
    aSF = -0.5 * gbar + np.sqrt(0.25 * gbar**2 + a0 * gbar)
    vBPL = np.sqrt(aSF * r)
    vDM = (G * M * a0) ** 0.25                     # deep-MOND ceiling
    M_needed = (his_vBPL * 1e3) ** 4 / (G * a0) / Msun  # mass whose ceiling = his v
    return {'vN_ours_kms': vN / 1e3, 'vN_his': his_vN, 'gbar': float(gbar),
            'vBPL_from_his_formula_kms': vBPL / 1e3, 'vBPL_his': his_vBPL,
            'deepMOND_ceiling_kms': vDM / 1e3,
            'mass_needed_for_his_v_Msun': float(M_needed),
            'mass_ratio_needed_over_stated': float(M_needed / Mb_msun)}
R['sparc'] = {
    'NGC6503_class': sparc(1.7e10, 20.0, 60.5, 135.6),
    'DDO154_class':  sparc(3.5e8, 7.0, 14.6, 49.6),
}

# ---------------- beta_pol ----------------
lam = 0.1562; cEM41 = 0.143
fac41 = cEM41 * lam / 2
R['beta'] = {
    'v41_factor_cEM_lam_over_2': fac41,
    'beta_deg_from_Dphi_0.4339': fac41 * 0.4339 / deg,
    'beta_deg_from_canonical_nonphantom_0.1081': fac41 * 0.1081 / deg,
    'Dphi_implied_by_beta_0.277_at_v41_couplings': 0.277 * deg / fac41,
    'v31_CPL_factor_for_compare': (1/3) * lam / 2,
    'v31_beta_at_Dphi_0.4339_deg': (1/3) * lam / 2 * 0.4339 / deg,
}
# excursion recompute at v4.1's floated base (hi_class block):
# h=0.6656, omb=0.02211, omcdm=0.12133, OmDE0(expansion_smg)=0.701008, CPL w0=-0.838 wa=-0.620
h41 = 0.6656; omb = 0.02211; omcdm = 0.12133
om_nu = 0.000644   # omega_nu for sum m_nu = 0.06 eV (project convention)
Om_m0_41 = (omb + omcdm + om_nu) / h41**2
Om_DE0_41 = 0.701008
resid = 1.0 - Om_m0_41 - Om_DE0_41 - (0.000245 / h41**2)  # radiation ~2.45e-4 in omega? use Om_r below
Om_r0_41 = 4.2e-5
resid = 1.0 - Om_m0_41 - Om_DE0_41 - Om_r0_41
def X_cpl(a):
    w0, wa = -0.838, -0.620
    return a ** (-3 * (1 + w0 + wa)) * np.exp(3 * wa * (a - 1))
def w_cpl(a):
    return -0.838 - 0.620 * (1 - a)
a = np.logspace(-3, 0, 40000)
X = X_cpl(a)
E2 = Om_m0_41 * a**-3 + Om_r0_41 * a**-4 + Om_DE0_41 * X + resid
OmDE = (Om_DE0_41 * X + resid) / E2
ac = 1 - 0.162 / 0.620
exc = {}
for lo, lab in ((0.1, 'a>=0.1'), (0.001, 'a>=0.001')):
    m = a >= lo
    exc[f'unsigned_{lab}'] = float(np.trapezoid(
        np.sqrt(3 * np.abs(1 + w_cpl(a[m])) * OmDE[m]), np.log(a[m])))
m = a >= ac
exc['canonical_nonphantom_ac_to_1'] = float(np.trapezoid(
    np.sqrt(np.clip(3 * (1 + w_cpl(a[m])) * OmDE[m], 0, None)), np.log(a[m])))
exc['a_c_CPL'] = ac
exc['base'] = {'Om_m0_with_nu': Om_m0_41, 'Om_m0_no_nu': (omb + omcdm) / h41**2,
               'closure_residual': resid, 'Om_DE_from_1_minus_Om_m_no_nu': 1 - (omb + omcdm) / h41**2 - Om_r0_41}
R['excursion_v41base'] = exc
R['beta']['beta_deg_if_unsigned_excursion_ours'] = fac41 * exc['unsigned_a>=0.1'] / deg

# ---------------- Section 5 table ----------------
tab = {'LCDM':      dict(k=0, blocks=[1.31, 25.26, 2.69, 4.57], tot=33.86, dAIC=0.00),
       'w0waCDM':   dict(k=2, blocks=[1.42, 17.29, 2.75, 2.87], tot=24.36, dAIC=-5.50),
       'BPL_k3':    dict(k=3, blocks=[0.89, 16.37, 2.17, 2.50], tot=21.92, dAIC=-5.94),
       'BPL_k2star': dict(k=2, blocks=[0.89, 16.37, 2.17, 2.50], tot=21.92, dAIC=-7.94)}
tt = {}
base = tab['LCDM']['tot'] + 2 * 0
for k, v in tab.items():
    s = sum(v['blocks'])
    tt[k] = {'block_sum': s, 'printed_total': v['tot'], 'sum_minus_printed': s - v['tot'],
             'dAIC_recomputed': (v['tot'] + 2 * v['k']) - base, 'dAIC_printed': v['dAIC']}
R['table5'] = tt
R['table5']['dAIC_BPL_k4_for_compare'] = (21.92 + 2 * 4) - base
R['table5']['his_S8_values'] = {'LCDM': 0.7830, 'CPL': 0.7882, 'BPL': 0.7897}
R['table5']['his_Om_m'] = {'LCDM': 0.3260, 'CPL': 0.3270, 'BPL': 0.3247}

# ---------------- pressure ladder ----------------
R['ladder'] = {'orders_void_to_QCD': float(np.log10(9.29e33 / 5.36e-10)),
               'rhoDE_c2_Pa_Planck18': 5.3e-10,
               'QCD_bag_B_MeV_per_fm3_equiv_Pa': 57 * 1.602e-13 / 1e-45}  # ~9.1e33 Pa

# ---------------- origins ----------------
def tidal_v31route(M_msun, D_Gly):
    """v3.1 audit route: dPhi/c^2 ~ 2 G M L_H^2 / D^3, L_H = c/H0 (h=0.6777), D = full separation."""
    return 2 * G * M_msun * Msun * rc_m**2 / (D_Gly * 1e9 * ly)**3 / c**2
def tidal_midpoint(M_msun, D_Gly, L_Gly):
    """Each parent at D/2 from midpoint; lever arm L; both parents add along the axis."""
    d = D_Gly / 2 * 1e9 * ly
    return 2 * (G * M_msun * Msun / d**3) * (L_Gly * 1e9 * ly)**2 / c**2
M1 = 7.65e18; D = 93.0
R['origins'] = {
    'point1_v31route': tidal_v31route(M1, D),
    'point1_midpoint_L_eq_HubbleRadius_14.4Gly': tidal_midpoint(M1, D, 14.4),
    'point1_midpoint_L_eq_pocketRadius_46.5Gly': tidal_midpoint(M1, D, 46.5),
    'rs_point1_m': 2 * G * M1 * Msun / c**2,
    'rs_over_separation': (2 * G * M1 * Msun / c**2) / (D * 1e9 * ly),
    'M_saturating_1e-5_v31route_Msun': 1e-5 / tidal_v31route(1.0, D),
    'M_saturating_1e-5_midpoint_pocket_Msun': 1e-5 / tidal_midpoint(1.0, D, 46.5),
    'pocket_mass_energy_Msun': 3.0e54 / 1.98892e30 * 1.98892e30 / Msun,  # ~3e54 kg in Msun
    'pocket_over_parent_mass': (3.0e54) / (M1 * Msun),
    'point2_retired_check_rs_over_horizon': (2 * G * 2.55e54 * Msun / c**2) / rc_m,
}
R['origins']['pocket_mass_Msun'] = 3.0e54 / Msun

with open(os.path.join(OUT, 'arithmetic_results.json'), 'w') as f:
    json.dump(R, f, indent=1)
print(json.dumps(R, indent=1))
print('ARITHMETIC DONE')
