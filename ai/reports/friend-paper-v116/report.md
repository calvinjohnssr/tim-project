# Independent Fact-Check: Version 11.6 — "Path A Sealed" (Audit Closure Round)

**Author of paper (as printed):** Calvin Lee Johns Sr. · **Date of paper:** December 15, 2026 · **Check date:** December 15, 2026
**Method:** The embedded script was extracted and run verbatim — it executes top to bottom with zero errors and reproduces every printed number. The repaired Friedmann constraint was checked term-by-term against the standard Horndeski background equations; the Bellini–Sawicki α-functions were compared against the v11.4 implementation; the new trajectory was scored blind against DESI DR2 BAO (Algorithm v1); the paper was checked against the v11.5 audit's residual list and against this project's Rule 29 (no derivations from the pressure system). Eighth check in the series.

---

## 1. Scorecard

**14 claims checked: 9 hold up, 4 partly, 0 don't, 1 can't be verified.** The first version in the series with no claim in the "doesn't hold up" column.

| # | Claim (v11.6) | Verdict |
|---|---|---|
| 1 | Grid typo fixed; verifier runs verbatim, zero errors | ✅ Holds up |
| 2 | Braiding density corrected to the exact 3c₃E⁴q³ Horndeski term | ✅ Holds up |
| 3 | Friedmann closure exact: Ω_m(0) = 0.300000, Ω_ψ(0) = 0.699910 via v₀ root-find | ✅ Holds up |
| 4 | True Bellini–Sawicki D_kin and c_s² computed; baseline min D_kin = 0.002206, min c_s² = 0.825578 | ✅ Holds up |
| 5 | 27/27 grid stable; worst min D_kin = 0.000446, worst min c_s² = 0.769114 | ✅ Holds up |
| 6 | Inner-planet screening table (Mercury K_eff = 2.836077, Venus 1.053262, Earth 1.001337) | ✅ Holds up |
| 7 | β_eff and J_src's Φ_N factor labeled leading-order estimates | ✅ Holds up (as labeled) |
| 8 | Early-universe benchmark corrected to EDE (f_EDE < 0.12); Ω_ψ(z_rec) = 1.72×10⁻⁹ | ⚠️ Partly |
| 9 | DESI DR2 empirical record (BAO χ² 9.3–9.5 vs CPL 9.9, ΛCDM 14.6; Lodha et al. quoted) | ✅ Holds up |
| 10 | Status: "Path A Algebraically, Numerically & Empirically Sealed" | ⚠️ Partly |
| 11 | Trajectory w(0) = −0.8464 | ✅ Holds up (as the model's output) |
| 12 | Pressure ladder presented as the model's scale structure (§2) | ⚠️ Partly (Rule 29) |
| 13 | D_kin minima location | ⚠️ Partly (see §3) |
| 14 | E2's construction (ψ as the σ singlet locking m_H) | ❓ Can't verify (open, posed as a question) |

---

## 2. The v11.5 residual list — closed, item by item

The v11.5 report left three repairs. All three are done, and verified rather than asserted:

1. **Verifier typos** — fixed; the script runs verbatim, exit-clean, and every number in the paper reproduces from it, including the grid.
2. **Cosmology solver** — rebuilt on the standard equations. The Friedmann constraint now carries the exact braiding term 3c₃E⁴q³ (checked against ρ_φ = 2XG₂,ₓ − G₂ + 6Hφ̇XG₃,ₓ in e-fold form) and the correct X³ coefficient (5c₂q⁶E⁶/8, the 0.625 in his code). Closure is enforced by a disclosed Brent root-find on v₀ = 2.817791, recovering Ω_m(0) = 0.300000 identically — the v11.5 solver's Ω_m(0) = 0.354 self-contradiction is gone. The Bellini–Sawicki quantities are now actually computed (α_B, α_K, D_kin = α_K + (3/2)α_B², α-formalism c_s²), and they land where the validated v11.4 implementation landed (grid-worst D_kin 0.000446 vs v11.4's 0.000444) — two independent codebases agreeing is what verification looks like.
3. **β_eff labeling** — done as specified: §3B is titled "PPN Estimates," the code comments state the estimate status, and the revision log documents the J_src suppression factor as an assumption. The derivation remains absent — and is now honestly absent, which was the requirement.

Also closed: the early-universe benchmark is now cited against the correct category (ACT DR6 EDE, f_EDE < 0.12), and the DESI record in §1 quotes this office's own BAO scoring (χ² = 9.3–9.5 vs CPL 9.9, ΛCDM 14.6) accurately — re-run on the v11.6 trajectory itself, it gives χ² = 9.3.

## 3. What remains on the record (the "partly" items)

- **The stability minima still sit at the initial point.** Baseline min D_kin = 0.002206 occurs at z = 3 (the first grid point), as does the grid-worst 0.000446. This has been true in every version since v11.3 and is structural — D_kin is smallest where the field is slowest — but it means the binding stability constraint is the initial condition's neighborhood, and the statement should travel with the number.
- **The early-universe run still starts frozen by hand** (q_i = 10⁻¹² at z = 10⁶, visible in the code). Ω_ψ(z_rec) = 1.72×10⁻⁹ passes the EDE bound by eight orders of magnitude; with the field initialized at rest, that is closer to a consistency check of the initial condition than a prediction of the dynamics. A thaw from generic early initial conditions remains unrun.
- **v₀ is now a fitted normalization.** Root-finding V₀ to enforce Ω_m(0) = 0.30 is standard practice (it is how Ω_Λ is set in ΛCDM fits), and it is disclosed — but it spends one of the model's inputs on closure, so the parameter count in any future evidence comparison (Δln Z) must include it.
- **Rule 29 (this project's standing rule, notified to the author Dec 15):** §2 still presents the pressure ladder as the route to M_gal. The arithmetic reproduces; under the rule, M_gal's status is *input scale*, and the ladder is bookkeeping. This is a framing non-compliance with a rule the author has been told, recorded here so the file is straight; it changes no number.
- **"Empirically Sealed" (item 10) is broader than the terms.** What is sealed is Path A on its stated terms: background cosmology, solar-system estimates, stability. The empirical record also contains the joint-fit preference for phantom crossing (2.8–4.2σ, class-wide) and an uncomputed growth sector (μ, Σ, fσ₈) — both noted in the v11.5 report's conclusion, neither addressed here. "Sealed" for the stated terms: yes. "Empirically sealed" without qualification: the adjective still runs one step ahead.

## 4. Answer to Question E1 — is Path A signed off?

**Yes — on its stated terms, with the §3 caveats on the record.** The three repairs specified in the v11.5 audit are implemented and independently verified: the verifier runs as shipped; the cosmology integrates the action §2 writes down, with exact closure; the stability criteria are the literature's, computed in the literature's formalism, agreeing with the prior validated implementation; the PPN sector is labeled at its true epistemic status. Path A — a background-cosmology and solar-system EFT — is closed as a specification. What would move it from *specification* to *established model* is unchanged since v11.3 and is no longer a revision item but a research step: a joint likelihood (CMB distance priors + SNe + BAO) with Bayesian evidence against ΛCDM and CPL, and a linear-perturbation run. Those are the terms on which "empirically sealed" could be said without the §3 asterisk.

## 5. Answer to Question E2 — the minimal ψ–D_F coupling

The reframing is correct: ψ as the Chamseddine–Connes σ singlet is the natural seat — σ is precisely the finite geometry's dynamical Majorana-sector scalar, and promoting it to a spacetime field is the known route by which the spectral action's Higgs mass moved from ~170 to ~125 GeV. The minimal coupling, concretely:

**Make the Majorana block of D_F ψ-dependent:** in the finite Dirac operator, the right-handed-neutrino Majorana entry M_R → M_R(ψ) = M₀ + y_ψ·ψ (equivalently, a ψ–ν_R bilinear in the finite action). The spectral action's Seeley–DeWitt coefficients then generate a ψ-dependent Higgs mass parameter μ²(ψ) through the a₄ trace (the same coefficient that carries Tr(Y†Y) and the Majorana trace), and the joint potential V(H, ψ) from Tr f(D/Λ) can, for suitable y_ψ, develop its minimum at ⟨H⟩ giving m_H = 125.1 GeV. That is the minimal term: one new coupling, y_ψ, in one block.

Three costs, stated plainly so the construction knows its debts:

1. **One field, two jobs, two scales.** Path A's ψ is a Hubble-scale quintessence field with an exponential potential V₀e^{−1.1ψ}; the σ role lives at the unification scale. Identifying them forces the spectral action's ψ-potential — a quartic-trace polynomial — to reproduce (or replace) the exponential the cosmology is built on. That reconciliation, not the coupling itself, is the real work.
2. **The seesaw becomes ψ-dependent.** M_R(ψ) makes neutrino masses functions of a cosmologically evolving field — a MaVaN-type structure with its own observational bounds (neutrino-mass variation, structure formation). A cost, and also the construction's first genuinely new testable consequence.
3. **Path A is untouched at background level** — y_ψ enters the finite sector, not G₂/G₃ — so nothing in §§2–4 of this report destabilizes. The risk is confined to the ψ potential (cost 1).

Verdict on E2: the minimal term exists on paper and is one coupling; whether the joint minimum lands on 125.1 GeV with the cosmology intact is a computation, not a framing — it is the right next computation for Path B.

## 6. Verdict

v11.6 is the version the audit process was for: it fixed exactly what was specified, in the open, and the fixes verify. Score 9/4/0/1 — the first clean sheet on outright failures. Path A is signed off on its stated terms. What remains is not repair but reach: the joint likelihood, the growth sector, and a Path B that now has a concrete minimal coupling to compute. The adjectives, this time, have nearly caught up with the physics.

*End of report.*
