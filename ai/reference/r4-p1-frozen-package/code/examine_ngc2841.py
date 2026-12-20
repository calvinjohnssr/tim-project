#!/usr/bin/env python3
"""
NGC 2841 examination — requested by Tim Reynolds, email Dec 19, 2026 21:20:59 CST
(Muse Mail id 1552656857925845; QUEUE item 31).

Recomputes the three-galaxy SPARC test's NGC 2841 failure from the same published
data and code conventions as the SPARC pass (Lelli, McGaugh & Schombert 2016 mass
models; Upsilon_disk = 0.5, Upsilon_bulge = 0.7; g_dagger = 1.20e-10 m/s^2), then
varies, one lever at a time and in the published combinations:
  - distance D        (V components scale as sqrt(D/D0), R as D/D0, Vobs fixed:
                       g_bar at fixed angular radius is distance-invariant,
                       model V scales as sqrt(D/D0))
  - inclination i     (Vobs scales as sin(i0)/sin(i), i0 = 74 deg adopted)
  - mass-to-light     (Upsilon_disk, Upsilon_bulge grids + best-fit solves)
  - g_dagger          (MLS 2016 systematic upper edge 1.44e-10)
and dissects the failure by radius and by data subset.

Literature values tested (see report for citations):
  D: 9.5 (pre-Cepheid Hubble law, Sanders 1996), 12.6 / 15.6 (Cepheid -/+ 1 sigma,
     Macri+2001 14.1 +/- 1.5), 14.1 (SPARC adopted), 15.5 (Li+2018 MCMC),
     19.3 (Sanders 1996 MOND fit), 23.0 (Bottema+2002 free-distance MOND fit),
     24.0 (I-band Tully-Fisher, Bottema+2002)
  Upsilon pairs: (0.5,0.7) SPARC fiducial; (0.81,0.93) Li+2018; (1.0,1.0); (1.0,1.4)
"""
import csv, json, math
from pathlib import Path

G_DAG = 1.20e-10
KPC = 3.0856775814913673e19
G_SI = 6.674e-11
MSUN = 1.98847e30
D0 = 14.1
I0 = 74.0  # adopted inclination, degrees

SRC = Path(__file__).parent.parent.parent / 'friend-paper-run-sparc' / 'data' / 'sparc_3gal.csv'

def load(gal):
    rows = []
    for line in SRC.read_text().splitlines():
        if not line.strip() or line.startswith('#'):
            continue
        p = line.split(',')
        if p[0] != gal:
            continue
        rows.append(dict(D=float(p[1]), R=float(p[2]), Vobs=float(p[3]), eV=float(p[4]),
                         Vgas=float(p[5]), Vdisk=float(p[6]), Vbul=float(p[7])))
    return rows

def g_of(gbar, law, gdag=G_DAG):
    if law == 'baryons':
        return gbar
    if law == 'additive':
        return gbar + math.sqrt(gbar * gdag)
    if law == 'RAR':
        x = math.sqrt(gbar / gdag)
        return gbar / (1.0 - math.exp(-x))
    if law == 'BK':
        return 0.5 * gbar + math.sqrt(0.25 * gbar**2 + gdag * gbar)
    raise ValueError(law)

LAWS = ['baryons', 'additive', 'RAR', 'BK']

def prep(rows, D=D0, inc=I0, upd=0.5, upb=0.7):
    """Return per-point dicts with rescaled R, Vbar2, Vobs under (D, i, Upsilon)."""
    f = D / D0
    sv = math.sqrt(f)
    sini = math.sin(math.radians(I0)) / math.sin(math.radians(inc))
    out = []
    for r in rows:
        vg, vd, vb = r['Vgas'] * sv, r['Vdisk'] * sv, r['Vbul'] * sv
        vb2 = vg * abs(vg) + upd * vd**2 + upb * vb**2
        out.append(dict(R=r['R'] * f, Vobs=r['Vobs'] * sini, eV=r['eV'], Vbar2=vb2))
    return out

def evaluate(pts, law, gdag=G_DAG):
    chi2, res = 0.0, []
    for p in pts:
        R_m = p['R'] * KPC
        gbar = (p['Vbar2'] * 1e6) / R_m
        V = math.sqrt(g_of(gbar, law, gdag) * R_m) / 1e3
        chi2 += ((V - p['Vobs']) / p['eV'])**2
        res.append(V - p['Vobs'])
    n = len(pts)
    return dict(rms=math.sqrt(sum(x * x for x in res) / n), chi2_red=chi2 / n,
                mean_res=sum(res) / n, max_abs=max(abs(x) for x in res))

def ceiling(p, gdag=G_DAG):
    return (p['Vbar2'] * 1e6 * (p['R'] * KPC) * gdag) ** 0.25 / 1e3

def main():
    rows = load('NGC2841')
    R = {}

    # ---- A. Failure anatomy at fiducial inputs -------------------------------
    pts = prep(rows)
    anat = []
    for p in pts:
        R_m = p['R'] * KPC
        gbar = (p['Vbar2'] * 1e6) / R_m
        row = dict(R_kpc=round(p['R'], 2), Vobs=p['Vobs'], Vbar=round(math.sqrt(max(p['Vbar2'], 0)), 1),
                   gbar_e10=round(gbar / 1e-10, 3), Vobs_over_Vbar=round(p['Vobs'] / math.sqrt(max(p['Vbar2'], 1e-9)), 3),
                   ceiling=round(ceiling(p), 1))
        for law in ('additive', 'RAR', 'BK'):
            V = math.sqrt(g_of(gbar, law) * R_m) / 1e3
            row[f'V_{law}'] = round(V, 1)
            row[f'res_{law}'] = round(V - p['Vobs'], 1)
        anat.append(row)
    R['anatomy'] = anat
    # The enclosed-mass ceiling (G M_enc g_dag)^(1/4) is a strict bound only in the
    # deep-MOND regime (gbar << g_dag); restrict its use to gbar < 0.25 g_dag.
    deep = [a for a in anat if a['gbar_e10'] < 0.30]
    R['anatomy_summary'] = dict(
        N=len(anat),
        gbar_max_e10=max(a['gbar_e10'] for a in anat),
        gbar_min_e10=min(a['gbar_e10'] for a in anat),
        n_points_gbar_above_gdag=sum(1 for a in anat if a['gbar_e10'] > 1.2),
        max_Vobs_over_Vbar=max(a['Vobs_over_Vbar'] for a in anat),
        R_at_max_ratio=[a['R_kpc'] for a in anat if a['Vobs_over_Vbar'] == max(x['Vobs_over_Vbar'] for x in anat)][0],
        n_deepMOND_points=len(deep),
        deepMOND_R_range=[deep[0]['R_kpc'], deep[-1]['R_kpc']] if deep else None,
        max_Vobs_over_ceiling_deep=round(max(a['Vobs'] / a['ceiling'] for a in deep), 3) if deep else None,
        enclosed_mass_factor_needed_outer=round((anat[-1]['Vobs'] / anat[-1]['ceiling']) ** 4, 2),
    )
    for lo, hi, lab in ((0, 10, 'R<10'), (10, 25, '10-25'), (25, 1e9, 'R>=25')):
        sub = [dict(R=p['R'], Vobs=p['Vobs'], eV=p['eV'], Vbar2=p['Vbar2']) for p in pts if lo <= p['R'] < hi]
        R.setdefault('radial_bands', {})[lab] = {law: evaluate(sub, law) for law in LAWS}

    # ---- B. Distance ----------------------------------------------------------
    dists = {}
    for D in (9.5, 12.6, 14.1, 15.5, 15.6, 19.3, 23.0, 24.0):
        pp = prep(rows, D=D)
        dists[str(D)] = dict(
            per_law={law: evaluate(pp, law) for law in LAWS},
            outer_ceiling=round(ceiling(pp[-1]), 1),
            outer_V_RAR=round(anat and math.sqrt(g_of(((pp[-1]['Vbar2'] * 1e6) / (pp[-1]['R'] * KPC)), 'RAR') * (pp[-1]['R'] * KPC)) / 1e3, 1),
            outer_Vobs=pp[-1]['Vobs'])
    R['distance'] = dists
    # D needed: RAR prediction at outer point == Vobs (bisection)
    def outer_rar(D):
        pp = prep(rows, D=D)
        p = pp[-1]
        gbar = (p['Vbar2'] * 1e6) / (p['R'] * KPC)
        return math.sqrt(g_of(gbar, 'RAR') * (p['R'] * KPC)) / 1e3
    lo, hi = 5.0, 60.0
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if outer_rar(mid) < rows[-1]['Vobs']:
            lo = mid
        else:
            hi = mid
    R['D_needed_outer_RAR'] = round(0.5 * (lo + hi), 2)
    # D minimising RAR RMS
    best = min(((evaluate(prep(rows, D=d), 'RAR')['rms'], d) for d in [8 + 0.25 * k for k in range(97)]))
    R['D_best_RAR_rms'] = dict(D=best[1], rms=round(best[0], 2))

    # ---- C. Inclination --------------------------------------------------------
    incs = {}
    for inc in (68.0, 71.0, 74.0, 77.0, 80.0):
        pp = prep(rows, inc=inc)
        incs[str(inc)] = {law: evaluate(pp, law) for law in LAWS}
    R['inclination'] = incs

    # ---- D. Mass-to-light ------------------------------------------------------
    ups = {}
    for upd, upb in ((0.5, 0.7), (0.6, 0.84), (0.7, 0.98), (0.81, 0.93), (0.8, 1.0), (1.0, 1.0), (1.0, 1.4)):
        pp = prep(rows, upd=upd, upb=upb)
        ups[f'{upd}/{upb}'] = dict(per_law={law: evaluate(pp, law) for law in LAWS},
                                   outer_ceiling=round(ceiling(pp[-1]), 1))
    R['upsilon'] = ups
    # 2-parameter grid search, RAR RMS
    best = (1e9, None, None)
    ud = 0.30
    while ud <= 1.601:
        ub = 0.30
        while ub <= 2.001:
            r = evaluate(prep(rows, upd=round(ud, 2), upb=round(ub, 2)), 'RAR')['rms']
            if r < best[0]:
                best = (r, round(ud, 2), round(ub, 2))
            ub += 0.05
        ud += 0.05
    R['bestfit_Ups_RAR'] = dict(rms=round(best[0], 2), Ups_disk=best[1], Ups_bulge=best[2],
                                chi2_red=evaluate(prep(rows, upd=best[1], upb=best[2]), 'RAR')['chi2_red'])
    # common scale factor s on (0.5, 0.7) needed for outer ceiling == Vobs
    def ceil_s(s):
        return ceiling(prep(rows, upd=0.5 * s, upb=0.7 * s)[-1])
    lo, hi = 1.0, 12.0
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if ceil_s(mid) < rows[-1]['Vobs']:
            lo = mid
        else:
            hi = mid
    s = 0.5 * (lo + hi)
    R['Ups_scale_needed_ceiling'] = dict(scale=round(s, 2), Ups_disk=round(0.5 * s, 2), Ups_bulge=round(0.7 * s, 2))

    # ---- E. Li+2018 combined point ---------------------------------------------
    pp = prep(rows, D=15.5, upd=0.81, upb=0.93)
    R['Li2018_point'] = dict(per_law={law: evaluate(pp, law) for law in LAWS},
                             outer_ceiling=round(ceiling(pp[-1]), 1))

    # ---- F. Data subsets (fiducial) ----------------------------------------------
    subs = {}
    idx = list(range(len(pts)))
    for lab, sel in (('all', idx), ('drop_first3', idx[3:]), ('drop_last1', idx[:-1]),
                     ('outer10', idx[-10:]), ('inner_half', [k for k in idx if pts[k]['R'] < 25]),
                     ('outer_half', [k for k in idx if pts[k]['R'] >= 25])):
        sub = [pts[k] for k in sel]
        subs[lab] = {law: evaluate(sub, law) for law in LAWS}
    R['subsets'] = subs

    # ---- G. g_dagger systematic edge ----------------------------------------------
    pp = prep(rows)
    R['gdag_144'] = dict(per_law={law: evaluate(pp, law, gdag=1.44e-10) for law in LAWS},
                         outer_ceiling=round(ceiling(pp[-1], gdag=1.44e-10), 1))

    # ---- H. Regime comparison across the three galaxies ------------------------------
    reg = {}
    for gal in ('DDO154', 'NGC3198', 'NGC2841'):
        grows = load(gal)
        gp = prep(grows) if gal == 'NGC2841' else None
        # prep() assumes D0=14.1 rescaling base; for the other galaxies use their own D column
        out = []
        for r in grows:
            vb2 = r['Vgas'] * abs(r['Vgas']) + 0.5 * r['Vdisk']**2 + 0.7 * r['Vbul']**2
            out.append((r['R'], vb2))
        gbars = [(vb2 * 1e6) / (Rr * KPC) / 1e-10 for Rr, vb2 in out]
        Rr, vb2 = out[-1]
        Menc = (vb2 * 1e6) * (Rr * KPC) / G_SI / MSUN
        reg[gal] = dict(N=len(out), gbar_max_e10=round(max(gbars), 3),
                        frac_points_above_gdag=round(sum(1 for g in gbars if g > 1.2) / len(gbars), 2),
                        M_enc_outer_Msun=float(f'{Menc:.3e}'), R_outer_kpc=Rr)
    R['regime'] = reg

    # ---- E2. Scenario summary table -------------------------------------------------
    scen = {}
    for lab, kw in (('fiducial', dict()), ('D15.5_only', dict(D=15.5)),
                    ('Ups_Li_only', dict(upd=0.81, upb=0.93)),
                    ('Li2018_combined', dict(D=15.5, upd=0.81, upb=0.93)),
                    ('D19.3_only', dict(D=19.3)), ('D23_only', dict(D=23.0)),
                    ('Ups_1.0_1.0_only', dict(upd=1.0, upb=1.0)),
                    ('bestfit_Ups', dict(upd=1.10, upb=0.90))):
        pp = prep(rows, **kw)
        p = pp[-1]
        gbar_o = (p['Vbar2'] * 1e6) / (p['R'] * KPC)
        scen[lab] = dict(
            RAR_rms=round(evaluate(pp, 'RAR')['rms'], 1), BK_rms=round(evaluate(pp, 'BK')['rms'], 1),
            add_rms=round(evaluate(pp, 'additive')['rms'], 1),
            RAR_chi2red=round(evaluate(pp, 'RAR')['chi2_red'], 2),
            outer_res_RAR=round(math.sqrt(g_of(gbar_o, 'RAR') * (p['R'] * KPC)) / 1e3 - p['Vobs'], 1),
            outer_ceiling=round(ceiling(p), 1))
    R['scenarios'] = scen

    # per-point CSV for the report
    import io
    buf = io.StringIO()
    w = csv.writer(buf)
    w.writerow(['R_kpc', 'Vobs', 'eV', 'Vbar', 'gbar_e10', 'V_additive', 'V_RAR', 'V_BK',
                'res_RAR', 'ceiling_deepMOND_only'])
    for a, p in zip(anat, pts):
        w.writerow([a['R_kpc'], a['Vobs'], p['eV'], a['Vbar'], a['gbar_e10'], a['V_additive'],
                    a['V_RAR'], a['V_BK'], a['res_RAR'],
                    a['ceiling'] if a['gbar_e10'] < 0.30 else ''])
    (Path(__file__).parent.parent / 'output' / 'ngc2841_perpoint.csv').write_text(buf.getvalue())

    out_path = Path(__file__).parent.parent / 'output' / 'ngc2841_examination.json'
    out_path.write_text(json.dumps(R, indent=1))
    print(json.dumps({k: R[k] for k in ('anatomy_summary', 'D_needed_outer_RAR', 'D_best_RAR_rms',
                                        'bestfit_Ups_RAR', 'Ups_scale_needed_ceiling', 'regime')}, indent=1))

if __name__ == '__main__':
    main()
