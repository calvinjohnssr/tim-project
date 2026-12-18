#!/usr/bin/env python
"""D3 Stage A pilot — error-decomposition diagnostic.

The headline pilot metric (Delta logL RMS over the full wide LHS box) is
dominated by far-tail test points. This diagnostic decomposes the error:
  (1) PCA truncation alone (reconstruction of true test spectra),
  (2) full PCA+MLP pipeline,
each reported over ALL test points and over near-peak subsets
(logL_true within 50 / 500 of the best test point) — the region that
carries posterior mass and therefore decides evidence-grade accuracy.
Writes results/pilot_diag.json.
"""
import json
import os

import numpy as np

import pilot_emu as pe

OUT = os.path.join(pe.D3, "results", "pilot_diag.json")


def subset_stats(dlogl, logl_true):
    best = np.max(logl_true)
    out = {"all": float(np.sqrt(np.mean(dlogl ** 2)))}
    for cut in (50.0, 500.0):
        m = logl_true > best - cut
        out[f"within_{int(cut)}"] = (
            float(np.sqrt(np.mean(dlogl[m] ** 2))) if m.sum() > 2 else None)
        out[f"n_within_{int(cut)}"] = int(m.sum())
    return out


def main():
    sample, cls = pe.load_points()
    Xtr, Xte = sample[:pe.N_TRAIN], sample[pe.N_TRAIN:]
    Ytr, ell_sub = pe.dl_matrix(cls[:pe.N_TRAIN])
    Yte, _ = pe.dl_matrix(cls[pe.N_TRAIN:])

    model = pe.make_fixedcl_model()
    logl_of = pe.LogLEvaluator(model)
    logl_true = np.array([logl_of(cls[pe.N_TRAIN + j])
                          for j in range(pe.N_TEST)])

    # (1) PCA-only reconstruction (256 train, same component rule)
    from sklearn.decomposition import PCA
    from sklearn.preprocessing import StandardScaler

    mu, sd = Ytr.mean(axis=0), Ytr.std(axis=0)
    sd[sd == 0] = 1.0
    Ys = (Ytr - mu) / sd
    pca = PCA(n_components=255, random_state=0).fit(Ys)
    cum = np.cumsum(pca.explained_variance_ratio_)
    n_comp = int(np.searchsorted(cum, 0.999999) + 1)
    Zte = pca.transform((Yte - mu) / sd)
    Ztr = np.zeros_like(Zte)
    Ztr[:, :n_comp] = Zte[:, :n_comp]
    Yrec = pca.inverse_transform(Ztr) * sd + mu
    dlogl_pca = np.array([
        logl_of(pe.dl_to_cl(Yrec[j], ell_sub, cls[pe.N_TRAIN + j]))
        - logl_true[j] for j in range(pe.N_TEST)])

    # (2) full pipeline at N=256 (same settings as pilot_emu)
    predict, n_comp_used = pe.build_emulator(Xtr, Ytr)
    Yhat = predict(Xte)
    dlogl_mlp = np.array([
        logl_of(pe.dl_to_cl(Yhat[j], ell_sub, cls[pe.N_TRAIN + j]))
        - logl_true[j] for j in range(pe.N_TEST)])

    res = {"n_pca_components": n_comp,
           "logl_true_best": float(np.max(logl_true)),
           "logl_true_worst": float(np.min(logl_true)),
           "pca_only": subset_stats(dlogl_pca, logl_true),
           "mlp_full": subset_stats(dlogl_mlp, logl_true),
           "dlogl_mlp_all": dlogl_mlp.tolist(),
           "logl_true_all": logl_true.tolist()}
    with open(OUT, "w") as f:
        json.dump(res, f, indent=1)
    print(json.dumps({k: v for k, v in res.items()
                      if k not in ("dlogl_mlp_all", "logl_true_all")},
                     indent=1))
    print(f"[diag] wrote {OUT}")


if __name__ == "__main__":
    main()
