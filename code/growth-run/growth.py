#!/usr/bin/env python3
"""
D2 growth run -- linear growth integrator (the 'miniature integrator' of
Stage 3, promoted to primary engine for the growth observables).

System: Newtonian gauge, conformal time, Phi' term dropped in the continuity
equations (approximation stated in the derivation document; validated against
CLASS at the Stage-3 gate). psi is smooth (c_s^2 = 1: delta_psi, theta_psi
neglected in the sources; theta_psi = 0 also used as the drag target in
Completion M, bounded in the derivation document).

Species evolved: A (condensate) and baryons, both dust-intrinsic.
Poisson (algebraic): k^2 Phi = -(3/2) Hc^2 [Om_A(a) delta_A + Om_b(a) delta_b]
with Hc = a H(a)/c in Mpc^-1 -- the combination k^2 Phi is k-independent in
this system, so one integration per model yields D(a) (validated vs CLASS
for scale-dependence at Stage 3).

Completions (derivation document, deltaQ closure deltaQ = Q delta_A):
  E : Q^mu parallel u_A^mu  -> A perturbation equations are exactly CDM's.
  M : Q^mu parallel u_psi^mu -> Euler equation gains the rocket term
      -Hc * q * (theta_A - theta_psi), q = Q/(H rho_A) = -3 eps u e^{-u} < 0,
      i.e. anti-drag (growth enhancement) for energy loss A -> psi.
  G : effective-GDM formulation (separately-conserved fluid with w_A^eff(a)
      and the Hu closure) -- formulation sensitivity only, not scored.

Variables per ln a step (x = ln a, prime = d/dx = a d/d tau / Hc... ):
we integrate y = [delta_A, theta_A/Hc, delta_b, theta_b/Hc] with x = ln a,
using d/d tau = Hc d/dx. theta here is in units of Hc (dimensionless
velocity divergence ratio), which keeps the system regular.
Equations (per unit x):
  d delta/dx   = -(theta/Hc)            [dust, Phi' dropped]
  d(theta/Hc)/dx = -(theta/Hc) + (k^2 Phi)/Hc^2 + drag
  k^2 Phi / Hc^2 = -(3/2) [Om_A(a) delta_A + Om_b(a) delta_b] / Om_tot(a)
                   where Om_i(a) = rho_i/rho_crit0 and Om_tot = E^2.
Drag (M): -(q)*( (theta_A - theta_psi)/Hc ), theta_psi = 0.
For LCDM/CPL, A is plain CDM (eps = 0 identically).
"""
import numpy as np
from scipy.integrate import solve_ivp
import backgrounds as bg


def growth_factors(bkg, completion='E', a_ini=0.01, n_eval=200):
    """Return dict with a grid, D(a) (unnormalised, delta_A-weighted total
    matter growth), f(a) = d ln D / d ln a. D is the total-matter
    perturbation amplitude (rho-weighted A+baryon), the quantity entering
    sigma8 and f sigma8."""
    OmA0 = bkg.Om_A_cmb            # early normalisation (a^-3 coefficient)
    eps, a_c = (bkg.eps, bkg.a_c) if bkg.kind == 'fw' else (0.0, bg.A_C)
    # Hc'/Hc^2 = d ln Hc / d ln a = 1 + (1/2) d ln E^2 / d ln a, tabulated
    _la = np.log(bkg.a_grid)
    _dlnE2 = np.gradient(np.log(bkg.E2), _la)
    _hfac_tab = 1.0 + 0.5 * _dlnE2

    def hfac(a):
        return np.interp(np.log(a), _la, _hfac_tab)

    def rhs(x, y):
        a = np.exp(x)
        dA, tA, dB, tB = y
        E2 = bkg.E(a) ** 2
        hf = hfac(a)               # Hc'/Hc^2: enters d(theta/Hc)/dx
        rA = bkg.rho_A(a)
        rB = bkg.rho_b(a)
        S = (rA * dA + rB * dB) / E2          # (3/2) factor below
        k2Phi_over_Hc2 = -1.5 * S
        u = (a / a_c) ** 3
        q = -3.0 * eps * u * np.exp(-u)       # Q/(H rho_A) <= 0
        wA = bg.wA_eff(a, eps, a_c) if eps > 0 else 0.0
        ddA = -tA
        ddB = -tB
        dtB = -(1.0 + hf) * tB + k2Phi_over_Hc2
        if completion == 'M':
            dtA = -(1.0 + hf) * tA + k2Phi_over_Hc2 - q * tA   # theta_psi = 0
        elif completion == 'G':
            # effective GDM: Hu closure, c_s^2 = 0, w = wA(a)
            # d delta/dx gets +3 w delta (from -3H(c_s^2 - w) delta / Hc)
            # theta eq: -H(1-3w) -> -(1-3w) tA; -dw/dx/(1+w) tA;
            # delta p term: +3 c_a^2 tA, c_a^2 = w - (dw/dx)/(3(1+w))
            dwdx = _dwA_dx(a, eps, a_c)
            ca2 = wA - dwdx / (3.0 * (1.0 + wA))
            ddA = -(1.0 + wA) * tA + 3.0 * wA * dA
            dtA = (-(1.0 - 3.0 * wA) - hf - dwdx / (1.0 + wA)) * tA \
                  + k2Phi_over_Hc2 - 3.0 * ca2 * tA
        else:  # 'E'
            dtA = -(1.0 + hf) * tA + k2Phi_over_Hc2
        return [ddA, dtA, ddB, dtB]

    # growing-mode ICs: delta = 1, theta/Hc = -f_ini with f_ini from the
    # background matter fraction (matter-era growing mode)
    a0 = a_ini
    E2 = bkg.E(a0) ** 2
    Om_m_ini = (bkg.rho_A(a0) + bkg.rho_b(a0)) / E2
    f_ini = Om_m_ini ** 0.55
    y0 = [1.0, -f_ini, 1.0, -f_ini]
    x_eval = np.linspace(np.log(a_ini), 0.0, n_eval)
    sol = solve_ivp(rhs, [np.log(a_ini), 0.0], y0, t_eval=x_eval,
                    rtol=1e-10, atol=1e-12, method='DOP853')
    a = np.exp(sol.t)
    dA, dB = sol.y[0], sol.y[2]
    rA = np.array([bkg.rho_A(x) for x in a])
    rB = np.array([bkg.rho_b(x) for x in a])
    D = (rA * dA + rB * dB) / (rA + rB)
    lnD = np.log(D)
    f = np.gradient(lnD, sol.t)
    return {'a': a, 'D': D, 'f': f, 'delta_A': dA, 'delta_b': dB}


def _dwA_dx(a, eps, a_c):
    """d w_A / d ln a for w_A = eps u e^{-u}, u = (a/a_c)^3:
    dw/dln a = eps * 3u e^{-u} (1 - u)."""
    u = (a / a_c) ** 3
    return eps * 3.0 * u * np.exp(-u) * (1.0 - u)


def growth_factors_fast(bkg, completion='E', a_ini=0.01, n_steps=350,
                        n_eval=120):
    """Fixed-step RK4 version of growth_factors for likelihood sampling.
    Validated against the DOP853 integrator in stage5_likelihood.py."""
    eps, a_c = (bkg.eps, bkg.a_c) if bkg.kind == 'fw' else (0.0, bg.A_C)
    la = np.log(bkg.a_grid)
    dlnE2 = np.gradient(np.log(bkg.E2), la)
    hfac_tab = 1.0 + 0.5 * dlnE2
    # direct index interpolation on the (uniform) log-a background grid
    _x0, _dx = la[0], la[1] - la[0]
    _n = len(la)
    _E2g, _rAg, _rBg = bkg.E2, bkg.rhoA, bkg.rhoB

    def _ip(tab, x):
        s = (x - _x0) / _dx
        i = int(s)
        if i < 0:
            return tab[0]
        if i >= _n - 1:
            return tab[-1]
        f = s - i
        return tab[i] * (1.0 - f) + tab[i + 1] * f

    def vals(a):
        x = np.log(a)
        return _ip(_E2g, x), _ip(_rAg, x), _ip(_rBg, x), _ip(hfac_tab, x)

    def rhs(x, y):
        a = np.exp(x)
        dA, tA, dB, tB = y
        E2, rA, rB, hf = vals(a)
        S = (rA * dA + rB * dB) / E2
        kP = -1.5 * S
        u = (a / a_c) ** 3
        q = -3.0 * eps * u * np.exp(-u)
        dtA = -(1.0 + hf) * tA + kP - (q * tA if completion == 'M' else 0.0)
        if completion == 'G':
            wA = bg.wA_eff(a, eps, a_c)
            dwdx = _dwA_dx(a, eps, a_c)
            ca2 = wA - dwdx / (3.0 * (1.0 + wA))
            ddA = -(1.0 + wA) * tA + 3.0 * wA * dA
            dtA = (-(1.0 - 3.0 * wA) - hf - dwdx / (1.0 + wA)) * tA \
                + kP - 3.0 * ca2 * tA
            return [ddA, dtA, -tB, -(1.0 + hf) * tB + kP]
        return [-tA, dtA, -tB, -(1.0 + hf) * tB + kP]

    x0, x1 = np.log(a_ini), 0.0
    xs = np.linspace(x0, x1, n_steps + 1)
    dx = xs[1] - xs[0]
    a0 = a_ini
    E2 = bkg.E(a0) ** 2
    f_ini = ((bkg.rho_A(a0) + bkg.rho_b(a0)) / E2) ** 0.55
    y = np.array([1.0, -f_ini, 1.0, -f_ini])
    keep = np.linspace(0, n_steps, n_eval).astype(int)
    out_a, out_D = [], []
    for i, x in enumerate(xs):
        if i in keep:
            a = np.exp(x)
            rA, rB = bkg.rho_A(a), bkg.rho_b(a)
            out_a.append(a)
            out_D.append((rA * y[0] + rB * y[2]) / (rA + rB))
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
    """f sigma8 at redshift z given the model's sigma8 today."""
    a = 1.0 / (1.0 + np.asarray(z, dtype=float))
    D = D_of_a(gf, a)
    D0 = D_of_a(gf, 1.0)
    return f_of_a(gf, a) * sigma8_0 * D / D0
