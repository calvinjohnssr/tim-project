#!/usr/bin/env python3
"""
NGC 2841 missing-variable inversion — Tim Reynolds' follow-up email
Dec 19, 2026 21:49:58 CST (Muse Mail id 1552694374588760; QUEUE item 33).

Tim's ask (1): "If we use the math that we do have and assume that it's correct,
where would the missing math be" — i.e. INVERT the problem. Holding the law as
run in the SPARC pass (RAR primary; Tim's additive form secondarily) fixed at
the examination's fiducial inputs (D = 14.1 Mpc, i = 74 deg, Upsilon_disk = 0.5,
Upsilon_bulge = 0.7, g_dagger = 1.20e-10 m/s^2), compute at every radius:

  dg(r)        = g_obs - g_law(g_bar)                [extra acceleration needed]
  Mextra_A(<r) = dg * r^2 / G                        [Newtonian-equivalent extra
                                                      enclosed mass, added on top
                                                      of the law's prediction]
  Mextra_B(<r) = M_req - M_bar, where M_req solves   [law-consistent extra mass:
                 g_law(G M_req / r^2) = g_obs          how much extra *source* mass
                                                      the law itself would need]

Then: profile shape diagnostics (log slopes, implied density slope), NFW fits
(a) directly to the required Mextra_A profile, (b) hybrid law+NFW in velocity
space, (c) conventional Newtonian baryons+NFW — and comparison against the
published LambdaCDM halo fits for this galaxy and the Dutton & Maccio (2014)
concentration-mass relation. Plus the environment external-field budget and the
CMB line-of-sight geometry (galactic coordinates / angular separations).
"""
import csv, json, math
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares, brentq

G_DAG = 1.20e-10
KPC = 3.0856775814913673e19
G_SI = 6.674e-11
MSUN = 1.98847e30
H0 = 70.0  # km/s/Mpc, for r200/M200 bookkeeping

SRC = Path(__file__).parent.parent.parent / 'friend-paper-run-sparc' / 'data' / 'sparc_3gal.csv'
OUT = Path(__file__).parent.parent / 'output'

def load(gal='NGC2841'):
    rows = []
    for line in SRC.read_text().splitlines():
        if not line.strip() or line.startswith('#'):
            continue
        p = line.split(',')
        if p[0] != gal:
            continue
        rows.append(dict(R=float(p[2]), Vobs=float(p[3]), eV=float(p[4]),
                         Vgas=float(p[5]), Vdisk=float(p[6]), Vbul=float(p[7])))
    return rows

def g_rar(gbar, gdag=G_DAG):
    return gbar / (1.0 - math.exp(-math.sqrt(gbar / gdag)))

def g_add(gbar, gdag=G_DAG):
    return gbar + math.sqrt(gbar * gdag)

def invert_law(gfun, gobs, gdag=G_DAG):
    """Find gbar' with gfun(gbar') = gobs (both RAR and additive are monotonic)."""
    lo, hi = 1e-16, 1e-6
    return brentq(lambda gb: gfun(gb, gdag) - gobs, lo, hi, xtol=1e-20, rtol=1e-12)

def nfw_V2(r_kpc, M200, c):
    """NFW circular velocity squared (km/s)^2 at r_kpc. M200 in M_sun."""
    r200 = (3.0 * M200 * MSUN / (4.0 * math.pi * 200.0 * rho_crit())) ** (1.0 / 3.0) / KPC  # kpc
    rs = r200 / c
    x = r_kpc / rs
    fx = math.log(1.0 + x) - x / (1.0 + x)
    fc = math.log(1.0 + c) - c / (1.0 + c)
    Menc = M200 * fx / fc
    return G_SI * Menc * MSUN / (r_kpc * KPC) / 1e6, r200, Menc

_RHOC = None
def rho_crit():
    global _RHOC
    if _RHOC is None:
        H = H0 * 1e3 / (1e6 * 3.0856775814913673e16)  # s^-1  (Mpc in m = 3.0857e22)
        H = H0 * 1000.0 / 3.0856775814913673e22
        _RHOC = 3.0 * H**2 / (8.0 * math.pi * G_SI)  # kg/m^3
    return _RHOC

def c_lcdm(M200):
    """Dutton & Maccio 2014 (Planck) c-M: log10 c = 0.905 - 0.101 log10(M200/[1e12 h^-1 Msun]), h=0.7."""
    return 10 ** (0.905 - 0.101 * math.log10(M200 / (1e12 / 0.7)))

def main():
    rows = load()
    R = {}
    pts = []
    for r in rows:
        vb2 = r['Vgas'] * abs(r['Vgas']) + 0.5 * r['Vdisk']**2 + 0.7 * r['Vbul']**2
        R_m = r['R'] * KPC
        gbar = vb2 * 1e6 / R_m
        gobs = r['Vobs']**2 * 1e6 / R_m
        Mbar = gbar * R_m**2 / G_SI / MSUN
        d = dict(R_kpc=r['R'], Vobs=r['Vobs'], eV=r['eV'], Vbar=math.sqrt(max(vb2, 0.0)),
                 gbar=gbar, gobs=gobs, Mbar_enc=Mbar)
        for name, gf in (('RAR', g_rar), ('add', g_add)):
            gpred = gf(gbar)
            Vpred = math.sqrt(gpred * R_m) / 1e3
            dg = gobs - gpred
            MA = dg * R_m**2 / G_SI / MSUN
            gbar_req = invert_law(gf, gobs)
            Mreq = gbar_req * R_m**2 / G_SI / MSUN
            d[f'V_{name}'] = Vpred
            d[f'dg_{name}_e10'] = dg / 1e-10
            d[f'gfrac_{name}'] = dg / gobs
            d[f'MextraA_{name}'] = MA
            d[f'MextraB_{name}'] = Mreq - Mbar
            d[f'Mreq_{name}'] = Mreq
        pts.append(d)
    R['n_points'] = len(pts)

    # ---- headline profile values (RAR) --------------------------------------
    def at(Rt):
        return min(pts, key=lambda p: abs(p['R_kpc'] - Rt))
    head = {}
    for Rt in (3.44, 5, 10, 20, 30, 40, 50, 63.64):
        p = at(Rt)
        head[f'{p["R_kpc"]:.2f}'] = dict(
            Vobs=p['Vobs'], V_RAR=round(p['V_RAR'], 1), dg_e10=round(p['dg_RAR_e10'], 3),
            dg_over_gobs=round(p['gfrac_RAR'], 3),
            MextraA_RAR_e11=float(f"{p['MextraA_RAR'] / 1e11:.3f}"),
            MextraB_RAR_e11=float(f"{p['MextraB_RAR'] / 1e11:.3f}"),
            Mbar_e11=float(f"{p['Mbar_enc'] / 1e11:.3f}"),
            Mdyn_e11=float(f"{(p['Vobs']**2 * 1e6 * p['R_kpc'] * KPC / G_SI / MSUN) / 1e11:.3f}"))
    R['profile_RAR'] = head
    last = pts[-1]
    R['totals_RAR'] = dict(
        R_out=last['R_kpc'],
        MextraA_out_e11=float(f"{last['MextraA_RAR'] / 1e11:.3f}"),
        MextraB_out_e11=float(f"{last['MextraB_RAR'] / 1e11:.3f}"),
        Mbar_out_e11=float(f"{last['Mbar_enc'] / 1e11:.3f}"),
        Mdyn_out_e11=float(f"{(last['Vobs']**2 * 1e6 * last['R_kpc'] * KPC / G_SI / MSUN) / 1e11:.3f}"),
        MextraA_over_Mdyn=float(f"{last['MextraA_RAR'] / (last['Vobs']**2 * 1e6 * last['R_kpc'] * KPC / G_SI / MSUN):.3f}"))
    R['totals_add'] = dict(
        MextraA_out_e11=float(f"{last['MextraA_add'] / 1e11:.3f}"),
        MextraB_out_e11=float(f"{last['MextraB_add'] / 1e11:.3f}"))

    # ---- shape diagnostics ----------------------------------------------------
    def logslope(pa, pb, key):
        return math.log(pb[key] / pa[key]) / math.log(pb['R_kpc'] / pa['R_kpc'])
    shape = {}
    for lo, hi, lab in ((3.44, 10, 'inner_3.4-10'), (10, 30, 'mid_10-30'), (30, 63.64, 'outer_30-64')):
        pa, pb = at(lo), at(hi)
        shape[lab] = dict(
            slope_MextraA_RAR=round(logslope(pa, pb, 'MextraA_RAR'), 2),
            slope_MextraB_RAR=round(logslope(pa, pb, 'MextraB_RAR'), 2),
            slope_Mbar=round(logslope(pa, pb, 'Mbar_enc'), 2))
    R['logslopes'] = shape
    # implied density slope per band: for rho ~ r^-gamma, M(<r) ~ r^(3-gamma)
    R['implied_density_gamma'] = {lab: float(f"{3.0 - s['slope_MextraA_RAR']:.2f}")
                                  for lab, s in shape.items()}
    p10 = at(10)
    R['inner_fraction'] = dict(
        MextraA_inside_10kpc_frac=float(f"{p10['MextraA_RAR'] / last['MextraA_RAR']:.3f}"),
        MextraB_inside_10kpc_frac=float(f"{p10['MextraB_RAR'] / last['MextraB_RAR']:.3f}"),
        Mbar_inside_10kpc_frac=float(f"{p10['Mbar_enc'] / last['Mbar_enc']:.3f}"))

    # ---- NFW fits ---------------------------------------------------------------
    Vobs = np.array([p['Vobs'] for p in pts])
    Vbar2 = np.array([p['Vbar']**2 for p in pts])
    VRAR2 = np.array([p['V_RAR']**2 for p in pts])
    rkpc = np.array([p['R_kpc'] for p in pts])

    def fit_nfw(base2, label):
        def resid(theta):
            logM, logc = theta
            M200, c = 10**logM, 10**logc
            out = []
            for i, r in enumerate(rkpc):
                v2h, _, _ = nfw_V2(r, M200, c)
                out.append(math.sqrt(max(base2[i] + v2h, 0.0)) - Vobs[i])
            return out
        best = None
        for gM in (11.5, 12.0, 12.5, 13.0):
            for gc in (0.5, 0.8, 1.0):
                sol = least_squares(resid, [gM, gc], bounds=([10.0, -0.5], [15.0, 1.7]))
                rms = math.sqrt(np.mean(np.array(resid(sol.x))**2))
                if best is None or rms < best[0]:
                    best = (rms, sol.x)
        rms, (logM, logc) = best
        M200, c = 10**logM, 10**logc
        _, r200, _ = nfw_V2(rkpc[0], M200, c)
        Menc_last = nfw_V2(rkpc[-1], M200, c)[2]
        return dict(label=label, M200_e12=float(f"{M200 / 1e12:.3f}"), c=float(f"{c:.2f}"),
                    c_lcdm_expected=float(f"{c_lcdm(M200):.2f}"),
                    r200_kpc=float(f"{r200:.0f}"), vel_rms=float(f"{rms:.2f}"),
                    Menc_inside_63p6kpc_e11=float(f"{Menc_last / 1e11:.3f}"))
    R['nfw_hybrid_RAR_plus_halo'] = fit_nfw(VRAR2, 'RAR + NFW (Newtonian addition)')
    R['nfw_conventional_baryons_plus_halo'] = fit_nfw(Vbar2, 'baryons + NFW (standard LCDM fit)')

    # NFW fits with concentration tied to the LambdaCDM c-M relation (Dutton & Maccio 2014)
    def fit_nfw_cM(base2):
        def resid(theta):
            M200 = 10**theta[0]
            c = c_lcdm(M200)
            return [math.sqrt(max(base2[i] + nfw_V2(r, M200, c)[0], 0.0)) - Vobs[i]
                    for i, r in enumerate(rkpc)]
        best = None
        for gM in np.arange(11.0, 13.6, 0.25):
            sol = least_squares(resid, [gM], bounds=([10.0], [15.0]))
            rms = math.sqrt(np.mean(np.array(resid(sol.x))**2))
            if best is None or rms < best[0]:
                best = (rms, sol.x)
        rms, (logM,) = best
        M200 = 10**logM
        return dict(M200_e12=float(f"{M200 / 1e12:.3f}"), c=float(f"{c_lcdm(M200):.2f}"),
                    vel_rms=float(f"{rms:.2f}"),
                    Menc_inside_63p6kpc_e11=float(f"{nfw_V2(rkpc[-1], M200, c_lcdm(M200))[2] / 1e11:.3f}"))
    R['nfw_hybrid_cM_constrained'] = fit_nfw_cM(VRAR2)
    R['nfw_conventional_cM_constrained'] = fit_nfw_cM(Vbar2)

    # published-halo comparison: Katz+2021 (arXiv:2010.06573) floated fit V200=228.6, c=6.16
    V200k, ck = 228.6, 6.16
    r200k = V200k / (10.0 * H0) * 1e3  # kpc
    M200k = (V200k * 1e3)**2 * (r200k * KPC) / G_SI / MSUN
    Menc_k = nfw_V2(63.64, M200k, ck)[2]
    # chameleon-paper table value: M_halo = 3.8e12 Msun with rs = 0.15 R200 (c = 6.7)
    Menc_ch = nfw_V2(63.64, 3.8e12, 1 / 0.15)[2]
    R['published_halos'] = dict(
        Katz2021=dict(V200=V200k, c=ck, M200_e12=float(f"{M200k / 1e12:.2f}"),
                      c_lcdm_expected=float(f"{c_lcdm(M200k):.2f}"),
                      Menc_inside_63p6kpc_e11=float(f"{Menc_k / 1e11:.3f}"),
                      note='fit floated D=15.4 Mpc, i=79.9 deg, Ups_d=0.97, Ups_b=0.86'),
        chameleon_table=dict(M200_e12=3.8, c=6.7,
                             Menc_inside_63p6kpc_e11=float(f"{Menc_ch / 1e11:.3f}"),
                             note='NFW halo mass tabulated with rs = 0.15 R200'))

    # NFW fit directly to the required MextraA profile (log-mass least squares)
    def resid_prof(theta):
        logM, logc = theta
        M200, c = 10**logM, 10**logc
        return [math.log10(max(nfw_V2(r, M200, c)[2], 1.0)) - math.log10(p['MextraA_RAR'])
                for r, p in zip(rkpc, pts)]
    best = None
    for gM in (11.5, 12.0, 12.5, 13.0):
        for gc in (0.5, 0.8, 1.0):
            sol = least_squares(resid_prof, [gM, gc], bounds=([10.0, -0.5], [15.0, 1.7]))
            ss = float(np.sum(np.array(resid_prof(sol.x))**2))
            if best is None or ss < best[0]:
                best = (ss, sol.x)
    ss, (logM, logc) = best
    R['nfw_fit_to_required_profile'] = dict(
        M200_e12=float(f"{10**logM / 1e12:.3f}"), c=float(f"{10**logc:.2f}"),
        c_lcdm_expected=float(f"{c_lcdm(10**logM):.2f}"),
        rms_dex=float(f"{math.sqrt(ss / len(pts)):.3f}"))

    # ---- environment external-field budget ------------------------------------
    # g_ext = G M / d^2 for candidate external masses (uniform-field/EFE channel)
    env = {}
    for lab, M, d_mpc in (('NGC 2681 (1e11 Msun @ 1.1 Mpc)', 1e11, 1.1),
                          ('whole NGC 2841 group baryons (2e11 @ 1 Mpc)', 2e11, 1.0),
                          ('Virgo cluster (1e15 Msun @ 20 Mpc)', 1e15, 20.0),
                          ('needed for g_ext = 0.01 gdag @ 1 Mpc (Msun)', None, 1.0),
                          ('needed for g_ext = 0.1 gdag @ 1 Mpc (Msun)', None, 1.0)):
        if M is not None:
            g = G_SI * M * MSUN / (d_mpc * 1e6 * 3.0856775814913673e16)**2
            env[lab] = dict(g_ext_e10=float(f"{g / 1e-10:.2e}"), g_over_gdag=float(f"{g / G_DAG:.2e}"))
        else:
            frac = 0.01 if '0.01' in lab else 0.1
            Mneed = frac * G_DAG * (d_mpc * 1e6 * 3.0856775814913673e16)**2 / G_SI / MSUN
            env[lab] = dict(M_needed_Msun=float(f"{Mneed:.3e}"))
    R['external_field_budget'] = env

    # ---- CMB line-of-sight geometry ---------------------------------------------
    def gal_lb(ra_deg, dec_deg):
        # standard J2000 equatorial -> galactic rotation matrix (Hipparcos/ESA)
        A = ((-0.0548755604, -0.8734370902, -0.4838350155),
             (0.4941094279, -0.4448296300, 0.7469822445),
             (-0.8676661490, -0.1980763734, 0.4559837762))
        ra, dec = math.radians(ra_deg), math.radians(dec_deg)
        v = (math.cos(dec) * math.cos(ra), math.cos(dec) * math.sin(ra), math.sin(dec))
        g = tuple(sum(A[i][j] * v[j] for j in range(3)) for i in range(3))
        l = math.degrees(math.atan2(g[1], g[0])) % 360.0
        b = math.degrees(math.asin(g[2]))
        return l, b
    def angsep(l1, b1, l2, b2):
        c = (math.sin(math.radians(b1)) * math.sin(math.radians(b2)) +
             math.cos(math.radians(b1)) * math.cos(math.radians(b2)) * math.cos(math.radians(l1 - l2)))
        return math.degrees(math.acos(max(-1.0, min(1.0, c))))
    l2841, b2841 = gal_lb(140.5125, 50.9767)  # NGC 2841: 9h22m03s +50 58 36 (Macri+2001)
    lm31, bm31 = gal_lb(10.6847, 41.2687)     # M31 validation anchor: known (121.17, -21.57)
    lsgra, bsgra = gal_lb(266.405, -28.936)   # Sgr A* validation anchor: known (359.94, -0.05)
    R['galactic_coords'] = dict(
        NGC2841=dict(l=float(f"{l2841:.1f}"), b=float(f"{b2841:.1f}")),
        M31_check=dict(l=float(f"{lm31:.2f}"), b=float(f"{bm31:.2f}"), known='(121.17, -21.57)'),
        SgrA_check=dict(l=float(f"{lsgra:.2f}"), b=float(f"{bsgra:.2f}"), known='(359.94, -0.05)'),
        sep_to_ColdSpot_209_m57=float(f"{angsep(l2841, b2841, 209, -57):.0f}"),
        sep_to_HPA_axis_205_m20=float(f"{angsep(l2841, b2841, 205, -20):.0f}"),
        sep_to_HPA_axis_225_m27=float(f"{angsep(l2841, b2841, 225, -27):.0f}"))
    # Gemini-Leo Void geometry (Elyiv+2013 void 27 via Tully+2015: centre RA~7h Dec+24,
    # D=18.4 Mpc, radius 7.5 Mpc = 24 deg on the sky)
    vra, vdec = 7 * 15.0, 24.0
    # angular separation in equatorial coords
    def eq_sep(ra1, d1, ra2, d2):
        c = (math.sin(math.radians(d1)) * math.sin(math.radians(d2)) +
             math.cos(math.radians(d1)) * math.cos(math.radians(d2)) * math.cos(math.radians(ra1 - ra2)))
        return math.degrees(math.acos(max(-1.0, min(1.0, c))))
    sep = eq_sep(140.51, 50.98, vra, vdec)
    d3 = math.sqrt(14.1**2 + 18.4**2 - 2 * 14.1 * 18.4 * math.cos(math.radians(sep)))
    R['gemini_leo_void'] = dict(centre='RA 7h, Dec +24 deg, D=18.4 Mpc, radius 7.5 Mpc (Elyiv+2013 No.27)',
                                angular_sep_deg=float(f"{sep:.1f}"), void_angular_radius_deg=24.0,
                                sep_3d_Mpc=float(f"{d3:.1f}"), sep_in_void_radii=float(f"{d3 / 7.5:.2f}"))

    # per-point CSV
    with open(OUT / 'ngc2841_missing_profile.csv', 'w', newline='') as fcsv:
        w = csv.writer(fcsv)
        w.writerow(['R_kpc', 'Vobs', 'V_RAR', 'V_add', 'gbar_e10', 'gobs_e10', 'dg_RAR_e10',
                    'Mbar_enc_e11', 'MextraA_RAR_e11', 'MextraB_RAR_e11', 'MextraA_add_e11', 'MextraB_add_e11'])
        for p in pts:
            w.writerow([p['R_kpc'], p['Vobs'], round(p['V_RAR'], 1), round(p['V_add'], 1),
                        round(p['gbar'] / 1e-10, 3), round(p['gobs'] / 1e-10, 3), round(p['dg_RAR_e10'], 3),
                        round(p['Mbar_enc'] / 1e11, 3), round(p['MextraA_RAR'] / 1e11, 3),
                        round(p['MextraB_RAR'] / 1e11, 3), round(p['MextraA_add'] / 1e11, 3),
                        round(p['MextraB_add'] / 1e11, 3)])
    (OUT / 'missing_variable.json').write_text(json.dumps(R, indent=1))
    print(json.dumps(R, indent=1))

if __name__ == '__main__':
    main()
