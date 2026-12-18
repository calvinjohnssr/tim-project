# The Model From the Project — v2

## The strongest defensible version of the Unimodular Disformal Optical-Metric EFT, reworked against all eleven papers and the project's PhD-level reference library — proved as far as it goes, and mapped exactly where it fails

**Constructive capstone v2 — Muse, for Calvin Lee Johns Sr. · December 15, 2026**

**What changed from v1, and why.** This rework folds in four things v1 did not have: (1) Tim's **v11.6**, the current state of his series — the first version whose verifier runs verbatim and whose solver is built on the standard equations; his independent closure fit (v₀ = 2.817791) and this project's (V₀\* = 2.8189) now agree to 0.04%, and §2.3 records that convergence. (2) The project's **PhD-level reference library** (six studies, `~/workspace/tim-project/reference/`), which corrects one of v1's claims outright, qualifies two more, and updates the empirical landscape. (3) **Rule 31** (Calvin, Dec 15, 2026): no unified-field assessment without examining the unified dark-sector equations — the generalized Chaplygin gas, its evasions, mimetic gravity, and coupled quintessence — on their merits. A new §3.3 does that at derivation level and then answers the decisive question for *this* action: whether a unified dark-sector regime exists inside it. It does not, and §3.3 proves why from the structure of G₂. (4) **Algorithm v2** (`~/workspace/tim-project/algorithm/expansion-algorithm-v2.md`), which replaces v1's BAO-only score with a four-dataset score (BAO + CMB distance priors + Pantheon+ supernovae + fσ₈) with Ω_m floating; §2.5 reports it.

**A correction, in the open, per project rules.** V1 §3.1 stated that the division-algebra program "delivers one generation's representations" and that three generations are derived by no one. That is **out of date, and v2 withdraws it**. Furey & Hughes (Phys. Lett. B **865** (2025) 139473; arXiv:2409.17948) construct **three** generations at representation level from triality triples in ℂ⊗ℍ⊗𝕆. §3.2 gives the corrected statement and what it changes — and what it does not: no Lagrangian, dynamics, masses, or mixings exist in that program yet, and the third generation's identification is recent and still being absorbed by the community. The correction is also owed to Tim in the next send; it is recorded here first.

**Ground rules (unchanged).** Every claim is tagged **PROVEN** (theorem), **DERIVED** (computed from the action, computation file cited), **ASSUMED** (input, acknowledged), or **OPEN** (nobody has it). Per Rule 29, **nothing is derived from the pressure system**: M_gal enters as an input scale, and no pressure-ladder argument appears anywhere below. Per Rule 30, the model's standing against the unification benchmark (`~/workspace/tim-project/reference/missing-from-unified-field-theory.md`) is stated up front, in §1.1, and the verdict in §5 is scored against it.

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
| α₃ | 0.065 | ASSUMED (changed from 2.4 in v11.4 without a log entry at the time; logged from v11.5 on; the value 0.065 is what all surviving numerics use) |
| M_gal | 1.794×10⁻¹² GeV (1.794 meV) | ASSUMED — input scale (Rule 29) |
| Dimensionless coefficients integrated | c₂ = 1.7548, c₃ = 0.0770 (the α's expressed in H₀–M_Pl units) | ASSUMED (their provenance via S_gal in the papers is dimensional bookkeeping; no derivation credit) |
| M_dis | 1.85 TeV | ASSUMED |
| λ_V | 1.1 | ASSUMED |
| V₀ | 0.72 × 3H₀²M_Pl² as originally published — **fails closure** (§2.3); **2.8189 × 3H₀²M_Pl² as repaired** | ASSUMED — a fit parameter, see §2.3 |
| Ω_m0, Ω_r0, H₀ | 0.30, 9.0×10⁻⁵, 67.4 km s⁻¹ Mpc⁻¹ (Ω_m floats in Algorithm v2's scoring; 0.30 is the model's stated value) | ASSUMED (cosmological boundary data) |
| Initial conditions | ψ = 0.05 M_Pl, dψ/dN = 0.04 at z = 3 (late run); ψ = 0.05 M_Pl, dψ/dN = 0 at z = 10⁶ (early run) | ASSUMED |
| S_SM | the full Standard Model action, coupled to g̃ | **ASSUMED — the entire matter sector is external input (§3.1)** |

This is a Horndeski theory — specifically the kinetic-braiding (KGB) subclass G₂(ψ,X) + G₃(X)□ψ with constant G₄ — plus a disformal matter coupling and a unimodular constraint. That classification is not a defect; it is what makes most of §2 provable.

### 1.1 The Rule 30 benchmark, stated up front

Against the eight missing objects of a unified field theory (reference study, same folder tree), this model:

- **DERIVES:** a consistent, stable (background and linear level — §2.1's caveat), empirically competitive dark-energy dynamics from a stated action; c_T = c identically; a background-driven growth suppression landing at S₈ = 0.786; early-universe cleanliness by 7–33 orders of magnitude.
- **INPUTS:** the entire Standard Model (gauge group, representations, chirality, Higgs, Yukawas); the generation number; M_gal, M_dis, α₂, α₃, λ_V; V₀ by fit; all cosmological boundary data.
- **DOES NOT TOUCH:** the selection of the internal geometry or of N_gen; any dimensionless constant of nature; the identity of dark matter (external cold dark matter is assumed, and §3.3 proves the action cannot replace it); galactic dynamics (a₀ appears in no equation of motion); the value of the cosmological constant; quantum gravity.

That table is the honest one-line summary of everything below: **a dark-energy EFT with an open unification problem attached.**

---

## 2. What is provable

### 2.1 Degrees of freedom: 2 tensor + 1 scalar, no Ostrogradsky ghost — PROVEN (structure), DERIVED (on-trajectory), with a well-posedness caveat that is new in v2

Horndeski's theorem: the action above is the most general local, Lorentz-invariant scalar–tensor action in 4D with **second-order** Euler–Lagrange equations for both g_μν and ψ. Second-order equations are the degeneracy condition: the kinetic matrix for second time derivatives is degenerate in exactly the way that removes the Ostrogradsky mode. The propagating content is therefore 2 (graviton helicities) + 1 (ψ) — there is no fourth, ghostly degree of freedom to excise, in any background, by construction rather than by tuning. **PROVEN.**

Ghost- and gradient-freedom *on a given background* is a separate, checkable statement: the tensor kinetic coefficient is Q_T = M_Pl²/4 > 0 identically, and the scalar's are D_kin ≡ α_K + (3/2)α_B² > 0 and c_s² > 0 in the Bellini–Sawicki α-formalism. Both are computed along the model's actual trajectory in §2.3 and are positive everywhere on it. **DERIVED.**

**The caveat (PhD reference, math-physics).** Everything above is a statement about the *linearized* theory on smooth backgrounds. The **nonlinear initial-value problem** for generic Horndeski theories is in worse shape than the folklore suggests: Papallo & Reall (2017) showed that generic Horndeski theories are only **weakly hyperbolic** in generalized harmonic gauge — strong hyperbolicity there survives only in the restricted sector G₃ = G₄,X = G₅ = 0, which this model is *not* in (G₃ ≠ 0 is its braiding). Kovács & Reall (2020) recovered strong hyperbolicity in modified harmonic gauges, but only in the **weak-coupling regime**; whether the full nonlinear evolution of a braiding model stays well-posed at strong coupling, and on generic (non-cosmological) backgrounds, is **OPEN**, with numerical evidence of hyperbolicity loss in parts of Horndeski space. Consequence for this document, stated plainly: **every stability claim in §2 is a background/linear-level claim — exactly the level at which the model was tested, and the level at which all its empirical scoring lives — and no claim is made, here or anywhere in the project, about the model's nonlinear strong-field evolution.** A model that is linearly stable on its cosmology and unproven as a nonlinear PDE system is the normal state of scalar–tensor gravity in 2026; it is recorded so that "stable" is never read as more than it is.

### 2.2 Tensor speed: c_T = c identically — PROVEN

The Kase–Tsujikawa/Bellini–Sawicki expression c_T² = (G₄ − XG₅,φ − XG₅,X ψ̈)/(G₄ − 2XG₄,X − XG₅,φ) reduces, for G₄ constant (G₄,X = G₄,φ = 0) and G₅ = 0, to c_T² = 1 — **on every background, at every time, identically**, not as a background-dependent cancellation. Hence α_T = 0 and the model satisfies the GW170817 bound |c_g/c − 1| ≲ 5×10⁻¹⁶ structurally: it sits in exactly the Horndeski subclass that survives. Two corollaries: α_M = d ln M_*²/d ln a = 0 (M_* = M_Pl constant), so the model predicts **no** gravitational-wave vs. electromagnetic luminosity-distance discrepancy — a falsifiable, currently satisfied, prediction; and there is no tensor ghost (Q_T > 0 above). **PROVEN.**

### 2.3 Background cosmology: the true trajectory — DERIVED (with one repair, now independently converged)

The background equations of the stated action are the standard KGB system (Kobayashi; Bellini–Sawicki):

3H² = ρ_m + ρ_r + ρ_ψ,   ρ_ψ = 2X G₂,ₓ − G₂ + 6H ψ̇ X G₃,ₓ,   p_ψ = G₂ − 2X G₃,ₓ ψ̈,

with the scalar equation the conservation form of these. **Solver validation:** the solver built for this project (constraint form; `model-computations.py`) was cross-checked term-by-term against the audited v11.4 system — identical E, Ė, ψ̈ at the initial point — and reproduces v11.4's published trajectory to four decimals. Algorithm v2 adds the PhD-standard cross-check: every E(z) used in scoring is computed two independent ways (ODE solver vs. quadrature of w(z)); the project solver agrees with its own w(z) quadrature to **max |ΔE/E| = 5.5×10⁻⁷** on z ∈ [0.25, 3], and Tim's v11.6 solver agrees with his w(z) quadrature to 5.7×10⁻⁴ (his printed output precision). **DERIVED.**

**The trajectory (as published, V₀ = 0.72):** a textbook Caldwell–Linder thawing history —

| z | w(z) | Ω_ψ(z) | α_K | α_B | D_kin | c_s² |
|---|---|---|---|---|---|---|
| 3.0 | −0.9432 | 0.0120 | 0.00219 | +9.6×10⁻⁵ | 0.002186 | 0.7599 |
| 2.0 | −0.9767 | 0.0272 | 0.00201 | +4.6×10⁻⁵ | 0.002007 | 0.9141 |
| 1.0 | −0.9782 | 0.0845 | 0.00581 | +7.9×10⁻⁵ | 0.005812 | 0.9894 |
| 0.5 | −0.9635 | 0.1759 | 0.02031 | +2.4×10⁻⁴ | 0.020310 | 0.9975 |
| 0.0 | −0.9142 | (see below) | 0.10949 | +1.2×10⁻³ | 0.109494 | 0.9840 |

Stability over the whole trajectory: **min D_kin = +0.001919 at z = 2.317** (an interior minimum — a genuine feature, not an initial-point artifact), **min c_s² = 0.7599 at z = 3**, and c_s² < 1 at every sampled point: no ghost, no gradient instability, no superluminal scalar — at background/linear level, per §2.1's caveat. **DERIVED.**

**The normalization failure — its repair, and the v11.6 convergence.** Integrating the stated parameters honestly gives **E(0) = 0.708**, i.e. Ω_m(0) = 0.598 — *not* the Ω_m0 = 0.30 cosmology the papers state and score. (Verified in Tim's own v11.4 solver as well: E(0) = 0.7082.) The published V₀ = 0.72 was asserted, never fit. The repair is mechanical: holding every other input fixed, **V₀\* = 2.8189** (a factor 3.92) lands the same action on E(0) = 1, Ω_m(0) = 0.300, Ω_ψ(0) = 0.700 (`model-computations-2.py`). In v11.6, Tim's rebuilt solver performs the same closure independently, by Brent root-find, and lands on **v₀ = 2.817791** — the same number to 0.04%, from a different code, by a different method. That is the project's cleanest two-route agreement, and it cuts both ways: the repair is confirmed, and so is the fact that **V₀ is a fit parameter — one number adjusted to one boundary condition — in both his papers and this model. Any claim that the dark-energy density is *predicted* is false, in every version.** The repaired trajectory:

| z | w(z) | α_B | D_kin | c_s² |
|---|---|---|---|---|
| 3.0 | −0.9860 | +9.9×10⁻⁵ | 0.002206 | 0.9291 |
| 2.0 | −0.9806 | +2.6×10⁻⁴ | 0.006785 | 0.9854 |
| 1.0 | −0.9539 | +1.5×10⁻³ | 0.044150 | 0.9554 |
| 0.5 | −0.9169 | +4.2×10⁻³ | 0.142322 | 0.8719 |
| 0.0 | −0.8477 | +1.1×10⁻² | 0.454381 | 0.7480 |

min D_kin = +0.002206 (at z = 3 — an initial-point minimum, flagged as such since the v11.3 audit), min c_s² = 0.7480 (at z = 0), c_s² < 1 throughout: the repaired model is likewise ghost- and gradient-free at background/linear level. **DERIVED.** Its CPL projection is (w₀, w_a) = (−0.8465, −0.2098), inside the Caldwell–Linder thawing band [−0.460, −0.153] for its w₀.

**Tim's v11.6 as the current state of his papers.** V11.6 is the first version with zero outright failures in audit (14 claims: 9 hold, 4 partly, 0 don't, 1 can't verify): the verifier runs verbatim, the solver is the standard system, closure is by the disclosed root-fit above, and Path A was signed off on its stated terms (background cosmology + solar-system estimates + stability), with caveats on record — D_kin minima at the initial point, the early-universe run's frozen initial condition, and v₀'s status as a fit. This model adopts v11.6's repaired solver state as canonical; where the papers and this model still differ is not numerics but scope (§3).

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

**The source is the debt.** Vary the model's actual matter action S_SM[Ψ, g̃] with respect to ψ. Because g̃ depends on ψ only through ∂ψ and X, every term in δS_SM/δψ carries at least one power of ∂ψ or X: schematically the ψ-equation's matter source is (1/M_dis⁴)∇_μ(T^{μν}∂_νψ + …). Around a static background with ψ ≈ const, that source is **second order in the perturbation — there is no linear source term at all**. The stated action, taken literally, does not source a static ψ′ profile from the Sun's mass at leading order; ψ′ ≈ 0 is its leading static solution. The papers' J_src ∝ M/(4π M_Pl r²) is the source form of a *conformally* coupled scalar (Brans–Dicke-like), which this model does not contain — G₄ is constant and there is no A(ψ) coupling — and its extra Φ_N factor has no derivation in any version. For the record, if the bare source M/(4π M_Pl r²) is used instead, the solution moves to the screened branch (u(1 AU) = 9.379×10⁻²³ GeV², K_eff = 6.76×10⁵, |γ−1|_5th = 2.88×10⁻²²): also Cassini-safe, but a different phenomenology in which the papers' linearized PPN formulas do not apply. **The solar system is safe on either branch; which branch — and whether there is a sourced profile at all — is not decided by the action as written. OPEN** (this is failure §3.5's twin; the exact missing object is named in §5).

### 2.5 Empirical scoring — DERIVED, re-read against the 2026 landscape

**Expansion, BAO-only (Algorithm v1, carried forward).** DESI DR2 BAO, 13 published points, one fitted scale per model: as-published w(z) shape χ² = **9.3**; repaired model χ² = **9.3** (s = 30.25, implied r_d = **147.0 Mpc** vs. Planck's 147.09 ± 0.26). Same data, same rules: DESI CPL best fit 9.9; ΛCDM (Planck Ω_m) 14.6. **On BAO distances alone the model is competitive with the best fits DESI itself publishes.** Tim's v11.6 trajectory, re-scored independently in the v11.6 audit and again in Algorithm v2's continuity block, gives the same χ² = 9.3 at Ω_m = 0.30.

**Expansion + CMB + supernovae + growth (Algorithm v2).** The v2 instrument scores 28 points (DESI DR2 BAO 13 + Planck CMB distance priors 2 + Pantheon+ 9 published bins + fσ₈ 4) with Ω_m floating per model and one fitted sound-horizon scale per model (full method, verification, and caveats in the algorithm document; script `expansion_algorithm_v2.py`, output `expansion_test_results_v2.txt`):

| Model | best Ω_m | BAO | CMB | SN | fσ₈ | **Total χ²** | AIC | S₈ | implied r_d |
|---|---|---|---|---|---|---|---|---|---|
| DESI CPL (w₀, w_a fixed) | 0.310 | 10.7 | 0.52 | 17.2 | 1.3 | **29.8** | 35.8 | 0.820 | 147.9 Mpc |
| **Project model (this model, repaired)** | 0.320 | 12.1 | 6.89 | 14.3 | 1.4 | **34.7** | 40.7 | 0.825 | 144.9 Mpc |
| Tim v11.6 (his trajectory) | 0.320 | 11.6 | 7.82 | 14.4 | 1.4 | **35.3** | 41.3 | 0.824 | 144.8 Mpc |
| ΛCDM | 0.305 | 16.4 | 1.87 | 37.5 | 1.3 | **57.0** | 63.0 | 0.812 | 148.9 Mpc |

Reading, at the instrument's stated precision: **CPL leads; this model and Tim's v11.6 are statistically indistinguishable from each other (Δχ² = 0.6) and sit ~5 behind CPL; ΛCDM is last by a wide margin (Δχ² = 27.2 behind CPL), driven by the supernova shape (37.5 on 9 bins).** The scalar models post the *best* supernova scores (14.3–14.4) and competitive BAO; their deficit against CPL is concentrated in the CMB block, and specifically in the shift parameter R (theirs: 1.737–1.738 vs. observed 1.7502 ± 0.0046) — the distance to last scattering at their preferred Ω_m = 0.320 — not in the acoustic scale l_A (301.35–301.36 vs. 301.471, inside the machinery cross-check). Both scalar models also prefer an implied r_d ≈ 144.8–144.9 Mpc, ~1.5% below the standard-physics value at their Ω_m (146.3) — a real feature of the joint fit, recorded, not smoothed over. Two consistency notes: the project model and v11.6 land within 0.6 χ² of each other because at background level they *are* nearly the same trajectory (v11.6's repaired solver and this model's solver agree, §2.3) — the v2 instrument confirms the convergence rather than assuming it; and the floating-Ω_m S₈ values (0.82-class) are anchored differently from §2.5's Ω_m = 0.30 growth computation (S₈ = 0.786) — both are reported, with their anchors, and they are not interchangeable.

**The landscape moved; the model's position must be re-stated (PhD astro reference).** Three updates change how §2.5 of v1 reads:

1. **The DESI evolving-dark-energy evidence is DISPUTED, and v1's "residual exposure" is hereby softened to match.** The 2.8–4.2σ preference for phantom crossing is **supernova-sample driven**: the joint fits' significance swings with the SN set (Pantheon+ vs. Union3 vs. DES-Y5), the CPL pivot sits at w ≈ −0.95 at only ~2σ from −1, and a phantom crossing is unphysical for any single-field quintessence — so the crossing the fits "prefer" is a property of the two-parameter CPL form, not a measured feature of w(z). Published Bayesian reanalyses dissent from the frequentist headline, mildly favoring ΛCDM. Correct statement of the model's exposure: its CPL projection (−0.8465, −0.2098) is −0.15σ from DESI+CMB+Pantheon+ in w₀ and +1.3 to +2.7σ off in w_a across joint sets — **disfavored at the ~2σ class level by a contested signal, not excluded by an established one.** This is shared by the entire canonical thawing class. Registered ledger (below) will score it as data hardens either way.
2. **ACT DR6 tightens the early-universe frame.** P-ACT + lensing + DESI DR2 gives H₀ = 68.43 ± 0.27 km s⁻¹ Mpc⁻¹ (68.22 ± 0.36 without DR2) and Σm_ν < 0.089 eV (ΛCDM). The model's fixed H₀ = 67.4 sits 1.4σ below the ACT+DR2 central — inside the still-unresolved H₀ dispute (SH0ES/JWST 73.49 ± 0.93 vs. CCHP TRGB 70.39), not on either side of it. Its early-universe margins (§2.6) are computed against ACT DR6's f_EDE < 0.12.
3. **The S₈ landscape eased toward the model — and past it.** KiDS-Legacy (2025) measures S₈ ≈ 0.815, up from the older KiDS 0.766: the lensing–Planck "tension" the model's S₈ = 0.786 appeared to relieve has itself largely dissolved. Current positions: Planck ΛCDM inference 0.832 ± 0.013; KiDS-Legacy ≈ 0.815; DES Y6 0.789 ± 0.012. The model's **S₈ = 0.786** sits **on** DES Y6, ~1.5σ below KiDS-Legacy's central, ~3σ below Planck's ΛCDM inference (which is not a measurement of this model). Honest summary: growth data no longer *need* the model's suppression, and the model is not hurt by them either. Its fσ₈ points (0.443/0.444/0.441/0.437 at z = 0.38/0.51/0.61/0.70 vs. data 0.497 ± 0.045 / 0.458 ± 0.038 / 0.436 ± 0.034 / 0.473 ± 0.041; deviations −1.20σ/−0.38σ/+0.14σ/−0.89σ) remain consistent at ΛCDM's level, and Algorithm v2 re-scores them with Ω_m floating.

**Linear growth — the mechanism, restated.** In the α-formalism the model's only growth lever is braiding: μ_QS = 1 + α_B²/(c_s² D_kin), Σ_QS = 1 + α_B²/(2c_s² D_kin) (α_M = α_T = 0, M_* = M_Pl). Along the repaired trajectory α_B ≤ 1.1×10⁻², giving **max(μ_QS − 1) = 3.3×10⁻⁴**: the fifth force is a 0.03% effect — growth is background-driven, full stop. Integrating with Planck normalization (σ₈ = 0.811 anchor at z = 3): D(0)/D(3) = 3.094 (model) vs. 3.193 (ΛCDM) — the model's stronger late-time DE density (w > −1) suppresses growth by ~3%, yielding **σ₈(0) = 0.786, S₈ = 0.786** (`model-computations.py`, quasi-static approximation; σ₈ anchored to Planck's ΛCDM inference at z = 3 rather than computed from a primordial amplitude through a Boltzmann code — a full CMB likelihood remains undone, §4.2).

**Prediction ledger, repaired model (registered in v1, carried verbatim; Algorithm v2 adds the v11.6 and floating-Ω_m rows).** D_C(z=5)/(c/H₀) = 1.786 (ΛCDM 1.786, CPL 1.795); age = 13.74 Gyr (ΛCDM 13.79); H(5)/H₀ = 8.11 (ΛCDM 8.29, CPL 8.20); w(z) never crosses −1 (CPL crosses at z ≈ 0.4). The sharp discriminator remains w(z) at z = 0.3–1 and sub-% H(z) at z ~ 2–3.

### 2.6 Early universe — DERIVED

One integration, no splice, radiation included, frozen initial conditions (ψ = 0.05, ψ̇ = 0): Ω_ψ(z = 4×10⁹, BBN) = 3.86×10⁻³⁵; Ω_ψ(z = 10⁶) = 9.85×10⁻²¹; Ω_ψ(z_rec = 1090) = 1.74×10⁻⁹ (repaired V₀\*; as-published V₀: 9.86×10⁻³⁶ / 2.52×10⁻²¹ / 4.40×10⁻¹⁰). Hubble friction holds the field frozen (w = −1 to four decimals) until z ~ 3. Against the bounds — persistent early-DE fraction Ω_e ≲ 0.04–0.06, ACT DR6 f_EDE < 0.12 — the model passes by **seven to thirty-three orders of magnitude**. (The correct comparison is to EDE bounds, not to N_eff; the papers' N_eff sentence is a category slip.) This is also what licenses Algorithm v2's shared early-universe machinery: at recombination the scalar is a 10⁻⁹ spectator, so Planck's acoustic physics is the model's acoustic physics. The early universe is the model's cleanest empirical surface — with the standing caveat, carried since v11.6, that the frozen start is an initial condition, so this is closer to a consistency check than a prediction.

---

## 3. The failure map — exactly where it fails

Each failure is stated as a theorem, a missing object, or a data conflict. Nothing here is a matter of effort or presentation; each item names the precise mathematical statement that does not exist or does not hold.

### 3.1 The matter sector is input, not derived — theorem-level

S_SM[Ψ, g̃] inserts the entire Standard Model by hand: the gauge group SU(3)_C × SU(2)_L × U(1)_Y/ℤ₆, sixteen left-handed Weyl states per generation with their exact hypercharges, chirality, the Higgs, and all Yukawas. The substrate (ψ, g̃, the unimodular constraint) contributes **none** of it, and the obstructions are proved, not merely observed:

- **Index theory:** the Atiyah–Singer index is a homotopy invariant of the Dirac operator's symbol; the disformal deformation g → g̃ is a continuous path (with deformation parameter X/M_dis⁴ = 1.67×10⁻⁶² at 1 AU, computed in §2.4), so the optical metric contributes exactly **zero** to any generation count. N_gen = |χ|/2 requires choosing a topology (χ = −6 for 3; the quintic gives 100) — a choice no substrate variable makes. The PhD reference sharpens this: index/APS/families methods count the *net chirality of a chosen operator on a chosen manifold* — they cannot count generations, full stop.
- **Witten's chirality obstruction (1981):** compactification on a smooth compact manifold yields vectorlike fermions; chirality requires flux, singularities, or branes — structure the model does not contain.
- **Kaluza–Klein:** closed three times — charge quantization fixes R ~ 10⁻³⁵ m vs. the framework's erstwhile 1.17×10⁻¹⁴ m (implied α ~ 10⁴⁰ at that radius); Witten chirality; and the framework's own brane localization removes the bulk gauge fields the mechanism needs. (The flat-ADD realization was separately excluded by ATLAS mono-jet data, M_D > 5.9 TeV at d = 6, and was retired in v11.5.)
- **Division algebras:** corrected in §3.2 — the one route whose status genuinely changed in 2025.

**Precise statement of the failure:** there exists no map, in this model, from the substrate's variables to the data (A_F, H_F, D_F) of any finite spectral geometry — nor to any equivalent algebraic package — from which the SM's representations follow. The gauge sector is an axiom of the model, not a theorem of it.

### 3.2 Generations: the Furey–Hughes correction — representations now exist; the missing object is dynamics

**What changed.** Furey (2018) showed that the minimal left ideal of ℂ⊗ℍ⊗𝕆 carries exactly one generation of SM fermions with correct hypercharges. Furey & Hughes (Phys. Lett. B **865** (2025) 139473, "Three generations and a trio of trialities," arXiv:2409.17948) extended this: **triality triples (Ψ₊, Ψ₋, V)** of the algebra yield two generations from the Ψ± sectors and — via a defined Cartan factorization — a **third generation from the V sector**, which naively decomposes as scalars, including a Higgs-like representation. Three generations at the level of *representations* — quantum numbers and multiplet structure — is therefore **constructed, by someone, in the published literature**. V1's contrary statement is withdrawn (§0). The V-sector identification rests on the factorization move and community uptake is still forming; the status is *emerging*, and this document treats it as a genuine construction with an open reception, neither settled law nor dismissible.

**What did not change.** (a) The construction is **pointwise algebra on the spinor module** — identical for every Lorentzian metric, deformed or not. The substrate's contribution remains provably zero; nothing in (ψ, g̃) selects ℂ⊗ℍ⊗𝕆, and no variable of this model appears anywhere in the construction. (b) There is **no Lagrangian**: no kinetic terms, no action principle, no dynamics on the algebra from Furey–Hughes or anyone else — so no masses, no mixings, no couplings are computed by the division-algebra program. The Yukawa sector, which is where the SM's 20+ flavor parameters live, is untouched. (c) The parallel benchmark is unchanged: in Connes' spectral action, N_gen = 3 is still the *multiplicity of H_F, an input* (dim H_F = 96 = 3 × 32), and m_H ≈ 125 GeV still arrives only via the σ-field extension of an original ≈ 170 GeV prediction, with Yukawas as free entries of D_F.

**The selection problem has changed shape — state it correctly.** In v1 it read: "nobody can get three generations." It now reads: **algebraic packages that *contain* three generations exist (triality construction; spectral triples by adjunction), and what nobody has is a dynamics that (i) selects one such package from a principle, (ii) puts kinetic terms and an action on it, and (iii) generates its mass/mixing spectrum.** For this framework specifically, the missing object is a ψ-dependent finite geometry D_F(ψ, g̃) — or a triality-algebra analogue — whose combined action is stationary at the SM point *and* whose fluctuation spectrum computes Yukawas. That is a harder and better-posed problem than v1 stated, and it is still **OPEN — for everyone**.

### 3.3 The dark sector is NOT unified in this action — Rule 31 examination, and a structural exclusion

Rule 31 (Calvin): a unified-field assessment that never examines the unified gravity equations between dark energy and dark matter is trusting basic physics without looking into new physics. This section looks — at the literature's constructions, at derivation level, and then at this action.

**The literature's unified dark sector, and its fates.**

*(a) The generalized Chaplygin gas (gCG).* One fluid, p = −A/ρ^α (A > 0, 0 ≤ α ≤ 1), does the whole dark sector at background level:

ρ(a) = ρ₀ [ A_s + (1−A_s) a^{−3(1+α)} ]^{1/(1+α)},   A_s ≡ A/ρ₀^{1+α}:

dust (ρ ∝ a⁻³) at early times, a cosmological constant at late times — a genuine background unification, from one equation of state. Its fate is decided by perturbations: the adiabatic sound speed is c_s² = −α w = α A_s / [A_s + (1−A_s)a^{−3(1+α)}], which *grows* toward α at late times. For α ≳ 10⁻² the sound horizon becomes cosmologically relevant during the clustering era and the matter power spectrum develops oscillations and exponential blow-up (Sandvik, Tegmark, Zaldarriaga & Waga 2004); CMB + LSS fits drive α to ≲ 10⁻⁴–10⁻⁵ territory, where the model is numerically indistinguishable from ΛCDM + separate CDM. **The unification survives only in the corner where it does nothing.** Algorithm v2 scores its background anyway (Rule 31: tested by the same instrument, caveat attached — see the algorithm document).

*(b) Evasions: engineered zero sound speed.* The gCG failure is a *perturbation* failure, so the fixes target c_s²: unified scalar models whose **effective** (non-adiabatic) sound speed vanishes in the dark-matter regime — entropy perturbations arranged to cancel the adiabatic pressure response (the "unified dark matter" scalar constructions of Bertacca, Bartolo, Matarrese and collaborators; generalized-dark-matter parametrizations with c_eff² ≡ 0 imposed) — can cluster like CDM while accelerating like DE at background level. Scherrer's purely kinetic k-essence (2004) is the minimal version: a G(X) with a minimum gives a dust-like branch plus a Λ-like branch from one field. These models are *viable*, and their price is visible: the zero-sound-speed condition is engineered into a free function, and the viable parameter region again hugs the ΛCDM+CDM limit. No such model has produced a confirmed signature distinguishing it from the two-component theory.

*(c) Mimetic gravity.* Chamseddine & Mukhanov (2013): impose g^μν ∂_μφ ∂_νφ = −1 by Lagrange multiplier; the multiplier's integration constant sources a pressureless, irrotational dust component — dark matter *from gravity itself*, the boldest unification on this list. Its pathologies are equally specific: the dust flow forms **caustics** (c_s = 0 exactly, shell-crossing unsmoothed); the original model contains no dark energy (a potential must be added, reintroducing a second ingredient); and extensions that cure the caustics/instabilities (higher-derivative mimetic Horndeski) propagate extra modes whose health must be re-established case by case. Status: a real idea, an open pathology list, no empirical win.

*(d) Coupled quintessence.* A coupling β between the DE scalar and CDM (source term β ρ_c ψ̇ in the Klein–Gordon equation) is *not* unification — two components, one interaction — but it is the mildest new-physics direction and the most tightly bounded: the CDM fifth force is 2β² of gravity, and CMB + RSD + structure fits give β ≲ 0.05–0.1; if baryons couple too, solar-system/EEP bounds tighten by orders of magnitude. Its lesson for this section: even a *small* unification-adjacent modification is visible to current data.

**The decisive question for THIS framework.** Can the §1 action's ψ sector — or its disformal matter coupling — produce a pressureless clustering component *and* the accelerating component from one field? **No, and the exclusion is structural, in three independent parts. DERIVED:**

1. **The kinetic sector has no dust regime.** Set V = 0 (the most favorable case for matter-like behavior): p_ψ = G₂ = X + βX³ and ρ_ψ = 2X G₂,ₓ − G₂ = X + 5βX³, with β ≡ α₂/M_gal⁸ > 0. Hence w_kin = (1 + βX²)/(1 + 5βX²) ∈ **[1/5, 1]** for all X — stiff-to-radiation-like, *never* pressureless. (β < 0 is not an escape: G₂,ₓ = 1 + 3βX² then vanishes at finite X — a ghost/strong-coupling wall.) The known unified kinetic constructions (Scherrer) require G(X) with a *nonzero minimum* around which the density behaves as dust; X + βX³ is monotonic with its minimum at X = 0 — the vacuum, not a dust branch. This action's kinetic function is the wrong shape, provably.
2. **The potential sector has no dust regime either, and mixtures don't sustain one.** With V dominant, w → −1 (frozen/thawing quintessence — the model's actual behavior: w ∈ [−0.99, −0.85] on the whole fitted trajectory, and w = −1 to four decimals for all z > 3). A mixture crosses w = 0 only instantaneously; unification requires ρ ∝ a⁻³ sustained over the clustering era (z from ~10³ to 0, density falling ~10⁹), i.e. w ≈ 0 held by an attractor. No attractor of this G₂ + exponential-V system does that — the system's attractors are the standard quintessence ones (freezing/thawing/scaling), none dust-like. And the fitted numbers close the door independently: at z = 3 the field carries Ω_ψ = 0.012–0.027 with w ≈ −0.94…−0.99, while the clustering is done by the *external* Ω_m = 0.30. Reassigning the dark matter to ψ would require Ω_ψ(z ~ 10³) ≈ 0.25 of pressureless density; the action's own solution has 1.74×10⁻⁹ of frozen density there (§2.6).
3. **Even a transient w ≈ 0 would not cluster.** Clustering requires c_s² ≲ 10⁻⁴–10⁻⁵ through the clustering era (the gCG bound, part (a), is exactly this statement measured). On every viable trajectory of this action c_s² = 0.75–1.0 (§2.3) — the scalar's sound horizon is the Hubble scale; its perturbations are pressure-supported and do not grow. The disformal coupling cannot rescue this: it modifies the metric *matter sees*, not ψ's own perturbation dynamics, its cosmological strength is X/M_dis⁴ ~ 10⁻⁶²-class, and §2.4 showed it does not even source a linear static profile. **A unified dark-sector regime is therefore excluded by the action's structure — not "not yet found": the kinetic function lacks the required minimum, the potential supplies only w ≈ −1, and the sound speed is O(1) wherever the field is dynamically relevant.**

**If someone modifies the action to try** (a G₂ with a Scherrer-type minimum, or a mimetic constraint added), the conditions are statable now: c_eff² ≲ 10⁻⁴ sustained z ~ 10³ → 0; background indistinguishable from the Algorithm-v2 leaders; and the **first empirical obstacle is the matter power spectrum / CMB-integrated Sachs–Wolfe combination that killed the gCG** — any unified candidate meets STZW's test before it meets any other. That is the same evidentiary standard applied to every direction in this section: examined on the equations, credited for what survives, failed for what doesn't.

### 3.4 The galaxy sector: a₀ is nowhere in the dynamics — missing equation, with a bound

The action contains no term whose nonrelativistic weak-field limit is a MOND equation. What MOND phenomenology requires is a field equation of AQUAL type, ∇·[μ(|∇Φ|/a₀)∇Φ] = 4πGρ_b (or a QUMOND/TeVeS/AeST equivalent), with (i) a₀ *derived*, (ii) lensing consistency (the Φ/Ψ slip controlled so photons and matter see the same potentials), and (iii) a CMB fit from the same action and parameters. None exists here. Worse, the model's only matter-coupling channel is quantitatively incapable of supplying the effect: galactic dynamics needs an O(1) modification of the acceleration at g ≲ a₀ = 1.2×10⁻¹⁰ m s⁻², while the scalar's fifth force is bounded by the model's own PPN bookkeeping at |γ−1|_5th ≲ 5×10⁻¹⁶ of the Newtonian acceleration (§2.4) — **fifteen orders of magnitude too weak**, on either source branch. The static scalar profile itself, u ∝ r⁻² (linear branch) or u ∝ M^{1/5} r^{−2/5} (nonlinear branch), is not a gravitational potential equation in the first place. Per Rule 29, a₀'s only appearance in the framework — inside the input scale M_gal — is dimensional bookkeeping and earns no dynamics. §3.3 closes the remaining door: the dark matter the galaxies would need cannot be the ψ field either. **The equation that would have to exist, and doesn't, is a galactic-regime limit of the action; until it exists, every MOND-adjacent sentence in the papers is decoration on a dark-energy model.**

### 3.5 β_eff: no derivation from the disformal coupling — missing derivation

The papers' PPN block rests on β_eff ≡ Φ_N (v11.5 dresses it as Φ_N·(1850 GeV/M_dis)⁴, which equals Φ_N × 1 at the chosen M_dis; v11.6 labels the block "PPN Estimates," which is the correct label). §2.4 shows the deeper problem: the stated coupling produces **no linear static source whatsoever**, so there is no sourced ψ profile for β_eff to describe at leading order, and no computation — in any version — of the PPN parameters from (1/M_dis⁴)T^μν∂_μψ∂_νψ for an orbiting source. What exists is an order-of-magnitude velocity-suppression *estimate* (γ_5th ~ 2Φ_N²/K_eff) whose conclusion (Cassini-safe) is robust across branches, attached to formulas that are not derivations. The exact fix is named in §5.

### 3.6 The cosmological constant: ameliorated, not solved — and Weinberg's no-go, applied precisely

Unimodular gravity's field equations are the traceless Einstein equations; the Bianchi identity plus ∇_μT^μν = 0 integrates them to the full Einstein equations with Λ as an **arbitrary integration constant** (Henneaux–Teitelboim; standard reviews). Classically, unimodular gravity is observationally identical to GR+Λ. What this buys: vacuum energy T_μν = −ρ_vac g_μν drops out of the traceless equations — the *old* cosmological-constant problem is ameliorated classically. What it does not buy: Λ's value (initial data, not output), or radiative stability (the *new* problem survives; sequestering arguments remain contested).

**Weinberg's self-tuning no-go, applied (PhD reference, math-physics).** Weinberg (1989) proved — as a theorem, under stated hypotheses — that no dynamical adjustment mechanism can cancel an arbitrary vacuum energy while keeping matter physics intact, given: **(i)** a Poincaré-invariant vacuum, **(ii)** finite field values in that vacuum, **(iii)** the standard (full) Einstein field equations, and **(iv)** no fine-tuning. Every self-tuning proposal must name which hypothesis it violates and pay that hypothesis's price. Applied to this construction, exactly:

- **Hypothesis (iii) is the one formally evaded.** Unimodular gravity does not use the full Einstein equations; it uses their traceless part, with Λ demoted from coupling to integration constant. That is a genuine exit from the theorem's letter — the vacuum energy never enters the equations Weinberg's mechanism would have had to cancel it from.
- **Hypotheses (i) and (ii) are satisfied** (the vacuum is Poincaré-invariant; no field runs to infinity).
- **Hypothesis (iv) is failed in substance.** The theorem's point is that the smallness of the observed Λ must be *explained*, not relocated. Unimodularity relocates it: the integration constant's observed value (~10⁻¹²⁰ in Planck units) is an unexplained choice of initial data — one number, tuned once, instead of a coupling tuned once. Nothing is cancelled dynamically; Weinberg's conclusion — no mechanism makes an arbitrary vacuum energy harmless *and* predicts the residue — stands untouched.
- And in this model specifically, the operative dark energy is not even the integration constant: it is the scalar, whose V₀\* is **fit** (§2.3). So the model's actual position is two removes from a solution: unimodularity declines the old problem by reformulation (paying with an arbitrary constant), and the quintessence sector then fits the observed density with a free parameter.

Two further caveats of record: with the disformal coupling, matter's stress tensor with respect to g is not separately conserved (it exchanges energy with ψ), so the integration-constant story applies to the total system; and unimodularity cannot simultaneously be credited with the model's quintessence behavior — that work is done entirely by G₂/G₃, which is where it was tested in §2. **The model does not solve or predict the cosmological constant. It declines, legitimately, to be hurt by its vacuum-energy form — and §3.6 now states, per Weinberg, exactly which exit that is and what it costs.**

---

## 4. Residual exposure and the record

### 4.1 Joint-fit dark-energy preference (the live one)

§2.5 gives the updated statement: a ~2σ-class, SN-sample-dependent, contested preference for phantom-crossing histories, which this model — like all canonical thawing quintessence — cannot produce (for a single scalar with D_kin > 0, crossing w = −1 requires passing through the ghost/strong-coupling point — the Vikman obstruction; braiding evades it only in genuinely phantom regimes this trajectory does not enter). If the preference hardens toward 5σ *with the crossing established as a feature of w(z) rather than of the CPL parametrization*, this model class is excluded. If it softens — as the pivot analysis and Bayesian reanalyses leave open — the model stands. The registered ledger scores it either way.

### 4.2 No CMB likelihood has ever been run

Every empirical statement here is background-level (distances, growth in the quasi-static approximation, early-density fractions) plus Algorithm v2's distance priors. The full perturbation evolution through recombination and the ISW/lensing predictions of the α-functions have not been computed against Planck/ACT likelihoods. No early-dark-energy signature is *expected* (Ω_ψ(z_rec) ~ 10⁻⁹), but "not expected" is not "computed." This is the model's largest *untested* surface (its largest *failed* surface is §3.1).

### 4.3 The Kerr-ringdown "benchmark" is not a prediction

The papers' df/f = +0.29% at χ = 0.68 (inside LVK's +2% ± 2%) comes from a formula with an asserted coefficient (β₃ = 0.055) that appears in no version's action. Nothing in §1's action produces a ringdown shift; the number is a consistency-shaped assertion, excluded from this model's claims. What the action does predict for ringdown is the GR value (G₄ const, G₅ = 0: no scalar radiation channel at this order, c_T = c) — consistent with GW250114's Kerr-consistent result (remnant spin χ = 0.68, two ringdown modes), and unfalsified, and shared with GR itself.

### 4.4 M_dis's collider status is operator-dependent

1.85 TeV exceeds the carried disformal mono-jet figure (~1.2 TeV), but disformal limits move with the assumed coupling structure; "safely above" overstates a soft bound. (The retired flat-ADD bridge, by contrast, hit a hard published number — ATLAS M_D > 5.9 TeV at d = 6 — and stays retired.)

### 4.5 What the audits already killed, for the record

Not part of this model, and not revivable inside it: the Sm⁺ King-plot experiment design (underdetermined 3×3, signal ~40,000× below its own noise floor); the "Null SM Theorem" (false by numerical counterexample, det = 1.27×10³⁴ ≠ 0); Cl(1,3)-based generation claims (blocked by Distler–Garibaldi for the E₈ form and by representation theory generally); the pressure ladder as a derivation of anything (Rule 29). The strongest defensible version is stronger for having shed all four.

---

## 5. Verdict

**What this model IS — theorem-grade statement.** A unimodular Horndeski kinetic-braiding dark-energy EFT — G₂(ψ,X) = X + (α₂/M_gal⁸)X³ − V₀e^(−λ_V ψ/M_Pl), G₃(X) = (α₃/M_gal⁴)X, G₄ = M_Pl²/2, G₅ = 0 — with a disformal matter coupling at M_dis = 1.85 TeV, in exactly the subclass GW170817 leaves alive (c_T = c identically, α_M = α_T = 0). It is internally consistent at the level its claims live at (2+1 degrees of freedom, no Ostrogradsky mode by Horndeski degeneracy; D_kin > 0 and 0 < c_s² < 1 on its whole trajectory, computed; nonlinear well-posedness unproven, as for its whole theory class — §2.1), solar-system safe on every branch of its (underived) static source, early-universe clean by seven-plus orders of magnitude, and empirically viable at current precision: DESI DR2 BAO χ² = 9.3 against ΛCDM's 14.6 and DESI-CPL's 9.9 on identical rules, with an implied r_d = 147.0 Mpc against Planck's 147.09 ± 0.26; linear growth computed and consistent with RSD data (all points within 1.2σ), with S₈ = 0.786 landing on the DES Y6 value in an S₈ landscape that has since eased toward it. Its closure parameter has now been fit the same way by two independent codes (V₀\* = 2.8189 here; v₀ = 2.817791 in Tim's v11.6). Its price list is explicit: the matter sector is an external input; V₀ is a fit parameter; its dark sector is **not** unified and provably cannot be within this action (§3.3); and its dark-energy history is a canonical thawing trajectory that joint fits currently disfavor at the ~2σ, contested, class level.

**What it is NOT.** Not a unified field theory: it derives no gauge group, no fermion representation, no generation number, no Higgs, and no Yukawa from its substrate — and the obstructions to doing so from any metric deformation are theorems, not gaps in effort. Not a unified dark sector (§3.3). Not a MOND theory: a₀ appears in no equation of motion, and its fifth force is fifteen orders of magnitude too weak for galactic dynamics. Not a solution of the cosmological-constant problem: unimodularity converts Λ into initial data — formally evading hypothesis (iii) of Weinberg's no-go, failing (iv) in substance (§3.6) — and the scalar's V₀\* is fit, not predicted. Not — anywhere — a derivation from vacuum pressure: that language names no dynamics and this document used none.

**The three mathematical objects whose construction would change the verdict (v2 revision):**

1. **A dynamics on the three-generation algebra.** The representation problem changed in 2025: Furey–Hughes triality triples in ℂ⊗ℍ⊗𝕆 already *contain* three generations (third from the V sector), so the missing object is no longer "representations for N_gen = 3" — it is **a kinetic/action principle on that algebra** (or on a ψ-dependent finite spectral geometry D_F(ψ, g̃)): an action whose stationary point is the SM package, whose fluctuations give the fields their kinetic terms, and whose finite-geometry data — Yukawa matrices included — are *computed*, yielding m_H = 125 GeV and the flavor spectrum as outputs. Until that dynamics exists, every three-generation construction, this framework's included, is kinematics in search of a theory.
2. **A static-sector source derived from the coupling** — either a computation of J_src and β_eff from (1/M_dis⁴)T^μν∂_μψ∂_νψ for a gravitating source (which must first overcome §2.4's result that the linear source vanishes), or an honest reformulation of the coupling — e.g. an added conformal factor A(ψ) in the matter metric — with the source it actually produces, its PPN parameters derived, and its own constraints (fifth-force, EEP, varying-constant bounds) survived. Until one of these exists, §3B of every version is an estimate wearing a derivation's clothes.
3. **A galactic-regime completion** — field equations, from this action or a stated extension of it, whose weak-field nonrelativistic limit is a MOND-type equation with a₀ *derived* from the model's parameters, Φ/Ψ slip compatible with lensing, and a CMB fit from the same action and parameters. §3.3 adds the standing alternative honestly: a *unified* dark sector would need a different kinetic structure entirely (a Scherrer-type minimum in G(X), or a mimetic constraint) and would have to pass the gCG perturbation test first. Without one of these, the framework's founding motivation — the galaxy phenomenology of 1998 — remains outside the mathematics entirely.

Until object 1 exists, the correct name for this framework is the one its own equations give it: **a viable, audited, empirically competitive dark-energy EFT with an open unification problem attached** — proved as close as it can currently be proved, and failed exactly where this map says it fails.

---

### Computations and sources

- All numerical results: `model-computations.py` (validated standard-solver trajectory, stability, BAO, growth, statics) and `model-computations-2.py` (V₀\* re-fit and the repaired model's full re-scoring), outputs in `model-computations-output.txt` / `model-computations-2-output.txt`, this folder; Algorithm v2's script and full output in `~/workspace/tim-project/algorithm/` (`expansion_algorithm_v2.py`, `expansion_test_results_v2.txt`). Solver cross-validation: identical E, Ė, ψ̈ to the audited v11.4 system at the initial point; w(z) reproduced to 4 decimals; E(z) two-way agreement 5.5×10⁻⁷ (project solver), 5.7×10⁻⁴ (v11.6 solver vs. its w(z)).
- Empirical data: DESI DR2 BAO Table IV and joint w₀–w_a fits (arXiv:2503.14738); Planck 2018 (r_d = 147.09 ± 0.26 Mpc; distance priors via Chen, Huang & Wang 2019, arXiv:1808.05724); ACT DR6 (H₀ = 68.43 ± 0.27 with DESI DR2; Σm_ν < 0.089 eV; f_EDE < 0.12); Pantheon+ in the published 9-bin compression of Nguyen 2026 (arXiv:2608.00806, Table D.1); BOSS DR12 and eBOSS DR16 RSD consensus fσ₈; Planck S₈ = 0.832 ± 0.013, KiDS-Legacy ≈ 0.815, DES Y6 0.789 ± 0.012 (project reference library, `~/workspace/tim-project/reference/`).
- Theory: Horndeski (1974); Bellini & Sawicki (2014); Kase & Tsujikawa (2019); Kobayashi (2019); Caldwell & Linder (2005); Vikman (2005); Papallo & Reall (2017) and Kovács & Reall (2020) on Horndeski hyperbolicity; Weinberg (1989) self-tuning no-go; Atiyah–Singer; Witten (1981); Furey, Eur. Phys. J. C 78 (2018) 375; **Furey & Hughes, Phys. Lett. B 865 (2025) 139473**; Chamseddine–Connes and the 2012 σ extension; Kamenshchik et al. (2001) and Bilic et al. (2002) (Chaplygin unification); Sandvik, Tegmark, Zaldarriaga & Waga (2004) (gCG perturbation failure); Scherrer (2004) (kinetic unification); Chamseddine & Mukhanov (2013) (mimetic gravity); Henneaux–Teitelboim unimodular integration; GW170817 bound |c_g/c − 1| ≲ 5×10⁻¹⁶; Cassini γ − 1 = (2.1 ± 2.3)×10⁻⁵.
- Companion documents: `model-from-the-project.md` (v1 of this capstone — superseded where v2 differs, standing as record), `unification-attempt.md` (the five-route unification analysis; its Route C is corrected by §3.2), the eleven audit reports `~/workspace/friend-paper*/report*.md` (v7.5–v11.6), and `~/workspace/tim-project/algorithm/expansion-algorithm-v2.md` (the four-dataset scoring and the full prediction ledger).
