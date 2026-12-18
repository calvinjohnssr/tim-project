# Unification Attempt on the v11.4 Substrate

## Deriving the matter and gauge sector from the Unimodular Disformal Optical-Metric EFT

**Working paper — Muse, for Calvin Lee Johns Sr. · December 15, 2026 · Not sent to the author of v11.4.**

**Ground rules.** The v11.4 gravity sector (unimodular Horndeski/disformal EFT: G₂(ψ, X) = X + α₂X³/M_gal⁸ − V(ψ), G₃(X) = (α₃/M_gal⁴)X, G₄ const, G₅ = 0, SM matter coupled to the disformal optical metric g̃) is taken as the working foundation, as instructed. The task is the part every version of the framework has so far *input* rather than derived: the matter and gauge content. Every step is tagged **DERIVED** (follows by computation or theorem), **ASSUMED** (put in by hand), or **OPEN** (nobody has it). Where a route hits a theorem, the theorem is named and the route stops.

---

## 0. The target — what "solved" would mean

A derivation of the matter sector from the substrate must produce, from the substrate's own structures (the scalar ψ, the disformal/optical metric g̃, the unimodular constraint) and nothing else:

1. The gauge group U(1)_Y × SU(2)_L × SU(3)_C, with gauge bosons and their dynamics (kinetic terms, couplings).
2. One generation of chiral fermions: 16 left-handed Weyl states with the exact hypercharge pattern (Q_L: Y = 1/6 ×6 states; u_R^c: −2/3 ×3; d_R^c: +1/3 ×3; L_L: −1/2 ×2; e_R^c: +1; ν_R^c: 0), including the fractional quark charges — the pattern, not just the group name, is the hard target. (Bookkeeping verified: Tr Y = Tr Y³ = Tr(SU(3)²Y) = Tr(SU(2)²Y) = 0 on exactly this pattern.)
3. Chirality: SU(2)_L acting on left-handed states only.
4. The generation number: 3.
5. A Higgs sector or its replacement, and fermion masses/mixings.

v11.4 currently **ASSUMES** all five: the SM enters through S_SM[Ψ_SM, g̃], a complete Standard Model action coupled to g̃. The disformal coupling is real physics (it modifies how matter sees geometry), but the matter content itself is bolted on. Five routes were tried.

---

## 1. Route A — Index theory on the optical metric

**Idea.** Put fermions on the (possibly compactified) optical geometry; the net number of chiral generations is the index of the internal Dirac operator, ind Ð = ∫ Â(M) ch(E), which for the heterotic standard embedding on a Calabi–Yau threefold reduces to N_gen = |χ|/2. Tim's Path B uses exactly this with χ = −6.

**Result — DERIVED (negative).** The index cannot come from the optical/disformal structure, by the Atiyah–Singer theorem itself: the index is a homotopy invariant of the operator's symbol — it is unchanged under *any* continuous deformation of the metric and connection. The disformal deformation is such a path, g(t) = g + (t/M_dis⁴)(X g + 2∂ψ∂ψ), t ∈ [0, 1], and it is an extraordinarily gentle one: at 1 AU the deformation parameter is X/M_dis⁴ ≈ 2.2×10⁻¹⁰¹ (computed from the v11.4 audit's ψ′(1 AU) = 1.607×10⁻⁴⁴ GeV²). Along the entire path the index is constant, so the optical metric contributes exactly **zero** to the generation count. The count is fixed by the topology and bundle data chosen: |χ|/2 = 3 for χ = −6, but 100 for the quintic, 2 (Â-genus) for K3. Selecting χ = −6 is **ASSUMED**; no selection principle exists in the framework.

**Status: CLOSED as a substrate mechanism** (theorem-level). The index route remains valid *bookkeeping* once a topology is chosen by other means — it is the strongest known way to get an integer 3 — but on this substrate the integer is an input.

**What would have to be true to pass:** a dynamics that *selects* the topology — e.g., the scalar ψ's potential minimized only on χ = −6 compactifications. Nothing of the kind exists in v11.4 (ψ has no coupling to internal topology).

## 2. Route B — Kaluza–Klein: electromagnetism from the metric itself

**Idea.** The one classical construction that derives a gauge field from a metric: in 5D, the photon is the metric component g_μ5, electric charge is momentum around the compact circle (hence automatically quantized), and gauge invariance is coordinate invariance along the circle. If any route could derive EM from an "optical metric" philosophy, it is this one.

**Result — CLOSED, three independent times.**

1. **Scale (DERIVED by computation).** Matching the KK charge quantum to the electron's charge fixes the compact radius to within one to two orders of magnitude of the Planck length (Klein's original estimate: circumference ≈ 0.8×10⁻³⁰ cm; modern conventions: R ≈ 23 ℓ_P). The v11.4 Path B radius is R_int = 1.169×10⁻¹⁴ m — some 21 orders of magnitude larger. Run the relation the other way: at R = 1.17×10⁻¹⁴ m the implied fine-structure constant is α ~ 10⁴⁰ (computed). KK electromagnetism and the v11.4 bridge are arithmetically incompatible. (Independently, the v11.4 audit found the flat-ADD realization of that bridge excluded by ATLAS mono-jet limits, M_D > 5.9 TeV at d = 6 vs the model's 1.85 TeV.)
2. **Chirality (theorem).** Witten (1981): compactification of a higher-dimensional theory on a smooth compact manifold yields only vectorlike 4D fermions — net chirality vanishes. Escapes require fluxes, singularities/orbifolds, or branes: extra structure beyond the metric.
3. **Self-inflicted.** v11.4's Path B localizes all SM fields on a 4D brane precisely to evade collider bounds — which removes the bulk gauge fields the KK mechanism needs. The framework's own defensive move closes its only metric-native route to EM.

**Status: CLOSED.** What would reopen it: bulk gauge fields + background flux (for chirality) + abandoning the charge-derived radius (giving up the one quantitative success KK ever had).

## 3. Route C — Division algebras for the representations

**Idea.** Build the fermion representations from the normed division algebras on top of the substrate's spinor structure (Furey's program; Tim's Path B already gestures at the Dixon algebra ℂ⊗ℍ⊗𝕆).

**What is actually achieved in the literature — DERIVED (by Furey, published).** The minimal left ideal of ℂ⊗ℍ⊗𝕆 is a 32_ℂ-dimensional spinor (Λℂ⁵) that decomposes under ladder-operator SU(5) as 1 ⊕ 5 ⊕ 10 ⊕ 10̄ ⊕ 5̄ ⊕ 1; blocking the transitions that mix distinct algebraic actions (exactly the proton-decay transitions) reduces the symmetry to G_SM = SU(3)_C × SU(2)_L × U(1)_Y/ℤ₆ — **one full generation including a right-handed neutrino, with the correct hypercharge pattern of §0, item 2.** Chirality at the representation level is also delivered: the ℂ⊗ℍ ideals distinguish left- and right-handed Weyl spinors, and the construction explains why SU(2)_L acts only on left-handed states. Three-generation extensions exist in part: ℂ⊗𝕆 acting on itself yields 48 states = three generations under the *unbroken* symmetries SU(3)_C × U(1)_em (Furey 2018/19), and sedenion-based work (Gresnigt et al.) obtains an intrinsic S₃ family symmetry with a single un-triplicated electroweak algebra.

**What the substrate contributes — DERIVED (negative).** Nothing, and provably so. The division-algebra structure is *pointwise algebra* on the spinor module; it depends on the Clifford algebra Cl(1,3), which every Lorentzian metric — deformed or not — shares. The disformal map changes the metric, not the spinor module's algebraic type. Furey's construction works identically on Minkowski space, on g̃, or on any background: the optical metric is decoration as far as the representations are concerned.

**What is missing everywhere — OPEN.** Dynamics. The program's own review literature states it plainly: the framework "remains algebraic and representation theoretic rather than a complete dynamical theory" — no kinetic terms, no gauge dynamics, no Yukawa values, no family-symmetry breaking. Nobody, on any substrate, currently derives §0 items 1 (dynamics), 4 (why three, in the full electroweak setting), or 5 from the algebras.

**Status: representations SOLVED (elsewhere, metric-independently); dynamics OPEN; substrate contribution zero.** This remains the strongest route for the *content* — and it makes the unification a property of an algebra one adjoins to the substrate, not of the substrate.

## 4. Route D — Emergent gauge fields from the medium (Volovik route)

**Idea.** The framework's philosophy is a medium (polarizable vacuum). In condensed-matter analogues, media do generate gauge structure: near a topologically protected Fermi point of a quantum vacuum, quasiparticles are Weyl fermions, variation of the Fermi-point position acts as an emergent gauge potential, and collective modes act as an emergent tetrad (Volovik's Fermi-point scenario; superfluid ³He-A is the exemplar). Map this onto the PV/disformal substrate: defects and collective modes of the vacuum medium as the origin of fermions and gauge bosons.

**First, a direction problem — DERIVED.** The optical metric's own pedigree runs the wrong way. Gordon's 1923 result: light in a moving dielectric obeys vacuum Maxwell equations in the effective metric g̃ = g + (1 − 1/n²) u⊗u. The optical metric is *derived from* electromagnetism plus a constitutive law (n, u) — EM is the input, the metric the output. Tim's Eq. III is the same family (a conformal term plus a rank-1 update along a background field), with one structural difference that matters: Gordon's update is along a medium 4-velocity u (which can rotate — vorticity exists), while Tim's is along ∂ψ, the gradient of a scalar — a hypersurface-orthogonal, *irrotational* flow. A scalar-gradient medium has no vorticity degrees of freedom in the substrate itself: the magnetic-type (frame-dragging/vortex) structure an emergent gauge sector would need is absent at the level of the substrate's own variables.

**What the Fermi-point mechanism delivers — and its price.**
- N = ±1 Fermi points → Weyl fermions + emergent **U(1)**-type gauge fields. Non-Abelian structure needs higher-charge points: an SU(2) can emerge near an N = ±2 point with an underlying ℤ₂ symmetry (Volovik). **No construction of SU(3)_C, and none of the full SM group with its matter representations, exists** in this scenario; the SM is asserted to be in ³He-A's universality class, not derived.
- **Fermion doubling (theorem).** Nielsen–Ninomiya: any local, Hermitian, translationally invariant lattice/medium regularization with exact chiral symmetry has equal left and right Weyl species. Volovik's scenario complies rather than evades: Fermi-point charges sum to zero over the Brillouin zone. The SM satisfies this globally (8 left + 8 right per generation) — at the price Volovik himself flags: with all 16 points coincident and total charge zero, the Fermi point is *marginal* — topologically unprotected against annihilation/gapping unless specific discrete symmetries forbid the mixing. The substrate would have to supply and justify those symmetries: **ASSUMED**, currently absent.
- **Weinberg–Witten (theorem).** A Lorentz-covariant QFT with a conserved covariant stress tensor cannot have emergent massless spin-1 (charged) or spin-2 particles. Analogue media evade the theorem only because the medium has a preferred frame — microscopic Lorentz invariance is absent, emergent Lorentz invariance approximate. The PV framework does have a preferred frame available (the vacuum medium's rest frame), so the evasion is *available* — but it converts the theorem into an experimental debt: the substrate's Lorentz violation is bounded by Standard-Model-Extension tests at the 10⁻¹⁸ level and far beyond in several sectors. A medium-based unification must show its preferred frame hides below those bounds; v11.4 does not address this.
- **Generation number:** nowhere produced; 16 states per generation is input.

**Status: OPEN, with three named obstructions** (no SU(3) construction; Fermi-point marginality; Lorentz-violation debt) **and one structural deficit** (irrotational substrate flow). This is the route most faithful to the framework's own philosophy, and it is the least developed — by anyone.

## 5. Route E — The benchmark: Connes' spectral action

**What the benchmark achieves — DERIVED (published).** Noncommutative geometry with the almost-commutative space C^∞(M) ⊗ A_F, A_F = ℂ ⊕ ℍ ⊕ M₃(ℂ), produces from the single functional Tr f(D/Λ): Einstein–Hilbert gravity, the full SM bosonic action — Yang–Mills for U(1) × SU(2) × SU(3), the gauge group being the unitary group of A_F reduced by a **unimodularity condition** — and a Higgs doublet with the correct quartic potential, the Higgs being the gauge field along the discrete internal direction; with KO-dimension 6, right-handed neutrinos and a seesaw. This is the only existing framework that derives the SM gauge group + Higgs + gravity from one geometric action.

**What it inputs — ASSUMED (by its own authors' account).** The finite algebra A_F is chosen so its unitary group is the SM group; the finite Hilbert space is spanned by the known fermions; **the number of generations is put in by hand** (three copies; dim H_F = 96 = 3 × 32); all Yukawas are entries of the finite Dirac operator D_F. Its one famous prediction, m_H ≈ 170 GeV from the unification-scale coupling relations, failed; the σ-field extension (Chamseddine–Connes 2012) repairs it to ≈125 GeV by promoting a D_F entry to a dynamical field — a move whose principled status is still debated. The program is best described as a reformulation with unification-scale constraints, not a derivation of the SM from nothing.

**The one structural rhyme with v11.4 — OBSERVATION, not derivation.** Both frameworks get "special unitary" structure from a determinant-type constraint: Connes' unimodularity on the internal algebra, Tim's unimodular (volume-preserving) variation on spacetime. They are different objects — internal vs spacetime — and neither implies the other. But if the optical-metric framework is ever to match the benchmark, the natural guess is that its unimodular constraint and an internal unimodularity are two faces of one condition in a unified spectral triple. Nobody has built that object.

**What matching the benchmark requires of this substrate:** adjoin a finite spectral triple (A_F, H_F, D_F) whose continuous part is built from g̃. At that point — this is the honest sentence — *all* of the SM content comes from the finite triple, exactly as in Connes, and the disformal metric contributes the stage, not the play.

**Status: benchmark stated; matching it is OPEN and, by Routes A–C, cannot be achieved by the metric sector alone.**

## 6. Synthesis — where the wall is

Five routes, one pattern. **Every structure that produces Standard Model content does so from algebraic or topological data adjoined to the substrate** — a division algebra (Route C), a bundle and manifold topology (Route A), a finite spectral triple (Route E) — **and every property distinctive of the substrate itself is provably inert for that content**: the index does not feel the disformal deformation (A, by theorem, with the deformation measured at 10⁻¹⁰¹); the spinor algebra does not feel the metric at all (C); the optical metric is historically an *output* of electromagnetism, not an input (D); and the one route where the metric itself generates a gauge field (B) is closed by scale arithmetic, by Witten's chirality theorem, and by the framework's own brane localization.

That is the wall, stated precisely:

> **The substrate, as specified, has no variable whose value or dynamics could select the algebraic data that every successful route needs.** ψ couples to geometry and (disformally) to matter, but to nothing that distinguishes ℂ⊗ℍ⊗𝕆 from any other algebra, χ = −6 from χ = −200, or three copies of H_F from one.

**What would have to be true to pass it** — the concrete open problem this attempt leaves on the table: a *selection dynamics* in which the substrate's own fields fix the adjoined data. The least implausible shape, given the pieces already on the board: a finite spectral triple whose Dirac operator D_F depends on ψ (a moduli-dependent finite geometry), with the v11.4 G₂/G₃ dynamics minimizing the spectral action only at the SM point — correct algebra, χ = −6 topology, three generations. Routes A, C, and E each supply one ingredient; the ψ-dependence is the missing glue, and it is missing from the literature, not just from Tim's papers.

**Per-route status:**

| Route | Content obtained | Substrate contribution | Status |
|---|---|---|---|
| A. Index theory | Generation integer (bookkeeping) | Zero (theorem) | CLOSED as substrate mechanism |
| B. Kaluza–Klein | EM from metric | Negative — excluded by own numbers | CLOSED (scale, Witten, brane choice) |
| C. Division algebras | Full 1-generation representations + chirality (published) | Zero (pointwise algebra) | SOLVED for representations; dynamics OPEN |
| D. Emergent medium | Weyl fermions + U(1); SU(2) in principle | The philosophy itself | OPEN — no SU(3), marginality, LV debt |
| E. Spectral action | Gauge group + Higgs + gravity (published) | Stage only | Benchmark; matching OPEN |

**Bottom line.** Gravity, in this framework, is the *easy* side — v11.4's sector is a consistent, GW170817-surviving EFT. Unification does not fail for lack of cleverness in the metric; it fails at a theorem-shaped wall: metrics, deformed or not, do not contain representation theory. The frameworks that do contain it (Furey, Connes) get it from algebra adjoined by hand. A genuine unification *from this substrate* requires the one object nobody has: dynamics by which the vacuum scalar selects the algebra. Naming that object — a ψ-dependent finite spectral geometry with a spectral-action minimum at the Standard Model — is as far as an honest attempt currently goes.

---

### Sources

- Furey, *Eur. Phys. J. C* **78** (2018) 375 — ℂ⊗ℍ⊗𝕆 ladder symmetries yield G_SM; Furey (2018/19), "Three generations, two unbroken gauge symmetries, and one eight-dimensional algebra"; Gresnigt et al., review of division-algebra approaches (incl. the "representation theoretic rather than dynamical" assessment and the sedenion S₃ family route).
- Volovik, *Phil. Trans. R. Soc. A* (2008), arXiv:0801.0724 — Fermi-point scenario, emergent gauge fields, N = ±2 SU(2), SM Fermi-point marginality; Barceló, Liberati & Visser, arXiv:1206.2397 — analogue spacetimes, Gordon metric (eqs. 2.2–2.5), emergent-gravity limitations.
- Gordon, *Ann. Phys.* **72** (1923) 421 — the optical metric g̃ = g + (1 − 1/n²) u⊗u.
- Weinberg & Witten, *Phys. Lett. B* **96** (1980) 59 — limits on emergent massless spin-1/spin-2.
- Nielsen & Ninomiya, *Phys. Lett. B* **105** (1981) 219; *Nucl. Phys. B* **185** (1981) 20 — fermion doubling.
- Witten, *Nucl. Phys. B* **186** (1981) 412 — KK chirality obstruction; Klein, *Z. Phys.* **37** (1926) 895 — KK charge quantisation and the Planck-scale radius.
- Chamseddine, Connes & Marcolli, *Adv. Theor. Math. Phys.* **11** (2007) 991 — spectral action, m_H ≈ 170 GeV; Chamseddine & Connes (2012), arXiv:1208.1030 — the σ field and m_H ≈ 125 GeV; Connes, *JHEP* **11** (2006) 081 — generations "put by hand."
- Atiyah & Singer (1963) and standard references — index as homotopy invariant of the symbol; Candelas, Horowitz, Strominger & Witten (1985) — N_gen = |χ|/2 for the standard embedding.
- Computations performed for this paper (KK radius vs the v11.4 R_int; disformal deformation parameter at 1 AU; one-generation anomaly bookkeeping) are in `computations.txt` in this folder.
