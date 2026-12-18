# Standalone Fact-Check: "UDO-EFT V4 — The Framework at Its Strongest (Revised Specification)"

**Document checked:** `udo-eft-v4-revised-specification.txt` (24,709 bytes), received as the attachment to Tim Reynolds' no-subject email of Dec 16, 2026, 20:31 CST, forwarded by Calvin.
**Standard:** standalone — this document judged on its own contents only. No credit or blame imported from the series record; every claim re-earned from what is printed here; external results the document invokes verified against primary sources. Where a comparison is required by the check itself (what the revision changed against the V4 it revises; what a real perturbation closure contains), the comparison baseline is named at the point of use.
**Recomputation:** `recompute.py` / `recompute-output.txt` in this folder — every load-bearing number below that carries its inputs in the document was recomputed from those inputs.

## Scorecard — 40 claims: 25 hold up · 7 partly · 4 don't hold up · 4 can't verify

| # | Claim (short form) | Verdict |
|---|---|---|
| 1 | §1.1 Membrane paradigm / fluid–gravity lineage, η/s = 1/4π | Holds up |
| 2 | §1.2 Extremal floor theorem-grade; max force/power flagged conjectures | Holds up |
| 3 | §1.2 Planck pressure P_Pl = 4.63×10¹¹³ Pa (= P₀ bookkeeping) | Holds up |
| 4 | §1.3 Gordon–Plebanski direction; reversed direction closed | Holds up |
| 5 | §1 CMB-in-place CLOSED — FIRAS T, μ, y figures | Holds up |
| 6 | §1 Two-black-hole stream CLOSED — isotropy argument | Holds up |
| 7 | §1.4 Solitons under Derrick's gate, bounded use | Holds up |
| 8 | §1.5 Scale regimes = RG flow; fractality closed at ~70–100 Mpc | Holds up |
| 9 | §2.1 Domènech–Ganz classification; "M_DM = 0" restated as composition/input | Holds up |
| 10 | §2.2 Optical metric "dimensionless" via the added X-convention note | Partly |
| 11 | §2.2 Conformal factor gives a linear static source ∝ βM/(4πM_Pl r²), no Φ_N factor | Holds up |
| 12 | §2.2 ψ̇/M_Pl = 2.7×10⁻¹¹ yr⁻¹ | Can't verify |
| 13 | §2.2 Oklo bound ⇒ β ≤ 4×10⁻⁸ | Holds up |
| 14 | §2.2 Clock/quasar channels ⇒ β ≤ 4×10⁻⁶, 1×10⁻⁵ | Can't verify |
| 15 | §2.2 γ(r)−1 profile reproduces its three radial values and the allowed-β null | Holds up |
| 16 | §2.2 Audit note: the r^{8/5} exponent is an unresolved inconsistency | Partly |
| 17 | §2.2 Rule 20 note superseding the repair's static estimators | Holds up |
| 18 | §2.2 α₁, α₂ owed; no preferred-frame claim made | Holds up |
| 19 | §2.3 w(z) trajectory and its CPL equivalence | Holds up |
| 20 | §2.3 Trajectory stands 2.33σ (w₀) / 2.75σ (wₐ) from DESI+CMB centrals | Partly |
| 21 | §2.3 Closed form (4π/√3)M_dis⁸/M_Pl⁴ = 2.513×10⁻⁴⁷ GeV⁴ | Partly |
| 22 | §2.3 Closed form sits 0.06% from Planck's ρ_DE at C_1loop = 1 | Holds up |
| 23 | §2.3 The printed value needs C_1loop = 1.00436 | Can't verify |
| 24 | §2.3 Higgs portal transmits δV ≈ 4×10⁵² ρ_DE | Holds up |
| 25 | §2.3 Λ = 0 a choice; V₀ a fit | Holds up |
| 26 | §2.4 c_{s,A}² formula, zero at c₂ = 0, pole at c₂ = −2/3 | Holds up |
| 27 | §2.4 Regulator correction ~1.2×10⁻⁸⁵ at k = 0.2 h Mpc⁻¹ | Can't verify |
| 28 | §2.4 ω_{A,stiff} = 0.11944 inserted; pure aether sources only ∝ c₁₂₃H² | Holds up |
| 29 | §2.4 GDM table: w_A = +0.006 / +0.029 / +0.010 | Holds up |
| 30 | §2.4 GDM table: ρ_A deviations −0.67% / −4.93% / −7.40% | Holds up |
| 31 | §2.4 Background exchange equations with ±a·Q_conf | Holds up |
| 32 | §2.4 Q^μ decomposition as the frame-fixing definition | Holds up |
| 33 | §2.4 Gauge-transformation formulas for δψ and δQ⁰ | Partly |
| 34 | Header: the revision pass supplied "covariant perturbation closure" | **Doesn't hold up** |
| 35 | Header: "completion of the §2.4 computational agenda" | **Doesn't hold up** |
| 36 | Header: "dimensional/exponent checks" as a completed pass | **Doesn't hold up** |
| 37 | Header: "Mathematical consistency" (of the revision as a whole) | Partly |
| 38 | §2.4 Agenda item (5) as revised | Partly |
| 39 | §2.4 DES Y6 S₈ = 0.789 ± 0.012 | Holds up |
| 40 | Preamble: "the strongest complete statement"; cross-references to §§2.5, 2.7, 4.x | **Doesn't hold up** |

---

## 0. Completeness — read this first

**The document as received is incomplete, and the check proceeds on that basis.** The file ends at §2.4's computational-agenda item (5) — mid-sentence flow, no closing section, no END marker. The project's own V4, which this document revises, continues from exactly that point with the rest of §2.4 (the Φ architecture, the cluster resolution), then §2.5 (electromagnetic sector), §2.6 (Chern–Simons sector), §2.7 (ultraviolet sector), §2.8 (resonance), §3 (benchmark scorecard), §4 (failure map), and §5 (plain verdict). **None of that is in the document as received.** At least six internal cross-references dangle: the preamble points to §§4.1 and 2.7 for its Rule 20 closures; §1.3 says the photon sector is "incorporated in §2.5"; §1.5 cites "the framework's own two-stage RGE work (§2.7)"; §2.1 defines the theory by "the action of §2.2–§2.7"; §2.4 rests its closure on "the point §2.5 makes structural." Those sections do not exist in this artifact.

Per the completeness rule, this check verdicts only what is present (§§1–2.4 through agenda item 5, plus the preamble's claims about the whole). The absent sections are neither credited nor faulted on content — but the preamble's description of the document as "the strongest **complete** statement" is itself a claim about the artifact received, and it fails (item 40).

## 1. Credit first — what this document gets right

The inherited body of the document is strong, and the revision preserves it intact. A word-level diff against the project's V4 (§§1–2.4) shows the text is carried over faithfully apart from the specific insertions and edits catalogued in §4 below — no number was altered in transcription, no status tag was silently upgraded in the body. Specifically:

- **Every recomputed number that carries its own inputs reproduces.** The γ(r) profile's three radial values (−1.2×10⁻⁹ at the Cassini ray, −6.5×10⁻⁷ at Mercury, −3.0×10⁻⁶ at 1 AU, all at β = 1) and its allowed-coupling null (−4×10⁻¹⁵ at β = 4×10⁻⁸) recompute exactly from the printed formula. The Oklo bound β ≤ 4×10⁻⁸ follows exactly from the printed drift rate and bound. The GDM table — the exchange law's w_A at three epochs and the density deviations −0.67% / −4.93% / −7.40% — reproduces to the printed digits from ε_ex = 0.08, a_c = 0.676. The Higgs-portal liability δV ≈ 4×10⁵² ρ_DE recomputes (4.2×10⁵²). The Planck pressure is exact (4.633×10¹¹³ Pa from c⁷/ħG²).
- **The honest statuses survive the revision.** Λ = 0 printed as a choice, V₀ as a fit, the density as an input, "M_DM = 0" restated as a composition statement, α₁/α₂ scoped as owed with no preferred-frame claim made in their absence. A revision pass was the moment those could have been quietly upgraded; they were not.
- **The two closed philosophy claims are closed with the right evidence** (FIRAS blackbody and distortion bounds, T(z) = T₀(1+z), isotropy at 10⁻⁵), and the five rigorous addresses are stated at their correct strength, including the direction of the Gordon–Plebanski implication.
- **Two of the revision's genuine additions are correct** (see §4): the c₂ = −2/3 denominator-pole note in the sound-speed formula, and the statement of what a covariant closure of the exchange sector *requires* — as a specification.

## 2. The header's four completion claims — the document's central failure

The revision's entire claim to be a *revision* is one line: "Revision pass: Mathematical consistency, covariant perturbation closure, dimensional/exponent checks, and completion of the §2.4 computational agenda." Checked one by one against the body:

**"Covariant perturbation closure" — doesn't hold up (item 34).** A perturbation closure is a set of equations: the perturbed continuity and Euler equations for the components, the perturbation of the exchange (δQ), and a statement of the frame in which the transfer four-vector is defined. This document prints **none of them**. There is no equation for δ_A, none for θ_A, none for δψ, no relation closing δQ, and no frame choice made. What §2.4 actually contains is a paragraph headed "Covariant closure **requirement**" which states, correctly, what a closure would have to supply: a covariant Q^μ, a fixed frame, joint evolution, gauge verification. Its own verbs give it away — "implementation in a Boltzmann solver **requires** an explicit covariant definition…". A requirements specification is legitimate and this one is competently written (items 31–33), but it is the *opposite* of a closure: it is a list of what is missing.

What a closure of this system actually looks like is now a matter of record in the project's growth run (`growth-run/deltaQ-derivation.md`), whose derivation was performed independently of this document. It establishes: (i) the printed action contains no term that generates Q at all — ρ_A is constraint/inserted dust with no Lagrangian density to vary — so δQ cannot be derived from the action as printed, only completed at fluid level; (ii) the law's own form (a conversion rate Γ(a) = 3Hε_ex u e^{−u} that is a function of time alone) **forces** the closure δ𝒬 = 𝒬·δ_A, making the condensate's perturbed continuity equation source-free; (iii) the one freedom covariance leaves is the **frame** of Q^μ, giving two inequivalent completions (transfer along the condensate's own flow — perturbations then exactly CDM's — or along ψ's flow, which adds a rocket term −ℋq(θ_A − θ_ψ) to the Euler equation), carried as a declared systematic and both scored. The revised specification contains no trace of any of this: not the forced closure relation, not the frame ambiguity its own paragraph gestures at ("fixing the frame" is named as a requirement and then not fixed), and not the no-generating-term result that determines what "closure" can even mean here. The comparison is not imported credit — it is the contents test the document's own header invites: the closure the header claims is not in the document, and the document's requirements paragraph does not substitute for it.

**"Completion of the §2.4 computational agenda" — doesn't hold up (item 35).** The document's own §2.4 refutes this in its own words: "Whether it earns its parameter is a computation, and the deeper pass (§5) costed it as a gated engineering plan, which V4 **adopts as the framework's computational agenda** (deliverable D2)" — followed by the five gated items in future form. No gate result, no spectrum, no χ², no evidence figure appears anywhere in the document. An agenda reprinted is not an agenda completed. (For the record, and again as contents context rather than credit: the project's growth run has since executed stages 1–3 of this agenda with gates passed and stage 5 pending — none of those results is in this document either.)

**"Dimensional/exponent checks" — doesn't hold up as a completed pass (item 36).** The body's own audit note states the opposite: "Verifying the exact radial exponent and explicit mass-dimension factors in the screened/PPN derivation **remains a required mathematical check**." A pass cannot be both completed (header) and still required (body). The pass also missed a live dimensional question in the text it was checking (item 10, below).

**"Mathematical consistency" — partly (item 37).** The inherited text is internally consistent. The revision's header is not consistent with its body (items 34–36), and one of its edits silently weakens the document it revises (item 38). A consistency pass that introduces a header/body contradiction has not established consistency.

## 3. The numbered findings in detail

**Item 10 — the metric's dimensions (partly).** The revision adds a parenthetical fixing X ≡ −½g^μν∂_μψ∂_νψ "so [g̃_μν] is dimensionless." The formula *is* dimensionally consistent — but not because of the sign convention. It is consistent under the standard assignment [X] = mass⁴ (a canonical scalar of mass dimension 1), which makes both X·g_μν/M_dis⁴ and 2∂_μψ∂_νψ/M_dis⁴ dimensionless. The sign convention fixes the *sign* of X, not its dimension; the parenthetical misattributes the fact it asserts. And the claimed dimensional pass did not examine §2.3, where the same X appears in G₃ = (α₃/M_gal⁴)X: with [X] = mass⁴, the standard Horndeski dimension count for ℒ₃ = G₃□ψ requires [G₃] = mass¹, so the printed coefficient is one mass power short unless α₃ itself carries a mass dimension — which the document nowhere assigns. **Exact fix:** declare [X] = mass⁴ and the dimension of α₃ at first use (or write the G₃ coefficient in the dimensionally standard form); correct the parenthetical to credit the mass assignment, not the sign convention.

**Item 16 — the audit note's exponent worry (partly).** The revision's new audit note observes that γ(r)−1 ∝ r^{+8/5} "differs from the naive radial power of a u ∝ r^{−2/5} profile (whose gradient scales as r^{−7/5})" and flags the exponent for verification. The caution is legitimate; the implied tension is not. γ−1 in this derivation does not follow ∇u — it follows the **force ratio**, which scales as β^{6/5}r^{8/5}. The sentence saying exactly that ("the force ratio as β^{6/5} r^{8/5}, and γ is scale-dependent, not a constant") was present in the V4 text being revised — and the revision **deleted it**, then flagged the gap the deletion created. The exponent's provenance was in the document all along. **Exact fix:** restore the force-ratio sentence; the audit note then reduces to what it should be — a pointer to the deeper-pass derivation, not an open inconsistency.

**Items 12, 14, 23, 27 — can't verify (the document doesn't carry its inputs).** ψ̇/M_Pl = 2.7×10⁻¹¹ yr⁻¹ (item 12) is the load-bearing input to the β bound, but no trajectory derivative is printed from which to recompute it; the clock and quasar β bounds (item 14) are stated without the channel drift rates that produce them; C_1loop = 1.00436 (item 23) is asserted as "needed" with no computation shown (and its fourth power, 1.0176, does not map onto either ρ_DE variant printed or published, so the figure cannot be reconstructed from the document); the regulator correction ~1.2×10⁻⁸⁵ (item 27) appears with no regulator formula. Each is attributed to an external project document ("the deeper pass," "v3's corrected figure"). Under the standalone standard, a document that asks to be read as a self-contained specification must carry or cite these; as printed they are unverifiable from its contents. **Exact fix:** print the one-line computation behind each figure, or cite the specific external source at the figure.

**Item 20 — the DESI pulls (partly).** The trajectory's distance from the DESI+CMB centrals is printed as 2.33σ (w₀) / 2.75σ (wₐ), with neither the centrals nor the errors printed. Against the published DESI DR2 + CMB combination, (w₀, wₐ) = (−0.42 ± 0.21, −1.75 ± 0.58), the document's own CPL-equivalent point (−0.8465, −0.2098) stands at **2.03σ / 2.66σ** (recompute §7). The direction and rough size are right; the w₀ figure is overstated by 0.3σ against the named combination, and the document gives the reader no way to reproduce either number. **Exact fix:** print the centrals and errors used, or adopt 2.03σ / 2.66σ for the DESI DR2 + CMB combination.

**Item 21 — the closed form (partly).** (4π/√3)M_dis⁸/M_Pl⁴ = 2.513×10⁻⁴⁷ GeV⁴ reproduces to 0.04% — **with the reduced Planck mass** (2.435×10¹⁸ GeV). With the unreduced M_Pl the same formula gives 3.98×10⁻⁵⁰ GeV⁴, off by a factor of ~630. The document uses "M_Pl" throughout without declaring the convention, in a formula whose entire interest is the numerical coincidence. (The companion claim, item 22 — that the value sits 0.06% from Planck's ρ_DE — **does** hold: against Planck 2018's centrals ρ_DE = 2.5145×10⁻⁴⁷ GeV⁴, the distance is −0.06%. Noted for the record: against the document's own adopted Ω_DE,0 = 0.68645 at H₀ = 67.4, the distance is −0.43%.) **Exact fix:** declare M_Pl ≡ reduced Planck mass at first use.

**Item 33 — the gauge formulas (partly).** The background exchange equations (item 31) are the standard coupled-fluid equations in correct form (with Q_conf's definition left implicit — it should be tied to Q^μ explicitly). The decomposition Q^μ = −(u_νQ^ν)u^μ + ℱ^μ (item 32) is the standard frame decomposition, correctly presented as a definition. The gauge parameter α = (h′ + 6η′)/(2k²) and the scalar law δψ_S = δψ_N − ψ̄′α are the standard Newtonian↔synchronous forms. The δQ⁰ law as printed — δQ⁰_S = δQ⁰_N + (Q̄⁰)′α − Q̄⁰Φ — does **not** follow from the Lie-derivative rule under any single convention the document states: that rule gives δQ⁰ → δQ⁰ − (Q̄⁰)′α + Q̄⁰α′ (signs per the generator's convention), and the printed version flips the first term's sign and replaces α′ with −Φ, with no derivation and no stated convention under which both moves are licensed. As printed it is an assertion, not a checked transformation — in a paragraph whose purpose is to specify that gauge invariance be "checked." **Exact fix:** derive the δQ⁰ law from £_ξQ^μ with the α convention stated, or re-present the formula as one of the requirements to be verified (which is what the paragraph's own framing supports).

**Item 38 — agenda item (5) (partly).** Against the V4 text it revises, the revision's item (5) does two things at once. It *strengthens* the stated data — "CMB data (temperature, polarization, and lensing spectra)" replaces V4's "CMB distance priors + full-shape BAO + SNe + fσ₈" — a legitimate ambition. And it *silently deletes* four disciplines and one registration from the same item: the priors-fixed-across-models requirement; the Δln Z prior-sensitivity reporting; the exclusion of simulation-based inference; the CPL comparator (only "baseline ΛCDM" remains); and the entire registered-outcomes paragraph (the framework's first S₈ number; the sign of the exchange's growth effect; the gate "if Δln Z < 0 against the CDM corner, the exchange is scored as a cost"). None of these deletions is announced, in a document whose header claims a *consistency* pass. **Exact fix:** restore the deleted clauses, or announce each deletion as a revision decision with its reason.

## 4. What is genuinely new in this revision — the complete list

A normalized word-level diff of §§1–2.4 against the project's V4 (the only part of V4 the received document reaches) yields exactly these substantive changes; everything else is reformatting (markdown → LaTeX-flavoured plain text):

1. **The "Revision pass" header line** — new; its four completion claims fail or partly fail (items 34–37).
2. **The X-convention parenthetical** (§2.2) — new; a real clarification with a misattributed justification (item 10).
3. **Deletion of the force-ratio sentence** (§2.2) — removes the γ exponent's stated provenance (see item 16).
4. **The PPN audit note** (§2.2) — new; an honest caution that flags, as open, a question the unrevised text had already answered, and downgrades §2.2's tag from "DERIVED (profile and null) / OPEN (aether α₁, α₂)" to "DERIVED (…subject to exponent/dimension audit) / OPEN (exact r^{8/5} closure and α₁, α₂)" — a tag change the revision nowhere announces as one.
5. **The c₂ = −2/3 pole note** (§2.4) — new and **correct**: the denominator c₁₄(2 + 3c₂) vanishes at c₂ = −2/3. A genuine, if small, catch.
6. **The gradient-instability clause** (§2.4: nonzero c₂ "must avoid gradient instabilities (c_{s,A}² < 0)") — new, correct, minor.
7. **The "Covariant closure requirement" paragraph** (§2.4) — new; a competent *specification* of what a closure requires (items 31–33), presented under a header that claims the closure itself.
8. **Agenda item (2)** gains the clause "with covariant Q^μ frame and gauge transformation checked" — a past-participle completion claim inserted into a future-work item whose own gate (item 2's Q→0 regression plus conservation "to solver precision") has not been run anywhere in the document.
9. **Agenda item (5)** rewritten — data strengthened, disciplines and registered outcomes deleted (item 38).
10. **Truncation** — everything from mid-§2.4 onward is absent (item 40), including two subsections (§2.4's Φ architecture and cluster resolution) that the received document's own §2.4 heading still promises ("the Phi architecture" is in its section title).

No claim in the received text is *corrected* relative to V4: every number, tag, and status in §§1–2.4 that the revision retains is V4's, unchanged — including the two figures (items 20, 21) that needed correction or qualification and did not get it.

## 5. The grammar-of-completion catalogue

The task asked for every place the text presents a plan, an adoption, or a restatement in the grammar of a completed result. The complete list:

- **The header line** converts four pieces of future or partial work into a completed "Revision pass" (items 34–36, and 37 in part).
- **Agenda item (2)'s "checked"** — a verification participle attached to work the same sentence schedules behind a gate.
- **Agenda item (5)'s data upgrade** — "temperature, polarization, and lensing spectra" reads as a stronger analysis than the distance-priors plan it replaces, while the evidentiary disciplines that would make the stronger data meaningful (fixed priors, evidence sensitivity, registered outcomes) are deleted in the same edit.
- **The preamble's "alongside this document"** — the arithmetic is said to be scripted in `v4-computations.py` / `v4-computations-output.txt` "alongside this document." No scripts accompanied the document as received; those files belong to the project's V4 in a different folder. The provenance is real but the location claim is false for the artifact as delivered.
- **The preamble's "complete"** — "the strongest complete statement of his framework," of a document missing its final third (item 40).
- **§2.4's closure paragraph placement** — a requirements paragraph positioned where a reader of the header will take it as the closure the header announced. In isolation its language is honest ("requires"); in the document as assembled, it does the header's work.

Against these, and in fairness: the body's *status tags* were nowhere upgraded. Every OPEN stayed OPEN, every INPUT stayed INPUT, the agenda stayed in the future tense everywhere except item (2)'s participle. The completion grammar lives in the header, one clause, and one agenda item — which is precisely why it matters: those are the places a skim reader (or a future version of this framework citing its own spec) will quote.

## 6. Internal consistency

Beyond the header/body contradiction (items 34–37) and the dangling cross-references (item 40): §2.4's table lists the regulator correction (item 27) beside entries marked DERIVED, in a document that prints no regulator — a status-by-association the text does not earn. §2.3's Ω_DE,0 = 0.68645 (the shot value) and §2.3's "0.06% from Planck's ρ_DE" use two different ρ_DE centrals (the document's own vs Planck 2018's) within one paragraph without distinguishing them — each figure is defensible against its own central (items 21–22), but the paragraph does not say that two centrals are in play. The remaining text is internally consistent; the Domènech–Ganz restatement (§2.1), the inertness argument (§2.2), and the GDM placement (§2.4) cohere with each other and with their own stated inputs.

## 7. Plain verdict

Standing alone, this document is two things. As a **restatement**, it is faithful and strong: §§1–2.4 of the project's V4 carried over without transcription error, every self-contained number recomputing exactly, the honest statuses intact — 25 of 40 claims hold up outright, and the foundation sections (§1, §2.1) are clean. As a **revision** — the only capacity in which it claims to add anything — it does not establish what its header announces. It is incomplete as received, ending mid-§2.4 with the sections its own preamble cites (§§2.5–2.8, 3, 4, 5) absent. It contains no perturbation closure: it contains a well-written statement of what a closure requires, while an actual closure of this system — derived independently in the project's growth run, with its forced δ𝒬 = 𝒬δ_A relation, its frame ambiguity, and its proof that the printed action generates no Q to perturb — appears nowhere in it. Its dimensional/exponent pass is disclaimed by its own audit note and missed the one dimensional question (G₃'s coefficient) in its text. Its computational agenda is reprinted, not completed — and in the reprinting, quietly weakened. Its genuine additions are real but small: one correct pole note, one correct instability clause, one requirements paragraph, one misattributed dimension note, and one exponent worry that its own deletion manufactured.

**What this document, standing alone, establishes: the framework exactly as V4 stated it through §2.4 — nothing more, and, in the agenda's evidentiary discipline, slightly less. The revision pass it announces did not, on the evidence of its own pages, take place.**

## Sources

- Fixsen, D. J., ApJ 707 (2009) 916 — CMB temperature 2.72548 ± 0.00057 K. Fixsen, D. J. et al., ApJ 473 (1996) 576 — FIRAS distortion bounds |μ| < 9×10⁻⁵, |y| < 1.5×10⁻⁵.
- Planck Collaboration, A&A 641 (2020) A6 — H₀ = 67.36, Ω_Λ = 0.6847 (ρ_DE = 2.5145×10⁻⁴⁷ GeV⁴ as recomputed here).
- DESI Collaboration, arXiv:2503.14738 (DESI DR2) — w₀wₐCDM with CMB: (w₀, wₐ) = (−0.42 ± 0.21, −1.75 ± 0.58).
- Domènech, G. & Ganz, A., JCAP 06 (2025) 059 — the conformal/disformal embedding and norm-constraint-as-gauge-fixing result cited in §2.1.
- Policastro, G., Son, D. T. & Starinets, A. O., PRL 87 (2001) 081601 — η/s = 1/4π. Gibbons, G. W. (2002); Schiller, C. — maximum-force conjecture c⁴/4G, as flagged in the document.
- Ma, C.-P. & Bertschinger, E., ApJ 455 (1995) 7; Malik, K. A. & Wands, D., Phys. Rept. 475 (2009) 1 — gauge-transformation forms, incl. α = (h′ + 6η′)/(2k²).
- DES Y6 3×2pt — S₈ = 0.789 ± 0.012, as filed in the project record.
- Project-internal baselines (named where used, not imported as verdicts): `friend-paper-neon/v4.md` (the revision's baseline; diff in §4); `tim-project/growth-run/deltaQ-derivation.md` and `growth-run/results-by-stage.md` (the closure comparison in §2; growth run stages 1–3 gates passed, stage 5 pending at the time of this check).
