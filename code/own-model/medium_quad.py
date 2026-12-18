#!/usr/bin/env python3
"""MF-0 -- the quadratic-minimum medium (FIRST ATTEMPT, superseded).
Kept for the appendix of the model document: its recombination-gate
failure is computed, not asserted.

L = F(X), F = rho_*[-1 + (kappa/2)(X/X_* - 1)^2], X_* = rho_*.
gamma = X/X_* - 1; charge: a^3 gamma sqrt(1+gamma) = Q.
rho_dust = rho_* kappa gamma (2 + 3 gamma/2); c_s^2 = gamma/(3(1+gamma)-1).
"""
import numpy as np
from scipy.optimize import brentq

OMEGA_B = 0.02236
OMEGA_R = 4.18e-5


def gamma0_from_densities(Om_dust0, Om_L, kappa):
    R = Om_dust0 / (Om_L * kappa)
    # rationalised root of 1.5 g^2 + 2 g - R = 0 (stable for R -> 0)
    return 2.0 * R / (2.0 + np.sqrt(4.0 + 6.0 * R))


def gamma_of_a(a, Q):
    a = np.asarray(a, dtype=float)
    rhs = Q * a ** -3
    g = np.where(rhs < 1.0, rhs, rhs ** (2.0 / 3.0))
    for _ in range(80):
        xi = 1.0 + g
        f = g * np.sqrt(xi) - rhs
        df = np.sqrt(xi) + g / (2.0 * np.sqrt(xi))
        step = f / df
        g = np.maximum(g - step, 0.0)
        if np.max(np.abs(step) / (1.0 + g)) < 1e-13:
            break
    return g


def tail_diagnostics(h=0.674, omega_m0=0.1430, log10_kappa=6.0):
    Om_b = OMEGA_B / h ** 2
    Om_r = OMEGA_R / h ** 2
    Om_m0 = omega_m0 / h ** 2
    Om_dust0 = Om_m0 - Om_b
    Om_L = 1.0 - Om_r - Om_m0
    kap = 10.0 ** log10_kappa
    g0 = gamma0_from_densities(Om_dust0, Om_L, kap)
    Q = g0 * np.sqrt(1.0 + g0)
    a_d = 1.0 / 1060.0
    gd = float(gamma_of_a(np.array([a_d]), Q)[0])
    rho_dust_d = Om_L * kap * gd * (2.0 + 1.5 * gd)
    dust_a3 = Om_dust0 * a_d ** -3
    rho_r_d = Om_r * a_d ** -4
    return {'gamma0': g0, 'cs2_0': g0 / (3 * (1 + g0) - 1),
            'gamma_rec': gd,
            'tail_over_rho_r_recomb': (rho_dust_d - dust_a3) / rho_r_d,
            'tail_over_rho_dust_recomb': (rho_dust_d - dust_a3) / dust_a3}


if __name__ == '__main__':
    for lk in (6.0, 9.0, 12.0, 15.0):
        d = tail_diagnostics(log10_kappa=lk)
        print(f"log10 kappa={lk:4.0f}  gamma0={d['gamma0']:.3e}  "
              f"cs2(0)={d['cs2_0']:.3e}  gamma_rec={d['gamma_rec']:.3e}  "
              f"tail/rho_r@rec={d['tail_over_rho_r_recomb']:.3e}  "
              f"tail/dust@rec={d['tail_over_rho_dust_recomb']:.3e}")
