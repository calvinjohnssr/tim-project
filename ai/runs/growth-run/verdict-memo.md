# Verdict Memo: D2 Growth Run (Tim Project, UDO-EFT) — FINAL

**Status: FINAL — the D2 growth run is complete (Dec 17, 2026).**

This memo closes the run. Every number in it is copied from the filed
record in this folder: `results-by-stage.md`, `deltaQ-derivation.md`,
`results/planck-leg.md`, `results/model-{lcdm,cpl,fwE,fwM}.md`, and the
Stage 5 JSONs in `results/`. No number here is new.

Framework as run: the v4 UDO-EFT dark sector — condensate A at its GDM
address (w_A(a) ∈ [0, +0.029] peaking at a_c = 0.676, c_s,A² = 0,
c_vis² = 0), ψ a CPL fluid (fiducial w₀ = −0.850, wₐ = −0.198,
c_s,ψ² = 1, smooth), exchange law
ρ_A(a) = ρ_A,CMB · a⁻³ · exp[−ε_ex(1 − e^(−u))], u = (a/a_c)³, with the
printed constants ε_ex = 0.08, a_c = 0.676 (registered, not fitted, in
base mode). Fiducial cosmology: h = 0.674, ω_b = 0.02236,
ω_A,CMB = 0.11944. Run executed Dec 16–17, 2026, under the deeper-pass
§5 plan as amended by the Workstream D readiness verdict.

---

## 1. Plain-language verdict

This run does not solve anything toward a unified field theory, and it
was never a unification test. Nothing in this run derives the matter
sector, unifies dark matter and dark energy into one dynamics, or tests
a unification claim.

What this run was, and what it did, is narrower and concrete: it tested
whether the framework's dark sector is **distinctive in the growth
sector** — whether the printed exchange law, carried honestly into the
perturbation equations, produces growth of structure (σ₈, S₈, fσ₈)
that can be computed, checked against independent codes, scored against
the current data, and subjected to the registered evidence gate.

On that question the run reached a complete scored answer:

- The perturbation problem turned out to be well-posed only after a
  negative derivation result: the printed action contains no term that
  generates the exchange Q at all. The closure of the perturbed system
  is forced by the exchange law's own form; the frame of the transfer
  is not forced, so two completions (E and M) were carried and scored
  instead of one answer being asserted (§2a).
- Both completions were implemented and verified — a Python growth
  integrator checked against stock CLASS to <0.01% on the control
  systems, and a patched CLASS fork (full Boltzmann) for Completion E —
  and both produce fiducial growth numbers that sit alongside the filed
  S₈ and RSD fσ₈ data (§2c).
- **The registered evidence gate was applied and the framework passed
  it** (§4): on the carried dataset (DESI DR2 BAO + Pantheon+
  compressed + RSD fσ₈ + three S₈ Gaussians), the framework's dark
  sector is evidence-preferred over ΛCDM by Δln Z = **+6.33** (E) /
  **+6.31** (M), and statistically **tied with DESI CPL** (+0.22 /
  +0.21, inside sampling errors). The kill condition registered in
  advance — Δln Z < 0 against the framework — **did not occur**. The
  framework's dark sector survives as a scored, data-competitive
  statement in the growth/expansion sector; it is **not** shown to be
  distinctive from a plain CPL dark-energy fluid, which is what its
  ψ trajectory is, in sampled form.
- Floating the exchange law's own parameters (freeex) costs between
  −0.39 and +0.06 lnZ units: the law is neither evidence-expensive nor
  evidence-earning on current data (§4).
- The run also found one genuine defect on the framework's side, owed
  repair by the framework, not by this run: at the fiducial point the
  ψ density goes negative at early times (§6).
- What the run did **not** decide: the full-Planck evidence. At their
  fiducial points both CPL and FW-E are Planck-poor by point
  evaluation (§3); a Planck-competitive joint refit is the named
  batch-compute remainder, not a local one.

---

## 2. What the run decided

### 2a. The δQ derivation outcome

From `deltaQ-derivation.md`, Stage-2 verdict as filed:

> δQ is underdetermined by the printed action for a proved reason (no
> generating term; ρ_A is constraint dust). The derivation fixes the
> closure (δ𝒬 = 𝒬δ_A), the intrinsic perturbation content
> (δp_A = c_s,A² = π_A = 0), and reduces the remaining freedom to the
> transfer frame. Completions E and M are implemented and scored as a
> declared systematic; C is bounded; G is diagnosed as a formulation
> artifact with a +5% σ₈ bias at the fiducial point. Amendment (1) is
> satisfied in its fallback form, with the reason for the fallback
> derived, not asserted.

In detail:

- **The action generates no Q.** Three filed facts combine: (i) the
  aether's own FLRW stress ∝ c₁₂₃H² vanishes identically at the
  repair's [R6] point (c₁₂₃ = c₁₃ + c₂ = 0); (ii) ρ_A is
  inserted/constraint (mimetic) dust — an integration constant with no
  Lagrangian density to vary; (iii) no printed A–ψ coupling has ρ_A as
  an argument. As filed: "The absence is proved, not merely un-found."
  The minimal generating term (dust particles of ψ-dependent mass,
  Q = (d ln m/dψ)ψ̇ρ_A — "Completion C") is new structure the papers
  never print.
- **The closure is forced; the frame is not.** With
  Γ(a) ≡ −Q/ρ_A = 3Hε_ex u e^(−u) a function of time alone,
  δ𝒬 = 𝒬δ_A in either frame, so A's perturbed continuity equation is
  source-free in both canonical completions (the decaying-CDM closure).
- **Completion E** (𝒬^μ ∥ u_A^μ): A's perturbation equations are
  exactly CDM's; only the background is modified. This is what the
  Stage 1 CLASS fork implements.
- **Completion M** (𝒬^μ ∥ u_ψ^μ): A's Euler equation gains the rocket
  term −ℋq(θ_A − θ_ψ), q ≡ Q/(Hρ_A) = −3ε_ex u e^(−u) ∈ [−0.0883, 0] —
  anti-drag for energy loss (growth enhancement vs E). Sign fixed by
  4-momentum bookkeeping and cross-checked against the
  coupled-quintessence literature.
- **Completion G** (effective-GDM/Hu closure) is **not** a completion:
  it double-counts (exchange booked once in w(a), once in the closure).
  Integrated only as a formulation-sensitivity diagnostic: at the
  fiducial it gives σ₈ = 0.8597, a +5% excursion **outside** the E–M
  bracket — a documented hazard for any future GDM-parametrised
  Boltzmann fit of this framework.
- **Completion C** bounded ((ℋ/k)²-suppressed extra sources on scored
  scales; shares M's drag structure as δψ → 0) and not scored
  separately.
- **Doom factor** d ≡ Q/(3ℋρ_ψ(1+w_ψ^int)): at every epoch where the
  transfer is appreciable (a ≥ 0.5), |d| ≤ 1.1 and falling; the large
  early values (+11.4 at a = 0.20) are the fluid-variable artefact at
  ψ's intrinsic phantom crossing (a ≈ 0.242). Implementation law
  recorded: ψ must be field-represented/smooth in any implementation.

### 2b. Gate outcomes summary

**Stage 2 background gate — PASSED exactly.** The constructed
background reproduces the deeper-pass §5 exchange table to the digit:
ρ_A deviations from a⁻³ of −0.67% at a = 0.3, −4.93% at a_c, −7.40% at
a = 1, asymptote −7.69%; w_A = +0.0064 / +0.0294 / +0.0102 at the same
points. Total conservation holds by construction (component-wise
analytic check; independently confirmed by forward-shooting
integration).

**Stage 3 — five-point solver verification: ALL GATES PASSED.**

- Gate A/C: the Python miniature integrator matches stock CLASS
  (classy, .venv-d2) on ΛCDM D(z) and fσ₈(z) to <0.01% at
  z = 0.38/0.51/0.61/0.70, and likewise against CLASS-fld for the CPL
  system. (An initial −6…−9% fσ₈ discrepancy was traced to a dropped
  −(ℋ′/ℋ²)θ term in the d(θ/ℋ)/d ln a equation and fixed in
  code/growth.py.)
- Gate B (Q→0 exactness): FW(ε=0) ≡ CPL at the same trajectory and
  FW(ε=0, w=−1) ≡ ΛCDM, ratios 1.00000000.
- Gate D (IC insensitivity): D(0.5)/D(1) stable to 10⁻⁵ for
  a_ini ∈ [0.005, 0.02]; at a = 0.01 the exchange rate is ~10⁻⁷ and
  Ω_ψ ~ 10⁻⁹, so the coupled adiabatic attractor is the standard one.
- Gate E (scale independence): CLASS growth is scale-independent to
  5 digits over k = 0.01–0.3 h/Mpc, justifying the single-effective-k
  integrator on scored scales.

**Stage 1 — CLASS fork: COMPLETE, gates passed with declared
tolerances.** Implementation: CLASS 3.4.5.0 source in
`class-fork/class_src`, patch script `class-fork/apply_patch.py`
(idempotent; reproduces the tree exactly). Contents as filed:
(i) input parameters `gdm_eps`, `gdm_ac` — background.c multiplies
ρ_cdm by exp[−gdm_eps(1 − exp(−(a/gdm_ac)³))] (with gdm_eps = 0 the
factor is skipped, bitwise stock); (ii) a new fluid equation-of-state
mode **TAB** reading w(a) from a table file. The fiducial w_ψ^eff table
(`class-fork/wpsi_table_fiducial.dat`, 300 points, a ∈ [0.03, 1]) is
verified to reproduce the Python background's ρ_ψ(a) to 5 digits. The
fork's perturbations are Completion E by construction. Three fork bugs
were found and fixed during the gates, each recorded in
apply_patch.py (derivs stray write; input budget closure; table
loader) — see `results-by-stage.md` for the filed detail.

- Gate 1a (CDM limit): **PASSED exactly.** Fork with gdm_eps = 0 / CLP
  ΛCDM gives σ₈(0) = 0.8233, identical to stock classy at the same
  parameters.
- Gate 1b (FW background): **PASSED.** Fork E(z) vs the Python
  consistent background: max relative difference 0.0002% over z = 0–3;
  Hubble(0)·c = 67.4 exactly.
- Gate 1c (FW growth): **PASSED with declared tolerances.** See §2c
  for the numbers and the declared systematic.

### 2c. Headline growth numbers at the fiducial point

Filed table (identical primordial ICs at a = 0.01; σ₈ anchored to
CLASS ΛCDM σ₈(0) = 0.8233 at A_s = 2.1×10⁻⁹, ω_c = 0.1200, h = 0.674 —
growth-only integrator; fork values where noted):

| model | σ₈(0) | S₈ | fσ₈(0.38) | fσ₈(0.51) | fσ₈(0.61) | fσ₈(0.70) |
|---|---|---|---|---|---|---|
| ΛCDM | 0.8233 | 0.8415 | 0.4825 | 0.4808 | 0.4755 | 0.4687 |
| CPL(−0.850, −0.198) | 0.8041 | 0.8218 | 0.4585 | 0.4575 | 0.4535 | 0.4481 |
| FW-E (integrator) | 0.8074 | 0.7975 | 0.4591 | 0.4601 | 0.4572 | 0.4526 |
| FW-E (CLASS fork, full Boltzmann) | 0.8254 | 0.8153 | — | — | — | — |
| FW-M (integrator) | 0.8192 | 0.8092 | 0.4746 | 0.4736 | 0.4691 | 0.4632 |
| FW-G (formulation sensitivity only) | 0.8597 | 0.8491 | ≈0.529 | ≈0.527 | ≈0.519 | ≈0.509 |

**The CLASS-fork full-Boltzmann FW-E values are σ₈ = 0.8254 and
S₈ = 0.8153** (at the fiducial Ω_m(0) = 0.29269), against the
growth-only integrator's FW-E values σ₈ = 0.8074 and S₈ = 0.7975.

**Anchoring explanation, as filed (Gate 1c):** the fork's σ₈(0) =
0.8254 at A_s = 2.1×10⁻⁹ is +2.23% above the growth-only integrator's
0.8074; the offset is the transfer-function shape change
(Γ = Ω_m(0)·h is 7% lower than ΛCDM's) plus δ_ψ, neither of which the
growth-only integrator carries. It does **not** propagate to Stage 5,
which samples σ₈,0 freely. The growth *shape* D(z)/D(0) agrees
fork-vs-integrator to 0.75–1.27% over z = 0.38–0.70; Stage 5's fσ₈
predictions therefore carry a **declared ~1% theory-shape systematic**,
small against the 7–9% RSD errors.

**Comparison data, as filed:**

- S₈ data (academy-02 filed values): DES Y6 3×2pt 0.789 ± 0.012;
  KiDS-Legacy 0.815 ± 0.019 (symmetrised); HSC Y3 recalibrated
  0.805 ± 0.018.
- RSD data (Algorithm v2 set): fσ₈ = 0.497 ± 0.045 (z = 0.38),
  0.458 ± 0.038 (0.51), 0.436 ± 0.034 (0.61), 0.473 ± 0.041 (0.70).

Read against those filed values: the fork FW-E S₈ = 0.8153 and the
integrator FW-E S₈ = 0.7975 bracket the filed S₈ data range, the FW-M
integrator S₈ = 0.8092 falls between them, and the FW-E and FW-M
integrator fσ₈ rows sit alongside the four filed RSD points above.
The data-preference question is settled by the Stage 5 evidence (§4).

The dataset Stage 5 carries (as filed): DESI DR2 BAO (6 bins ×
(D_M/r_d, D_H/r_d) with published correlations + BGS D_V/r_d);
Pantheon+ 9 published compressed bins (Nguyen 2026 representation)
with the offset dSN sampled, not profiled; the Algorithm-v2 RSD fσ₈
set (4 points); S₈ as the three Gaussians above.

---

## 3. What the run could not decide, and why

- **Stage 4 emulator: SCOPED OUT (by design, per the task brief).**
  Compute statement as filed: local compute is 1.5 shared CPUs. The
  run proceeded on the direct solver (the validated Python integrator
  for sampling + the patched CLASS for Boltzmann-grade checks), which
  the brief explicitly permits. What Stage 4 would need:
  CONNECT-class emulator training was costed in the deeper pass at
  ~125 CPU-hours (vs ~30,000 CPU-hours for direct CLASS+PolyChord over
  the full Planck likelihood) — a batch/external-compute job, not a
  local one.
- **The Planck leg is a Δχ²-at-a-point evaluation, not an evidence**
  (filed in full: `results/planck-leg.md`). Single point evaluations
  at each model's fiducial parameters via cobaya + plik_lite
  (nuisance-marginalised), lowl.TT and lowl.EE; only Δχ² vs the ΛCDM
  reference is meaningful (lowl.EE carries a ~396 constant offset
  common to all models):

  | model (fiducial point) | total χ² | Δχ² vs ΛCDM |
  |---|---|---|
  | ΛCDM (reference) | 1026.86 | — |
  | CPL (w₀=−0.850, wₐ=−0.198) | 1765.43 | **+738.57** |
  | FW-E (fiducial, fork) | 1088.79 | **+61.93** |

  Pipeline control: the same fluid machinery at w₀=−1, wₐ=0 recovers
  the ΛCDM reference to Δχ² = +1.24, so the offsets are properties of
  the fiducial points, not setup artefacts. Reading: at their fiducial
  parameters (fit to compressed expansion/growth data, early
  parameters held at ΛCDM values) neither CPL nor FW-E is
  Planck-competitive; the entire penalty sits in plik (the
  acoustic-scale/R exposure identified in Algorithm v2). FW-M gets no
  separate Planck number: its C_ℓ differs from E's only through
  horizon-scale matter-perturbation drag (ISW/low-ℓ), bounded and
  stated in `results/planck-leg.md`.
- **The full-Planck evidence is the named batch-compute remainder.**
  A Planck-competitive version of any of these models requires
  re-fitting the early parameters jointly with the full likelihood —
  the emulator route costed at ~125 CPU-hours. Until that job runs,
  every evidence statement in §4 is a statement about the carried
  compressed dataset, and is labelled as such wherever it is quoted.

---

## 4. Evidence — the registered gate, applied

Evidence by dynesty (nlive = 600, dlogz = 0.05) as primary + Laplace
at the MAP as second estimator, per P1–P8. Dataset: §2c. All values
from the on-disk JSONs in `results/`.

### Base mode (registered priors)

| model | lnZ (dynesty) | lnZ (Laplace) | χ² at MAP | MAP S₈ |
|---|---|---|---|---|
| ΛCDM | −38.343 ± 0.144 | −42.016 ⚠ | 48.13 | 0.7997 |
| CPL | −32.233 ± 0.166 | −33.504 | 25.56 | 0.8004 |
| FW-E | **−32.016 ± 0.167** | −33.217 | 24.87 | 0.7992 |
| FW-M | **−32.028 ± 0.167** | −33.125 | 24.68 | 0.7986 |

⚠ ΛCDM estimator disagreement 3.67 lnZ units — beyond the ~1–2
agreement expectation; the ΛCDM Laplace value is not reliable
(non-Gaussian/ridge-like posterior) and is flagged in
`results/model-lcdm.md`. For CPL / FW-E / FW-M the base-mode
disagreement is 1.27 / 1.20 / 1.10. Dynesty is primary throughout; the
Laplace ordering agrees with dynesty. (The coded Laplace estimator
carries no prior-volume term, so it does not move under the prior
scan; dynesty is the prior-scan quantity.)

### The registered Δln Z gate — VERDICT

Registered in advance (deeper pass §5 / v4): **Δln Z < 0 against the
framework ends its dark sector's distinctiveness claim.**

- FW-E − ΛCDM = **+6.33**; FW-M − ΛCDM = **+6.31**.
- FW-E − CPL = **+0.22**; FW-M − CPL = **+0.21** (combined sampling
  error ~±0.24 — a statistical tie).
- FW-E − FW-M (completion spread) = **0.01** — the transfer-frame
  ambiguity, carried as a declared systematic through the whole run,
  is evidentially negligible on this dataset.

**The kill condition did not occur.** On the carried dataset the
framework's dark sector is decisively evidence-preferred over ΛCDM
(Δln Z ≈ +6.3, both completions) and statistically indistinguishable
from DESI CPL. Two qualifications are part of the verdict, not
footnotes: (i) this is the compressed-set evidence — the full-Planck
evidence is outstanding (§3), and at their fiducial points both CPL
and FW-E are Planck-poor; (ii) the sampler's MAP (w₀, wₐ) ≈
(−0.78, −0.48) sits off the registered fiducial (−0.850, −0.198), so
the evidence is for the framework *family* around the registered
point; the exchange law's own parameters are priced separately by
freeex (below).

### Prior scan (narrow mode; (w₀, wₐ) priors shrunk)

| model | lnZ narrow (dynesty) | spread vs base |
|---|---|---|
| CPL | −30.341 ± 0.157 | +1.892 |
| FW-E | −30.263 ± 0.158 | +1.753 |
| FW-M | −30.315 ± 0.159 | +1.713 |

The spreads match the pure prior-volume prediction
ln[(2·5)/(0.9·2)] = +1.715 — an Occam/prior-volume effect, MAPs and
χ² unchanged. **Model ordering unchanged under the scan** (narrow:
FW-E − CPL = +0.08, FW-M − CPL = +0.03 — the tie persists).

### freeex (ε_ex, a_c floated — the Occam price of the exchange law)

| completion | lnZ freeex (dynesty) | freeex − base | χ² |
|---|---|---|---|
| FW-E | −31.957 ± 0.167 | **+0.06** | 23.675 ⚠ |
| FW-M | −32.418 ± 0.168 | **−0.39** | 24.184 |

Floating the law's two parameters costs between −0.39 and +0.06 lnZ
units: **no significant Occam price, and no evidence gain — the
exchange parameters are weakly identified by the carried dataset.**
⚠ FW-E freeex MAP caveat: the coded MAP search is unconstrained and
converged outside the prior box (ε_ex = 0.446, ω_m,early = 0.222);
its χ² is an unconstrained optimum and its Laplace value (−33.298) is
not a valid second estimator for that mode — flagged in
`results/model-fwE.md`. The dynesty evidences are unaffected (nested
sampling integrates strictly inside the box). The out-of-box optimum
is itself reported: the unconstrained likelihood prefers ε_ex ≈ 0.45,
not the registered 0.08. FW-M freeex is fully in-box (ε_ex = 0.161,
a_c = 0.346; Laplace −34.539, estimator gap 2.12 flagged, dynesty
primary). Run note: freeex survived seven VM restarts in total — five
uncheckpointed attempts lost, then a checkpointed run (dynesty
checkpoint every 60 s, per Calvin's Dec 17, 2026 instruction) that
resumed across two further restarts and landed Dec 17, 2026
~21:00 UTC.

---

## 5. Updated benchmark tag for the growth row — FINAL

Replaces **NO STATEMENT**:

> **SCORED — GROWTH SECTOR (compressed dataset): the printed exchange
> law, with its forced closure (δ𝒬 = 𝒬δ_A) and the transfer frame
> carried as a declared two-completion systematic (E and M, both
> implemented and scored; completion spread Δln Z = 0.01), gives
> fiducial growth σ₈ = 0.8074 (E, integrator) / 0.8254 (E, CLASS fork,
> full Boltzmann) / 0.8192 (M, integrator) and S₈ = 0.7975 / 0.8153 /
> 0.8092, fσ₈(z) tabulated against the filed RSD set, with a declared
> ~1% theory-shape systematic. Bayesian evidence on DESI DR2 BAO +
> Pantheon+ compressed + RSD fσ₈ + S₈ (DES Y6 / KiDS-Legacy / HSC Y3):
> lnZ = −32.02 (E) / −32.03 (M) vs ΛCDM −38.34 and CPL −32.23 —
> Δln Z = +6.3 vs ΛCDM, +0.2 vs CPL (tie); the registered Δln Z < 0
> kill condition did not occur. Floating the exchange law costs
> −0.39…+0.06 lnZ (weakly identified). NOT a full-Planck statement:
> at the fiducial point FW-E is Planck-poor by Δχ² = +61.9 (point
> evaluation); the full-Planck evidence is the named batch-compute
> remainder.**

This tag covers the growth row only and carries no unification claim
(§1).

---

## 6. Open item on the framework's side: the fiducial pathology

As filed in both source documents, a genuine finding, recorded here as
an owed repair on the framework's side, not a numerical inconvenience
on this run's side:

With w₀ + wₐ = −1.048 < −1, the sourced ψ equation integrated backward
drives ρ_ψ negative below a ≈ 0.0104. The printed exchange law and the
v11.6 CPL ψ trajectory are therefore mutually inconsistent as a global
background: ψ's extrapolated past density is too small to have supplied
the energy A later loses to it.

Dynamical impact as filed: nil (ψ fraction ≲ 10⁻⁶ where negative;
H(a) affected < 10⁻⁵); handled transparently (the background solver
carries the signed density; the CLASS table is cut at a = 0.03 where
ρ_ψ > 0).

Repair owed: global consistency requires w₀ + wₐ ≥ −1 or an exchange
law switching off earlier than u ∝ a³.

---

*End of memo. The D2 growth run is complete: all stages filed in
`results-by-stage.md`, per-model cards in `results/`, derivation in
`deltaQ-derivation.md`, implementation in `code/` and `class-fork/`.
The remaining named remainder is the full-Planck evidence
(batch/external compute, ~125 CPU-hours by the emulator route).*
