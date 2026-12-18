#!/usr/bin/env python3
"""
D2 growth run -- background module.

Models
------
LCDM : flat, w = -1.
CPL  : flat, CDM + CPL dark energy w(a) = w0 + wa(1-a).
FW   : the v4 framework. Condensate A with the abstract's printed exchange law
           rho_A(a) = rho_A,CMB * a^-3 * exp[-eps_ex (1 - exp(-(a/a_c)^3))]
       (eps_ex = 0.08, a_c = 0.676 -- printed constants, NOT fitted),
       psi a CPL fluid (intrinsic w_psi(a) = w0 + wa(1-a)) whose continuity
       equation carries the compensating source -Q, Q = drho_A/dt + 3H rho_A
       = -3 H rho_A eps_ex u e^{-u}, u = (a/a_c)^3.
       rho_psi(a) is obtained by integrating its sourced continuity equation
       from a = 1, where rho_psi(1) is fixed by flatness. H(a) then follows
       from Friedmann. This is the unique self-consistent background with
       (i) the printed rho_A(a) law, (ii) psi's intrinsic CPL trajectory,
       (iii) total conservation, (iv) flatness.

Conventions: densities as Omega_i(a) = rho_i(a)/rho_crit0; E(a) = H(a)/H0.
omega_b fixed at the project value 0.02236; omega_r = 4.18e-5 (photons +
3.046 neutrinos). Fiducial h = 0.674.
"""
import numpy as np
from scipy.integrate import solve_ivp

OMEGA_B = 0.02236          # omega_b (project convention, Algorithm v2)
OMEGA_R = 4.18e-5          # omega_r, photons + neutrinos
EPS_EX = 0.08              # printed exchange strength (1 - exp(-eps) = 7.69%)
A_C = 0.676                # printed exchange scale (z_c = 0.48)


def u_of_a(a, a_c=A_C):
    return (a / a_c) ** 3


def transfer_factor(a, eps=EPS_EX, a_c=A_C):
    """T(a) = exp[-eps (1 - exp(-u))]; rho_A = rho_A,CMB a^-3 T(a)."""
    return np.exp(-eps * (1.0 - np.exp(-u_of_a(a, a_c))))


def wA_eff(a, eps=EPS_EX, a_c=A_C):
    """Effective equation of state of A from its own density law:
    w_A = -(1/3) d ln(rho_A a^3)/d ln a = eps * u * e^{-u}."""
    u = u_of_a(a, a_c)
    return eps * u * np.exp(-u)


def rho_cpl(a, w0, wa):
    """CPL density in units of its a=1 value."""
    return a ** (-3.0 * (1.0 + w0 + wa)) * np.exp(3.0 * wa * (a - 1.0))


class Background:
    """E(a) and component densities on a log-a grid, with interpolation."""

    def __init__(self, kind, h=0.674, omega_m_early=None, w0=-1.0, wa=0.0,
                 eps=EPS_EX, a_c=A_C, n_grid=4000):
        self.kind, self.h = kind, h
        self.w0, self.wa, self.eps, self.a_c = w0, wa, eps, a_c
        self.Om_r = OMEGA_R / h**2
        self.Om_b = OMEGA_B / h**2
        a = np.geomspace(1e-4, 1.0, n_grid)
        self.a_grid = a
        if kind == 'lcdm':
            Om_c = omega_m_early / h**2
            self.Om_A_cmb = Om_c
            rhoA = Om_c * a**-3
            rhoPsi = np.full_like(a, 1.0 - self.Om_r - self.Om_b - Om_c)
        elif kind == 'cpl':
            Om_c = omega_m_early / h**2
            self.Om_A_cmb = Om_c
            rhoA = Om_c * a**-3
            Om_de0 = 1.0 - self.Om_r - self.Om_b - Om_c
            rhoPsi = Om_de0 * rho_cpl(a, w0, wa)
        elif kind == 'fw':
            OmA = omega_m_early / h**2     # early (CMB) normalisation of A
            self.Om_A_cmb = OmA
            rhoA = OmA * a**-3 * transfer_factor(a, eps, a_c)
            rhoPsi = self._solve_rho_psi(a, rhoA)
        else:
            raise ValueError(kind)
        self.rhoA, self.rhoPsi = rhoA, rhoPsi
        rhoR = self.Om_r * a**-4
        rhoB = self.Om_b * a**-3
        self.rhoB = rhoB
        self.E2 = rhoR + rhoB + rhoA + rhoPsi
        self.Om_m0 = (self.Om_b + rhoA[-1])          # matter fraction today
        self.Om_psi0 = rhoPsi[-1]

    def _solve_rho_psi(self, a, rhoA):
        """Solve d rho_psi / d ln a = -3(1+w_psi) rho_psi
        + 3 rho_A eps u e^{-u}  from a=1 (flatness) by the integrating-factor
        quadrature (linear ODE): with P(x) = 3(1+w_psi), x = ln a,
        rho(x) = e^{-I(x)} [ rho(0) + int_0^x S e^{I} dx' ], I = int_0^x P.
        Cross-checked against solve_ivp/DOP853 in check_background.py."""
        rho_psi1 = 1.0 - self.Om_r - self.Om_b - rhoA[-1]
        x = np.log(a)                       # ascending, x[-1] = 0
        w = self.w0 + self.wa * (1.0 - a)
        P = 3.0 * (1.0 + w)
        u = (a / self.a_c) ** 3
        S = 3.0 * rhoA * self.eps * u * np.exp(-u)
        I = np.concatenate([[0.0], np.cumsum(0.5 * (P[1:] + P[:-1])
                                             * np.diff(x))])
        I = I - I[-1]                       # I(0) = 0 at a = 1
        eI = np.exp(I)
        integrand = S * eI
        J = np.concatenate([[0.0], np.cumsum(0.5 * (integrand[1:]
                                                   + integrand[:-1])
                                              * np.diff(x))])
        J = J - J[-1]
        return (rho_psi1 + J) / eI

    def _interp(self, arr, a):
        return np.exp(np.interp(np.log(a), np.log(self.a_grid),
                                np.log(np.maximum(arr, 1e-300))))

    def E(self, a):
        return np.sqrt(self._interp(self.E2, a))

    def rho_A(self, a):
        return self._interp(self.rhoA, a)

    def rho_psi(self, a):
        # signed interpolation (rho_psi can cross zero at a <~ 0.01 for
        # w0+wa < -1 fiducial points; see check_background output)
        return np.interp(np.log(a), np.log(self.a_grid), self.rhoPsi)

    def rho_b(self, a):
        return self.Om_b * np.asarray(a) ** -3

    def H_over_H0(self, a):
        return self.E(a)

    def w_psi_eff(self, a):
        """Derived effective w of psi from its tabulated density:
        w = -1 - (1/3) d ln rho_psi / d ln a."""
        la = np.log(self.a_grid)
        dlnr = np.gradient(np.log(np.maximum(self.rhoPsi, 1e-300)), la)
        w = -1.0 - dlnr / 3.0
        return np.interp(np.log(a), la, w)


def r_d_Mpc(omega_m_early, omega_b=OMEGA_B):
    """Drag-epoch sound horizon, Aubourg et al. 2015 CAMB-calibrated fit
    (the project's Algorithm v2 choice). omega_nu = 0.000644."""
    om_nu = 0.000644
    return (55.154 * np.exp(-72.3 * (om_nu + 0.0006) ** 2)
            / (omega_m_early ** 0.25351 * omega_b ** 0.12807))
