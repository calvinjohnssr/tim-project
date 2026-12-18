# Stage 2 — The δQ Derivation: What the Action Gives, What It Cannot, and the Two Completions That Remain

*D2 growth run, derivation document. Governing texts: the repaired framework (`repaired-udo-eft.md`, repairs R1–R10), v4 (`v4.md`), the v21.9 abstract (where the exchange law is printed), the deeper pass §5, academy-01 §§3–5, Rules 29/30/31. Sign convention fixed once and used throughout: the condensate's continuity equation reads ρ̇_A + 3Hρ_A = +Q (conformal-time form: ρ_A′ + 3ℋρ_A = aQ), so the abstract's law has **Q < 0** — A loses energy to ψ, whose equation carries −Q.*

---

## 1. The question Stage 2 actually poses

The abstract prints a *background* exchange law,

$$
\rho_A(a) \;=\; \rho_{A,\mathrm{CMB}}\; a^{-3}\, \exp\!\big[-\varepsilon_{\rm ex}\big(1 - e^{-u}\big)\big],
\qquad u \equiv (a/a_c)^3,\quad \varepsilon_{\rm ex} = 0.08,\quad a_c = 0.676,
$$

equivalently Q = −3Hρ_A ε_ex u e^{−u} (v3-verified: the printed ρ_A(a) solves the stated system to 4×10⁻¹⁰). A Boltzmann code needs the *perturbed* system: δQ and the momentum-transfer structure. Workstream D's readiness verdict flagged that the background law does not determine them. This document derives what can be derived, proves what cannot, and defines the completions that get scored. The headline is a negative result with a constructive remainder:

> **The stated action contains no term that generates Q. δQ is therefore not derivable from the action as printed — not because the derivation is hard, but because the object to be varied is absent. What the action *does* fix is everything else in the perturbation system (A's intrinsic closure: δp_A = 0, c_{s,A}² = 0, π_A = 0), and what covariance plus the background law then leave open is exactly one discrete choice — the frame of the transfer four-vector — plus one closure that the law's own form forces. The two resulting completions are implemented and scored; their split is the declared Stage-2 systematic.**

## 2. Why the action cannot source Q (the derivation that closes the question)

The v4 dark sector, as repaired, is: Einstein–Hilbert (unimodular) gravity; a canonical thawing scalar ψ (intrinsic trajectory represented by the v11.6/Model-v2 CPL fit, w_ψ(a) = −0.850 − 0.198(1−a), c_{s,ψ}² = 1); and the unit-norm timelike vector A^μ with Einstein-aether kinetic terms at the R6 point,

$$
c_{13} \equiv c_1 + c_3 = 0, \qquad c_2 = 0, \qquad 0 < c_{14} \equiv c_1 + c_4 < 2,
$$

plus the higher-derivative regulator ℒ_reg and matter on the optical metric. Three facts, each established in the project record, combine:

1. **The aether's own FLRW stress vanishes at the operating point.** The only background invariant of ∇A on FLRW is ∇_μA^μ = 3H; the aether's background stress-energy is ∝ c₁₂₃H² with c₁₂₃ = c₁+c₂+c₃ = c₁₃ + c₂ = 0 at R6 (repair §2.4). The aether gravitates at background level *not at all* in the repaired theory.
2. **ρ_A is not the aether's stress-energy.** The a⁻³ component with ω_A,stiff = 0.11944 is, by the repair's own declaration, *inserted*: no term in the stated action sources it. In the Domènech–Ganz classification (deeper pass §4) it is the constraint (mimetic) dust — an integration constant of the unit-norm sector. An integration constant has no Lagrangian density to vary, hence no perturbations of its own beyond those of the metric and the constraint, and *a fortiori* no interaction term.
3. **No A–ψ coupling in the printed action transfers background energy.** The candidate lowest-order couplings and their fates:
   - *F(ψ)·K_A* (coupling function on the aether kinetic scalar): K_A|_FLRW ∝ c₁₂₃H² = 0 at R6 — generates no background transfer at the operating point. Dead within the repaired theory's own coefficient choice.
   - *V_int(ψ)·(A^μA_μ)*: the constraint fixes A^μA_μ = −1 identically, so this is a function of ψ alone — a correction to V(ψ), not an interaction.
   - *Disformal/portal couplings printed in the handbook* (ℒ_int of v21.x, the λ_Hσ portal): these couple ψ to the *matter/Higgs* sector and to the optical metric, not to the condensate density; none has ρ_A as an argument, because ρ_A is not a field in the action (fact 2).

Therefore: **Q, as a functional of the action's variables, does not exist.** The abstract's exchange law is a phenomenological closure imposed on the background, exactly as its absence from the handbook's CLASS implementation (v21.3 report §6) already indicated. Any document claiming to "derive δQ from the UDO-EFT action" without first adding a generating term would be deriving from bookkeeping — Rule 29's prohibited move, applied to perturbations.

## 3. What a generating term would fix (and why it is new structure)

For completeness, the minimal generating term: regard the dust as a matter sector of particles with ψ-dependent mass, ρ_A = m(ψ)·n, ṅ + 3Hn = 0. Then

$$
Q \;=\; \frac{d\ln m}{d\psi}\,\dot\psi\,\rho_A ,
$$

the standard conformal-coupling form (Amendola 2000). Along any background trajectory this can reproduce the printed Q(a) — by *choosing* m(ψ(a)) ∝ exp(∫Q/(ρ_Aψ̇)dψ) — which is precisely the problem: the background law constrains one function of one variable along the trajectory and leaves the completion's perturbation content (δQ ⊃ terms in δψ, δψ̇) dependent on the off-trajectory behaviour of m(ψ). This "Completion C" is a *different theory* from the printed one (it adds a matter sector and a coupling function the papers never state), and §6 bounds its scored-scale effects rather than scoring it. The scored completions are the two that require no new fields: the covariant completions of the effective two-fluid system (A intrinsic dust + ψ) that the printed framework, read at face value, actually defines.

## 4. The covariant completion problem, solved at fluid level

Impose: (i) total conservation, ∇_ν(T_A^{μν} + T_ψ^{μν}) = 0, with ∇_νT_A^{μν} = +Q^μ = −∇_νT_ψ^{μν}; (ii) A's intrinsic character from the action — dust: T_A^{μν} = ρ_A u_A^μ u_A^ν, p_A ≡ 0, hence δp_A = 0, c_{s,A}² = 0, π_A = 0 (the last two are R6 outputs, repair §2.6); (iii) ψ a canonical scalar, c_{s,ψ}² = 1, perturbations smooth on sub-horizon scales; (iv) the background scalar Q(a) as printed. Write the transfer four-vector as Q^μ = 𝒬·u^μ_(frame) with 𝒬 a scalar, 𝒬|_bg = Q.

**The closure is forced by the law's own form.** Define the per-particle conversion rate Γ(a) ≡ −Q/ρ_A = 3H ε_ex u e^{−u} ≥ 0. The printed law specifies Γ as a function of *time alone* (through a and H). Perturbing 𝒬 = −Γρ_A with Γ a background clock gives, in either frame's decomposition,

$$
\delta\mathcal{Q} \;=\; \mathcal{Q}\,\delta_A
\qquad\Longrightarrow\qquad
\frac{a}{\rho_A}\big(\delta\mathcal{Q} - \mathcal{Q}\delta_A\big) = 0,
$$

so the perturbed continuity equation for A is **source-free in both completions**:

$$
\delta_A' \;=\; -\theta_A + 3\Phi' 
\qquad\text{(Newtonian gauge, conformal time).}
$$

Any other δQ (e.g. δ𝒬 ∝ δ_ψ) is not a completion of the printed law but of a different law (one whose rate depends on field values, §3). This is the same closure CLASS's decaying-CDM species uses (Γ = const there); the abstract's law is a decaying-dust law with a time-dependent rate, and its perturbation closure is inherited, not chosen.

**The frame is not forced.** The Euler equation is where the completions split. Projecting ∇_νT_A^{μν} = 𝒬 u^μ_(frame) orthogonal to u_A:

- **Completion E — transfer along A's own flow, 𝒬^μ ∥ u_A^μ.** The momentum carried away per unit time is A's own momentum at A's own velocity; A's velocity is unchanged by the transfer. The Euler equation is the geodesic dust equation:
  $$
  \theta_A' \;=\; -\mathcal{H}\theta_A + k^2\Phi .
  $$
  Together with the source-free continuity equation and the modified background (ρ_A(a), ℋ(a)), **Completion E's perturbation system is exactly CDM's** — a fact the Stage-1 CLASS fork exploits (background patch only).
- **Completion M — transfer along ψ's flow, 𝒬^μ ∥ u_ψ^μ.** The shed four-momentum is carried at ψ's velocity. Non-relativistic bookkeeping (momentum density p_A = ρ_A v_A; A sheds mass-energy at rate |𝒬| carried at v_ψ): v̇_A = (|𝒬|/ρ_A)(v_A − v_ψ) — a *rocket* term, anti-drag for energy loss (Q < 0): shedding four-momentum along a slower flow speeds the remainder up, exactly as a rocket accelerating by ejecting mass backwards. Covariantly:
  $$
  \theta_A' \;=\; -\mathcal{H}\theta_A + k^2\Phi \;-\; \mathcal{H}\,q\,\big(\theta_A - \theta_\psi\big),
  \qquad q \equiv \frac{Q}{H\rho_A} = -3\varepsilon_{\rm ex} u e^{-u} \;\in\; [-0.0883,\,0].
  $$
  With θ_ψ ≈ 0 on scored scales (canonical field, c_s² = 1: θ_ψ/θ_A ~ (ℋ/k)²), the term is −ℋqθ_A = +ℋ|q|θ_A: since θ_A < 0 for infall, this *deepens* infall — growth is **enhanced** relative to E, by an amount set by |q| ≤ 0.088 in the friction coefficient, concentrated at a ≈ a_c. (Sign cross-checked against the coupled-quintessence literature: energy flowing *into* dust along the DE flow drags dust toward the DE velocity; energy flowing *out of* dust along the DE flow must, by the same 4-momentum bookkeeping, do the opposite. The two limits and total momentum conservation against ψ's mirror equation fix the sign uniquely.)

**What is thereby settled and what is not.** Settled by the action + covariance: δp_A, c_{s,A}², π_A, the continuity equation, the δQ closure, the background. Not settled: the frame of 𝒬^μ — because the printed framework has no 𝒬^μ. E and M are the two canonical points of the remaining one-parameter family (frame velocity interpolating between u_A and u_ψ); they are carried as a declared systematic, both implemented, both scored, per Amendment (1)'s fallback clause. This is the honest terminus of "derive δQ from the action": the action fixes everything except the one object it never contained.

## 5. The effective-GDM formulation is not a third completion (formulation sensitivity G)

The deeper pass placed the condensate at a GDM address with w_A(a) = ε_ex u e^{−u} — the *effective* equation of state of the density law. Treating A as a separately-conserved GDM fluid with that w(a) and the Hu closure (academy-01 §3.1) is a *different system*, not a completion of this one: the Hu closure is derived for a component whose stress-energy is separately conserved, so it re-expresses part of the background transfer as a non-adiabatic pressure perturbation δp_A = ρ̇_A c_{a,A}²θ_A/k² (c_{a,A}² = w_A − ẇ_A/(3ℋ(1+w_A))) and adds a +3ℋw_Aδ_A term to the continuity equation — i.e. it books the same physics twice, once in w(a) and once in the closure, and its δ_A is the contrast of a differently-defined background. The action-faithful statement is δp_A = 0 (§4). The run nevertheless integrates the G system and reports it as **formulation sensitivity**: at the fiducial point it gives σ₈ = 0.860 against E's 0.807 and M's 0.819 — a +5% excursion *outside* the E–M bracket, attributable to the +3ℋw_Aδ_A bookkeeping term (the background dilution re-entering the perturbation). Any future fit of this framework through a GDM-parametrized Boltzmann code will inherit that bias unless the code implements the interacting system; this is now a documented, quantified hazard, with the diagnosis attached.

## 6. Completion C (ψ-dependent mass): bounded, not scored

Completion C (§3) shares M's drag structure in the δψ → 0 limit and adds δQ sources ∝ δψ, δψ̇. For a canonical ψ, δψ on sub-horizon scales is suppressed by (ℋ/k)² relative to the matter perturbations; at the scored scales (fσ₈ at k_eff ~ 0.05–0.2 h Mpc⁻¹, z ≤ 2.33; σ₈'s window peaking at k ~ 0.1–0.3 h Mpc⁻¹) the correction to δ_A's growth is ≲ (ℋ/k)²·|q| ≲ 10⁻³ of the E–M split. Its unsuppressed arena is horizon-scale ISW, which the scored dataset does not isolate (the Planck leg of Stage 5 is evaluated for Completion E, whose large-scale behaviour C approaches only through the ψ-sector terms the fork's fld treatment already approximates). C is therefore reported as bounded by the E–M bracket on all scored observables, and unscored. If a future version of the framework prints the generating term of §3, C becomes *the* completion and E/M retire — the derivation above is the template it would be checked against.

## 7. Stability: the doom factor, read in the right representation

The fluid-representation doom factor for the ψ sector, d ≡ Q/(3ℋρ_ψ(1+w_ψ^int)), evaluated on the fiducial trajectory (script: `fiducial_growth.py`):

| a | 0.20 | 0.30 | 0.40 | 0.50 | 0.676 | 0.80 | 1.00 |
|---|---|---|---|---|---|---|---|
| d | +11.4 | −7.1 | −2.2 | −1.1 | −0.35 | −0.14 | −0.02 |

The large early values are the known fluid-variable artifact: d's denominator vanishes where ψ's *intrinsic* CPL trajectory crosses w = −1 (a ≈ 0.242), and fluid perturbation variables (δ_ψ, θ_ψ ∝ (1+w_ψ)⁻¹ structures) are singular there — while the canonical field's own perturbation equation (in δψ) is regular across the crossing. At every epoch where the transfer is appreciable in absolute terms (a ≥ 0.5, |Q|/(3ℋ) ≥ 0.02), |d| ≤ 1.1 and falling. Consequences, stated as implementation law for this project: (i) the scored system treats ψ as a smooth field-represented component — no doom channel exists in it; (ii) any future implementation that represents ψ as a *fluid* in a Boltzmann code will hit the a ≈ 0.24 pole and must use field variables or a PPF-style regularisation there; (iii) the A subsystem itself is marginally hyperbolic throughout (c_{s,A}² = 0: gravitational growth, no gradient instability, no acoustic blow-up), and the pre-integration checker for the fork verifies c_{s,A}² ≥ 0 over the sampled volume (it is identically 0 at R6).

A second fiducial-point pathology belongs in this section: with w₀ + wₐ = −1.048 < −1, the sourced ψ continuity equation integrated backward drives ρ_ψ negative below a ≈ 0.0104 (forward-shooting integration agrees: ρ_ψ(10⁻³) = −0.41 in Ω units). The printed exchange law and the v11.6 CPL ψ trajectory are therefore *mutually inconsistent as a global background*: ψ's extrapolated past density is too small to have supplied the energy A later loses to it. The dynamical impact is nil (ψ's fraction where negative is ≲10⁻⁶ of ρ_tot; H(a) is affected at <10⁻⁵), and Stage 5's sampler treats the region transparently (the background solver carries the signed density; the CLASS table is cut at a = 0.03 where ρ_ψ > 0). But as a statement about the framework it is a genuine finding: global consistency of the printed system requires w₀ + wₐ ≥ −1 or an exchange law that switches off earlier than u ∝ a³. It is recorded in the verdict memo as an owed repair on the framework's side, not a numerical inconvenience on ours.

## 8. The scored systems (as implemented)

Newtonian gauge, conformal time, Φ′ dropped in the continuity equations (validated against CLASS to <0.01% on D(z) and fσ₈(z) at the Stage-3 gate — the approximation is inside solver precision for every scored observable), ψ smooth, baryons uncoupled dust:

$$
\delta_A' = -\theta_A, \qquad
\theta_A' = -\mathcal{H}\theta_A + k^2\Phi \;+\; \begin{cases} 0 & \text{(E)} \\ -\mathcal{H}q\,(\theta_A - \theta_\psi),\ \theta_\psi \equiv 0 & \text{(M)} \end{cases}
$$

$$
\delta_b' = -\theta_b, \qquad \theta_b' = -\mathcal{H}\theta_b + k^2\Phi, \qquad
k^2\Phi = -\tfrac{3}{2}\mathcal{H}^2\,\frac{\rho_A\delta_A + \rho_b\delta_b}{\rho_{\rm tot}},
$$

with ρ_A(a) the printed law, ρ_ψ(a) from the sourced continuity equation (§1 of `backgrounds.py` docstring), q = −3ε_ex u e^{−u}. Initial conditions at a = 0.01 on the common adiabatic growing mode (justified: ε_ex u e^{−u} ~ 10⁻⁷ and Ω_ψ ~ 10⁻⁹ there — the coupled attractor *is* the standard one at that epoch; IC-sensitivity verified at the Stage-3 gate, D stable to 10⁻⁵ under a_ini ∈ [0.005, 0.02]).

**Stage-2 verdict.** δQ is underdetermined by the printed action for a proved reason (no generating term; ρ_A is constraint dust). The derivation fixes the closure (δ𝒬 = 𝒬δ_A), the intrinsic perturbation content (δp_A = c_{s,A}² = π_A = 0), and reduces the remaining freedom to the transfer frame. Completions E and M are implemented and scored as a declared systematic; C is bounded; G is diagnosed as a formulation artifact with a +5% σ₈ bias at the fiducial point. Amendment (1) is satisfied in its fallback form, with the reason for the fallback derived, not asserted.
