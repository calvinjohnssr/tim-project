#!/usr/bin/env python3
"""Q1 excursion integrals.

Convention (stated in the report): reduced Planck units, phi is the
dimensionless canonical field phi_phys/M_Pl.  For a canonical scalar
reconstruction of a dark-energy history,
    (dphi/d ln a)^2 = 3 (1+w(a)) Omega_DE(a),
on the non-phantom side (1+w >= 0).  Omega_DE(a) uses the same base
budget as today's Boltzmann integrator run (Omega_m0 = 0.2989134 incl.
ncdm, Omega_DE0 = 0.7025 with the -0.001492245 closure residue, so the
total DE fraction uses Omega_DE(a) = (0.7025 X(a) - 0.001492245)/E^2).

Outputs: for the DESI CPL, the original tanh primary, and Tim's refit
tanh -- the crossing a_c, the canonical excursion from a_c to a = 1,
and the implied g in Delta_beta = (g/2) Delta_phi for the joint
ACT DR6 + Planck PR4 beta = 0.277 deg +/- 0.057 deg (project reference).
Also a formal unsigned integral sqrt(3|1+w| Omega_DE) from a=0.1 to 1
for the original tanh, labelled NOT a field excursion.
"""
import json, os
import numpy as np
from scipy.integrate import cumulative_trapezoid
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(HERE,'..','output'); os.makedirs(OUT,exist_ok=True)
OM_M0=0.29891339914269255; OM_R0=7.87e-5; OM_DE0=0.7025; RES=-0.00149224503827039
BETA_DEG=0.277; BETA_ERR=0.057; BETA_RAD=np.deg2rad(BETA_DEG); BETA_RAD_ERR=np.deg2rad(BETA_ERR)
def X_of(a, wfun):
    x=np.log(a); integ=cumulative_trapezoid(-3*(1+wfun(a)),x,initial=0.0); return np.exp(integ-integ[-1])
def analyse(name,wfun,ac):
    a=np.logspace(-3,0,20000); X=X_of(a,wfun); E2=OM_M0*a**-3+OM_R0*a**-4+OM_DE0*X+RES; OmDE=(OM_DE0*X+RES)/E2
    integrand=np.sqrt(np.clip(3*(1+wfun(a))*OmDE,0,None))
    m=a>=ac; phi=float(np.trapezoid(integrand[m],np.log(a[m])))
    g=2*BETA_RAD/phi; gerr=2*BETA_RAD_ERR/phi
    formal=float(np.trapezoid(np.sqrt(3*np.abs(1+wfun(a))*OmDE),np.log(a[a>=0.1])) ) if False else None
    m01=a>=0.1; formal=float(np.trapezoid(np.sqrt(3*np.abs(1+wfun(a[m01]))*OmDE[m01]),np.log(a[m01])))
    return {'model':name,'a_c':ac,'z_c':1/ac-1,'Delta_phi_nonphantom_Mpl':phi,'implied_g':float(g),'implied_g_err_from_beta':float(gerr),'formal_unsigned_integral_a0.1_to_1_NOT_an_excursion':formal}
res=[]
res.append(analyse('DESI-like CPL (w0=-0.838, wa=-0.620)',lambda a:-0.838-0.620*(1-a),1-0.162/0.620))
res.append(analyse('Original tanh primary (dw=0.242, a_c=0.728, width=0.250)',lambda a:-1+0.242*np.tanh((a-0.728)/0.250),0.728))
res.append(analyse("Tim refit tanh (dw=0.527, a_c=0.739, width=0.800)",lambda a:-1+0.527*np.tanh((a-0.739)/0.800),0.739))
out={'beta_deg':BETA_DEG,'beta_deg_err':BETA_ERR,'beta_rad':float(BETA_RAD),'convention':'Delta_beta = (g/2) * Delta_phi, phi in reduced Planck units','results':res}
with open(os.path.join(OUT,'q1_excursion_results.json'),'w') as f: json.dump(out,f,indent=1)
print(json.dumps(out,indent=1)); print('Q1 DONE')
