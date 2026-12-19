# BPL-EFT v3.1 (and the "Fixed!" standing document) — Full Audit

**Documents under review:** (A) "UDO-EFT: Current Model Standing, Open Questions & Test Plan" — revised standing document, email "Fixed!", Dec 18, 2026, 20:13 CST; (B) "BPL-EFT: Braided Pressure-Lapse Effective Field Theory (Formerly UDO-EFT v3.1)", email "A fix and a rename", Dec 18, 2026, 20:33 CST — **the operative new version**. Both by Timothy Reynolds.
**Runs and report:** Muse, Dec 18, 2026. Machinery: the project background/growth integrator (the same code that ran yesterday's Boltzmann package and the open-questions gates), Tim's printed quasi-static growth equation integrated here with μ(a), and arithmetic recomputation of every printed gate number. All new numbers are in `output/`; all code is in `code/`; the run record is `run-record.md`. No new CLASS runs were needed — v3.1 changes no background relative to yesterday's held runs; what is new is the growth sector and the coupling claims, and those are ODE-level and arithmetic-level respectively.

---

## The plain answer first

**What changed is real, and the rename is earned.** Yesterday's report told Tim that the single-field crossing he wanted is impossible for any L(φ, X) (Vikman's theorem, proved in full), and ranked his options: (i) stay a PPF fluid and make no field claim; (ii) two fields; (iii) move into kinetic gravity braiding / DHOST and pay the stated price. **He took option (iii), within one day, and he took it seriously.** BPL-EFT v3.1 is a genuine Horndeski kinetic-gravity-braiding action — K(φ, X) − G₃(φ, X)□φ, plus a Chern–Simons photon coupling, plus the Standard Model on one metric. The field equations he prints for it are, with one symbolic omission, **the correct equations of that action** (Part 2 — we checked them term by term, including the braided current and both Chern–Simons coefficients). The disformal optical-metric sector that gave UDO-EFT its name is gone, killed by GW170817 as he says, and the new name describes the equations he actually has. That is the fastest substantive response to a fatal objection in this entire series, and it deserves to be said first.

**What holds.** The action and its equations (Part 2). The no-ghost combination D = α_K + (3/2)α_B² > 0 — the correct Bellini–Sawicki condition (Part 3). The master-coupling arithmetic: μ₀ = 2λ*² is exact for both printed solutions, and the three-way lock (α_B0, μ₀, c_s²) is mutually consistent for ordinary values of the one free function he doesn't print, α_K ≈ 1.2–1.7 (Part 4). The growth idea itself: an attractive μ₀ > 0, **with the DESI time-dependence μ(a) ∝ Ω_DE(a)**, genuinely improves both the RSD and S₈ blocks on our held stack, on both backgrounds, at both his v3.1 values and Document A's larger ones (Part 5). Nearly every kill-gate number recomputes exactly — r_c, both Vainshtein radii, both Cassini figures, the LLR ratio, the LHC scaling (Part 7). His Part V concession ("a coupling marriage, not a GUT") is accurate, and the appendix quarantine is exemplary practice (Part 9).

**What doesn't hold.** Three things, in descending order of weight.

1. **The β_pol values (0.343°, 0.296°) do not follow from anything filed.** His formula is the correct one, but it needs Δφ, and for a braided field Δφ is not fixed by w(a) — it is a property of the K, G₃ functions he never specifies. His two β values imply excursions Δφ = 0.230 / 0.207 M_Pl. Neither matches the canonical excursion on the non-phantom side (0.108 / 0.110 M_Pl, our computation yesterday) nor the formal unsigned full-history integral (0.435 / 0.438 M_Pl). With the excursions that *can* be computed, his couplings give β = 0.161° / 0.158° — not his printed values (Part 4).
2. **The stability claim is asserted, not established.** α_B0 today does not determine c_s²: in the Bellini–Sawicki formula α_K enters c_s² only through D, and α̇_B enters the numerator. His printed triple (α_B0, μ₀, c_s² ~ 0.52–0.61) is mutually consistent only for a specific, unstated α̇_B(a = 1) (α̇_B/H ≈ −0.29 or +0.16 on the CPL branch, depending on the formula's matter-term convention; −0.25 / +0.20 on the tanh branch). Nothing is contradicted — everything is underdetermined, because the α functions of time are the model, and they are not filed (Parts 3 and 8).
3. **The ΔAIC = −2.25 headline is barred by the project's binding protocol, and is fragile on its own terms.** The entire edge is the birefringence term (χ²_pol = 0.16 vs 7.44). The birefringence hint is scored **CONSISTENT — NOT SCORED** under the registered protocol (systematics-limited; the settler is LiteBIRD-class data — his own gate 2 says the same). Remove the term and his own concession ("a statistical tie") is true for Δχ² (−0.97) but false for the metric he headlines: ΔAIC becomes **+5.03 against BPL-EFT**. His totals are also not itemised, so they cannot be reproduced from stated components at all (Part 6). A quieter discrepancy of the same kind: Document A's S₈ values (0.7975 / 0.7970) are reproducible under *neither* reading of μ(a) exactly — catastrophically wrong if μ is constant (S₈ = 1.03 / 1.10), close but not exact under the DESI form (0.8005 / 0.8031) (Part 5).

**What can't be verified yet.** Everything that waits on the two functions the whole framework stands on: **K(φ, X) and G₃(φ, X) are never given.** Until they are, the background w(a) is input (his two benchmark curves), α_B(a) is not derived, Δφ is undefined, the screening profile is the cubic-Galileon's by assumption rather than by derivation, and Q2's status is: **answered in class, still open in construction** (Part 8). The exact remaining deliverable is the same one yesterday's report named, now one level down: the explicit K and G₃ (equivalently the α_K(a), α_B(a) trajectories) with Q_s(a) > 0 and c_s²(a) ≥ 0 computed across a_c ≈ 0.73.

**Does it solve anything toward a unified field theory?** No — and for the first time, the document says so itself, correctly (Part V: "does not derive the SM gauge group SU(3)×SU(2)×U(1) or fermion masses"). What v3.1 *does* achieve, under Rule 31, is a first for this series: a single field whose equations genuinely couple the dark sector's three faces — background acceleration, a growth modification, and a parity-odd optical term — with an imposed algebraic lock between them. That is a real coupled-dark-sector *structure*. It is not yet a specific model, because the functions that would make it one are the part still missing.

---

## Part 1 — Document A vs Document B: supersession, and A graded on its own terms

**B supersedes A.** The two emails are twenty minutes apart. A's active baseline carries the attractive wind at μ₀ = +0.114 (CPL) / +0.143 (tanh), presented as "best fits". B never mentions those values; its Part III.3 replaces the wind sector wholesale with the KGB-locked solutions μ₀ = +0.0488 / +0.0199, and B explicitly retires an earlier coupling point (the c_EM = 1, μ₀ = +0.00421 point) as "below the ghost-free KGB stability floor". The natural reading — and the one this audit adopts — is that B is the corrected, operative version and A's μ₀ set is an intermediate step, superseded the same evening. (One structural echo worth naming: A's Q1 solution sketch ties the wind to birefringence through β = √(μ₀/2), i.e. μ₀ = 2β² with β a conformal-type coupling — numerically √(0.114/2) = 0.239, √(0.143/2) = 0.267, his printed 0.24–0.27 ✓. B's lock μ₀ = 2λ*² is the same algebraic form with the coupling renamed and re-anchored to braiding. B is A's idea, made precise — and in the process A's numbers were replaced, not refined.)

**A's numbers on their own terms** (full runs in Part 5): under the DESI-form time dependence μ(a) = μ₀·Ω_DE(a)/Ω_DE(1) — the only reading under which any of these numbers survive — A's μ₀ values give S₈ = 0.8005 (CPL) / 0.8031 (tanh) against A's claimed 0.7975 / 0.7970: close (Δ ≈ 0.003–0.006) but not exact, and under a constant μ(a) they give S₈ = 1.029 / 1.099, excluded by the S₈ block alone at χ² ≈ 683 / 1154. A's word "best fit" is not established by anything in A or reproducible here: on our held stack, the DESI-form χ²(RSD + S₈) is still *decreasing* at A's values (CPL: 4.02 at μ₀ = 0 → 3.10 at 0.0488 → 2.84 at 0.114; tanh: 4.06 → 3.61 at 0.0199 → 3.06 at 0.143), so no minimum is located at or near A's points within the tested range. A's values are plausible points on a improving direction, not fits. **Verdict on A's μ₀/S₈ claims: partly** — right direction, right ballpark under the DESI-form reading, exact values and "best fit" status not reproduced.

**Two uncorrected restatements in A.** A was sent at 20:13 CST, three hours *after* yesterday's 17:01 report corrected both of these, and A repeats both in their uncorrected forms:
- *"tanh … (dw = 0.527, a_c = 0.739, width = 0.800 refitted to X(a) within 1.91%)"* — the corrected form: 1.91% is an **RMS** relative deviation (ours 1.89% on a ∈ [0.1, 1]); the maximum deviation is **9.95%** at a = 0.1 (1.99% max for a ≥ 0.2). A prints the figure with no qualifier.
- *"Removed 'Omega_Lambda = 0' from .ini so stock CLASS v3.4.5 closes flatness automatically … (eliminating the silent −0.00149 Omega_Lambda residue)"* — the corrected form: removing the line alone does **not** eliminate the residue; CLASS derives Ω_Λ = −0.001492245 as the closure remainder whenever Ω_fld is specified (control run, yesterday). The fix is completed only by setting Ω_fld itself to the remainder (0.701007755 at his base). — B, to its credit, states the closure in the corrected way: Part III.1 defines Ω_DE0 = 1 − Ω_m0 − Ω_r0, which *is* the remainder prescription (at his base: 1 − 0.298913 − 0.0000787 = 0.701008, our corrected value). Whether B's .ini implements it is not shown, but B's stated closure is the right one; A's stated mechanism is the wrong one, restated after correction.

A's remaining specific claims are graded where they belong below (screening numbers in Part 7, the "universal T_μν coupling" language in Part 9). A's MICROSCOPE figure (η < 1.5×10⁻¹⁵) is the right scale — it is the magnitude of MICROSCOPE's central value, not a clean upper bound; minor. A's Δα/α < 1e-6 is looser than the current channel-dependent bounds (~10⁻⁷–10⁻⁸) and, in B's precise action, no φF² operator exists to generate Δα/α at tree level at all — the concern belongs to a coupling neither document actually files.

---

## Part 2 — The action and its field equations

Conventions for every check in this part: Tim's own, as printed — X ≡ −½ g^μν ∂_μφ ∂_νφ, F̃^μν = ½ ε^μνρσ F_ρσ, action term −G₃(φ, X)□φ and Chern–Simons term −(c_EM λ*/4M_Pl) φ F_μν F̃^μν.

### 2.1 The stress-energy tensor T_μν^(φ) — ✅ Holds up

Printed: T_μν^(φ) = K_X φ_μ φ_ν + g_μν K − G₃X □φ φ_μ φ_ν − φ_μ∇_νG₃ − φ_ν∇_μG₃ + g_μν φ^α∇_αG₃.

Term by term against the standard Horndeski L₂ + L₃ stress tensor for L = K(φ, X) − G₃(φ, X)□φ:
- **K sector:** K_X ∂_μφ ∂_νφ + g_μν K — exact (with his X convention, T_μν = K_X φ_μ φ_ν + g_μν K). ✓
- **G₃ sector:** the four printed terms are the standard result. Expanding ∇_νG₃ = G₃φ φ_ν + G₃X ∇_νX with ∇_νX = −φ^α∇_νφ_α, the −φ_μ∇_νG₃ − φ_ν∇_μG₃ terms carry exactly the second-derivative structure (φ_μ φ^α ∇_ν∇_αφ + symmetrisation) of the published cubic-Horndeski stress tensor, the −G₃X□φ φ_μφ_ν term is its □φ piece, and g_μν φ^α∇_αG₃ is its trace piece. The relative signs are correct for the action's −G₃□φ. ✓
- **Chern–Simons sector:** correctly *absent* from T_μν^(φ). The combination ε^μνρσF_μνF_ρσ is metric-independent (a density identity), so the φFF̃ term contributes no stress-energy — its omission is not a gap, it is the right answer. ✓
- The Einstein equation M_Pl² G_μν = T_μν^(SM) + T_μν^(φ) is consistent with the action's (M_Pl²/2)R. ✓

### 2.2 The scalar equation and the braided current J^μ — ✅ Holds up (P_φ left symbolic)

Printed: J^μ = (K_X − 2G₃φ)∇^μ φ − G₃X [ □φ ∇^μ φ + ∇^μ X ], and ∇_μJ^μ = P_φ − (c_EM λ*/4M_Pl) F F̃.

This is the standard braided current of Deffayet–Pujolàs–Sawicki–Vikman kinetic gravity braiding, in Tim's conventions. The two places a sign error would hide both check out:
- **The −2G₃φ term** is present and correct — it is the term most often dropped in informal write-ups, and it is required: varying −G₃□φ with respect to φ through G₃'s explicit φ-dependence produces exactly −2G₃φ∇^μφ in the current.
- **The relative sign inside the G₃X bracket.** In the DPSV literature the bracket reads [□φ∇^μφ − ∇^μX], but that is written with X_DPSV = +½(∂φ)² in the opposite metric signature. Under the convention map to Tim's X = −½(∂φ)², ∇^μX changes sign while □φ∇^μφ does not, and DPSV's bracket becomes exactly Tim's [□φ∇^μφ + ∇^μX]. Same current, his conventions. ✓
- **The Chern–Simons source coefficient** −(c_EMλ*/4M_Pl)FF̃ on the right-hand side is the direct δ/δφ of his action term. ✓

One incompleteness, not an error: **P_φ is never expanded.** For this action P_φ is a specific standard combination (built from K_φ, G₃φ□φ, and G₃X second-derivative terms); v3.1 writes the symbol and moves on. The current — the part that carries the braiding and the screening — is fully printed and correct; the source function is not. Filed as an omission for the record.

### 2.3 The Maxwell equation and the birefringence factor — ✅ Holds up (both factors)

Printed: ∇_μF^μν = J_EM^ν + (c_EM λ*/M_Pl)(∂_μ φ)F̃^μν, and Δβ_pol = (c_EM λ*/2M_Pl)|Δφ|.

- **Maxwell coefficient.** Varying −(c_EMλ*/4M_Pl)φFF̃ with respect to A_ν: FF̃ is quadratic in A, its variation brings a factor 4 (δ(FF̃) → 4 ∂_[μ δA_ν] F̃^μν, then integration by parts), which cancels the action's 1/4 exactly. The source coefficient is therefore (c_EMλ*/M_Pl)(∂φ)F̃ — **his printed coefficient is the standard axion-electrodynamics result for his action normalisation.** ✓
- **Birefringence factor.** For an action coupling −(g/4)φFF̃, the accumulated polarisation rotation over a rolling background is Δβ = (g/2)|Δφ| — the factor 2 between the action prefactor and the rotation is the standard one (the two circular polarisations acquire opposite phases ±(g/4)Δφ·2 from the modified dispersion, and the rotation is half their difference). With g ≡ c_EMλ*/M_Pl, his printed Δβ_pol = (c_EMλ*/2M_Pl)|Δφ| follows. ✓ — the *formula* is right. Whether its *inputs* exist is Part 4.
- **c_strong = 0:** the printed action contains no φGG̃ term at all, so the strong-CP protection is structural, as claimed. ✓ (Part IV's "phi*G*G_tilde ruled out" is consistent — it was never in the action.)

**Part 2 verdict: the field-equation layer of v3.1 is the most technically accurate writing in the series.** Whoever produced it (Tim, with his AI) reproduced a nontrivial Horndeski sector correctly, including the two coefficients that informal treatments most often get wrong.

---

## Part 3 — The stability claims: correct condition, unestablished conclusion

Printed claim: with α_T = α_M = 0, stability across w = −1 "requires D = α_K + (3/2)α_B² > 0 and c_s² > 0", and is "**solved** by negative Kinetic Gravity Braiding (α_B0 ≤ −0.19 for tanh; α_B0 ≤ −0.28 for CPL), giving subluminal c_s² ~ 0.52–0.61."

**What is correct.** D = α_K + (3/2)α_B² is exactly the Bellini–Sawicki no-ghost combination: the scalar perturbation's kinetic coefficient is proportional to D (over (1 + α_B)², positive), so D > 0 is the no-ghost condition. ✓ Also structural and correct: his action (K + G₃ only, G₄ = M_Pl²/2 constant, no G₅) gives α_T = 0 *identically* — the KGB subset is precisely the Horndeski sector GW170817 leaves standing — and α_M = 0 is the statement that the effective Planck mass does not run, consistent with his dG_N/dt = 0 gate. The class choice is right, and yesterday's Vikman obstruction genuinely does not apply to it: with braiding, ρ_φ + p_φ is no longer ∝ L_X, Step 1 of the no-go fails, and background crossing is achievable (Deffayet–Pujolàs–Sawicki–Vikman 2010).

**What is not established.** Stability is a property of three *functions of time* — α_K(a), α_B(a), c_s²(a) — through the crossing at a_c ≈ 0.73 and along the whole trajectory. v3.1 supplies one number per branch: α_B at a = 1. That cannot carry the conclusion, for a reason that is visible inside the Bellini–Sawicki c_s² formula itself:

c_s² = N / D, where D = α_K + (3/2)α_B², and the numerator N is built from α_B, **α̇_B**, α_M, α_T, and the background (Ḣ/H², Ω_m) — **α_K appears nowhere in N; it enters c_s² only through D.** Two consequences:

1. **Given any α_B0 and any target c_s² in a positive range, there is an α_K that produces it.** His range is therefore not a *result* of α_B0 ≤ −0.19/−0.28; it is a choice of the unfiled function α_K. Evaluated at his backgrounds today (Ḣ/H² = −0.619 CPL, −0.624 tanh, from the integrator), the numerator at α̇_B = 0 is N ≈ 1.09 (CPL) / 1.16 (tanh) in the form without an explicit matter term, or N ≈ 0.64 / 0.71 in the form carrying −(3/2)Ω_m explicitly (the two printed forms of the BS numerator differ by that term; we evaluate both rather than choose). The implied c_s² then sweeps, for α_K ∈ [0.5, 3], from ≈1.77 down to 0.35 (CPL, form A) or 1.04 down to 0.21 (CPL, form B) — his 0.52–0.61 band sits inside the achievable range (e.g. form B at α_K = 1 gives 0.58; form A at α_K = 2 gives 0.52) — achievable, ordinary, and entirely unstated in v3.1.
2. **His three printed numbers are mutually consistent only for a specific α̇_B.** Part 4 shows the lock forces D·c_s² = 0.803 (CPL) / 0.907 (tanh). But D·c_s² is exactly N. Setting N(α̇_B) equal to the lock value requires α̇_B/H = **−0.289** (form A) or **+0.159** (form B) on the CPL branch, and **−0.250** / **+0.198** on the tanh branch. Neither value — nor any α̇_B at all — appears in v3.1. The triple (α_B0, μ₀, c_s² range) is consistent *iff* the unfiled function α_B(a) happens to be rolling at one of those rates today. Nothing is contradicted; everything is underdetermined.

**The literature position, stated precisely** (this is the substantive content of Q2 after v3.1): in the α-parameterisation, crossing w = −1 with stability is a *design problem* — given w(a) and a chosen α_B(a), the remaining functions can be solved for, and reconstruction studies (the Horndeski-reconstruction literature of the last several years) exhibit viable bands. The no-go theorems that remain (Libanov–Mironov–Rubakov; Kobayashi) bite when the theory is a *fixed* pair of functions K, G₃ whose dynamics must be stable for the whole history — they are evaded here not by a construction but by the functions never being fixed. So the honest grade is not "wrong": it is that **"solved by negative braiding" overstates what two numbers can show. What is filed is the α-parameterisation with today's values; what stability requires is the trajectories.** The deliverable is unchanged from yesterday, one level down: α_K(a) and α_B(a) (equivalently K and G₃) with Q_s(a) > 0 and c_s²(a) ≥ 0 computed across a_c.

**Verdict: partly.** The no-ghost condition and the class choice hold; the claim that stability is thereby *solved*, and the specific c_s² range as a derived result, don't hold as stated — they are consistent possibilities for unfiled functions.

---

## Part 4 — The master-coupling lock and the β_pol problem

Printed: μ₀ = α_B²/(2Dc_s²) = 2λ*², with solutions (CPL) α_B0 = −0.280 → μ₀ = +0.0488, λ* = 0.1562, c_EM = 1/3 → β_pol = 0.343°; (tanh) α_B0 = −0.190 → μ₀ = +0.0199, λ* = 0.0997, c_EM = 1/2 → β_pol = 0.296°.

**The μ₀ formula itself is the correct quasi-static result.** For Horndeski with α_T = α_M = 0, the QS growth modification (in the deviation convention of his growth equation, [1 + μ(a)], matching DESI's μ₀ convention) is μ = α_B²/(2Dc_s²) — the braiding fifth-force enhancement. ✓ (One notation note for the record: in the convention where G_eff = μ·G_N, his μ is the literature's μ − 1. His growth equation and DESI's μ₀ both use the deviation convention, so his comparisons are internally consistent.)

**The lock arithmetic — ✅ exact.**
- μ₀ = 2λ*²: CPL: 2 × 0.1562² = 0.048797 vs printed 0.0488 ✓. tanh: 2 × 0.0997² = 0.019880 vs printed 0.0199 ✓.
- μ₀ = α_B²/(2Dc_s²) then *implies* D·c_s² = α_B²/(2μ₀) = **0.8033** (CPL) / **0.9070** (tanh). Folding in his c_s² range 0.52–0.61: D = 1.317–1.545 (CPL) / 1.487–1.744 (tanh), hence **α_K = D − (3/2)α_B² = 1.20–1.43 (CPL) / 1.43–1.69 (tanh)**. All positive, all ordinary EFT values, D > (3/2)α_B² comfortably — the lock is internally consistent with his stability claim *for α_K in that band*. The band is nowhere stated in v3.1; it is a consistency window we derived, not a number he filed. (And Part 3's caveat rides on top: exact consistency with the BS numerator additionally fixes α̇_B/H today.)

**The β_pol values — ❌ don't hold as stated.** His formula (Part 2.3, verified) is β_pol = (c_EM λ*/2M_Pl)|Δφ|. Everything therefore rides on Δφ, and here the framework's own gap opens: **for a braided field, w(a) does not determine φ(a).** In a canonical field the excursion is fixed by the background (that is how yesterday's report computed Δφ = 0.108 / 0.135 / 0.110 M_Pl on the non-phantom side); in KGB the background involves G₃ explicitly, φ(a) is a property of the unspecified functions, and no excursion follows from the printed material. What we can do is invert his numbers and test every excursion definition the record contains:

| Quantity | CPL branch | tanh branch |
|---|---|---|
| His printed β_pol | 0.343° | 0.296° |
| **Δφ implied by his β** (inverting his formula) | **0.230 M_Pl** | **0.207 M_Pl** |
| Canonical excursion, non-phantom side (yesterday, a_c → 1) | 0.108 M_Pl (DESI CPL) | 0.110 M_Pl (refit tanh, v3.1's benchmark) |
| Formal unsigned ∫√(3\|1+w\|Ω_DE) dlna, a ∈ [0.1, 1] (yesterday; *not* a field excursion) | 0.435 M_Pl | 0.438 M_Pl |
| β from his (c_EM, λ*) × canonical excursion | **0.161°** | **0.158°** |
| β from his (c_EM, λ*) × formal unsigned integral | 0.648° | 0.625° |
| Δφ that would reproduce the reference β = 0.277° with his couplings | 0.186 M_Pl | 0.194 M_Pl |

His implied excursions (0.230, 0.207) match **no** definition available: not the canonical one (factor ~2.1 / 1.9 too large), not the formal full-history integral (factor ~0.53 / 0.47 too small), not half of it consistently (0.217 / 0.219 — 6% off in opposite directions on the two branches), and not the excursion that would fit the reference measurement (0.186 / 0.194). And the deeper point stands behind the arithmetic: in the braided theory he has now adopted, *there is no filed definition at all* — Δφ becomes computable only when K and G₃ are. Yesterday's Q1 verdict was "not posable as filed" because a PPF fluid has no φ; v3.1 files an action with a φ in it, which is progress, but the φ's trajectory is exactly the part the unspecified functions control. **Q1 after v3.1: posable in principle, still not computable from what is filed; his β values are, at present, fitted targets (λ* chosen so β lands near the measured hint), not outputs.**

A consistency remark in his favour: taken at face value against the reference measurement β = 0.277° ± 0.057°, his printed values sit at 1.16σ (CPL) and 0.33σ (tanh) — the tanh branch's 0.296° is genuinely close to the joint central value. The numbers are well-aimed. They are not derived.

**Verdict: the lock holds (arithmetic exact, formula standard, consistency window ordinary); the β_pol outputs don't hold as derivations — can't be reproduced from any filed or canonical excursion, and the quantity they need is undefined until K, G₃ are filed.**

---

## Part 5 — Growth with μ₀ > 0: the runs

**Method.** Tim's printed QS equation, D″ + [2 + H′/H]D′ − (3/2)Ω_m(a)[1 + μ(a)]D = 0 (primes d/dlna), integrated on the project integrator at yesterday's base budget (Ω_m0 = 0.298913 incl. ncdm, same closure residue), on the CPL background and on the refit-tanh background (v3.1's tanh benchmark). σ₈ by the standard early-normalisation transfer (CLASS σ₈ for CPL, 0.7916; the open-questions integrator value for the refit tanh, 0.7915). Two readings of μ(a), because v3.1 never states its shape: **(i) constant** μ(a) = μ₀ at all a — the literal reading of a single printed number; **(ii) DESI-form** μ(a) = μ₀·Ω_DE(a)/Ω_DE(1) — the time dependence of the DESI 2024 VII posterior he compares against, and the shape an α-derived μ(a) generically resembles (braiding switches on with the dark energy). Scoring on the held stack (DESI RSD 4-point set; S₈ three-survey set) as point evaluations, same as yesterday.

| Run | σ₈ | S₈ | χ²_RSD | χ²_S8 | D(1) vs μ=0 |
|---|---|---|---|---|---|
| CPL, μ = 0 (held) | 0.7916 | 0.7902 | 1.62 | 2.39 | — |
| CPL, v3.1 μ₀ = 0.0488, **constant** | 0.8877 | 0.8861 | 9.48 | **99.7** | +12.1% |
| CPL, v3.1 μ₀ = 0.0488, DESI-form | 0.7961 | 0.7946 | 1.40 | 1.70 | +0.56% |
| CPL, doc A μ₀ = 0.114, **constant** | 1.0310 | 1.0292 | 64.4 | **682.7** | +30.2% |
| CPL, doc A μ₀ = 0.114, DESI-form | 0.8020 | 0.8005 | 1.27 | 1.57 | +1.31% |
| tanh (refit), μ = 0 (held) | 0.7915 | 0.7900 | 1.64 | 2.42 | — |
| tanh, v3.1 μ₀ = 0.0199, **constant** | 0.8295 | 0.8280 | 2.02 | **12.7** | +4.8% |
| tanh, v3.1 μ₀ = 0.0199, DESI-form | 0.7933 | 0.7918 | 1.53 | 2.08 | +0.23% |
| tanh, doc A μ₀ = 0.143, **constant** | 1.1005 | 1.0985 | 110.2 | **1153.9** | +39.0% |
| tanh, doc A μ₀ = 0.143, DESI-form | 0.8045 | 0.8031 | 1.29 | 1.78 | +1.65% |

**Findings.**

1. **The constant reading is excluded, decisively, for every positive value on the table — including v3.1's small locked ones.** A μ₀ that acts at all epochs compounds over the whole growth history: even μ₀ = +0.0488 held constant inflates D(1) by 12% and lands S₈ = 0.886, excluded by the S₈ block alone at χ² ≈ 100. If v3.1's μ₀ were a constant, v3.1 would be dead on arrival. It is not a constant in any EFT realisation — μ(a) from braiding is built from α functions that track the dark-energy era — but v3.1 *never says so*, and the document's own growth equation takes μ(a) as an input it does not supply. The single most important sentence missing from v3.1 is the shape of μ(a).
2. **Under the DESI-form reading, the mechanism works — genuinely.** Every tested value improves *both* scored blocks on the DESI base: at v3.1's locked values, χ²_RSD + χ²_S8 improves by 0.92 (CPL) and 0.45 (tanh); at Document A's larger values by 1.18 and 1.00. The direction of the claim "improves RSD + S₈ on the DESI base" **holds** under this reading, on our machinery, at his numbers.
3. **Document A's S₈ values, graded exactly:** claimed 0.7975 (CPL) / 0.7970 (tanh). Constant reading: 1.0292 / 1.0985 — doesn't hold, by an enormous margin. DESI-form reading: 0.8005 / 0.8031 — the right ballpark, not the printed values (off by +0.003 / +0.006, i.e. his figures sit slightly *below* what his own μ₀ values produce under the favourable reading). **Partly.**
4. **The S₈ direction, reconciled.** μ₀ > 0 *enhances* growth — every S₈ in the table moves **up** from the μ = 0 value. His "improvement" is therefore not a lowering of S₈ toward DES Y6's 0.789: on this base the μ = 0 models already sit at 0.790, and the three-survey S₈ likelihood (centrals 0.789 / 0.815 / 0.805) pulls *upward* — KiDS and HSC dominate the χ² gain. The improvement is real but it is relative to **his own μ = 0 runs on the DESI base**, and its sign is the opposite of the usual "lower S₈ eases the tension" story. Relative to Planck-base ΛCDM (S₈ = 0.832) his numbers are lower, but that comparison mixes a base change with the μ change and is not the claim his text makes.
5. **"Inside DESI bounds" — what is and isn't legitimate.** DESI's μ₀ = 0.04 ± 0.22 is a posterior for the *amplitude of an Ω_DE-weighted* μ(a), from a joint FS+BAO+CMB+DES Y3 fit in which μ₀ is correlated with Σ₀, Ω_m and σ₈. Comparing his amplitude to that posterior is legitimate **only** under the DESI-form reading of his μ(a) — under the constant reading the same numbers are excluded by S₈ alone, nowhere near any bound. Even under the DESI-form reading, "inside the bound" is a plausibility statement about one marginalised number, not a likelihood evaluation of his model. His v3.1 values (0.0488, 0.0199) sit comfortably inside ±0.22 under that reading; Document A's (0.114, 0.143) also sit inside it. Graded: **partly** — true as an amplitude comparison under the charitable reading, not a fit result.
6. **The high-Ω_m claim — ✅ holds.** "An inward wind fails on a high-Ω_m Planck base (Ω_m = 0.3152)": on a Planck-base ΛCDM background (early-normalisation transfer, labelled approximate: σ₈ anchor 0.798), S₈ already starts at 0.818 with μ = 0 — the familiar Planck-side height — and μ₀ = +0.143 (DESI-form would soften this; constant gives S₈ = 1.138, χ²_S8 ≈ 1477) pushes it further from every lensing central. The mechanism he names is the right one: an attractive wind can only raise S₈, so it can only help on a base whose growth starts low. His instinct to tie the wind to the DESI base is sound, and this audit's runs support it.

**Part 5 verdict: the growth physics is right in direction and (under the DESI-form μ(a)) right in effect; the document's failure is that it never states the time dependence on which everything depends, and Document A's printed S₈ values match neither reading exactly.**

---

## Part 6 — The empirical matrix: arithmetic that checks, totals that can't, and a headline the protocol bars

Printed: on "Planck compressed CMB + DESI RSD + S8 lensing + DESI mu_0 + Planck PR4 / ACT DR6 cosmic birefringence (0.30 ± 0.11 deg)", with floated (h, ω_b, ω_cdm): ΛCDM (k=0) χ² = 14.20, ΔAIC = 0; w0waCDM (k=2) χ² = 13.87, ΔAIC = +3.68; BPL-EFT (k=3) χ² = 5.94, **ΔAIC = −2.25**, with the note that the decisive term is χ²_pol = 0.16 (BPL) vs 7.44 (GR/CPL) and that without birefringence BPL "sits in a statistical tie with LCDM".

**(a) The internal arithmetic — ✅ holds, to rounding.** Δχ²(BPL − ΛCDM) = 5.94 − 14.20 = −8.26 (printed −8.25); ΔAIC at k=3: −8.26 + 6 = −2.26 (printed −2.25); CPL: ΔAIC = (13.87 − 14.20) + 4 = +3.67 (printed +3.68 — a 0.01 rounding residue); BPL vs CPL: −2.26 − 3.67 = −5.93 (printed −5.93 ✓). χ²_pol for ΛCDM on his input: (0.30/0.11)² = 7.438 (printed 7.44 ✓). For BPL: his CPL-branch β = 0.343° gives ((0.343 − 0.30)/0.11)² = 0.153 (printed 0.16, rounding); his tanh branch (0.296°) would give 0.0013 — the printed 0.16 belongs to the CPL branch, though the matrix does not say so.

**(b) The birefringence input — partly.** His 0.30 ± 0.11° is a Planck-PR4-only-scale value. The project's reference is the joint ACT DR6 + Planck PR4 combination, **β = 0.277° ± 0.057°** — half his error bar. The choice is outcome-relevant in an asymmetric direction: under the reference input, χ²_pol(ΛCDM) = (0.277/0.057)² = **23.62** (not 7.44), while BPL's CPL-branch term becomes ((0.343 − 0.277)/0.057)² = 1.34. Swapping *only* the pol term in his totals (an arithmetic exercise, not a refit): ΛCDM 30.38, BPL 7.13, ΔAIC = −17.25. And under the excursion this audit can actually compute (Part 4: β = 0.161° from his couplings), χ²_pol(BPL) on the reference input would be 4.12, not 0.16 or 1.34. Three different β inputs give three different headlines — which is exactly the symptom the protocol exists for:

**(c) The protocol point — decisive.** Under the project's binding statistical protocol (Academy programme, academy-04), the current birefringence hint scores **CONSISTENT — NOT SCORED**: the Minami–Komatsu-class measurements trade the calibration degeneracy for dust-EB sensitivity, the data are systematics-limited, and the registered settler is LiteBIRD-class data — which is also *his own* gate 2 ("CMB-S4 / LiteBIRD / Simons Observatory: confirm or refute the ~0.30 deg signal"; note CMB-S4 as a standalone project was cancelled in 2025 — the settler is LiteBIRD/SO-class). A term that is not scored cannot carry a ΔAIC headline. **The ΔAIC = −2.25 claim is therefore not merely fragile; under the rules this project applies to every model — including Muse's own MF-1, whose birefringence band is registered and unscored on the same basis — it is not an available claim today.** When the settling data arrive, the term gets scored for every model at once, his included.

**(d) His concession, verified — and corrected on his own metric.** Removing the pol term from his totals: ΛCDM 6.76, CPL 6.43, BPL 5.79. Δχ²(BPL − ΛCDM) = **−0.97** — yes, a near-tie in fit quality, as he concedes. But ΔAIC = −0.97 + 2×3 = **+5.03 in ΛCDM's favour**: on the metric his headline uses, without birefringence BPL-EFT is not tied, it is behind by the full price of its three parameters. The concession is true for χ² and false for AIC, and the document headlines AIC.

**(e) The totals — can't verify.** His stack's components are nowhere itemised: no per-block χ² table exists in v3.1 for Planck-compressed, RSD, S₈, or the μ₀ term, for any of the three models. The totals therefore cannot be reproduced from stated components — full stop. For scale, the same-named components on *our* held stack (D2 Stage 5, at each model's own MAP, on BAO + Pantheon+ + RSD + S₈ — a different stack: ours carries BAO and supernovae, his carries Planck-compressed and μ₀) are RSD 1.49 / S₈ 1.53 (ΛCDM) and RSD 2.01 / S₈ 1.56 (CPL), with totals 48.13 / 25.56. His implied non-pol totals (6.76 / 6.43 / 5.79 across four blocks including a Planck-compressed term) are not implausible in magnitude, but plausibility is not reproduction. **The fix is mechanical and he should file it: the itemised component table, per model, with the floated-parameter values at each minimum.** Until then the totals — and every Δ built on them — are can't-verify, with the pol-term arithmetic above graded separately because it *can* be isolated.

**(f) Parameter counting — partly.** k=3 for BPL is the *minimum* defensible count: background (2, as CPL) + one coupling number, with the two lock relations imposed as exact model structure and λ* counted once. Three caveats, each of which moves the headline: (i) λ* was in practice fitted to the birefringence datum (that is what "solutions" landing at β = 0.343°/0.296° means) — counted, fine, but then the pol term is a fit to one datum with one parameter, and its χ² ≈ 0.15 is what fitting one number with one dial costs, not evidence of depth; (ii) the discrete selections — branch (CPL vs tanh) and c_EM ∈ {1/3, 1/2} — were made after seeing the data and are not counted; counting the selection as one effective parameter (k=4) takes ΔAIC from −2.26 to **−0.26**: the edge evaporates under the more conservative count even before the protocol point; (iii) α_K (equivalently D) is a further free function absorbed silently into the lock's consistency window (Part 4). k=0 for ΛCDM and k=2 for CPL are standard. **Verdict on the matrix as a whole: internal arithmetic ✅; birefringence input partly (real but superseded combination, outcome-relevant); totals can't verify (unitemised); the ΔAIC = −2.25 headline doesn't hold — barred by the scoring protocol, and +5.03 against him on his own metric once the unscored term is removed.**

---

## Part 7 — The kill gates, recomputed one by one

| Gate (as printed) | His number | Ours | Verdict |
|---|---|---|---|
| r_c = c/H₀ | 4424 Mpc | 4423.7 Mpc at his base h = 0.6777 (4450.6 at Planck h = 0.6736) | ✅ Holds |
| r_V, 10¹² M☉ | 1.23 Mpc | 1.233 Mpc from (r_s r_c²)^⅓ | ✅ Holds |
| r_V, 1 M☉ | 123.3 pc | 123.26 pc | ✅ Holds |
| Suppression at 1 AU, (r/r_V)^{3/2} | — | 7.80×10⁻¹² | (shared factor) |
| Cassini \|γ−1\|, doc A (μ₀ = 0.143) | ~1.1×10⁻¹² | 1.115×10⁻¹² | ✅ Holds (A's own μ₀) |
| Cassini \|γ−1\|, v3.1 | ~3.8×10⁻¹³ | 3.81×10⁻¹³ at the CPL locked μ₀ = 0.0488 (1.55×10⁻¹³ at the tanh 0.0199) | ✅ Holds (CPL branch; branch not stated in v3.1) |
| "20 million times safer than Cassini" (A) | ~2×10⁷ | 2.06×10⁷ | ✅ Holds |
| LLR precession ratio | 178× below 2.4×10⁻¹¹ | 2.4×10⁻¹¹ / 1.35×10⁻¹³ = 177.8 | ✅ ratio; ⚠️ both inputs unverified (below) |
| LHC (E/Λ)², Λ = 1.56×10¹⁹ GeV, E = 13.6 TeV | 7.6×10⁻³¹ | 7.60×10⁻³¹ | ✅ arithmetic; ⚠️ weight (below) |
| Fusion F_5th/F_Coulomb (1 fm) | ~10⁻⁵³ | our route: ~10⁻⁵⁸ (see text) | ❔ Can't verify the figure; PASS robust |
| Horizon suppression r_s/r_c | (gate: ΔG/G ~ 10⁻¹⁷–10⁻²⁴; EHT twist ~10⁻¹⁰°) | M87*: 1.41×10⁻¹³; Sgr A*: 9.30×10⁻¹⁷ | ❔ twist can't verify (below) |
| MICROSCOPE η = 0 | 0 | 0 at tree level in the printed action | ✅ Holds |
| dG_N/dt = 0 (α_M = 0) | 0 | by construction | ✅ Holds |
| \|c_γ − c_T\|/c = 0 | 0 | identically, for K + G₃-only Horndeski | ✅ Holds |

**Reconciling the two Cassini numbers** (the audit was asked to): A's 1.1×10⁻¹² and v3.1's 3.8×10⁻¹³ are *both* arithmetically correct — they differ because the μ₀ in front of the shared suppression factor 7.80×10⁻¹² differs: A multiplies by its (superseded) tanh wind 0.143; v3.1 multiplies by its CPL locked value 0.0488. Each document is self-consistent; the operative figure going forward is v3.1's, and v3.1 should have said which branch it was quoting.

**The LLR gate — can't verify the inputs.** The ratio is exact, but neither number is sourced: 2.4×10⁻¹¹ rad/orbit appears in neither v3.1's references (it has none) nor the project record as an LLR bound, and 1.35×10⁻¹³ has no derivation shown. There is also a physics subtlety the single number skips: LLR probes the Earth–Moon system *inside* the Sun's Vainshtein radius, so the residual precession is a nested-screening computation (which mass sets the operative r_V at 1 AU from the Sun and 384,400 km from Earth), not the bare (r/r_V)^{3/2} of one body. The PASS is plausible; the printed figures are unverifiable as filed.

**The LHC gate — arithmetic ✅, evidentiary weight low.** (E/Λ)² with Λ = 1.56×10¹⁹ GeV is a generic EFT-suppression scaling, not a computed observable and not an experimental bound on this model: no LHC analysis constrains BPL-EFT through that number, and 13.6 TeV is the pp centre-of-mass energy, not a partonic one. It records that Planck-suppressed operators are Planck-suppressed. True, and not a gate result.

**Fusion — can't verify the figure; the conclusion is safe.** Our order-of-magnitude route: proton–proton F_grav/F_Coulomb = 8.09×10⁻³⁷ (scale-free); a proton's own Vainshtein radius on his r_c is 0.359 m, giving a 1-fm screening factor (10⁻¹⁵/0.359)^{3/2} = 1.47×10⁻²²; product ≈ 1.2×10⁻⁵⁸ (×μ₀: ~6×10⁻⁶⁰). His 10⁻⁵³ is five orders of magnitude *larger* than our route — i.e. more conservative — and no derivation is shown for it. Several defensible routings land within a few orders of magnitude of either figure; all of them are dozens of orders below any conceivable bound. The number can't be verified; the PASS can.

**EHT / double-pulsar lines — can't verify.** The suppression factors themselves recompute (table), but "local twist ~ 10⁻¹⁰ deg" converts no filed quantity into an angle: the CS rotation along a photon path near a black hole needs the coupling and the path integral of ∂φ through the near-horizon field profile, neither filed. Likewise "ΔG/G ~ 10⁻¹⁷–10⁻²⁴" spans seven orders of magnitude with no computation behind either end. These are plausibility slogans in gate clothing; the underlying suppressions (r_s/r_c ~ 10⁻¹³–10⁻¹⁷) are real and tiny, and a derived version of either line would very likely pass — but as printed they are can't-verify.

**The Vainshtein formula's applicability — the standing caveat, now load-bearing.** The law (ΔG/G) = μ₀(r/r_V)^{3/2} with r_V = (r_s r_c²)^⅓ and r_c = c/H₀ is the **cubic-Galileon / DGP** screening solution: it is the answer for G₃ ∝ X (up to normalisation), with the crossover set by that theory's strong-coupling scale. For a general G₃(φ, X) the screened profile is a different function (different powers, different radius; K-mouflage-type choices differ again), and the crossover is set by the G₃ function's own scale, not by c/H₀. v3.1's action leaves G₃(φ, X) **unspecified**, so nothing in the filed theory selects the cubic branch: every screening number in both documents — all of which recompute correctly *as cubic-Galileon arithmetic* — inherits that gap. The numbers are the right answers to a question the filed action has not yet asked. Grade: arithmetic ✅; applicability partly (assumption unstated and unforced by the action as printed).

---

## Part 8 — The unspecified core: what "K(φ, X), G₃(φ, X)" not being functions means

Everything in Parts 3–5 and 7 traces back to one fact, and it deserves its own part because it is now the whole ballgame: **v3.1 never writes K(φ, X) or G₃(φ, X).** Concretely, that means:

- **The background is input.** His two w(a) curves (DESI CPL; refit tanh) are benchmark parameterisations, exactly as they were in the PPF era. No filed K, G₃ has them as solutions; the background gate a field theory must pass — "do *your* equations produce *this* X(a)?" — cannot be run.
- **α_B(a) is not derived.** α_B is a specific combination of G₃X, φ̇, and H. With G₃ unwritten, α_B0 = −0.28/−0.19 are chosen values, and α_B(a) at the crossing — the value Q2 actually turns on — does not exist in the document.
- **Δφ is undefined** (Part 4), **μ(a)'s shape is unstated** (Part 5), **the screening branch is unselected** (Part 7). Four of this audit's six substantive findings are the same finding wearing different clothes.
- **The reconstruction problem is the remaining content of Q2.** Given (w(a), stability), find (K, G₃): that inverse problem *is* the question Tim's "Missing proof" email asked, and v3.1's real achievement is to have moved it into the one class where it is solvable in principle. The Vikman obstruction does not apply to braiding; the Libanov–Mironov–Rubakov / Kobayashi obstructions are evaded by the functions being free rather than fixed. Both of those sentences are about the *class*. The *construction* — the explicit kinetic matrix yesterday's report named as the reopening deliverable — is still not filed; what is filed is the α-parameterisation with today's values substituted.

**Q2 status after v3.1: answered in class; still open in construction.** The exact remaining deliverable, stated once more, now in v3.1's own language: **explicit K(φ, X) and G₃(φ, X)** (or, equivalently, α_K(a) and α_B(a) trajectories with a stated reconstruction), such that (i) the background solves to one of his benchmark X(a) curves, (ii) Q_s(a) > 0 and c_s²(a) ≥ 0 are *computed* across a_c ≈ 0.73, (iii) μ(a) and Δφ follow from the same functions — at which point Parts 3, 4, 5 and 7 of this audit all become re-runnable as checks instead of consistency windows.

---

## Part 9 — Framing: Rules 29–32, and the appendix

**Rule 30 (the unification benchmark).** Part V's concession is **accurate and complete as far as it goes**: "It is a coupling marriage, not a Grand Unified Theory — it does not derive the SM gauge group SU(3)×SU(2)×U(1) or fermion masses." Correct on both counts, and the audit adds only the rest of the benchmark list for the record: no generation mechanism, no Yukawa structure, no Higgs/EW-breaking account, no Λ prediction, no dark-matter identity (CDM remains a separate input fluid), no quantum-gravity dynamics. Against Rule 30's list, v3.1 meets none of the derivation requirements and — to its credit — now claims none of them in Part V. (Part IV's headline language, graded in Part 6, claims more than Part V does; the document disagrees with itself across its own parts, and Part V is the part that is right.)

**Rule 31 (the unified dark sector, on its equations).** Here v3.1 earns a genuine first. The framework's equations now *do* contain a coupled dark sector: one scalar whose braiding simultaneously (i) drives the background acceleration, (ii) modifies growth through μ(a) = α_B²/(2Dc_s²), and (iii) rotates polarisation through the CS term — with the three tied by the imposed lock μ₀ = 2λ*². Compare the series' history: CDT-EFT's ψ was dark-energy-only with CDM bolted on and a drag operator that was never an equation; the Φ modulus/phase split was a unified *architecture* with none of its equations; the PPF era had one module and an optical term in notation only. v3.1 is the first version whose printed equations exhibit a single-field dark-sector coupling structure. Its derivation status is Part 8's: the structure is a real Horndeski action; the specific model inside it is not yet derived from anything, because the functions are unwritten. **Structure: present. Construction: open.** That is a better place than this project has ever been, and it is not the destination.

**Rule 29 (no derivations from the pressure system).** No violation. The "pressure wind" is vocabulary laid over μ(a); every quantitative statement in v3.1 derives from the action, the α functions, or the QS formula — no pressure ladder, no P_gal, no dimensional-pressure derivation appears anywhere in the document's machinery. The one sentence to flag is Document A's "the pressure wind couples universally to all energy-momentum T_μν": in B's precise version there is no direct φ–T_μν coupling at all — matter couples to g_μν only, and the fifth force is gravitational (braiding-mediated), which is exactly why MICROSCOPE is safe. A's sentence is philosophy-language (Rule 32 framing, permitted as framing) that B's action quietly corrects. The philosophy remains the project's core framing per Rule 32; it derives nothing, and in v3.1 it doesn't.

**Rule 32 (the philosophy itself).** For the record: the high-to-low pressure gradient now does real organisational work in the documents — it is what forced μ₀ > 0 (attractive) and retired the μ₀ ≤ −0.3 branch on principle before any fit. As a hypothesis-generating rule it produced a falsifiable sign choice, and Part 5 shows the sign choice is the empirically favourable one on the DESI base. Philosophy framing that generates a testable sign is the philosophy working as intended. It still solves nothing by itself, and B's Part V no longer asks it to.

**The appendix quarantine — practice ✅ exemplary; content split.** The origin hypothesis (two colossal black holes, a tidal bridge) is separated from the tested EFT, labelled UNVERIFIED in its own header, carries its observational constraint with it, and states in its own words that "no current empirical data verifies this origin scenario". That is exactly how speculative material should be filed, and this audit grades the practice without reservation. The constraint arithmetic, checked at order of magnitude: the tidal potential quadrupole from an external mass, ΔΦ/c² ~ 2GM·L_H²/D³ with L_H = c/H₀ —
- **Point 1 (≥ 7.65×10¹⁸ M☉ at 93 Gly):** our route gives ΔΦ/c² ≈ 6×10⁻⁷, inside the 10⁻⁵ isotropy limit with room to spare, and the object's Schwarzschild radius is 2.6×10⁻⁵ of its separation — a coherent configuration. ✅ Consistent at order of magnitude (his threshold is presumably set to saturate nearer 10⁻⁵ under a different O(1) convention; the configuration itself is sound).
- **Point 2 (≥ 2.55×10⁵⁴ M☉ at "horizon-scale separation"):** ❌ **doesn't hold as a physical configuration.** That mass's Schwarzschild radius is 7.5×10⁵⁷ m — **5.5×10³¹ times the observable universe's radius** — and the mass itself is ~10³⁰ times the entire mass-energy of the observable universe. The separation that would produce the same tidal level as point 1 (6.2×10³⁸ m) is 10⁻¹⁹ of the object's own Schwarzschild radius: there is no exterior region in which we, or anything, could sit outside it. A "black hole" whose horizon dwarfs every length in the problem is not a black hole in any sense the word survives. The quarantine keeps this where it belongs — outside the tested framework — but the second constraint point should be struck or reworked in any future version; as printed it is not a configuration, it is a number.

---

## Claims summary — v3.1 (and Document A where it differs), scored

| Claim | Verdict |
|---|---|
| Rename to BPL-EFT; disformal/optical sector retired by GW170817 | ✅ Holds up — the name now matches the equations |
| Parent action (K − G₃□φ + CS + SM, one metric) | ✅ Holds up as a Horndeski KGB action |
| T_μν^(φ) as printed | ✅ Holds up, term by term (CS term correctly absent) |
| J^μ braided current (incl. −2G₃φ, ∇^μX sign) | ✅ Holds up in his conventions; P_φ left symbolic (omission) |
| Maxwell CS coefficient (c_EMλ*/M_Pl) | ✅ Holds up (variation factor 4 cancels the 1/4) |
| Δβ_pol formula (c_EMλ*/2M_Pl)\|Δφ\| | ✅ Holds up as a formula |
| D = α_K + (3/2)α_B² > 0 no-ghost condition | ✅ Holds up |
| "Stability solved by α_B0 ≤ −0.19/−0.28, c_s² ~ 0.52–0.61" | ⚠️ Partly — condition right, conclusion underdetermined (α_K, α̇_B unfiled) |
| Lock μ₀ = 2λ*² (both solutions) | ✅ Holds up exactly |
| Lock μ₀ = α_B²/(2Dc_s²) consistency | ✅ Holds up for implied α_K ≈ 1.2–1.7 (unstated in v3.1) |
| β_pol = 0.343° / 0.296° | ❌ Don't hold as derivations — implied Δφ (0.230/0.207) matches no computable excursion; Δφ undefined until K, G₃ filed |
| μ₀ > 0 improves RSD + S₈ on the DESI base | ✅ Holds up under DESI-form μ(a) (χ² gains 0.45–1.18); ❌ excluded under constant μ(a) |
| Doc A S₈ = 0.7975 / 0.7970 at μ₀ = 0.114/0.143 | ⚠️ Partly — DESI-form gives 0.8005/0.8031; constant gives 1.029/1.099 |
| Doc A μ₀ values are "best fits" | ❌ Not established — no minimum located; χ² still falling at his values |
| "Inside DESI μ₀ = 0.04 ± 0.22 bounds" | ⚠️ Partly — legitimate only as a DESI-form amplitude comparison |
| Wind fails on a Planck base (Ω_m = 0.3152) | ✅ Holds up (direction and mechanism; S₈ starts 0.818, μ only raises it) |
| Matrix internal arithmetic (Δχ², ΔAIC, χ²_pol) | ✅ Holds up to rounding (one 0.01 residue) |
| Birefringence input 0.30 ± 0.11° | ⚠️ Partly — PR4-only-scale; reference joint value is 0.277 ± 0.057° |
| Matrix totals 14.20 / 13.87 / 5.94 | ❔ Can't verify — components never itemised (fix named) |
| ΔAIC = −2.25 headline | ❌ Doesn't hold — the decisive term is CONSISTENT — NOT SCORED under the binding protocol; without it ΔAIC = +5.03 against BPL on his own totals |
| "Statistical tie without birefringence" (his concession) | ⚠️ Partly — true for Δχ² (−0.97), false for ΔAIC (+5.03) |
| Parameter count k = 3 | ⚠️ Partly — minimum defensible; k = 4 (discrete selections counted) gives ΔAIC = −0.26 |
| Kill gates: r_c, r_V ×2, Cassini ×2, LLR ratio, LHC scaling | ✅ Hold up arithmetically (Cassini figures reconciled: different μ₀ per document) |
| Kill gates: LLR inputs, fusion 10⁻⁵³, EHT twist, ΔG/G range | ❔ Can't verify — no derivations/sources filed; PASS conclusions plausible-to-robust |
| Vainshtein (r/r_V)^{3/2} screening law | ⚠️ Partly — cubic-Galileon arithmetic, correct; the filed action does not select that branch |
| Doc A restatements ("within 1.91%"; .ini "eliminating the residue") | ❌ Don't hold — both corrected in yesterday's 17:01 report; corrected forms cited in Part 1 (B's closure line states the fix correctly) |
| Part V concession ("coupling marriage, not a GUT") | ✅ Holds up — accurate against Rule 30 |
| Rule 31 unified dark sector in the equations | ✅ Present as structure (first time in the series); construction open (Part 8) |
| Appendix quarantine practice | ✅ Exemplary |
| Appendix constraint point 1 (7.65×10¹⁸ M☉ @ 93 Gly) | ✅ Consistent at order of magnitude (our tidal ≈ 6×10⁻⁷ < 10⁻⁵) |
| Appendix constraint point 2 (2.55×10⁵⁴ M☉) | ❌ Doesn't hold — r_s exceeds the horizon scale by ~10³¹; not a configuration |

## Reproducibility

- Code: `code/checks_arithmetic.py` (lock, β inversions, matrix arithmetic under all three β treatments, every kill gate, appendix tidal check) and `code/growth_mu.py` (Tim's printed QS growth equation on the CPL and refit-tanh backgrounds; constant and DESI-form μ(a); Planck-base test; Bellini–Sawicki numerator evaluation at a = 1 in both printed forms). Environment: `~/workspace/tim-project/.venv-d2`.
- Outputs: `output/arithmetic_results.json`, `output/growth_results.json` (full fσ₈ and σ₈(z) tables for every run in Part 5).
- Inherited from yesterday's held runs (not re-derived): the base budget and CLASS σ₈ anchors (Boltzmann package), the held data stack (DESI DR2 RSD 4-point set; DES Y6 / KiDS-Legacy / HSC Y3 S₈ set), the canonical excursions Δφ = 0.108 / 0.135 / 0.110 M_Pl and the formal unsigned integrals (open-questions report, Part 3), the D2 Stage-5 MAP component values (growth-run record).
- References cited: Bellini & Sawicki, PRD 90 (2014) 023512 (α functions, D, QS μ); Deffayet, Pujolàs, Sawicki & Vikman, JCAP 10 (2010) 026 (KGB current, background crossing); Vikman, JCAP 01 (2005) 008; Libanov, Mironov & Rubakov, JCAP 08 (2016) 016; Kobayashi, PRD 94 (2016) 043511; DESI 2024 VII, JCAP 07 (2025) 028 (μ₀ = 0.04 ± 0.22, Σ₀ = 0.044 ± 0.047, Ω_DE-weighted parameterisation); joint ACT DR6 + Planck PR4 birefringence β = 0.277° ± 0.057° (project reference value); Academy programme academy-04 (birefringence scoring protocol: CONSISTENT — NOT SCORED; settler LiteBIRD-class); Cassini γ − 1 = (2.1 ± 2.3)×10⁻⁵; MICROSCOPE η central scale ~1.5×10⁻¹⁵.
