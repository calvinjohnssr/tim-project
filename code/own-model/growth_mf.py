#!/usr/bin/env python3
"""
MF-1 growth integrator -- the model's OWN perturbation equations.

System: Newtonian gauge, conformal time, Phi' dropped (the growth run's
stated approximation, Stage-3 validated there against CLASS). Species:
the medium (single self-conserved fluid with the DERIVED w(a), rest-frame
c_s^2 = 1/(2n-1) = const, adiabatic c_a^2(a) from the background) and
baryons (dust). Poisson is algebraic; the medium's pressure-gradient term
is kept explicitly at wavenumber k, so D is k-dependent (the model's
signature is exactly this k-dependence).

Equations (per x = ln a; t_i = theta_i / Hc, Hc = aH/c in Mpc^-1;
prime below = d/dx; S = [rho_med delta_med + rho_b delta_b]/E^2;
k^2 Phi / Hc^2 = -(3/2) S; hfac = d ln Hc / d ln a):
  d delta_med = -(1+w) t_med - 3 (c_s^2 - w) delta_med
  d t_med     = [-(1 - 3 c_a^2) - hfac] t_med - 1.5 S
                + (k/Hc)^2 c_s^2 delta_med / (1+w)
  d delta_b   = -t_b
  d t_b       = -(1 + hfac) t_b - 1.5 S
The (c_s^2 - c_a^2) theta/k^2 gauge-completion term of the full GDM
system is dropped with Phi' (sub-horizon observables; stated in the
model document). In the limits w -> 0, c_s^2 -> 0, c_a^2 -> 0 the system
reduces exactly to the growth run's validated dust integrator.
"""
import numpy as np
from scipy.integrate import solve_ivp

C_KM_S = 299792.458


def growth_mf(bkg, k_hMpc=0.1, a_ini=0.01, n_eval=200):
    """k_hMpc: wavenumber in h/Mpc. Returns dict a, D (rho-weighted total
    matter growth, unnormalised), f = d ln D/d ln a, plus components."""
    h = bkg.h
    k = k_hMpc * h                       # Mpc^-1
    H0_c = 100.0 * h / C_KM_S            # H0/c in Mpc^-1
    la = np.log(bkg.a_grid)
    dlnE2 = np.gradient(np.log(bkg.E2), la)
    hfac_tab = 1.0 + 0.5 * dlnE2

    def vals(a):
        x = np.log(a)
        return (bkg._ip(bkg.E2, x * 0 + np.log(a)) if False else
                np.interp(np.log(a), la, bkg.E2),
                np.interp(np.log(a), la, bkg.rho_med),
                np.interp(np.log(a), la, bkg.rhoB),
                np.interp(np.log(a), la, hfac_tab),
                np.interp(np.log(a), la, bkg.w),
                np.interp(np.log(a), la, bkg.ca2))

    def rhs(x, y):
        a = np.exp(x)
        dm, tm, db, tb = y
        E2, rM, rB, hf, w, ca2 = vals(a)
        cs2 = bkg.cs2_const
        S = (rM * dm + rB * db) / E2
        kP = -1.5 * S
        Hc = a * H0_c * np.sqrt(E2)      # Mpc^-1
        press = (k / Hc) ** 2 * cs2 * dm / max(1.0 + w, 1e-12)
        ddm = -(1.0 + w) * tm - 3.0 * (cs2 - w) * dm
        dtm = (-(1.0 - 3.0 * ca2) - hf) * tm + kP + press
        return [ddm, dtm, -tb, -(1.0 + hf) * tb + kP]

    a0 = a_ini
    E2 = bkg.E(a0) ** 2
    Om_m_ini = (bkg.rho_med_of(a0) + bkg.rho_b(a0)) / E2
    f_ini = Om_m_ini ** 0.55
    y0 = [1.0, -f_ini, 1.0, -f_ini]
    x_eval = np.linspace(np.log(a_ini), 0.0, n_eval)
    sol = solve_ivp(rhs, [np.log(a_ini), 0.0], y0, t_eval=x_eval,
                    rtol=1e-10, atol=1e-12, method='DOP853')
    a = np.exp(sol.t)
    dm, db = sol.y[0], sol.y[2]
    rM = np.array([bkg.rho_med_of(x) for x in a])
    rB = np.array([bkg.rho_b(x) for x in a])
    rD = np.array([bkg.rho_dust_of(x) for x in a])
    # D = clustering-density contrast: delta-rho (numerator, verified
    # against LCDM delta-rho to 1e-4) normalised by the CLUSTERING
    # density (medium dust part + baryons), NOT by rho_med, whose
    # constant rest part does not cluster.
    D = (rM * dm + rB * db) / (rD + rB)
    f = np.gradient(np.log(D), sol.t)
    return {'a': a, 'D': D, 'f': f, 'delta_med': dm, 'delta_b': db}


def growth_mf_fast(bkg, k_hMpc=0.1, a_ini=0.01, n_steps=350, n_eval=120):
    """Fixed-step RK4 version for likelihood sampling (mirrors the growth
    run's growth_factors_fast pattern)."""
    h = bkg.h
    k = k_hMpc * h
    H0_c = 100.0 * h / C_KM_S
    la = np.log(bkg.a_grid)
    dlnE2 = np.gradient(np.log(bkg.E2), la)
    hfac_tab = 1.0 + 0.5 * dlnE2
    _x0, _dx = la[0], la[1] - la[0]
    _n = len(la)
    tabs = (bkg.E2, bkg.rho_med, bkg.rhoB, hfac_tab, bkg.w, bkg.ca2)

    def _ip(tab, x):
        s = (x - _x0) / _dx
        i = int(s)
        if i < 0:
            return tab[0]
        if i >= _n - 1:
            return tab[-1]
        fr = s - i
        return tab[i] * (1.0 - fr) + tab[i + 1] * fr

    cs2 = bkg.cs2_const

    def rhs(x, y):
        a = np.exp(x)
        dm, tm, db, tb = y
        E2, rM, rB, hf, w, ca2 = (_ip(t, x) for t in tabs)
        S = (rM * dm + rB * db) / E2
        kP = -1.5 * S
        Hc = a * H0_c * np.sqrt(E2)
        press = (k / Hc) ** 2 * cs2 * dm / max(1.0 + w, 1e-12)
        ddm = -(1.0 + w) * tm - 3.0 * (cs2 - w) * dm
        dtm = (-(1.0 - 3.0 * ca2) - hf) * tm + kP + press
        return [ddm, dtm, -tb, -(1.0 + hf) * tb + kP]

    x0, x1 = np.log(a_ini), 0.0
    xs = np.linspace(x0, x1, n_steps + 1)
    dx = xs[1] - xs[0]
    E2 = bkg.E(a_ini) ** 2
    f_ini = ((bkg.rho_med_of(a_ini) + bkg.rho_b(a_ini)) / E2) ** 0.55
    y = np.array([1.0, -f_ini, 1.0, -f_ini])
    keep = np.linspace(0, n_steps, n_eval).astype(int)
    out_a, out_D = [], []
    for i, x in enumerate(xs):
        if i in keep:
            a = np.exp(x)
            rM, rB = bkg.rho_med_of(a), bkg.rho_b(a)
            rD = bkg.rho_dust_of(a)
            out_a.append(a)
            out_D.append((rM * y[0] + rB * y[2]) / (rD + rB))
        if i == n_steps:
            break
        k1 = np.array(rhs(x, y))
        k2 = np.array(rhs(x + dx / 2, y + dx * k1 / 2))
        k3 = np.array(rhs(x + dx / 2, y + dx * k2 / 2))
        k4 = np.array(rhs(x + dx, y + dx * k3))
        y = y + dx * (k1 + 2 * k2 + 2 * k3 + k4) / 6
    out_a = np.array(out_a)
    out_D = np.array(out_D)
    f = np.gradient(np.log(out_D), np.log(out_a))
    return {'a': out_a, 'D': out_D, 'f': f}


def D_of_a(gf, a):
    return np.interp(np.log(a), np.log(gf['a']), gf['D'])


def f_of_a(gf, a):
    return np.interp(np.log(a), np.log(gf['a']), gf['f'])


def fsigma8(gf, z, sigma8_0):
    a = 1.0 / (1.0 + np.asarray(z, dtype=float))
    return f_of_a(gf, a) * sigma8_0 * D_of_a(gf, a) / D_of_a(gf, 1.0)
