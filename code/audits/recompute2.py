import numpy as np
c=2.99792458e8; hbar_GeVs=6.582119569e-25
Mpl=2.435e18; Mdis=1822.6
# a0 with correct unit handling: E[GeV] * c/hbar -> m/s^2
E=Mdis**4/Mpl**3
a0=(1/3)*(c/hbar_GeVs)*E
print(f"a0 = {a0:.5e} m/s^2  (paper 1.1604e-10) ; SPARC g+ = (1.20 +/- 0.02 stat +/- 0.24 sys)e-10")
# MHD dwarf term with correct cm->m conversion, scan plausible profiles
for B_uG, n_cm3, L_kpc in [(1,0.01,1),(5,0.06,1),(5,0.01,3),(2,0.03,2)]:
    B=B_uG*1e-6; rho=n_cm3*1.6726e-24; L=L_kpc*3.086e21
    aB=((B**2/(8*np.pi))/L)/rho*0.01  # cm/s^2 -> m/s^2
    print(f"  B={B_uG}uG n={n_cm3} L={L_kpc}kpc: a_B={aB:.2e} m/s^2 = {100*aB/1.16e-10:.0f}% of a0")
# solar system with a_EFE = 1.2e-10 (standard Galactic field at Sun, low end)
GMsun=1.32712440018e20; r=1.495978707e11; T=GMsun/r**3
for aEFE in [1.2e-10, 2.14e-10]:
    x=aEFE/5.93e-3; print(f"  a_EFE={aEFE:.2e}: dg/g = {(np.sqrt(0.25+x)-0.5)/(1+T/1e-28):.2e} (paper ~5e-23)")
# wide-binary residual boost scan vs separation (a_EFE := a0 interpretation, g_tot internal)
for rpc in [0.02,0.05,0.1,0.2,0.36]:
    r=rpc*3.085677581e16; T=GMsun/r**3; gint=GMsun/r**2
    x=1.1604e-10/gint; boost=(np.sqrt(0.25+x)-0.5)/(1+T/1e-28)
    print(f"  r={rpc} pc: T/T_V={T/1e-28:.3g}, residual boost = {100*boost:+.2f}%")
# numeric check: rho_A(a) solves rho'+3H rho = Q with stated Q
eps=0.08; ac=1/1.48
def rhoA(a): return a**-3*np.exp(-eps*(1-np.exp(-(a/ac)**3)))
for a in [0.01,0.3,0.676,1.0]:
    u=(a/ac)**3; QoverHrho=-3*eps*u*np.exp(-u)
    dlnrho_dlna=-3+QoverHrho
    num=(np.log(rhoA(a*1.0001))-np.log(rhoA(a*0.9999)))/(np.log(a*1.0001)-np.log(a*0.9999))
    print(f"  a={a}: analytic dlnrho/dlna={dlnrho_dlna:.5f} numeric={num:.5f}")
# ICM plasma beta (Bullet): magnetic vs gas pressure
for B_uG in [1,3,10]:
    PB=(B_uG*1e-6)**2/(8*np.pi); Pg=1e-3*1.380649e-16*1e8
    print(f"  Bullet B={B_uG}uG: P_B/P_gas = {PB/Pg:.3f} (beta={Pg/PB:.0f})")
