#!/usr/bin/env python3
"""Corrected-.ini CLASS runs for Part 1(e).

Closure logic, stated in the report:
  * Removing `Omega_Lambda = 0` while leaving Omega_fld = 0.7025 does NOT
    remove the residue: CLASS then derives Omega_Lambda = -0.001492245
    as the closure remainder (verified in the Boltzmann run).
  * A genuinely closure-corrected CPL file therefore also sets
    Omega_fld to the flat-closure remainder at the chosen base:
    supplied base: 0.7010077549617296; Planck base: solved iteratively
    below (guess + derived Omega_Lambda, one iteration is exact).
  * The LCDM partners use a true cosmological constant whose density is
    the same flat-closure remainder at the same base (line omitted in
    the .ini; CLASS derives and reports it).
Only h and omega_cdm change at the Planck-anchored base; omega_b,
T_cmb, N_ur, N_ncdm, m_ncdm, A_s, n_s, tau_reio are unchanged.
"""
import json, os, re
import numpy as np
from classy import Class

HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.join(HERE,'..'); INI=os.path.join(ROOT,'ini'); OUT=os.path.join(ROOT,'output'); os.makedirs(INI,exist_ok=True); os.makedirs(OUT,exist_ok=True)
COMMON="""T_cmb = 2.7255
N_ur = 2.0328
N_ncdm = 1
m_ncdm = 0.06
A_s = 2.10e-9
n_s = 0.9649
tau_reio = 0.0544
output = tCl, pCl, lCl, mPk
lensing = yes
l_max_scalars = 2500
P_k_max_h/Mpc = 1.0
z_pk = 0.0, 0.30, 0.51, 0.70, 1.00, 1.50
"""
def write_ini(name, lines):
    path=os.path.join(INI,name)
    with open(path,'w') as f: f.write(lines)
    return path
def parse_ini(path):
    p={}
    for raw in open(path):
        line=raw.split('#')[0].strip()
        if not line or '=' not in line: continue
        k,v=[s.strip() for s in line.split('=',1)]
        if k in ('root','write_background','write_thermodynamics','z_pk'): continue
        try: p[k]=float(v) if re.fullmatch(r'[-+0-9.eE]+',v) else int(v)
        except Exception: p[k]=v
    p['z_max_pk']=1.6
    return p
def run_ini(path):
    p=parse_ini(path); c=Class(); c.set(p); c.compute()
    d=c.get_current_derived_parameters(['100*theta_s','Omega_m','Omega_Lambda'])
    bg=c.get_background(); i=int(np.argmin(np.abs(bg['z'])))
    fld=float(bg['(.)rho_fld'][i]/bg['(.)rho_crit'][i]) if '(.)rho_fld' in bg else 0.0
    lam=float(bg['(.)rho_lambda'][i]/bg['(.)rho_crit'][i]) if '(.)rho_lambda' in bg else 0.0
    out={'ini':os.path.basename(path),'100theta_s':float(d['100*theta_s']),'Omega_m':float(d['Omega_m']),'Omega_Lambda_derived':float(d['Omega_Lambda']),'Omega_k':float(c.Omega_k()),'sigma8':float(c.sigma8()),'rho_fld_over_rhoc_z0':fld,'rho_lambda_over_rhoc_z0':lam,'h':float(p['h']),'omega_cdm':float(p['omega_cdm'])}
    c.struct_cleanup(); c.empty(); return out
results={}
# Supplied base, closure-corrected CPL (Omega_fld = exact remainder)
sup_cpl=write_ini('supplied_base_cpl_desi_closure_corrected.ini',f"""# Supplied base (Tim v2.0 .ini), DESI-like CPL, closure-corrected.
# Changes vs the printed package .ini: (1) `Omega_Lambda = 0` removed;
# (2) Omega_fld set to the exact flat-closure remainder at this base,
# 0.7010077549617296 (= 0.7025 - 0.0014922450382704).  Change (2) is
# required: with Omega_fld left at 0.7025, CLASS derives
# Omega_Lambda = -0.0014922450382704 instead (Boltzmann run, verified).
h = 0.6777
omega_b = 0.02229
omega_cdm = 0.11435
Omega_fld = 0.7010077549617296
use_ppf = yes
w0_fld = -0.838
wa_fld = -0.620
cs2_fld = 1.0
{COMMON}""")
results['supplied_cpl_desi_closure_corrected']=run_ini(sup_cpl)
# Supplied base LCDM partner: Lambda omitted; CLASS derives closure.
sup_lcdm=write_ini('supplied_base_lcdm_closure.ini',f"""# Identical supplied base, LCDM partner.  No Omega_fld and no
# Omega_Lambda line: CLASS derives Omega_Lambda as the flat-closure
# remainder (the same total dark-energy density as the CPL partner).
h = 0.6777
omega_b = 0.02229
omega_cdm = 0.11435
{COMMON}""")
results['supplied_lcdm']=run_ini(sup_lcdm)
# Planck-anchored LCDM
pl_lcdm=write_ini('planck_base_lcdm.ini',f"""# Planck-anchored base: h and omega_cdm changed ONLY (0.6736, 0.1200);
# all other base parameters identical to the supplied .ini.  CLASS
# derives Omega_Lambda as the flat-closure remainder.
h = 0.6736
omega_b = 0.02229
omega_cdm = 0.1200
{COMMON}""")
results['planck_lcdm']=run_ini(pl_lcdm)
# Planck CPL: iterate Omega_fld once from a guess.
guess=0.685
pl_cpl=write_ini('planck_base_cpl_desi_closure_corrected.ini',f"""# Planck-anchored base, DESI-like CPL, closure-corrected (see header
# of the supplied-base CPL file).  Omega_fld below is the solved
# flat-closure remainder at THIS base, not the supplied 0.7025.
h = 0.6736
omega_b = 0.02229
omega_cdm = 0.1200
Omega_fld = {guess}
use_ppf = yes
w0_fld = -0.838
wa_fld = -0.620
cs2_fld = 1.0
{COMMON}""")
first=run_ini(pl_cpl); corrected=guess+first['Omega_Lambda_derived']
text=open(pl_cpl).read().replace(f'Omega_fld = {guess}',f'Omega_fld = {corrected:.16f}')
open(pl_cpl,'w').write(text)
results['planck_cpl_first_guess']=first
results['planck_cpl_desi_closure_corrected']=run_ini(pl_cpl)
results['planck_cpl_solved_Omega_fld']=corrected
# Literal "fix" control: line removed only, Omega_fld = 0.7025 (already
# the Boltzmann run's configuration; rerun here for a same-script record)
lit=write_ini('supplied_base_cpl_desi_line_removed_only.ini',f"""# CONTROL: Tim's stated fix applied literally -- `Omega_Lambda = 0`
# removed, everything else exactly as printed (Omega_fld = 0.7025).
h = 0.6777
omega_b = 0.02229
omega_cdm = 0.11435
Omega_fld = 0.7025
use_ppf = yes
w0_fld = -0.838
wa_fld = -0.620
cs2_fld = 1.0
{COMMON}""")
results['supplied_cpl_line_removed_only_control']=run_ini(lit)
for base in ['supplied','planck']:
    l=results[f'{base}_lcdm']; c=results[f'{base}_cpl_desi_closure_corrected']
    results[f'{base}_cpl_rel_shift_percent']=100*(c['100theta_s']/l['100theta_s']-1)
    results[f'{base}_cpl_minus_lcdm_100theta_s']=c['100theta_s']-l['100theta_s']
with open(os.path.join(OUT,'fixed_ini_results.json'),'w') as f: json.dump(results,f,indent=1)
with open(os.path.join(ROOT,'checkpoints','CLASS_DONE.md'),'w') as f: f.write('# Checkpoint — CLASS fixed-ini runs done\n\nResults in output/fixed_ini_results.json; .ini files in ini/.\n')
print(json.dumps(results,indent=1)); print('FIXED INI RUNS DONE')
