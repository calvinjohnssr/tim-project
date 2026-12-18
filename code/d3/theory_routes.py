"""D3 theory routes (design.md SS3, Alt A amendment SS8).

One function: eval_model(model, theta) -> dict with lensed Cl arrays in
FIRAS muK^2 (raw classy K^2 converted at load, factor (2.7255e6)^2 --
the Stage A units trap), ell to LMAX=2508 (plik range, no padding).

Parameter vectors (frozen priors in predictions-ledger.md):
  shared 6: omega_b, omega_cdm, H0, ln10As, n_s, tau_reio
  cpl : + w0, wa
  fwE : + w0, wa, eps_ex, a_c     (omega_cdm = EARLY normalisation of A)
  fwM : + w0, wa, eps_ex, a_c     (needs the fork M extension; gate first)
  mf1 : shared with omega_cdm slot = omega_dust, + log10n

Interpreter routing: lcdm/cpl run under stock .venv-d2; fwE/fwM/mf1 run
under the growth-run fork venv (class-fork/.venv-f) because they need
the TAB fluid mode. MF-1 uses the fork TAB single-fluid route of
design.md SS3 (total dark sector as ONE fluid: w(a) table from the
derived MF-1 w(a), cs2_fld = 1/(2n-1) exactly, c_vis = 0).
"""
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
D3 = os.path.dirname(HERE)
GR = "/home/hatch/workspace/tim-project/growth-run"
OMC = "/home/hatch/workspace/tim-project/own-model/code"
sys.path.insert(0, os.path.join(GR, "code"))
sys.path.insert(0, OMC)

LMAX = 2508
TCMB_UK2 = (2.7255e6) ** 2

SHARED = ["omega_b", "omega_cdm", "H0", "ln10As", "n_s", "tau_reio"]
NAMES = {
    "lcdm": SHARED,
    "cpl": SHARED + ["w0", "wa"],
    "fwE": SHARED + ["w0", "wa", "eps_ex", "a_c"],
    "fwM": SHARED + ["w0", "wa", "eps_ex", "a_c"],
    "mf1": SHARED + ["log10n"],
}
# frozen prior box (predictions-ledger, Dec 17 2026)
LOHI = {
    "omega_b": (0.019, 0.026), "omega_cdm": (0.09, 0.16),
    "H0": (55.0, 85.0), "ln10As": (2.9, 3.2), "n_s": (0.90, 1.03),
    "tau_reio": (0.02, 0.10), "w0": (-2.0, 0.0), "wa": (-3.0, 2.0),
    "eps_ex": (0.0, 0.30), "a_c": (0.30, 1.0), "log10n": (1.0, 7.0),
}
CLASS_EXTRA = {"output": "tCl,pCl,lCl", "lensing": "yes",
               "non linear": "halofit", "l_max_scalars": LMAX}

_table_counter = [0]


def _write_table(a, w, tag):
    _table_counter[0] += 1
    path = os.path.join(D3, "training", f"_wtable_{tag}_{os.getpid()}.dat")
    with open(path, "w") as f:
        for ai, wi in zip(a, w):
            f.write(f"{ai:.10e} {wi:.10e}\n")
    return path


def _base_params(p):
    return {"omega_b": float(p["omega_b"]),
            "omega_cdm": float(p["omega_cdm"]), "H0": float(p["H0"]),
            "A_s": float(np.exp(p["ln10As"]) * 1e-10),
            "n_s": float(p["n_s"]), "tau_reio": float(p["tau_reio"])}


def _run_class(params):
    from classy import Class
    c = Class()
    params = dict(params)
    params.update(CLASS_EXTRA)
    c.set(params)
    c.compute()
    cl = c.lensed_cl(LMAX)
    out = {"ell": cl["ell"], "tt": cl["tt"] * TCMB_UK2,
           "te": cl["te"] * TCMB_UK2, "ee": cl["ee"] * TCMB_UK2,
           "pp": cl["pp"]}
    c.struct_cleanup()
    c.empty()
    return out


def eval_model(model, theta, workdir=None):
    names = NAMES[model]
    p = dict(zip(names, np.asarray(theta, dtype=float)))
    base = _base_params(p)
    if model == "lcdm":
        return _run_class(base)
    if model == "cpl":
        base.update({"Omega_Lambda": 0.0, "w0_fld": float(p["w0"]),
                     "wa_fld": float(p["wa"]), "cs2_fld": 1.0})
        return _run_class(base)
    if model in ("fwE", "fwM"):
        import backgrounds as bgmod
        b = bgmod.Background("fw", h=p["H0"] / 100.0,
                             omega_m_early=p["omega_cdm"], w0=p["w0"],
                             wa=p["wa"], eps=p["eps_ex"], a_c=p["a_c"],
                             n_grid=4000)
        a_tab = np.geomspace(1e-3, 1.0, 600)
        w_tab = b.w_psi_eff(a_tab)
        table = _write_table(a_tab, w_tab, model)
        base.update({"Omega_fld": float(b.Om_psi0),
                     "fluid_equation_of_state": "TAB",
                     "wpsi_table_file": table, "cs2_fld": 1.0,
                     "gdm_eps": float(p["eps_ex"]),
                     "gdm_ac": float(p["a_c"])})
        if model == "fwM":
            base["gdm_M"] = 1.0  # fork extension flag (Stage B gate item)
            # the rocket term lives in the Newtonian-gauge Euler
            # equation; in synchronous gauge theta_cdm is gauged to
            # zero and the term has no operand (apply_patch_m.py).
            base["gauge"] = "newtonian"
        return _run_class(base)
    if model == "mf1":
        import medium as md
        h = p["H0"] / 100.0
        b = md.MediumBackground(h=h, omega_m0=p["omega_cdm"] + 0.02236,
                                log10_n=p["log10n"], n_grid=8000)
        a_tab = np.geomspace(1e-4, 1.0, 2000)
        w_tab = b.w_of(a_tab)
        table = _write_table(a_tab, w_tab, model)
        base["omega_cdm"] = 0.0
        base.update({"Omega_Lambda": 0.0,
                     "Omega_fld": float(b.Om_L + b.Om_dust0),
                     "fluid_equation_of_state": "TAB",
                     "wpsi_table_file": table,
                     "cs2_fld": float(b.cs2_const)})
        return _run_class(base)
    raise ValueError(model)


def prior_box(model):
    names = NAMES[model]
    lo = np.array([LOHI[n][0] for n in names])
    hi = np.array([LOHI[n][1] for n in names])
    return names, lo, hi
