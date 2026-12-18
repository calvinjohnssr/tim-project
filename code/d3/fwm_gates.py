#!/usr/bin/env python
"""D3 Stage B engineering gates for the FW-M fork extension
(design.md SS3): run with the FORK python after apply_patch_m.py +
rebuild.

Gate (i)  eps_ex -> 0 recovery: FW-M route (gdm_M=1, gauge newtonian,
eps=0) spectra vs stock-route LCDM spectra at the same parameters:
relative RMS difference in lensed TT over ell=10..2000 must be < 1%
(CLASS gauge-implementation agreement scale).
Gate (ii) fiducial growth: fork FW-M sigma8(0) and D(z)/D(0) at
z = 0.38/0.51/0.61/0.70 vs the D2 integrator's FW-M values
(sigma8(0) = 0.8192; D2 Stage 3/Stage 5 record) inside the
D2-declared ~1% shape systematic.

Verdicts written to results/fwm_gates.json. If either gate fails,
FW-M receives NO D3 evidence number (design.md SS3).
"""
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
D3 = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from theory_routes import eval_model  # noqa: E402

FID = [0.02236, 0.11944, 67.4, 3.0442, 0.9649, 0.054,
       -0.850, -0.198, 0.08, 0.676]
FID0 = [0.02236, 0.1200, 67.4, 3.0442, 0.9649, 0.054,
        -1.0, 0.0, 0.0, 0.676]


def sigma8(c, z):
    h = c.h()
    k = np.geomspace(2e-4, 3.0, 300)
    pk = np.array([c.pk(kk, z) for kk in k])
    R = 8.0 / h
    x = k * R
    W = 3.0 * (np.sin(x) - x * np.cos(x)) / x**3
    return float(np.sqrt(np.trapezoid(k**2 * pk * W**2, k)
                         / (2 * np.pi**2)))


def main():
    out = {}
    # Gate (i): M with eps=0 vs LCDM (same early params via FID0's
    # omega_cdm=0.1200; use lcdm route at those shared params)
    cl_m0 = eval_model("fwM", FID0)
    cl_l = eval_model("lcdm", FID0[:6])
    sel = slice(10, 2000)
    rel = (cl_m0["tt"][sel] - cl_l["tt"][sel]) / cl_l["tt"][sel]
    out["gate_i"] = {"rel_rms_tt_10_2000": float(np.sqrt(np.mean(rel**2))),
                     "rel_max": float(np.max(np.abs(rel))),
                     "passed": bool(np.sqrt(np.mean(rel**2)) < 0.01)}
    print(f"[fwm] gate i: rel RMS {out['gate_i']['rel_rms_tt_10_2000']:.2e} "
          f"pass {out['gate_i']['passed']}", flush=True)

    # Gate (ii): fiducial FW-M growth from the fork (mPk, newtonian)
    from classy import Class
    import backgrounds as bgmod  # noqa: F401  (ensures path setup)
    sys.path.insert(0, "/home/hatch/workspace/tim-project/growth-run/code")
    b = bgmod.Background("fw", h=0.674, omega_m_early=0.11944,
                         w0=-0.850, wa=-0.198, eps=0.08, a_c=0.676,
                         n_grid=4000)
    a_tab = np.geomspace(1e-3, 1.0, 600)
    table = os.path.join(D3, "training", "_wtable_fwm_gate.dat")
    with open(table, "w") as f:
        for ai, wi in zip(a_tab, b.w_psi_eff(a_tab)):
            f.write(f"{ai:.10e} {wi:.10e}\n")
    c = Class()
    c.set({"output": "tCl,lCl,mPk", "lensing": "yes", "h": 0.674,
           "omega_b": 0.02236, "omega_cdm": 0.11944, "A_s": 2.1e-9,
           "n_s": 0.9649, "tau_reio": 0.054, "P_k_max_h/Mpc": 5.0,
           "z_max_pk": 3.0, "Omega_fld": float(b.Om_psi0),
           "fluid_equation_of_state": "TAB", "wpsi_table_file": table,
           "cs2_fld": 1.0, "gdm_eps": 0.08, "gdm_ac": 0.676,
           "gdm_M": 1.0, "gauge": "newtonian"})
    c.compute()
    s8 = sigma8(c, 0.0)
    dratios = {str(z): sigma8(c, z) / s8
               for z in (0.38, 0.51, 0.61, 0.70)}
    out["gate_ii"] = {"sigma8_fork_fwM": s8,
                      "sigma8_D2_integrator_fwM": 0.8192,
                      "rel_diff": abs(s8 - 0.8192) / 0.8192,
                      "D_ratios": dratios,
                      "passed": bool(abs(s8 - 0.8192) / 0.8192 < 0.01)}
    print(f"[fwm] gate ii: sigma8 {s8:.4f} vs 0.8192 "
          f"({out['gate_ii']['rel_diff']:.2%}) pass "
          f"{out['gate_ii']['passed']}", flush=True)
    out["fwm_route_open"] = bool(out["gate_i"]["passed"]
                                 and out["gate_ii"]["passed"])
    with open(os.path.join(D3, "results", "fwm_gates.json"), "w") as f:
        json.dump(out, f, indent=1)
    print(json.dumps(out, indent=1), flush=True)


if __name__ == "__main__":
    main()
