# Fact-Check: "UDO-EFT V4 — Prioritized Technical Checklist"

## Tim Reynolds' checklist, checked item by item against the project record — including the completed D2 growth run

*Checked December 17, 2026, under the project rules (PROJECT-RULES.md): primary sources and the filed project record only; every load-bearing number traced to the document that computed it; verdicts — holds up / partly / doesn't hold up / can't verify — earned per item.*

---

## Scorecard

**12 entries checked (11 numbered items + the Suggested Order of Attack): 5 hold up, 7 partly, 0 don't hold up, 0 can't verify.**

| # | Item | Verdict | Status per the record, Dec 17, 2026 |
|---|---|---|---|
| P1.1 | Covariant perturbation equations for (δ_A, θ_A, δ_ψ) and Q^μ from a single action | **Partly** | Answered in fallback form: the single-action derivation is *proved impossible* for the printed action; closure forced, frame carried as a two-completion systematic |
| P1.2 | Stability gates (ghost, gradient, tachyonic) across the prior grid before likelihoods | **Partly** | Fiducial-level checks done (doom factor, c_{s,A}² ≡ 0, fork checker); the prior-grid eigenvalue sweep as specified was never run; hyperbolicity caveat still open |
| P1.3 | Boltzmann fork with Gates 1–3 (CDM limit, background shooting, solver verification) | **Holds up** | Substantially executed and passed — CLASS fork, Gates A–E all passed, CDM limit exact |
| P1.4 | Surrogate emulator + joint likelihoods with ΔAIC/ΔBIC on full CMB + lensing + BAO + SNe + fσ₈ | **Partly** | Evidence vs ΛCDM and CPL computed — on the *compressed* dataset; emulator scoped out; full-Planck evidence is a named batch-compute remainder; AIC/BIC not the instrument used |
| P2.1 | One solver convention for Δψ and β(z) on the adopted w(z) trajectory | **Holds up** | Correctly names owed deliverable #2 — still **open** |
| P2.2 | Factor-by-factor audit of the ψFF̃ coupling (2s, π, M_Pl, β₃) | **Partly** | Normalization fixed in print and band recomputed; the through-one-solver audit cannot be completed until P2.1 is done; the item understates what rides on it |
| P2.3 | Separate empirical systematics from the registered β(z) prediction and kill criteria | **Holds up** | Correct, and the record substantially satisfies it — kill criteria registered both directions; hint scored CONSISTENT — NOT SCORED under the binding protocol |
| P3.1 | Preferred-frame PPN α₁, α₂ from the action | **Holds up** | Correctly names owed deliverable #7 — still **open** |
| P3.2 | Step-by-step audit of the γ(r) derivation and the (r/AU)^{8/5} scaling | **Holds up** | Correct item — and already **closed**: the derivation was performed in the deeper pass and printed in V4 §2.2. The checklist is stale here |
| P3.3 | Φ-sector equations: m_Φ, sound speed, force law | **Partly** | The right core asks, still **open** — but the item omits a third of owed deliverable #5 (T_c, compactness of ψ, Ω_Φh², λ₄) |
| P3.4 | Leptogenesis texture + proton-decay scalar-potential remainder | **Partly** | Both halves still **open** — but the item omits the sextet and washout checks and the Δ^th computation that share the same remainder |
| — | Suggested Order of Attack | **Partly** | Contradicts the document's own priority numbering, and events have overtaken it: Priority 1 ran first and finished |

---

## Plain verdict first

**The checklist is the most technically literate document in this series, and followed exactly, it does not get the framework where it claims to go — because the destination was never on it.** Every item on the list is a real piece of work the framework genuinely needs or needed; not one item is filler, and not one is wrong about the *kind* of work required. That is a first for this series, and it is credited here before anything else.

But three things keep it from being the road map its title claims:

1. **It is partly a map of ground already taken.** Its Priority 1 — the gated Boltzmann pipeline — has now been *run*, end to end, and its Priority 3.2 was already closed by the deeper pass before V4 was printed. A checklist that doesn't know which of its boxes are already ticked will send its author to redo finished work while the genuinely open items wait.
2. **Its first item asks for something the record has proved cannot be done as stated.** There is no derivation of δQ from the printed action, because the printed action contains no term that generates Q — that is now a proved result, not a gap. What exists is the forced closure plus a declared two-completion systematic. Any future work that sets out to "derive δQ from the action" without adding structure (the minimal generating term exists and is named: dust particles of ψ-dependent mass) is setting out on a closed road.
3. **The list omits roughly a third of what is actually owed** — measured against V4 §4.6's seven deliverables and the project bible's ledger: the resonance cross-section (deliverable #6) is absent entirely; the full-Planck evidence is gestured at as if it were a routine likelihood run when it is a ~125 CPU-hour batch job standing in front of a fiducial point that is currently Planck-*poor* by Δχ² = +61.9; and the one genuine defect the growth run found in the framework itself — the ψ density going negative at early times at the fiducial point — appears on nobody's list, including this one.

**Does the checklist, followed exactly, get the framework where it claims to go?** It gets the framework to a fully scored, internally consistent dark-sector phenomenology — which is where the growth run has in fact just brought it. It does not get it one step toward a unified field theory: nothing on the list touches the gauge group, the generations, the Yukawa spectrum, or quantum gravity, and the list does not claim otherwise. Scored as what it is — a technical work list for the dark sector — it is mostly right and partly stale. Scored as a path to unification, it is silent, and the silence should be read as the framework's own honest scoping, the same posture V23.1's §5 and V4's §5 took.

---

## Priority 1 — The gated D2 pipeline

### P1.1 — Covariant perturbation equations and Q^μ "from a single action" — **PARTLY**

*What the item claims the work needs:* derive δ_Q⁰ and δ_Qⁱ from a single action or covariant four-vector decomposition so total conservation ∇_μ(T_A^{μν} + T_ψ^{μν}) = 0 holds identically at first order, with gauge invariance verified explicitly in Newtonian and synchronous gauges.

*What the record shows:* the requirement is correctly stated — and its central premise is **disproved for the printed action**. The growth run's Stage 2 derivation (`growth-run/deltaQ-derivation.md`, verdict carried into the final memo §2a) established three facts: (i) the aether's own FLRW stress is proportional to c₁₂₃H², which vanishes identically at the repair's [R6] point (c₁₂₃ = c₁₃ + c₂ = 0); (ii) ρ_A is inserted constraint (mimetic) dust — an integration constant with no Lagrangian density to vary; (iii) no printed A–ψ coupling has ρ_A as an argument. In the memo's words: *"The absence is proved, not merely un-found."* There is no term in the action from which δQ could be derived.

What the derivation did produce, and what any honest version of this item must now say instead:

- **The closure is forced.** With Γ(a) ≡ −Q/ρ_A = 3Hε_ex·u·e^{−u} a function of time alone, δ𝒬 = 𝒬δ_A in either frame — the decaying-CDM closure — and A's perturbed continuity equation is source-free in both canonical completions. Total conservation holds by construction and was independently confirmed by forward-shooting integration (background gate, passed exactly).
- **The frame is not forced.** Completion E (𝒬^μ ∥ u_A^μ — perturbation equations exactly CDM's; this is what the CLASS fork implements) and Completion M (𝒬^μ ∥ u_ψ^μ — the Euler equation gains the rocket term −ℋq(θ_A − θ_ψ), q ∈ [−0.0883, 0]) were both implemented and scored. Their evidence spread is Δln Z = 0.01 — the ambiguity is real and evidentially negligible on current data. Completion G (a Hu/GDM-style closure) is *not* a completion — it double-counts the exchange and biases σ₈ by +5% at the fiducial point; it survives only as a documented hazard. Completion C — dust particles of ψ-dependent mass, Q = (d ln m/dψ)ψ̇ρ_A — is the minimal term that *would* generate Q from an action; it is new structure the papers never print, bounded and not scored separately.
- **Gauge invariance** was handled in the form the record supports: the Domènech–Ganz classification (JCAP 06 (2025) 059) — claims are made about the total sector, and "M_DM = 0" as an initial-data statement is a gauge-fixing artifact. The item's demand for an explicit two-gauge verification of a single-action δQ is moot where no single-action δQ exists.

*Exact fix, if the author wants the item as written:* print Completion C (or an equivalent generating term) in the action, and the item becomes well-posed. Until then, the achievable and achieved form is: forced closure + declared frame systematic. **The item is right about what a complete theory needs; it is wrong — now provably — that the printed action can supply it.**

### P1.2 — Stability gates across the prior grid — **PARTLY**

*What the item claims:* confirm ghost freedom (det K(a) > 0, positive kinetic eigenvalues) and gradient stability (c_{s,−}²(a), c_{s,+}²(a) ≥ 0) from early times to z = 0 over the prior grid, plus tachyonic/super-horizon gauge-instability checks, *before* likelihoods.

*What the record shows:* the gates are the right gates, and they were enforced at the fiducial point and over the sampled volume — not as the prior-grid sweep the item specifies:

- The condensate's sound speed is identically zero at the [R6] point (c_{s,A}² = 0 as a derived output, repair §2.6 via Jacobson's mode speeds), so gradient stability in the A sector holds identically, and the CLASS fork's pre-integration checker verifies c_{s,A}² ≥ 0 over the sampled volume (`deltaQ-derivation.md` §7: "the A subsystem itself is marginally hyperbolic throughout").
- The one genuine stability hazard the run found is one the checklist does **not** name: the ψ-sector **doom factor** d ≡ Q/(3ℋρ_ψ(1+w_ψ^int)) blows up at a ≈ 0.242, where the intrinsic CPL trajectory crosses w = −1 and the *fluid* variables go singular. The canonical field's own perturbation equation is regular there; at every epoch where the transfer is appreciable (a ≥ 0.5), |d| ≤ 1.1 and falling. The implementation law the run recorded: ψ must be field-represented, never fluid-represented, in any Boltzmann implementation — a gate any future run ignores at its peril.
- What was never run: the det(K) > 0 eigenvalue sweep over the prior grid, and a tachyonic/super-horizon scan in the item's stated form. Relatedly, the standing caveat from the reference library remains open — the MGH weak-coupling hyperbolicity check at the framework's c₂/c₃ (benchmark gap B-9): Horndeski/DHOST generic strong hyperbolicity fails (Papallo–Reall), and only the weak-coupling rescue is available. No document in the series carries that check.

*Verdict:* right gates, partially executed, and missing the two stability items the record actually surfaced (doom-factor representation law; hyperbolicity scope). The item as a *pre-likelihood* gate also arrives after the fact — the likelihoods have run.

### P1.3 — Boltzmann fork, Gates 1–3 — **HOLDS UP**

*What the item claims:* implement in a CLASS/CAMB (or JAX) fork; Gate 1 — the Q → 0, w_A = 0 limit reproduces unmodified ΛCDM C_ℓ and P(k) to solver precision; Gate 2 — background shooting so Ω_tot,0 = 1 with observed H₀, ω_b h², and abundances satisfied; Gate 3 — convergence, constraint-recovery, cross-code, and initial-condition checks.

*What the record shows:* this is, almost clause for clause, what was built and gated (verdict memo §2b; `results-by-stage.md`):

- **Implementation:** a patched CLASS 3.4.5.0 fork (`growth-run/class-fork/`, idempotent patch script), carrying the exchange factor on ρ_cdm and a tabulated w_ψ(a) mode; the fiducial table reproduces the Python background's ρ_ψ(a) to 5 digits.
- **Gate 1 (CDM limit): PASSED exactly.** With the exchange factor switched off, the fork returns σ₈(0) = 0.8233, identical to stock CLASS at the same parameters; the growth integrator's control runs give FW(ε=0) ≡ CPL and FW(ε=0, w=−1) ≡ ΛCDM at ratios of 1.00000000. Two honest deltas against the item's letter: the exactness was demonstrated at the level of growth and σ₈ (and, via the Planck-leg pipeline control, the fluid machinery at w = −1 recovers the ΛCDM reference χ² to +1.24 — a point evaluation, not a spectra identity), and the fork's perturbations implement Completion E by construction, so "the CDM limit" and "the framework" differ by the background exchange and the tabulated w(a), exactly as designed.
- **Gate 2 (background): PASSED exactly.** The constructed background reproduces the exchange table to the digit (ρ_A deviations −0.67% at a = 0.3, −4.93% at a_c, −7.40% at a = 1); the fork's E(z) matches the Python consistent background to 0.0002% over z = 0–3 with H(0)·c = 67.4 exactly. In Stage 5 the closure is maintained by sampling (Ω parameters carried as sampled quantities), not by a shooting solve at fixed observed values — a methodological difference from the item's wording, not a failure of its intent.
- **Gate 3 (solver verification): ALL FIVE POINTS PASSED.** The Python integrator matches stock CLASS on ΛCDM and CLASS-fld on CPL to <0.01% in D(z) and fσ₈(z) at z = 0.38/0.51/0.61/0.70 (an initial −6…−9% fσ₈ discrepancy was traced to a dropped −(ℋ′/ℋ²)θ term and fixed); initial-condition insensitivity to 10⁻⁵ over a_ini ∈ [0.005, 0.02]; growth scale-independent to 5 digits over k = 0.01–0.3 h/Mpc. One naming delta: the cross-code agreement is CLASS-fork vs stock CLASS vs the independent Python integrator — **CAMB was not run**, where the item (and V4's own agenda) names CAMB as the cross-check code. The verification is real; the second code is a sibling, not a stranger.

*Verdict:* the item correctly and sufficiently specifies the gate structure the work needed — the strongest item on the list. Its boxes are now substantially ticked, with the CAMB cross-check and spectra-level Gate 1 identity recorded as the two residual deltas.

### P1.4 — Emulator + joint likelihoods on full CMB spectra — **PARTLY**

*What the item claims:* train/validate a fast emulator against the full solver on a held-out grid; evaluate χ² and ΔAIC/ΔBIC on full CMB spectra + lensing, BAO, supernovae, and fσ₈/lensing data against ΛCDM and w₀wₐCDM.

*What the record shows:* the evidence half of this item **has been run** — and the emulator and full-spectra halves have not, for a stated reason the checklist does not mention:

- **Evidence, computed (verdict memo §4):** dynesty (nlive = 600, dlogz = 0.05) with Laplace-at-MAP as second estimator, on DESI DR2 BAO + Pantheon+ compressed (9 bins) + RSD fσ₈ (4 points) + S₈ (DES Y6 0.789 ± 0.012; KiDS-Legacy 0.815 ± 0.019; HSC Y3 0.805 ± 0.018). Base mode: ln Z = −38.34 (ΛCDM), −32.23 (CPL), **−32.02 (FW-E), −32.03 (FW-M)**. The registered gate — Δln Z < 0 against the framework ends its dark sector's distinctiveness claim — **did not trigger**: the framework beats ΛCDM by +6.33/+6.31 and ties CPL (+0.22/+0.21, inside the ~±0.24 sampling error). Floating the exchange law's own parameters (freeex) costs −0.39 to +0.06 ln Z: the law is neither evidence-expensive nor evidence-earning on current data. The prior scan confirms the ordering is not a prior-volume artifact.
- **The instrument differs from the item's spec, deliberately.** The project's registered standard (deeper pass §5, protocols P1–P8) is Bayesian evidence with Δln Z as the gate — not ΔAIC/ΔBIC, which were not computed and should not be back-filled: on this dataset they would rank by MAP χ² (24.87/24.68 for E/M vs 25.56 CPL vs 48.13 ΛCDM) and add no Occam accounting. The item's information-criterion language is a step *down* from the standard the project already applied.
- **Full CMB spectra: not run, and the obstacle is named.** The Planck leg exists only as Δχ² point evaluations (cobaya + plik_lite): at their fiducial points, CPL is Planck-poor by +738.57 and FW-E by **+61.93** against the ΛCDM reference (χ² = 1026.86), the penalty concentrated in plik — the acoustic-scale/R exposure identified in Algorithm v2. A Planck-competitive joint refit requires the emulator route, costed in the deeper pass at ~125 CPU-hours (vs ~30,000 for direct CLASS+PolyChord) — a batch/external-compute job. **Stage 4 (the emulator) was scoped out by design on a 1.5-shared-CPU machine**, with the direct solver substituted where the brief permits. The checklist presents this item as a routine next step; the record shows it is the largest single compute item in the project (benchmark gap B-1: "the largest untested surface in the project") and that it starts from a fiducial point the Planck data currently penalize.

*Verdict:* correct destination, materially incomplete as a statement of where things stand: evidence vs both comparators exists (compressed set), the emulator does not, and the full-Planck run is a costed remainder with a known headwind — not a box awaiting a tick.

---

## Priority 2 — Birefringence solver reconciliation

### P2.1 — One solver, one trajectory for Δψ and β(z) — **HOLDS UP** (status: OPEN)

*What the item claims:* re-run Δψ and β(z) using the exact same background ODE, metric/time convention, and parameter set as V4's adopted w(z) trajectory.

*What the record shows:* the item names, precisely, owed deliverable #2 of V4 §4.6 — and it is still owed. V4 §2.6 carries the disclosure at Rule 20 standard: the registered band β_CMB ∈ [0.211°, 0.265°] is computed from the filed excursions of Tim's solver trajectory (canonical Δφ = 0.1338 M_Pl; Jordan Δψ = 0.1682 M_Pl), while the trajectory V4 adopts for w(z) (Model v2's) has a larger shape-integral excursion, 0.330 M_Pl. Two trajectory conventions with inconsistent Δψ values coexist in the record. V4's handling stands: the band **stands as registered** (scored claims are not re-based after the fact), the tomographic ratio f = 0.55 — a shape property, insensitive to the excursion normalization — is the cross-convention-robust content, and the reconciling single-trajectory computation is the owed item this checklist entry correctly identifies. If that computation moves the band, the move is published as a Rule 20 correction, not absorbed.

*Verdict:* correct as stated, correctly prioritized, still open. This is the checklist at its best — it asks for exactly the computation the record itself flags as owed.

### P2.2 — Factor-by-factor audit of the ψFF̃ coupling — **PARTLY**

*What the item claims:* check every factor of 2, π, M_Pl, and β₃ from the action through the rotation integral so β_CMB and β(z) carry no convention mismatches.

*What the record shows:* the audit the item asks for has been done *in print* but not *through one solver*, and the item understates the stakes:

- The normalization is fixed by registration (repair §2.3; V4 §2.6): S_CS = −(g_θγ/4)∫√(−g̃) ψFF̃ with g_θγ ≡ β₃/M_Pl, β₃ = 11/200, β = (g_θγ/2)·Δψ_LOS. An anomaly-style α_em/2π normalization would shrink the prediction by ~10⁻³ — it is excluded by the registration, meaning **the claim stands or falls on the printed normalization**. The band edges were recomputed from the filed excursions in `v4-computations.py` §1; the tomographic fraction f = 0.55 was computed on the adopted trajectory in §2 of the same script.
- What has *not* happened is the end-to-end audit inside a single integration — because that is P2.1, and P2.1 is open. The factor audit and the trajectory reconciliation are one computation, not two; the checklist lists them as separate items without noting the dependency.
- The item also does not state what the audit is protecting: this is the framework's only prediction currently inside a measurement's error bars (joint ACT DR6 + Planck PR4: β = 0.277° ± 0.057°, Eskilt et al. 2026 — 4.8σ nominal, 3.5σ dust-mitigated; band midpoint pull 0.68σ). A factor-of-2 error found here does not dent a marginal claim; it kills the flagship.

*Verdict:* correctly scoped, incompletely stated — it is the second half of P2.1, not a standalone item, and its consequence class (flagship prediction, factor ~10⁻³ riding on a normalization convention) should have been printed on it.

### P2.3 — Separate systematics from the registered prediction — **HOLDS UP** (status: substantially satisfied)

*What the item claims:* explicitly track polarization calibration-angle degeneracies and foreground/dust uncertainties in the external data (ACT DR6 + Planck PR4); keep the pre-registered tomographic prediction and kill criteria separated from post-hoc tuning.

*What the record shows:* the item is correct, and the record already does what it asks:

- The empirical anchor is carried in every project document as a **disputed, calibration-degenerate hint**, with the dust-mitigated significance (3.5σ) printed alongside the nominal (4.8σ) — the systematics are tracked, not buried (V4 §2.6; bible P-04).
- The tomographic discriminator is pre-registered: β(z ≈ 0.5) ∈ [0.10°, 0.17°] as the scored envelope (computed f = 0.55 sharpens the expectation to [0.115°, 0.145°] without moving the registration), against ≈ 0 for a pre-recombination origin. Current data (POSSUM 0.48° ± 0.35°) admit all classes; SKA-era tomography at ≲0.05° decides the profile.
- Kill criteria are registered **in both directions**: β_CMB → 0 under improved calibration excludes the band and kills the R3 normalization; β_CMB confirmed but β(z ≈ 0.5) ≈ 0 kills the late-thawing profile even if the angle is real.
- Under the growth run's binding protocol (Workstream D), the hint scores **CONSISTENT — NOT SCORED** against the registered band: no document in the project books it as a win, and the head-to-head's earlier "provisional win" language stands tightened by that protocol.

*Verdict:* correct as stated, and the one Priority-2 item whose substance is already in the record. What remains is external: the deciding instruments (LiteBIRD-class absolute calibration; SKA tomography) are future data, not framework work.

---

## Priority 3 — Owed theoretical calculations

### P3.1 — Preferred-frame PPN parameters α₁, α₂ — **HOLDS UP** (status: OPEN)

*What the item claims:* compute α₁ and α₂ directly from the action's vector/optical structure in the quasi-static Solar-System limit.

*What the record shows:* the item names owed deliverable #7 of V4 §4.6, verbatim in substance. V4 §2.2 states the position explicitly: the conformal-channel PPN derivation is performed (see P3.2), but "the aether sector's preferred-frame PPN parameters (α₁, α₂) remain an owed computation… they are not computed in v4, and no preferred-frame claim is made without them." The bible (§6.1, item 7) carries the same entry with the framework's coefficient point specified (c₁₃ = 0, c₂ = 0, c₁ + c₃ = 0) and the alternative stated: compute them, or scope the aether sector out of the framework. Neither has happened. The item is correct, correctly scoped, and open — one of two Priority-3 items (with P3.4) that are pure author-side work requiring no data and no compute campaign.

### P3.2 — Audit of the γ(r) derivation and the (r/AU)^{8/5} scaling — **HOLDS UP** (status: CLOSED — already performed)

*What the item claims:* trace the radial profile and the γ(r) − 1 scaling step by step from the screened field equation, verifying mass dimensions and powers of r and β, including the (r/AU)^{8/5} dependence.

*What the record shows:* this audit **was performed**, at derivation level, in the deeper pass (§2) and is printed as the framework's registered static-sector statement in V4 §2.2:

- On the screened branch of the framework's own kinetic function (G₂,ₓ = 1 + 0.75α₂(u/M_gal²)⁴, α₂ = 1.7548), the scalar profile scales as u ∝ β^{1/5} r^{−2/5}; the force ratio therefore scales as β^{6/5} r^{8/5}, and γ is scale-dependent, not constant: **γ(r) − 1 = −3.0×10⁻⁶ β^{6/5} (r/AU)^{8/5}**, with β_PPN − 1 = 0 at leading order. Recomputed in `v4-computations.py` §3: at β = 1 (excluded), γ−1 = −1.2×10⁻⁹ at the Cassini ray's closest approach, −6.5×10⁻⁷ at Mercury's orbit, −3.0×10⁻⁶ at 1 AU.
- The coupling itself is bounded to inertness by the drift channels (deeper pass §1): Oklo's integrated bound gives β ≤ 4×10⁻⁸ (strongest), the clock and quasar channels 4×10⁻⁶ and 1×10⁻⁵ — so at every allowed β the profile is a **registered null** (γ−1 ≈ −4×10⁻¹⁵ at 1 AU), indistinguishable from GR by any instrument in the 2025 programme.
- The audit also corrected the repair: its "Cassini-safe by only ~8×" framing applied the profile's 1 AU value to a conjunction measurement and is **withdrawn** (V4 §2.2 Rule 20 note; bible C-13). The exponent the checklist asks about survives the audit; the estimator that made the static sector look phenomenologically alive does not.

*Verdict:* a correct item — and a closed one. The checklist presents as owed a computation the project record already contains, with its conclusion (derived, and null at every allowed coupling) already printed in the document this checklist accompanies. Following the checklist literally would re-derive a finished result.

### P3.3 — Φ-sector equations (mass, sound speed, force law) — **PARTLY** (status: OPEN)

*What the item claims:* derive explicit equations of motion, effective mass m_Φ, perturbation/phonon speed, and force law for the Φ mode.

*What the record shows:* the asks are the right core of owed deliverable #5 — the Φ modulus/phase split (V23.1) remains the series' first genuine unified-dark-sector *architecture*: one field whose modulus could source the inserted clustering density and whose phase could carry the accelerating potential. But as V4 §2.4 records, none of its equations exist: m_Φ is never printed; the dust regime is standard oscillating-scalar physics only *conditional on* m_Φ²|Φ|² ≫ λ₄|Φ|⁴; the superfluid core is assigned no sound speed in the document, so its Jeans length and force law are uncomputable from the text; and the analytic |Φ|⁴ form may have deleted the non-analytic phonon coupling that produces MOND-like phenomenology in the published superfluid literature (Berezhiani & Khoury 2016).

The item is incomplete against §4.6's own list. Deliverable #5 requires, beyond this item's three asks: **λ₄ (and λ₆, M_*) printed; Ω_Φh² computed; T_c derived from a finite-temperature potential or the phase-transition language withdrawn** (as printed, T_c is a label on a host-classification rule, not a mechanism — no order parameter, no established temperature for Φ); and **the compactness of ψ decided** (a phase is periodic, ψ ~ ψ + 2πv; §2.3's thawing potential is not stated to be periodic, and v is unvalued). Until those land, the density remains INPUT with a named candidate origin — the checklist item, followed exactly, would still leave it there.

*Verdict:* correct core, roughly two-thirds of the owed deliverable. Status open in full.

### P3.4 — Leptogenesis texture & proton-decay remainder — **PARTLY** (status: OPEN)

*What the item claims:* print a concrete right-handed-neutrino/texture realization landing inside the derived leptogenesis window for η_B; complete the scalar-potential minimization and symmetry checks behind the proton-decay lifetime floor.

*What the record shows:* both halves name real, open work — deliverables #4 and #3 of V4 §4.6 — and both are correctly aimed:

- **Leptogenesis.** The consistent region is derived (repair §2.2, restated in V4 §2.7): Branch A — M₁ = M₀ with a texture-suppressed ε_CP ≈ 4×10⁻⁶–2×10⁻⁵ and washout κ ≈ 3×10⁻³–2×10⁻² at K ≈ 46 (at the Davidson–Ibarra maximum ε_CP^max = 3.88×10⁻³ at M₁ = M₀, the framework would *overproduce* η_B by ~190×, so the suppression is required, not optional); Branch B — M₁ ≈ 10¹¹–4×10¹¹ GeV at near-maximal ε, at the cost of printing the full right-handed spectrum. No texture has been printed that lands in either branch; η_B remains a FIT-family quantity. The item asks for Branch A's deliverable and does not mention Branch B.
- **Proton decay.** The ℤ₃^B discrete-gauge draft (V4 §2.7) enforces the repair's [R1] selection rule by symmetry — no scalar carries both a diquark and a quark–lepton vertex — and the channel accounting gives the floor as the Planck-suppressed dim-6 operator, τ_p ~ 1.9×10⁴⁵ yr, eleven orders above Super-Kamiokande's τ(p → e⁺π⁰) > 2.4×10³⁴ yr (the repair's earlier ≳10⁵⁰ yr figure is superseded — V4 §2.7 Rule 20 note). What remains assumed is exactly what the item names: the full scalar potential and its minimization (the breaking chain's vacuum is asserted, not derived), the Δ_R Yukawa texture, the sextet coefficient check.

What the item omits from the same remainder (bible §6.1, items 3–4): the **PS-sextet washout check** for leptogenesis (the current literature flags Δ_R's Yukawas, and the check is owed when the texture is printed); the **discrete-gauge anomaly conditions in full** for ℤ₃^B; and the largest single upgrade in the remainder — **Δ^th = (−0.27, 0.00, −0.49) computed from the spectrum rather than stated**, which is what would convert the framework's one genuinely repaired particle-physics result (the two-stage RGE reproducing α_i⁻¹(m_Z) = (59.01, 29.57, 8.47) against PDG's (59.02, 29.58, 8.47)) from an honest FIT toward a prediction.

*Verdict:* correct on both halves, incomplete as a statement of the remainder it points at. Status open in full — and, like P3.1, it is author-side work: no data, no compute campaign, nothing external stands in front of it.

### Suggested Order of Attack — **PARTLY**

The suggested order (birefringence first; then the Q^μ equations and stability sweep; then Boltzmann + emulator + likelihoods with PPN and Φ in parallel) is a reasonable sequence in the abstract — and it contradicts the document that contains it. The checklist's own Priority 1 is the Boltzmann pipeline; its Suggested Order demotes that pipeline to third. A reader following the priorities and a reader following the order do different work first. Events have also overtaken the sequence: Priority 1 ran first in practice and is complete on the compressed dataset, which changes what "first" should now be — the trajectory reconciliation (P2.1) no longer merely tidies the flagship prediction; it is the remaining item that stands between the framework and any full-Planck attempt, since the Planck-poor fiducial (Δχ² = +61.9, penalty in the acoustic-scale/R sector) is a statement about a trajectory fitted to compressed data. And the order's third step bundles two items of very different kinds — a ~125 CPU-hour batch compute campaign and two pencil-and-paper derivations (P3.1, and the Φ equations) that could have been finished at any time in parallel with everything else. The honest current order is: P2.1 (one computation, unblocks the flagship and the Planck question), then P3.1/P3.3/P3.4 (author-side, no external dependency), with the full-Planck evidence as a separately resourced batch job whenever the compute exists.

---

## What the checklist misses — sufficiency against V4 §4.6 and the project bible

Checked against the seven owed deliverables of V4 §4.6 and the bible's open-deliverables ledger (§6) and registered-predictions ledger (§4). The checklist covers, in whole or part, deliverables #1 (Priority 1), #2 (Priority 2.1–2.2), #5 (Priority 3.3, partially), #3/#4 (Priority 3.4, partially), and #7 (Priority 3.1). The omissions, in the order they bite:

1. **The resonance cross-section (deliverable #6) — absent entirely.** Three mutually inconsistent amplitudes for the 1.8226 TeV state stand in the printed record (bible D-25: the v19.5 s-channel form, the v21.3 form with added t/u terms, the v21.9 unitarized form with Γ_ψ a factor 3.2 apart from Γ_dis = M_dis/16π). One computed amplitude replaces all three, and with it the registered prediction P-09 (mass, hadrophobic 2:1:1 pattern, σ_VBF = 0.041 fb, framework ceiling σ×BR(WW) ≤ 0.082 fb) becomes a fully scored registration instead of an asserted number with an FCC-hh-era label. Nothing on the checklist touches the framework's only collider prediction.
2. **The full-Planck remainder is mis-scoped.** Priority 1.4 lists "full CMB spectra + lensing" as one likelihood line among several. The record's position (verdict memo §3; benchmark gap B-1): it is a ~125 CPU-hour emulator-based batch job, and its starting point is a fiducial that Planck currently penalizes by Δχ² = +61.9 (FW-E) — the acoustic-scale exposure Algorithm v2 identified. Any honest checklist carries this as a separately resourced campaign with that headwind printed on it, downstream of the trajectory reconciliation (P2.1) and a joint early-parameter refit — not as the fourth bullet of the pipeline that just ran.
3. **The fiducial pathology the growth run found — on nobody's list.** At the registered fiducial (w₀ + wₐ = −1.048 < −1), the sourced ψ equation integrated backward drives ρ_ψ negative below a ≈ 0.0104: the printed exchange law and the CPL ψ trajectory are mutually inconsistent as a global background. Dynamical impact nil (ψ fraction ≲ 10⁻⁶ where negative; H(a) affected < 10⁻⁵), but the repair owed is a framework repair, stated in the verdict memo §6: global consistency requires w₀ + wₐ ≥ −1 or an exchange law switching off earlier than u ∝ a³. A checklist written after the growth run that does not carry this item is not current.
4. **The exchange law's weak identification is not carried as a finding.** Freeex showed the data do not identify (ε_ex, a_c): floating them costs −0.39 to +0.06 ln Z, and the unconstrained likelihood prefers ε_ex ≈ 0.45, not the registered 0.08 (the FW-E freeex MAP itself converged outside the prior box — flagged in the model card; the dynesty evidences are unaffected). The checklist's Priority 1 treats the exchange as a mechanism to be implemented; the record now also requires a position on whether its parameters are to be *fit* — and what would ever measure them.
5. **The R1 remainder's payload (deliverable #3's second half).** Beyond the potential minimization the checklist names: Δ^th computed from the spectrum (the FIT → PREDICTION conversion for the coupling match), the ℤ₃^B discrete-gauge anomaly conditions in full, and the sextet coefficient check. See P3.4 above.
6. **Benchmark gap items that gate checklist items.** B-9 (the MGH weak-coupling hyperbolicity check) gates every aether-sector stability claim P1.2 makes; B-3 (tabulated HEPData VBF limit curves, replacing the ±50% interpolation) and B-4 (the FCC-hh cross-section growth factor) gate the resonance scoring in omission 1. None appears.
7. **Bookkeeping discipline — the series' recurring failure mode.** No item requires a change log for silent parameter moves (bible D-23: α₃, λ_V, S_inst/2, Ω_DE,0 and others moved between versions without record), and no item requires registered predictions to be carried forward — scored, withdrawn, or restated, never silently replaced (D-29: the v21.9 abstract replaced the v19.5/v21.3 prediction set wholesale, and the GW-to-EM refractive-lag prediction disappeared without withdrawal or scoring). The checklist is itself an instance: it neither scores nor withdraws any registered prediction (bible §4, P-01…P-20), and it lists as open at least one computation (P3.2) the record had already closed. A work list for this framework needs a ledger item, or the next list will be stale in the same way.

**Net sufficiency verdict:** against §4.6's seven deliverables the checklist fully covers two (#2 via P2.1, #7 via P3.1), substantially covers one (#1, now executed), partially covers two (#3/#4 via P3.4, #5 via P3.3), and omits one entirely (#6). Against the bible's wider ledger it additionally omits the growth run's own new finding (the fiducial pathology) and the bookkeeping discipline whose absence is the documented reason documents in this series go stale.

---

## What the checklist gets right — stated plainly

Credit first, per the project standard, and it is substantial:

- **Priority 1 is the right top priority, structured the right way.** The gated pipeline — closure before code, gates before likelihoods, evidence against both ΛCDM and w₀wₐCDM — is exactly the D2 agenda V4 §2.4 adopted, and its Gate 1–3 structure matches the verification programme that was actually executed and passed. The author identified the framework's highest-value computation and specified it correctly.
- **Priority 2.1 names the single most embarrassing open item in the record** — two inconsistent excursion conventions under one registered prediction — and asks for exactly the computation that resolves it. No evasion.
- **Priority 2.3 shows the right evidentiary instinct:** systematics tracked separately from predictions, kill criteria kept distinct from tuning. That is the discipline the registered-predictions ledger exists to enforce, and the checklist states it unprompted.
- **Nothing on the list is wrong about the kind of work required.** In a series whose documents have contained invented ceilings, misattributed datasets, and numbers their own code contradicted, a checklist with zero fabricated content and zero mis-specified computations is a genuine change — the failures here are staleness and omission, not invention.

## Corrections arising from this check (Rule 20)

None. This check found no earlier project statement that requires correction: the growth verdict memo's numbers were traced to their filed sources without discrepancy, V4 §2.2/§2.6's statements of what is owed match the bible's §6.1 ledger, and the two standing Rule 20 notes inside V4 (the repair's τ_p figure, superseded by 1.9×10⁴⁵ yr; the repair's Cassini framing, withdrawn) were verified as already issued in the documents that carry them. The checklist's own staleness (P3.2 listed as open) is the author's document being behind the record, not an error in a project statement.

## Sources

*Project record (the documents checked against):* the checklist itself (`friend-paper-checklist/udo-eft-v4-technical-checklist.txt`); V4 (`friend-paper-neon/v4.md`, esp. §§2.2, 2.4, 2.6, 2.7, 4.6) and `v4-computations.py`; the Repair (`friend-paper-neon/repaired-udo-eft.md`, esp. §§2.1–2.3, 2.6); the D2 growth run — final verdict memo, `deltaQ-derivation.md`, `results-by-stage.md`, `results/planck-leg.md`, `results/model-{lcdm,cpl,fwE,fwM}.md` (`tim-project/growth-run/`); the deeper pass (§§1–3, 5–6) and sweep files (`tim-project/reference/sweep/`); the project bible (`tim-project/reference/project-bible.md`, §§4, 6.1, 6.2; entries L-34, L-38, L-46, L-55, P-04, P-09, P-10, D-23, D-25, D-29); the NASA & CERN benchmark (`tim-project/reference/nasa-cern-benchmark.md`, gap list §6).

*Primary literature and data:* Planck Collaboration 2018 (cosmological parameters; S₈ = 0.832 ± 0.013 lineage); DESI DR2 (arXiv:2503.14738); DES Y6 3×2pt (S₈ = 0.789 ± 0.012); KiDS-Legacy (S₈ = 0.815); HSC Y3 recalibrated (S₈ = 0.805); Eskilt et al. 2026, joint ACT DR6 + Planck PR4 cosmic birefringence (β = 0.277° ± 0.057°); POSSUM polarimetric survey (β(z≈0.5) = 0.48° ± 0.35°); Super-Kamiokande, τ(p → e⁺π⁰) > 2.4×10³⁴ yr; PDG 2024/2026 (α_i⁻¹(m_Z) = (59.02, 29.58, 8.47)); Davidson & Ibarra (2002), leptogenesis bound; Hu (1998), generalized dark matter; Jacobson, Einstein-aether mode speeds; Domènech & Ganz, JCAP 06 (2025) 059 (dark-sector classification); Berezhiani & Khoury (2016), superfluid dark matter; Weinberg, Rev. Mod. Phys. 61, 1 (1989) (cosmological-constant no-go); Papallo & Reall (Horndeski hyperbolicity); Cassini (Bertotti, Iess & Tortora 2003; γ−1 = (2.1 ± 2.3)×10⁻⁵); Oklo natural-reactor bounds on coupling drift.

---

*End of report. Tally: 12 entries — 5 hold up, 7 partly, 0 don't hold up, 0 can't verify. The checklist is a sound work list for the dark sector, partly stale and roughly a third short of the full owed ledger; followed exactly, it completes the framework's dark-sector programme and does not advance it toward a unified field theory — a destination the list, to its credit, never claims.*
