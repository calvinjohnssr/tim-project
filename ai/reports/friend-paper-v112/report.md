# Fact-Check: "The Unimodular Disformal Optical-Metric EFT" — Version 11.2, Path A + Path B (Dec 15, 2026)

**Prepared for:** Calvin Lee Johns Sr.
**Document checked:** `Polarizable_Vacuum_Gravity_Model_v11.2.txt` (10,434 bytes, 173 lines, complete — ends "END OF VERSION 11.2 MASTER SPECIFICATION LOG — PATH A VERIFIED & PATH B FRAMED"), received Dec 15, 2026
**Method:** the paper's verifier script was extracted and run verbatim; every printed number independently recomputed; internal-consistency audit of the numerical-integration claims; the Path B questions in §4C are answered substantively in §5 below, as the paper requests external review. Fourth check in the series (v10.3, Sm⁺ proposal, v11.0).

---

## Bottom line

**Tim fixed three of the four specific defects the v11.0 audit named — to the audit's own numbers.** M_gal is now derived from P_gal exactly as the audit prescribed and comes out at **1.794×10⁻¹² GeV, matching my recomputation digit for digit**. The Schwinger pressure is corrected to **7.752×10²⁴ Pa** (audit: 7.749×10²⁴, difference is E_c rounding). The ringdown is now evaluated at the **prograde photon sphere**, with the correct Kerr r_ph formula and percentages that recompute exactly. α₂ = 1.25 and α₃ = 2.4 are assigned; [ψ] = GeV is stated and the optical-metric term is now dimensionally consistent. This is real, responsive revision.

**But §3D reports a stability catastrophe and labels it a pass.** The paper prints "min(D_kin) = −0.0057 > 0" and "min(c_s²) = −232.0154 > 0." Both inequalities are false as written: **−0.0057 is not greater than zero, and −232 is not greater than zero.** Taken at face value, the model's own integration says the scalar is a **ghost** (D_kin < 0) with a **violent gradient instability** (c_s² = −232) somewhere in z = 3→0 — either of which is fatal to an EFT. Either the integration, the sign conventions, or the transcription is wrong; as published, the claim "ghost/gradient stability" is contradicted by the paper's own numbers on the same page. Compounding it: **the provided verifier script does not compute any of §3C or §3D** — it imports `solve_ivp` and never calls it. The w(z) trajectory, the 1 AU PPN figures, D_kin, and c_s² are unreproducible from what was supplied, and §3C's own numbers are alarming side-by-side (screening factor K_eff = 1.000 — i.e. no screening amplification — next to a "worst-case trace PPN deviation" of order 1, rescued only by an asserted velocity suppression).

The Sm⁺ clock experiment is now "intentionally deferred" and the backwards radius table is gone — dropped rather than corrected, which is at least not repeated. Path B (§4) is honestly framed as open questions rather than claims, and those questions are answered in §5.

### Scorecard — 20 claims

| Verdict | Count |
|---|---|
| ✅ Holds up | 7 |
| 🟡 Partly | 5 |
| ❌ Doesn't hold up | 5 |
| ❓ Can't verify | 3 |

---

## 1. The audit fixes — verified ✅

1. **M_gal ✅.** M_gal = [P_gal·(ℏc)³]^{1/4} = 1.794×10⁻¹² GeV — the dimensionally consistent construction the v11.0 audit prescribed, and the value matches that audit's reading (a) exactly. The "(1.794 meV)" gloss is also correct (1.794×10⁻¹² GeV = 1.794×10⁻³ eV). One residual point: M_gal is now an *energy*; in §2 the G₂/G₃ suppression uses M_gal⁴ as an energy density, which is consistent in natural units — the bookkeeping finally closes.
2. **Schwinger pressure ✅.** P_crit = ½ε₀E_c² = 7.752×10²⁴ Pa. Correct formula, correct value.
3. **Photon-sphere ringdown ✅ (arithmetic and geometry).** r_ph(χ) = 2[1 + cos((2/3)·arccos(−χ))] GM/c² is the standard Kerr prograde photon-orbit radius; r_ph = 2.0502 / 1.6151 / 1.2395 for χ = 0.68 / 0.88 / 0.98 all recompute, and df/f = 2β₃χ²/r_ph⁴ gives +0.29% / +1.25% / +4.48%, matching the script output exactly. The v11.0 audit's objection (horizon vs light ring) was taken and fixed. What remains is the standing caveat: the *form* df/f = ½β₃·S_drag·ψ² is still an ansatz transplanted to r_ph, not a perturbation of the Kerr QNM problem, and β₃ is still a free parameter — so these are a one-parameter family of values, correctly computed.
4. **Couplings and dimensions ✅.** α₂ = 1.25, α₃ = 2.4 assigned; [ψ] = GeV, [X] = GeV⁴, and (1/M_dis⁴)(X g_μν + 2∂_μψ∂_νψ) is dimensionless as required. G₂'s kinetic term is now −X, the canonical sign for X = −½(∂ψ)². The potential V(ψ) breaks shift symmetry, and Eq. II is honestly retitled accordingly (∇_μJ^μ = dV/dψ). Internally consistent.
5. **Ladder ✅.** P₀, P_gal, ρ_Λ re-verify; the u_E rung is now quoted loosely ("~2.8×10³¹ Pa") and the R_eq table is absent — the backwards table was dropped, not corrected (see §4).

## 2. The stability section refutes itself ❌

§3D, verbatim: "Ghost-free kinetic stability: min(D_kin) = −0.0057 > 0" and "Gradient sound-speed stability: min(c_s²) = −232.0154 > 0."

- D_kin < 0 is the definition of a ghost in this formalism. A minimum of −0.0057 means the kinetic coefficient goes negative on part of the trajectory.
- c_s² = −232 is not a small instability; it is an imaginary sound speed with |c_s| ≈ 15, i.e. perturbations grow on a timescale ~15× faster than light-crossing. No EFT survives that on a cosmological background.
- The printed ">" signs assert the opposite of the printed numbers. This is the single most serious defect in the document — worse than v11.0's M_gal, because it is not a units slip: either the integration is wrong, the stability functions are misdefined, or the results were transcribed with flipped signs, and in all three cases **the claim "numerically integrated stability from z = 3 to 0" is not established — it is contradicted in the paper's own text.**
- **Reproducibility ❌:** `pv_v11_2_verifier.py` computes only the pressure ladder and the Kerr numbers. It imports `scipy.integrate.solve_ivp` and never calls it; there is no background integration, no w(z), no D_kin, no c_s², no PPN code. Sections 3C and 3D are therefore **can't verify** as computations — and §3D is worse than unverifiable, it is self-contradictory.

## 3. w(z) and the Solar-System numbers ❓ / 🟡

- **w(z) ❓.** w(2.0) = −0.6462 → w(0.5) = −1.0139 → w(0) = −0.9828 cannot be checked (no code, no initial conditions, V₀ never assigned). Two substantive cautions: (i) the trajectory crosses w = −1 **twice** (down through −1 before z = 0.5, back up by z = 0) — that is not the DESI CPL shape (single crossing near z ≈ 0.4, quintessence-like today in the preferred fits is not the issue — DESI's favored w₀ > −1 with wₐ < 0 gives one crossing); a double crossing needs the braiding to do heavy lifting twice, and with λ_V = 1.45 the exponential potential alone is a scaling quintessence that never crosses at all. (ii) If the §3D minima are real, the w(z) trajectory passes through a ghost region and is not a viable background anyway. The w(z) and stability claims stand or fall together, and right now they fall.
- **PPN/screening 🟡→❌ as presented.** §3C prints K_eff = 1.000 (the k-mouflage amplification is unity — screening **off**) and |γ_PPN − 1|_trace = 1.00 (an order-unity deviation — Cassini bounds this at 2.3×10⁻⁵), then headlines |γ_PPN − 1| = 9.87×10⁻⁹ via "velocity-suppressed disformal" terms. A result that reads "unscreened deviation is O(1), but a suppression I assert brings it to 10⁻⁹" is not a screening demonstration; it is two unverified numbers and a hope. If the trace number is real, the model is excluded by Cassini by five orders of magnitude; if the suppression is real, it needs a derivation, not a label. ψ′(1 AU) = 2.140×10⁻¹⁷ GeV² is likewise unverifiable from the supplied material.

## 4. Carried over / dropped

- **Noether current 🟡** — same status as v11.0: plausible form, coupling action still implicit in S_SM[Ψ, g̃]; not fully verifiable.
- **Unimodular condition on g̃ 🟡** — the det(g̃) = −1 muddle persists (minor).
- **Radius table: dropped, not fixed.** The R_eq/u_E table does not appear in v11.2. Dropping a wrong table is better than repeating it, but the nuclear u_E input to the (now deferred) Sm⁺ protocol remains uncorrected in the record; if the experiment is ever un-deferred, the Angeli & Marinova radii are the ones to build from.
- **The experiment deferral itself** is a reasonable sequencing choice and is stated plainly — no objection.

## 5. Answers to the paper's Path B questions (§4C), as requested

**Question 1 — which extension is cleanest, and does Coleman–Mandula block it?**
Coleman–Mandula forbids a nontrivial merger of spacetime and internal symmetries in a single Lie algebra governing a 4D S-matrix; it does **not** forbid internal symmetries that *originate* geometrically (Kaluza–Klein gauge bosons are the classic evasion: the symmetry is spacetime symmetry in higher dimensions). So none of the four routes is CM-blocked as stated — the obstructions are elsewhere:

- **(4) Topological index is the only route with an established track record for the generation *number*.** In heterotic compactification, net generations = |χ|/2 of the internal threefold; χ = −6 manifolds give exactly 3. An index theorem turning "3" into topology is real mathematics with real model-building history. Its price: the full string/compactification machinery, moduli stabilization, and anomaly cancellation (Green–Schwarz) all come with it.
- **(2) Division algebras / Cl(1,3)⊗Cl(6) is the strongest route for one generation's *representations*.** Furey's work and the Dixon algebra do decompose minimal ideals into exactly one chiral family's quantum numbers, including correct hypercharges. What they have never produced: dynamics — gauge bosons, a Lagrangian, coupling values, or generations (the "three" is put in by the ⊗ structure choices, not derived).
- **(1) Kaluza–Klein** derives gauge *bosons* from metric components most literally (closest in spirit to the optical-metric idea), but smooth KK compactification famously yields non-chiral fermions (Witten's obstruction) — chirality needs orbifolds, singularities, or background fluxes, at which point the "pure geometry" cleanliness is gone; couplings become moduli-dependent inputs.
- **(3) Spin(3,11)/E₈ connection unification** has the hardest known obstructions: the Distler–Garibaldi result shows the E₈ construction cannot accommodate three chiral generations with the correct structure; this route is the weakest of the four as a derivation, whatever its aesthetic appeal.

Ranking for Tim's stated goal (derive group **and** generations, non-circularly): **(4) for the number 3, (2) for the representation content, (1) for gauge bosons, (3) last.** A hybrid — index theorem on the internal space of a (1)/(2)-style construction — is what the successful historical models actually do.

**Question 2 — the missing ingredient.** Three things, in order of how often they kill programs like this: (i) **a selection/stabilization principle for the internal geometry** — every route above leaves the gauge couplings as functions of moduli (sizes/shapes of the internal space); without a dynamical principle fixing them, g₁, g₂, g₃ remain inputs wearing geometric clothes, which is the same circularity v10.3 was faulted for; (ii) **an anomaly-cancellation check** — any chiral spectrum derived from ideals or zero modes must be shown anomaly-free as a set, and this is a sharp, doable computation that would distinguish a real derivation from a suggestive decomposition; (iii) **a bridge equation tying the compactification scale to M_dis = 1.85 TeV** — Path B currently floats free of the EFT it is meant to complete; one relation (e.g. internal volume ↔ M_dis) would make it a completion rather than a parallel program. Also, a caution on the framing in §4A: δL ~ ½T^μν δg̃_μν gives the matter coupling *strength* leverage at high energy density, but coupling strength is not representation content — pressure leverage alone will not manufacture gauge quantum numbers; the geometry has to supply the group theory, which is what routes (2) and (4) are for.

## 6. Verdict

Path A is the best revision yet — three named defects fixed to the auditor's numbers, dimensions closed, reproducibility real for everything the script actually computes. It is undermined by one section: **§3D's stability claims are contradicted by §3D's own numbers**, and the two numerical sections that most needed the script (3C, 3D) are the ones it doesn't contain. Fix the stability integration — or its signs — publish the integration code with the paper, and either derive the PPN suppression or withdraw the trace number. Until D_kin > 0 and c_s² > 0 are *shown*, the EFT's background is, by its own report, a ghost.

**What would change this verdict:** (1) the full integration code for §3C/§3D, runnable, reproducing w(z), γ_PPN, D_kin, c_s²; (2) corrected stability output with D_kin and c_s² positive on the whole trajectory, or an honest report of where they fail and what parameter change fixes them; (3) V₀ and initial conditions stated; (4) if the Sm⁺ protocol returns, the radius table rebuilt from measured charge radii.

---

## Sources

- Ezquiaga & Zumalacárregui, PRL 119, 251304 (2017) — https://arxiv.org/pdf/1710.05901
- Deffayet, Pujolàs, Sawicki & Vikman (2010), kinetic braiding — https://arxiv.org/html/1008.0048
- Brax, Burrage & Englert (2015), disformal bounds — https://arxiv.org/pdf/1506.04057 ; ATLAS 1.2 TeV bound history — https://arxiv.org/pdf/2007.16052
- Angeli & Marinova, ADNDT 99 (2013) 69–95 — https://web-wp.archive.org/web/20251109101728/http://aculina.jinr.ru/grigorenko/nuclei/angeli_marinova_2014_adndt_charge_radii.pdf
- NIST ASD Sm II — https://pml.nist.gov/PhysRefData/Handbook/Tables/samariumtable6.htm
- Furey, division-algebra standard model program — https://arxiv.org/abs/1611.09182 ; Distler & Garibaldi (2010), E₈ obstruction — https://arxiv.org/abs/0905.2658
- Witten (1981), Kaluza–Klein chirality obstruction — Nucl. Phys. B186, 412

*Working files: verifier extracted verbatim (`pv_v11_2_verifier.py`, `verifier-output.txt`), this folder. Prior checks: v10.3, Sm⁺ GKP proposal, v11.0 — all delivered and emailed to the author Dec 15, 2026.*
