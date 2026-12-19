# Sprint Round 4 — explorer curves run record (Dec 19, 2026)

**Purpose.** The curve data behind `site/explore.html` (H(z), fσ8(z), Ω_DE(z),
DESI DR2 BAO comparison at the fiducial point), computed for the website sprint
Round 4 with the project's own filed integrators — no new physics code.

**Code.** `site-tools/sprint_curves.py`, importing the filed modules unchanged:
`growth-run/code/backgrounds.py`, `growth-run/code/growth.py`,
`growth-run/code/stage5.py` (the filed D2 data stack), `own-model/code/medium.py`
(MF-1). Grid: z = 0…3 in steps of 0.05.

**Settings (the D2 fiducial point, per `growth-run/code/fiducial_growth.py`).**
h = 0.674; ω_m,early = 0.1200 (ΛCDM, CPL), 0.11944 (FW); CPL/FW at
w₀ = −0.850, wₐ = −0.198. σ₈ anchored to CLASS ΛCDM 0.8233 (A_s = 2.1e-9, Stage-3
Gate A); other models scaled by their D(1) ratio — the filed anchoring.
MF-1: log₁₀n = 6, Ω_m0 = 0.3151 (the Ω_m implied by the filed P3-corrected pair
σ₈ = 0.722, S₈ = 0.740), h = 0.674.

**Per-model choices (documented per the sprint brief).**
- ΛCDM / CPL / FW-E / FW-M: curves from the filed integrator
  (`growth_factors_fast`). FW-E and FW-M share one background, so their H(z),
  Ω_DE(z), and BAO rows are identical; they differ only in fσ₈(z) — as filed.
- MF-1: H(z), Ω_DE(z) (= ρ_*/ρ_tot), distances and r_d from `medium.py`
  (r_d via its corrected `omega_m_early_eff` = 146.87 Mpc). **fσ₈: points only**
  — the filed P3-corrected values at z = 0.38/0.51/0.61/0.70
  (0.416/0.416/0.412/0.407). No MF-1 growth integrator exists in the record, so
  no curve is drawn; the page says so.

**Spot-check against the filed record (all exact).** σ₈(0): ΛCDM 0.8233,
CPL 0.8041, FW-E 0.8074, FW-M 0.8192 — identical to the values filed in
`data.json` (growth-run integrator column). r_d: ΛCDM/CPL 147.07 Mpc,
FW 147.22 Mpc — as filed. BAO residuals are diagonal display diagnostics;
the scored Stage-5 χ² uses the full 2×2 covariance (stage5.py), unchanged.

**Output.** `site/curves.json` — sha256
`854498e448ea6cea238ea9b717752a5de38bc0c39ebfff950c8d41b3bdb9603c` at generation.
Filed with the sprint (design-change register, Round 4 execution record).
