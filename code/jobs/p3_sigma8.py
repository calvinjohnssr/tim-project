#!/usr/bin/env python3
"""
P3 -- window-integrated sigma8 verification for MF-1 (cross-walk item P3;
ChatGPT-repo item A10, an unverified challenge in their recovery note).

THE DISPUTE.  MF-1's filed growth numbers (predictions ledger P-22) rest on
check_growth.py section 3: a SINGLE-SCALE PROXY,

    sigma8^MF = sigma8^Planck,LCDM * R(k = 0.1 h/Mpc),
    R(k) = [D_MF(k,1)/D_MF(k,a_i)] / [D_LCDM(1)/D_LCDM(a_i)],   a_i = 0.01,

which gives sigma8 = 0.789, S8 = 0.808 at the log10 n = 6 fiducial.  The
ChatGPT repo's recovery note reports, at n = 10^6, the same proxy
(~ 0.789) but a WINDOW-INTEGRATED sigma8 ~ 0.725 under a common
early-transfer approximation.  One of the two is the right sigma8; this
script computes both, from MF-1's own machinery, plus the controls and
sensitivities that decide whether the difference is method or artefact.

METHOD.
  * R(k) from the project's own integrators, imported from this repo's
    code tree (code/own-model/{medium,growth_mf}.py for MF-1;
    code/growth-run/{backgrounds,growth}.py for the LCDM denominator) --
    the identical construction as the filed proxy, generalised over k.
  * sigma8^2 = INT dln k  Delta^2(k) W^2(k R8),  R8 = 8/h Mpc,
    W(x) = 3 (sin x - x cos x) / x^3,
    Delta^2(k) ~ k^ns T(k)^2 R(k)^2, with ONE common early transfer T(k)
    for both models ("common early-transfer approximation", the
    challenge's own stated method).  The primordial amplitude is set so
    LCDM (R = 1) reproduces the filed Planck anchor sigma8 = 0.8111
    exactly; every MF-1 number is then a ratio at fixed anchor, exactly
    as the filed proxy is.
  * Transfer source, in preference order: (1) CLASS (classy) linear
    P(k) at the fiducial -- the project's own Boltzmann code; T(k) is
    extracted as sqrt(P(k)/k^ns) up to the common amplitude.  (2) the
    Eisenstein & Hu (1998) fitting formula, used if classy is
    unavailable; locally validated against CLASS (see the P3 verdict).
    The source actually used is recorded in the output.
  * Controls (must pass before any verdict is read): the proxy at
    k = 0.1 h/Mpc reproduces the filed 0.789 / 0.808, and the Jeans
    profile D(k,1)/D(k->0,1) reproduces ledger P-23 at log10 n = 6.
  * Sensitivities: BBKS transfer; ns +/- 0.004; a_i = 0.005; log10 n
    = 5 and 7 carried through the same integral.

Runs identically locally and on the GitHub Actions runner (numpy/scipy;
classy optional).  Usage:  python3 p3_sigma8.py [output_dir]
Writes results.json and summary.txt into the output dir (default:
./p3_sigma8_output).
"""
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
for _sub in ("own-model", "growth-run"):
    sys.path.insert(0, os.path.normpath(os.path.join(HERE, "..", _sub)))

import backgrounds as bg          # noqa: E402  (repo code/growth-run)
import growth as gr               # noqa: E402
import growth_mf as gm            # noqa: E402
import medium as md               # noqa: E402

# ---------------------------------------------------------------- fiducial
H = 0.674
OM0 = 0.1430                      # omega_m0 (project fiducial, P-22)
OMEGA_B = md.OMEGA_B              # 0.02236
LOGN = 6.0                        # the disputed point: n = 10^6
A_I = 0.01                        # common early amplitude epoch (as filed)
SIGMA8_PLANCK = 0.8111            # filed Planck LCDM anchor (check_growth)
NS = 0.9649                       # Planck spectral index at the fiducial
OMEGA_M0 = OM0 / H ** 2           # 0.31479
S8_FACTOR = np.sqrt(OMEGA_M0 / 0.3)


def lcdm_ratio(a_ini=A_I):
    """[D(1)/D(a_ini)] for LCDM from the growth-run integrator (the
    filed denominator; scale-free, so a single number per a_ini)."""
    lc = bg.Background('lcdm', h=H, omega_m_early=OM0 - OMEGA_B,
                       n_grid=1200)
    gf = gr.growth_factors(lc, 'E', a_ini=a_ini)
    return gr.D_of_a(gf, 1.0) / gr.D_of_a(gf, a_ini), gf


_RATIO_LC_CACHE = {}


def mf_growth(log10_n, k_hMpc, a_ini=A_I):
    m = md.MediumBackground(h=H, omega_m0=OM0, log10_n=log10_n,
                            n_grid=1200)
    return gm.growth_mf(m, k_hMpc=k_hMpc, a_ini=a_ini)


def R_of_k(log10_n, k_hMpc, a_ini=A_I):
    """MF-1/LCDM late-growth ratio at wavenumber k, common early
    amplitude at a_ini (denominator always at the SAME a_ini)."""
    if a_ini not in _RATIO_LC_CACHE:
        _RATIO_LC_CACHE[a_ini] = lcdm_ratio(a_ini)[0]
    gf = mf_growth(log10_n, k_hMpc, a_ini=a_ini)
    return (gm.D_of_a(gf, 1.0) / gm.D_of_a(gf, a_ini)) \
        / _RATIO_LC_CACHE[a_ini]


# ------------------------------------------------------- transfer functions
def eh98_transfer(k_Mpc, omega_m=OM0, omega_b=OMEGA_B, h=H, Tcmb=2.7255):
    """Eisenstein & Hu (1998, ApJ 496, 605) full fitting formula
    (baryons + CDM), k in Mpc^-1.  Common early transfer, both models."""
    th = Tcmb / 2.7
    fb = omega_b / omega_m
    fc = 1.0 - fb
    z_eq = 2.50e4 * omega_m * th ** -4 - 1.0
    k_eq = 0.0746 * omega_m * th ** -2                       # Mpc^-1
    b1 = 0.313 * omega_m ** -0.419 * (1.0 + 0.607 * omega_m ** 0.674)
    b2 = 0.238 * omega_m ** 0.223
    z_d = (1291.0 * omega_m ** 0.251 / (1.0 + 0.659 * omega_m ** 0.828)
           * (1.0 + b1 * omega_b ** b2))
    R_d = 31.5 * omega_b * th ** -4 * (1000.0 / (1.0 + z_d))
    R_eq = 31.5 * omega_b * th ** -4 * (1000.0 / (1.0 + z_eq))
    s = (2.0 / (3.0 * k_eq)) * np.sqrt(6.0 / R_eq) * np.log(
        (np.sqrt(1.0 + R_d) + np.sqrt(R_d + R_eq)) / (1.0 + np.sqrt(R_eq)))
    k_silk = 1.6 * omega_b ** 0.52 * omega_m ** 0.73 \
        * (1.0 + (10.4 * omega_m) ** -0.95)                  # Mpc^-1
    a1 = (46.2 * omega_m) ** 0.670 * (1.0 + (32.1 * omega_m) ** -0.532)
    a2 = (12.0 * omega_m) ** 0.424 * (1.0 + (45.0 * omega_m) ** -0.582)
    alpha_c = a1 ** -fb * a2 ** -fc
    bc1 = 0.944 / (1.0 + (458.0 * omega_m) ** -0.708)
    bc2 = (0.395 * omega_m) ** -0.0266
    beta_c = 1.0 / (1.0 + bc1 * (fc ** bc2 - 1.0))

    def G(y):
        return y * (-6.0 * np.sqrt(1.0 + y)
                    + (2.0 + 3.0 * y) * np.log((np.sqrt(1.0 + y) + 1.0)
                                               / (np.sqrt(1.0 + y) - 1.0)))
    alpha_b = 2.07 * k_eq * s * (1.0 + R_d) ** -0.75 \
        * G((1.0 + z_eq) / (1.0 + z_d))
    beta_b = 0.5 + fb + (3.0 - 2.0 * fb) * np.sqrt((17.2 * omega_m) ** 2 + 1.0)
    beta_node = 8.41 * omega_m ** 0.435

    k = np.asarray(k_Mpc, dtype=float)
    q = k / (13.41 * k_eq)
    ks = k * s
    L0 = np.log(2.0 * np.e + 1.8 * beta_c * q)
    C0 = 14.2 / alpha_c + 386.0 / (1.0 + 69.9 * q ** 1.08)
    C0u = 14.2 + 386.0 / (1.0 + 69.9 * q ** 1.08)
    f = 1.0 / (1.0 + (ks / 5.4) ** 4)
    T_c = f * L0 / (L0 + C0 * q ** 2) + (1.0 - f) * L0 / (L0 + C0u * q ** 2)
    s_tilde = s / (1.0 + (beta_node / ks) ** 3) ** (1.0 / 3.0)
    x = k * s_tilde
    j0 = np.where(x > 1e-6, np.sin(x) / np.where(x > 1e-6, x, 1.0), 1.0)
    # Baryon piece in full (EH98): the Lb/C0 envelope, the node-shifted
    # oscillation j0(k s_tilde), then Silk damping.
    Lb = np.log(np.e + 1.84 * beta_c * alpha_b * q)
    T_b = (Lb / (Lb + C0 * q ** 2)
           * (alpha_b / (1.0 + (beta_node / ks) ** 3)
              + 1.0 / (1.0 + (ks / 5.2) ** 2))
           / (1.0 + (ks / 19.5) ** 2)
           * j0)
    T_b = T_b * np.exp(-(k / k_silk) ** 1.4)
    return fb * T_b + fc * T_c


def bbks_transfer(k_hMpc, omega_m0=OMEGA_M0, omega_b0=OMEGA_B / H ** 2,
                  h=H):
    """BBKS fit with the Sugiyama shape correction (sensitivity only).
    k in h/Mpc."""
    Gamma = omega_m0 * h * np.exp(
        -omega_b0 * (1.0 + np.sqrt(2.0 * h) / omega_m0))
    q = np.asarray(k_hMpc, dtype=float) / Gamma
    return (np.log(1.0 + 2.34 * q) / (2.34 * q)
            * (1.0 + 3.89 * q + (16.1 * q) ** 2 + (5.46 * q) ** 3
               + (6.71 * q) ** 4) ** -0.25)


# ------------------------------------------------------------- CLASS source
def class_transfer(k_hMpc):
    """T(k) from CLASS linear P(k) at the fiducial LCDM point, as
    sqrt(P(k)/k^ns) normalised to T -> 1 at low k.  Returns (T, info) or
    (None, reason)."""
    try:
        from classy import Class
    except Exception as e:                                    # noqa: BLE001
        return None, f"classy import failed: {e}"
    try:
        cosmo = Class()
        cosmo.set({'h': H, 'omega_b': OMEGA_B, 'omega_cdm': OM0 - OMEGA_B,
                   'A_s': 2.098e-9, 'n_s': NS, 'output': 'mPk',
                   'P_k_max_1/Mpc': 30.0, 'z_max_pk': 0.0})
        cosmo.compute()
        kk = np.asarray(k_hMpc, dtype=float)
        # P_k_max_1/Mpc set => pk() takes k in Mpc^-1, returns Mpc^3.
        pk = np.array([cosmo.pk(k * H, 0.0) for k in kk])
        cosmo.struct_cleanup()
        T = np.sqrt(pk / kk ** NS)
        T = T / T[0]
        return T, "classy linear P(k) at the fiducial"
    except Exception as e:                                    # noqa: BLE001
        return None, f"classy run failed: {e}"


# ------------------------------------------------------------ window filter
def W_tophat(x):
    x = np.asarray(x, dtype=float)
    out = np.ones_like(x)
    m = x > 1e-4
    xm = x[m]
    out[m] = 3.0 * (np.sin(xm) - xm * np.cos(xm)) / xm ** 3
    return out


def sigma8_integral(k_hMpc, Tk, Rk, ns=NS):
    """sqrt( INT dln k k^(3+ns) T^2 R^2 W^2 ) / sqrt( INT dln k
    k^(3+ns) T^2 W^2 ) -- the k^3 is the phase-space factor of
    Delta^2(k) = k^3 P(k) / 2 pi^2 -- i.e. sigma8 in units of the LCDM
    value at the same anchor.  k in h/Mpc; W argument uses
    k[Mpc^-1] * (8/h Mpc) = k[h/Mpc] * 8."""
    lnk = np.log(k_hMpc)
    base = k_hMpc ** (3.0 + ns) * Tk ** 2 * W_tophat(k_hMpc * 8.0) ** 2
    num = np.trapezoid(base * Rk ** 2, lnk)
    den = np.trapezoid(base, lnk)
    return np.sqrt(num / den)


def main():
    outdir = sys.argv[1] if len(sys.argv) > 1 else "p3_sigma8_output"
    os.makedirs(outdir, exist_ok=True)
    res = {"job": "p3_sigma8", "fiducial": {
        "h": H, "omega_m0": OM0, "omega_b": OMEGA_B, "log10_n": LOGN,
        "a_i": A_I, "sigma8_planck_anchor": SIGMA8_PLANCK, "n_s": NS,
        "Omega_m0": OMEGA_M0}}

    ratio_lc, _ = lcdm_ratio()
    res["lcdm_growth_ratio_D1_over_Dai"] = ratio_lc

    # ---- controls ------------------------------------------------------
    R_01 = R_of_k(LOGN, 0.1)
    proxy = SIGMA8_PLANCK * R_01
    res["control_proxy"] = {
        "R_at_0.1": R_01, "sigma8_proxy": proxy,
        "S8_proxy": proxy * S8_FACTOR,
        "filed_sigma8": 0.789, "filed_S8": 0.808,
        "sigma8_diff_vs_filed": proxy - 0.789}
    m6 = md.MediumBackground(h=H, omega_m0=OM0, log10_n=LOGN, n_grid=1200)
    g0 = gm.growth_mf(m6, k_hMpc=1e-4)
    prof, ledger = {}, {0.01: 0.9997, 0.02: 0.9989, 0.05: 0.993,
                        0.1: 0.973, 0.2: 0.895}
    for k in ledger:
        gk = gm.growth_mf(m6, k_hMpc=k)
        prof[k] = gk["D"][-1] / g0["D"][-1]
    res["control_P23_profile"] = {
        "computed": prof, "ledger_P23": ledger,
        "max_abs_diff": max(abs(prof[k] - ledger[k]) for k in ledger)}

    # ---- R(k) grid ------------------------------------------------------
    k_grid = np.unique(np.concatenate([
        np.geomspace(0.002, 0.02, 5), np.geomspace(0.02, 0.3, 10),
        np.geomspace(0.3, 3.0, 7)]))
    R_grid = np.array([R_of_k(LOGN, k) for k in k_grid])
    res["R_grid"] = {"k_hMpc": k_grid.tolist(), "R": R_grid.tolist(),
                     "R_large_scale_limit": float(R_grid[0])}

    def R_interp(k_hMpc):
        return np.exp(np.interp(np.log(k_hMpc), np.log(k_grid),
                                np.log(R_grid)))

    # ---- transfer + integral -------------------------------------------
    k_int = np.geomspace(1e-3, 5.0, 400)                    # h/Mpc
    T_class, class_info = class_transfer(k_int)
    if T_class is not None:
        T_primary, source = T_class, "classy"
    else:
        T_primary = eh98_transfer(k_int * H)
        source = "eh98 (classy unavailable)"
    res["transfer_source"] = source
    res["transfer_note"] = class_info
    Rk = R_interp(k_int)
    frac = sigma8_integral(k_int, T_primary, Rk)
    res["integrated"] = {
        "sigma8": SIGMA8_PLANCK * frac, "S8": SIGMA8_PLANCK * frac
        * S8_FACTOR, "ratio_to_anchor": frac,
        "ratio_to_proxy": frac / R_01}
    # EH98 and BBKS as cross-sources regardless of the primary:
    frac_eh = sigma8_integral(k_int, eh98_transfer(k_int * H), Rk)
    frac_bb = sigma8_integral(k_int, bbks_transfer(k_int), Rk)
    res["integrated_eh98"] = {"sigma8": SIGMA8_PLANCK * frac_eh,
                             "ratio_to_anchor": frac_eh}
    res["integrated_bbks"] = {"sigma8": SIGMA8_PLANCK * frac_bb,
                             "ratio_to_anchor": frac_bb}
    if T_class is not None:
        frac_cl = frac
        res["integrated_classy"] = {"sigma8": SIGMA8_PLANCK * frac_cl,
                                   "ratio_to_anchor": frac_cl}

    # ---- sensitivities ----------------------------------------------------
    sens = {}
    for dns in (-0.004, 0.004):
        sens[f"ns_{NS + dns:.4f}"] = SIGMA8_PLANCK * sigma8_integral(
            k_int, T_primary, Rk, ns=NS + dns)
    R_grid_ai = np.array([R_of_k(LOGN, k, a_ini=0.005)
                          for k in k_grid])
    R_ai = np.exp(np.interp(np.log(k_int), np.log(k_grid),
                            np.log(R_grid_ai)))
    sens["a_i_0.005"] = SIGMA8_PLANCK * sigma8_integral(
        k_int, T_primary, R_ai)
    for logn in (5.0, 7.0):
        Rg = np.array([R_of_k(logn, k) for k in k_grid])
        Ri = np.exp(np.interp(np.log(k_int), np.log(k_grid), np.log(Rg)))
        sens[f"log10n_{logn:.0f}"] = SIGMA8_PLANCK * sigma8_integral(
            k_int, T_primary, Ri)
        sens[f"log10n_{logn:.0f}_proxy"] = SIGMA8_PLANCK * R_of_k(
            logn, 0.1)
    res["sensitivities_sigma8"] = sens
    res["challenge_values"] = {"proxy_recovered": 0.789,
                               "integrated_claimed": 0.725}

    with open(os.path.join(outdir, "results.json"), "w") as f:
        json.dump(res, f, indent=1)
    lines = [
        "P3 -- MF-1 sigma8: single-scale proxy vs window integral",
        f"transfer source: {source}",
        f"control proxy: sigma8 = {proxy:.4f} (filed 0.789), "
        f"S8 = {proxy * S8_FACTOR:.4f} (filed 0.808)",
        f"control P-23 profile max |diff| vs ledger: "
        f"{res['control_P23_profile']['max_abs_diff']:.4f}",
        f"INTEGRATED sigma8 = {res['integrated']['sigma8']:.4f} "
        f"(S8 = {res['integrated']['S8']:.4f}); "
        f"EH98 {res['integrated_eh98']['sigma8']:.4f}; "
        f"BBKS {res['integrated_bbks']['sigma8']:.4f}",
        f"challenge claimed integrated 0.725; proxy 0.789",
    ]
    with open(os.path.join(outdir, "summary.txt"), "w") as f:
        f.write("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    sys.exit(main())
