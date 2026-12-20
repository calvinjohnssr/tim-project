#!/usr/bin/env python3
"""
NGC 2841 fifth-force fix test — Tim Reynolds' email of Dec 19, 2026 (22:16:53 CST).

Question: can a fifth-force / subatomic / gradient-atmosphere term, added to the
framework's law, fix NGC 2841 WITHOUT breaking DDO 154 and NGC 3198 (which the
law currently passes), and without needing the void/CMB to do anything beyond
the bounds established in the missing-variable pass (item 33)?

Conventions: identical to the SPARC pass (friend-paper-run-sparc/code/sparc_run.py).
Fiducial SPARC inputs per galaxy; Upsilon_disk = 0.5, Upsilon_bulge = 0.7;
g_dagger = 1.20e-10 m/s^2. Base law = RAR (the screened law whose inversion
defined the required missing-acceleration profile in item 33); the additive
law is carried as a robustness check for candidate B1.

Candidates (parameters fit on NGC 2841 ONLY, by least squares in velocity;
the SAME parameters are then applied to DDO 154 and NGC 3198 — no retuning):
  A  Yukawa fifth force sourced by baryons, added on top of the law:
     g = g_RAR + g_Yukawa(alpha, lambda), g_Yukawa computed from the baryonic
     mass distribution by spherical shell integration (validated: lambda -> inf
     returns alpha * gbar exactly under the M_enc = Vbar^2 R / G definition).
  B  High-g activation terms in the functional family of his printed laws
     (x = gbar / g_dagger), added on top of the law:
       B1 linear excess : dg = beta * g_dag * max(x - x0, 0)
       B2 smooth switch : dg = beta * g_dag * x^2 / (1 + x^2)
       B3 sqrt switch   : dg = beta * g_dag * x^1.5 / (1 + x)
  C  The framework's own written fifth force — CDT-EFT screened condensate:
     dg = 2 * beta_tilde^2 * s(r) * gbar,  s = screening factor in [0,1];
     run unscreened (s = 1, the generous bound) and with a density-screening
     toy s = 1 / (1 + x). beta_tilde at his viable window (0.02, 0.05) and at
     his own mapped runaway boundary (0.26).
  D  DIAGNOSTIC (our construction, NOT Tim's): a switch keyed on the depth of
     the galaxy's own baryonic potential well, Phi_bar(r) = int_r^inf gbar dr
     (Keplerian tail), dg = eps * g_RAR * S(Phi_bar), S a logistic in
     log10(Phi_bar / Phi_star). Exists to identify the minimal structural
     change if A-C fail.

Metrics per galaxy: velocity RMS (km/s, headline metric of the prior passes),
chi2/N against tabulated e_Vobs, mean residual. "Keeps working" criterion
(stated in the report): RMS <= 1.25 x the base-law RMS for that galaxy AND
|mean residual| not larger than the base law's.
"""
import csv, json, math
from pathlib import Path

G_DAG = 1.20e-10
KPC = 3.0856775814913673e19
G_SI = 6.674e-11
MSUN = 1.98847e30
UPS_D, UPS_B = 0.5, 0.7
DATA = Path(__file__).parent.parent.parent / 'friend-paper-run-sparc' / 'data' / 'sparc_3gal.csv'

def load(path):
    rows = []
    for line in Path(path).read_text().splitlines():
        if not line.strip() or line.startswith('#'):
            continue
        p = line.split(',')
        rows.append(dict(gal=p[0], D=float(p[1]), R=float(p[2]), Vobs=float(p[3]),
                         eV=float(p[4]), Vgas=float(p[5]), Vdisk=float(p[6]), Vbul=float(p[7])))
    return rows

def vbar2(row):
    return row['Vgas'] * abs(row['Vgas']) + UPS_D * row['Vdisk']**2 + UPS_B * row['Vbul']**2

def g_rar(gbar):
    x = math.sqrt(gbar / G_DAG)
    return gbar / (1.0 - math.exp(-x))

def g_add(gbar):
    return gbar + math.sqrt(gbar * G_DAG)

def prep(rows):
    """Per galaxy: arrays of R_kpc, Vobs, eV, gbar (SI), plus M_enc profile."""
    gal = {}
    for name in sorted({r['gal'] for r in rows}):
        sub = [r for r in rows if r['gal'] == name]
        R = [r['R'] for r in sub]
        gbar = []
        Menc = []
        for r in sub:
            Rm = r['R'] * KPC
            gb = (vbar2(r) * 1e6) / Rm
            gbar.append(gb)
            Menc.append(gb * Rm * Rm / G_SI / MSUN)   # Vbar^2 R / G in Msun
        gal[name] = dict(R=R, Vobs=[r['Vobs'] for r in sub], eV=[r['eV'] for r in sub],
                         gbar=gbar, Menc=Menc, N=len(sub),
                         frac_above=sum(1 for g in gbar if g > G_DAG) / len(sub),
                         gbar_max=max(gbar))
    return gal

def metrics(R, Vobs, eV, g_model):
    res, chi2 = [], 0.0
    for i in range(len(R)):
        V = math.sqrt(max(g_model[i], 0.0) * R[i] * KPC) / 1e3
        res.append(V - Vobs[i])
        chi2 += ((V - Vobs[i]) / eV[i]) ** 2
    n = len(R)
    return dict(rms_kms=math.sqrt(sum(x * x for x in res) / n),
                chi2_red=chi2 / n, mean_kms=sum(res) / n,
                max_abs_kms=max(abs(x) for x in res))

# ---------- Candidate A: Yukawa via spherical shells ----------
def yukawa_g(gal_entry, alpha, lam_kpc):
    """Yukawa acceleration (SI, positive = inward magnitude) at the data radii,
    sourced by the baryonic M_enc profile, spherical approximation.
    Shell potential (thin shell radius a, mass dm, mu = 1/lambda):
      Phi(r) = -(G dm / (2 a r mu)) * B(r),  B = exp(-mu|r-a|) - exp(-mu(r+a))
    g(r) = -dPhi/dr summed over shells (analytic per-shell derivative)."""
    R = gal_entry['R']; Menc = gal_entry['Menc']
    # fine log grid of shell radii
    import bisect
    n_grid = 800
    r_lo, r_hi = R[0] * 0.25, R[-1] * 1.6
    grid = [r_lo * (r_hi / r_lo) ** (i / (n_grid - 1)) for i in range(n_grid)]
    # interpolate M_enc on the data radii (log-log), monotone-enforced
    logR = [math.log(x) for x in R]
    Menc_mono = []
    m = 0.0
    for v in Menc:
        m = max(m, v); Menc_mono.append(m)
    logM = [math.log(max(v, 1e-30)) for v in Menc_mono]
    def menc_at(r):
        lr = math.log(r)
        if lr <= logR[0]:
            return Menc_mono[0] * (r / R[0]) ** 2.5   # inner extrapolation, solid-body-ish
        if lr >= logR[-1]:
            return Menc_mono[-1]                       # no mass beyond the data
        j = bisect.bisect_right(logR, lr) - 1
        t = (lr - logR[j]) / (logR[j + 1] - logR[j])
        return math.exp(logM[j] + t * (logM[j + 1] - logM[j]))
    shells = []  # (a_kpc, dm_Msun) at cell centres
    edges = [math.sqrt(grid[i] * grid[i + 1]) for i in range(n_grid - 1)]
    prev_r, prev_m = grid[0], menc_at(grid[0])
    for i in range(n_grid - 1):
        r_out = grid[i + 1]
        m_out = menc_at(r_out)
        dm = max(m_out - prev_m, 0.0)
        if dm > 0:
            shells.append((edges[i], dm))
        prev_r, prev_m = r_out, m_out
    mu = 1.0 / (lam_kpc * KPC)          # 1/m
    out = []
    for r_kpc in R:
        r = r_kpc * KPC
        dPhidr = 0.0
        for a_kpc, dm in shells:
            a = a_kpc * KPC
            C = G_SI * dm * MSUN / (2.0 * a * mu)
            if r > a:
                B = math.exp(-mu * (r - a)) - math.exp(-mu * (r + a))
                dPhidr += C * B * (mu / r + 1.0 / r**2)
            elif r < a:
                B = math.exp(-mu * (a - r)) - math.exp(-mu * (r + a))
                dB = mu * math.exp(-mu * (a - r)) + mu * math.exp(-mu * (r + a))
                dPhidr += -C * (dB / r - B / r**2)
            else:
                continue
        # Phi increases outward for an inward pull, so dPhi/dr IS the inward
        # acceleration magnitude; alpha scales the Yukawa coupling.
        out.append(alpha * dPhidr)
    return out

# ---------- Candidate B forms ----------
def dg_B(gbar, form, beta, x0=1.0):
    x = gbar / G_DAG
    if form == 'B1':
        return beta * G_DAG * max(x - x0, 0.0)
    if form == 'B2':
        return beta * G_DAG * x * x / (1.0 + x * x)
    if form == 'B3':
        return beta * G_DAG * x**1.5 / (1.0 + x)
    raise ValueError(form)

# ---------- Candidate D: baryonic potential ----------
def phi_bar(gal_entry):
    """Phi_bar(r) = int_r^r_out gbar dr + G M_enc(r_out)/r_out  [(km/s)^2]."""
    R = gal_entry['R']; gbar = gal_entry['gbar']
    n = len(R)
    phi = [0.0] * n
    tail = gbar[-1] * R[-1] * KPC / 1e6    # Vbar^2 at r_out, (km/s)^2
    acc = tail
    phi[n - 1] = acc
    for i in range(n - 2, -1, -1):
        acc += 0.5 * (gbar[i] + gbar[i + 1]) * (R[i + 1] - R[i]) * KPC / 1e6
        phi[i] = acc
    return phi

def fit_beta_2841(gal, form, base, x0=1.0):
    """Least squares in velocity over NGC 2841 for a 1-parameter dg form."""
    e = gal['NGC2841']
    unit = [dg_B(g, form, 1.0, x0) for g in e['gbar']]
    def rms(beta):
        gm = [base(e['gbar'][i]) + beta * unit[i] for i in range(e['N'])]
        return metrics(e['R'], e['Vobs'], e['eV'], gm)['rms_kms']
    lo, hi = 0.0, 30.0
    for _ in range(200):
        m1 = lo + (hi - lo) / 3; m2 = hi - (hi - lo) / 3
        if rms(m1) < rms(m2): hi = m2
        else: lo = m1
    beta = 0.5 * (lo + hi)
    return beta, rms(beta)

def fit_alpha_2841(gal, lam):
    e = gal['NGC2841']
    unit = yukawa_g(e, 1.0, lam)
    def rms(alpha):
        gm = [g_rar(e['gbar'][i]) + alpha * unit[i] for i in range(e['N'])]
        return metrics(e['R'], e['Vobs'], e['eV'], gm)['rms_kms']
    lo, hi = 0.0, 8.0
    for _ in range(120):
        m1 = lo + (hi - lo) / 3; m2 = hi - (hi - lo) / 3
        if rms(m1) < rms(m2): hi = m2
        else: lo = m1
    a = 0.5 * (lo + hi)
    return a, rms(a)

def main():
    rows = load(DATA)
    gal = prep(rows)
    out = {'inputs': dict(Ups_d=UPS_D, Ups_b=UPS_B, g_dag=G_DAG)}
    out['galaxy_facts'] = {k: dict(N=v['N'], frac_pts_above_gdag=v['frac_above'],
                                   gbar_max_e10=v['gbar_max'] / 1e-10,
                                   Menc_out_e11=v['Menc'][-1] / 1e11)
                           for k, v in gal.items()}

    # base laws
    out['base'] = {}
    for name, e in gal.items():
        out['base'][name] = {
            'RAR': metrics(e['R'], e['Vobs'], e['eV'], [g_rar(g) for g in e['gbar']]),
            'additive': metrics(e['R'], e['Vobs'], e['eV'], [g_add(g) for g in e['gbar']]),
            'baryons': metrics(e['R'], e['Vobs'], e['eV'], list(e['gbar']))}

    # Yukawa validation: lambda huge must give alpha * gbar
    e28 = gal['NGC2841']
    val = yukawa_g(e28, 1.0, 1.0e5)
    out['yukawa_validation_lambda_to_inf'] = dict(
        max_rel_err=max(abs(val[i] - e28['gbar'][i]) / e28['gbar'][i] for i in range(e28['N'])))

    # ---- Candidate A scan ----
    A = {}
    for lam in (0.5, 1, 2, 5, 10, 20, 50, 100, 300):
        alpha, rms28 = fit_alpha_2841(gal, lam)
        row = {'alpha_fit': alpha, 'NGC2841': None}
        for name, e in gal.items():
            unit = yukawa_g(e, 1.0, lam)
            gm = [g_rar(e['gbar'][i]) + alpha * unit[i] for i in range(e['N'])]
            row[name] = metrics(e['R'], e['Vobs'], e['eV'], gm)
        A[f'lambda={lam}kpc'] = row
    out['candidate_A_yukawa'] = A

    # ---- Candidate B ----
    B = {}
    for form, x0s in (('B1', (1.0, 2.0, 3.0)), ('B2', (None,)), ('B3', (None,))):
        for x0 in x0s:
            beta, rms28 = fit_beta_2841(gal, form, g_rar, x0 or 1.0)
            key = form + (f'_x0={x0}' if x0 else '')
            row = {'beta_fit': beta}
            for name, e in gal.items():
                gm = [g_rar(e['gbar'][i]) + dg_B(e['gbar'][i], form, beta, x0 or 1.0)
                      for i in range(e['N'])]
                row[name] = metrics(e['R'], e['Vobs'], e['eV'], gm)
            B[key] = row
    # B1 on the additive base (robustness)
    beta, _ = fit_beta_2841(gal, 'B1', g_add, 1.0)
    row = {'beta_fit': beta, 'base': 'additive'}
    for name, e in gal.items():
        gm = [g_add(e['gbar'][i]) + dg_B(e['gbar'][i], 'B1', beta, 1.0) for i in range(e['N'])]
        row[name] = metrics(e['R'], e['Vobs'], e['eV'], gm)
    B['B1_on_additive_base'] = row
    out['candidate_B_highg'] = B

    # ---- Candidate C: CDT-EFT screened condensate force ----
    C = {}
    for bt in (0.02, 0.05, 0.26):
        for scr_name, scr in (('unscreened_s=1', lambda g: 1.0),
                              ('screened_s=1/(1+x)', lambda g: 1.0 / (1.0 + g / G_DAG))):
            row = {'beta_tilde': bt, 'screening': scr_name}
            for name, e in gal.items():
                gm = [g_rar(e['gbar'][i]) + 2 * bt * bt * scr(e['gbar'][i]) * e['gbar'][i]
                      for i in range(e['N'])]
                row[name] = metrics(e['R'], e['Vobs'], e['eV'], gm)
            C[f'bt={bt}_{scr_name}'] = row
    out['candidate_C_cdteft'] = C

    # ---- Candidate D diagnostic: potential-keyed switch ----
    phis = {name: phi_bar(e) for name, e in gal.items()}
    out['phi_bar_ranges_kms2'] = {name: dict(min=min(p), max=max(p)) for name, p in phis.items()}
    D = {}
    e = gal['NGC2841']
    phi28 = phis['NGC2841']
    for logstar in (3.9, 4.05, 4.2, 4.35, 4.5, 4.65):
        star = 10.0 ** logstar           # (km/s)^2
        w = 0.15                          # logistic width in dex
        def S(phi, star=star, w=w):
            return 1.0 / (1.0 + math.exp(-(math.log10(phi / star)) / w))
        unit = [g_rar(e['gbar'][i]) * S(phi28[i]) for i in range(e['N'])]
        def rms(eps):
            gm = [g_rar(e['gbar'][i]) + eps * unit[i] for i in range(e['N'])]
            return metrics(e['R'], e['Vobs'], e['eV'], gm)['rms_kms']
        lo, hi = 0.0, 3.0
        for _ in range(120):
            m1 = lo + (hi - lo) / 3; m2 = hi - (hi - lo) / 3
            if rms(m1) < rms(m2): hi = m2
            else: lo = m1
        eps = 0.5 * (lo + hi)
        row = {'Phi_star_kms2': star, 'eps_fit': eps}
        for name, ee in gal.items():
            pp = phis[name]
            gm = [g_rar(ee['gbar'][i]) * (1.0 + eps * S(pp[i])) for i in range(ee['N'])]
            row[name] = metrics(ee['R'], ee['Vobs'], ee['eV'], gm)
        D[f'logPhi*={logstar}'] = row
    out['candidate_D_potential_switch_DIAGNOSTIC'] = D

    # ---- Candidate D2 diagnostic: switch on the law's own predicted speed ----
    # V_RAR^2 = g_RAR * r is the local dynamical (virial) scale at each point.
    out['V_RAR_ranges_kms'] = {}
    for name, e in gal.items():
        vs = [math.sqrt(g_rar(e['gbar'][i]) * e['R'][i] * KPC) / 1e3 for i in range(e['N'])]
        out['V_RAR_ranges_kms'][name] = dict(min=min(vs), max=max(vs))
    D2 = {}
    for Vstar in (160.0, 180.0, 200.0, 220.0):
        def S2(g, r, Vstar=Vstar):
            V2 = g * r * KPC / 1e6
            return 1.0 / (1.0 + math.exp(-(math.sqrt(V2) - Vstar) / 12.0))
        e = gal['NGC2841']
        unit = [g_rar(e['gbar'][i]) * S2(g_rar(e['gbar'][i]), e['R'][i]) for i in range(e['N'])]
        def rms(eps):
            gm = [g_rar(e['gbar'][i]) + eps * unit[i] for i in range(e['N'])]
            return metrics(e['R'], e['Vobs'], e['eV'], gm)['rms_kms']
        lo, hi = 0.0, 3.0
        for _ in range(120):
            m1 = lo + (hi - lo) / 3; m2 = hi - (hi - lo) / 3
            if rms(m1) < rms(m2): hi = m2
            else: lo = m1
        eps = 0.5 * (lo + hi)
        row = {'V_star_kms': Vstar, 'eps_fit': eps}
        for name, ee in gal.items():
            gm = [g_rar(ee['gbar'][i]) * (1.0 + eps * S2(g_rar(ee['gbar'][i]), ee['R'][i]))
                  for i in range(ee['N'])]
            row[name] = metrics(ee['R'], ee['Vobs'], ee['eV'], gm)
        D2[f'V*={Vstar}'] = row
    out['candidate_D2_speed_switch_DIAGNOSTIC'] = D2

    # ---- Overlap diagnostic: required boost at the same gbar, different galaxies ----
    # At gbar ~ 0.06e-10 NGC 2841's outer points need +(gobs-g_RAR)/g_RAR > 0
    # while DDO 154's points at the same gbar need the opposite sign.
    ov = {}
    for name, e in gal.items():
        sel = [(e['gbar'][i], (e['Vobs'][i]**2 * 1e6 / (e['R'][i] * KPC)) / g_rar(e['gbar'][i]) - 1.0)
               for i in range(e['N']) if e['gbar'][i] < 0.10e-10]
        if sel:
            ov[name] = dict(n_pts_gbar_below_0p10e10=len(sel),
                            mean_required_boost_over_RAR=sum(s[1] for s in sel) / len(sel))
    out['overlap_required_boost_low_gbar'] = ov

    # per-point CSV for NGC 2841: base vs B1 (beta fit) vs D2 (V*=220)
    beta_B1 = out['candidate_B_highg']['B1_x0=1.0']['beta_fit']
    eps_D2 = out['candidate_D2_speed_switch_DIAGNOSTIC']['V*=220.0']['eps_fit']
    e = gal['NGC2841']
    lines = ['R_kpc,Vobs,V_RAR,V_B1,V_D2,gbar_e10']
    for i in range(e['N']):
        gb = e['gbar'][i]
        gB1 = g_rar(gb) + dg_B(gb, 'B1', beta_B1, 1.0)
        V = math.sqrt(g_rar(gb) * e['R'][i] * KPC) / 1e3
        S = 1.0 / (1.0 + math.exp(-(V - 220.0) / 12.0))
        gD2 = g_rar(gb) * (1.0 + eps_D2 * S)
        Vof = lambda g: math.sqrt(g * e['R'][i] * KPC) / 1e3
        lines.append(f"{e['R'][i]},{e['Vobs'][i]},{Vof(g_rar(gb)):.1f},{Vof(gB1):.1f},{Vof(gD2):.1f},{gb/1e-10:.3f}")
    (Path(__file__).parent.parent / 'output' / 'ngc2841_perpoint_fix.csv').write_text('\n'.join(lines) + '\n')

    print(json.dumps(out, indent=1))

if __name__ == '__main__':
    main()
