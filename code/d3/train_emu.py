#!/usr/bin/env python
"""D3 Alt A emulator training + validation gate (design.md SS8 item 2).

Loads the focused set for a model (training/focused_<model>/), trains
PCA + regressor candidates on the training points, and evaluates the
operative metric on the held-out validation points: Delta logL under
the Stage C stack (plik_lite + lowl), emulator Cl vs true Cl at
identical parameters, via the validated FixedCl harness.

Candidates: (i) sklearn MLP on standardised PCA coefficients (pilot
architecture), (ii) local RBF interpolation (thin-plate spline,
neighbors=256) on the coefficients, (iii) Nystroem-RBF + ridge.
PCA component count is chosen first: smallest count whose PCA-only
(truncation) Delta logL RMS on validation points is <= 0.03, capped
at 200. GATE (frozen): best candidate's validation Delta logL RMS
<= 0.1 AND max |Delta logL| <= 0.5. A failed gate = no evidence
number for the model (reported, never substituted).

Artefacts: emulators/<model>.pkl (winning pipeline), results/
emu_<model>.json (all candidate metrics + gate verdict).
Usage: train_emu.py MODEL [N_TRAIN_CAP]
"""
import json
import os
import pickle
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
D3 = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from emu_common import make_logl_evaluator, dl_matrix  # noqa: E402

GATE_RMS, GATE_MAX = 0.1, 0.5


def load_set(model):
    d = os.path.join(D3, "training", f"focused_{model}")
    with open(os.path.join(d, "manifest.json")) as f:
        man = json.load(f)
    pts = np.load(os.path.join(d, "sample.npy"))
    tr, va = [], []
    for i in range(len(pts)):
        if not os.path.exists(os.path.join(d, f"point_{i:06d}.npz")):
            continue
        z = np.load(os.path.join(d, f"point_{i:06d}.npz"))
        cl = {"tt": z["tt"], "te": z["te"], "ee": z["ee"], "pp": z["pp"]}
        (tr if man[str(i)]["kind"] == "train" else va).append((pts[i], cl))
    return tr, va


def main():
    model = sys.argv[1]
    cap = int(sys.argv[2]) if len(sys.argv) > 2 else None
    tr, va = load_set(model)
    if cap:
        tr = tr[:cap]
    print(f"[emu:{model}] train {len(tr)} valid {len(va)}", flush=True)
    # pp handling: plik_lite + lowl do not consume C_l^phiphi directly
    # (lensing is already inside the lensed spectra); a single fixed
    # pp template (true pp of the training point nearest the scout
    # MAP) is used for ALL logL evaluations here and in Stage C, so
    # the gate measures exactly the Stage C configuration.
    with open(os.path.join(D3, "results", f"scout_{model}.json")) as f:
        xmap = np.array(json.load(f)["theta_map"])
    dists = [float(np.sum(((p - xmap) / np.maximum(np.abs(xmap), 1e-3))
                          ** 2)) for p, _ in tr]
    pp_template = tr[int(np.argmin(dists))][1]["pp"]
    tr = [(p, {**c, "pp": pp_template}) for p, c in tr]
    va = [(p, {**c, "pp": pp_template}) for p, c in va]
    Xtr = np.array([p for p, _ in tr]); Xva = np.array([p for p, _ in va])
    Ytr, _ = dl_matrix([c for _, c in tr])
    Yva, _ = dl_matrix([c for _, c in va])
    logl = make_logl_evaluator()
    ll_true_va = np.array([logl(c) for _, c in va])
    np.save(os.path.join(D3, "results", f"emu_{model}_lltrue_va.npy"),
            ll_true_va)

    from sklearn.decomposition import PCA
    from sklearn.preprocessing import StandardScaler
    mu, sd = Ytr.mean(axis=0), Ytr.std(axis=0)
    sd[sd == 0] = 1.0
    Ys = (Ytr - mu) / sd
    pca = PCA(n_components=min(220, len(tr) - 1, Ytr.shape[1]),
              random_state=0).fit(Ys)

    def dl_to_cl(rows, template_pp):
        fac_ell = np.arange(2, 2509)
        fac = fac_ell * (fac_ell + 1) / (2 * np.pi)
        n = len(fac_ell)
        out = []
        for r in rows:
            cl = {}
            for j, k in enumerate(("tt", "te", "ee")):
                arr = np.zeros(2509)
                arr[2:] = r[j * n:(j + 1) * n] / fac
                cl[k] = arr
            cl["pp"] = template_pp
            out.append(cl)
        return out

    # --- choose PCA count by truncation-only error on validation ---
    Yva_s = (Yva - mu) / sd
    Zva = pca.transform(Yva_s)
    n_comp = pca.n_components_
    for cand in range(10, pca.n_components_ + 1, 5):
        Zt = Zva.copy(); Zt[:, cand:] = 0.0
        Yrec = pca.inverse_transform(Zt) * sd + mu
        cls_rec = dl_to_cl(Yrec, va[0][1]["pp"])
        dll = np.array([logl(c) for c in cls_rec]) - ll_true_va
        rms = float(np.sqrt(np.mean(dll ** 2)))
        if rms <= 0.03:
            n_comp = cand
            break
    print(f"[emu:{model}] PCA comps {n_comp} (truncation RMS "
          f"{rms:.4f})", flush=True)
    Ztr = pca.transform(Ys)[:, :n_comp]
    zmu, zsd = Ztr.mean(axis=0), Ztr.std(axis=0)
    zsd[zsd == 0] = 1.0
    xsc = StandardScaler().fit(Xtr)
    Xs_tr, Xs_va = xsc.transform(Xtr), xsc.transform(Xva)
    Ztr_s = (Ztr - zmu) / zsd

    def evaluate(predict_fn, name):
        Zh = predict_fn(Xs_va) * zsd + zmu
        Zfull = np.zeros((len(Xva), pca.n_components_))
        Zfull[:, :n_comp] = Zh
        Yhat = pca.inverse_transform(Zfull) * sd + mu
        cls_hat = dl_to_cl(Yhat, va[0][1]["pp"])
        dll = np.array([logl(c) for c in cls_hat]) - ll_true_va
        m = {"name": name,
             "rms": float(np.sqrt(np.mean(dll ** 2))),
             "mean": float(np.mean(dll)),
             "maxabs": float(np.max(np.abs(dll)))}
        print(f"[emu:{model}] {name}: RMS {m['rms']:.4f} mean "
              f"{m['mean']:+.4f} max {m['maxabs']:.4f}", flush=True)
        return m

    results = {"model": model, "n_train": len(tr), "n_valid": len(va),
               "n_pca": int(n_comp), "candidates": []}
    winners = {}

    from sklearn.neural_network import MLPRegressor
    t0 = time.time()
    mlp = MLPRegressor(hidden_layer_sizes=(256, 256), activation="relu",
                       solver="adam", alpha=1e-4, batch_size=64,
                       learning_rate_init=1e-3, max_iter=2500,
                       early_stopping=False, random_state=0)
    mlp.fit(Xs_tr, Ztr_s)
    results["candidates"].append(evaluate(mlp.predict, "mlp"))
    winners["mlp"] = mlp
    results["candidates"][-1]["train_s"] = time.time() - t0

    try:
        from scipy.interpolate import RBFInterpolator
        t0 = time.time()
        rbf = RBFInterpolator(Xs_tr, Ztr_s, kernel="thin_plate_spline",
                              smoothing=1e-6, neighbors=256)
        results["candidates"].append(evaluate(rbf, "rbf_local"))
        winners["rbf_local"] = rbf
        results["candidates"][-1]["train_s"] = time.time() - t0
    except Exception as e:
        print(f"[emu:{model}] rbf failed: {e}", flush=True)

    try:
        from sklearn.kernel_approximation import Nystroem
        from sklearn.linear_model import Ridge
        from sklearn.pipeline import make_pipeline
        t0 = time.time()
        dists = np.linalg.norm(Xs_tr[:500, None, :] - Xs_tr[None, :500, :],
                               axis=2)
        gamma = 1.0 / (2 * np.median(dists[dists > 0]) ** 2)
        nys = make_pipeline(Nystroem(kernel="rbf", gamma=gamma,
                                     n_components=min(2000, len(tr)),
                                     random_state=0),
                            Ridge(alpha=1e-4))
        nys.fit(Xs_tr, Ztr_s)
        results["candidates"].append(evaluate(nys.predict, "nystroem"))
        winners["nystroem"] = nys
        results["candidates"][-1]["train_s"] = time.time() - t0
    except Exception as e:
        print(f"[emu:{model}] nystroem failed: {e}", flush=True)

    best = min(results["candidates"], key=lambda m: m["rms"])
    results["best"] = best["name"]
    results["gate"] = {"rms_target": GATE_RMS, "max_target": GATE_MAX,
                       "passed": bool(best["rms"] <= GATE_RMS
                                      and best["maxabs"] <= GATE_MAX)}
    print(f"[emu:{model}] BEST {best['name']} RMS {best['rms']:.4f} "
          f"gate {'PASS' if results['gate']['passed'] else 'FAIL'}",
          flush=True)
    if results["gate"]["passed"]:
        art = {"predict_z": winners[best["name"]], "xsc": xsc,
               "pca": pca, "n_comp": int(n_comp), "zmu": zmu, "zsd": zsd,
               "ymu": mu, "ysd": sd, "names": None,
               "pp_template": pp_template}
        with open(os.path.join(D3, "emulators", f"{model}.pkl"),
                  "wb") as f:
            pickle.dump(art, f)
    with open(os.path.join(D3, "results", f"emu_{model}.json"), "w") as f:
        json.dump(results, f, indent=1)
    print(f"[emu:{model}] wrote results/emu_{model}.json", flush=True)


if __name__ == "__main__":
    main()
