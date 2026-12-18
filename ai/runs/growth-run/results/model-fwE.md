# Stage 5 — FW-E (UDO-EFT framework, Completion E), model card

Assembled by the coordinator from the on-disk JSONs
(`stage5_fwE_base.json`, `stage5_fwE_narrow.json`) — disk values govern.
Completion E: energy-transfer 4-vector parallel to the condensate
4-velocity; the condensate's perturbation equations are exactly CDM's
(modified background only) — this is also what the Stage-1 CLASS fork
implements. Sampler: dynesty nlive=600, dlogz=0.05 (primary) + Laplace at
MAP (second estimator), per P1–P8. Run history: multiple VM restarts
(Dec 17, ~05:33 / ~07:37 / ~11:56 UTC) killed in-flight runs; the JSONs
below are the successful re-runs verified on disk.

## Evidence

| mode | lnZ (dynesty) | lnZ (Laplace) | χ² at MAP | ncall |
|---|---|---|---|---|
| base | −32.016 ± 0.167 | −33.217 | 24.87 | 83,213 |
| narrow | −30.263 ± 0.158 | −33.217 | 24.87 | 71,473 |
| freeex | **−31.957 ± 0.167** | −33.298 ⚠ | 23.675 ⚠ | 354,281 |

Estimator agreement: base 1.20 (within tolerance); **narrow 2.95 —
FLAGGED (> 2)**: dynesty −30.263 vs Laplace −33.217. Cause, as coded:
the Laplace estimator carries no prior-volume term, so it is identical
across base/narrow while dynesty moves by the prior-volume change; the
flag is therefore expected for every narrow mode (CPL narrow: 3.16;
FW-M narrow: 2.81) and does not indicate a sampling problem. Dynesty is
primary throughout. (Correction, Dec 17: an earlier version of this
card quoted the narrow gap as 0.95 — an arithmetic error in the
coordinator's assembly, caught by the FW-E child agent's disk check;
the on-disk JSONs were always correct.)

Prior-scan spread (dynesty): lnZ_narrow − lnZ_base = **+1.753**, vs the
pure prior-volume prediction ln[(2·5)/(0.9·2)] = +1.715 — a prior-volume
effect; the MAP and χ² are unchanged. Model ordering is unchanged under
the scan.

## MAP parameters (identical in base and narrow)

h = 0.6710, ω_m,early = 0.12050, w₀ = −0.7821, wₐ = −0.4751,
σ₈,₀ = 0.8025, dSN = −0.1653. Ω_m(0) = 0.2975, S₈(MAP) = 0.7992.

## χ² blocks at MAP (base)

BAO 8.143 · SN 13.777 · RSD 1.436 · S₈ 1.518 (total 24.87).

## Role in the gate

Base-mode Δln Z (dynesty): FW-E − ΛCDM = **+6.33**; FW-E − CPL =
**+0.22** (statistical tie); FW-E − FW-M = +0.01 (completion spread).

## freeex (ε_ex, a_c floated) — landed Dec 17, 2026 ~21:00 UTC

Run history: five uncheckpointed attempts were killed by VM restarts;
the run was then checkpointed (dynesty checkpoint every 60 s, per
Calvin's Dec 17 instruction) and survived two further restarts
(17:50 and ~19:10 UTC) by resuming from checkpoint. Final ncall =
354,281 reflects the resumed sampler's accumulated calls.

**Occam price of the exchange law (dynesty): freeex − base =
−31.957 − (−32.016) = +0.06 ± ~0.24 — floating the law's two parameters
costs no evidence.** Within the declared prior box (ε_ex ∈ (0, 0.30),
a_c ∈ (0.30, 1.0)) the extra freedom neither helps nor hurts: the
exchange parameters are weakly identified by the carried dataset.

⚠ **MAP caveat (this mode only):** the coded MAP search is an
unconstrained Nelder-Mead on −log L, and for this mode it converged
outside the prior box (ω_m,early = 0.2218 vs box (0.08, 0.16);
ε_ex = 0.4464 vs box (0, 0.30); the remaining coordinates are in-box:
h = 0.7682, w₀ = −0.7868, wₐ = −0.1332, σ₈,₀ = 0.8286, dSN = +0.1276,
a_c = 0.3275). The quoted χ² = 23.675 and S₈(MAP) = 0.7982 are
therefore an *unconstrained* likelihood optimum, not a posterior MAP,
and the Laplace figure (−33.298) is **not a valid second estimator**
for the boxed posterior in this mode — it is recorded for completeness
and flagged. The dynesty evidence is unaffected: nested sampling
integrates strictly inside the prior box via the prior transform. The
out-of-box optimum is itself a reported finding: the unconstrained
likelihood prefers ε_ex ≈ 0.45, far from the registered 0.08 — the
registered point is not where this dataset's likelihood peaks, though
inside the declared box the evidence difference is negligible (+0.06).
