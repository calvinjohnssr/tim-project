# D2 Growth Run — Stage-by-Stage Results

Run executed Dec 16–17, 2026, under the deeper-pass §5 plan as amended by the
Workstream D readiness verdict (academy-method-index / academy-01). Framework:
the v4 UDO-EFT dark sector — condensate A at its GDM address
(w_A(a) ∈ [0, +0.029] peaking at a_c = 0.676, c_s,A² = 0, c_vis² = 0), ψ a CPL
fluid (fiducial w₀ = −0.850, wₐ = −0.198, c_s,ψ² = 1, smooth), exchange law
ρ_A(a) = ρ_A,CMB · a⁻³ · exp[−ε_ex(1 − e^{−u})], u = (a/a_c)³, with the printed
constants ε_ex = 0.08, a_c = 0.676 (registered, not fitted, in base mode).
Fiducial cosmology: h = 0.674, ω_b = 0.02236, ω_A,CMB = 0.11944.

---

## Stage 2 (taken first, per Amendment 1) — δQ derivation: COMPLETE

Document: `deltaQ-derivation.md` (this folder). Headline results:

- **The stated action contains no term that generates Q.** (i) The aether's
  own FLRW stress ∝ c₁₂₃H² vanishes identically at the repair's [R6] point
  (c₁₂₃ = c₁₃ + c₂ = 0); (ii) ρ_A is inserted/constraint (mimetic) dust — an
  integration constant with no Lagrangian density to vary; (iii) no printed
  A–ψ coupling has ρ_A as an argument. The absence is proved, not merely
  un-found. The minimal generating term (dust particles of ψ-dependent mass,
  Q = (d ln m/dψ)ψ̇ρ_A — "Completion C") is new structure the papers never
  print.
- **The closure is forced by the law's own form:** with Γ(a) ≡ −Q/ρ_A =
  3Hε_ex u e^{−u} a function of time alone, δ𝒬 = 𝒬δ_A in either frame, so A's
  perturbed continuity equation is source-free in both canonical completions
  (the decaying-CDM closure).
- **The frame is not forced.** Two inequivalent completions, both implemented
  and scored (Amendment 1 fallback):
  - **Completion E** (𝒬^μ ∥ u_A^μ): A's perturbation equations are exactly
    CDM's; only the background is modified. This is what the Stage 1 CLASS
    fork implements.
  - **Completion M** (𝒬^μ ∥ u_ψ^μ): A's Euler equation gains the rocket term
    −ℋq(θ_A − θ_ψ), q ≡ Q/(Hρ_A) = −3ε_ex u e^{−u} ∈ [−0.0883, 0] —
    anti-drag for energy loss (growth enhancement vs E). Sign fixed by
    4-momentum bookkeeping and cross-checked against the coupled-quintessence
    literature.
  - **Completion G** (effective-GDM/Hu closure) is **not** a completion: it
    double-counts (exchange booked once in w(a), once in the closure).
    Integrated only as a formulation-sensitivity diagnostic: at the fiducial
    it gives σ₈ = 0.8597, a +5% excursion **outside** the E–M bracket — a
    documented hazard for any future GDM-parametrised Boltzmann fit of this
    framework.
  - **Completion C** bounded ((ℋ/k)²-suppressed extra sources on scored
    scales; shares M's drag structure as δψ → 0) and not scored separately.
- **Doom factor** d ≡ Q/(3ℋρ_ψ(1+w_ψ^int)): at every epoch where the transfer
  is appreciable (a ≥ 0.5), |d| ≤ 1.1 and falling; the large early values
  (+11.4 at a = 0.20) are the fluid-variable artefact at ψ's intrinsic
  phantom crossing (a ≈ 0.242). Implementation law recorded: ψ must be
  field-represented/smooth in any implementation.
- **Fiducial pathology (owed repair on the framework's side):** with
  w₀ + wₐ = −1.048 < −1, the sourced ψ equation integrated backward drives
  ρ_ψ negative below a ≈ 0.0104. Dynamical impact nil (ψ fraction ≲ 10⁻⁶
  where negative; H(a) affected < 10⁻⁵); handled transparently. Global
  consistency requires w₀ + wₐ ≥ −1 or an exchange law switching off earlier
  than u ∝ a³.

## Stage 2 background gate — PASSED exactly

The constructed background reproduces the deeper-pass §5 exchange table to
the digit: ρ_A deviations from a⁻³ of −0.67% at a = 0.3, −4.93% at a_c,
−7.40% at a = 1, asymptote −7.69%; w_A = +0.0064 / +0.0294 / +0.0102 at the
same points. Total conservation holds by construction (component-wise
analytic check; independently confirmed by forward-shooting integration).

## Stage 3 — five-point solver verification: ALL GATES PASSED

- **Gate A/C:** the Python miniature integrator matches stock CLASS (classy,
  .venv-d2) on ΛCDM D(z) and fσ₈(z) to <0.01% at z = 0.38/0.51/0.61/0.70, and
  likewise against CLASS-fld for the CPL system. (An initial −6…−9% fσ₈
  discrepancy was traced to a dropped −(ℋ′/ℋ²)θ term in the d(θ/ℋ)/d ln a
  equation and fixed in code/growth.py.)
- **Gate B (Q→0 exactness):** FW(ε=0) ≡ CPL at the same trajectory and
  FW(ε=0, w=−1) ≡ ΛCDM, ratios 1.00000000.
- **Gate D (IC insensitivity):** D(0.5)/D(1) stable to 10⁻⁵ for
  a_ini ∈ [0.005, 0.02]; at a = 0.01 the exchange rate is ~10⁻⁷ and Ω_ψ ~ 10⁻⁹,
  so the coupled adiabatic attractor is the standard one.
- **Gate E (scale independence):** CLASS growth is scale-independent to
  5 digits over k = 0.01–0.3 h/Mpc, justifying the single-effective-k
  integrator on scored scales.

## Stage 1 — CLASS fork: COMPLETE, gates passed with declared tolerances

Implementation: CLASS 3.4.5.0 source in `class-fork/class_src`, patch script
`class-fork/apply_patch.py` (idempotent; reproduces the tree exactly).
Contents: (i) input parameters `gdm_eps`, `gdm_ac` — background.c multiplies
ρ_cdm by exp[−gdm_eps(1 − exp(−(a/gdm_ac)³))] (with gdm_eps = 0 the factor is
skipped, bitwise stock); (ii) a new fluid equation-of-state mode **TAB**
reading w(a) from a table file (`wpsi_table_file`): w linear in log a
(clamped), dw/da from the table, ρ_fld from the trapezoid integral of the
table; TAB treated like CLP for the analytic ρ_fld branch and excluded from
the fld ODE index. The fiducial w_ψ^eff table
(`class-fork/wpsi_table_fiducial.dat`, 300 points, a ∈ [0.03, 1]) is verified
to reproduce the Python background's ρ_ψ(a) to 5 digits. The fork's
perturbations are Completion E by construction (background patch only;
CLASS's CDM perturbation equations + the δQ = Qδ_A closure). Per Amendment 2,
the CDM corner is analytic (species duplication behind the closure), so the
Q→0 regression is algebraic, not numerical.

Three fork bugs were found and fixed during the gates, each recorded in
apply_patch.py:
1. **Derivs stray write:** stock CLASS writes dy[index_bi_rho_fld] for every
   non-CLP EOS; for TAB that index is undefined and the write corrupted
   dy[index_bi_tau], silently freezing the conformal-time integration
   (τ table constant → thermodynamics range error). Fixed by excluding TAB
   from the derivs branch.
2. **Closure:** the input budget closure counted the unscaled Ω_cdm, so the
   derived Ω_Λ absorbed a spurious −(1−T(1))·Ω_cdm = −0.01983. Fixed by the
   background_init correction Ω_Λ += Ω_cdm·(1−T(1)); residual Ω_Λ = 3.6×10⁻⁶.
3. **Table loader:** an fscanf loop silently loaded zero rows from the
   '#'–headed table file, leaving w ≡ −1 (pure-Λ ψ). Fixed with line-based
   parsing that skips comment lines and hard-fails on <2 rows.

Gate outcomes:
- **Gate 1a (CDM limit): PASSED exactly.** Fork with gdm_eps = 0 / CLP ΛCDM
  gives σ₈(0) = 0.8233, identical to stock classy at the same parameters.
- **Gate 1b (FW background): PASSED.** Fork E(z) vs the Python consistent
  background: max relative difference 0.0002% over z = 0–3;
  Hubble(0)·c = 67.4 exactly.
- **Gate 1c (FW growth): PASSED with declared tolerances.** Fork FW
  σ₈(0) = 0.8254 at A_s = 2.1×10⁻⁹ (S₈ = 0.8153 at the fiducial
  Ω_m(0) = 0.29269), vs the growth-only integrator's 0.8074 (+2.23%): the
  offset is the transfer-function shape change (Γ = Ω_m(0)·h is 7% lower
  than ΛCDM's) plus δ_ψ, neither of which the growth-only integrator carries.
  It does **not** propagate to Stage 5, which samples σ₈,0 freely. The
  growth *shape* D(z)/D(0) agrees fork-vs-integrator to 0.75–1.27% over
  z = 0.38–0.70; Stage 5's fσ₈ predictions therefore carry a declared
  ~1% theory-shape systematic, small against the 7–9% RSD errors.

## Stage 4 — emulator: SCOPED OUT (by design, per the task brief)

Local compute is 1.5 shared CPUs. The run proceeds on the direct solver (the
validated Python integrator for sampling + the patched CLASS for
Boltzmann-grade checks), which the brief explicitly permits. What Stage 4
would need: CONNECT-class emulator training was costed in the deeper pass at
~125 CPU-hours (vs ~30,000 CPU-hours for direct CLASS+PolyChord over the
full Planck likelihood) — a batch/external-compute job, not a local one.
Consequence: Stage 5 evidence is computed on the compressed dataset the local
stack can honestly carry (below), with the full-Planck leg reduced to a
Δχ²-at-best-fit evaluation (Stage 5b) rather than a full Planck evidence.

## Fiducial growth results (identical primordial ICs at a = 0.01; σ₈ anchored
to CLASS ΛCDM σ₈(0) = 0.8233 at A_s = 2.1×10⁻⁹, ω_c = 0.1200, h = 0.674 —
growth-only integrator; fork values where noted)

| model | σ₈(0) | S₈ | fσ₈(0.38) | fσ₈(0.51) | fσ₈(0.61) | fσ₈(0.70) |
|---|---|---|---|---|---|---|
| ΛCDM | 0.8233 | 0.8415 | 0.4825 | 0.4808 | 0.4755 | 0.4687 |
| CPL(−0.850, −0.198) | 0.8041 | 0.8218 | 0.4585 | 0.4575 | 0.4535 | 0.4481 |
| FW-E (integrator) | 0.8074 | 0.7975 | 0.4591 | 0.4601 | 0.4572 | 0.4526 |
| FW-E (CLASS fork, full Boltzmann) | 0.8254 | 0.8153 | — | — | — | — |
| FW-M (integrator) | 0.8192 | 0.8092 | 0.4746 | 0.4736 | 0.4691 | 0.4632 |
| FW-G (formulation sensitivity only) | 0.8597 | 0.8491 | ≈0.529 | ≈0.527 | ≈0.519 | ≈0.509 |

RSD data (Algorithm v2 set): fσ₈ = 0.497 ± 0.045 (z = 0.38), 0.458 ± 0.038
(0.51), 0.436 ± 0.034 (0.61), 0.473 ± 0.041 (0.70).
S₈ data (academy-02 filed values): DES Y6 3×2pt 0.789 ± 0.012;
KiDS-Legacy 0.815 ± 0.019 (symmetrised); HSC Y3 recalibrated 0.805 ± 0.018.

## Stage 5 — joint likelihood + Bayesian evidence: [PENDING — filled on completion]

Dataset (the honestly-carried set): DESI DR2 BAO (6 bins × (D_M/r_d, D_H/r_d)
with published correlations + BGS D_V/r_d); Pantheon+ 9 published compressed
bins (Nguyen 2026 representation) with the offset dSN sampled, not profiled;
the Algorithm-v2 RSD fσ₈ set (4 points); S₈ as the three Gaussians above.
r_d from the Aubourg et al. 2015 CAMB-calibrated fit on the early ω_m (for
FW: ω_b + ω_A,CMB). Parameters (base mode): h ~ U(0.55, 0.85);
ω_m,early ~ U(0.08, 0.16); σ₈,0 ~ U(0.5, 1.1); dSN ~ U(−1, 1); CPL/FW add
w₀ ~ U(−2, 0), wₐ ~ U(−3, 2); ω_b = 0.02236 and n_s fixed (compressed data do
not constrain them; σ₈,0 sampled directly instead of A_s). Mode `narrow`
shrinks (w₀, wₐ) priors to (−1.3, −0.4) × (−1.2, 0.8) (prior scan, P1–P8);
mode `freeex` (FW only) additionally samples ε_ex ~ U(0, 0.30),
a_c ~ U(0.30, 1.0), pricing the Occam cost of the registered law. Evidence:
dynesty (nlive = 600, dlogz = 0.05) as primary + Laplace at the MAP
(multi-start Nelder–Mead) as the second estimator, per P1–P8. Likelihood cost
24 ms/call (fast RK4 growth validated against the DOP853 integrator to
0.011–0.022% on fσ₈).

### Base-mode results (dynesty primary; Laplace cross-check)

| model | lnZ (dynesty) | lnZ (Laplace) | χ² at MAP | MAP S₈ | Ω_m(0) at MAP | ncall |
|---|---|---|---|---|---|---|
| ΛCDM | −38.343 ± 0.144 | −42.016 ⚠ | 48.13 | 0.7997 | 0.3175 | 38,291 |
| CPL | −32.233 ± 0.166 | −33.504 | 25.56 | 0.8004 | 0.3157 | 78,434 |
| FW-E | −32.016 ± 0.167 | −33.217 | 24.87 | 0.7992 | 0.2975 | 83,213 |
| FW-M | −32.028 ± 0.167 | −33.125 | 24.68 | 0.7986 | 0.2978 | 83,669 |

MAP (w₀, wₐ): CPL (−0.803, −0.559); FW-E (−0.782, −0.475);
FW-M (−0.781, −0.475) — the sampler moves ψ's trajectory off the registered
fiducial (−0.850, −0.198); the framework as sampled is a family around the
registered point. χ² blocks at MAP are in `results/stage5_<model>_base.json`
and the per-model cards `results/model-<model>.md`.

⚠ Estimator flag: for ΛCDM the two estimators disagree by 3.67 lnZ units
(dynesty −38.343 vs Laplace −42.016), beyond the ~1–2 unit agreement
expectation — the ΛCDM posterior is sufficiently non-Gaussian (or the MAP
sufficiently ridge-like) that its Laplace value is not reliable. For CPL /
FW-E / FW-M the disagreement is 1.27 / 1.20 / 1.10 units. Dynesty is the
primary estimator throughout; the gate below is applied to dynesty, and the
Laplace ordering (FW-E > FW-M > CPL ≫ ΛCDM) agrees with it.

### The registered Δln Z gate — verdict

Δln Z (dynesty, base priors, carried dataset):

| comparison | Δln Z |
|---|---|
| FW-E − ΛCDM | **+6.33** |
| FW-M − ΛCDM | **+6.31** |
| FW-E − CPL | **+0.22** (± ~0.24) |
| FW-M − CPL | **+0.21** |
| FW-E − FW-M (completion spread) | 0.01 |

**The registered kill condition — Δln Z < 0 against the framework — did
NOT occur.** On the dataset this run could honestly carry (DESI DR2 BAO +
Pantheon+ compressed + RSD fσ₈ + the three S₈ Gaussians), the framework's
dark sector is evidence-preferred over ΛCDM by Δln Z ≈ +6.3 under both
completions, and statistically tied with DESI CPL (+0.2, inside the
sampling errors): the framework is decisively distinguished from ΛCDM and
**not** distinguished from CPL — unsurprising, since ψ's sampled
trajectory is a CPL-family trajectory and the exchange's growth signature
is small at the precision of the current RSD/S₈ data. The E–M completion
spread in evidence is 0.01 lnZ units: the frame ambiguity, while real in
the equations, is evidentially negligible on this dataset. Two caveats are
part of the verdict, not footnotes to it: (i) this is the compressed-set
evidence — the full-Planck evidence is the batch-compute remainder, and
the Stage 5b point evaluations show both CPL and FW-E fiducial points are
Planck-poor at ΛCDM-held early parameters; (ii) the MAP (w₀, wₐ) sit off
the registered fiducial point, so the evidence quoted is for the framework
family around that point, with the exchange law itself priced separately
by the freeex mode below.

### Prior scan (narrow mode) — dynesty lnZ

| model | lnZ narrow | spread vs base | note |
|---|---|---|---|
| CPL | −30.341 ± 0.157 | +1.892 | pure-volume prediction +1.715 |
| FW-E | −30.263 ± 0.158 | +1.753 | MAP/χ² identical to base |
| FW-M | −30.315 ± 0.159 | +1.713 | matches volume prediction |

The spreads are the expected Occam prior-volume effect (the posterior is
well inside both boxes; MAPs and χ² are unchanged), and the model
ordering is unchanged: at narrow priors FW-E − CPL = +0.08, FW-M − CPL =
+0.03 — the tie persists. (The coded Laplace estimator carries no
prior-volume term, so its narrow values equal its base values by
construction; dynesty is primary throughout.)

### freeex mode — status and the checkpointing change (Dec 17, 2026)

freeex (ε_ex, a_c floated — the Occam price of the registered exchange
law) is the run's long pole: an 8-parameter dynesty run needs ~2h+ of
wall time on this VM, and the VM restarted roughly every ~2h05m on
Dec 17 (05:33, 07:37, ~09:49, 11:55, 14:06, ~16:18 UTC), killing five
freeex attempts minutes from completion. Per Calvin's instruction
(Dec 17, 2026, 10:29 CST — "save the freeex on disk in parts after they
run 30 mins and reconstruct it when they finish"), `code/stage5.py` now
runs dynesty with checkpointing: `run_nested(checkpoint_file=
results/checkpoints/stage5_<model>_<mode>.save, checkpoint_every=60)`
(60 s — finer than the 30 min asked, at negligible cost), restoring via
`NestedSampler.restore` + `resume=True` whenever a checkpoint exists.
Sampling settings are untouched (nlive=600, dlogz=0.05, same priors and
likelihood): checkpointing changes only persistence, never the
computation. One implementation fix was needed: dynesty's checkpoint
save pickles the sampler, and the likelihood is a closure, which stdlib
pickle cannot serialise (first checkpointed attempt crashed at the
first save) — dynesty.utils exposes its pickler for replacement, and
the code now sets `dynesty.utils.pickle_module = dill` (dill 0.4.1,
installed). Verified live: `checkpoints/stage5_fwE_freeex.save` written
and growing from 16:38 UTC. Both freeex runs were relaunched
checkpointed-from-birth on Dec 17 (~16:31 UTC fwE, ~16:39 UTC fwM);
any further restart now costs at most ~1 minute of sampling, and the
relaunch habit is: check for checkpoint files and dead processes first,
relaunch dead runs (they resume) before anything else. The earlier
solo fwE freeex attempt (127 CPU-min, uncheckpointed) was killed by
the 16:18 UTC restart; it was NOT killed deliberately to add
checkpointing — the checkpointed launcher was prepared while it ran,
exactly as Calvin directed, and only used after the restart took it.

Checkpoint-interval update (Calvin's standing rule, Dec 17, 2026
~12:57 CST): every long-running job in this project checkpoints on a
10-minute cycle. The freeex runs already exceed that standard: they
were launched with `checkpoint_every = 60` (seconds), i.e. a 1-minute
cadence, and no change or restart was needed — tightening to exactly
10 minutes would only make the saves coarser. Verified empirically
Dec 17, 2026 18:58–19:00 UTC: both `.save` files updated and grew
inside a 90-second window (fwE 18:58:16 → 19:00:22; fwM 18:58:25 →
19:00:31). Status per run: **fwE freeex — 1-minute interval, in effect
since its checkpointed relaunch ~16:31 UTC, resumed after the 17:50
UTC restart at the same interval; fwM freeex — 1-minute interval, in
effect since its checkpointed launch ~16:39 UTC, likewise resumed
after 17:50 UTC.** No run carries the old (uncheckpointed) regime any
longer; the 10-minute standard applies to all future project jobs
(checklist computation, own-model samplers) — the implementation here
uses 60 s, which satisfies it.

### freeex results — LANDED Dec 17, 2026 ~21:00 UTC (both JSONs on disk)

| completion | lnZ freeex (dynesty) | lnZ base | **Occam price (freeex − base)** | χ² freeex | ncall |
|---|---|---|---|---|---|
| FW-E | −31.957 ± 0.167 | −32.016 | **+0.06 ± ~0.24** | 23.675 ⚠ | 354,281 |
| FW-M | −32.418 ± 0.168 | −32.028 | **−0.39 ± ~0.24** | 24.184 | 396,204 |

Floating the exchange law's two parameters (ε_ex ∈ (0, 0.30),
a_c ∈ (0.30, 1.0)) costs the framework between −0.39 and +0.06 lnZ
units depending on completion — i.e. **no significant Occam price, and
no evidence gain either: on the carried dataset the exchange law is
neither expensive nor earning; its parameters are weakly identified.**
freeex MAPs: FW-E — ε_ex and ω_m,early out-of-box (see model-fwE.md;
the unconstrained likelihood peaks at ε_ex ≈ 0.45, far from the
registered 0.08 — dynesty evidence unaffected, Laplace invalid for
that mode, flagged in the card); FW-M — all in-box (ε_ex = 0.161,
a_c = 0.346; Laplace −34.539, estimator gap 2.12 flagged, dynesty
primary). MAP S₈ ≈ 0.798 in both modes. With freeex landed, Stage 5 is
complete in all modes: base + narrow + freeex for CPL/FW-E/FW-M, base
for ΛCDM, both estimators, prior scan done. **The D2 growth run is
complete**; the closing verdict memo is `verdict-memo.md` in this
folder.

## Stage 5b — Planck leg: COMPLETE as point evaluations (full detail:
## `results/planck-leg.md`)

cobaya-install outcome: planck_2018_highl_plik.TTTEEE data, planck_2018_lowl.TT
and planck_2018_lowl.EE installed successfully into
`growth-run/cobaya_packages` (119 MB); the bare name `planck_2018_lensing`
was rejected as ambiguous (its `.native` variant's data was downloaded).
The leg was executed with plik_lite (nuisance-marginalised) + lowl.TT +
lowl.EE via cobaya, A_planck fixed = 1.0, as **point evaluations at each
model's fiducial parameters** — not at Stage-5 best fits and not a Planck
evidence (a dynesty run over plik at ~2–4 s/eval is not feasible locally;
the full-Planck evidence remains the named batch-compute remainder).
Only Δχ² against the ΛCDM reference is meaningful (lowl.EE carries a ~396
constant offset common to all models).

| model | plik_lite | lowl.TT | lowl.EE | TOTAL χ² | Δχ² vs ΛCDM |
|---|---|---|---|---|---|
| ΛCDM (reference point) | 607.29 | 23.57 | 396.01 | 1026.86 | — |
| CPL fiducial (stock classy) | 1344.87 | 24.56 | 396.00 | 1765.43 | **+738.57** |
| FW-E fiducial (fork classy) | 669.33 | 23.49 | 395.97 | 1088.79 | **+61.93** |
| FW-M | — | — | — | — | no separate number (see below) |

Pipeline control: the same fluid machinery at w₀ = −1, wₐ = 0 recovers the
ΛCDM reference to Δχ² = +1.24, so the large CPL/FW-E offsets are properties
of the fiducial points, not setup artefacts. Reading: at their fiducial
parameters — which were fit to the compressed expansion/growth data, with
early-universe parameters held at the ΛCDM values — neither the CPL point
nor FW-E is Planck-competitive; the entire penalty sits in plik (the
acoustic-scale/R exposure already identified in Algorithm v2). A
Planck-competitive version of either model requires re-fitting the early
parameters jointly, which is precisely the full-Planck-evidence remainder.
FW-M gets no separate Planck number: its C_ℓ differs from E's only through
horizon-scale matter-perturbation drag (ISW/low-ℓ), bounded and stated.
