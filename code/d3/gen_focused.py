#!/usr/bin/env python
"""D3 Alt A focused training generation (design.md SS8 item 1).

Draws points from the ~5 sigma ellipsoid of the model's scout result
(results/scout_<model>.json): whitened coordinates z with
theta = MAP + L z, L = chol(cov), sampled as a truncated standard
normal conditioned on ||z|| <= R (R = 5), intersected with the frozen
prior box (rejection). The full pool (POOL train + N_VALID held-out)
is drawn ONCE into sample.npy (drawing is cheap; evaluation is the
cost). Each invocation evaluates the first N_TOTAL pool training
points not yet on disk; every point is saved immediately
(training/focused_<model>/point_XXXXXX.npz + manifest.json rewritten
per point), so the driver is resumable and skips existing points
(Calvin's checkpoint rule). Raising N_TOTAL on a later invocation
extends the same pool -- tranches are prefixes of one design.

Held-out validation points (kind="valid", the last N_VALID pool
entries) are drawn from the same distribution; the accuracy gate is
evaluated on them, never on training points.

Usage: gen_focused.py MODEL N_TOTAL [--valid N_VALID]
Interpreter per theory_routes routing (fork python for fwE/fwM/mf1).
"""
import json
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
D3 = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from theory_routes import eval_model, prior_box  # noqa: E402

R_ELL = 5.0
POOL = 30000


def draw(rng, center, L, lo, hi, n):
    out = []
    tries = 0
    while len(out) < n:
        z = rng.standard_normal((max(4 * (n - len(out)), 256),
                                 len(center)))
        r = np.linalg.norm(z, axis=1)
        z = z[r <= R_ELL]
        th = center + z @ L.T
        ok = np.all((th >= lo) & (th <= hi), axis=1)
        out.extend(th[ok].tolist())
        tries += 1
        if tries > 500:
            raise RuntimeError("ellipsoid/prior-box rejection too high")
    return np.array(out[:n])


def main():
    model = sys.argv[1]
    n_total = int(sys.argv[2])
    n_valid = 256
    if "--valid" in sys.argv:
        n_valid = int(sys.argv[sys.argv.index("--valid") + 1])
    with open(os.path.join(D3, "results", f"scout_{model}.json")) as f:
        scout = json.load(f)
    center = np.array(scout["theta_map"])
    cov = np.array(scout["cov"])
    L = np.linalg.cholesky(cov + 1e-14 * np.eye(len(center)))
    names, lo, hi = prior_box(model)
    outdir = os.path.join(D3, "training", f"focused_{model}")
    os.makedirs(outdir, exist_ok=True)
    samp_path = os.path.join(outdir, "sample.npy")
    if os.path.exists(samp_path):
        pts = np.load(samp_path)
        assert pts.shape[0] >= n_total + n_valid, \
            f"pool too small: {pts.shape[0]} < {n_total + n_valid}"
    else:
        rng = np.random.default_rng(20261218)
        tr = draw(rng, center, L, lo, hi, POOL)
        va = draw(rng, center, L, lo, hi, n_valid)
        pts = np.vstack([tr, va])
        np.save(samp_path, pts)
        print(f"[gen:{model}] pool drawn: {POOL} train + {n_valid} "
              f"valid", flush=True)
    n_pool_train = len(pts) - n_valid
    targets = list(range(min(n_total, n_pool_train))) + \
        list(range(n_pool_train, len(pts)))
    man_path = os.path.join(outdir, "manifest.json")
    manifest = {}
    if os.path.exists(man_path):
        with open(man_path) as f:
            manifest = json.load(f)
    todo = [i for i in targets
            if not os.path.exists(os.path.join(outdir,
                                               f"point_{i:06d}.npz"))]
    # Optional disjoint sharding for parallel workers (env-set only;
    # default stride 1 = original behaviour). Workers in shard mode do
    # not write the shared manifest (points on disk are the checkpoint).
    shard = int(os.environ.get("D3_SHARD", "0"))
    stride = int(os.environ.get("D3_STRIDE", "1"))
    if stride > 1:
        todo = [i for k, i in enumerate(todo) if k % stride == shard]
        print(f"[gen:{model}] shard {shard}/{stride}: "
              f"{len(todo)} points", flush=True)
    print(f"[gen:{model}] {len(todo)} points to compute "
          f"({len(targets) - len(todo)} on disk; target train "
          f"{n_total}, valid {n_valid})", flush=True)
    for i in todo:
        t0 = time.time()
        cl = eval_model(model, pts[i])
        wall = time.time() - t0
        np.savez_compressed(os.path.join(outdir, f"point_{i:06d}.npz"),
                            sample=pts[i], ell=cl["ell"], tt=cl["tt"],
                            te=cl["te"], ee=cl["ee"], pp=cl["pp"],
                            wall=wall)
        manifest[str(i)] = {"wall_s": wall,
                            "kind": "train" if i < n_pool_train
                            else "valid"}
        if stride == 1:
            with open(man_path, "w") as f:
                json.dump(manifest, f, indent=1)
        if i % 100 == 0:
            print(f"[gen:{model}] point {i} done {wall:.1f}s", flush=True)
    print(f"[gen:{model}] DONE up to train {n_total}", flush=True)


if __name__ == "__main__":
    main()
