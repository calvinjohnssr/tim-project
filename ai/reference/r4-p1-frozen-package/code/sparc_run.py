#!/usr/bin/env python3
"""
SPARC stress test requested by Tim Reynolds, email "Run Sparc first" (Dec 19, 2026).
Re-runs, on the published SPARC mass models, the exact comparison Gemini's screenshots
describe: DDO 154, NGC 3198, NGC 2841; baryons only vs the two printed phonon laws.

Data: Lelli, McGaugh & Schombert 2016 (AJ 152, 157), MassModels_Lelli2016c.mrt
      (data/sparc_3gal.csv, transcribed from the published table).
Conventions (SPARC fiducial, Lelli+2016):
  Vbar^2 = Vgas*|Vgas| + Upsilon_disk * Vdisk^2 + Upsilon_bulge * Vbul^2,
  Upsilon_disk = 0.5, Upsilon_bulge = 0.7 Msun/Lsun at [3.6 micron]
  (table Vdisk/Vbul are tabulated at M/L = 1; Vgas already includes the 1.33 He factor).
  gbar = Vbar^2 / R.
Laws (g_dagger = 1.20e-10 m/s^2, the value printed in the screenshots):
  baryons : g = gbar
  additive: g = gbar + sqrt(gbar * g_dagger)                      [unscreened, screenshot law 1]
  RAR     : g = gbar / (1 - exp(-sqrt(gbar / g_dagger)))          [screened, screenshot law 2 =
             McGaugh, Lelli & Schombert 2016 fitting function, verbatim]
  BK      : g = 0.5*gbar + sqrt(0.25*gbar^2 + g_dagger*gbar)      [v4.1 regime-2 printed form:
             gbar + a_SF, a_SF = -0.5*gbar + sqrt(0.25*gbar^2 + a0*gbar)]
Model velocity V = sqrt(g * R). Zero fitted parameters anywhere:
chi2 uses the tabulated e_Vobs; chi2_red is reported as chi2 / N (stated convention).
Also reported: RMS velocity residual (km/s) and the RAR-plane scatter
RMS of log10(g_obs / g_model) over all 105 points (g_obs = Vobs^2 / R),
against the published full-SPARC observed scatter of 0.13 dex (MLS 2016).
Deep-MOND enclosed-mass ceiling at the outermost point:
  V_ceil = (Vbar^2 * R * g_dagger)^(1/4)  [= (G * M_enc * g_dagger)^(1/4), M_enc = Vbar^2 R / G].
"""
import csv, json, math
from pathlib import Path

G_DAG = 1.20e-10          # m/s^2, as printed in the screenshots
KPC = 3.0856775814913673e19  # m
UPS_D, UPS_B = 0.5, 0.7

def load(path):
    rows = []
    for line in Path(path).read_text().splitlines():
        if not line.strip() or line.startswith('#'):
            continue
        p = line.split(',')
        rows.append(dict(gal=p[0], D=float(p[1]), R=float(p[2]), Vobs=float(p[3]),
                         eV=float(p[4]), Vgas=float(p[5]), Vdisk=float(p[6]), Vbul=float(p[7])))
    return rows

def vbar2(row, upd=UPS_D, upb=UPS_B):
    return row['Vgas'] * abs(row['Vgas']) + upd * row['Vdisk']**2 + upb * row['Vbul']**2

def g_of(gbar, law):
    if law == 'baryons':
        return gbar
    if law == 'additive':
        return gbar + math.sqrt(gbar * G_DAG)
    if law == 'RAR':
        x = math.sqrt(gbar / G_DAG)
        return gbar / (1.0 - math.exp(-x))
    if law == 'BK':
        return 0.5 * gbar + math.sqrt(0.25 * gbar**2 + G_DAG * gbar)
    raise ValueError(law)

LAWS = ['baryons', 'additive', 'RAR', 'BK']

def run(rows, upd=UPS_D, upb=UPS_B):
    out = {}
    for gal in sorted({r['gal'] for r in rows}):
        sub = [r for r in rows if r['gal'] == gal]
        out[gal] = {'N': len(sub)}
        for law in LAWS:
            chi2, res, dex = 0.0, [], []
            for r in sub:
                vb2 = vbar2(r, upd, upb)
                R_m = r['R'] * KPC
                gbar = (vb2 * 1e6) / R_m            # (km/s)^2 -> (m/s)^2 over R
                g = g_of(gbar, law)
                V = math.sqrt(g * R_m) / 1e3        # km/s
                chi2 += ((V - r['Vobs']) / r['eV'])**2
                res.append(V - r['Vobs'])
                gobs = (r['Vobs'] * 1e3)**2 / R_m
                dex.append(math.log10(gobs / g))
            n = len(sub)
            out[gal][law] = dict(chi2=chi2, chi2_red=chi2 / n,
                                 rms_kms=math.sqrt(sum(x * x for x in res) / n),
                                 max_abs_kms=max(abs(x) for x in res),
                                 rar_rms_dex=math.sqrt(sum(x * x for x in dex) / n),
                                 rar_mean_dex=sum(dex) / n)
        # outermost-point enclosed-mass deep-MOND ceiling
        r = sub[-1]
        vb2 = vbar2(r, upd, upb)
        v_ceil = (vb2 * 1e6 * (r['R'] * KPC) * G_DAG) ** 0.25 / 1e3
        out[gal]['outer'] = dict(R_kpc=r['R'], Vobs=r['Vobs'], Vbar=math.sqrt(max(vb2, 0.0)),
                                 V_ceiling_enc=v_ceil)
    return out

def main():
    rows = load(Path(__file__).parent.parent / 'data' / 'sparc_3gal.csv')
    res = run(rows)
    # pooled RAR-plane scatter across all 105 points, per law
    pooled = {}
    for law in LAWS:
        dex = []
        for r in rows:
            vb2 = vbar2(r)
            R_m = r['R'] * KPC
            gbar = (vb2 * 1e6) / R_m
            g = g_of(gbar, law)
            gobs = (r['Vobs'] * 1e3)**2 / R_m
            dex.append(math.log10(gobs / g))
        pooled[law] = dict(N=len(dex), rms_dex=math.sqrt(sum(x * x for x in dex) / len(dex)),
                           mean_dex=sum(dex) / len(dex))
    res['_pooled_RAR_plane'] = pooled
    # DDO 154 baryons-only chi2_red sensitivity to Upsilon_disk (forensics on the
    # one legible screenshot number, 249.5)
    sens = {}
    for upd in (0.3, 0.5, 0.7, 1.0):
        sub = run([r for r in rows if r['gal'] == 'DDO154'], upd=upd)
        sens[f'UpsDisk={upd}'] = sub['DDO154']['baryons']['chi2_red']
    res['_DDO154_baryons_chi2red_vs_UpsDisk'] = sens
    print(json.dumps(res, indent=1))

if __name__ == '__main__':
    main()
