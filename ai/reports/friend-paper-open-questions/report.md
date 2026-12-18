# UDO-EFT: Current Standing, Open Questions & Test Plan — Validation and Answers

**Document under review:** "UDO-EFT: Current Model Standing, Open Questions & Test Plan" (Timothy Reynolds, Dec 18, 2026; email subject "Equations", body: *"Missing proof."*).
**Runs and report:** Muse, Dec 18, 2026. Solvers: stock CLASS v3.4.5 (pip `classy`, project venv — not the growth-run fork) and the project background/growth integrator used in today's Boltzmann run. All new numbers below are in `output/`; all code is in `code/`; the run record is `run-record.md`.

---

## The plain answer first

**Credit where it is due — this standing summary is the most accurate self-assessment in the series.** We checked every number in it that refers to a run of ours, and the three that can be checked exactly all check out: the drag-retirement bracket (Part 1a), the ISW values +0.0088 / −0.0171, which are our tanh integrator numbers to the digit (Part 1b), and the Lapse-Tangent's +0.91% θ_s shift, which is our CLASS number (Part 1c). The falsified branches stay retired, the .ini fix was attempted in exactly the place our report diagnosed, and his own §4 concedes the framing verdict in his own words — *"unified in notation… benchmarked as w(a)CDM."* That is the correct current label, and he wrote it himself.

**Two of his new claims need correction, and both corrections are constructive.** (1) The refit tanh set (dw = 0.527, a_c = 0.739, width = 0.800) was indeed fitted to the **DESI-like CPL's** X(a) — we identified the target and reproduced the fit — but "within 1.91%" is an **RMS** relative deviation (we get 1.89% on our grid), not a uniform bound: the maximum relative deviation is **9.95%**, at a = 0.1, where the dark-energy density is observationally irrelevant (on a ≥ 0.2 the maximum is 1.99%). Run through the gates, his refit set is genuinely good — it scores Δχ² = −3.14 against ΛCDM on the held stack, nearly matching the DESI CPL itself (−3.50), though its third parameter costs it on AIC (+2.86). (2) The .ini fix as stated — removing the `Omega_Lambda = 0` line — **does not by itself remove the residue**: CLASS then derives Ω_Λ = −0.001492245 as the closure remainder, which is exactly the configuration today's Boltzmann run already used. The budget closes only when Ω_fld is *also* set to the flat-closure remainder (0.701007755 at his base). We ran that genuinely corrected file: Ω_Λ = 0.000000, Ω_k = 0, and the two-column acoustic table he asked for is in Part 1e.

**The four questions, answered.**
- **Q2 (the "missing proof"): the proof exists, and it is a no-go.** No single ghost-free, gradient-stable scalar L(φ, X) can produce his tanh crossing. The proof is short and is given in full in Part 2: for any smooth k-essence, sign(1 + w) = sign(∂L/∂X), so crossing w = −1 forces ∂L/∂X through zero, and at that point either the sound speed squared changes sign (gradient instability) or the kinetic coefficient does (ghost), or the perturbation theory itself is singular. Kinetic braiding evades the *background* step of the argument but not the stability verdict: stable single-field crossing lives, if anywhere, in tuned beyond-Horndeski/DHOST structure whose initial-value problem is generically not strongly hyperbolic. Ranked options are in Part 2.4 — the honest one today is (i), keep w(a) as a PPF effective fluid and make no field claim.
- **Q1 (master coupling): not posable as filed, and it inherits Q2's obstruction.** A PPF fluid has no φ and no Δφ. Under the canonical reconstruction, Δφ is *undefined across the crossing* (the integrand goes imaginary on the phantom side) — Q2's impossibility arriving inside Q1. On the non-phantom side only, the excursion since the crossing is Δφ ≈ 0.11–0.13 M_Pl, and the joint ACT DR6 + Planck PR4 value β = 0.277° ± 0.057° then implies a coupling g ≈ 0.07–0.09 (reduced-Planck convention). Taken at face value those numbers are **consistent, not in tension** — the Chern–Simons term touches neither c_T nor screening — but they are the output of a reconstruction that does not exist as a single field. Part 3.
- **Q4 (guardrails): conditional pass.** With the disformal tilt zeroed, c_γ = c_T achromatically by construction and the Chern–Simons term's only measurable signature is the polarization rotation β itself. But Cassini's γ − 1 bound constrains the *screening/conformal* sector, not the optical term — and that sector (L_scr) is still named, not written. The condition Q4 actually owes is a screening derivation with local field values derived, not asserted. Part 4.
- **Q3 (full spectra + joint chain): queued, with today's deliverables named.** The fixed-.ini CPL leg and the two-column θ_s table are delivered in Part 1e. The tanh spectra and the joint Cobaya chain are registered into the D3 programme, behind the full-Planck evidence run and gated on the solver-adoption study (cross-walk P4). No projected numbers. Part 5.

**What would change the picture** — one deliverable, stated exactly: an explicit lapse action whose kinetic matrix is written down, with Q_s(a) > 0 and c_s²(a) ≥ 0 *computed across a_c* (a two-field quintom, or a braiding/DHOST construction with its degeneracy and hyperbolicity status addressed). That single filing resolves Q2, and the moment it exists, Q1's master-coupling test becomes posable on a real Δφ. Until then, UDO-EFT's correct status is the one Tim himself printed: a competitive, honestly-benchmarked w(a)CDM parameterization with an optical module attached in notation only.

---

## Part 1 — Validation of the standing claims

### 1a. The drag-retirement ranges — ✅ Holds up (as a bracket)

His standing text retires ξ_drag = 0.442 with over-damping of "−5.06% to −5.37% (z = 0.51)" and "−11.51% to −11.98% (z = 0)". The two endpoints of each range are the two sources: his AI's figures (−5.06%, −11.51%) and our reproduction on the standard shadow form of the drag term, run in today's Boltzmann package (−5.3747% at z = 0.51, −11.9759% at z = 0; `friend-paper-boltzmann/output/integrator_results.json`, `drag_check`). Our endpoints reproduce to the digits he prints. The bracket is therefore an honest summary of the record: every implementation of a drag of this size over-damps fσ₈ by roughly 5–5.4% at z = 0.51 and 11.5–12% at z = 0. (His AI's exact figures still trace to a run we have never seen — that caveat stands from today's report — but the combined bracket as printed is correct, and the retirement itself is consistent with everything in the record.)

### 1b. The ISW values — ✅ Holds up

"dg/d(ln a) flips from positive (+0.0088 at z = 1.5) to negative (−0.0171 at z = 0.30), matching Muse's integrator check." From today's run output (`integrator_results.json`, model `tanh`, differences against the identical ΛCDM reference):

| Quantity | Our run output | His standing text |
|---|---|---|
| Δ(dg/dln a), z = 1.5 | **+0.0088138** | +0.0088 |
| Δ(dg/dln a), z = 0.30 | **−0.0170819** | −0.0171 |

Exact to his rounding, and correctly attributed to the tanh primary model (the DESI CPL run gives +0.0087 / −0.0128; the tangent set has the wrong sign at z = 1.5 — he does not claim otherwise). One wording note, carried over from today's report: dg/dlna itself is negative in every model at both redshifts — the potentials always decay; the "flip" is in the difference against ΛCDM. His text says "relative to LCDM" in the source package and the standing text's phrasing is consistent with that reading.

### 1c. The Lapse-Tangent θ_s shift — ✅ Holds up

"Lapse-Tangent… shifts theta_s by +0.91% vs reference." Today's CLASS runs at the identical base: 100θ_s = 1.04658 (tangent) vs 1.03717 (ΛCDM reference) — a shift of **+0.907% ≈ +0.91%**. Exact. (The same section of his text says the tangent overshoots X_tanh(a) by up to +23% at a ≈ 0.5; today's table gives +23% at a = 0.50 — also exact.)

### 1d. The refit tanh set and the "within 1.91%" claim — ⚠️ Partly

**Identifying the target.** His set is (dw, a_c, width) = (0.527, 0.739, 0.800) in w(a) = −1 + dw·tanh((a − a_c)/width), with X(a) from dlnX/dlna = −3(1 + w). We fitted that form to both candidate targets by least squares in X(a) over a ∈ [0.1, 1] (1801 uniformly spaced points, unweighted; code `code/refit_and_gates.py`, full curves in `output/refit_results.json`):

| Target | Best fit (bounded search: dw ≤ 2, width ≤ 3) | RMS rel. dev. | Max rel. dev. |
|---|---|---|---|
| DESI-like CPL X(a) | dw = 1.872, a_c = 0.7387, width = 3.000 (boundary) | 0.094% | 0.54% |
| Original tanh primary X(a) | dw = 0.242, a_c = 0.728, width = 0.250 (the original itself, exactly) | 0 | 0 |
| **His set, vs DESI CPL target** | (0.527, 0.739, 0.800) as given | **1.89%** | **9.95%** (at a = 0.1) |
| His set, vs original tanh target | (0.527, 0.739, 0.800) as given | 5.83% | 24.8% (at a = 0.1) |

Three findings. **First, the target is the DESI-like CPL's X(a)** — decisively: against the original tanh primary his set is off by up to 24.8%, against the CPL it is an RMS match at the level he quotes. **Second, his 1.91% is an RMS figure, not a bound.** On our grid his set's RMS relative deviation from X_CPL is 1.89% (his 1.91% is the same statistic on a slightly different grid); the *maximum* relative deviation is 9.95%, at a = 0.1, where X_CPL = 0.225 and the dark-energy fraction is negligible — on the observationally relevant range a ≥ 0.2 the maximum relative deviation is 1.99% and the RMS is 0.40%. As a statement "the curves agree to ~2% in RMS, and to ~2% uniformly for a ≥ 0.2," the claim holds; as a uniform "within 1.91%" it does not. **Third, a structural note on the fit itself:** the CPL's 1 + w is exactly linear in a — 1 + w_CPL = 0.620·(a − 0.73871) — and the tanh form approaches a linear function as width → ∞ with dw/width → 0.620 and a_c → 0.73871. So the unconstrained least-squares problem has no finite minimizer: its infimum is the CPL itself, reached only in that limit (our bounded search runs to the width = 3 boundary, dw/width = 0.624, a_c = 0.7387). His a_c = 0.739 is the CPL crossing point to three digits, and his dw/width = 0.659 is a finite-width compromise near the limiting slope 0.620. The set is best understood as the CPL, re-expressed in tanh form at finite width — which is also why it performs like the CPL at the gates:

**His refit set through the integrator gates** (same base budget, data stack, and machinery as today's runs; point evaluations, not posteriors):

| Model | BAO Δχ² | RSD Δχ² | S₈ Δχ² | Total Δχ² | ΔAIC | S₈ | Δ(dg/dlna) z=1.5 / z=0.30 |
|---|---|---|---|---|---|---|---|
| ΛCDM reference | 0 | 0 | 0 | 0 | 0 | 0.786 | — |
| DESI-like CPL (today) | −2.62 | +0.13 | −1.01 | −3.50 | +0.50 | 0.790 | +0.0087 / −0.0128 |
| **Tim refit tanh (new)** | **−2.31** | **+0.15** | **−0.98** | **−3.14** | **+2.86** | **0.790** | **+0.0089 / −0.0132** |
| Original tanh primary (today) | +1.79 | +0.38 | −0.47 | +1.70 | +7.70 | 0.788 | +0.0088 / −0.0171 |
| Lapse-Tangent CPL (today) | +35.63 | +2.45 | +9.52 | +47.61 | +51.61 | 0.769 | −0.0130 / −0.0149 |

His refit set's fσ₈ values (0.451 / 0.454 / 0.452 / 0.448 / 0.425 / 0.374 at z = 0.38 / 0.51 / 0.61 / 0.70 / 1.00 / 1.48) sit within 0.002 of the DESI CPL's at every redshift. Verdict on the refit as a whole: **the set is real, the target is identified, and it is a better tanh than the original primary on every scored block — but it is a re-parameterization of the DESI CPL, not an independent model, and the 1.91% figure must be read as RMS, not as a bound.** (Δk = 3 charged for the tanh sets, 2 for CPL, as in today's report.)

### 1e. The fixed .ini — ⚠️ Partly (the stated fix is incomplete; the completed fix works)

His standing text: removing `Omega_Lambda = 0` lets "stock CLASS v3.4.5 close flatness automatically with the 0.06 eV massive neutrino (eliminating the silent −0.00149 Omega_Lambda residue)."

**The control run says otherwise.** We ran the .ini with exactly that one change — line removed, everything else as printed, Ω_fld = 0.7025 (`ini/supplied_base_cpl_desi_line_removed_only.ini`). CLASS derives **Ω_Λ = −0.00149224503827039** — the identical residue, because this is precisely the configuration today's Boltzmann run already used. The reason is structural: when Ω_fld is *specified*, CLASS treats Ω_Λ as the closure remainder and derives it; deleting the explicit `Omega_Lambda = 0` line does not delete the remainder, it just lets CLASS compute it. The over-close (Ω_fld = 0.7025 was computed as 1 − Ω_m *without* the neutrino) has to be removed from Ω_fld itself.

**The completed fix.** Setting Ω_fld to the exact flat-closure remainder at his base, Ω_fld = 0.7010077549617296 (= 0.7025 − 0.0014922450382704), with no Ω_Λ line (`ini/supplied_base_cpl_desi_closure_corrected.ini`): CLASS derives **Ω_Λ = 0.000000, Ω_k = 0.000000**, Ω_m = 0.298913 (neutrino included). That file is the corrected .ini, and it is what we ran for the table below. The Planck-anchored partner was built the same way: only h (0.6736) and omega_cdm (0.1200) changed from his .ini — omega_b, T_cmb, N_ur, the 0.06 eV neutrino, A_s, n_s, τ_reio all unchanged — and Ω_fld solved to that base's closure remainder, 0.6849047782393729 (the ΛCDM partners carry a true Λ of the same remainder density at each base).

**The two-column acoustic table** (100θ_s, stock CLASS):

| Base | ΛCDM | DESI-like CPL | CPL − ΛCDM |
|---|---|---|---|
| (a) Supplied base (h = 0.6777, ω_cdm = 0.11435), closure-corrected | 1.037168 | 1.037075 | −0.000093 (−0.0089%) |
| (b) Planck-anchored base (h = 0.6736, ω_cdm = 0.1200), closure-corrected | 1.042064 | 1.042098 | +0.000034 (+0.0033%) |

Two honest remarks. At the supplied base the CPL's θ_s shift is −0.009% — his sector does not move the acoustic scale; the base itself sits at 1.0372 against Planck's 1.0411 ± 0.0003, as established in today's report. At the Planck-anchored base both models land at ≈1.0421, about +0.001 above Planck's central value — anchoring h and ω_cdm alone does not reproduce a Planck best fit (ω_b and the remaining parameters were deliberately left at his values), and we do not present column (b) as a Planck fit. What column (b) does show is the thing the split was designed to show: **the CPL-versus-ΛCDM difference in θ_s is ≲0.01% at either base** — the acoustic gate's absolute failure at his base is a base-parameter property, and his sector is clean on it in both columns.

**Grade:** the diagnosis (the printed .ini double-specifies the dark-energy density) was right and the instinct (let CLASS close the budget) was right; the claim that removing the line alone eliminates the residue **doesn't hold** — the residue is the Ω_fld value, not the line. With Ω_fld corrected, the fix does everything he says.

---

## Part 2 — Q2: the missing proof

*His email body, in full: "Missing proof." This part is the proof. Its conclusion is that the object he is asking for — a single ghost-free, gradient-stable scalar whose L(φ, X) produces the tanh crossing — does not exist. That is not a gap in our analysis; it is a theorem (Vikman 2005), and we give the derivation, not just the citation.*

### 2.1 Setup

Take the most general single-field kinetic sector he could mean,

S ⊃ ∫ d⁴x √−g L(φ, X),  X ≡ ½ \dot φ² ≥ 0

on a homogeneous background (the Horndeski/braiding generalisation is treated separately in §2.3). Then

ρ_φ = 2X L_X − L,   p_φ = L,   ρ_φ + p_φ = 2X L_X,   1 + w = 2X L_X / ρ_φ,

with L_X ≡ ∂L/∂X. Assume what his model needs: ρ_φ > 0 throughout (his X(a) is positive and finite), the field is rolling (X > 0) on both sides of the crossing, and L is smooth with L_X, L_XX finite across the crossing interval — i.e., the EFT is a regular function of its arguments at the crossing, not merely on either side of it.

### 2.2 The argument

**Step 1 — crossing forces L_X through zero.** Since X > 0 and ρ_φ > 0, sign(1 + w) = sign(L_X). His tanh has w < −1 for a < a_c and w > −1 for a > a_c (a_c ≈ 0.73). A continuous w(a) realising that requires L_X < 0 before a_c, L_X > 0 after, hence **L_X(a_c) = 0 with a sign change**. (The two apparent detours close immediately: if \dot φ = 0 at one instant, then 1 + w = 0 only at that instant and sign(1 + w) = sign(L_X) at every neighbouring time, so the sign change of L_X is still required; if L_X touches zero without changing sign, w touches −1 and turns back — no crossing.)

**Step 2 — the perturbations at L_X = 0.** For k-essence the quadratic action for the curvature perturbation ζ has the form

S₂ = ∫ dt d³x a³ Q_s [ \dot ζ² − (c_s²/a²)(∇ζ)² ],

with the standard coefficients (Garriga–Mukhanov 2000; Armendáriz-Picón–Damour–Mukhanov 1999)

c_s² = L_X / (L_X + 2X L_XX),   Q_s ∝ X (L_X + 2X L_XX),  (positive proportionality),

so that, writing D ≡ L_X + 2X L_XX, sign(Q_s) = sign(D) and c_s² = L_X/D. At a_c, L_X = 0 and exactly one of the following holds:

- **D(a_c) > 0 (finite):** Q_s > 0 — no ghost — but c_s² = L_X/D **changes sign with L_X**, so c_s² < 0 on the phantom side. That is a gradient instability: short-wavelength modes grow as exp(|c_s| k t / a) with a rate unbounded as k → ∞. Not a mild tachyonic mass — a catastrophic, scale-unbounded instability of the vacuum itself.
- **D(a_c) < 0:** c_s² > 0 on the phantom side, but Q_s < 0 throughout the neighbourhood — a **ghost**: the perturbation's kinetic energy is negative, the vacuum decays into ghost + normal quanta, and the theory has no stable ground state.
- **D(a_c) = 0 as well:** c_s² is a 0/0 limit — it diverges or is path-dependent, the quadratic perturbation theory is singular at the crossing, and the EFT is strongly coupled exactly where it was supposed to do its work. This is not a fourth possibility that saves the model; it is the statement that the model, as an EFT, ceases to exist at a_c.

**Therefore:** any smooth single-field L(φ, X) realising the tanh crossing has a ghost, a gradient instability, or a singular perturbation theory at the crossing. ∎

This is Vikman's no-go (A. Vikman, *Can dark energy evolve to the phantom?*, JCAP 01 (2005) 008, arXiv:astro-ph/0407107), and its hypotheses are exactly the ones above: one scalar, L(φ, X), smoothness, ρ_φ > 0. His tanh curve satisfies every background requirement of the theorem's target — which is why the theorem applies to it.

### 2.3 Does Horndeski / kinetic braiding escape it?

At the *background* level, yes — and it is important to say precisely why, because it is the only honest door. With a cubic Horndeski (braiding) term G₃(φ, X)□φ (and G₄, G₅ in general), the scalar's energy-momentum is no longer that of a perfect kinetic fluid: ρ_φ + p_φ picks up terms ∝ G₃_X \dot φ³ H and the scalar mixes kinetically with the metric. Step 1 then fails — sign(1 + w) is no longer sign(L_X) — and background phantom crossing is achievable in kinetic gravity braiding (Deffayet, Pujolàs, Sawicki & Vikman, *Imperfect dark energy from kinetic gravity braiding*, JCAP 10 (2010) 026, arXiv:1008.0048). That is a real result and we do not diminish it.

But Q2 does not ask for a background crossing; it asks for a **ghost-free, gradient-stable** one, and there the literature's answer is a price list, not a rescue:

1. In Horndeski proper, the braiding that produces the crossing generically reintroduces the pathology in the perturbation coefficients — the no-ghost and no-gradient-instability conditions (Q_s > 0, c_s² ≥ 0, Q_T > 0, c_T² ≥ 0) cannot all be maintained across a smooth crossing in the constructions examined; the monotonicity arguments of Libanov–Mironov–Rubakov (JCAP 08 (2016) 016) and Kobayashi (PRD 94 (2016) 043511) — proved for nonsingular histories in full Horndeski — track exactly this mechanism: stability at all times forces a coefficient through zero or infinity somewhere in the history. (Their theorems are stated for bounces/Genesis; the crossing problem is the same coefficient structure, and no published Horndeski construction exhibits Q_s(a) and c_s²(a) both healthy across a phantom crossing of the tanh type.)
2. The constructions that do claim stable crossing sit in **beyond-Horndeski / DHOST** (degenerate higher-order) theories (Langlois–Noui 2016 and descendants). Degeneracy removes the Ostrogradsky mode only if the degeneracy conditions hold exactly, and the class carries a second, independent problem: generic Horndeski/DHOST theories are **not strongly hyperbolic** — their initial-value problem is ill-posed outside weak-coupling regimes (Papallo & Reall, PRD 96 (2017) 044037; the project's math-physics reference tier carries this result). A theory whose Cauchy problem fails at strong coupling is an EFT with a ceiling, not a fundamental completion.
3. GW170817 independently narrows the space: c_T = c to ~10⁻¹⁵ forces G_4X ≈ 0 and G₅ ≈ const for any Horndeski sector active at late times, removing the quartic/quintic room in which several crossing constructions lived.

**Verdict on Q2:** as posed — *single* scalar, ghost-free, gradient-stable, smooth crossing — **impossible for L(φ, X) (proved above), and not available in Horndeski proper; the only known neighbourhood is tuned DHOST/beyond-Horndeski structure with exact degeneracy and a hyperbolicity caveat attached.** The tanh curve must therefore, today, remain what it is in his own solver files: an effective PPF fluid closure.

### 2.4 The options, ranked

| # | Option | Status | Price |
|---|---|---|---|
| (i) | Keep w(a) as a PPF effective fluid; claim background phenomenology only | **Available now; honest** | No field, no Δφ — Q1 cannot be posed; "parent action" language must go |
| (ii) | Two-field quintom (one canonical + one phantom-sign field, or two canonical fields with a coupled potential realising the same w(a)) | Crosses stably at background *and* perturbation level in known constructions | **Two fields.** The one-field parent claim — the thing that made the action "unified in notation" — is given up; the phantom-sign partner's quantum stability must be argued as an EFT, and the kinetic matrix for both fields is owed |
| (iii) | Braiding / DHOST single-field | Background crossing exists (braiding); stable crossing unproven in Horndeski, conditional in DHOST | Exact degeneracy maintenance; strong-hyperbolicity failure outside weak coupling (Papallo–Reall); α_T ≈ 0 tuning post-GW170817; the full α-function set (α_K, α_B, α_M, α_T) owed for any growth/lensing claim |

The deliverable that would move any of this: the explicit kinetic matrix — for option (ii), both fields'; for (iii), the DHOST functions and degeneracy check — with Q_s(a), c_s²(a) computed across a_c ∈ [0.728, 0.739]. His own Q2 test plan asks for exactly that object. It has not been filed, by him or by us, and until it is, Part 2's verdict stands.

---

## Part 3 — Q1: the master coupling test

*Question: can one λ\* link the background excursion Δφ(z) to cosmic birefringence, Δβ_pol = (g/2)·Δφ, without breaking GW170817 or screening bounds?*

### 3a. As filed, the test cannot be posed

The model as filed in the v2.0 package and the standing text is a **PPF fluid**: its complete dynamical content is X(a) (equivalently w(a)), evolved by CLASS's parameterized-post-Friedmann closure. There is no φ in it — no kinetic term, no potential, no field equation — and therefore no Δφ to substitute into Δβ_pol = (g/2)·Δφ. This is not pedantry: Δφ is a property of a *reconstruction* (a choice of field theory whose background reproduces w(a)), and Part 2 shows the reconstruction is where all the difficulty lives. Different reconstructions of the same w(a) give different Δφ — or, here, none at all.

### 3b. The canonical reconstruction, and where it breaks

The canonical reconstruction is unique when it exists: for a minimally coupled canonical scalar, (dφ/dln a)² = 3(1 + w(a))·Ω_DE(a) (φ in reduced Planck units). For his histories, 1 + w < 0 on the whole early side of the crossing — the integrand is the square root of a negative number. **The single-field Δφ across a_c is not small, not large — undefined.** This is Q2's obstruction arriving inside Q1 by a second route: the same sign change of (1 + w) that forces L_X through zero in the proof makes the would-be field excursion imaginary. Any number obtained by integrating √(3|1 + w|Ω_DE) through the crossing (we compute that formal integral below, 0.44–0.46 M_Pl from a = 0.1) is a property of the absolute-value prescription, not of a field.

### 3c. The numbers on the side where they exist

Restricting the canonical reconstruction to the non-phantom side (a from a_c to 1 — the only interval on which a canonical φ exists for these histories), with Ω_DE(a) from the same base budget as today's runs, and the project reference value β = 0.277° ± 0.057° (joint ACT DR6 + Planck PR4; a ≈4.9σ hint, not a detection):

| History | a_c | Δφ (a_c → 1) [M_Pl] | Implied g = 2β/Δφ |
|---|---|---|---|
| DESI-like CPL | 0.7387 | 0.108 | 0.089 ± 0.018 |
| Original tanh primary | 0.728 | 0.135 | 0.072 ± 0.015 |
| Tim refit tanh | 0.739 | 0.110 | 0.088 ± 0.018 |
| (Formal \|1 + w\| integral, a = 0.1 → 1, tanh primary) | — | (0.464) | (0.021) |

**Consistency checks, as posed:**
- **GW170817:** a coupling of the form φ F\tilde F lives entirely in the photon sector's parity-odd part. It does not enter the tensor kinetic term (c_T is a property of the gravity sector, untouched here), and at leading order in the derivative expansion it does not move the photon's principal symbol — the two circular polarizations acquire opposite *phases*, whose accumulated difference is the rotation β, while the common propagation speed stays c. There is no achromatic |c_γ − c_T|/c_T shift to bound. **No tension.**
- **Screening:** screening bounds (Cassini, lunar laser ranging, fifth-force searches) constrain couplings of φ to *matter density*. The F\tilde F term couples φ to the electromagnetic field's parity-odd invariant only; it sources no fifth force and is not screened or unscreened — the bounds simply do not apply to it. The bounds that *do* apply to this term are the birefringence measurements themselves (CMB β; also polarization of radio galaxies and the CMB's EB spectrum). A φ-dependence of the fine-structure constant α would be bounded separately and severely — but that requires a φF² (conformal/dilatonic) coupling, which is a *different operator*, not filed anywhere in his package. **No tension — and no free pass either: the screening question reappears in Q4, aimed at L_scr, where it belongs.**

**Verdict on Q1:** the test is **well-posed only after Q2 is resolved**. Taken at face value, the numbers are mutually consistent — an O(0.1) coupling in Planck units, an excursion of O(0.1) M_Pl on the only interval where the excursion exists, no conflict with GW170817 or with any screening bound (because the operator in question is not subject to them). But "consistent numbers for a quantity that is undefined across the crossing" is not a passed test. As a fluid-level phenomenology, the background sector and the optical sector remain **separate modules** — which is, verbatim, his own fallback wording in the test plan ("keep the sectors labeled as separate phenomenological modules"). That fallback is currently the correct label. If the quintom route (option (ii)) is ever filed, Q1 becomes posable in full: the coupling then attaches to a specified field, its Δφ is computable across the whole history, and the implied-g table above is the template for scoring it.

---

## Part 4 — Q4: optical / lensing / GW-speed guardrails

*Question: can the optical sector produce measurable signatures while keeping achromatic |c_γ − c_T|/c_T ≤ 10⁻¹⁵ (GW170817) and Cassini γ − 1 intact — with the disformal tilt set to zero and the signal isolated to the parity-odd term?*

**What the posed construction does.** Setting the disformal tilt to zero removes the only term in his optical sector that could split the photon cone from the metric cone: with tilt β_tilt = 0, photons and gravitons share the metric's null cone, c_γ = c_T = c **achromatically and identically**, not approximately. The surviving parity-odd term (φ F\tilde F type) rotates linear polarization — the β of Part 3 — and at leading order changes neither the common group velocity nor light bending: it is not a lensing operator. So the measurable signature that remains is exactly one: **polarization rotation**. Any lensing signature would have to come from the disformal term he has zeroed, or from the gravity sector, which is GR in his package.

**Bounds table — what constrains what:**

| Bound | Value | Constrains | Status for his construction |
|---|---|---|---|
| GW170817 / GRB 170817A | −3×10⁻¹⁵ ≤ c_T/c − 1 ≤ 7×10⁻¹⁶ | Tensor sector; any G_4X, G₅, disformal cone-splitting | Satisfied by construction (tilt = 0, gravity sector GR, no such terms filed) |
| Achromatic \|c_γ − c_T\|/c_T | ≲ 10⁻¹⁵ (same event, photon vs GW arrival) | Photon cone vs tensor cone | Satisfied identically (shared metric cone) |
| Cassini (γ − 1) | (2.1 ± 2.3)×10⁻⁵ | **Conformal coupling / screening sector (L_scr)** — the scalar's coupling to matter and its local value | **Not addressed**: L_scr is named in the parent action but no coupling function, local field value, or screening mechanism is written |
| CMB birefringence β | 0.277° ± 0.057° (ACT DR6 + Planck PR4) | The parity-odd term itself | This is the signal, not a constraint violated — see Part 3 |
| Δα/α (Oklo, quasars, atomic clocks) | ≲ 10⁻⁷–10⁻⁸ (channel-dependent) | A φF² coupling, *if one is ever added* | No such operator filed; bound noted for the record |

**Verdict on Q4:** the survival conditions **as he poses them are met — conditionally**. The two conditions he names (speed equality, Cassini) decompose into one that his construction satisfies trivially (speeds: the dangerous term is the one he set to zero) and one that does not attach to the optical sector at all (Cassini attaches to L_scr). Q4's real outstanding item is therefore not in the optical sector: it is the screening statement the parent action still owes — the condensate study's §9 gate, item 4, applied to L_scr: the local (Solar-System) value of φ and its matter coupling, **derived from the action, not asserted**, with the resulting γ − 1 computed. Until L_scr is written, "Cassini intact" is a statement about a sector that does not yet exist on paper. The optical sector itself is clean, and its one signature — β — is also Q1's observable, which is why Q1 and Q4 stand or fall together on the Q2 filing.

---

## Part 5 — Q3: scoping (what is delivered, what is queued)

**Delivered today, toward Q3:** the fixed-.ini CPL leg at both bases (Part 1e — the two-column 100θ_s table, closure-corrected, Ω_Λ = 0, Ω_k = 0), and the refit tanh set's background/growth/ISW-source gates (Part 1d). These are the parts of Q3 executable with stock CLASS and the project integrator.

**Registered into the D3 programme, explicitly:** (1) full Boltzmann spectra (C_ℓ^TT, C_ℓ^EE, C_ℓ^φφ, C_ℓ^Tg) for the tanh primary model — this requires a solver with an arbitrary-w(a) or field-based input (hi_class / EFTCAMB, or a w(a)-table CLASS build); per the cross-walk's adopted item **P4**, adoption of either solver is gated on a post-D3 adoption study under the gate list (action/closure/degrees-of-freedom/gauge/initial-conditions/conservation/EFT-mapping/stability derivations, GR-limit and spectrum comparisons at recorded tolerances) — the solver does not touch a project number before that study is filed; (2) the joint Cobaya chain (DESI DR2 correlated BAO + Planck PR4 + lensing + Pantheon+/Union3/DES Y5 supernovae) for the tanh and CPL legs — it joins the existing D3 queue alongside the full-Planck evidence run (ΛCDM, CPL, FW-E, FW-M, MF-1), behind it in compute order, since both draw on the same machine and the same protocols. **No projected numbers are offered for either item** — the point evaluations in Part 1d and today's report indicate the landscape (DESI-like ≈ tie, tanh mildly behind at its supplied point, and any Planck-including chain will move the base off his supplied point, as noted in today's report §5), but a chain's Δχ²/ΔAIC is a result, not a forecast, and this project does not file forecasts as results.

---

## Claims summary — the standing document, scored

| Standing claim | Verdict |
|---|---|
| Drag retirement ranges (−5.06…−5.37% / −11.51…−11.98%) | ✅ Holds up (bracket; our endpoints exact) |
| ISW +0.0088 / −0.0171 "matching Muse's integrator check" | ✅ Holds up (exact, correctly attributed) |
| Lapse-Tangent θ_s shift +0.91%; X overshoot +23% | ✅ Holds up (exact) |
| Refit tanh set "fits X(a) within 1.91%" | ⚠️ Partly — target is DESI CPL's X(a); 1.91% is RMS (ours 1.89%), max deviation 9.95% at a = 0.1 (1.99% max for a ≥ 0.2) |
| Removing `Omega_Lambda = 0` eliminates the −0.00149 residue | ❌ Doesn't hold as stated — residue is derived Ω_Λ whenever Ω_fld is specified; closes only with Ω_fld set to the remainder (done here; then exact) |
| Q1 master coupling test | ⏳ Not posable as filed (no φ in a PPF fluid); inherits Q2's obstruction; face-value numbers consistent (g ≈ 0.07–0.09) on the non-phantom side |
| Q2 single-field ghost-free crossing | ❌ Doesn't hold — proved impossible for L(φ, X); Horndeski proper does not rescue it; DHOST conditional (Part 2) |
| Q3 full spectra + joint posteriors | ⏳ Queued in D3 (Part 5); CPL leg delivered today |
| Q4 guardrails | ⚠️ Partly — speeds satisfied by construction; Cassini attaches to the unwritten L_scr; surviving signature is β only |
| "Unified in notation… benchmarked as w(a)CDM" (his §4) | ✅ Holds up — his own framing, and ours |

## Reproducibility

- Code: `code/refit_and_gates.py` (refit + refit-set gates), `code/run_fixed_ini.py` (closure experiments + two-column table), `code/q1_excursion.py` (Part 3 integrals). Environment: `~/workspace/tim-project/.venv-d2` (stock classy v3.4.5).
- .ini files as run: `ini/` (supplied-base CPL closure-corrected; supplied-base ΛCDM; Planck-base ΛCDM; Planck-base CPL closure-corrected; and the line-removed-only control).
- Outputs: `output/refit_results.json` (full fitted curves), `output/refit_gate_results.json`, `output/fixed_ini_results.json`, `output/q1_excursion_results.json`, run logs.
- Inherited from today's Boltzmann run (not re-derived): the base budget and data stack (DESI DR2 BAO block, RSD 4-point set, S₈ set), the drag shadow-form check, and the CLASS/integrator cross-validation (D-ratios vs CLASS σ₈ ratios, 0.07–0.13%).
- References cited: Vikman, JCAP 01 (2005) 008; Deffayet–Pujolàs–Sawicki–Vikman, JCAP 10 (2010) 026; Libanov–Mironov–Rubakov, JCAP 08 (2016) 016; Kobayashi, PRD 94 (2016) 043511; Papallo–Reall, PRD 96 (2017) 044037; Garriga–Mukhanov, PLB 458 (1999) 219; Armendáriz-Picón–Damour–Mukhanov, PRD 63 (2001) 103510; Langlois–Noui, JCAP 02 (2016) 034; DESI 2024 VII, JCAP 07 (2025) 028; joint ACT DR6 + Planck PR4 birefringence β = 0.277° ± 0.057° (project reference value); Cassini γ − 1 = (2.1 ± 2.3)×10⁻⁵ (Bertotti–Iess–Tortora 2003); GW170817 bounds per the project benchmark file.
