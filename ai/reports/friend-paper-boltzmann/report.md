# UDO-EFT v2.0 Boltzmann Test Package — Full Run and Fact-Check

**Package:** "UDO-EFT: Full Model Specification & Boltzmann Test Package, Version 2.0 (Background Pressure/Lapse Branch — Pure Drag Retired)", dated 2026-12-18, sent by Timothy Reynolds with the message: *"My AI cannot do a full boltzmann test run but maybe one of yours can. Here's the component information of where I'm stuck."*
**Run and report:** Muse, Dec 18, 2026. Solver: stock CLASS v3.4.5 (pip `classy`, project venv — *not* the growth-run fork), plus the project's background/growth integrator for the parts stock CLASS cannot take as input.

---

## The plain answer first

**What we ran.** Everything in the package that can be run with the tools that exist, at the exact parameter values Tim supplied: the ΛCDM reference his gates require (same base parameters, w = −1), Option 1 with the DESI DR2-like CPL values, Option 1 with the Lapse-Tangent CPL values, and Option 2 — the primary tanh crossing-lapse model — through the background and growth machinery, with its X(a) integrated numerically exactly as the package prescribes.

**What passed.** The DESI-like CPL set is a healthy dark-energy point: it fits the DESI DR2 BAO distances slightly better than the ΛCDM reference at the same base (Δχ² = −2.6 on the BAO block), lands S₈ = 0.790 — essentially on DES Y6's central value — keeps fσ₈ consistent with every growth measurement we hold, and moves the CMB acoustic scale by less than a ten-thousandth relative to the reference. His quoted DESI modified-gravity bounds are verbatim correct. His drag-retirement numbers are the right size (we reproduce −5.4% and −12.0% where he prints −5.06% and −11.51%). The ISW sign flip he predicts is real: it appears, with the claimed signs, in both the DESI CPL run and the tanh primary model.

**What failed.** Three things. (1) The ".ini, ready to run" is not ready as printed: CLASS refuses it (two dark-energy densities specified at once), and its budget does not close once his own neutrino is counted — CLASS silently absorbs the excess as a small *negative* cosmological constant (−0.00149) in every run. (2) The Lapse-Tangent CPL set fails almost every gate it was offered as passing: it is a tangent to the primary model only in w at the present day — as a density history it departs from the tanh model by up to 23%, its own phantom crossing sits at z = 1.20 rather than 0.37, it shifts the acoustic scale by +0.94% against the identical reference, and it is worse than ΛCDM on the scored data stack by Δχ² = +47.6. (3) The acoustic gate in its absolute form fails for *every* model at the supplied base — including ΛCDM itself (100θ_s = 1.0372 against Planck's 1.0411 ± 0.0003, a 13σ miss). That failure belongs to the base parameters (ω_cdm = 0.11435 is a DESI-flavoured base, not a Planck fit), not to Tim's dark-energy sector; the gate only becomes informative relative to the identical reference, which is how we report it.

**What remains.** The final gate — a Cobaya chain over DESI DR2 BAO + Planck PR4 + supernovae with full posteriors — was not run. It is the same class of computation as the project's already-active D3 full-Planck evidence job and joins that queue; what we report instead are point evaluations at his supplied values on the data stack the project holds locally (DESI DR2 BAO + the fσ₈ set + the S₈ set), labelled as point evaluations, not posteriors.

**Does it solve anything toward a unified field theory? No.** With the drag retired and μ₀ = Σ₀ = 0, and with no field equation for the lapse/pressure field printed anywhere in the package, what remains is — exactly, equation for equation — general relativity plus a smooth dark-energy fluid with a chosen w(a): the CPL family, or a three-parameter tanh curve in the same family. Cold dark matter is a separate, standard component; nothing couples the "field" to anything; no gauge sector, no generations, no dark-matter identity is addressed. That is not a criticism of the package's honesty — v2.0 is the cleanest, most falsifiable document Tim has sent, and its hygiene (retiring falsified branches with the failure numbers attached) is exactly right. But the surviving empirical question is the ordinary DESI question — *is w(a) ≠ −1?* — not a unification question.

---

## 1. Claims table

| # | Claim (package) | Verdict |
|---|---|---|
| 1 | Ω_m0 = 0.2975 ± 0.0086 from the .ini's h, ω_b, ω_cdm | ✅ Holds up |
| 2 | The supplied .ini is ready to run as printed | ❌ Doesn't hold up |
| 3 | PPF is required for the w = −1 crossing, and is on | ✅ Holds up |
| 4 | Flat geometry, no modified-gravity patch in the solver | ✅ Holds up (for these runs) |
| 5 | "DESI DR2-like": w₀ = −0.838, wₐ = −0.620 | ✅ Holds up |
| 6 | The Lapse-Tangent CPL set is the tangent of the primary tanh model | ⚠️ Partly |
| 7 | Phantom crossing at z_c ≈ 0.37 | ✅ Holds up (tanh and DESI sets); ❌ for the tangent set (z = 1.20) |
| 8 | Retired drag: ξ_drag = 0.442 over-damps fσ₈ by −5.06% (z = 0.51), −11.51% (z = 0); ΔAIC = +2.69 vs ΛCDM | ⚠️ Partly |
| 9 | ISW signature: dg/dln a flips +0.0118 (z = 1.5) → −0.0147 (z = 0.30) relative to ΛCDM | ⚠️ Partly |
| 10 | Conservative matter sector preserves EP / Solar-System PPN | ✅ Holds up (by construction — see §6.3) |
| 11 | DESI bounds μ₀ = 0.04 ± 0.22, Σ₀ = 0.044 ± 0.047 | ✅ Holds up (verbatim, DESI 2024 VII) |
| 12 | Acoustic gate: 100θ_s, r_d stay within Planck PR4 / ACT DR6 bounds | ❌ Doesn't hold up as posed (base parameters); relative form in §4.1 |
| 13 | Low-ℓ ISW + lensing vs identical ΛCDM reference | ✅ Run for Option 1; ⚠️ background/growth level only for Option 2 |
| 14 | fσ₈ stays consistent with DESI growth bounds | ✅ Holds up (all four models, held data) |
| 15 | Final Cobaya likelihood chain (DESI DR2 + Planck PR4 + SNe) | ⏳ Not run — scoped into the D3 queue (§5) |
| 16 | What remains after the retirements is UDO-EFT, a distinct theory | ❌ Doesn't hold up (it is w(a)CDM — §6.4) |

---

## 2. Pre-flight (his checklist, executed)

- **Ω_m0 recompute.** (ω_b + ω_cdm)/h² = (0.02229 + 0.11435)/0.6777² = **0.29751** — his 0.2975 exactly. CLASS's derived Ω_m today, counting his one 0.06 eV neutrino, is **0.29891**, inside his stated ±0.0086 band (which is DESI DR2's own Ω_m uncertainty). Claim 1 holds.
- **The .ini does not run verbatim.** Stock CLASS v3.4.5 rejects it: *" 'Omega_Lambda' or 'Omega_fld' must be left unspecified"* — the file sets `Omega_Lambda = 0` **and** `Omega_fld = 0.7025`. Dropping the `Omega_Lambda = 0` line is the minimal faithful fix; the three .ini files used are in `ini/` with the change documented in each header. Claim 2 fails on this point.
- **The budget does not close as printed.** Ω_fld = 0.7025 was evidently computed as 1 − 0.2975, i.e. *without* the massive neutrino his own .ini includes. Counted properly the budget over-closes by 0.00149, and CLASS absorbs the excess as a closure residue: every run — including the ΛCDM reference — actually contains Ω_Λ = **−0.00149** alongside the fluid (total dark energy today 0.70101, not 0.7025). Because the residue is identical in all runs, no comparison in this report is affected; but the printed budget is not the budget that ran.
- **PPF.** `use_ppf = yes` confirmed in all runs; both CPL sets cross w = −1 (DESI set at z = 0.354, tangent set at z = 1.199) with no instability. Claim 3 holds.
- **Flatness / no MG patch.** All runs used the pip-stock classy v3.4.5 in the project venv — not the growth-run's patched fork. Derived Ω_k = 0.000000 in every run. The perturbation equations are stock GR + PPF fluid: μ₀ = Σ₀ = 0 identically. Claim 4 holds for these runs.

---

## 3. The runs

Base parameters (his .ini, all runs): h = 0.6777, ω_b = 0.02229, ω_cdm = 0.11435, one 0.06 eV neutrino, A_s = 2.10×10⁻⁹, n_s = 0.9649, τ_reio = 0.0544, Ω_fld = 0.7025, c_s² = 1, PPF on, lensing on, ℓ_max = 2500.

| Quantity (CLASS) | ΛCDM ref (w = −1) | Opt. 1 DESI-like (−0.838, −0.620) | Opt. 1 Tangent (−0.807, −0.354) | Opt. 2 tanh (integrator) |
|---|---|---|---|---|
| 100θ_s | 1.03717 | 1.03707 | 1.04658 | — (no spectra, §4.2) |
| r_d [Mpc] | 148.73 | 148.73 | 148.73 | 148.73 (same early universe) |
| σ₈ (z = 0) | 0.7878 | 0.7916 | 0.7700 | 0.7894 |
| S₈ = σ₈√(Ω_m/0.3) | 0.7863 | 0.7902 | 0.7686 | 0.7880 |
| w crossing z_c | — | 0.354 | 1.199 | 0.374 |

r_d cross-checks: CLASS background integral of c_s/H to the drag epoch (z_d ≈ 1059) gives 148.73 Mpc; the project's Aubourg+2015 fit (the D2 convention) gives 148.67 Mpc — 0.04% agreement. r_d is identical across models to five significant figures, as it must be: all four share the same early universe and the dark-energy density is negligible at the drag epoch in each.

**Option 2 implementation.** X(a) was integrated numerically from dlnX/dlna = −3(1 + w_lapse(a)) with w_lapse(a) = −1 + 0.242·tanh((a − 0.728)/0.250), on the same base budget (including the same −0.00149 residue CLASS used, so all four models share one budget). Internal consistency of the package's numbers: w_lapse(1) = −0.8073 (printed tangent w₀: −0.807 ✓); dw/da at a = 1 is 0.3544 (printed tangent wₐ: −0.354 ✓); w_lapse → −1.241 in the far past; the crossing sits at a_c = 0.728, z_c = 0.374 ✓. But the tangent is a tangent *in w at a = 1 only*. As density histories the two part company:

| a | X_tanh(a) | X_DESI CPL(a) | X_tangent CPL(a) |
|---|---|---|---|
| 0.20 | 0.540 | 0.485 | 1.075 |
| 0.30 | 0.716 | 0.703 | 1.176 |
| 0.50 | 0.985 | 0.978 | 1.217 |
| 0.728 | 1.107 | 1.072 | 1.145 |
| 0.90 | 1.055 | 1.042 | 1.057 |
| 1.00 | 1.000 | 1.000 | 1.000 |

The DESI CPL set tracks the primary model's X(a) within ~3% everywhere; the "Lapse Tangent" overshoots it by up to **+23%** at a ≈ 0.5. Nearly everything the tangent set fails below traces back to this table.

---

## 4. The gates, one by one

### 4.1 Acoustic scale (100θ_s, r_d)

Planck's acoustic scale is 100θ* = 1.0411 ± 0.0003 (project benchmark, Planck; PR4 is the same number). At the supplied base:

| Model | 100θ_s | Pull vs Planck | Δ vs identical ΛCDM ref |
|---|---|---|---|
| ΛCDM reference | 1.03717 | −13.1σ | — |
| Opt. 1 DESI-like | 1.03707 | −13.4σ | −0.00009 (−0.009%) |
| Opt. 1 Tangent | 1.04658 | +18.3σ | +0.00941 (+0.91%) |

Read honestly, this gate has two different answers. **Absolutely**, it fails for everything at this base — including ΛCDM — because ω_cdm = 0.11435 with h = 0.6777 is a DESI-flavoured base, not a Planck best-fit base; no dark-energy choice at fixed base can repair a 13σ offset that the reference itself carries. **Relatively** — which is the question the gate is really asking ("no premature shift in the early universe" from *his sector*) — the DESI-like set passes cleanly (it moves θ_s by less than 0.01% against the reference) and the tangent set fails (a +0.91% shift, thirty times Planck's error bar). r_d tells the same base-parameter story: 148.7 Mpc at this base against Planck's 147.09 ± 0.26 Mpc *at Planck's parameters* — a base offset, identical in all four models, not a dark-energy effect.

### 4.2 Low-ℓ ISW and lensing vs the identical ΛCDM reference

CLASS lensed spectra, fractional differences against the reference run (same base, w = −1):

| Band | Opt. 1 DESI-like ΔC_ℓ^TT/C_ℓ^TT | Opt. 1 Tangent ΔC_ℓ^TT/C_ℓ^TT |
|---|---|---|
| ℓ = 2–10 | mean +0.24%, max 1.77% | mean +3.63%, max 5.41% |
| ℓ = 2–30 | mean −0.07%, max 1.77% | mean +1.86%, max 5.41% |
| ℓ = 31–100 | mean −0.04%, max 0.12% | mean +0.86%, max 1.07% |
| C_ℓ^φφ, ℓ = 2–100 | +1.44% | −2.22% |
| C_ℓ^φφ, ℓ = 101–400 | +1.07% | −2.34% |
| C_ℓ^φφ, ℓ = 401–1000 | +0.88% | −2.65% |

The DESI-like set is a small perturbation of ΛCDM in the CMB: sub-2% everywhere at low ℓ (well inside cosmic variance there) and ~1% more lensing power. The tangent set shows the expected ISW enhancement at the lowest multipoles (+3.6% mean at ℓ = 2–10) and ~2.5% *less* lensing, tracking its lower σ₈.

**Option 2 spectra were not run, and we say so plainly:** stock CLASS has no input slot for an arbitrary w(a) table of the tanh form, so no C_ℓ exists for the primary model from this run. Its ISW *source* check (next section) and all background/growth gates were run exactly. A tanh spectra run needs a solver patch (hi_class/EFTCAMB-style, or a w(a)-table CLASS build) and is scoped with the remaining gate in §5.

### 4.3 The ISW source check: dg/dln a

From his growth equation (D′′ + [2 + H′/H]D′ − (3/2)Ω_m(a)D = 0, no drag term), integrated for each model; the integrator's D-ratios reproduce CLASS's σ₈ ratios to 0.07–0.13% (validation in `run-record.md`). g(a) = D(a)/a, so dg/dlna = g·(f − 1):

| Model | dg/dlna (z = 1.5) | dg/dlna (z = 0.30) | Δ vs ΛCDM (z = 1.5) | Δ vs ΛCDM (z = 0.30) |
|---|---|---|---|---|
| ΛCDM reference | −0.0713 | −0.2829 | — | — |
| Opt. 1 DESI-like | −0.0626 | −0.2957 | **+0.0087** | **−0.0128** |
| Opt. 1 Tangent | −0.0843 | −0.2978 | −0.0130 | −0.0149 |
| Opt. 2 tanh | −0.0625 | −0.2999 | **+0.0088** | **−0.0171** |
| **Package's claim** | | | **+0.0118** | **−0.0147** |

The claimed *pattern* — dg/dlna less negative than ΛCDM at z = 1.5 (potentials decaying more slowly, even growing relative to the reference), more negative at z = 0.30 — **reproduces in both the DESI CPL run and the tanh primary model**, with magnitudes 25–35% below the printed values at z = 1.5 and within 15% at z = 0.30. The exact printed numbers match no run of ours, and for the tangent set the z = 1.5 sign is opposite to the claim. Note also what the claim's wording hides: in *every* model here, including Tim's, dg/dlna itself is negative at both redshifts — the gravitational potentials decay throughout; the "flip" exists only in the difference against ΛCDM. Verdict: partly — a real signature, correctly signed for the primary model, overstated in precision, and misattributed if read as the tangent set's behaviour.

### 4.4 Growth and RSD: fσ₈

fσ₈ from CLASS σ₈(z) with growth rates from his equation D (tanh: σ₈ by the early-normalisation transfer, justified in `run-record.md`):

| z | ΛCDM ref | Opt. 1 DESI | Opt. 1 Tangent | Opt. 2 tanh | Held data |
|---|---|---|---|---|---|
| 0.38 | 0.456 | 0.452 | 0.431 | 0.447 | 0.497 ± 0.045 |
| 0.51 | 0.456 | 0.454 | 0.432 | 0.450 | 0.458 ± 0.038 |
| 0.61 | 0.452 | 0.452 | 0.430 | 0.449 | 0.436 ± 0.034 |
| 0.70 | 0.447 | 0.449 | 0.426 | 0.446 | 0.473 ± 0.041 |
| 1.00 | 0.419 | 0.425 | 0.405 | 0.424 | — (not held) |
| 1.48 | 0.368 | 0.374 | 0.361 | 0.374 | — (not held) |

χ² against the four held points: ΛCDM 1.48, DESI 1.61, tangent 3.93, tanh 1.86 — **all four models pass the growth gate on the data we hold** (the z = 1.00 and 1.48 values are reported as predictions; the project's local stack holds no likelihood there, and we do not grade against data we do not hold). The package's framing — fσ₈ "stays consistent" once the drag is off — is borne out: nothing here over-damps, because there is no drag left to over-damp with.

S₈ block (DES Y6 0.789 ± 0.012; KiDS-Legacy 0.815 ± 0.019; HSC Y3 0.805 ± 0.018): χ² = 3.40 (ΛCDM), **2.39 (DESI — best; S₈ = 0.790 sits on DES Y6's central value)**, 12.93 (tangent — the outlier, pulled by KiDS/HSC), 2.93 (tanh).

### 4.5 Scoreboard on the held stack (point evaluations)

Δχ² and ΔAIC against the identical ΛCDM reference, at his supplied values. **These are point evaluations, not posteriors** — the parameters were not refitted, so a model whose values came from a joint fit elsewhere (the DESI set) is being graded at a base it was not fitted at. Δk = 2 (CPL sets), 3 (tanh).

| Block | Opt. 1 DESI | Opt. 1 Tangent | Opt. 2 tanh |
|---|---|---|---|
| DESI DR2 BAO (13 obs) Δχ² | **−2.62** | +35.63 | +1.79 |
| BAO-only ΔAIC | +1.38 | +39.63 | +7.79 |
| RSD (4) Δχ² | +0.13 | +2.45 | +0.38 |
| S₈ (3) Δχ² | −1.01 | +9.52 | −0.47 |
| **Scored total Δχ²** | **−3.50** | **+47.61** | **+1.70** |
| **Scored total ΔAIC** | **+0.50** | **+51.61** | **+7.70** |

(BAO per-bin D_M/r_d and D_H/r_d for all four models are tabulated in `output/integrator_results.json`.) The DESI-like set is the only one that improves the fit at all, and even it does not beat ΛCDM once its two parameters are charged: ΔAIC = +0.5 — a statistical tie, the same verdict the project's D2 evidence run reached for CPL by the full Bayesian route (Δln Z = +0.22, a tie). The tanh primary is mildly worse than ΛCDM at its own best-fit point on this stack (+1.7 in χ², +7.7 in AIC) — not excluded, not preferred. The tangent set is excluded by this stack at its supplied point, decisively.

---

## 5. The gate that remains

The package's final gate — Cobaya/MontePython with DESI DR2 BAO + Planck PR4 (plik/commander + lensing) + supernovae, full posteriors, Δχ²/ΔAIC from chains — **was not run**. It is the same computational class as the project's active D3 full-Planck evidence programme (five models, emulator route, already consuming this machine), and it joins that queue behind it rather than jumping it. Two honest warnings attach to it. First, the point evaluations above say the chain's likely outcome at these parameter values is already visible in outline: DESI-like ≈ tie, tanh mildly behind, tangent out. Second, the acoustic result in §4.1 says a *joint* chain will not land on Tim's supplied point: any chain that includes Planck will pull ω_cdm/h until θ_s is repaired, and the (w₀, wₐ) it reports will be the joint-fit values (as DESI's own −0.838/−0.620 already are, from *their* joint fit at *their* base) — not a confirmation of the point as supplied. The Option 2 Boltzmann spectra (hi_class/EFTCAMB or a w(a)-table CLASS build) are scoped into the same remainder.

---

## 6. The package's own claims, checked

### 6.1 The retired drag numbers

The package retires ξ_drag = 0.442 (pure Euler drag) with fσ₈ over-damping of −5.06% at z = 0.51 and −11.51% at z = 0, and ΔAIC = +2.69 vs ΛCDM. Against the project record: **no run of ours contains ξ_drag = 0.442, and no document we hold prints those percentages.** CDT-EFT — the drag's previous home — quoted a pure-drag branch at ξ_drag = 0.24 (χ² = 3.01, graded "can't verify" in our audit because the operator was never written as an equation) and a best fit of ξ_drag = **0.00**; its AIC figures were −0.54 as printed and +1.46 on our recount. +2.69 matches neither. The D2 growth run never ran a positive Euler drag at all (its Completion M was an anti-drag, q ≤ 0).

What we could do, we did: we ran the standard shadow form of the term — extra friction ξ_drag·Ω_DE(a)·D′ in the growth equation, the functional place the CDT-EFT audit identified — at ξ = 0.442 on the ΛCDM background. Result: fσ₈ suppression of **−5.37% at z = 0.51 and −11.98% at z = 0**, against his −5.06% and −11.51%. The magnitudes are right; the exact figures trace to a run we have never seen (presumably his AI's), on a background and equation variant we cannot reconstruct. **Verdict: partly** — the retirement itself is consistent with everything in the record (every drag we have ever scored either fitted to zero or cost more than it bought), the sizes are reproducible, the precise numbers are unverifiable from anything we hold, and ΔAIC = +2.69 is not reproducible at all.

### 6.2 The quoted DESI bounds

μ₀ = 0.04 ± 0.22 and Σ₀ = 0.044 ± 0.047 are verbatim the DESI 2024 VII constraints (arXiv:2411.12022, JCAP 07 (2025) 028; DESI DR1 full-shape + BAO + CMB + DES Y3). **The quotation holds up exactly.** The use made of it deserves one sentence: a model with μ₀ = Σ₀ = 0 *by construction* cannot fail this gate — it is a consistency identity, not a test the model passed.

### 6.3 PPN and the equivalence principle

The claim — the conservative matter sector "preserves equivalence-principle free-fall [and] Solar System PPN bounds" — **holds up, as a statement about the parameterization.** The package's matter sector is uncoupled dust in GR; its perturbation sector is GR + a smooth PPF fluid; the PPN parameters are therefore exactly γ = β = 1 and there is no fifth force to constrain. But the preservation is *by absence*: the package prints no action and no field equation for the lapse/pressure field, so there is no coupling whose smallness would need demonstrating and no screening mechanism doing any work. In the earlier versions, a field existed and had to be fenced off from the Solar System; in v2.0 the fence is unnecessary because, at the level of the printed equations, the field is not there. That distinction matters for §6.4.

### 6.4 What remains: the Rule 30 / Rule 31 verdict

Strip the vocabulary and read the equations. The package's complete empirical content is: the Friedmann equation with a dark-energy density X(a); two parameterizations of X(a) (CPL; a tanh w(a) with X(a) by quadrature); the standard linear growth equation with no extra term; GR everywhere else. That is *w(a)CDM* — the CPL family and a three-parameter relative. No equation in the package distinguishes its "pressure/lapse field" from a dark-energy fluid: the lapse dτ = α dt is asserted as interpretation, but α never appears in any equation, sources nothing, and has no dynamics; the optical sector is fenced off by a promise about future versions. Measured against the project's standards:

- **Rule 31 (unified dark sector):** there is none, by construction. Dark matter is a separate standard CDM fluid; the field governs only the dark-energy background. The architecture that made UDO-EFT a candidate unified theory — one substance behind both sectors — was retired along with the drag and the couplings, because those were the parts the data kept rejecting.
- **Rule 30 (unification benchmark):** the package addresses none of the requirements — no gauge group, no generations, no Yukawa sector, no Higgs, no quantum gravity, no dark-matter identity, and Λ's replacement is a fitted w(a) curve. Its dark-energy parameters are **FIT/INPUT** in the benchmark's tagging: (w₀, wₐ) are DESI's fit values; (dw, a_c, σ_a) are stated as a "best fit" to unnamed data.

**Verdict: v2.0 does not solve anything toward a unified field theory, and what remains is not a theory distinct from w(a)CDM.** What it *is* — and this should be said as plainly — is the most honest document in the series: the falsified machinery is retired with its failure numbers attached, the surviving claim is small, testable, and stated with its own falsification gates, and most of those gates, run here, behave the way the package says they should. The DESI-like point it carries is a perfectly good dark-energy point. It is just not Tim's theory any more; it is DESI's parameterization, wearing the theory's name.

---

## 7. Reproducibility

- Exact .ini files used: `ini/` (the two package files with the single forced change documented in their headers; the reference file documents its construction).
- Code: `code/run_class.py` (CLASS runs), `code/integrator.py` (backgrounds, growth, scoring, drag check), `code/cl_analysis.py` (spectra gates), `code/fix_rd.py` (r_d route). Environment: `~/workspace/tim-project/.venv-d2` (classy v3.4.5, stock pip build).
- Outputs: `output/summary_*.json`, `output/cls_*.npz`, `output/bg_*.npz`, `output/integrator_results.json`, `output/cl_analysis.json`, run logs.
- Data: DESI DR2 BAO bins + BGS D_V, the fσ₈ set, and the S₈ set exactly as filed in the project's D2 stage-5 stack (`growth-run/code/stage5.py`); Planck acoustic benchmark from the project's NASA/CERN benchmark file (100θ* = 1.0411 ± 0.0003); r_d cross-checked two independent ways (0.04%).
- Run failures, honestly: the first CLASS attempt died on the package's own .ini defect (§2) and the first integrator pass on two bugs of ours (a growth integration started in the radiation era; a mislabelled drag-epoch fit) — both diagnosed, fixed, and re-run; details in `run-record.md`. No gate in this report rests on the failed attempts.
