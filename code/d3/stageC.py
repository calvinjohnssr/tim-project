#!/usr/bin/env python
"""D3 Stage C — evidence for one model from its validated emulator.

dynesty (nlive=600, dlogz=0.05, checkpoint_every=60 s with the D2 dill
fix; resume-on-restart) over the frozen prior box, loglike = plik_lite
stack ("nuisance-marginalised plik (plik_lite)") evaluated on emulator
spectra via the FixedCl harness. Only runs if emulators/<model>.pkl
exists, i.e. the Stage B gate passed — a failed gate means no number,
enforced here, not by convention.

Products (results/stageC_<model>[_<mode>].json): lnZ_dynesty +/-
sampler error, Laplace-at-MAP cross-check (from the scout Hessian,
same stack; P1(d) — flagged invalid if the MAP sits in a flat
direction, judged by the scout eigenvalue clipping), posterior
containment fraction inside the validated ellipsoid (D3-P5),
MAP-point full-plik spot cross-check is a separate script.

Usage: stageC.py MODEL [base|half|double]
  half/double: prior-sensitivity runs (P1(c)) — widths of the
  NON-SHARED parameters halved/doubled about the scout MAP (shared
  parameters untouched), nlive=300, labelled sensitivity-grade.
"""
import json
import os
import pickle
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
D3 = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from theory_routes import NAMES, prior_box  # noqa: E402
from emu_common import make_logl_evaluator  # noqa: E402

SHARED = set(NAMES["lcdm"])


def load_emulator(model):
    with open(os.path.join(D3, "emulators", f"{model}.pkl"), "rb") as f:
        return pickle.load(f)


def make_predictor(art):
    pca, n_comp = art["pca"], art["n_comp"]
    fac_ell = np.arange(2, 2509)
    fac = fac_ell * (fac_ell + 1) / (2 * np.pi)
    n = len(fac_ell)
    template_pp = None

    def predict(theta):
        Xs = art["xsc"].transform(np.atleast_2d(theta))
        Zh = art["predict_z"](Xs) * art["zsd"] + art["zmu"]
        Zfull = np.zeros((1, pca.n_components_))
        Zfull[:, :n_comp] = Zh
        Y = pca.inverse_transform(Zfull) * art["ysd"] + art["ymu"]
        r = Y[0]
        cl = {}
        for j, k in enumerate(("tt", "te", "ee")):
            arr = np.zeros(2509)
            arr[2:] = r[j * n:(j + 1) * n] / fac
            cl[k] = arr
        cl["pp"] = template_pp
        return cl

    return predict


def main():
    model = sys.argv[1]
    mode = sys.argv[2] if len(sys.argv) > 2 else "base"
    art = load_emulator(model)
    predict = make_predictor(art)
    # pp template: emulator carries pp of the scout MAP point's true
    # spectrum if stored; else zeros are NOT acceptable -- load the
    # first focused point's pp as shape template is wrong too. The
    # emulator artefact stores pp via a focused point at save time;
    # fall back: use pp from the scout cache's best point is not
    # stored, so require the artefact to carry it.
    if art.get("pp_template") is None:
        raise RuntimeError("emulator artefact lacks pp_template")
    predict.__defaults__ = None
    names, lo0, hi0 = prior_box(model)
    with open(os.path.join(D3, "results", f"scout_{model}.json")) as f:
        scout = json.load(f)
    xmap = np.array(scout["theta_map"])
    cov = np.array(scout["cov"])
    cov_inv = np.linalg.pinv(cov)
    lo, hi = lo0.copy(), hi0.copy()
    if mode in ("half", "double"):
        fac = 0.5 if mode == "half" else 2.0
        for i, n in enumerate(names):
            if n not in SHARED:
                c = xmap[i]
                w = (hi0[i] - lo0[i]) * fac
                lo[i] = max(lo0[i], c - w / 2) if fac < 1 else c - w / 2
                hi[i] = min(hi0[i], c + w / 2) if fac < 1 else c + w / 2
                if fac > 1:  # doubled widths may extend past the box;
                    lo[i] = c - w / 2  # that IS the sensitivity question
                    hi[i] = c + w / 2
    logl_ev = make_logl_evaluator()
    state = {"outside": 0, "total": 0}

    def loglike(theta):
        cl = predict(np.asarray(theta))
        cl["pp"] = art["pp_template"]
        state["total"] += 1
        d2 = float((theta - xmap) @ cov_inv @ (theta - xmap))
        if d2 > 25.0:
            state["outside"] += 1
        try:
            return logl_ev(cl)
        except Exception:
            return -1e100

    def ptform(u):
        return lo + u * (hi - lo)

    import dynesty
    import dynesty.utils
    import dill
    dynesty.utils.pickle_module = dill
    ckdir = os.path.join(D3, "checkpoints")
    os.makedirs(ckdir, exist_ok=True)
    ckpt = os.path.join(ckdir, f"stageC_{model}_{mode}.save")
    nlive = 600 if mode == "base" else 300
    sampler = None
    if os.path.exists(ckpt) and os.path.getsize(ckpt) > 0:
        try:
            sampler = dynesty.NestedSampler.restore(ckpt)
            sampler.run_nested(dlogz=0.05, print_progress=False,
                               checkpoint_file=ckpt, checkpoint_every=60,
                               resume=True)
        except Exception:
            sampler = None
    if sampler is None:
        sampler = dynesty.NestedSampler(loglike, ptform, len(names),
                                        nlive=nlive, bound="multi",
                                        sample="unif")
        sampler.run_nested(dlogz=0.05, print_progress=False,
                           checkpoint_file=ckpt, checkpoint_every=60)
    res = sampler.results
    samples = res.samples
    d2s = np.einsum("ij,jk,ik->i", samples - xmap, cov_inv, samples - xmap)
    wts = np.exp(res.logwt - res.logz[-1])
    frac_out = float(np.sum(wts[d2s > 25.0]))
    # Laplace cross-check (base mode only): scout Hessian, same stack
    lap = None
    if mode == "base":
        H = np.array(scout["hessian"])
        sign, logdet = np.linalg.slogdet(H)
        vol = float(np.prod(hi0 - lo0))
        if sign > 0:
            lap = float(scout["logL_map"] + 0.5 * len(names)
                        * np.log(2 * np.pi) - 0.5 * logdet - np.log(vol))
    out = {"model": model, "mode": mode, "names": names,
           "stack": "nuisance-marginalised plik (plik_lite) + lowl.TT "
                    "+ lowl.EE; A_planck fixed 1.0; lensing likelihood "
                    "excluded",
           "lnZ_dynesty": float(res.logz[-1]),
           "lnZ_dynesty_err": float(res.logzerr[-1]),
           "lnZ_laplace_scout": lap,
           "laplace_validity": ("scout eigenvalues were clipped "
                                "(flat direction present) -- Laplace "
                                "indicative only"
                                if scout["eigvals_clipped"] else "ok"),
           "ncall": int(np.sum(res.ncall)),
           "posterior_frac_outside_ellipsoid": frac_out,
           "loglike_calls_outside_ellipsoid_frac":
               state["outside"] / max(state["total"], 1),
           "prior_lo": lo.tolist(), "prior_hi": hi.tolist()}
    fn = os.path.join(D3, "results", f"stageC_{model}_{mode}.json")
    with open(fn, "w") as f:
        json.dump(out, f, indent=1)
    print(json.dumps(out, indent=1), flush=True)


if __name__ == "__main__":
    main()
