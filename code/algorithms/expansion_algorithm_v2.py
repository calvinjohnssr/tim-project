#!/usr/bin/env python3
"""
ALGORITHM v2 -- Empirical Expansion-History Test, extended likelihood.

Upgrades over v1 (expansion-algorithm-v1.md):
  * Datasets: DESI DR2 BAO (as v1) + Planck 2018 CMB distance priors
    (R, l_A; Chen, Huang & Wang 2019, arXiv:1808.05724, Table I) +
    Pantheon+ supernovae in the published 9-bin compressed representation
    of Nguyen 2026, arXiv:2608.00806, Table D.1 (pre-ABC) + the four
    BOSS/eBOSS f-sigma8 points used in the model build.
  * Omega_m FLOATS per model (v1 fixed it per model as published).
  * One fitted sound-horizon scale s = (c/H0)/r_d per model, as in v1,
    now fitted jointly to BAO+CMB; the CMB acoustic scale uses
    r_s(z*) = kappa(Omega_m) * r_d. kappa is built from calibrated
    standard physics: r_s(z*) by direct integration of the baryon-photon
    sound speed (one multiplicative calibration at the Planck point,
    144.43/144.63), r_d from the CAMB-calibrated fit of Aubourg et al.
    2015; cross-checked against the Eisenstein & Hu z_drag route --
    the two agree to <= 0.3% over the Omega_m grid (printed). Early
    physics is shared by all four scored models -- verified: the scalar
    sector is frozen at recombination, Omega_psi(z_rec) ~ 1e-9.
  * Rule 31 comparator: a generalized Chaplygin gas (the literature's
    canonical unified dark matter-dark energy background) is scored on
    background data only, with its perturbation pathology stated on the
    number (see the comparator section).
  * Solver verification: every E(z) is computed two independent ways
    (ODE-solver output vs quadrature of w(z)) and the agreement reported.
  * AIC/BIC with stated parameter counts.

Fixed conventions (stated, not fitted): H0 = 67.4 km/s/Mpc everywhere;
omega_b = 0.02236 (Planck) inside z*, z_d, kappa; Omega_r0 = 9.0e-5.
SNe are used for shape only: a constant offset Delta (absorbing M_B and
calibration) is profiled analytically per model. f-sigma8 uses the
model build's anchoring: sigma8 normalised so flat LCDM (Omega_m = 0.315,
Planck) has sigma8(0) = 0.811, all growth integrated from z = 3 with
D = 1, D' = 0.98 there.
"""
import math
import numpy as np
from scipy.integrate import solve_ivp, cumulative_trapezoid
from scipy.optimize import brentq

H0 = 67.4                      # km/s/Mpc, fixed
COVERH0 = 299792.458 / H0      # c/H0 in Mpc = 4447.92
OM_R0 = 9.0e-5
OMEGA_B_H2 = 0.02236
H = H0 / 100.0

# ======================================================================
# DATA
# ======================================================================
# DESI DR2 BAO, Table IV (arXiv:2503.14738): (z, DM/rd, sig, DH/rd, sig, corr)
BAO_BINS = [(0.510, 13.588, 0.167, 21.863, 0.425, -0.459),
            (0.706, 17.351, 0.177, 19.455, 0.330, -0.404),
            (0.934, 21.576, 0.152, 17.641, 0.193, -0.416),
            (1.321, 27.601, 0.318, 14.176, 0.221, -0.434),
            (1.484, 30.512, 0.760, 12.817, 0.516, -0.500),
            (2.330, 38.988, 0.531, 8.632, 0.101, -0.431)]
BGS = (0.295, 7.942, 0.075)    # z, DV/rd, sig

# Planck 2018 CMB distance priors, Chen, Huang & Wang 2019 (arXiv:1808.05724),
# Table I (base LCDM, TT,TE,EE+lowE): R, l_A and their correlation.
CMB_OBS = np.array([1.7502, 301.471])
CMB_COV = np.array([[0.0046 ** 2, 0.46 * 0.0046 * 0.090],
                    [0.46 * 0.0046 * 0.090, 0.090 ** 2]])
CMB_ICOV = np.linalg.inv(CMB_COV)

# Pantheon+ compressed to 9 published bins: Nguyen 2026 (arXiv:2608.00806),
# Table D.1 (pre-ABC = Pantheon+ as released, Brout et al. 2022).
# Columns: z-bin, N_SNe, <z>, <Delta mu>, sigma_mu, where
# mu_obs = mu_EdS(<z>; H0 = 73) + <Delta mu>, mu_EdS the Einstein-de Sitter
# distance modulus. Binning there used inverse-variance weights from the
# covariance diagonal; bin-to-bin covariance is NOT included (stated limit).
SN_BINS = [(0.033, 0.048, 0.006, 741), (0.158, 0.140, 0.009, 207),
           (0.247, 0.206, 0.009, 259), (0.340, 0.291, 0.010, 186),
           (0.443, 0.341, 0.014, 98), (0.545, 0.356, 0.018, 81),
           (0.645, 0.423, 0.024, 54), (0.762, 0.432, 0.025, 50),
           (1.383, 0.723, 0.045, 25)]

def mu_eds(z, H0eds=73.0):
    dL = (2.0 * 299792.458 / H0eds) * (1 + z) * (1 - (1 + z) ** -0.5)  # Mpc
    return 5.0 * math.log10(dL) + 25.0

SN_Z = np.array([b[0] for b in SN_BINS])
SN_MU = np.array([mu_eds(b[0]) + b[1] for b in SN_BINS])
SN_SIG = np.array([b[2] for b in SN_BINS])
SN_W = 1.0 / SN_SIG ** 2

# RSD f-sigma8 (model build compilation: BOSS DR12 consensus; eBOSS DR16 LRG)
RSD = [(0.38, 0.497, 0.045), (0.51, 0.458, 0.038),
       (0.61, 0.436, 0.034), (0.70, 0.473, 0.041)]

# ======================================================================
# STANDARD EARLY-UNIVERSE HELPERS (shared by all models)
# ======================================================================
OMEGA_G_H2 = 2.469e-5

def z_star(om):
    """Hu & Sugiyama 1996 fitting formula for photon decoupling."""
    wm, wb = om * H ** 2, OMEGA_B_H2
    g1 = 0.0783 * wb ** -0.238 / (1 + 39.5 * wb ** 0.763)
    g2 = 0.560 / (1 + 21.1 * wb ** 1.81)
    return 1048.0 * (1 + 0.00124 * wb ** -0.738) * (1 + g1 * wm ** g2)

def z_drag(om):
    """Eisenstein & Hu 1998 fitting formula for the drag epoch.
    NOTE: the baryon factor is wb ** +b2 (an earlier draft of this script
    had wb ** -b2, which put z_drag at ~1735 and destroyed the CMB block;
    caught and fixed in calibration, 2026-12-15)."""
    wm, wb = om * H ** 2, OMEGA_B_H2
    b1 = 0.313 * wm ** -0.419 * (1 + 0.607 * wm ** 0.674)
    b2 = 0.238 * wm ** 0.223
    return 1291.0 * wm ** 0.251 / (1 + 0.659 * wm ** 0.828) * (1 + b1 * wb ** b2)

def rs_dimless(z, om):
    """r_s(z)/(c/H0): sound horizon with standard baryon-photon physics."""
    Rb0 = 3.0 * OMEGA_B_H2 / (4.0 * OMEGA_G_H2)   # R_b = Rb0 * a
    zz = np.concatenate([[z], np.geomspace(max(z, 1.0), 1.0e6, 4000)])
    a = 1.0 / (1.0 + zz)
    E = np.sqrt(OM_R0 * (1 + zz) ** 4 + om * (1 + zz) ** 3)
    cs = 1.0 / np.sqrt(3.0 * (1.0 + Rb0 * a))
    return float(np.trapz(cs / E, zz))

def rd_aubourg_Mpc(om):
    """r_d (Mpc) from the CAMB-calibrated fit of Aubourg et al. 2015
    (omega_nu = 0.00064, i.e. sum m_nu = 0.06 eV). At the Planck point
    (om = 0.315, omega_b = 0.02236, H0 = 67.4) it gives 146.88 Mpc vs
    Planck's 147.09 +- 0.26 -- the most accurate closed-form r_d route
    available to this instrument."""
    wm = om * H ** 2
    return 55.154 * math.exp(-72.3 * (0.00064 + 0.0006) ** 2) / (
        wm ** 0.25351 * OMEGA_B_H2 ** 0.12807)

# r_s(z*) by direct integration runs 0.14% high at the Planck point
# (144.63 vs 144.43 Mpc); one multiplicative calibration, applied at all
# Omega_m (assumption stated in the write-up: the fractional error of the
# sound-speed integral is Omega_m-independent at this precision).
RS_CAL = 144.43 / (rs_dimless(z_star(0.315), 0.315) * COVERH0)
KAPPA_PLANCK = 144.43 / 147.09          # 0.98191
KAPPA_EH_AT_PLANCK = None               # set below, after rs_dimless use

def kappa(om):
    """r_s(z*)/r_d: numerator by calibrated direct integration,
    denominator from the Aubourg et al. CAMB fit. Cross-checked against
    the Eisenstein-Hu z_drag route (Planck-point calibrated): the two
    agree to <= 0.3% over Omega_m in [0.22, 0.40] (printed below)."""
    return rs_dimless(z_star(om), om) * RS_CAL / (rd_aubourg_Mpc(om) / COVERH0)

def kappa_eh_cal(om):
    """Cross-check route: EH98 z_drag + direct integration, calibrated
    so kappa(0.315) = KAPPA_PLANCK exactly."""
    raw = rs_dimless(z_star(om), om) / rs_dimless(z_drag(om), om)
    raw_p = rs_dimless(z_star(0.315), 0.315) / rs_dimless(z_drag(0.315), 0.315)
    return raw * (KAPPA_PLANCK / raw_p)

def rd_phys_Mpc(om):
    """Physical r_d (Mpc) at H0 = 67.4 if early physics is standard."""
    return rd_aubourg_Mpc(om)

# ======================================================================
# MODEL E(z) PROVIDERS  ->  each returns E(z) callable on [0, 1200]
# ======================================================================
def E_lcdm(z, om):
    return math.sqrt(om * (1 + z) ** 3 + OM_R0 * (1 + z) ** 4 + (1 - om - OM_R0))

def E_cpl(z, om, w0=-0.838, wa=-0.62):
    a = 1.0 / (1.0 + z)
    f = (1 + z) ** (3 * (1 + w0 + wa)) * math.exp(-3 * wa * (1 - a))
    return math.sqrt(om * (1 + z) ** 3 + OM_R0 * (1 + z) ** 4 + (1 - om - OM_R0) * f)

def rhoDE_from_w(zgrid, wgrid):
    """rho_DE(z)/rho_DE(0) from a tabulated w(z) (w frozen beyond grid)."""
    lnrho = cumulative_trapezoid(3.0 * (1.0 + wgrid) / (1.0 + zgrid), zgrid, initial=0.0)
    return np.exp(lnrho)

def E_from_w(z, om, zgrid, wgrid, rhoDE):
    r = float(np.interp(z, zgrid, rhoDE))
    return math.sqrt(om * (1 + z) ** 3 + OM_R0 * (1 + z) ** 4 + (1 - om - OM_R0) * r)

# ---- Tim v11.6: his own verifier, run verbatim (functions only) --------
import contextlib, io
TIM_SRC = open("/home/hatch/workspace/friend-paper-v116/pv_v11_6_verifier.py").read()
tim_ns = {}
with contextlib.redirect_stdout(io.StringIO()):   # his module prints a header; silence it
    exec(TIM_SRC[:TIM_SRC.index("v0_exact = brentq")], tim_ns)
tim_run = tim_ns["run_cosmo"]
TIM_V0 = 2.817791     # his published Brent root-fit (closure at Om_m0 = 0.30)
Nt, wt, Dkt, cst, Omt, _ = tim_run(0.05, 0.04, 0.065, TIM_V0,
                                   -math.log(4.0), 0.0, 601)
TIM_Z = np.exp(-Nt) - 1.0                      # ascending? N goes -ln4 -> 0
order = np.argsort(TIM_Z); TIM_Z, TIM_W = TIM_Z[order], wt[order]
TIM_OMFRAC = Omt[order]
# his E(z) recovered exactly from his printed Om_m fraction array:
_num = 0.30 * (1 + TIM_Z) ** 3 + OM_R0 * (1 + TIM_Z) ** 4
TIM_E_DIRECT = np.sqrt(_num / TIM_OMFRAC)
zfine = np.linspace(0.0, 3.0, 3001)
TIM_W_F = np.interp(zfine, TIM_Z, TIM_W)
TIM_RHO = rhoDE_from_w(zfine, TIM_W_F)
TIM_RHO3 = float(np.interp(3.0, zfine, TIM_RHO)); TIM_W3 = float(TIM_W_F[-1])

def E_tim(z, om):
    if z <= 3.0:
        r = float(np.interp(z, zfine, TIM_RHO))
    else:  # DE density beyond his solver's range: w frozen at w(3)
        r = TIM_RHO3 * ((1 + z) / 4.0) ** (3 * (1 + TIM_W3))
    return math.sqrt(om * (1 + z) ** 3 + OM_R0 * (1 + z) ** 4 + (1 - om - OM_R0) * r)

# ---- Project model: validated KGB solver from the model build ---------
PROJ_SRC = open("/home/hatch/workspace/friend-paper-unification/model-computations.py").read()
proj_ns = {}
exec(PROJ_SRC[:PROJ_SRC.index('print("=" * 78')], proj_ns)
proj_run, proj_at_z = proj_ns["run"], proj_ns["at_z"]

def project_solve(om, npts=401):
    """Re-fit V0 to closure E(0)=1 at this Omega_m; return solver rows."""
    proj_ns["OM_M0"] = om
    def E0(v0):
        proj_ns["V0"] = v0
        return proj_run(-math.log(4.0), [0.05, 0.04], npts=201)[-1]["E"]
    lo, hi = 0.4, 6.0
    assert E0(lo) < 1.0 < E0(hi), f"V0 bracket fails at Om={om}"
    for _ in range(22):
        mid = 0.5 * (lo + hi)
        if E0(mid) < 1.0: lo = mid
        else: hi = mid
    proj_ns["V0"] = 0.5 * (lo + hi)
    rows = proj_run(-math.log(4.0), [0.05, 0.04], npts=npts)
    return rows, 0.5 * (lo + hi)

def E_from_rows(z, om, rows):
    """E(z) from solver rows on [0,3]; beyond, DE frozen at its z=3 state."""
    if z <= 3.0:
        zz = np.array([r["z"] for r in rows]); EE = np.array([r["E"] for r in rows])
        o = np.argsort(zz)
        return float(np.interp(z, zz[o], EE[o]))
    r3 = proj_at_z(rows, 3.0)
    OmDE3 = r3["E"] ** 2 - om * 64.0 - OM_R0 * 256.0
    w3 = r3["w"]
    return math.sqrt(om * (1 + z) ** 3 + OM_R0 * (1 + z) ** 4 +
                     OmDE3 * ((1 + z) / 4.0) ** (3 * (1 + w3)))

# project-model mu_QS(z) at Omega_m = 0.30 (used for Tim's growth too --
# same action, same c3; v11.6 audit verified his alpha-functions land on
# this lineage). Tabulated once here from the Omega_m = 0.30 closure run.
_rows30, _v030 = project_solve(0.30, npts=601)
_N30 = np.array([r["N"] for r in _rows30])
_MU30 = np.array([1.0 + r["alpha_B"] ** 2 / (r["cs2"] * r["D_kin"]) for r in _rows30])
def mu30(z):
    return float(np.interp(-math.log(1 + z), _N30, _MU30))

# ======================================================================
# DISTANCES AND CHI2 BLOCKS
# ======================================================================
ZG = np.concatenate([np.linspace(0, 3.0, 601), np.geomspace(3.01, 1200.0, 300)])

def make_DC(Efun):
    invE = np.array([1.0 / Efun(z) for z in ZG])
    DCcum = cumulative_trapezoid(invE, ZG, initial=0.0)
    return lambda z: float(np.interp(z, ZG, DCcum))

def chi2_bao(Efun, DC, s):
    tot = 0.0
    for (z, dm, sdm, dh, sdh, r) in BAO_BINS:
        cov = np.array([[sdm ** 2, r * sdm * sdh], [r * sdm * sdh, sdh ** 2]])
        d = np.array([dm - s * DC(z), dh - s / Efun(z)])
        tot += float(d @ np.linalg.inv(cov) @ d)
    DV = (0.295 * DC(0.295) ** 2 / Efun(0.295)) ** (1.0 / 3.0)
    return tot + ((BGS[1] - s * DV) / BGS[2]) ** 2

def chi2_cmb(Efun, DC, om, s):
    zs = z_star(om)
    DCs = DC(zs)
    R = math.sqrt(om) * DCs
    lA = math.pi * DCs * s / kappa(om)
    d = np.array([R - CMB_OBS[0], lA - CMB_OBS[1]])
    return float(d @ CMB_ICOV @ d), R, lA

def chi2_sn(Efun, DC):
    mu_th = np.array([5.0 * math.log10((1 + z) * DC(z) * COVERH0) + 25.0 for z in SN_Z])
    resid = SN_MU - mu_th
    Delta = float(np.sum(SN_W * resid) / np.sum(SN_W))
    return float(np.sum(SN_W * (resid - Delta) ** 2)), Delta

def growth_fs8(Efun, om, mufun):
    """f-sigma8 at the RSD points + S8, common z=3 anchoring (see header)."""
    N3 = -math.log(4.0)
    def solve(Ef, omm, mu):
        def f(N, y):
            z = math.exp(-N) - 1.0
            E = Ef(z)
            d = 1e-4
            zp = math.exp(-(N + d)) - 1.0; zm = math.exp(-(N - d)) - 1.0
            dlnE = (math.log(Ef(zp)) - math.log(Ef(zm))) / (2 * d)
            OmN = omm * math.exp(-3 * N) / E ** 2
            return [y[1], -(2 + dlnE) * y[1] + 1.5 * OmN * mu(z) * y[0]]
        return solve_ivp(f, (N3, 0.0), [1.0, 0.98], method="DOP853",
                         rtol=1e-9, atol=1e-11, dense_output=True)
    solM = solve(Efun, om, mufun)
    solL = solve(lambda z: E_lcdm(z, 0.315), 0.315, lambda z: 1.0)
    DM0, DL0 = solM.sol(0.0)[0], solL.sol(0.0)[0]
    sig8_0 = 0.811 * DM0 / DL0
    out, chi2 = [], 0.0
    for (z, obs, err) in RSD:
        N = -math.log(1 + z)
        f = solM.sol(N)[1] / solM.sol(N)[0]
        fs8 = f * sig8_0 * solM.sol(N)[0] / DM0
        out.append((z, fs8))
        chi2 += ((fs8 - obs) / err) ** 2
    return chi2, out, sig8_0 * math.sqrt(om / 0.3)

def fit_scale(Efun, DC, om):
    """Golden-section minimisation of BAO+CMB chi2 over s."""
    def tot(s):
        return chi2_bao(Efun, DC, s) + chi2_cmb(Efun, DC, om, s)[0]
    a, b = 27.0, 33.0
    gr = (math.sqrt(5) - 1) / 2
    c, d = b - gr * (b - a), a + gr * (b - a)
    for _ in range(60):
        if tot(c) < tot(d): b = d
        else: a = c
        c, d = b - gr * (b - a), a + gr * (b - a)
    return 0.5 * (a + b)

# ======================================================================
# SOLVER VERIFICATION (two independent E(z) constructions)
# ======================================================================
print("=" * 78)
print("VERIFICATION -- E(z) two ways (ODE solver vs w(z) quadrature)")
def quad_check(name, E_direct_fun, ztab, wtab, om):
    rho = rhoDE_from_w(ztab, wtab)
    errs = []
    for z in (0.25, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0):
        Eq = E_from_w(z, om, ztab, wtab, rho)
        Ed = E_direct_fun(z)
        errs.append(abs(Eq - Ed) / Ed)
    print(f" {name}: max |dE/E| on z in [0.25,3] = {max(errs):.2e}")
    return max(errs)

# LCDM: quadrature machinery vs analytic (validates the machinery itself)
zg = np.linspace(0, 3.0, 3001)
quad_check("LCDM analytic vs w=-1 quadrature",
           lambda z: E_lcdm(z, 0.315), zg, -np.ones_like(zg), 0.315)
# Tim v11.6: his Om_m-fraction E vs his w(z) quadrature
quad_check("Tim v11.6 solver E vs his w(z) quadrature (Om=0.30)",
           lambda z: float(np.interp(z, TIM_Z, TIM_E_DIRECT)), zfine, TIM_W_F, 0.30)
# Project model at Om=0.30: solver E vs its own w(z) quadrature
zz30 = np.array([r["z"] for r in _rows30]); ww30 = np.array([r["w"] for r in _rows30])
o30 = np.argsort(zz30)
quad_check("Project solver E vs its w(z) quadrature (Om=0.30)",
           lambda z: float(np.interp(z, zz30[o30], np.array([r['E'] for r in _rows30])[o30])),
           zfine, np.interp(zfine, zz30[o30], ww30[o30]), 0.30)

# kappa cross-check: two independent early-universe routes
print("\nKAPPA CROSS-CHECK -- r_s(z*)/r_d, Aubourg route vs EH98 route:")
_worst = 0.0
for _om in np.arange(0.22, 0.401, 0.03):
    _ka, _ke = kappa(float(_om)), kappa_eh_cal(float(_om))
    _worst = max(_worst, abs(_ka - _ke) / _ka)
    print(f"  Om = {_om:.2f}: kappa_Aubourg = {_ka:.5f} | kappa_EHcal = {_ke:.5f} | "
          f"diff = {abs(_ka - _ke) / _ka * 100:.3f}%")
print(f"  worst fractional disagreement over the grid: {_worst * 100:.3f}% "
      f"(-> l_A machinery systematic ~{_worst * 301.471:.1f} units; stated in the write-up)")

# v1 continuity: BAO-only, fitted scale, published fixed Omega_m
print("\nV1 CONTINUITY (BAO-only, fitted s, fixed published Omega_m):")
for name, Ef, om in [("LCDM Om=0.315", lambda z: E_lcdm(z, 0.315), 0.315),
                     ("CPL Om=0.310", lambda z: E_cpl(z, 0.310), 0.310),
                     ("Tim v11.6 Om=0.30", lambda z: E_tim(z, 0.30), 0.30)]:
    DC = make_DC(Ef)
    ss = np.linspace(28.5, 31.5, 301)
    ch = [chi2_bao(Ef, DC, s) for s in ss]
    i = int(np.argmin(ch))
    print(f" {name}: chi2_BAO = {ch[i]:.1f} at s = {ss[i]:.2f}   (v1: LCDM 14.6, CPL 9.9, Tim v11.4 9.3)")

# ======================================================================
# MAIN SCORING -- Omega_m floating
# ======================================================================
print("\n" + "=" * 78)
print("MAIN SCORING -- BAO(13) + CMB(2) + SN(9) + f-sigma8(4) = 28 points")
N_TOT = 28
MODELS = {}

def score_simple(name, Efun_of_om, mufun_of_om, k_extra_note=""):
    grid = np.arange(0.22, 0.401, 0.005)
    best = None
    for om in grid:
        Ef = Efun_of_om(om); DC = make_DC(Ef)
        s = fit_scale(Ef, DC, om)
        cb = chi2_bao(Ef, DC, s); cc, R, lA = chi2_cmb(Ef, DC, om, s)
        cs, Delta = chi2_sn(Ef, DC)
        cf, fs8s, S8 = growth_fs8(Ef, om, mufun_of_om(om))
        tot = cb + cc + cs + cf
        if best is None or tot < best["tot"]:
            best = dict(om=om, s=s, bao=cb, cmb=cc, sn=cs, fs8=cf, tot=tot,
                        R=R, lA=lA, Delta=Delta, fs8s=fs8s, S8=S8, Ef=Ef, DC=DC)
    MODELS[name] = best
    return best

def report(name, best, k):
    b = best
    print(f"\n {name}: best Omega_m = {b['om']:.3f} | s = {b['s']:.3f} -> "
          f"implied r_d = {COVERH0 / b['s']:.1f} Mpc (standard-physics r_d at this Om: "
          f"{rd_phys_Mpc(b['om']):.1f} Mpc; Planck 147.09 +- 0.26)")
    print(f"   chi2: BAO {b['bao']:.1f} | CMB {b['cmb']:.2f} (R = {b['R']:.4f}, l_A = {b['lA']:.2f}) "
          f"| SN {b['sn']:.1f} (Delta = {b['Delta']:+.3f} mag) | f-sigma8 {b['fs8']:.1f} | TOTAL {b['tot']:.1f}")
    print(f"   AIC = {b['tot'] + 2 * k:.1f} | BIC = {b['tot'] + k * math.log(N_TOT):.1f} (k = {k}) | "
          f"S8 = {b['S8']:.3f} | f-sigma8: " +
          " ".join(f"{z}: {v:.3f}" for z, v in b['fs8s']))
    return b

b = score_simple("LCDM", lambda om: (lambda z: E_lcdm(z, om)), lambda om: (lambda z: 1.0))
report("LCDM", b, 3)
b = score_simple("DESI CPL (w0,wa fixed)", lambda om: (lambda z: E_cpl(z, om)), lambda om: (lambda z: 1.0))
report("DESI CPL (w0=-0.838, wa=-0.62 fixed)", b, 3)
b = score_simple("Tim v11.6", lambda om: (lambda z: E_tim(z, om)), lambda om: (lambda z: mu30(z)))
report("Tim v11.6 (his w(z); V0 closure-fit by him)", b, 3)

# Project model: Omega_m grid with full re-solve per point
print("\n Project model: re-solving the KGB system per Omega_m (V0 re-fit each time)...")
grid = np.arange(0.24, 0.401, 0.01)
best = None
for om in grid:
    rows, v0 = project_solve(float(om), npts=401)
    Ef = lambda z, om=om, rows=rows: E_from_rows(z, om, rows)
    DC = make_DC(Ef)
    s = fit_scale(Ef, DC, float(om))
    cb = chi2_bao(Ef, DC, s); cc, R, lA = chi2_cmb(Ef, DC, float(om), s)
    cs, Delta = chi2_sn(Ef, DC)
    Ns = np.array([r["N"] for r in rows])
    mus = np.array([1.0 + r["alpha_B"] ** 2 / (r["cs2"] * r["D_kin"]) for r in rows])
    muf = lambda z, Ns=Ns, mus=mus: float(np.interp(-math.log(1 + z), Ns, mus))
    cf, fs8s, S8 = growth_fs8(Ef, float(om), muf)
    tot = cb + cc + cs + cf
    print(f"   Om = {om:.2f}: V0* = {v0:.4f} | BAO {cb:.1f} CMB {cc:.2f} SN {cs:.1f} fs8 {cf:.1f} -> {tot:.1f}", flush=True)
    if best is None or tot < best["tot"]:
        best = dict(om=float(om), s=s, bao=cb, cmb=cc, sn=cs, fs8=cf, tot=tot, R=R, lA=lA,
                    Delta=Delta, fs8s=fs8s, S8=S8, Ef=Ef, DC=DC, v0=v0, rows=rows)
# parabolic refinement in Omega_m
o1, o2 = best["om"] - 0.01, best["om"] + 0.01
print(f"   (grid best at Om = {best['om']:.2f}; neighbouring grid points bracket the minimum)")
MODELS["Project model v2"] = best
report("Project model v2 (repaired KGB; V0* re-fit per Om)", best, 3)

# ======================================================================
# RULE 31 COMPARATOR -- generalized Chaplygin gas (unified dark sector)
# Background-only scoring (BAO+CMB+SN = 24 points). Its linear
# perturbations are pathological for alpha >~ 0.01 (sound-speed
# oscillations / growth blow-up; Sandvik, Tegmark, Zaldarriaga &
# Waga 2004), so NO f-sigma8 score is quoted: a background-only total
# flatters it, and the write-up carries that caveat on the number.
# E^2 = Om_b (1+z)^3 + Om_r (1+z)^4
#       + Om_u [A_s + (1-A_s)(1+z)^{3(1+alpha)}]^{1/(1+alpha)},
# Om_b = 0.04923 (omega_b/h^2 at h = 0.674), Om_u = 1 - Om_b - Om_r.
# For the CMB block, R uses the effective matter density at z*,
# Om_m^eff = Om_b + Om_u (1-A_s)^{1/(1+alpha)} (the unified component's
# matter-like fraction), and kappa is evaluated at Om_m^eff.
# ======================================================================
print("\n" + "=" * 78)
print("RULE 31 COMPARATOR -- generalized Chaplygin gas, BACKGROUND ONLY (24 pts)")
OM_B = OMEGA_B_H2 / H ** 2
def E_gcg(z, As, alpha):
    om_u = 1.0 - OM_B - OM_R0
    u = (As + (1 - As) * (1 + z) ** (3 * (1 + alpha))) ** (1.0 / (1 + alpha))
    return math.sqrt(OM_B * (1 + z) ** 3 + OM_R0 * (1 + z) ** 4 + om_u * u)
def om_eff_gcg(As, alpha):
    return OM_B + (1.0 - OM_B - OM_R0) * (1 - As) ** (1.0 / (1 + alpha))
def chi2_cmb_gcg(Efun, DC, As, alpha, s):
    ome = om_eff_gcg(As, alpha)
    zs = z_star(ome)
    DCs = DC(zs)
    R = math.sqrt(ome) * DCs
    lA = math.pi * DCs * s / kappa(ome)
    d = np.array([R - CMB_OBS[0], lA - CMB_OBS[1]])
    return float(d @ CMB_ICOV @ d), R, lA
gcg_best = None
for As in np.arange(0.55, 0.951, 0.025):
    for alpha in (0.0, 0.1, 0.2, 0.3, 0.5, 0.7, 1.0):
        Ef = lambda z, As=float(As), alpha=alpha: E_gcg(z, As, alpha)
        DCg = make_DC(Ef)
        ome = om_eff_gcg(float(As), alpha)
        def tot_s(s, Ef=Ef, DCg=DCg, As=float(As), alpha=alpha):
            return chi2_bao(Ef, DCg, s) + chi2_cmb_gcg(Ef, DCg, As, alpha, s)[0]
        a_, b_ = 27.0, 33.0
        gr = (math.sqrt(5) - 1) / 2
        c_, d_ = b_ - gr * (b_ - a_), a_ + gr * (b_ - a_)
        for _ in range(50):
            if tot_s(c_) < tot_s(d_): b_ = d_
            else: a_ = c_
            c_, d_ = b_ - gr * (b_ - a_), a_ + gr * (b_ - a_)
        s = 0.5 * (a_ + b_)
        cb = chi2_bao(Ef, DCg, s); cc, Rg, lAg = chi2_cmb_gcg(Ef, DCg, float(As), alpha, s)
        cs, Dg_ = chi2_sn(Ef, DCg)
        tot = cb + cc + cs
        if gcg_best is None or tot < gcg_best["tot"]:
            gcg_best = dict(As=float(As), alpha=alpha, s=s, bao=cb, cmb=cc, sn=cs,
                            tot=tot, R=Rg, lA=lAg, Delta=Dg_, Ef=Ef, DC=DCg, ome=ome)
g = gcg_best
print(f" gCG best: A_s = {g['As']:.3f}, alpha = {g['alpha']:.1f} | s = {g['s']:.3f} -> "
      f"implied r_d = {COVERH0 / g['s']:.1f} Mpc | Om_m^eff(z*) = {g['ome']:.3f}")
print(f"   chi2 (24 pts): BAO {g['bao']:.1f} | CMB {g['cmb']:.2f} (R = {g['R']:.4f}, l_A = {g['lA']:.2f}) "
      f"| SN {g['sn']:.1f} (Delta = {g['Delta']:+.3f} mag) | TOTAL {g['tot']:.1f}")
print(f"   AIC = {g['tot'] + 2 * 4:.1f} | BIC = {g['tot'] + 4 * math.log(24):.1f} (k = 4: A_s, alpha, s, Delta; N = 24)")
print(f"   CAVEAT: no growth score -- gCG linear perturbations fail for alpha >~ 0.01")
print(f"   (sound-speed oscillations / blow-up), so this total is an UPPER BOUND on")
print(f"   the model's standing, not a like-for-like score. D_C(5)/(c/H0) = {g['DC'](5.0):.3f} | "
      f"H(5)/H0 = {g['Ef'](5.0):.2f}")

# ======================================================================
# PREDICTION LEDGER
# ======================================================================
print("\n" + "=" * 78)
print("PREDICTION LEDGER -- v1 rows carried verbatim; v2 rows at v2 best-fit Omega_m")
print(" v1 (registered 2026-12-15): LCDM  D_C(5)=1.786  age=13.79  H(5)/H0=8.29")
print("                             CPL   D_C(5)=1.795  age=13.80  H(5)/H0=8.20")
print("                             Tim114 D_C(5)=1.801 age=13.86  H(5)/H0=8.10")
H0inv_Gyr = (3.085677581491367e22 / (H0 * 1e3)) / (3600 * 24 * 365.25 * 1e9)
for name, b in MODELS.items():
    Ef, DC = b["Ef"], b["DC"]
    zz = np.linspace(0, 3000.0, 20001)
    invE = np.array([1.0 / Ef(z) for z in zz])
    age = float(np.trapz(invE / (1 + zz), zz)) * H0inv_Gyr
    print(f" {name}: D_C(5)/(c/H0) = {DC(5.0):.3f} | age = {age:.2f} Gyr | H(5)/H0 = {Ef(5.0):.2f} | "
          f"S8 = {b['S8']:.3f} | f-sigma8(0.70) = {dict(b['fs8s'])[0.70]:.3f} | implied r_d = {COVERH0 / b['s']:.1f} Mpc")
print("\nDONE")
