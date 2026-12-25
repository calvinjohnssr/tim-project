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
# Second hardening (S-8/§1.2): the gate thresholds are owned by the
# versioned acceptance spec; the constants above are the filed
# fallback if the spec cannot be read. A spec failure must never
# break a chain run — it degrades loudly, never silently.
try:
    import artifact_envelope as _ae
    _spec, _ = _ae.load_acceptance_spec(_ae.ROOT, "emulator_gate")
    GATE_RMS = _spec["gate_definition"]["rms_threshold"]
    GATE_MAX = _spec["gate_definition"]["maxabs_threshold"]
except Exception as _e:  # noqa: BLE001
    print(f"[emu] WARNING: acceptance spec unreadable ({_e}); "
          f"using the filed fallback thresholds 0.1/0.5", flush=True)


def load_set(model):
    # Dec 18, 2026 fix: do not depend on manifest.json completeness.
    # Dec 17 shard workers (D3_STRIDE>1) wrote point files without
    # touching the shared manifest, leaving 657/2472 lcdm points
    # unlisted -> KeyError '1146'. Points on disk are the checkpoint:
    # scan them, derive kind from pool position (train = first
    # POOL=30000 entries, valid = last 256, per gen_focused), and
    # verify each .npz's stored sample matches sample.npy[i] exactly
    # (params are recovered from the .npz/design, never fabricated).
    # Manifest, if present, is cross-checked, not trusted blindly.
    d = os.path.join(D3, "training", f"focused_{model}")
    man = {}
    man_path = os.path.join(d, "manifest.json")
    if os.path.exists(man_path):
        with open(man_path) as f:
            man = json.load(f)
    pts = np.load(os.path.join(d, "sample.npy"))
    n_valid = 256
    n_pool_train = len(pts) - n_valid
    tr, va = [], []
    tr_files, va_files = [], []
    n_unlisted = n_mismatch = 0
    for i in range(len(pts)):
        p = os.path.join(d, f"point_{i:06d}.npz")
        if not os.path.exists(p):
            continue
        z = np.load(p)
        if "sample" in z and not np.allclose(z["sample"], pts[i],
                                             rtol=0, atol=0):
            n_mismatch += 1
            print(f"[emu:{model}] WARNING point {i} sample mismatch "
                  f"vs sample.npy -- skipped", flush=True)
            continue
        kind = "train" if i < n_pool_train else "valid"
        if str(i) in man and man[str(i)].get("kind") != kind:
            print(f"[emu:{model}] WARNING point {i} manifest kind "
                  f"{man[str(i)].get('kind')} != pool kind {kind} "
                  f"-- pool position wins", flush=True)
        if str(i) not in man:
            n_unlisted += 1
        cl = {"tt": z["tt"], "te": z["te"], "ee": z["ee"], "pp": z["pp"]}
        (tr if kind == "train" else va).append((pts[i], cl))
        # Second hardening (S-8/A.3): record the actually-loaded
        # files for the input manifest. Behaviour otherwise
        # unchanged.
        (tr_files if kind == "train" else va_files).append(p)
    print(f"[emu:{model}] load_set: {len(tr)} train + {len(va)} valid "
          f"from point files ({n_unlisted} not in manifest, "
          f"{n_mismatch} sample mismatches skipped)", flush=True)
    return tr, va, tr_files, va_files


def main():
    model = sys.argv[1]
    cap = int(sys.argv[2]) if len(sys.argv) > 2 else None
    tr, va, tr_files, va_files = load_set(model)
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
    # Second hardening (S-8/S-10/S-13): write the artefact ENVELOPED
    # through the provenance helper (atomic writer + integrity
    # manifest). If any identity cannot be computed, fall back to
    # the bare artefact with a loud warning — the reducer judges a
    # bare artefact UNVERIFIED, never CURRENT, and the live chain
    # must not break on provenance machinery.
    out_path = os.path.join(D3, "results", f"emu_{model}.json")
    enveloped = False
    try:
        import hashlib as _hl
        import artifact_envelope as ae
        rel = os.path.relpath(out_path, ae.ROOT)
        man_rel = os.path.relpath(
            os.path.join(D3, "training", f"focused_{model}",
                         "manifest.json"), ae.ROOT)
        sample_rel = os.path.relpath(
            os.path.join(D3, "training", f"focused_{model}",
                         "sample.npy"), ae.ROOT)
        entries = [man_rel, sample_rel] + [
            os.path.relpath(p, ae.ROOT)
            for p in tr_files + va_files]
        emu_common_path = os.path.join(D3, "code", "emu_common.py")
        with open(emu_common_path, "rb") as _f:
            emu_common_sha = _hl.sha256(_f.read()).hexdigest()
        dataset = {
            "raw_source_dataset": {
                "identity": "focused point files generated by "
                            "emu_common.gen_points (seeded); "
                            "per-file identities are the manifest "
                            "entries"},
            "preprocessed_dataset": {
                "identity": "the point files are consumed as "
                            "generated; no preprocessing stage "
                            "exists between generation and loading"},
            "transformation_implementation": {
                "path": "d3/code/emu_common.py",
                "sha256": emu_common_sha},
            "selection_filtering_configuration": {
                "rule": "directory scan; kind from pool position "
                        "(train = first len(sample)-256 entries, "
                        "valid = last 256); points whose stored "
                        "sample mismatches sample.npy are skipped",
                "manifest_cross_check": man_rel},
            "actual_loaded": "bound by the envelope's "
                             "input_manifest_sha256 over the "
                             "actually-loaded file set"}
        env = ae.produce_envelope(
            ae.ROOT, kind="emulator_gate",
            model_id={"fwE": "fwe", "fwM": "fwm"}.get(model, model),
            stage_id="stageB_gate", artifact_rel=rel,
            configuration=ae.emu_configuration(model, GATE_RMS,
                                               GATE_MAX),
            input_entries=entries, input_dataset=dataset,
            class_variant="stock CLASS (classy) via .venv-d2")
        ae.write_artifact(ae.ROOT, rel, env, results)
        enveloped = True
        print(f"[emu:{model}] wrote ENVELOPED results/"
              f"emu_{model}.json (run {env['run_id']})", flush=True)
    except Exception as e:  # noqa: BLE001
        print(f"[emu:{model}] WARNING: envelope production failed "
              f"({e}); writing the BARE artefact — the reducer "
              f"will judge it UNVERIFIED (S-8), never CURRENT",
              flush=True)
    if not enveloped:
        with open(out_path, "w") as f:
            json.dump(results, f, indent=1)
        print(f"[emu:{model}] wrote results/emu_{model}.json",
              flush=True)


if __name__ == "__main__":
    main()
