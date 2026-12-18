#!/usr/bin/env python3
"""
MF-1 -- the Medium Field (first construction). Background module.

Action (dark sector):  L_med = F(X),  X = phi_dot^2/2 (homogeneous),
    F(X) = rho_* [ -1 + (B/n) (X/X_*)^n ],   X_* = rho_*  (INPUT convention),
    n > 1 a pure number (the medium's stiffness index), B > 0 dimensionless.

Derived (model document SS2-3; xi = X/X_*):
  F_X = B xi^(n-1)                       (dimensionless; rho_*/X_* = 1)
  rho_med(a) = rho_* + rho_dust(a),
  rho_dust(a) = rho_dust,0 * a^(-3n/(n-1/2))
  p_med = -rho_* + w_d rho_dust,   w_d = 1/(2n-1)   (constant)
  c_s^2 = F_X/(F_X + 2X F_XX) = 1/(2n-1) = w_d      (constant, derived
                                                     identity of the
                                                     power-law medium)
  charge: a^3 xi^(n-1/2) = const  =>  xi(a) = a^(-3/(n-1/2)) on the
  trajectory normalised to xi(1) = 1 (the constant is absorbed into B;
  xi drops out of every observable).

Parametrisation for sampling: (h, omega_m0, log10 n), omega_m0 = today's
total matter-like omega (baryons + medium dust part), LCDM convention.
Flatness: Omega_L = 1 - Omega_r - Omega_m0 = rho_*/rho_crit0.
omega_b = 0.02236, omega_r = 4.18e-5 (project conventions).
Densities carried as Omega_i(a) = rho_i(a)/rho_crit0.
"""
import numpy as np

OMEGA_B = 0.02236
OMEGA_R = 4.18e-5


class MediumBackground:
    def __init__(self, h=0.674, omega_m0=None, log10_n=5.0, n_grid=4000):
        self.h = h
        self.n = 10.0 ** log10_n
        self.w_d = 1.0 / (2.0 * self.n - 1.0)
        self.cs2_const = self.w_d
        self.dust_exp = 3.0 * self.n / (self.n - 0.5)   # rho_dust ~ a^-exp
        self.Om_b = OMEGA_B / h ** 2
        self.Om_r = OMEGA_R / h ** 2
        Om_m0 = omega_m0 / h ** 2
        self.Om_m0 = Om_m0
        self.Om_dust0 = Om_m0 - self.Om_b
        self.Om_L = 1.0 - self.Om_r - Om_m0
        if self.Om_L <= 0 or self.Om_dust0 <= 0:
            raise ValueError('unphysical densities')
        # B from rho_dust(1): rho_dust,0 = rho_* B (2 - 1/n) xi(1)^n, xi(1)=1
        self.B = (self.Om_dust0 / self.Om_L) / (2.0 - 1.0 / self.n)
        a = np.geomspace(1e-4, 1.0, n_grid)
        self.a_grid = a
        self.rho_dust = self.Om_dust0 * a ** (-self.dust_exp)
        self.rho_med = self.Om_L + self.rho_dust
        self.p_med = -self.Om_L + self.w_d * self.rho_dust
        self.w = self.p_med / self.rho_med
        self.cs2 = np.full_like(a, self.cs2_const)
        self.rhoB = self.Om_b * a ** -3
        self.rhoR = self.Om_r * a ** -4
        self.E2 = self.rhoR + self.rhoB + self.rho_med
        # Adiabatic sound speed: p = -rho_* + w_d rho_dust and
        # rho = rho_* + rho_dust with rho_* constant, so
        # c_a^2 = dp/drho = w_d EXACTLY (affine equation of state).
        # (Numerical differentiation of w(a) was tried first and showed
        # endpoint gradient noise ~1e-3; the analytic value is exact.)
        self.ca2 = np.full_like(a, self.w_d)
        # drag-epoch effective matter density for the Aubourg r_d fit and
        # the early-boost diagnostic: rho_dust(a_d) a_d^3 / rho_dust,0.
        a_d = 1.0 / 1060.0
        rho_dust_d = self.Om_dust0 * a_d ** (-self.dust_exp)
        self.omega_m_early_eff = (self.Om_b + rho_dust_d) * a_d ** 3 * h ** 2
        self.early_boost = (rho_dust_d * a_d ** 3) / self.Om_dust0

    def _ip(self, tab, a):
        return np.interp(np.log(a), np.log(self.a_grid), tab)

    def E(self, a):
        return np.sqrt(self._ip(self.E2, a))

    def rho_dust_of(self, a):
        return self._ip(self.rho_dust, a)

    def rho_med_of(self, a):
        return self._ip(self.rho_med, a)

    def w_of(self, a):
        return self._ip(self.w, a)

    def cs2_of(self, a):
        return self.cs2_const

    def ca2_of(self, a):
        return self._ip(self.ca2, a)

    def rho_b(self, a):
        return self.Om_b * np.asarray(a) ** -3


def r_d_Mpc(omega_m_early, omega_b=OMEGA_B):
    """Aubourg et al. 2015 fit -- the project's Algorithm v2 / growth-run
    choice, imported unchanged for comparability."""
    om_nu = 0.000644
    return (55.154 * np.exp(-72.3 * (om_nu + 0.0006) ** 2)
            / (omega_m_early ** 0.25351 * omega_b ** 0.12807))
