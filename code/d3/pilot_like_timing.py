#!/usr/bin/env python
"""D3 Stage A pilot — likelihood per-call timing at fixed theory.

Times cobaya loglike evaluations for:
  (i)  plik_lite stack: planck_2018_highl_plik.TTTEEE_lite + lowl.TT + lowl.EE
  (ii) full plik stack: planck_2018_highl_plik.TTTEEE (clipy) + lowl.TT + lowl.EE

Method (v3, Dec 17, 2026 — two measurement traps found and fixed):
  * Trap 1: parameters declared as FIXED values are constants to cobaya;
    values passed to loglikes() for them are ignored, so repeated calls
    are cache hits (~25 us) and logL never changes. All timed parameters
    are therefore declared SAMPLED (prior+ref), as in a real Stage C run.
  * Trap 2: repeated calls with identical sampled inputs are also
    cached. Timings jitter the sampled inputs slightly on every call,
    forcing genuine likelihood recomputation with the theory held fixed
    (theory cost is the CLASS per-point cost, measured separately).
Full-plik nuisance parameters use the cobaya-shipped default specs
(prior+ref+proposal) harvested via the likelihood class's get_defaults().
Output: results/likelihood_timing.json.
"""
import json
import os
import time

HERE = os.path.dirname(os.path.abspath(__file__))
D3 = os.path.dirname(HERE)
PP = "/home/hatch/workspace/tim-project/growth-run/cobaya_packages"
OUT = os.path.join(D3, "results", "likelihood_timing.json")

COSMO = {"omega_b": 0.02236, "omega_cdm": 0.1200, "h": 0.674,
         "A_s": 2.09897e-9, "n_s": 0.9649, "tau_reio": 0.054}
THEORY = {"classy": {"extra_args": {"output": "tCl,pCl,lCl",
                                    "lensing": "yes",
                                    "non linear": "halofit"}}}
LOWL = {"planck_2018_lowl.TT": None, "planck_2018_lowl.EE": None}
A_PLANCK_SAMPLED = {"prior": {"min": 0.9, "max": 1.1}, "ref": 1.0,
                    "proposal": 0.0025}


def ref_point(defaults):
    out = {}
    for k, v in defaults.items():
        if isinstance(v, dict):
            d = v.get("ref")
            if isinstance(d, dict) and isinstance(d.get("loc"), (int, float)):
                out[k] = float(d["loc"])
    return out


def time_stack(name, like_highl, params, base_input, jitter, nrep=9):
    from cobaya.model import get_model

    info = {"params": params, "theory": THEORY,
            "likelihood": {**like_highl, **LOWL}, "packages_path": PP}
    t0 = time.time()
    model = get_model(info)
    build_s = time.time() - t0
    ll, _ = model.loglikes(base_input)
    total = float(sum(ll))
    ts, lls = [], []
    for i in range(nrep):
        inp = dict(base_input)
        for k, scale in jitter.items():
            inp[k] = base_input[k] + scale * (i + 1)
        t0 = time.time()
        ll, _ = model.loglikes(inp)
        ts.append(time.time() - t0)
        lls.append(float(sum(ll)))
    ts_sorted = sorted(ts)
    return {"stack": name, "build_s": build_s, "logL_total": total,
            "per_call_s_all": ts,
            "per_call_s_median": ts_sorted[len(ts) // 2],
            "per_call_s_min": ts_sorted[0],
            "logL_jitter_range": [min(lls), max(lls)]}


def main():
    results = []
    r = time_stack("plik_lite",
                   {"planck_2018_highl_plik.TTTEEE_lite": None},
                   {**COSMO, "A_planck": A_PLANCK_SAMPLED},
                   {"A_planck": 1.0}, {"A_planck": 1e-4})
    print(json.dumps(r, indent=1), flush=True)
    results.append(r)

    from cobaya.likelihoods.planck_2018_highl_plik.TTTEEE import TTTEEE
    defaults = TTTEEE.get_defaults().get("params", {})
    base = ref_point(defaults)
    print(f"[timing] {len(base)} plik params at ref point", flush=True)
    params = dict(COSMO)
    params.update(defaults)
    r = time_stack("full_plik", {"planck_2018_highl_plik.TTTEEE": None},
                   params, base,
                   {"A_planck": 1e-4, "A_cib_217": 1e-3})
    print(json.dumps(r, indent=1), flush=True)
    results.append(r)

    with open(OUT, "w") as f:
        json.dump(results, f, indent=1)
    print(f"[timing] wrote {OUT}", flush=True)


if __name__ == "__main__":
    main()
