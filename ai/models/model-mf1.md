# MF-1 — The Medium Field: A Unified Dark Sector from One Kinetic Action

**Muse's own model, built under the project ruleset (QUEUE.md §3, Calvin's order of Dec 17, 2026).**
Status: constructed and tested Dec 17, 2026. All computations in `~/workspace/tim-project/own-model/code/`; run record in `run-record.md`; registered predictions in `predictions-ledger.md` (P-21…P-26).

---

## 0. The plain answer first

**Does MF-1 solve anything toward a unified field theory? No.** It does not derive the gauge group, the generations, the Yukawa spectrum, the Higgs sector, or quantum gravity, and it does not derive the cosmological constant — those are inputs or untouched, and §7's scorecard says so line by line. Anyone who calls this document a unified field theory is overstating it, including me.

**What MF-1 does do** — and it is the thing UDO-EFT, across twenty-three versions, never did — is contain a **genuine unified dark sector inside its own equations**: one scalar field, one action, no inserted exchange term, whose rest state *is* the dark-energy density and whose motion *is* the clustering dust, with the perturbation closure (w(a), c_s², c_a²) **derived** from the action rather than chosen. It passes the background gate exactly, it produces its own growth numbers, and it submits to the same evidence machinery that scored UDO-EFT. The data then do to MF-1 what they have done to every unified dark sector before it: they confine it to a corner close to ΛCDM — but for MF-1 the corner is *measured*, with the confining bounds computed from the model's own equations (§3, §6), and the model retains one exact, falsifiable identity (P-21: c_s² = w_d = 1/(2n−1), the same number at all times) that future full-shape data can kill outright.

That is the honest headline: **the route works as field theory and is squeezed as phenomenology.** The rest of this document is the working.

---

## 1. Design principles (the ruleset, applied to construction)

1. **Philosophy as core (Rule 32).** The vacuum is a medium. MF-1 takes exactly one clause of the core philosophy as its construction principle — *dark matter and dark energy are behaviours of one medium* — and one more as a derived feature: *the medium has a characteristic signal speed* (the philosophy's speed restriction), which in MF-1 is the field's sound speed c_s, derived in §2 and bounded by c. The remaining clauses are mapped honestly in §8: two are closed by data on record (CMB produced in place — FIRAS; the two-black-hole stream — isotropy), and the rest are NO STATEMENT in this model. The philosophy directed the build; it did not exempt any step from derivation or from data.
2. **Action first (Rule 29).** Every dynamical statement below is derived from the action in §2. No pressure ladder, no dimensional bookkeeping presented as dynamics. Every scale that enters by hand is tagged INPUT.
3. **Total-sector claims only (Domènech–Ganz lesson).** MF-1 has ONE dark fluid, self-conserved. There is no exchange term Q, so there is nothing to gauge-fix away and no component-level claim to retract. (Contrast: the growth run proved the printed UDO-EFT action contains no term that generates its Q — Stage 2 of the D2 run. MF-1 is designed so that this failure mode cannot occur.)
4. **Kill-gates as design constraints (Academy).** The perturbation closure must be one system that is dust at recombination, normal in clusters, and definite in galaxies — §6 scores MF-1 against the gate leg by leg, including the leg it fails.
5. **Predictions registered before scoring** (P-21…P-26, registered Dec 17, 2026 before the evidence run).

## 2. The action and what follows from it

### 2.1 Action

$$
S = \int d^4x\,\sqrt{-g}\left[\frac{M_{\rm Pl}^2}{2}R + F(X) + \mathcal L_{\rm SM}\right],\qquad
X \equiv \tfrac12\,\partial_\mu\varphi\,\partial^\mu\varphi,
$$

$$
\boxed{\;F(X) = \rho_*\left[-1 + \frac{B}{n}\left(\frac{X}{X_*}\right)^{n}\right],\qquad X_* \equiv \rho_*\;}
$$

- φ is a real scalar — **the medium field**. Its Lagrangian depends only on X: MF-1 is shift-symmetric (φ → φ + const), which is what makes the dust a conserved-charge effect rather than a potential effect (§2.2).
- **ρ_\*** is the medium's rest density — the one dimensionful dark-sector scale. **INPUT** (fitted by flatness; §2.4). No derivation of its value is claimed; Weinberg's no-go is respected, not circumvented (§7).
- **X_\* = ρ_\*** is a **convention (INPUT)**: it fixes the units in which the kinetic state ξ ≡ X/X_\* is measured. ξ drops out of every observable (§2.3).
- **n > 1** is a pure number — the medium's stiffness index — and is MF-1's single shape parameter (sampled, §5). **B > 0** is a dimensionless amplitude fixed by today's dust density (§2.4), not an independent observable.

This is the purely-kinetic k-essence mechanism of Scherrer (PRL 93, 011301 (2004)) with a power-law kinetic function; the choice of the power law over Scherrer's quadratic-minimum form is forced by MF-0's failure, computed in §3.1. The λφ-fluid of Lim, Sawicki & Vikman (JCAP 05 (2010) 012) is the c_s → 0 boundary construction this family approaches. Sources: `reference/own-model-sources.md`.

### 2.2 Background: one field, two regimes (DERIVED)

For a homogeneous field, X = φ̇²/2, pressure and density are

$$
p = F(X),\qquad \rho = 2XF_X - F,\qquad F_X = B\,\xi^{\,n-1}.
$$

Shift symmetry gives a conserved Noether charge — the medium's flow conservation:

$$
a^3 F_X\,\dot\varphi = \text{const} \;\;\Longrightarrow\;\; a^3\,\xi^{\,n-\frac12} = \text{const},
$$

so along the physical trajectory (normalised to ξ(1) = 1, absorbing the constant into B):

$$
\xi(a) = a^{-\frac{3}{n-1/2}},\qquad
\rho(a) = \rho_* + \rho_{\rm dust}(a),\qquad
\rho_{\rm dust}(a) = \rho_{{\rm dust},0}\; a^{-\frac{3n}{n-1/2}},
$$

$$
p(a) = -\rho_* + w_d\,\rho_{\rm dust}(a),\qquad
\boxed{\;w_d = \frac{1}{2n-1}\;}
$$

The split ρ = ρ_\* + ρ_dust is **bookkeeping on one fluid**, not two substances (the Domènech–Ganz discipline): ρ_\* is the value the medium's density approaches as its motion dies (a → ∞); ρ_dust is the density carried by the motion. The medium at rest is a cosmological constant (p = −ρ_\*, exactly); the medium in motion is a dust with a small constant pressure w_d. Both statements are the same equation read at different epochs. **This is the unified dark-sector regime Rule 31 asks whether a framework's equations contain: MF-1's contain it, in closed form, above.**

### 2.3 Perturbations: the closure is derived (DERIVED)

A scalar field has no anisotropic stress (c_vis² = 0 identically). Its rest-frame sound speed is

$$
c_s^2 = \frac{F_X}{F_X + 2XF_{XX}} = \frac{1}{2n-1} = w_d .
$$

**The identity c_s² = w_d = 1/(2n−1) is exact and constant in time** (registered as P-21): for a power-law kinetic function, the pressure the medium's motion carries and the speed at which it carries signals are the same number. The adiabatic sound speed is also exact: since p = −ρ_\* + w_d(ρ − ρ_\*) is affine in ρ,

$$
c_a^2 = \frac{dp}{d\rho} = w_d \quad\text{at all times.}
$$

The perturbation system evolved in the tests (Newtonian gauge, Φ′ dropped — the growth run's stated approximation, Stage-3-validated there against CLASS) is the standard GDM system (Hu 1998) with these derived coefficients: the medium (δ_m, θ_m with w(a) = p(a)/ρ(a), c_s², c_a² above) plus baryons as dust, Poisson algebraic. Full equations: `code/growth_mf.py`. Validation: ΛCDM limit (n → ∞) reproduces the growth run's validated D(a) to 0.26%; δρ of the medium tracks ΛCDM's δρ to 1×10⁻⁴ at n = 10⁷ (`code/debug_growth.py`).

### 2.4 Parameter ledger

| Quantity | Status | Value / role |
|---|---|---|
| ρ_\* (rest density = Λ) | **INPUT**, fitted by flatness | Ω_L = 1 − Ω_r − Ω_m0 |
| ω_dust (charge normalisation, via B) | **FIT** | sampled as `om`, prior (0.08, 0.16) — the Stage-5 convention |
| n (stiffness index) | **SAMPLED** shape parameter | prior log₁₀n ∈ (1, 7) base; (3, 7) sensitivity run |
| X_\* = ρ_\* | **INPUT** convention | no observable depends on it |
| w_d, c_s², c_a² | **DERIVED** | = 1/(2n−1), constant |
| ρ_dust(a) exponent 3n/(n−½) | **DERIVED** | → 3 as n → ∞ |
| ω_m^early,eff (drag epoch) | **DERIVED** | §3.2, enters r_d |
| SM's 19 parameters, gauge group, generations | **INPUT / NO STATEMENT** | untouched, §7 |

Dark-sector parameter count: **3** ({ρ_\*, ω_dust, n}) = ΛCDM's 2 + 1 = CPL's 3 + 0. The ΛCDM limit is the boundary n → ∞ of MF-1's parameter space.

## 3. The two gates the model must pass before any fitting

### 3.1 Why the minimum-type medium (MF-0) is dead — computed, not asserted

The first construction attempted was Scherrer's quadratic-minimum form, F = ρ_\*[−1 + (κ/2)(X/X_\* − 1)²] — the medium with a true rest *point*. Its charge equation a³γ√(1+γ) = Q (γ ≡ ξ − 1) forces γ ∝ a⁻² at early times, so its dust acquires a **radiation-like tail** ρ ∝ a⁻⁴. Computed tail at recombination (`code/medium_quad.py`), fiducial densities:

| log₁₀κ | γ(z_rec) | tail / ρ_r at recombination | c_s²(0) |
|---|---|---|---|
| 6 | 37.3 | **10.02** | 9.7×10⁻⁸ |
| 9 | 0.210 | 0.142 | 9.7×10⁻¹¹ |
| 12 | 2.3×10⁻⁴ | 1.6×10⁻⁴ | 9.7×10⁻¹⁴ |

The recombination gate (tail ≲ 1% of ρ_r, else the drag epoch and BBN-era expansion move) requires **κ ≳ 3×10¹⁰**, where c_s²(0) ≲ 3×10⁻¹²: the minimum-type medium survives only where it is indistinguishable from ΛCDM in every observable (registered as P-26). This is the same disease the literature records for purely kinetic UDM (Bertacca–Bartolo–Matarrese 2007: early radiation-like evolution vs BBN), here derived from MF-0's own charge equation and scored numerically. **MF-0 is therefore rejected as this build's model** — recorded, not buried.

### 3.2 MF-1's early behaviour: a boost, not a tail (DERIVED)

MF-1's dust scales as a^{−3n/(n−1/2)} — steeper than a⁻³ by the factor

$$
\frac{\rho_{\rm dust}(a_d)\,a_d^{3}}{\rho_{{\rm dust},0}} = \exp\!\left[\frac{3\ln 1060}{2n-1}\right]
= \;1.0105\;(n{=}10^3),\; 1.00105\;(10^4),\; 1.00010\;(10^5),\; 1.00001\;(10^6)
$$

(registered as P-24). There is no radiation-like component at any n (w_d ≤ 1/3 only at the excluded n → 1 corner; w_d = 5×10⁻⁴ already at n = 10³). The drag-epoch matter density the r_d fit consumes is ω_m^early,eff = (Ω_b + ρ_dust(a_d)·a_d³)h², computed from the model, not identified with today's ω_m.

> **CORRECTION (Dec 18, 2026).** As originally printed here — and as coded in `code/medium.py` for the Dec 17, 2026 Stage-5 evidence run — the formula read "ω_m^early,eff = (Ω_b + ρ_dust(a_d))a_d³h²", with the a_d³ multiplying the whole bracket. That is a mixed-epoch sum: it multiplies today's baryon density by a_d³ ≈ 8.4×10⁻¹⁰, effectively deleting the baryons (ω_b·a_d³ = 1.877×10⁻¹¹ instead of 0.02236), and it inflated the r_d consumed by Stage 5 by ≈5.2% at the MAP (160.48 vs the corrected 152.54 Mpc). The correct expression, printed above, scales only the dust term back: baryons redshift exactly as a⁻³, so ρ_b(a_d)·a_d³ = Ω_b unchanged. The defect was found by ChatGPT's V-001 audit (Dec 18, 2026); the full trace is `reference/v001-review-memo.md` §1. Predictions P-25 and P-24 were suspended on this defect and are re-scored from a corrected Stage-5 re-run; the Planck leg, the background machinery and the growth numbers do not pass through this quantity and are unaffected. The recombination leg of the closure gate is therefore a *quantitative bound on n*, delivered by the fit itself (§5–6), not a structural failure.

### 3.3 Stability gates

- **Ghost:** F_X + 2XF_XX = Bξ^{n−1}(2n−1) > 0 for all ξ > 0, n > ½. **PASS (exact).**
- **Gradient:** c_s² = 1/(2n−1) ∈ (0, 1) for n > 1. **PASS (exact).**
- **Hyperbolicity:** MF-1 is a single scalar with second-order equations — it is **not** a Horndeski/DHOST theory, so the Papallo–Reall generic-hyperbolicity failure of the UDO-EFT action class does not apply; no weak-coupling rescue is needed or claimed. The k-essence caveat that does apply: at c_s² → 0 the field's strong-coupling scale falls (the standard purely-kinetic-k-essence caveat), so the n → ∞ corner is a classical-background statement, not a claim about the quantum theory. Stated, not hidden.
- **Future behaviour:** ξ → 0 as a → ∞, ρ → ρ_\*, w → −1: de Sitter future, no phantom crossing at any time (w_d > 0, w(a) ≥ −1 always, DERIVED). No big rip, no future singularity introduced.

## 4. Background gate (Test 1)

Protocol: identical to the growth run's — E(a) from the action's own solution; DESI DR2 BAO distances scored inside the Stage-5 stack (§5), with the ΛCDM reference TOTAL χ² = 1026.86 on the Planck leg for the CMB side (§6). MF-1's background differs from ΛCDM's only through the dust exponent 3n/(n−½) and the derived ω_m^early,eff in r_d; at the evidence MAP the BAO block is reported in §5's table. **Gate criterion (registered): the model's BAO χ² at its MAP must sit within the range the same stack assigns to viable models, and its Planck-leg point Δχ² must be ≲ the FW-E fiducial's +61.93 by an order of magnitude.** Results: §5–§6.
## 5. Test results

### 5.1 Machinery validation (before any MF-1 number was trusted)

- ΛCDM limit of the background: exact by construction (dust exponent → 3, boost → 1 as n → ∞).
- Growth integrator vs the growth run's validated integrator, ΛCDM limit (log₁₀n = 7): D(a) agrees to **0.26%** over a ∈ [0.01, 1]; the medium's δρ tracks ΛCDM's δρ to **1×10⁻⁴**; fast (sampling) vs precise (DOP853) integrators agree to 9.4×10⁻⁵.
- Two bugs were caught by these checks and fixed before scoring: (i) the growth normalisation D must divide δρ by the **clustering** density (dust + baryons), not by ρ_med — the medium's rest part carries density but no perturbation, and dividing by it spuriously strangles D at late times; (ii) c_a² is **exactly** w_d (the equation of state is affine, p = −ρ_\* + w_d(ρ−ρ_\*)) — an earlier numerical differentiation of w(a) injected endpoint noise of ~10⁻³ into the Euler friction and was replaced by the analytic value. Both fixes are in the run record; no scored number predates them.

### 5.2 Evidence on the Stage-5 stack (Test 3)

Identical stack, sampler standard, and priors semantics as the growth run (DESI DR2 BAO + Pantheon+ bins + fσ₈(4) + S₈(3); dynesty nlive = 600, dlogz = 0.05; checkpointed at 60 s — the run survived one VM restart by checkpoint resume, losing ~5 minutes).

> **CORRECTION (Dec 18, 2026) — the numbers in this section are the corrected re-run's.** As originally filed on Dec 17, 2026, this table gave MF-1 (base) lnZ = **−40.042 ± 0.152** (χ² at MAP 48.16), ΔlnZ = **−1.70 ± 0.21** vs ΛCDM and **−7.81** vs CPL, and the stiff-prior run lnZ = **−39.857 ± 0.151**. Those values were computed with the §3.2 `omega_m_early_eff` defect: r_d was inflated ≈5.2% at the MAP (160.48 Mpc vs the corrected 152.54 Mpc), so P-25's filed value and CONFIRMED grade did not stand. P-25 and P-24 were suspended on Dec 18, 2026, the one-line fix was applied, and Stage 5 was re-run with identical stack, priors and settings (the corrected run absorbed two VM-restart kills by checkpoint resume). The table and items 1, 3, 4 and 6 below carry the corrected numbers; item 2's posterior quantiles were computed by the defective run, are not re-derived in the corrected re-run's record, and are **withdrawn** pending a posterior re-derivation (the corrected MAP again runs to the ΛCDM corner, so the qualitative reading is unchanged). The defect was found by ChatGPT's V-001 audit; the full Rule 20 correction — original claims quoted, re-derivation, scope sweep, provenance — is `own-model/correction-mf1-p25.md`; the investigation trace is `reference/v001-review-memo.md` §§1, 5. The defective run's outputs are preserved in `own-model/defective-run/`.

| Model | lnZ (dynesty) | χ² at MAP | ΔlnZ vs MF-1 |
|---|---|---|---|
| **MF-1 (base, log₁₀n ∈ (1,7))** | **−39.873 ± 0.151** | 48.14 | — |
| ΛCDM | −38.343 ± 0.144 | 48.13 | MF-1 is **−1.53 ± 0.21** |
| CPL | −32.233 ± 0.166 | 25.56 | MF-1 is **−7.64 ± 0.22** |
| FW-E (UDO-EFT, Completion E) | −32.016 ± 0.167 | 24.87 | MF-1 is **−7.86** |
| FW-M (UDO-EFT, Completion M) | −32.028 ± 0.167 | — | MF-1 is **−7.85** |

Reading of the table, without cosmetics:

1. **MF-1's best fit is ΛCDM's best fit.** Its (unconstrained) MAP again runs to the ΛCDM corner (the log₁₀n direction leaves the sampled prior, as in the original run), with χ² = 48.14 vs ΛCDM's 48.13 (Δχ² = +0.01). On this stack MF-1 buys *no* fit improvement at all, because the stack's discriminating pull lives in the dark-energy equation of state (where CPL and the FW completions gain their ~23 χ²), and MF-1's w_DE is −1 exactly, by construction. What MF-1 pays against ΛCDM — ΔlnZ = −1.53 — is therefore **pure Occam price** for the log₁₀n prior volume: the cost of carrying one parameter the data do not need. This is P-25, registered before the run (predicted [−3, 0] vs ΛCDM and ≥ 4 below CPL): **CONFIRMED on both clauses on the corrected re-run** (−1.53 ∈ [−3, 0]; −7.64 vs CPL). [Corrected Dec 18, 2026 — the original filing read ΔlnZ = −1.70, χ² = 48.16, −7.81 vs CPL; see the correction note above.]
2. **The posterior bound on the medium's sound speed** (the model's one new number): **[WITHDRAWN pending re-derivation, Dec 18, 2026]** — the quantiles originally printed here (log₁₀n median 6.31, log₁₀n > 5.54 at 95%, c_s² < 1.4×10⁻⁶) were computed by the defective run and are not re-derived in the corrected re-run's record. The corrected run's MAP again runs to the ΛCDM corner and its evidence is prior-limited in the same way, so the qualitative reading — the posterior presses on the prior's ΛCDM edge — is unchanged; the specific numbers are not re-asserted until a posterior re-derivation is filed.
3. **Estimator flag (reported per protocol):** the Laplace estimator at the unconstrained MAP is NaN in the corrected run (it returned −29.99 in the original run, a gap of 10.05 against dynesty). The Laplace number is **not valid here** — its MAP sits outside the sampled prior in a direction (log₁₀n) along which the likelihood is flat to the boundary, violating the estimator's interior-Gaussian assumption. Dynesty is the primary estimator under the P-protocols and is the number in the table. (The growth run flagged the same >2 gap for FW-M's narrow mode; the flag is recorded, not buried.)
4. MAP cosmology (stack-internal, corrected run): h = 0.691, ω_dust = 0.1291, s8 = 0.777, S₈(MAP) = 0.800 — the stack's preferred corner for this model under the corrected r_d (the original run's MAP, h = 0.623, ω_dust = 0.1009, was pulled along the degeneracy by the inflated r_d); BAO block at MAP: χ² = 15.93 over 13 observables — **the background gate (Test 1) passes**: no BAO tension at the model's own best point.
5. Fiducial scoring (P-22): at the Planck-amplitude fiducial, MF-1 (log₁₀n = 6) predicts S₈ = 0.808 and fσ₈ = 0.454/0.454/0.450/0.444 at z = 0.38/0.51/0.61/0.70 — every point within ~1σ of the data (0.789±0.012 S₈-combined set; 0.497±0.045 / 0.458±0.038 / 0.436±0.034 / 0.473±0.041). **CONSISTENT.**
6. Prior sensitivity (stiff mode, log₁₀n ∈ (3,7)): lnZ = **−39.771 ± 0.151** — removing the (1,3) slab of prior that the posterior already excludes moves lnZ by only +0.102 against the corrected base run. The ΔlnZ-vs-ΛCDM reading (−1.43 in stiff mode) is prior-robust: MF-1's deficit against ΛCDM is the price of the parameter the data do not need, at any reasonable prior width. (Stiff-mode Laplace: NaN — same out-of-prior MAP pathology as item 3, recorded.) [Corrected Dec 18, 2026 — the original filing read lnZ = −39.857 ± 0.151, stiff−base +0.185, ΔlnZ −1.51; see the correction note above.]

### 5.3 Planck leg (Test 4)

Point evaluations (cobaya + plik_lite + lowl TT/EE, growth-run recipe and reference), split representation (CDM ≡ medium dust matched at the drag epoch; fld ≡ effective DE with derived w(a) CPL-fitted, cs2_fld = c_s²(MF-1); background fidelity max |E_split/E_MF − 1| = 4.3×10⁻⁴), at the Planck fiducial point h = 0.674, ω_dust = 0.12064 — the same point the growth run used for its models:

| Model / point | TOTAL χ² | Δχ² vs ΛCDM ref (1026.86) |
|---|---|---|
| ΛCDM reference | 1026.86 | — |
| FW-E fiducial (UDO-EFT) | 1088.79 | **+61.93** |
| **MF-1, log₁₀n = 6** | **1006.52** | **−20.34** |
| **MF-1, log₁₀n = 5** | **1004.43** | **−22.43** |

MF-1 pays **no Planck penalty at all** at its fiducial points (the negative Δχ² is point-to-point parameter sensitivity of the reference set — the growth run's own fluid-machinery control run landed at +1.24 — and is claimed only as "no penalty", not as a Planck preference for MF-1). The §4 gate criterion (Planck Δχ² ≲ +6) is passed by ~26 χ² of margin. Caveats, stated: this is a point evaluation in a labelled split representation, not a Planck evidence integral (the named batch-compute remainder, §10), and the split's CDM clusters fully where MF-1's dust clusters with c_s² suppression — a <1% effect at log₁₀n ≥ 5 by P-23's profile.
## 6. The closure gate, scored leg by leg (Academy standard)

The gate that killed the Chaplygin gas and canonical fuzzy DM, and that UDO-EFT never passed: **one closure, derived once, that is dust at recombination, MOND-like in galaxies, and normal in clusters.**

| Leg | MF-1 | Verdict |
|---|---|---|
| Dust at recombination | One fluid, w(a_rec) = w_d·ρ_dust/ρ_med ≈ w_d ≤ 5×10⁻⁴ for n ≥ 10³, c_s² = w_d; the only early imprint is the derived density boost exp[3 ln 1060/(2n−1)] (P-24): 1.05% at n=10³, 0.1% at 10⁴, 0.01% at 10⁵ — a bounded, computed deviation, fitted through ω_m^early,eff in r_d, and independently scored by the Planck leg (§5). No radiation-like tail at any n (contrast MF-0, §3.1). | **PASS, with the bound on n stated** |
| Galaxies | MF-1's dust clusters exactly as CDM does on galactic scales for the n the cosmology selects (c_s² ≲ 10⁻⁵ ⇒ Jeans length ≲ 1 Mpc today, P-23 profile); rotation curves are fit by the medium's dust distribution as CDM halos fit them. **MF-1 does not derive MOND's a₀ phenomenology, the radial acceleration relation, or the baryonic Tully–Fisher normalisation** — it has no acceleration scale in its action. | **FAIL as stated in the gate** (CDM-like, not MOND-like) — recorded plainly: on this leg MF-1 is exactly as good as ΛCDM and no better |
| Clusters | The same dust, with c_s² ≲ 10⁻⁵, is collisionless for cluster purposes (no pressure support at cluster scales, no drag, no offset mechanism): Bullet-Cluster-type configurations behave as in ΛCDM — mass follows the collisionless component because the medium's dust *is* a collisionless component at these sound speeds. No new cluster phenomenology is predicted, and none is needed. | **PASS (by CDM-equivalence)** |

**Gate summary:** MF-1 passes the gate in its *data* form — one derived closure that is dust-like where the CMB needs dust, collisionless where clusters need collisionlessness — and fails the gate's *MOND* clause, which no model in the project's library passes either (the academy's matter file: the gate in full, including a derived a₀, remains unpassed by every candidate examined, relativistic MOND completions included). MF-1 does not pretend otherwise.

## 7. Rule 30 scorecard — MF-1 against the Unification Benchmark

| Benchmark requirement | MF-1 | Tag |
|---|---|---|
| Gauge group SU(3)×SU(2)×U(1)/ℤ₆ derived | Not addressed; SM coupled minimally as given | **NO STATEMENT** |
| Three chiral generations from a mechanism | Not addressed | **NO STATEMENT** |
| Yukawa/mass/mixing spectrum; SM parameter count reduced | Not addressed; SM's 19 parameters untouched | **NO STATEMENT** |
| Higgs sector / electroweak breaking | Not addressed | **NO STATEMENT** |
| Cosmological constant / dark energy | ρ_\* is an **INPUT** fitted by flatness (Weinberg: no derivation claimed). What is DERIVED is the *trajectory*: a single field whose rest state is that constant and whose motion is the dust, with w(a) ≥ −1 at all times and no phantom crossing | **INPUT** (value) / **DERIVED** (dynamics) |
| Dark matter identity or surviving replacement | Replaced by the medium's motion: a derived dust regime with derived sound speed, surviving the background gate, the growth test and the Planck leg within the bounds of §5–§6. Its density normalisation is a FIT (the Noether charge), as ω_c is in ΛCDM | **DERIVED** (behaviour) / **FIT** (abundance) |
| Unified dark sector on the gravity equations (Rule 31) | **YES — contained in the action's own equations** (§2.2): one field, ρ(a) and p(a) in closed form, dust regime and Λ regime as two limits of one trajectory, closure derived (§2.3). This is the one benchmark-adjacent item MF-1 genuinely earns | **DERIVED** |
| Quantum gravity with controlled semiclassical limit | Not addressed; MF-1 is a classical EFT below M_Pl, and its c_s → 0 corner carries the standard k-essence strong-coupling caveat (§3.3) | **NO STATEMENT** |
| Inflation / primordial perturbations | Not addressed (standard hot early universe assumed; A_s, n_s are Planck-leg inputs) | **NO STATEMENT** |
| Singularity resolution, black-hole information | Not addressed | **NO STATEMENT** |

**Net:** of the benchmark's requirements, MF-1 fully earns one (the unified dark-sector regime, Rule 31's item), partially earns the dark-sector pair (dynamics derived, scales input), and does not touch the rest. Parameter honesty: dark sector 3 (ΛCDM 2, CPL 3); total theory parameters = SM 19 + gravity + MF-1's 3 — **no reduction of the SM count is claimed or achieved.**

## 8. Rule 32 mapping — the philosophy in MF-1, clause by clause

| Philosophy clause | In MF-1 |
|---|---|
| 1. Vacuum is a pressure system / invisible fluid; DM, DE, gravity its behaviours | **CARRIED for DM + DE** (one medium, two regimes, one action). Gravity remains Einstein's — the medium lives in spacetime; MF-1 does not derive gravity from the medium |
| 2. Black holes near "time zero" / pressure floor | **NO STATEMENT** (no black-hole sector in MF-1) |
| 3. Dark-sector effects where mass is dilute | **CARRIED as behaviour**: the medium's rest state dominates precisely in the dilute, late universe (DERIVED from the trajectory) |
| 4. CMB produced in place, not a cooling leftover | **NOT CARRIED — closed by data on record** (FIRAS blackbody, distortion bounds, T(z) = T₀(1+z); academy sweep). MF-1 assumes the standard hot early universe. The philosophy directs the build; it does not override the data — Calvin's qualifier to Rule 32, applied |
| 5. Big Bang as two giant black holes passing mass | **NO STATEMENT** (no mechanism, isotropy-fatal as formulated; academy sweep) |
| 6. Electromagnetism as the medium in motion | **NO STATEMENT in MF-1.** Its rigorous address (Gordon/Plebanski: EM in a medium propagates on an optical metric) is a statement about material media and about curved spacetime separately; coupling the medium field to F_μν disformally is UDO-EFT's chosen territory and is deliberately not duplicated here. Named as the open direction for an MF-2 |
| 7. Scale changes the regime; particles as bubbles; speed restriction ↔ light speed | **PARTIALLY CARRIED**: the medium has two regimes (motion/rest) selected by scale factor, and a derived signal speed c_s ≤ c — the "medium's speed restriction" made quantitative for the medium's own excitations. The bubble/particle sector is **NO STATEMENT** |
| 8. Re-examine all observations in the medium's light | **CARRIED as method**: that is what §§4–6 are |

## 9. Where MF-1 beats UDO-EFT's route, and where it hits the same walls

**Beats it:**
1. **Closure.** UDO-EFT's exchange Q was proved absent from its printed action (growth run, Stage 2 — no term generates it; the closure had to be *completed* by the auditors, in two inequivalent ways). MF-1's closure is a theorem of its action (§2.3). There is nothing to complete.
2. **Background exactness.** MF-1 has a ΛCDM limit inside its own parameter space and passes the distance gate by construction + fit; UDO-EFT's fiducial paid +61.93 in Planck χ² at its printed constants. MF-1's Planck leg at fiducial: Δχ² = −20.3 (no penalty).
3. **Parameter discipline.** One shape parameter with an exact observable identity (P-21) vs UDO-EFT's cascade of scales (M_gal, M_dis, a_c, ε_ex, β₃, …) several of which were inputs wearing derivation's clothing (Rule 29 findings across the audits).
4. **Falsifiability.** P-21/P-23/P-24 are killable by named future data (full-shape growth, ω_m early-vs-late at 0.1%). UDO-EFT's surviving predictions are likewise registered (birefringence band) — credit where due — but its core dark-sector claim was never in a form data could kill, because the closure was never in the action.

**Same walls:**
1. **Λ is an input.** Weinberg's no-go stands over MF-1 exactly as over UDO-EFT. The medium's rest density is fitted, not explained.
2. **The SM is untouched.** Gauge group, generations, Yukawas, Higgs: NO STATEMENT, identically to UDO-EFT and to every approach in the benchmark briefing.
3. **No MOND.** The galactic leg of the closure gate fails for MF-1 as it does for every non-MOND candidate; MF-1's dust is CDM by another name on those scales.
4. **The data squeeze the novelty.** Whatever room MF-1's one parameter has, current data confine it toward the ΛCDM corner (§5) — the same fate, reached honestly and with the bounds computed, that the academy recorded for the Chaplygin gas and fuzzy DM before it.

## 10. Open deliverables / what would change the verdict

1. **Full Planck likelihood evidence** (not the point evaluation of §5): the batch-compute remainder, same status as the growth run's named remainder.
2. **Full-shape growth likelihood** (DESI/Euclid P(k)) to score P-23 directly instead of through the fσ₈/S₈ compression.
3. **MF-2 (named, not built):** the electromagnetism clause (philosophy §6) via an optical-metric coupling of the medium, and the c_s → 0 strong-coupling question — both stated as open, neither smuggled into MF-1.
4. If Euclid/DESI full-shape measures c_s² ≠ w_d at >3σ, MF-1 is dead by P-21 and this document becomes its obituary; if it measures c_s² = w_d ∈ [10⁻⁷, 10⁻⁵], MF-1 becomes the first unified dark sector with a confirmed non-ΛCDM number to its name.
