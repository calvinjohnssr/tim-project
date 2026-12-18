#!/usr/bin/env python
"""D3 Stage A pilot — training/test point generation (ΛCDM, stock classy).

LHS sample over the pilot box (design.md §5). Every point is evaluated once,
timed, and saved to disk immediately (training/pilot_lcdm/point_XXXX.npz);
existing points are skipped, so the driver is resumable after VM restarts
(Calvin's checkpoint rule). A JSON manifest with per-point wall times is
rewritten after every point.
"""
import json
import os
import sys
import time

import numpy as np
from scipy.stats import qmc

HERE = os.path.dirname(os.path.abspath(__file__))
D3 = os.path.dirname(HERE)
OUT = os.path.join(D3, "training", "pilot_lcdm")
os.makedirs(OUT, exist_ok=True)

# Pilot box (design.md §5): omega_b, omega_cdm, H0, ln(1e10 A_s), n_s, tau
NAMES = ["omega_b", "omega_cdm", "H0", "ln10As", "n_s", "tau_reio"]
LO = np.array([0.019, 0.09, 55.0, 2.9, 0.90, 0.02])
HI = np.array([0.026, 0.16, 85.0, 3.2, 1.03, 0.10])
N_TRAIN, N_TEST = 256, 64
SEED = 20261217

CLASS_EXTRA = {
    # NOTE (Dec 17, 2026, Stage A): held-phase driver had "tCl,lCl", which
    # makes this classy build's lensed_cl() omit ee/te (KeyError on first
    # point). "tCl,pCl,lCl" returns the full TT/TE/EE/PP set. Bug fix,
    # not a design change; design.md §3 wording updated in the run record.
    "output": "tCl,pCl,lCl",
    "lensing": "yes",
    "non linear": "halofit",
    "l_max_scalars": 2500,
}


def sample_points():
    eng = qmc.LatinHypercube(d=len(NAMES), seed=SEED)
    u = eng.random(n=N_TRAIN + N_TEST)
    return qmc.scale(u, LO, HI)


def run_point(idx, p):
    from classy import Class

    cosmo = Class()
    params = {
        "omega_b": float(p[0]),
        "omega_cdm": float(p[1]),
        "H0": float(p[2]),
        "A_s": float(np.exp(p[3]) * 1e-10),
        "n_s": float(p[4]),
        "tau_reio": float(p[5]),
    }
    params.update(CLASS_EXTRA)
    t0 = time.time()
    cosmo.set(params)
    cosmo.compute()
    cl = cosmo.lensed_cl(2500)
    wall = time.time() - t0
    np.savez_compressed(
        os.path.join(OUT, f"point_{idx:04d}.npz"),
        params=np.array([params[k] for k in
                          ["omega_b", "omega_cdm", "H0", "A_s", "n_s",
                           "tau_reio"]]),
        sample=p,
        ell=cl["ell"],
        tt=cl["tt"], te=cl["te"], ee=cl["ee"], pp=cl["pp"],
        wall=wall,
    )
    cosmo.struct_cleanup()
    cosmo.empty()
    return wall


def main():
    pts = sample_points()
    np.save(os.path.join(OUT, "sample.npy"), pts)
    manifest_path = os.path.join(OUT, "manifest.json")
    manifest = {}
    if os.path.exists(manifest_path):
        with open(manifest_path) as f:
            manifest = json.load(f)
    todo = [i for i in range(N_TRAIN + N_TEST)
            if not os.path.exists(os.path.join(OUT, f"point_{i:04d}.npz"))]
    print(f"[pilot_gen] {len(todo)} points to compute "
          f"({N_TRAIN + N_TEST - len(todo)} already on disk)", flush=True)
    for i in todo:
        wall = run_point(i, pts[i])
        manifest[str(i)] = {"wall_s": wall,
                            "kind": "train" if i < N_TRAIN else "test"}
        with open(manifest_path, "w") as f:
            json.dump(manifest, f, indent=1)
        print(f"[pilot_gen] point {i} done in {wall:.2f}s", flush=True)
    print("[pilot_gen] ALL DONE", flush=True)


if __name__ == "__main__":
    sys.exit(main())
