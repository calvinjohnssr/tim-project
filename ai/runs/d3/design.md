# D3 — Full-Planck Evidence Run: Design

**Order:** Calvin, Dec 17, 2026, 17:21 CST ("Start D3"), after queue items 1–3
(D2 growth run, checklist check, MF-1) completed and were delivered to Tim.
**What D3 is:** the named remainder of the D2 verdict memo (§3) and MF-1 §10 —
full Planck-likelihood Bayesian evidence for five models (ΛCDM, CPL, FW-E,
FW-M, MF-1), replacing D2's compressed-dataset evidence and its fiducial-point
Planck evaluations (FW-E Δχ² = +61.93, MF-1 Δχ² ≈ −20, both point evaluations,
not evidences) with genuine joint-refit evidences: early parameters refit
jointly against the full Planck likelihood, no fiducial-point shortcuts.
**Working folder:** `~/workspace/tim-project/d3/` (this folder).
**Standards:** PROJECT-RULES.md in full; evidence protocols P1–P8
(reference/academy/academy-04-statistical-method.md §7), including P8's
blinding-equivalent discipline (freeze definitions/priors/datasets in a dated
ledger entry; known-answer tests on ΛCDM and CPL first; amendments logged).

---

## 1. Machine reality (measured Dec 17, 2026)

- VM: ~1.5 shared CPUs effective (runtime allocation; `nproc` shows 4 throttled
  vCPUs), ~6–7 GB RAM. Load average ~2.3 at idle-ish from other project work.
- VM restarts occur on a ~2 h cadence historically (growth run lost five
  uncheckpointed sampler attempts; MF-1's base run survived by checkpoint
  resume). **Every long computation in D3 checkpoints to disk on a ≤10-minute
  cycle and resumes; training points are saved one-by-one as computed.**
- Software: `~/workspace/tim-project/.venv-d2` — classy (CLASS), cobaya 3.6.2,
  dynesty, numpy 2.5.5, scipy 1.18.1. **No torch / tensorflow / jax /
  scikit-learn / CONNECT installed** — the emulator framework is a Stage A/B
  install decision (pilot uses scikit-learn if installable; see §5).
- Planck data installed locally at
  `growth-run/cobaya_packages` (plc_3.0 baseline: plik, lowl, supp covmats;
  `clipy`, the pure-python plik reimplementation, is present).

## 2. The likelihood stack (target, frozen at Stage C under P8)

Full Planck 2018 via cobaya, theory C_ℓ from the emulator (§4):

| Component | cobaya name | Status |
|---|---|---|
| High-ℓ TT/TE/EE | `planck_2018_highl_plik.TTTEEE` (full plik) | data installed; per-call cost via clipy **to be measured in the pilot** |
| Low-ℓ TT | `planck_2018_lowl.TT` | used by D2 planck leg |
| Low-ℓ EE | `planck_2018_lowl.EE` | used by D2 planck leg |
| Lensing | `planck_2018_lensing.clik` | only if the installed packages support it locally; otherwise the lensing component is excluded **and the exclusion is stated in every D3 product** — never silently |

**The plik question, stated openly.** Full plik samples ~21 foreground/nuisance
parameters; `plik_lite` marginalises them analytically. D2's planck leg used
plik_lite and labelled it "not full plik". D3's brief names plik. The pilot
(§5) measures the per-call cost of both full plik (via clipy) and plik_lite at
fixed theory. The Stage C stack is chosen from those measured numbers under
this rule: **if full plik's per-call cost makes the dynesty call count
(§6) infeasible on this machine, that is a Stage A finding reported to the
parent — the likelihood is not silently downgraded.** Any use of plik_lite in
a D3 product is labelled "nuisance-marginalised plik (plik_lite)" wherever
the number appears.

Nuisance handling (if full plik): A_planck and the plik foreground parameters
are sampled by dynesty with the Planck team's Gaussian/flat priors as shipped
in cobaya's `.yaml` defaults; they are NOT emulated (they enter the likelihood,
not the theory). If plik_lite: A_planck sampled, foregrounds marginalised by
construction of the likelihood.

## 3. Theory routes per model

All routes produce lensed C_ℓ (TT, TE, EE to ℓ = 2500) and C_ℓ^φφ, at
plik-grade CLASS precision settings (the planck-leg recipe: `output
'tCl,lCl'`, `lensing 'yes'`, `non linear 'halofit'`).

| Model | Theory code | Route status |
|---|---|---|
| ΛCDM | stock classy (venv-d2) | proven (D2 planck leg) |
| CPL | stock classy, CLASS fluid (`w0_fld`, `wa_fld`, `cs2_fld = 1`, `Omega_Lambda = 0`, budget closed by the fluid) | proven (D2 planck leg, incl. ΛCDM-recovery control Δχ² = +1.24) |
| FW-E | growth-run CLASS fork (`growth-run/class-fork/.venv-f`): background ρ_cdm × exp[−ε_ex(1−e^{−(a/a_c)³})] + TAB w(a) fluid for ψ | fork proven at the fiducial point. **Refit caveat:** the TAB w_ψ(a) table is trajectory-dependent — it must be regenerated per sampled point from the background solution (growth-run `code/backgrounds.py`) before the fork call. Per-point table generation is part of the FW-E training-point cost and is timed in Stage B. |
| FW-M | **No Boltzmann route exists yet.** The fork carries A as modified CDM density with CDM perturbations — that IS Completion E by construction. Completion M changes A's Euler equation (rocket term −ℋq(θ_A − θ_ψ), q ∈ [−0.0883, 0]). M therefore needs a perturbation-level fork extension (A as its own species with a modified θ equation). Stage B engineering item with gates: (i) ε_ex → 0 recovers fork-E/ΛCDM spectra; (ii) growth output agrees with the D2 integrator's FW-M D(z)/fσ₈ at the fiducial point inside the D2-declared ~1% shape systematic. **If the extension fails its gates, FW-M receives NO D3 evidence number and the memo says so with the reason. No approximation is substituted silently.** | largest engineering risk in D3 |
| MF-1 | fork TAB mode, single-fluid route: the total dark sector as one fluid with w(a) table generated per point from (n, ρ_*, ρ_d,0) — ρ(a) = ρ_* + ρ_d,0·a^{−3n/(n−1/2)} — `cs2_fld = 1/(2n−1)` (constant, = c_a² exactly for MF-1), c_vis = 0 | genuine route (MF-1's perturbation system is exactly one-fluid GDM with those (w(a), c_s², c_a²)). Cross-check at the fiducial point against MF-1's published split-representation Planck leg (χ² = 1006.5 at log₁₀n = 6): agreement inside a stated tolerance is a Stage B gate. |

Sampled cosmological parameters (shared, identical priors across models per
P1): ω_b, ω_cdm (or the model's early-density analogue), H0, ln(10¹⁰A_s), n_s,
τ_reio — the D2 Stage-5 parameterisation carried to the CMB sector; exact
prior table frozen in the predictions ledger before Stage C (P8).
Model-specific sampled parameters: CPL (w₀, wₐ); FW-E/FW-M (w₀, wₐ, ε_ex, a_c
— the D2 freeex set); MF-1 (log₁₀n, with ρ_* fixed by flatness as in MF-1's
own construction).

## 4. Emulator design

CONNECT-class in architecture, local in implementation:

- **Outputs:** D_ℓ = ℓ(ℓ+1)C_ℓ/2π for TT/TE/EE (ℓ = 2–2500) and φφ,
  PCA-compressed (components retained to a stated variance/accuracy floor).
- **Network:** feed-forward NN on standardised parameters → PCA coefficients.
  Framework decided by the pilot (scikit-learn MLP is the pilot vehicle;
  Stage B may move to a JAX/torch implementation if the pilot shows sklearn
  accuracy or speed is the binding constraint — an install decision, logged).
- **Training design:** Latin-hypercube over the frozen prior volume, generated
  in tranches (e.g. 2,000-point tranches, each point saved to disk on
  completion, resumable), with accuracy re-validated after each tranche and
  training stopped when the validation gate (§5, Stage B gate) passes —
  accuracy-driven N, not a fixed N guessed in advance.
- **One emulator per model** (theory differs per model; a shared
  model-indicator emulator is rejected at design time: the five theories have
  different parameter dimensions and different failure modes, and per-model
  validation gates must be attributable).

## 5. Stage A pilot (this stage — ΛCDM only)

Purpose: replace the deeper pass's ~125 CPU-hour *estimate* with *measured*
numbers on this machine, and test emulator accuracy scaling.

1. LHS sample: 256 training + 64 held-out test points, 6-parameter ΛCDM box
   (ω_b ∈ [0.019, 0.026], ω_cdm ∈ [0.09, 0.16], H0 ∈ [55, 85],
   ln10¹⁰A_s ∈ [2.9, 3.2], n_s ∈ [0.90, 1.03], τ ∈ [0.02, 0.10] — wider than
   the Planck posterior, approximating the prior volume Stage C must cover).
2. Every point: full classy evaluation at the §3 precision settings; wall time
   recorded per point; C_ℓ saved to disk per point (resumable — existing
   points are skipped).
3. Emulators trained on the first 128 and on all 256 training points;
   accuracy on the 64 test points measured as (a) ΔlogL under plik_lite +
   lowl.TT + lowl.EE (cobaya, emulator C_ℓ vs true C_ℓ, same likelihood —
   the operative evidence-grade metric) and (b) RMS/max |ΔD_ℓ|/σ_ℓ shape
   diagnostics.
4. Likelihood per-call costs measured at fixed theory: full plik (clipy)
   and plik_lite, mean of repeated calls.
5. **Costing output:** measured s/CLASS-point; accuracy-vs-N slope from the
   two emulator sizes; extrapolated N per model for the evidence-grade
   target (|ΔlogL| ≲ 0.1 RMS across the prior volume, the level at which
   emulator-induced Δln Z bias is ≲0.1–0.2); projected totals per model and
   for five models, in CPU-hours and in wall-clock days at 1.5 effective
   CPUs; dynesty Stage C cost from measured likelihood per-call costs.
   **GO / NO-GO on the full route, stated plainly.** If NO-GO: the pilot
   report files the measured costing plus the feasible alternatives
   (reduced-ℓ variants, plik_lite stack, external/batch compute) as
   *labelled alternatives for the parent's decision* — none is adopted
   silently.

## 6. Stage C sampling (for the record; frozen under P8 before it runs)

dynesty, nlive = 600, dlogz = 0.05 (the growth run's proven settings),
checkpoint_every = 60 s with dill serialisation (the growth run's proven
fix), restore-on-restart. Two estimators per P1 (dynesty primary + Laplace
at MAP, with the growth run's caveat that Laplace is invalid where the MAP
sits in a flat/unbounded direction — flagged, not hidden). Prior scan
(halved/doubled widths on non-shared parameters) per P1(c). Known-answer
tests first (P8): the ΛCDM and CPL pipelines must reproduce published
Planck-2018 evidence-scale results within errors before any framework
model is run.

## 8. AMENDMENT — Alternative A adopted (Dec 17, 2026, 18:10 CST)

**Adoption record.** Stage A returned NO-GO for the flat wide-box design
above (§§4–5 as originally frozen). Calvin adopted **Alternative A** from
`results/stageA-pilot.md` §5 explicitly — his tap on the decision widget,
Dec 17, 2026, 18:10 CST: "Adopt Alt A and run D3 (~140 CPU-hours)". Alt B
(plik_lite Stage C stack) is adopted with it. This amendment is written
BEFORE any Stage B computation, per P8; Stage B–D products carry it.

**What changes (and only this):**

1. **Training distribution.** Per model, a scout stage first locates the
   Planck posterior peak under the Stage C likelihood stack (direct CLASS
   evaluations; MAP by optimisation, covariance from the numerical
   Hessian at the MAP, cross-checked against the pilot's near-peak
   behaviour). Training points are then drawn from a ~5σ ellipsoid around
   that peak (truncated multivariate normal in the whitened parameter
   space, intersected with the frozen prior box), generated in tranches,
   each point saved to disk on completion (resumable). The flat
   Latin-hypercube over the full prior box (§4) is superseded.
2. **Accuracy criterion.** The evidence-grade gate (|ΔlogL| RMS ≤ 0.1
   under the Stage C stack, emulator vs true spectra at identical
   parameters) is evaluated on held-out points drawn from the SAME
   focused distribution — i.e. where the posterior mass is — not across
   the prior box. A model whose emulator fails this gate on its focused
   held-out set receives NO evidence number (failed-validation), per the
   brief. Tail behaviour is controlled separately: dynesty live points
   that leave the validated ellipsoid are logged, and the fraction of
   posterior mass outside the ellipsoid is reported per model; if that
   fraction is non-negligible the model's number is flagged.
3. **P8 prior-volume reading, re-frozen for the focused design.** The
   evidence integral is unchanged: Z = ∫ L·π dθ over the SAME frozen
   prior box for every model (priors in the predictions ledger, frozen
   before Stage C). The emulator is only a numerical approximation to L
   inside that integral; the training region is a numerical detail, not
   a prior. Comparability across the five models is preserved by: (i)
   identical likelihood stack for all five (plik_lite stack, labelled
   "nuisance-marginalised plik (plik_lite)"); (ii) identical priors on
   all shared parameters; (iii) per-model training regions documented in
   the Stage B record (centre, covariance, ellipsoid radius, N, gate
   result); (iv) the accuracy gate applied identically per model. If
   any model's evidence becomes non-comparable (e.g. its posterior mass
   is not contained in its validated region while others' is), that is
   flagged in every product that quotes the table — never smoothed over.
4. **Stage C likelihood stack (Alt B).** plik_lite + lowl.TT + lowl.EE,
   labelled "nuisance-marginalised plik (plik_lite)" on every product.
   Full plik via clipy (measured 0.124 s/call) is used for spot
   cross-checks at each model's MAP point where feasible; the
   plik_lite↔full-plik offset at the MAP is reported per model.
   A_planck is fixed at 1.0 for all models (the D2 planck-leg
   convention), stated in the prior table. AMENDED Dec 18, 2026
   (cross-walk C2/A2, crediting the ChatGPT-repo evidence audit):
   identical fixing does NOT make Δln Z invariant — it makes every
   Stage C evidence *conditional on A_planck = 1.0*, and that
   condition is labelled on every product alongside the plik_lite
   label. A sensitivity evaluation at the plik_lite calibration
   prior's edge (±0.25%) is run per model at Stage C and the shift
   in Δln Z reported; if it is not negligible against the sampling
   error, it is carried as an uncertainty on Δln Z.
5. **Lensing likelihood.** The installed stack used by every D2/D3
   Planck evaluation to date is plik_lite + lowl (no lensing
   likelihood); §2's conditional is resolved: lensing likelihood is
   EXCLUDED, and the exclusion is stated in every D3 product. Emulators
   still carry C_ℓ^φφ (it enters plik_lite's lensing smoothing via the
   theory spectra as in the D2 harness).


6. **Stage C emulator-tail hardening (added Dec 18, 2026, cross-walk
   P1/A3, crediting the ChatGPT-repo evidence audit).** A held-out
   ΔlogL gate inside the focused training region does not by itself
   bound the evidence error from posterior tails outside that region.
   Before any Stage C number is quoted: (i) exact-likelihood
   spot-checks (full theory route, not emulator) at posterior samples
   drawn from the tails / outside the certified region, per model;
   (ii) exact-reweighting diagnostics (ESS and tail behaviour) on
   those samples; (iii) a multimodal-scout check that no posterior
   mass sits outside the training ellipsoid; (iv) an uncertainty
   carried on Δln Z itself combining sampling error, emulator-tail
   reweighting spread, and the A_planck sensitivity (item 4). If the
   tail checks fail for a model, that model gets no evidence number
   until its training region is extended and re-gated — same rule as
   a failed validation gate.

**What does NOT change:** the five models and their theory routes (§3),
the parameterisations and frozen priors (ledger), protocols P1–P8 as
amended by item 3, the checkpoint discipline, the Stage C sampler
settings (§6: dynesty nlive = 600, dlogz = 0.05, checkpoint_every = 60 s),
and the rule that a failed validation gate means no number.

## 7. What D3 does NOT do

- No email to Tim (delivery is the parent's, from the Stage D memo).
- No new physics claims: D3 is a measurement programme. Its products are
  evidences and updated benchmark tags, labelled with the exact likelihood
  stack used.
- No SBI (excluded by the deeper pass, phd2-08: catastrophic
  out-of-distribution failure across simulators).
