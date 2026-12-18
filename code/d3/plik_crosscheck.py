#!/usr/bin/env python
"""D3 Alt B spot cross-check (design.md SS8 item 4): at a model's scout
MAP, evaluate the TRUE spectra under the full-plik stack (clipy,
nuisance parameters at the Planck team's shipped reference values,
A_planck = 1.0) and under the plik_lite stack, and report both logL
values and their offset. Point evaluation only -- the offset is NOT
an evidence correction; it documents the plik_lite<->full-plik
distance at the peak for each model.

Usage: plik_crosscheck.py MODEL   (interpreter per theory routing)
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
D3 = os.path.dirname(HERE)
sys.path.insert(0, HERE)
PP = "/home/hatch/workspace/tim-project/growth-run/cobaya_packages"


def main():
    model = sys.argv[1]
    from theory_routes import eval_model
    with open(os.path.join(D3, "results", f"scout_{model}.json")) as f:
        scout = json.load(f)
    theta = scout["theta_map"]
    cl = eval_model(model, theta)

    from cobaya.model import get_model
    from cobaya.likelihoods.planck_2018_highl_plik.TTTEEE import TTTEEE
    defaults = TTTEEE.get_defaults().get("params", {})
    params = {"cl_tag": {"prior": {"min": -0.5, "max": 100000.5},
                         "ref": 0.0}}
    for k, v in defaults.items():
        if isinstance(v, dict) and isinstance(v.get("ref"), dict) \
                and isinstance(v["ref"].get("loc"), (int, float)):
            params[k] = float(v["ref"]["loc"])
    params["A_planck"] = 1.0
    info = {"params": params,
            "theory": {"fixedcl": {"python_path": HERE}},
            "likelihood": {"planck_2018_highl_plik.TTTEEE": None,
                           "planck_2018_lowl.TT": None,
                           "planck_2018_lowl.EE": None},
            "packages_path": PP}
    m = get_model(info)
    m.theory["fixedcl"].register(0, cl["tt"], cl["te"], cl["ee"],
                                 cl["pp"])
    ll, _ = m.loglikes({"cl_tag": 0.0})
    full = {k: float(v) for k, v in zip(m.likelihood, ll)}

    from emu_common import make_logl_evaluator
    lite = make_logl_evaluator()(cl)
    out = {"model": model, "theta_map": theta,
           "logL_fullplik_at_ref_nuisance": float(sum(ll)),
           "fullplik_blocks": full,
           "logL_pliklite_stack": float(lite),
           "offset_fullplik_minus_lite": float(sum(ll) - lite)}
    fn = os.path.join(D3, "results", f"plik_xcheck_{model}.json")
    with open(fn, "w") as f:
        json.dump(out, f, indent=1)
    print(json.dumps(out, indent=1), flush=True)


if __name__ == "__main__":
    main()
