#!/usr/bin/env python
"""D3 Alt A scout stage (design.md SS8 item 1): locate the Planck
posterior peak for one model under the Stage C stack (plik_lite +
lowl.TT + lowl.EE) by direct CLASS evaluations, then estimate the
covariance from the numerical Hessian of -logL at the MAP.

Evaluations are cached to disk (results/scout_cache_<model>.json,
rewritten every eval -- checkpoint discipline), so a VM restart or a
re-run resumes where it stopped. Optimiser: bounded Powell from the
model's registered start point. Hessian: central differences with
per-parameter steps ~0.5 sigma; covariance = H^-1 with eigenvalues
clipped at (prior width)^2 so flat directions (e.g. MF-1 log10n) give
a prior-limited ellipsoid rather than a singular one -- the clipping
is reported in the output JSON.

Usage: scout.py MODEL    (interpreter per theory_routes routing)
"""
import json
import os
import sys

import numpy as np
from scipy.optimize import minimize

HERE = os.path.dirname(os.path.abspath(__file__))
D3 = os.path.dirname(HERE)
sys.path.insert(0, HERE)

from theory_routes import NAMES, eval_model, prior_box  # noqa: E402
from emu_common import make_logl_evaluator  # noqa: E402

FID = [0.02236, 0.1200, 67.4, 3.0442, 0.9649, 0.054]
STARTS = {
    "lcdm": FID,
    "cpl": FID + [-0.90, -0.30],
    "fwE": [0.02236, 0.11944, 67.4, 3.0442, 0.9649, 0.054,
            -0.850, -0.198, 0.08, 0.676],
    "fwM": [0.02236, 0.11944, 67.4, 3.0442, 0.9649, 0.054,
            -0.850, -0.198, 0.08, 0.676],
    "mf1": [0.02236, 0.12064, 67.4, 3.0442, 0.9649, 0.054, 5.0],
}
HSTEP = {"omega_b": 1.5e-4, "omega_cdm": 1.2e-3, "H0": 0.5,
         "ln10As": 0.015, "n_s": 0.004, "tau_reio": 0.007,
         "w0": 0.15, "wa": 0.4, "eps_ex": 0.03, "a_c": 0.10,
         "log10n": 0.5}


def main():
    model = sys.argv[1]
    names, lo, hi = prior_box(model)
    cache_path = os.path.join(D3, "results", f"scout_cache_{model}.json")
    cache = {}
    if os.path.exists(cache_path):
        with open(cache_path) as f:
            cache = json.load(f)
    logl = make_logl_evaluator()
    n_new = [0]

    def neglogl(theta):
        theta = np.asarray(theta, dtype=float)
        if np.any(theta < lo) or np.any(theta > hi):
            return 1e6 + 1e3 * float(np.sum(np.maximum(lo - theta, 0)
                                           + np.maximum(theta - hi, 0)))
        key = ",".join(f"{v:.8f}" for v in theta)
        if key in cache:
            return -cache[key]
        try:
            cl = eval_model(model, theta)
            val = logl(cl)
        except Exception as e:
            # CLASS failure at a trial point: large penalty, not
            # cached (a transient failure must not poison the cache),
            # optimiser/Hessian route around it instead of crashing.
            print(f"[scout:{model}] eval FAILED at {theta}: "
                  f"{type(e).__name__}: {str(e)[:200]}", flush=True)
            return 1e6
        cache[key] = val
        n_new[0] += 1
        with open(cache_path, "w") as f:
            json.dump(cache, f)
        print(f"[scout:{model}] eval {len(cache)} logL={val:.3f}", flush=True)
        return -val

    # Dec 18, 2026 fix: the old code set res=None on BOTH branches and
    # then tested `if res is None: pass`, so the optimiser never ran
    # and xmap was unbound on the normal path (CPL scout crash).
    skip_opt = bool(os.environ.get("SCOUT_SKIP_OPT")) and bool(cache)
    if skip_opt:
        # take the best cached point as the MAP and go straight to
        # the Hessian (used when the optimiser has plateaued within
        # ~0.05 logL of the peak -- the ellipsoid centre does not
        # need more precision than that)
        best_key = max(cache, key=lambda k: cache[k])
        xmap = np.array([float(v) for v in best_key.split(",")])
        f0 = -cache[best_key]
        print(f"[scout:{model}] SKIP_OPT: MAP from cache logL="
              f"{-f0:.3f} at {xmap}", flush=True)
        x0 = xmap
    else:
        x0 = np.array(STARTS[model], dtype=float)
    # Nelder-Mead with a ~1-sigma initial simplex: Powell's line
    # searches wandered into deep-tail points (logL ~ -700) and burned
    # the evaluation budget; the cached evaluations are reused, so
    # switching optimiser loses nothing.
    if skip_opt:
        pass  # SCOUT_SKIP_OPT path: xmap/f0 already set
    else:
        steps = np.array([HSTEP[n] for n in names]) * 2.0
        simplex = [x0]
        for i in range(len(names)):
            x = x0.copy(); x[i] = min(hi[i], x[i] + steps[i])
            simplex.append(x)
        res = minimize(neglogl, x0, method="Nelder-Mead",
                       options={"initial_simplex": np.array(simplex),
                                "maxiter": 1200, "xatol": 1e-3,
                                "fatol": 1e-2, "adaptive": True})
        xmap = res.x
        f0 = float(res.fun)
        print(f"[scout:{model}] MAP logL={-f0:.3f} at {xmap}", flush=True)

    d = len(names)
    step = np.array([HSTEP[n] for n in names])
    H = np.zeros((d, d))
    for i in range(d):
        ei = np.zeros(d); ei[i] = step[i]
        fp = neglogl(xmap + ei); fm = neglogl(xmap - ei)
        H[i, i] = (fp - 2 * f0 + fm) / step[i] ** 2
    for i in range(d):
        for j in range(i + 1, d):
            ei = np.zeros(d); ei[i] = step[i]
            ej = np.zeros(d); ej[j] = step[j]
            fpp = neglogl(xmap + ei + ej); fpm = neglogl(xmap + ei - ej)
            fmp = neglogl(xmap - ei + ej); fmm = neglogl(xmap - ei - ej)
            H[i, j] = H[j, i] = (fpp - fpm - fmp + fmm) / (4 * step[i]
                                                           * step[j])
    cov_raw = np.linalg.pinv(H)
    # clip eigenvalues at (prior width)^2 per axis scale
    w, V = np.linalg.eigh(cov_raw)
    width2 = float(np.max((hi - lo) ** 2))
    clipped = w > width2
    w_clip = np.minimum(w, width2)
    # Dec 22, 2026 fix (CPL scout investigation): floor NEGATIVE
    # eigenvalues. The central-difference Hessian can come out
    # indefinite when a mixed partial is differenced across the
    # plik cliff face at the registered steps (CPL: HSTEP w0/wa =
    # 0.15/0.4 is ~12 sigma of the local width; the (w0, wa) block
    # alone has cross/sqrt(diag prod) = 1.18 > 1), so pinv(H)
    # carries a negative eigenvalue (CPL: -2.77e-4; FW-E: -1.82).
    # The old code clipped only from above, so the stored cov was
    # not positive definite and gen_focused's Cholesky rejected it
    # on every resume -- no focused pool, no emulator, no Stage C
    # number, permanently. Mirror each negative eigenvalue to its
    # absolute value (same order as the neighbouring measured
    # widths); positive eigenvalues are untouched. The cov only
    # shapes the emulator training ellipsoid and the Stage C
    # containment diagnostic; the evidence integral (dynesty over
    # the frozen prior box) does not use it. Disclosed in the
    # output JSON as eigvals_floored, like eigvals_clipped.
    floored = w_clip < 0
    w_clip = np.where(floored, np.abs(w_clip), w_clip)
    cov = (V * w_clip) @ V.T
    cov = 0.5 * (cov + cov.T)
    out = {"model": model, "names": names,
           "theta_map": xmap.tolist(), "logL_map": -f0,
           "chi2_map": 2 * f0, "cov": cov.tolist(),
           "cov_raw_eigvals": w.tolist(),
           "eigvals_clipped": bool(np.any(clipped)),
           "eigvals_floored": bool(np.any(floored)),
           "hessian": H.tolist(), "n_cache_evals": len(cache),
           "n_new_evals": n_new[0]}
    outp = os.path.join(D3, "results", f"scout_{model}.json")
    with open(outp, "w") as f:
        json.dump(out, f, indent=1)
    print(f"[scout:{model}] wrote {outp}; sigma="
          f"{np.sqrt(np.diag(cov))}", flush=True)


if __name__ == "__main__":
    main()
