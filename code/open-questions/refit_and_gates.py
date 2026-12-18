#!/usr/bin/env python3
"""Refit audit for Tim's Dec 18 standing note.

Targets:
  * DESI-like CPL X(a), w0=-0.838, wa=-0.620
  * Original tanh primary X(a), dw=0.242, a_c=0.728, width=0.250
Model:
  w(a) = -1 + dw*tanh((a-a_c)/width)
  d ln X / d ln a = -3(1+w(a)), X(1)=1
Fit protocol stated in the report: dense uniform-in-a grid on [0.1,1],
unweighted least squares in X(a).  Also evaluates Tim's set
(0.527, 0.739, 0.800) on both targets.

Then the Tim refit set is run through the same background/growth gates
used in today's Boltzmann run, sharing that run's base budget and data.
"""
import json, os
import numpy as np
from scipy.integrate import cumulative_trapezoid, solve_ivp
from scipy.optimize import least_squares

HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.join(HERE,'..'); OUT=os.path.join(ROOT,'output'); os.makedirs(OUT,exist_ok=True)

# ---------- X(a) machinery ----------
def X_tanh(a, dw, ac, width):
    a=np.asarray(a,float); x=np.log(a); w=-1.0+dw*np.tanh((a-ac)/width)
    integ=cumulative_trapezoid(-3.0*(1.0+w), x, initial=0.0)
    return np.exp(integ-integ[-1])

def X_cpl(a,w0=-0.838,wa=-0.620):
    a=np.asarray(a,float)
    return a**(-3*(1+w0+wa))*np.exp(-3*wa*(1-a))

def fit_target(target, label):
    a=np.linspace(0.1,1.0,1801); y=target(a)
    def resid(p): return X_tanh(a,*p)-y
    starts=[(0.242,0.728,0.250),(0.527,0.739,0.800),(0.4,0.7,0.5),(0.8,0.6,1.0),(0.2,0.8,0.3)]
    best=None
    for s in starts:
        r=least_squares(resid,s,bounds=([0.0,0.05,0.01],[2.0,1.20,3.0]),xtol=1e-13,ftol=1e-13,gtol=1e-13,max_nfev=20000)
        if best is None or np.sum(r.fun**2)<np.sum(best.fun**2): best=r
    def stats(p):
        model=X_tanh(a,*p); d=model-y; rel=d/y
        imax=int(np.argmax(np.abs(rel)))
        return {'params':{'dw':float(p[0]),'a_c':float(p[1]),'width':float(p[2])},
                'sse':float(np.sum(d*d)),'rmse_X':float(np.sqrt(np.mean(d*d))),
                'max_abs_deviation_X':float(np.max(np.abs(d))),
                'max_abs_percent_of_target':float(100*np.max(np.abs(rel))),
                'rms_percent_of_target':float(100*np.sqrt(np.mean(rel*rel))),
                'a_at_max_relative_deviation':float(a[imax]),
                'X_target_at_max':float(y[imax]),'X_model_at_max':float(model[imax])}
    return {'target':label,'fit_domain':'a in [0.1,1], 1801 uniformly spaced points',
            'objective':'unweighted least squares in X(a)',
            'best_fit':stats(best.x),
            'tim_set_0.527_0.739_0.800':stats(np.array([0.527,0.739,0.800])),
            'curves':{'a':a.tolist(),'target_X':y.tolist(),
                      'bestfit_X':X_tanh(a,*best.x).tolist(),
                      'timset_X':X_tanh(a,0.527,0.739,0.800).tolist()}}

fits={}
for label,target in [('DESI-like CPL X(a)',lambda a: X_cpl(a)),
                     ('original tanh primary X(a)',lambda a: X_tanh(a,0.242,0.728,0.250))]:
    fits[label]=fit_target(target,label)
with open(os.path.join(OUT,'refit_results.json'),'w') as f: json.dump(fits,f,indent=1)

# ---------- gates for Tim refit set, same machinery/base as Boltzmann run ----------
C_KM_S=299792.458; H0=100*0.6777; OM_M0=0.29891339914269255; OM_R0=7.87e-5; OM_DE0=0.7025; RESIDUE=-0.00149224503827039
BAO_BINS=[(0.510,13.588,0.167,21.863,0.425,-0.459),(0.706,17.351,0.177,19.455,0.330,-0.404),(0.934,21.576,0.152,17.641,0.193,-0.416),(1.321,27.601,0.318,14.176,0.221,-0.434),(1.484,30.512,0.760,12.817,0.516,-0.500),(2.330,38.988,0.531,8.632,0.101,-0.431)]
BGS=(0.295,7.942,0.075); RSD=[(0.38,0.497,0.045),(0.51,0.458,0.038),(0.61,0.436,0.034),(0.70,0.473,0.041)]; S8_DATA=[(0.789,0.012),(0.815,0.019),(0.805,0.018)]; GATE_Z=[0.38,0.51,0.61,0.70,1.00,1.48]
RD=148.67078168076836; S8_LCDM_CLASS=0.7877502728052206

def make_model(kind, params=None):
    a=np.logspace(-3,0,5000)
    if kind=='lcdm': X=np.ones_like(a)
    elif kind=='tim_refit_tanh': X=X_tanh(a,*params)
    else: raise ValueError(kind)
    E=np.sqrt(OM_M0*a**-3+OM_R0*a**-4+OM_DE0*X+RESIDUE)
    x=np.log(a); dlnH=np.gradient(np.log(E),x); Om=OM_M0*a**-3/E**2
    fric=2+dlnH
    def rhs(xx,y):
        fr=np.interp(xx,x,fric); om=np.interp(xx,x,Om)
        return [y[1],-fr*y[1]+1.5*om*y[0]]
    i0=int(np.argmin(abs(a-0.01)))
    sol=solve_ivp(rhs,[x[i0],0],[a[i0],a[i0]],method='LSODA',rtol=1e-9,atol=1e-12,dense_output=True)
    return {'a':a,'E':E,'sol':sol,'D1':float(sol.sol(0)[0])}
def D(m,a): return float(m['sol'].sol(np.log(a))[0])
def f(m,a):
    y=m['sol'].sol(np.log(a)); return float(y[1]/y[0])
def Eof(m,a): return float(np.interp(np.log(a),np.log(m['a']),m['E']))
def DM(m,z):
    ai=1/(1+z); grid=np.logspace(np.log10(ai),0,1000); return C_KM_S/H0*np.trapezoid(1/(grid**2*np.interp(np.log(grid),np.log(m['a']),m['E'])),grid)
def DH(m,z): return C_KM_S/H0/Eof(m,1/(1+z))
def score(m, ref):
    s80=S8_LCDM_CLASS*D(m,1)/D(ref,1) if False else S8_LCDM_CLASS*m['D1']/ref['D1']
    s8z={str(z):s80*D(m,1/(1+z))/m['D1'] for z in GATE_Z}; fs8={str(z):f(m,1/(1+z))*s8z[str(z)] for z in GATE_Z}
    chi=0; rows=[]
    for z,dm_o,dm_s,dh_o,dh_s,corr in BAO_BINS:
        cov=np.array([[dm_s**2,corr*dm_s*dh_s],[corr*dm_s*dh_s,dh_s**2]]); r=np.array([DM(m,z)/RD-dm_o,DH(m,z)/RD-dh_o]); chi+=float(r@np.linalg.inv(cov)@r); rows.append([z,DM(m,z)/RD,DH(m,z)/RD])
    z,dv_o,dv_s=BGS; dv=(z*DM(m,z)**2*DH(m,z))**(1/3); chi+=((dv/RD-dv_o)/dv_s)**2
    chi_rsd=sum(((fs8[str(z)]-v)/s)**2 for z,v,s in RSD); S8=s80*np.sqrt(OM_M0/0.3); chi_s8=sum(((S8-v)/s)**2 for v,s in S8_DATA)
    dg={str(z):(D(m,1/(1+z))/(1/(1+z)))*(f(m,1/(1+z))-1) for z in [1.5,0.30]}
    return {'sigma8_0':float(s80),'S8':float(S8),'fsigma8':fs8,'sigma8_z':s8z,'f_z':{str(z):f(m,1/(1+z)) for z in GATE_Z},'dg_dlna':dg,'chi2_BAO':float(chi),'chi2_RSD4':float(chi_rsd),'chi2_S8':float(chi_s8),'bao_rows':rows,'DV_over_rd_BGS':float(dv/RD)}
lcdm=make_model('lcdm'); refit=make_model('tim_refit_tanh',(0.527,0.739,0.800))
lr=score(lcdm,lcdm); rr=score(refit,lcdm)
for key in ['chi2_BAO','chi2_RSD4','chi2_S8']:
    rr['d'+key]=rr[key]-lr[key]
rr['chi2_scored_total']=rr['chi2_BAO']+rr['chi2_RSD4']+rr['chi2_S8']; lr['chi2_scored_total']=lr['chi2_BAO']+lr['chi2_RSD4']+lr['chi2_S8']; rr['dchi2_scored_total']=rr['chi2_scored_total']-lr['chi2_scored_total']; rr['dAIC_scored_total']=rr['dchi2_scored_total']+2*3
rr['dg_dlna_minus_lcdm']={z:rr['dg_dlna'][z]-lr['dg_dlna'][z] for z in lr['dg_dlna']}
gates={'lcdm_recomputed':lr,'tim_refit_tanh':rr,'params':{'dw':0.527,'a_c':0.739,'width':0.800},'base':'same budget/data as Boltzmann integrator_results.json'}
with open(os.path.join(OUT,'refit_gate_results.json'),'w') as f: json.dump(gates,f,indent=1)
with open(os.path.join(ROOT,'checkpoints','REFIT_DONE.md'),'w') as f: f.write('# Checkpoint — refit done\n\nRefit and Tim-set gates written to output/refit_results.json and output/refit_gate_results.json.\n')
print(json.dumps({'fits':{k:{'best':v['best_fit'],'tim':v['tim_set_0.527_0.739_0.800']} for k,v in fits.items()},'gates':rr},indent=1))
print('REFIT+GATES DONE')
