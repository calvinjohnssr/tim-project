#!/usr/bin/env python
"""D3 Stage A pilot — emulator training + accuracy evaluation (ΛCDM).

Trains PCA+MLP emulators (scikit-learn) on the first 128 and on all 256
training points from code/pilot_gen.py, evaluates on the 64 held-out test
points:
  (a) operative metric: Delta logL under plik_lite + lowl.TT + lowl.EE
      (cobaya, emulator C_ell vs true C_ell, identical FixedCl harness);
  (b) shape diagnostics: RMS/max |Delta D_ell| / sigma_ell with
      sigma_ell = |D_ell| sqrt(2/(2ell+1)) (cosmic-variance scale).
Also validates the FixedCl harness against a classy-theory cobaya model
at 3 test points, and writes results/pilot_emu.json.
"""
import json
import os
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
D3 = os.path.dirname(HERE)
TRAIN_DIR = os.path.join(D3, "training", "pilot_lcdm")
PP = "/home/hatch/workspace/tim-project/growth-run/cobaya_packages"
OUT = os.path.join(D3, "results", "pilot_emu.json")
N_TRAIN, N_TEST = 256, 64
ELL_MIN = 2
NAMES = ["omega_b", "omega_cdm", "H0", "ln10As", "n_s", "tau_reio"]


TCMB_UK2 = (2.7255e6) ** 2  # raw classy K^2 -> FIRAS muK^2 (verified)


def load_points():
    sample = np.load(os.path.join(TRAIN_DIR, "sample.npy"))
    cls = []
    for i in range(N_TRAIN + N_TEST):
        d = np.load(os.path.join(TRAIN_DIR, f"point_{i:04d}.npz"))
        cls.append({"ell": d["ell"],
                    "tt": d["tt"] * TCMB_UK2, "te": d["te"] * TCMB_UK2,
                    "ee": d["ee"] * TCMB_UK2, "pp": d["pp"]})
    return sample, cls


def dl_matrix(cls_list):
    """D_ell = ell(ell+1)/(2pi) C_ell for tt/te/ee, ell = ELL_MIN..2500."""
    rows = []
    for c in cls_list:
        ell = c["ell"]
        fac = ell * (ell + 1) / (2 * np.pi)
        rows.append(np.concatenate([fac[ELL_MIN:] * c["tt"][ELL_MIN:],
                                    fac[ELL_MIN:] * c["te"][ELL_MIN:],
                                    fac[ELL_MIN:] * c["ee"][ELL_MIN:]]))
    return np.array(rows), cls_list[0]["ell"][ELL_MIN:]


def build_emulator(X, Y, n_comp_max=200, seed=0):
    from sklearn.decomposition import PCA
    from sklearn.neural_network import MLPRegressor
    from sklearn.preprocessing import StandardScaler

    xsc = StandardScaler().fit(X)
    mu, sd = Y.mean(axis=0), Y.std(axis=0)
    sd[sd == 0] = 1.0
    Ys = (Y - mu) / sd
    pca = PCA(n_components=min(n_comp_max, X.shape[0] - 1),
              random_state=seed).fit(Ys)
    cum = np.cumsum(pca.explained_variance_ratio_)
    n_comp = int(np.searchsorted(cum, 0.999999) + 1)
    n_comp = min(n_comp, pca.n_components_)
    Z = pca.transform(Ys)[:, :n_comp]
    zmu, zsd = Z.mean(axis=0), Z.std(axis=0)
    mlp = MLPRegressor(hidden_layer_sizes=(256, 256), activation="relu",
                       solver="adam", alpha=1e-4, batch_size=32,
                       learning_rate_init=1e-3, max_iter=1500,
                       random_state=seed)
    mlp.fit(xsc.transform(X), (Z - zmu) / zsd)

    def predict(Xnew):
        Zh = mlp.predict(xsc.transform(Xnew)) * zsd + zmu
        Zfull = np.zeros((Xnew.shape[0], pca.n_components_))
        Zfull[:, :n_comp] = Zh
        return pca.inverse_transform(Zfull) * sd + mu

    return predict, n_comp


def make_fixedcl_model():
    from cobaya.model import get_model

    info = {"params": {"A_planck": 1.0,
                       "cl_tag": {"prior": {"min": -0.5, "max": 100000.5},
                                  "ref": 0.0}},
            "theory": {"fixedcl": {"python_path": HERE}},
            "likelihood": {"planck_2018_highl_plik.TTTEEE_lite": None,
                           "planck_2018_lowl.TT": None,
                           "planck_2018_lowl.EE": None},
            "packages_path": PP}
    return get_model(info)


class LogLEvaluator:
    """Registers Cl sets under unique tags; evaluates via cl_tag."""

    def __init__(self, model):
        self.model = model
        self.theory = model.theory["fixedcl"]
        self._next = 0

    def __call__(self, c):
        tag = self._next
        self._next += 1
        self.theory.register(tag, c["tt"], c["te"], c["ee"], c["pp"])
        ll, _ = self.model.loglikes({"cl_tag": float(tag)})
        return float(sum(ll))


def dl_to_cl(dl_row, ell_sub, template):
    fac = ell_sub * (ell_sub + 1) / (2 * np.pi)
    n = len(ell_sub)
    out = {}
    for j, k in enumerate(("tt", "te", "ee")):
        arr = np.zeros_like(template[k])
        arr[ELL_MIN:] = dl_row[j * n:(j + 1) * n] / fac
        out[k] = arr
    out["pp"] = template["pp"]  # pp not emulated in the pilot metric
    return out


def main():
    sample, cls = load_points()
    Xtr, Xte = sample[:N_TRAIN], sample[N_TRAIN:]
    Ytr, ell_sub = dl_matrix(cls[:N_TRAIN])
    Yte, _ = dl_matrix(cls[N_TRAIN:])

    model = make_fixedcl_model()
    logl_of = LogLEvaluator(model)

    # --- harness validation: FixedCl(true Cl) vs classy-theory model ---
    from cobaya.model import get_model as gm
    harness = []
    for j in (0, 1, 2):
        i = N_TRAIN + j
        p = sample[i]
        check = {"params": {"omega_b": float(p[0]),
                            "omega_cdm": float(p[1]), "h": float(p[2]) / 100.0,
                            "A_s": float(np.exp(p[3]) * 1e-10),
                            "n_s": float(p[4]), "tau_reio": float(p[5]),
                            "A_planck": 1.0},
                 "theory": {"classy": {"extra_args":
                                       {"output": "tCl,pCl,lCl",
                                        "lensing": "yes",
                                        "non linear": "halofit",
                                        "l_max_scalars": 2500}}},
                 "likelihood": {"planck_2018_highl_plik.TTTEEE_lite": None,
                                "planck_2018_lowl.TT": None,
                                "planck_2018_lowl.EE": None},
                 "packages_path": PP}
        cmodel = gm(check)
        ll_classy, _ = cmodel.loglikes({})
        ll_fixed = logl_of(cls[i])
        harness.append({"test_idx": j, "logL_classy": float(sum(ll_classy)),
                        "logL_fixedcl": ll_fixed,
                        "diff": ll_fixed - float(sum(ll_classy))})
        print(f"[emu] harness test {j}: classy {sum(ll_classy):.4f} "
              f"fixedcl {ll_fixed:.4f} diff {harness[-1]['diff']:+.2e}",
              flush=True)

    logl_true = [logl_of(cls[N_TRAIN + j]) for j in range(N_TEST)]

    results = {"harness_validation": harness, "emulators": {}}
    sig = np.abs(Yte) * np.sqrt(2.0 / (2 * np.tile(ell_sub, 3) + 1))
    for ntr in (128, 256):
        t0 = time.time()
        predict, n_comp = build_emulator(Xtr[:ntr], Ytr[:ntr])
        train_s = time.time() - t0
        Yhat = predict(Xte)
        d = Yhat - Yte
        ratio = np.abs(d) / np.maximum(sig, 1e-30)
        dlogl = []
        for j in range(N_TEST):
            chat = dl_to_cl(Yhat[j], ell_sub, cls[N_TRAIN + j])
            dlogl.append(logl_of(chat) - logl_true[j])
        dlogl = np.array(dlogl)
        entry = {"n_train": ntr, "n_pca_components": n_comp,
                 "train_s": train_s,
                 "dlogl_rms": float(np.sqrt(np.mean(dlogl ** 2))),
                 "dlogl_mean": float(np.mean(dlogl)),
                 "dlogl_maxabs": float(np.max(np.abs(dlogl))),
                 "shape_rms_ratio": float(np.sqrt(np.mean(ratio ** 2))),
                 "shape_max_ratio": float(np.max(ratio)),
                 "rel_rms": float(np.sqrt(np.mean(
                     (d / np.maximum(np.abs(Yte), 1e-30)) ** 2)))}
        results["emulators"][str(ntr)] = entry
        print(f"[emu] N={ntr}: PCA comps {n_comp}, train {train_s:.0f}s, "
              f"dlogL RMS {entry['dlogl_rms']:.3f}, max "
              f"{entry['dlogl_maxabs']:.3f}", flush=True)

    with open(OUT, "w") as f:
        json.dump(results, f, indent=1)
    print(f"[emu] wrote {OUT}", flush=True)


if __name__ == "__main__":
    main()
