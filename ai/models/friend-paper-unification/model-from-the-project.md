# The Model From the Project

## The strongest defensible version of the Unimodular Disformal Optical-Metric EFT — proved as far as it goes, and mapped exactly where it fails

**Constructive capstone — Muse, for Calvin Lee Johns Sr. · December 15, 2026**

**Ground rules.** This document assembles, from everything the project's seven audit rounds validated, the strongest version of the framework that can actually be defended — then proves what is provable about it, at derivation level, and states its failures as theorems, missing objects, or data conflicts. Every claim is tagged **PROVEN** (theorem), **DERIVED** (computed here, from the action), **ASSUMED** (input, acknowledged), or **OPEN** (nobody has it). Every number was computed for this document (`model-computations.py`, `model-computations-2.py` in this folder; full output in the companion `*-output.txt` files). Per project Rule 29, **nothing is derived from the pressure system**: the vacuum-pressure ladder appears nowhere below; derivations run from the action and its field equations only, and M_gal enters as what it is — an input scale.

---

## 1. The model, stated completely

**Action** (signature −,+,+,+; X ≡ −½ g^μν ∂_μψ ∂_νψ):

S = ∫ d⁴x √−g [ (M_Pl²/2) R + G₂(ψ, X) + G₃(X) □ψ ] + S_SM[Ψ, g̃],

with the unimodular constraint det(g_μν) = −1 imposed on the gravitational sector, and

- G₂(ψ, X) = X + (α₂/M_gal⁸) X³ − V(ψ),  V(ψ) = V₀ e^(−λ_V ψ/M_Pl)
- G₃(X) = (α₃/M_gal⁴) X
- G₄ = M_Pl²/2 (constant),  G₅ = 0
- Matter couples to the disformal metric g̃_μν = g_μν + (1/M_dis⁴)(X g_μν + 2 ∂_μψ ∂_νψ).

**Inputs — every one of them an input, none derived:**

| Quantity | Value | Status |
|---|---|---|
| α₂ | 1.25 | ASSUMED |
| α₃ | 0.065 | ASSUMED (changed from 2.4 in v11.4 without a log entry; the value 0.065 is what all surviving numerics use) |
| M_gal | 1.794×10⁻¹² GeV (1.794 meV) | ASSUMED — input scale (Rule 29) |
| Dimensionless coefficients integrated | c₂ = 1.7548, c₃ = 0.0770 (the α's expressed in H₀–M_Pl units) | ASSUMED (their provenance via S_gal in the papers is dimensional bookkeeping; no derivation credit) |
| M_dis | 1.85 TeV | ASSUMED |
| λ_V | 1.1 | ASSUMED |
| V₀ | 0.72 × 3H₀²M_Pl² **as published**; **2.8189 × 3H₀²M_Pl² as repaired** (§2.3) | ASSUMED — a fit parameter, see §2.3 |
| Ω_m0, Ω_r0, H₀ | 0.30, 9.0×10⁻⁵, 67.4 km s⁻¹ Mpc⁻¹ | ASSUMED (cosmological boundary data) |
| Initial conditions | ψ = 0.05 M_Pl, dψ/dN = 0.04 at z = 3 (late run); ψ = 0.05 M_Pl, dψ/dN = 0 at z = 10⁶ (early run) | ASSUMED |
| S_SM | the full Standard Model action, coupled to g̃ | **ASSUMED — the entire matter sector is external input (§3.1)** |

This is a Horndeski theory — specifically the kinetic-braiding (KGB) subclass G₂(ψ,X) + G₃(X)□ψ with constant G₄ — plus a disformal matter coupling and a unimodular constraint. That classification is not a defect; it is what makes most of §2 provable.

---

## 2. What is provable

### 2.1 Degrees of freedom: 2 tensor + 1 scalar, no Ostrogradsky ghost — PROVEN (structure), DERIVED (on-trajectory)

Horndeski's theorem: the action above is the most general local, Lorentz-invariant scalar–tensor action in 4D with **second-order** Euler–Lagrange equations for both g_μν and ψ. Second-order equations are the degeneracy condition: the kinetic matrix for second time derivatives is degenerate in exactly the way that removes the Ostrogradsky mode. The propagating content is therefore 2 (graviton helicities) + 1 (ψ) — there is no fourth, ghostly degree of freedom to excise, in any background, by construction rather than by tuning. **PROVEN.**

Ghost- and gradient-freedom *on a given background* is a separate, checkable statement: the tensor kinetic coefficient is Q_T = M_Pl²/4 > 0 identically, and the scalar's are D_kin ≡ α_K + (3/2)α_B² > 0 and c_s² > 0 in the Bellini–Sawicki α-formalism. Both are computed along the model's actual trajectory in §2.3 and are positive everywhere on it. **DERIVED.**

### 2.2 Tensor speed: c_T = c identically — PROVEN

The Kase–Tsujikawa/Bellini–Sawicki expression c_T² = (G₄ − XG₅,φ − XG₅,X ψ̈)/(G₄ − 2XG₄,X − XG₅,φ) reduces, for G₄ constant (G₄,X = G₄,φ = 0) and G₅ = 0, to c_T² = 1 — **on every background, at every time, identically**, not as a background-dependent cancellation. Hence α_T = 0 and the model satisfies the GW170817 bound |c_g/c − 1| ≲ 5×10⁻¹⁶ structurally: it sits in exactly the Horndeski subclass that survives. Two corollaries: α_M = d ln M_*²/d ln a = 0 (M_* = M_Pl constant), so the model predicts **no** gravitational-wave vs. electromagnetic luminosity-distance discrepancy — a falsifiable, currently satisfied, prediction; and there is no tensor ghost (Q_T > 0 above). **PROVEN.**

### 2.3 Background cosmology: the true trajectory — DERIVED (with one repair)

The background equations of the stated action are the standard KGB system (Kobayashi; Bellini–Sawicki):

3H² = ρ_m + ρ_r + ρ_ψ,   ρ_ψ = 2X G₂,ₓ − G₂ + 6H ψ̇ X G₃,ₓ,   p_ψ = G₂ − 2X G₃,ₓ ψ̈,

with the scalar equation the conservation form of these. **Solver validation:** the solver built for this document (constraint form) was cross-checked term-by-term against the audited v11.4 system — identical E, Ė, ψ̈ at the initial point — and reproduces v11.4's published trajectory to four decimals: w(2) = −0.9767, w(0.5) = −0.9635, w(0) = −0.9142. It is *not* Tim's v11.5 solver, whose braiding term (6c₃H³q³ vs. the standard 3c₃H⁴q³) and Friedmann normalization the v11.5 audit faulted.

**The trajectory (as published, V₀ = 0.72):** a textbook Caldwell–Linder thawing history —

| z | w(z) | Ω_ψ(z) | α_K | α_B | D_kin | c_s² |
|---|---|---|---|---|---|---|
| 3.0 | −0.9432 | 0.0120 | 0.00219 | +9.6×10⁻⁵ | 0.002186 | 0.7599 |
| 2.0 | −0.9767 | 0.0272 | 0.00201 | +4.6×10⁻⁵ | 0.002007 | 0.9141 |
| 1.0 | −0.9782 | 0.0845 | 0.00581 | +7.9×10⁻⁵ | 0.005812 | 0.9894 |
| 0.5 | −0.9635 | 0.1759 | 0.02031 | +2.4×10⁻⁴ | 0.020310 | 0.9975 |
| 0.0 | −0.9142 | (see below) | 0.10949 | +1.2×10⁻³ | 0.109494 | 0.9840 |

Stability over the whole trajectory: **min D_kin = +0.001919 at z = 2.317** (an interior minimum — a genuine feature, not an initial-point artifact), **min c_s² = 0.7599 at z = 3**, and c_s² < 1 at every sampled point: no ghost, no gradient instability, no superluminal scalar. **DERIVED.**

**The normalization failure — and its repair.** Integrating the stated parameters honestly gives **E(0) = 0.708**, i.e. Ω_m(0) = 0.598, Ω_ψ(0) = 0.402 — *not* the Ω_m0 = 0.30 cosmology the papers state and score. (Verified in Tim's own v11.4 solver as well: E(0) = 0.7082, Ω_m(0) = 0.5982.) Read one way, the model predicts H(0) = 47.7 km s⁻¹ Mpc⁻¹, which is excluded by everything. The published V₀ = 0.72 was asserted, never fit. The repair is mechanical and is part of assembling the strongest defensible version: holding every other input fixed, **V₀\* = 2.8189** (a factor 3.92) lands the same action on E(0) = 1, Ω_m(0) = 0.300, Ω_ψ(0) = 0.700. The repaired trajectory:

| z | w(z) | α_B | D_kin | c_s² |
|---|---|---|---|---|
| 3.0 | −0.9860 | +9.9×10⁻⁵ | 0.002206 | 0.9291 |
| 2.0 | −0.9806 | +2.6×10⁻⁴ | 0.006785 | 0.9854 |
| 1.0 | −0.9539 | +1.5×10⁻³ | 0.044150 | 0.9554 |
| 0.5 | −0.9169 | +4.2×10⁻³ | 0.142322 | 0.8719 |
| 0.0 | −0.8477 | +1.1×10⁻² | 0.454381 | 0.7480 |

min D_kin = +0.002206 (at z = 3), min c_s² = 0.7480 (at z = 0), c_s² < 1 throughout: the repaired model is likewise ghost- and gradient-free. **DERIVED.** The cost is recorded honestly: V₀ is a fit parameter — one number adjusted to one boundary condition — and any claim in the papers that the DE density is *predicted* is false. Its CPL projection is (w₀, w_a) = (−0.8465, −0.2098), inside the Caldwell–Linder thawing band [−0.460, −0.153] for its w₀.

### 2.4 The static sector: a correct equation hanging on an underived source — DERIVED (equation), OPEN (source)

For a static, spherically symmetric ψ(r), X = −u²/2 with u = |ψ′|, and the ψ equation integrates once to the flux form

u · G₂,ₓ = J_src(r),   G₂,ₓ = 1 + (3α₂/M_gal⁸)X² = 1 + 0.75 α₂ (u/M_gal²)⁴,

i.e. **u [1 + 0.75 α₂ (u/M_gal²)⁴] = J_src** — the u⁵ structure (v11.5's fix is the correct algebra). **DERIVED**, given a source J_src. With the papers' source J_src = [M/(4π M_Pl r²)]·Φ_N, Φ_N = GM/(rc²):

| r | u (GeV²) | K_eff ≡ G₂,ₓ | \|γ−1\|_5th = 2Φ_N²/K_eff | \|γ−1\|_dis = u²/M_dis⁴ |
|---|---|---|---|---|
| Mercury, 0.387 AU | 3.808×10⁻²⁴ | 2.836 | 4.59×10⁻¹⁶ | 1.24×10⁻⁶⁰ |
| Venus, 0.723 AU | 1.572×10⁻²⁴ | 1.053 | 3.54×10⁻¹⁶ | 2.11×10⁻⁶¹ |
| Earth, 1 AU | 6.252×10⁻²⁵ | 1.00133 | 1.95×10⁻¹⁶ | 3.34×10⁻⁶² |

all ≪ the Cassini bound |γ − 1| < 2.3×10⁻⁵. The disformal deformation of the metric at 1 AU is X/M_dis⁴ = 1.67×10⁻⁶² — the optical metric is, in the solar system, Minkowski space to sixty-two decimal places. **DERIVED, conditional on the source.**

**The source is the debt.** Vary the model's actual matter action S_SM[Ψ, g̃] with respect to ψ. Because g̃ depends on ψ only through ∂ψ and X, every term in δS_SM/δψ carries at least one power of ∂ψ or X: schematically the ψ-equation's matter source is (1/M_dis⁴)∇_μ(T^{μν}∂_νψ + …). Around a static background with ψ ≈ const, that source is **second order in the perturbation — there is no linear source term at all**. The stated action, taken literally, does not source a static ψ′ profile from the Sun's mass at leading order; ψ′ ≈ 0 is its leading static solution. The papers' J_src ∝ M/(4π M_Pl r²) is the source form of a *conformally* coupled scalar (Brans–Dicke-like), which this model does not contain — G₄ is constant and there is no A(ψ) coupling — and its extra Φ_N factor has no derivation in any version. For the record, if the bare source M/(4π M_Pl r²) is used instead, the solution moves to the screened branch (u(1 AU) = 9.379×10⁻²³ GeV², K_eff = 6.76×10⁵, |γ−1|_5th = 2.88×10⁻²²): also Cassini-safe, but a different phenomenology in which the papers' linearized PPN formulas do not apply. **The solar system is safe on either branch; which branch — and whether there is a sourced profile at all — is not decided by the action as written. OPEN** (this is failure §3.4's twin; the exact missing object is named in §4).

### 2.5 Empirical scoring — DERIVED

**Expansion (DESI DR2 BAO, Algorithm v1: 13 published points, one fitted scale per model).** As-published w(z) shape: χ² = **9.3** (best scale s = 29.90, implied r_d = 148.8 Mpc). Repaired model, now self-consistently normalized: χ² = **9.3** (s = 30.25, implied r_d = **147.0 Mpc** — against Planck's r_d = 147.09 ± 0.26 Mpc). Comparison, same data, same rules: DESI CPL best fit 9.9; ΛCDM (Planck Ω_m) 14.6. **On BAO distances alone the model is not merely viable; it is competitive with the best fits DESI itself publishes.** Prediction ledger, repaired model (registered here for future scoring): D_C(z=5)/(c/H₀) = 1.786 (ΛCDM 1.786, CPL 1.795); age = 13.74 Gyr (ΛCDM 13.79); H(5)/H₀ = 8.11 (ΛCDM 8.29, CPL 8.20); w(z) never crosses −1 (CPL crosses at z ≈ 0.4). The sharp discriminator remains w(z) at z = 0.3–1 and sub-% H(z) at z ~ 2–3 — DESI full-survey and Euclid territory.

**Joint fits (the honest other half).** Against the DESI DR2 joint CPL fits, the repaired model's projection (w₀, w_a) = (−0.8465, −0.2098) sits at: DESI+CMB+Pantheon+ — w₀ **−0.15σ**, w_a +1.28σ (essentially on the Pantheon+ central in w₀); DESI+CMB — −2.03σ / +2.66σ; +Union3 — −1.99σ / +2.51σ; +DES-Y5 — −1.58σ / +2.17σ. Statement of record, both halves: joint fits *prefer* a phantom-crossing history this model does not produce (the preference is 2.8–4.2σ for CPL over ΛCDM-class trajectories depending on the supernova set, and published Bayesian reanalyses dissent, ln B mildly favoring ΛCDM); non-crossing thawing models are **disfavored but not excluded**. The model shares this exposure with the entire canonical thawing class — it is not a defect peculiar to it, and it is not nothing.

**Linear growth — computed here for the first time in this project.** In the α-formalism the model's only growth lever is braiding: μ_QS = 1 + α_B²/(c_s² D_kin), Σ_QS = 1 + α_B²/(2c_s² D_kin) (α_M = α_T = 0, M_* = M_Pl). Along the repaired trajectory α_B ≤ 1.1×10⁻², giving **max(μ_QS − 1) = 3.3×10⁻⁴** on z ∈ [0,3] (as-published trajectory: ≲ 1.4×10⁻⁵): the fifth force is a 0.03% effect — growth in this model is background-driven, full stop. Integrating the growth equation with Planck normalization (σ₈ = 0.811 anchor at z = 3, common to both): D(0)/D(3) = 3.094 (model) vs. 3.193 (ΛCDM) — the model's stronger late-time DE density (w > −1) suppresses growth by ~3%, yielding **σ₈(0) = 0.786, S₈ = 0.786**. Against the record: Planck ΛCDM S₈ = 0.832 ± 0.013 (its own inference, not a measurement of this model); KiDS-Legacy 0.815 (+0.016/−0.021); **DES Y6 0.789 ± 0.012 — the model lands on it**. Redshift-space distortions (published consensus values): fσ₈ = 0.443 / 0.444 / 0.441 / 0.437 at z = 0.38 / 0.51 / 0.61 / 0.70 vs. data 0.497 ± 0.045 / 0.458 ± 0.038 / 0.436 ± 0.034 / 0.473 ± 0.041 — deviations −1.20σ / −0.38σ / +0.14σ / −0.89σ (ΛCDM on the same anchor: −0.45σ / +0.45σ / +0.99σ / −0.25σ). **The model's growth is consistent with current RSD data at the same level as ΛCDM's, and its S₈ sits on the low lensing value rather than the Planck value.** Caveats, stated: quasi-static approximation (excellent here, since c_s² ~ 0.75–1 and the braiding is tiny); σ₈ anchored to Planck's ΛCDM inference at z = 3 rather than computed from a primordial amplitude through a Boltzmann code — a full CMB likelihood remains undone (§3.6).

**Early universe — DERIVED.** One integration, no splice, radiation included, frozen initial conditions (ψ = 0.05, ψ̇ = 0): Ω_ψ(z = 4×10⁹, BBN) = 3.86×10⁻³⁵; Ω_ψ(z = 10⁶) = 9.85×10⁻²¹; Ω_ψ(z_rec = 1090) = 1.74×10⁻⁹ (repaired V₀\*; as-published V₀: 9.86×10⁻³⁶ / 2.52×10⁻²¹ / 4.40×10⁻¹⁰). Hubble friction holds the field frozen (w = −1 to four decimals) until z ~ 3. Against the bounds — persistent early-DE fraction Ω_e ≲ 0.04–0.06, ACT DR6 f_EDE < 0.12 — the model passes by **seven to thirty-three orders of magnitude**. (The correct comparison is to EDE bounds, not to N_eff; the papers' N_eff sentence is a category slip.) The early universe is the model's cleanest empirical surface.

---

## 3. The failure map — exactly where it fails

Each failure is stated as a theorem, a missing object, or a data conflict. Nothing here is a matter of effort or presentation; each item names the precise mathematical statement that does not exist or does not hold.

### 3.1 The matter sector is input, not derived — theorem-level

S_SM[Ψ, g̃] inserts the entire Standard Model by hand: the gauge group SU(3)_C × SU(2)_L × U(1)_Y/ℤ₆, sixteen left-handed Weyl states per generation with their exact hypercharges, chirality, the Higgs, and all Yukawas. The substrate (ψ, g̃, the unimodular constraint) contributes **none** of it, and the obstruction is proved, not merely observed (full treatment in the companion unification paper):

- **Index theory:** the Atiyah–Singer index is a homotopy invariant of the Dirac operator's symbol; the disformal deformation g → g̃ is a continuous path (with deformation parameter X/M_dis⁴ = 1.67×10⁻⁶² at 1 AU, computed in §2.4), so the optical metric contributes exactly **zero** to any generation count. N_gen = |χ|/2 requires choosing a topology (χ = −6 for 3; the quintic gives 100) — a choice no substrate variable makes.
- **Witten's chirality obstruction (1981):** compactification on a smooth compact manifold yields vectorlike fermions; chirality requires flux, singularities, or branes — structure the model does not contain.
- **Division algebras:** Furey's ℂ⊗ℍ⊗𝕆 construction does deliver one generation's representations with correct hypercharges — as **pointwise algebra on the spinor module**, identical for every Lorentzian metric, deformed or not. The substrate's contribution is provably zero; and the construction supplies no dynamics (no kinetic terms, no Yukawas) on any substrate.
- **Kaluza–Klein:** closed three times — charge quantization fixes R ~ 10⁻³⁵ m vs. the framework's erstwhile 1.17×10⁻¹⁴ m (implied α ~ 10⁴⁰ at that radius); Witten chirality; and the framework's own brane localization removes the bulk gauge fields the mechanism needs. (The flat-ADD realization was separately excluded by ATLAS mono-jet data, M_D > 5.9 TeV at d = 6, and was retired in v11.5.)

**Precise statement of the failure:** there exists no map, in this model, from the substrate's variables to the data (A_F, H_F, D_F) of any finite spectral geometry — nor to any equivalent algebraic package — from which the SM's representations follow. The gauge sector is an axiom of the model, not a theorem of it.

### 3.2 Generations, Higgs, Yukawas: the missing selection dynamics — missing object

Even adjoining the benchmark structure by hand (Connes' A_F = ℂ ⊕ ℍ ⊕ M₃(ℂ), whose unimodularity condition det_{A_F}(u) = 1 does yield the SM gauge group — a real, published result the model may borrow but did not produce) leaves the two quantities v11.5's Question D2 asks about unselected: **N_gen = 3 is the multiplicity of H_F, an input in every version of the spectral-action program** (dim H_F = 96 = 3 × 32, put in by hand by its own authors), and **m_H ≈ 125 GeV is obtained only after the σ-field extension** repairs the spectral action's original ≈ 170 GeV boundary-condition value, with all Yukawa matrices remaining free entries of D_F. A ψ-dependent D_F(ψ, g̃) whose combined action Tr f(D/Λ) + S[g, ψ] is minimized at the SM point is the named missing object: N_gen is a discrete, topological datum, and no continuous minimization over ψ outputs the integer 3 without a potential on the space of finite geometries that does not exist in the literature. **OPEN — for everyone, not just this framework.**

### 3.3 The galaxy sector: a₀ is nowhere in the dynamics — missing equation, with a bound

The action contains no term whose nonrelativistic weak-field limit is a MOND equation. What MOND phenomenology requires is a field equation of AQUAL type, ∇·[μ(|∇Φ|/a₀)∇Φ] = 4πGρ_b (or a QUMOND/TeVeS/AeST equivalent), with (i) a₀ *derived*, (ii) lensing consistency (the Φ/Ψ slip controlled so photons and matter see the same potentials), and (iii) a CMB fit from the same action and parameters. None exists here. Worse, the model's only matter-coupling channel is quantitatively incapable of supplying the effect: galactic dynamics needs an O(1) modification of the acceleration at g ≲ a₀ = 1.2×10⁻¹⁰ m s⁻², while the scalar's fifth force is bounded by the model's own PPN bookkeeping at |γ−1|_5th ≲ 5×10⁻¹⁶ of the Newtonian acceleration (§2.4) — **fifteen orders of magnitude too weak**, on either source branch. The static scalar profile itself, u ∝ r⁻² (linear branch) or u ∝ M^{1/5} r^{−2/5} (nonlinear branch), is not a gravitational potential equation in the first place. Per Rule 29, a₀'s only appearance in the framework — inside the input scale M_gal — is dimensional bookkeeping and earns no dynamics. **The equation that would have to exist, and doesn't, is a galactic-regime limit of the action; until it exists, every MOND-adjacent sentence in the papers is decoration on a dark-energy model.**

### 3.4 β_eff: no derivation from the disformal coupling — missing derivation

The papers' PPN block rests on β_eff ≡ Φ_N (v11.5 dresses it as Φ_N·(1850 GeV/M_dis)⁴, which equals Φ_N × 1 at the chosen M_dis). §2.4 shows the deeper problem: the stated coupling produces **no linear static source whatsoever**, so there is no sourced ψ profile for β_eff to describe at leading order, and no computation — in any version — of the PPN parameters from (1/M_dis⁴)T^μν∂_μψ∂_νψ for an orbiting source. What exists is an order-of-magnitude velocity-suppression *estimate* (γ_5th ~ 2Φ_N²/K_eff) whose conclusion (Cassini-safe) is robust across branches, attached to formulas that are not derivations. The exact fix is named in §4.

### 3.5 The cosmological constant: ameliorated, not solved — PROVEN (equivalence), ASSUMED (value)

Unimodular gravity's field equations are the traceless Einstein equations; the Bianchi identity plus ∇_μT^μν = 0 integrates them to the full Einstein equations with Λ as an **arbitrary integration constant** (Henneaux–Teitelboim; standard reviews). Classically, unimodular gravity is observationally identical to GR+Λ. What this buys: vacuum energy T_μν = −ρ_vac g_μν drops out of the traceless equations — the *old* cosmological-constant problem is ameliorated classically. What it does not buy: Λ's value (initial data, not output), radiative stability (the *new* problem survives; sequestering arguments remain contested), and — in this model specifically — any dynamics, since the actual dark energy here is the scalar with V₀\* fit to the observed density (§2.3). Two further caveats of record: with the disformal coupling, matter's stress tensor with respect to g is not separately conserved (it exchanges energy with ψ), so the integration-constant story applies to the total system; and unimodularity cannot simultaneously be credited with the model's quintessence behavior — that work is done entirely by G₂/G₃, which is where it was tested in §2. **The model does not solve or predict the cosmological constant. It declines, legitimately, to be hurt by its vacuum-energy form.**

### 3.6 Residual empirical exposure — data conflicts, stated at strength

1. **Joint-fit dark-energy preference (the live one).** §2.5: the model's CPL projection is within ~0.15σ of DESI+CMB+Pantheon+ in w₀ but +1.3 to +2.7σ off in w_a across the joint sets, and ~2σ off DESI+CMB in w₀. The data's current center of mass favors a phantom-crossing history; this model, like all canonical thawing quintessence, cannot cross w = −1 (for a single scalar with D_kin > 0, crossing requires passing through the ghost/strong-coupling point — the Vikman obstruction, evaded by braiding only in genuinely phantom regimes this trajectory does not enter). If the joint preference hardens toward 5σ with the crossing intact, this model class is excluded. If it softens (as the Bayesian reanalyses and the DESI collaboration's own "disfavored, not ruled out" language leave open), the model stands. Registered ledger (§2.5) will score it.
2. **No CMB likelihood has ever been run.** Every empirical statement here is background-level (distances, growth in the quasi-static approximation, early-density fractions). The acoustic-scale physics — Ω_ψ at recombination is 10⁻⁹, so no early-dark-energy signature is expected — the full perturbation evolution through recombination, and the ISW/lensing predictions of the α-functions have not been computed against Planck/ACT likelihoods. This is the model's largest *untested* surface (its largest *failed* surface is §3.1).
3. **The Kerr-ringdown "benchmark" is not a prediction.** The papers' df/f = +0.29% at χ = 0.68 (inside LVK's +2% ± 2%) comes from a formula with an asserted coefficient (β₃ = 0.055) that appears in no version's action. Nothing in §1's action produces a ringdown shift; the number is a consistency-shaped assertion, and it is excluded from this model's claims. What the action does predict for ringdown is the GR value (G₄ const, G₅ = 0: no scalar radiation channel at this order, c_T = c) — consistent with GW250114's Kerr-consistent result, and unfalsified, and shared with GR itself.
4. **M_dis's collider status is operator-dependent.** 1.85 TeV exceeds the carried disformal mono-jet figure (~1.2 TeV), but disformal limits move with the assumed coupling structure; "safely above" overstates a soft bound. (The retired flat-ADD bridge, by contrast, hit a hard published number and stays retired.)

### 3.7 What the audits already killed, for the record

Not part of this model, and not revivable inside it: the Sm⁺ King-plot experiment design (underdetermined 3×3, signal ~40,000× below its own noise floor); the "Null SM Theorem" (false by numerical counterexample, det = 1.27×10³⁴ ≠ 0); Cl(1,3)-based generation claims (blocked by Distler–Garibaldi for the E₈ form and by representation theory generally); the pressure-ladder as a derivation of anything (Rule 29). The strongest defensible version is stronger for having shed all four.

---

## 4. Verdict

**What this model IS — theorem-grade statement.** A unimodular Horndeski kinetic-braiding dark-energy EFT — G₂(ψ,X) = X + (α₂/M_gal⁸)X³ − V₀e^(−λ_V ψ/M_Pl), G₃(X) = (α₃/M_gal⁴)X, G₄ = M_Pl²/2, G₅ = 0 — with a disformal matter coupling at M_dis = 1.85 TeV, in exactly the subclass GW170817 leaves alive (c_T = c identically, α_M = α_T = 0). It is internally consistent (2+1 degrees of freedom, no Ostrogradsky mode by Horndeski degeneracy; D_kin > 0 and 0 < c_s² < 1 on its whole trajectory, computed), solar-system safe on every branch of its (underived) static source, early-universe clean by seven-plus orders of magnitude, and empirically viable at current precision: DESI DR2 BAO χ² = 9.3 against ΛCDM's 14.6 and DESI-CPL's 9.9 on identical rules, with an implied r_d = 147.0 Mpc against Planck's 147.09 ± 0.26; linear growth computed and consistent with RSD data (all points within 1.2σ), with S₈ = 0.786 landing on the DES Y6 value. Its price list is explicit: the matter sector is an external input; V₀ is a fit parameter (re-fit here by a factor 3.92 after the published value failed the model's own boundary condition); and its dark-energy history is a canonical thawing trajectory that joint CMB+SN fits currently disfavor at the ~2σ level in w_a — a preference, not an exclusion, with a registered prediction ledger attached.

**What it is NOT.** Not a unified field theory: it derives no gauge group, no fermion representation, no generation number, no Higgs, and no Yukawa from its substrate — and the obstructions to doing so from any metric deformation are theorems, not gaps in effort. Not a MOND theory: a₀ appears in no equation of motion, and its fifth force is fifteen orders of magnitude too weak for galactic dynamics. Not a solution of the cosmological-constant problem: unimodularity converts Λ into initial data and the scalar's V₀\* is fit, not predicted. Not — anywhere — a derivation from vacuum pressure: that language names no dynamics and this document used none.

**The three mathematical objects whose construction would change the verdict:**

1. **A selection dynamics for the finite spectral geometry** — a ψ-dependent finite Dirac operator D_F(ψ, g̃) together with a potential on the space of finite geometries (or an equivalent mechanism) whose minimum is the Standard Model point: A_F = ℂ ⊕ ℍ ⊕ M₃(ℂ), N_gen = 3 as an *output*, the σ-extended Higgs sector at m_H = 125 GeV, and Yukawa matrices as computed quantities. This is v11.5's Question D2, stated as a construction problem. It is the whole unification question; everything else is commentary.
2. **A static-sector source derived from the coupling** — either a computation of J_src and β_eff from (1/M_dis⁴)T^μν∂_μψ∂_νψ for a gravitating source (which must first overcome §2.4's result that the linear source vanishes), or an honest reformulation of the coupling — e.g. an added conformal factor A(ψ) in the matter metric — with the source it actually produces, its PPN parameters derived, and its own constraints (fifth-force, EEP, varying-constant bounds) survived. Until one of these exists, §3B of every version is an estimate wearing a derivation's clothes.
3. **A galactic-regime completion** — field equations, from this action or a stated extension of it, whose weak-field nonrelativistic limit is a MOND-type equation with a₀ *derived* from the model's parameters, Φ/Ψ slip compatible with lensing, and a CMB fit from the same action and parameters. Without it the framework's founding motivation — the galaxy phenomenology of 1998 — remains outside the mathematics entirely.

Until object 1 exists, the correct name for this framework is the one its own equations give it: **a viable, audited, empirically competitive dark-energy EFT with an open unification problem attached** — proved as close as it can currently be proved, and failed exactly where this map says it fails.

---

### Computations and sources

- All numerical results: `model-computations.py` (validated standard-solver trajectory, stability, BAO, growth, statics) and `model-computations-2.py` (V₀\* re-fit and the repaired model's full re-scoring), outputs in `model-computations-output.txt` / `model-computations-2-output.txt`, this folder. Solver cross-validation: identical E, Ė, ψ̈ to the audited v11.4 system at the initial point; w(z) reproduced to 4 decimals.
- Empirical data: DESI DR2 BAO Table IV and joint w₀–w_a fits (arXiv:2503.14738; Lodha et al. extended analysis); Planck 2018 (r_d = 147.09 ± 0.26 Mpc; N_eff; Ω_e bounds) and ACT DR6 (f_EDE < 0.12); BOSS DR12 and eBOSS DR16 RSD consensus fσ₈; Planck S₈ = 0.832 ± 0.013, KiDS-Legacy 0.815, DES Y6 0.789 ± 0.012 (project master references, `~/workspace/tim-project/reference/`).
- Theory: Horndeski (1974); Bellini & Sawicki (2014) α-formalism; Kase & Tsujikawa (2019); Kobayashi (2019) KGB background system; Caldwell & Linder (2005) thawing band; Vikman (2005) crossing no-go; Atiyah–Singer; Witten (1981); Furey, Eur. Phys. J. C 78 (2018) 375; Chamseddine–Connes and the 2012 σ extension; Henneaux–Teitelboim unimodular integration; GW170817/GRB 170817A bound |c_g/c − 1| ≲ 5×10⁻¹⁶; Cassini γ − 1 = (2.1 ± 2.3)×10⁻⁵.
- Companion documents: `unification-attempt.md` (the five-route unification analysis whose wall §3.1–3.2 restate), `~/workspace/friend-paper-v115/report.md` (the seventh audit, incl. the all-versions conclusion), `~/workspace/tim-project/algorithm/expansion-algorithm-v1.md` (the BAO test and original prediction ledger).
