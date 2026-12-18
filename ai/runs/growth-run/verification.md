# Independent Verification — D2 Growth Run Fiducial Growth Numbers

*Parallel QA pass, Dec 16–17, 2026. Scope: the filed fiducial record only
(`results-by-stage.md`, `deltaQ-derivation.md`, `code/`). The run's files
were not modified. Rerun script: `verification_rerun.py`; raw output:
`verification_rerun_output.txt` (this folder). The filed computation itself
was re-executed unmodified: `code/fiducial_growth.py` under
`~/workspace/tim-project/.venv-d2`.*

## Headline

**VERIFIED, with two minor record discrepancies flagged (D-V1, D-V2) —
neither changes any filed growth number.** Every fiducial σ₈, S₈ and
fσ₈ value in the filed table reproduces digit-for-digit on rerun; the
derivation's three load-bearing algebra claims (closure, rocket-term sign
and range, G double-counting) all check out independently; the CLASS
σ₈ anchor is independently confirmed to 1×10⁻⁴.

## 1. Rerun of the filed fiducial computation — CONFIRMED

Registered fiducial: h = 0.674, ω_b = 0.02236, ω_A,CMB = 0.11944 (ΛCDM/CPL
at ω_c = 0.1200), ε_ex = 0.08, a_c = 0.676, w₀ = −0.850, wₐ = −0.198;
σ₈ anchored to CLASS ΛCDM σ₈(0) = 0.8233 at A_s = 2.1×10⁻⁹, identical
primordial ICs at a = 0.01. Rerun output vs filed table:

| model | σ₈(0) rerun / filed | S₈ rerun / filed | fσ₈(0.38, 0.51, 0.61, 0.70) rerun / filed |
|---|---|---|---|
| ΛCDM | 0.8233 / 0.8233 ✓ | 0.8415 / 0.8415 ✓ | 0.4825, 0.4808, 0.4755, 0.4687 — identical ✓ |
| CPL(−0.850, −0.198) | 0.8041 / 0.8041 ✓ | 0.8218 / 0.8218 ✓ | 0.4585, 0.4575, 0.4535, 0.4481 — identical ✓ |
| FW-E (integrator) | 0.8074 / 0.8074 ✓ | 0.7975 / 0.7975 ✓ | 0.4591, 0.4601, 0.4572, 0.4526 — identical ✓ |
| FW-M (integrator) | 0.8192 / 0.8192 ✓ | 0.8092 / 0.8092 ✓ | 0.4746, 0.4736, 0.4691, 0.4632 — identical ✓ |
| FW-G (diagnostic) | 0.8597 / 0.8597 ✓ | 0.8491 / 0.8491 ✓ | 0.5291, 0.5267, 0.5188, 0.5089 vs filed ≈0.529, 0.527, 0.519, 0.509 ✓ |

The FW-E CLASS-fork row (σ₈ = 0.8254, S₈ = 0.8153) is a Stage-1 gate
output, not an output of `fiducial_growth.py`; it was not re-derived in
this pass (its +2.23% offset from the integrator is explained in the filed
record as transfer-shape + δ_ψ, and is declared not to propagate to
Stage 5). The doom-factor table in the derivation (§7) also reproduces
exactly on rerun: d = +11.436, −7.089, −2.176, −1.065, −0.348, −0.144,
−0.023 at a = 0.20…1.00 vs filed +11.4, −7.1, −2.2, −1.1, −0.35, −0.14,
−0.02 ✓.

**Independent anchor check:** stock classy (`.venv-d2`), ΛCDM at
A_s = 2.1×10⁻⁹, ω_b = 0.02236, ω_cdm = 0.1200, h = 0.674, n_s = 0.9649
gives σ₈ = **0.8232**, vs the filed anchor **0.8233** — agreement to
1×10⁻⁴ (0.012%), attributable to settings/rounding in the gate run.
Recorded exactly, both ways; no filed number is affected at its quoted
precision.

## 2. Derivation algebra spot-checks — ALL CONFIRMED

**(a) Closure δ𝒬 = 𝒬δ_A — CONFIRMED.** From the printed law,
Q/(Hρ_A) = d ln ρ_A/d ln a + 3 = −3ε_ex u e^{−u} ≡ q(a): the rate
Γ(a) = −Q/ρ_A = 3Hε_ex u e^{−u} is a function of time (background
quantities) alone, so perturbing ρ_A at fixed a gives δ𝒬 = 𝒬δ_A
identically, and A's perturbed continuity equation is source-free.
Numeric cross-check: q recovered from the tabulated background's
logarithmic derivative agrees with the direct formula to ≤10⁻⁶ at
a = 0.3–0.85 (at a = 1 the tabulated-gradient value −0.030751 vs direct
−0.030514 is an endpoint one-sided-gradient artifact of this check's
method, not of the run; the analytic value governs).

**(b) Completion M rocket term: sign and q range — CONFIRMED.**
q(a) = −3ε_ex u e^{−u}; u e^{−u} peaks at u = 1 (a = a_c) with value
1/e, so q_min = −3(0.08)/e = **−0.088291**, and q → 0⁻ at both ends:
range **[−0.0883, 0]** exactly as filed. Sign: with q < 0 and θ_A < 0
(infall), the term −ℋq(θ_A − θ_ψ) is negative, deepening infall —
anti-drag for energy loss A → ψ, as filed. Behavioural confirmation:
the integrator gives D_M(1)/D_E(1) = **1.01464** (M enhances growth over
E, σ₈ 0.8192 vs 0.8074), and the code's implementation
(`growth.py`, M branch: `− q·tA` in d(θ_A/ℋ)/d ln a) matches the
derivation's conformal-time form after the ℋ'/ℋ² conversion.

**(c) Completion G double-counting diagnosis — CONFIRMED, with the
excursion quantified exactly (see D-V2).** The G system books the
exchange twice: the background dilution is carried by w_A(a) in the
background, and the Hu closure for a *separately conserved* fluid then
adds +3ℋw_Aδ_A to the continuity equation plus a non-adiabatic δp_A,
whereas the action-faithful system has δp_A = 0 and a source-free
continuity equation. G is therefore a different system, not a third
completion — diagnosis as filed in derivation §5 stands.

## 3. S₈ pulls against the growth data

Data as specified for this check: DES Y6 S₈ = 0.789 ± 0.012;
KiDS-Legacy 0.815 ± 0.019 (symmetrised error as filed in
`results-by-stage.md`); Planck 0.832 ± 0.013. Pull = (model − data)/σ.

| model | S₈ | DES Y6 | KiDS-Legacy | Planck |
|---|---|---|---|---|
| ΛCDM | 0.8415 | +4.37σ | +1.39σ | +0.73σ |
| CPL | 0.8218 | +2.73σ | +0.36σ | −0.78σ |
| FW-E (integrator) | 0.7975 | +0.71σ | −0.92σ | −2.65σ |
| FW-E (CLASS fork, filed) | 0.8153 | +2.19σ | +0.02σ | −1.28σ |
| FW-M | 0.8092 | +1.68σ | −0.31σ | −1.75σ |
| FW-G (diagnostic only) | 0.8491 | +5.01σ | +1.79σ | +1.32σ |

Reading: at the registered fiducial (not fitted), the framework's two
canonical completions sit between the lensing measurements and Planck —
E-integrator is the closest of all rows to DES Y6 (+0.71σ) but −2.65σ
from Planck; the fork's E value is essentially on KiDS-Legacy. ΛCDM at
this anchor is +4.37σ above DES Y6. These are fiducial-point pulls, not
likelihood results; Stage 5 owns the fitted comparison.

## 4. Discrepancies flagged (Rule 20 precision)

**D-V1 — S₈ data block inside `code/fiducial_growth.py` disagrees with
the filed stage record.** The script prints (print-only; it does not
enter the growth table):
`DES Y6 (0.802, 0.010)`, `KiDS-Legacy (0.815, 0.012)`.
`results-by-stage.md` files: `DES Y6 0.789 ± 0.012`,
`KiDS-Legacy 0.815 ± 0.019` (symmetrised), and those are the values used
in §3 above (DES/Planck as specified for this check). Consequence if
unreconciled: pulls computed off the script's printed block differ
materially — e.g. FW-E (integrator) vs DES Y6 is **+0.71σ** on
0.789 ± 0.012 but **−0.45σ** on 0.802 ± 0.010 (a sign flip). No filed
growth number changes; the memo should adopt one dataset (the stage
record's) and correct the script's print block.

**D-V2 — the filed "+5%" size of the G excursion is exact only against
Completion M.** Exact ratios from the verified table:
σ₈(G)/σ₈(E) − 1 = **+6.48%**; σ₈(G)/σ₈(M) − 1 = **+4.94%**.
`results-by-stage.md` ("a +5% excursion outside the E–M bracket") and
derivation §5 ("σ₈ = 0.860 against E's 0.807 and M's 0.819 — a +5%
excursion") are correct as a bracket statement rounded against M, but
understate the excursion against E — the completion the CLASS fork
actually implements — by 1.5 percentage points. The qualitative verdict
(G outside the bracket; a documented hazard) is unaffected. (The
derivation's "0.860" vs the table's 0.8597 is ordinary rounding,
consistent.)

**Not discrepancies:** the classy anchor (0.8232 here vs 0.8233 filed,
§1) and the a = 1 gradient artifact in §2(a) are recorded for exactness;
both are at or below the precision any filed claim uses.

## 5. Bottom line for the verdict memo

The fiducial growth numbers the memo will cite — σ₈ = 0.8233 / 0.8041 /
0.8074 / 0.8192 (ΛCDM / CPL / FW-E / FW-M), S₈ = 0.8415 / 0.8218 /
0.7975 / 0.8092, fork E σ₈ = 0.8254 (filed, not re-derived here), G
σ₈ = 0.8597 as a formulation diagnostic — are **independently
verified**. The derivation's closure, rocket-term sign, and q range are
correct as filed. Two record items need reconciling before the memo is
final: the S₈ dataset printed in `fiducial_growth.py` (D-V1) and the
"+5%" G-excursion phrasing (D-V2: +6.48% vs E, +4.94% vs M).
