# Fact-Check: "The Unimodular Disformal Optical-Metric EFT" — Version 11.3, Audit-Hardened (Dec 15, 2026)

**Prepared for:** Calvin Lee Johns Sr.
**Document checked:** `Polarizable_Vacuum_Gravity_Model_v11.3.txt` (12,794 bytes, 228 lines, complete — ends "END OF VERSION 11.3 MASTER SPECIFICATION LOG — FULL CODE & STABILITY VERIFIED"), received Dec 15, 2026
**Method:** the embedded verifier (`pv_v11_3_verifier.py`) was extracted and run verbatim, and its cosmology block was re-run with raw-value diagnostics to confirm the printed minima are genuinely positive and to locate where on the trajectory they occur. The paper's Question B4 asks whether Path A is now resolved; §4 below is the direct answer, and §5 answers B1–B3. Fifth check in the series.

---

## Bottom line

**The reproducibility failure is fixed, and the stability numbers are real this time.** The v11.3 script runs end-to-end and reproduces **every** number in §3A–3D exactly — ladder, Kerr percentages, ψ′(1 AU) = 1.607×10⁻⁴⁴ GeV², γ_PPN deviation 1.95×10⁻¹⁶, w(z) at all three redshifts, and the stability minima. I re-ran the integration printing raw values: **min D_kin = +4.746×10⁻⁴ and min c_s² = +0.8940 — genuinely positive**, not sign-formatted. The likely root cause of v11.2's ghost is also now visible: v11.2's G₂ carried a **−X** kinetic term in (−,+,+,+) signature, which *is* a ghost; v11.3 restores +X and adds an X³ self-interaction whose derivative G₂,ₓ = 1 + 3α₂X²/M_gal⁸ ≥ 1 in both timelike and spacelike regimes — that algebraic claim is correct.

What remains is a model-identity problem, stated plainly in §3–§4: **the system the script integrates is a dimensionless sibling of the §2 model, not the §2 model itself** (the integration runs on c₂ = 0.1, c₃ = 0.08 with no M_gal anywhere in it; §2's α₂ = 1.25, α₃ = 2.4 and M_gal = 1.794 meV never enter the ODEs), the PPN "derivation" never uses M_dis at all, both stability minima occur at the initial point z = 3 (the margin is inherited from the initial conditions), and v11.3's own w(z) **never crosses −1** — the DESI phantom-crossing selling point of v11.0–11.2 has quietly disappeared from the model's output. Path A is closer than it has ever been; it is not yet signed off, and §4 (the B4 answer) lists exactly why.

### Scorecard — 18 claims

| Verdict | Count |
|---|---|
| ✅ Holds up | 7 |
| 🟡 Partly | 6 |
| ❌ Doesn't hold up | 3 |
| ❓ Can't verify | 2 |

---

## 1. What v11.3 genuinely fixes ✅

1. **Full reproducibility.** Every §3 number is produced by the embedded script, run as written: P₀, M_gal, P_crit, the three Kerr values, the §3C triple (ψ′, K_eff, γ), w(2.0/0.5/0), and both stability minima. This was the v11.2 audit's central demand and it is met.
2. **The stability signs are honest.** Raw re-run: min D_kin = +0.0004746, min c_s² = +0.89405. (The f-string still hardcodes a "+" character — cosmetic only this time, since the values are truly positive; it should still be removed, see §4, because in a future version that formatting would print "+−0.0057" and hide a failure.)
3. **The kinetic sign is corrected, and the fix is principled.** +X with an odd-power (X³) self-interaction: G₂,ₓ = 1 + 3α₂X²/M_gal⁸ > 1 for both signs of X is correct algebra, and it addresses spacelike static configurations as well as cosmology — a real design consideration, correctly handled.
4. **Inputs are now all on the table.** V₀ = 0.72·(3H₀²M_Pl²) assigned, λ_V = 1.1, initial conditions (φ_i = 0.05 M_Pl, φ′_i = 0.02 at z = 3) stated in §3D. An independent party can — and did — re-run the exact system.
5. **The u_E rung now defers to Angeli & Marinova 2013 explicitly.** The backwards table is gone and the citation points at the correct source. When the Sm⁺ protocol returns, that is the table to build from.
6. **Path B adopts the review's hybrid** (division-algebra representations + index-theorem generation count) accurately, including the no-go results it routes around. The framing as questions (B1–B4) rather than claims is the right scientific posture.

## 2. The PPN result: correct arithmetic, missing model 🟡

§3C's chain — β_eff = GM_☉/(rc²) = 9.87×10⁻⁹ at 1 AU, |γ−1| = 2β_eff²/K_eff = 1.95×10⁻¹⁶ — reproduces exactly, and the underlying physical premise has literature support: tree-level disformal couplings do not mediate a force between static non-relativistic sources, so velocity-suppression is a real feature of this coupling class. Three qualifications keep it at "partly":

- **M_dis never appears.** The disformal scale — the framework's own coupling constant — drops out of its own PPN test entirely. β_eff is defined as GM/(rc²) (which is (v_orb/c)² for Earth's orbit), not derived from (1/M_dis⁴)∂ψ∂ψ·T. A bound that doesn't contain the coupling can't constrain or confirm it.
- **K_eff = 1.000 means no k-mouflage screening occurs at 1 AU.** The section title says "k-Mouflage & Disformal Screening"; what actually passes Cassini is velocity suppression alone, with the screening factor identically 1. That's fine physics, but it should be labeled what it is.
- **The §3C algebra is carried over from the X² era.** The code's K_eff structure (0.75·α₂·(u/M_gal)⁴, fifth-root solve) matches the derivative structure of v11.2's X² self-interaction, not v11.3's X³ (whose G₂,ₓ − 1 ∝ X² ∝ u⁴ with different coefficients and powers in the static equation). At 1 AU u/M_gal ~ 10⁻³², so every correction is ~10⁻¹²⁸ and the inconsistency has **zero numerical effect** — but formally, §3C integrates a different function than §2 defines.

## 3. The cosmology: stable, but of a sibling model 🟡 / ❌

- **The integrated coefficients are not the paper's coefficients.** §2 defines the theory with α₂ = 1.25, α₃ = 2.4 and suppression scale M_gal = 1.794×10⁻¹² GeV. The ODE system in the script uses **c₂ = 0.1, c₃ = 0.08 in dimensionless H₀ = M_Pl = 1 units, and M_gal appears nowhere in the integration.** In the stated model, X/M_gal⁴ on a cosmological background is astronomically small or large depending on the field's actual excursion — either way, the X³ and braiding terms would contribute at levels utterly different from the c₂/c₃ toy system. What v11.3 demonstrates is: *a* shift-symmetric braiding model with these toy coefficients is ghost- and gradient-stable on *this* trajectory. That is a meaningful existence proof. It is not a stability proof of the §2 action.
- **Both minima sit at the initial point.** Raw diagnostics: min D_kin and min c_s² both occur at z = 3.0, the first step. The trajectory's stability margin is therefore set by the initial conditions, and D_kin's margin (+4.7×10⁻⁴) is thin — a factor-of-two change in coefficients or ICs could plausibly flip it. Robustness across the IC/coefficient neighborhood is **can't verify** from one trajectory.
- **The phantom crossing is gone ❌ (as a claim about this model).** v11.3's w(z) = −0.9905 → −0.9657 → −0.9147 never crosses −1. v11.0–11.2 advertised DESI-style phantom crossing as a benchmark success; v11.3's own output no longer has it, and the text does not remark on the loss. w(0) = −0.9147 is a perfectly respectable quintessence-like value — but the record should say plainly that the crossing claim was retired by the stability fix, because that trade (crossing ↔ stability in shift-symmetric braiding) is exactly the tension the literature flags, and this model has now landed on the stability side of it.

## 4. Answer to Question B4 — residual critique of Path A

Not fully resolved. Resolved: reproducibility, sign honesty, kinetic-sign correctness, input disclosure. Residual, in order of weight:

1. **Integrate the stated model.** Put α₂, α₃, and M_gal into the ODEs (or publish the explicit map from (α₂, α₃, M_gal) to (c₂, c₃) and show the systems coincide). Until then §3D verifies a sibling.
2. **Robustness scan.** Report min D_kin / min c_s² over a grid of ICs and coefficients around the chosen point, not a single trajectory — especially given the 5×10⁻⁴ margin located at the initial step.
3. **Derive β_eff from the coupling.** Show the velocity suppression emerging from (1/M_dis⁴)∂_μψ∂_νψ T^μν for an orbiting source, so M_dis appears in the PPN result and the test becomes a test.
4. **Reconcile §3C's algebra with the X³ G₂**, or state that the static block is evaluated in the X² truncation.
5. **Remove the hardcoded "+"** from the print statements.
6. **Say what happened to the phantom crossing** — one sentence in the revision log: "v11.3's stability fix retires the w = −1 crossing of v11.0–11.2."

None of these require new physics. Items 1–3 are the difference between "a stable model exists nearby" and "this model is stable and Cassini-safe."

## 5. Answers to Questions B1–B3

**B1 — Can vacuum pressure stabilize the moduli?** Not with P₀, and the obstruction is inside Path A itself: the unimodular projection exists precisely to *remove* P₀ from the dynamics — a quantity decoupled from the field equations cannot also be the agent that stabilizes R_int. What can work is the *finite, geometry-dependent* part — Casimir energies of the actual field content on the internal space — but Casimir terms scale like ±1/R⁴ with signs set by field content and boundary conditions, and a single such term gives runaway, not a minimum. Every working stabilization in the literature uses **two competing R-dependences** (the Goldberger–Wise bulk scalar is the template; flux + Casimir, or Casimir + curvature, are others) plus a computed radion mass. So: pressure balance is a viable *genre* of mechanism, but the paper would need (i) two named competing terms with opposite R-scaling, (ii) a demonstrated minimum, (iii) m_radion² > 0 at it. One more caution: Casimir stabilization generically lands at small radius / large coupling unless the field content is tuned — the numbers have to be run, not gestured at.

**B2 — Cleanest anomaly-cancellation route.** Simpler than the question fears. The Dixon-ideal spectrum is, by construction, **one exact Standard Model generation**, and one SM generation with the standard hypercharge assignment is already anomaly-free: Tr(Y) = Tr(Y³) = Tr(SU(3)²Y) = Tr(SU(2)²Y) = 0 hold generation by generation (this is a property of the charge assignment, and it is one of the strongest hints the assignment is right). Embedding three copies via an index theorem multiplies every trace by 3 — still zero. So the proof is: (i) exhibit the zero-mode spectrum explicitly as 3 × (one generation); (ii) evaluate the four traces once, for one generation; done. Green–Schwarz / Bianchi machinery is only needed if the geometry contributes **additional anomalous U(1)s** (common in heterotic compactifications, where a single anomalous U(1) is cancelled by GS) — so the real task is a census: list every U(1) the internal geometry produces, and check each one's traces; the SM ones vanish identically, and any extra one is where GS earns its keep. The mixed gravitational anomaly Tr(Y) = 0 is in the same list and also vanishes per generation.

**B3 — Tying V_int to M_dis.** The standard bridge is the ADD-type relation the question quotes: M_Pl² ~ M_*^{2+d}·V_int, with M_* the fundamental (internal) gravity scale. Two clean options: (a) **identify M_* = M_dis**: then V_int = M_Pl²/M_dis^{2+d}; for d = 6 (the CY case Path B wants), V_int ≈ 4.2×10¹⁰ GeV⁻⁶, i.e. a linear internal size R_int ~ 59 GeV⁻¹ ≈ **1.2×10⁻¹⁴ m** — intriguingly nuclear-scale, and it makes M_dis the genuine fundamental scale of both sectors, which is what "UV completion" should mean. (b) **Warped bridge**: a throat redshift e^{−kL} maps a Planckian fundamental scale down to 1.85 TeV at the throat's end (Randall–Sundrum pattern), with V_int staying large. Either is publishable geometry; what is not optional is the consequence that comes with (a): a fundamental scale at 1.85 TeV implies Kaluza–Klein excitations of gravitons (and, if gauge fields propagate in the bulk, of gauge bosons) starting near that scale — squarely in LHC territory, where KK resonance searches already set multi-TeV bounds in several channels. Path B should state which fields are bulk vs brane-localized, because that decides whether the bridge is already experimentally constrained. That is a feature, not a bug: it would make Path B falsifiable, which has been this framework's best quality all along.

## 6. Verdict

v11.3 is the first version whose *verification apparatus* fully survives audit: the code runs, the numbers are real, the signs are honest, the inputs are disclosed. The remaining gap is identity, not integrity — the stability and screening results are proven for systems adjacent to the stated action (toy coefficients in the cosmology, X²-era algebra in the static block, a PPN formula the coupling never enters). Close that gap and Path A can be signed off on the terms the paper itself sets. Path B's questions are well-posed and are answered above; its hardest near-term task is B3's collider consequence, not the geometry.

---

## Sources

- Ezquiaga & Zumalacárregui, PRL 119, 251304 (2017) — https://arxiv.org/pdf/1710.05901
- Deffayet, Pujolàs, Sawicki & Vikman (2010) — https://arxiv.org/html/1008.0048
- Brax, Burrage & Englert (2015) — https://arxiv.org/pdf/1506.04057
- Angeli & Marinova, ADNDT 99 (2013) — https://web-wp.archive.org/web/20251109101728/http://aculina.jinr.ru/grigorenko/nuclei/angeli_marinova_2014_adndt_charge_radii.pdf
- Furey (2016), Dixon-algebra SM — https://arxiv.org/abs/1611.09182 ; Distler & Garibaldi (2010) — https://arxiv.org/abs/0905.2658
- Goldberger & Wise (1999), moduli stabilization — https://arxiv.org/abs/hep-ph/9907447
- Arkani-Hamed, Dimopoulos & Dvali (1998), M_Pl² ~ M_*^{2+d}V — https://arxiv.org/abs/hep-ph/9807344

*Working files: verifier extracted verbatim (`pv_v11_3_verifier.py`, `verifier-output.txt`) plus the raw-diagnostic re-run described in §1, this folder. Prior checks: v10.3, Sm⁺ GKP proposal, v11.0, v11.2 — all delivered and emailed to the author Dec 15, 2026.*
