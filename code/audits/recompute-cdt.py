import numpy as np, math
# DESI DR2 BAO Table IV (arXiv:2503.14738) as compiled in project Algorithm v2
BAO=[(0.510,13.588,0.167,21.863,0.425,-0.459),(0.706,17.351,0.177,19.455,0.330,-0.404),
(0.934,21.576,0.152,17.641,0.193,-0.416),(1.321,27.601,0.318,14.176,0.221,-0.434),
(1.484,30.512,0.760,12.817,0.516,-0.500),(2.330,38.988,0.531,8.632,0.101,-0.431)]
BGS=(0.295,7.942,0.075)
H0=67.4; COVH=299792.458/H0; RD=147.09; s=COOH if False else COVH/RD
print(f"s=(c/H0)/r_d = {s:.3f}")
def chi2(Om, s_val):
    zg=np.linspace(0,3,3001); E=np.sqrt(Om*(1+zg)**3+9.15e-5*(1+zg)**4+(1-Om-9.15e-5))
    DC=np.concatenate([[0],np.cumsum(0.5*(1/E[1:]+1/E[:-1])*np.diff(zg))])
    dc=lambda z: np.interp(z,zg,DC); ef=lambda z: np.interp(z,zg,E)
    tot=0
    for z,dm,sdm,dh,sdh,r in BAO:
        cov=np.array([[sdm**2,r*sdm*sdh],[r*sdm*sdh,sdh**2]])
        d=np.array([dm-s_val*dc(z), dh-s_val/ef(z)]); tot+=float(d@np.linalg.inv(cov)@d)
    DV=(0.295*dc(0.295)**2/ef(0.295))**(1/3)
    tot+=((BGS[1]-s_val*DV)/BGS[2])**2
    return tot
for Om in (0.315,0.2930,0.30):
    print(f"LCDM Om={Om}: BAO chi2 at Planck r_d (s={s:.2f}) = {chi2(Om,s):.2f}  (paper claims LCDM 76.75)")
# profiled r_d: scan s
for Om in (0.315,0.2930):
    ss=np.linspace(28,32.5,901); ch=[chi2(Om,x) for x in ss]; i=int(np.argmin(ch))
    print(f"LCDM Om={Om}: profiled-r_d BAO chi2 = {ch[i]:.2f} at s={ss[i]:.2f} -> r_d={COOH/1 if False else COVH/ss[i]:.1f} Mpc")
# growth LCDM: solve D eq, RSD points from Alg v2, S8 points: DES Y6 0.789+-0.012? use paper's implied: check chi2 contributions
from scipy.integrate import solve_ivp
RSD=[(0.38,0.497,0.045),(0.51,0.458,0.038),(0.61,0.436,0.034),(0.70,0.473,0.041)]
def growth(Om, Geff=1.0):
    N3=-math.log(4)
    def f(N,y):
        z=math.exp(-N)-1; E=math.sqrt(Om*(1+z)**3+(1-Om)); d=1e-4
        zp=math.exp(-(N+d))-1; zm=math.exp(-(N-d))-1
        Ep=math.sqrt(Om*(1+zp)**3+(1-Om)); Em=math.sqrt(Om*(1+zm)**3+(1-Om))
        dlnE=(math.log(Ep)-math.log(Em))/(2*d); OmN=Om*math.exp(-3*N)/E**2
        return [y[1], -(2+dlnE)*y[1]+1.5*OmN*Geff*y[0]]
    sol=solve_ivp(f,(N3,0),[1,0.98],method='DOP853',rtol=1e-9,atol=1e-11,dense_output=True)
    solL=None
    return sol
# normalize sigma8: LCDM Om=0.315 sigma8(0)=0.811 anchor as Alg v2
def fs8_S8(Om):
    sol=growth(Om); solL=growth(0.315)
    D0=sol.sol(0)[0]; DL0=solL.sol(0)[0]; sig0=0.811*D0/DL0
    c2=0; vals=[]
    for z,o,e in RSD:
        N=-math.log(1+z); fv=sol.sol(N)[1]/sol.sol(N)[0]; fs=fv*sig0*sol.sol(N)[0]/D0
        vals.append((z,round(fs,3))); c2+=((fs-o)/e)**2
    S8=sig0*math.sqrt(Om/0.3)
    return c2, vals, sig0, S8
for Om in (0.315,0.2930):
    c2,vals,sig0,S8=fs8_S8(Om)
    print(f"LCDM Om={Om}: RSD chi2={c2:.2f} fs8={vals} sigma8={sig0:.4f} S8={S8:.4f} (paper: RSD 1.53, S8 0.8136 at Om0=0.293 eval)")
# What S8 data would give LCDM S8-chi2 4.45 and CDT 1.57? If points are e.g. DES/KiDS/HSC published S8s:
for name,val,err in [("DES Y6",0.789,0.012),("KiDS-1000",0.759,0.021),("HSC Y3",0.7695,0.031)]:
    print(name, "chi2 LCDM(0.8136)=",round(((0.8136-val)/err)**2,2), " CDT(0.7964)=",round(((0.7964-val)/err)**2,2))

print("\n--- Om scan, Planck r_d fixed ---")
for Om in np.arange(0.26,0.341,0.01):
    print(f" Om={Om:.2f} chi2={chi2(round(float(Om),3),s):.1f}")
print("--- CDT-claimed profiled comparison check ---")
print(" Paper profiled: LCDM total(joint) 17.90 = BAO(profiled) + RSD 1.53 + S8 4.45 -> implied BAO profiled =", 17.90-1.53-4.45)
print(" Our LCDM BAO profiled at Om=0.315: 14.72 ; at Om=0.293: 10.78 ; neither is 11.92 implied, and S8 block differs (see below)")
print(" S8: our LCDM S8 (Planck sigma8=0.811 anchor) is 0.7893 at Om=0.293 and 0.8310 at Om=0.315; paper's 0.8136 matches neither stated anchor -- its sigma8/Om anchor for the LCDM row is unstated.")
# CDT S8 consistency: sigma8 0.8059 at Om0 0.293 -> S8 = 0.8059*sqrt(0.293/0.3)=?
print(" CDT: 0.8059*sqrt(0.293/0.3) =", 0.8059*math.sqrt(0.293/0.3), " paper S8=0.7964 consistent.")
# AIC recount
print(" DeltaAIC profiled: dchi2=-4.54; with k_CDT-k_LCDM=2 -> -0.54 (paper); with drag counted (scanned, best-fit 0) k diff=3 ->", -4.54+2*3)
# Gate1: 1-Om0
print(" 1-Om0 =", 1-0.2930, " = paper min(rho_psi)=7.070e-1 -> that is Omega_psi(0), the z=0 value, not a scanned minimum unless field frozen today")
