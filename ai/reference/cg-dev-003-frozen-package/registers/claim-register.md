# Tim Project — Claim Register

**Title:** Canonical Scientific Claim Register — Tim Project
**Extracted from:** `~/workspace/tim-project/reference/project-bible.md` (§2 Master claim ledger, §2.0–§2.10) on 2026-12-19; cross-checked against `~/workspace/tim-project/QUEUE.md` and `~/workspace/tim-project/own-model/predictions-ledger.md` where noted
**Update discipline:** Entries are appended with date + source reference; statuses changed only with a filed source; this register never overrides the source documents. Corrections follow the source documents' Rule 20 format and must be entered in the source first.

## Structure / mapping note

The Project Bible's master claim ledger does **not** use the four grades holds up / partly / doesn't hold / can't verify alone. Its statuses are: **HOLDS / PARTLY / FAILS / INPUT** (asserted, not derived) / **OPEN** (genuinely undecided, computation owed) / **CLOSED** (route proved impossible or falsified), with qualified forms (e.g. HOLDS as arithmetic, HOLDS conditionally, FAILS as derivation). This register follows that structure faithfully.

Mapping to the four-grade shorthand, for reading only: HOLDS ≈ holds up; PARTLY ≈ partly; FAILS ≈ doesn't hold; INPUT / OPEN / CLOSED have no four-grade equivalent and are **not** collapsed into "can't verify" — INPUT means asserted not derived, OPEN means computation owed, CLOSED means proved impossible/falsified. Where the bible gives a qualified status, the qualification is retained.

All L-entries present in the bible (L-01…L-73) are extracted below. Claim wording is shortened; the bible is authoritative for full wording and proof.

## §2.0 All-versions conclusion (standing, bible §2.0)

The framework is a viable, reproducible quintessence-braiding dark-energy EFT, **not a unified theory** — matter sector is input in every version, galaxy/MOND sector never became dynamics, and Tim's field cannot be both dark matter and dark energy in his action's kinetic structure. V4 restates: a consistent, empirically uncontradicted dark-sector phenomenology with six registered kill-sets, solving nothing toward a unified field theory.

| ID | Claim (short) | Source document / version | Grade (bible status) | Where graded |
|---|---|---|---|---|
| L-01 | Action is Horndeski, 2 tensor + 1 scalar DOF, no Ostrogradsky ghost | v11.x / Model line | HOLDS (structure) | Model v1 §2.1; Model v2 §2.1 (bible §2.1) |
| L-02 | c_T = c identically (α_T = α_M = 0); GW170817 satisfied by construction | v11.x–Model line | HOLDS | Model v1 §2.2; Model v2 §2.2 |
| L-03 | D_kin > 0 and 0 < c_s² < 1 on trajectory (background/linear) | v11.x / repaired / v11.6 | HOLDS at that level — as-published minima min D_kin = +0.001919 at z=2.317, min c_s² = 0.7599; repaired min D_kin = +0.002206 at z=3, min c_s² = 0.7480; v11.6 baseline min D_kin = 0.002206, grid-worst 0.000446 | Model v1 §2.3; v11.6 report §2; friend-paper-v116 |
| L-04 | Nonlinear well-posedness of braiding sector | Horndeski (general) | OPEN — generic Horndeski only weakly hyperbolic (Papallo–Reall); strong hyperbolicity only at weak coupling; MGH check at Tim's c₂/c₃ never run; all project stability claims background/linear only | Model v2 §2.1; math-physics-phd.md; sweep phd2-01 |
| L-05 | v11.3 stability numbers are genuine | v11.3 | HOLDS (for toy system actually integrated: c₂=0.1, c₃=0.08 — not bridged values) — raw min D_kin = +0.0004746, min c_s² = +0.89405, both at z=3.0 | friend-paper-v113/report.md §1.2; audit-checks.txt |
| L-06 | v11.2 §3D stability prints ('min(D_kin) = −0.0057 > 0') | v11.2 | FAILS — self-refuting as printed; root cause −X ghost | friend-paper-v112; friend-paper-v113/report.md |
| L-07 | Parameter bridge S_gal = 1.1848 → c₂ = 1.7548, c₃ = 0.0770 | v11.4 | HOLDS arithmetically; status INPUT-SCALE per Rule 29, not derivation | friend-paper-v114/report.md §1.2, computations.txt |
| L-08 | α₃ = 0.065 (v11.4 onward) | v11.4–v11.6 | INPUT — silently changed from 2.4 with no change-log; with α₃=2.4, c₃ would be 2.8436 | friend-paper-v114/computations.txt |
| L-09 | λ_V = 1.1 | v11.3 onward | INPUT — silently changed from 1.45 (v11.2), no log entry | friend-paper-v112/v113 papers |
| L-10 | M_gal = 1.794×10⁻¹² GeV (= 1.794 meV) | v11.x | INPUT SCALE (Rule 29) | friend-paper-v110/computations.txt §2; v11.2 report §1.1 |
| L-11 | Pressure ladder (P₀, P_gal, P_crit = 7.752×10²⁴ Pa) | v11.x | HOLDS as arithmetic/bookkeeping; NO derivation credit (Rule 29) | friend-paper-v93/report-v103.md #26; friend-paper/computations.txt; PROJECT-RULES Rule 29 |
| L-12 | Published V₀ = 0.72 realizes stated Ω_m0 = 0.30 cosmology | v11.x papers | FAILS — honest integration gives E(0)=0.708, Ω_m(0)=0.598 | Model v1 §2.3; Model v2 §2.3 |
| L-13 | V₀ is predicted by framework | v11.x / Model / v11.6 | FAILS — V₀* = 2.8189 (project) and v₀ = 2.817791 (Tim v11.6) are same closure fit, 0.04% apart | Model v2 §2.3; expansion-algorithm-v2.md §3 |
| L-14 | PPN total |γ−1| = 1.95×10⁻¹⁶ is a derived prediction | v11.x | FAILS as derivation — β_eff ≡ Φ_N defined, not derived, in every v11.x version; superseded in V4 by performed PPN derivation (L-38) | friend-paper-v113/report.md §2; v114 §3; v115 §3; v116 §2 |
| L-15 | Papers' J_src / β_eff follow from disformal coupling | v11.x | FAILS — varying S_SM gives no linear static source; J_src is imported conformal-type source | Model v1 §2.4, §3.4; Model v2 §2.4 |
| L-16 | Solar-system safety | v11.x / V4 | HOLDS conditionally — Cassini-safe on both branches of underived source; in V4 superseded by derived profile + registered null (L-38) | Model v1 §2.4 table; v4 §2.2 |
| L-17 | BAO viability: thawing trajectory χ² = 9.3 (BAO-only, 13 pts) vs CPL 9.9, ΛCDM 14.6 | v11.4 trajectory (v11.5: 9.5; v11.6: 9.3) | HOLDS as scored | Algorithm v1; friend-paper-v115/report.md §7(b); v116 report §2 |
| L-18 | Joint-fit standing (28-pt instrument): CPL 29.8 < project 34.7 ≈ Tim v11.6 35.3 < ΛCDM 57.0 | Algorithm v2 instrument | HOLDS as scored | expansion-algorithm-v2.md; expansion_test_results_v2.txt |
| L-19 | Growth: σ₈ = S₈ = 0.786 | Capstone / Model v1–v2 (Ω_m=0.30, Planck z=3 anchor) | HOLDS as computed (QS approx.); NOT V4's number — V4's own S₈ uncomputed at bible date | Model v1 §2.5; Model v2 §2.5; v4-vs-current-models.md §1.2 |
| L-20 | Early-universe cleanliness (Ω_ψ tiny at BBN/recombination) | Repaired trajectory | HOLDS — passes bounds by 7–33 orders | Model v1 §2.5; Model v2 §2.6 |
| L-21 | A full CMB likelihood has been run for any version | All versions | FAILS — never run, either side; only distance priors (R, l_A) | Model v1 §3.6.2; Model v2 §4.2; Algorithm v2 §8 |
| L-22 | DESI prefers model's (w₀, wₐ) | v21.x handbook trajectory | FAILS — adopted trajectory CPL-equiv. (−0.8465, −0.2098); handbook trajectory (−0.9083, −0.1553) 2.33σ/2.75σ from DESI+CMB centrals; canonical scalar never crosses w=−1 | repaired-udo-eft.md §2.5; v3 O-6; v4 §2.3 |
| L-23 | θ_* = 1.04110 'predicted' | v21.x | FAILS as prediction — FIT: n_dis chosen so θ_* lands on Planck central value | Benchmark row 1; v21.3 reports |
| L-24 | Local H₀ = 72.81 derived | v21.x | FAILS as derivation — FIT: γ_dis reverse-engineered 67.40 → 72.81 | Benchmark row 4; v19.5 report §2 |
| L-25 | Ω_DE,0 derived (v21.3+) | v21.3+ | FAILS — value silently changed 0.6847 → 0.68645, relabelled derived while .ini shoots V₀ to hit it; closed form conditional on M_dis and unstated C_1loop = 1.004364 | v21.3 reports §3; v3 Part I; standalonev2 item 7 |
| L-26 | Λ = 0 solves cosmological-constant problem | v21.x / Model v2 / Repair | FAILS as solution — unimodular makes Λ integration constant, fails Weinberg (iv) in substance; portal sources δV ≈ 4×10⁵² ρ_DE; in V4 ACCOMMODATED, not predicted; NOT REPAIRABLE within hypothesis | Model v2 §3.6; repaired-udo-eft.md §2.5 |
| L-27 | Σm_ν from framework | v21.x | INPUT/FIT — m₃ = 0.0500 eV via seesaw with unstated y_ν; Σ ≈ 0.059 eV is oscillation floor inserted | Benchmark row 8; v21.3 report §1.8 |
| L-28 | Tim's action contains a unified dark-sector regime | v11.x / Model action | FAILS — PROVED absent: kinetic w ∈ [1/5,1] for β>0, no dust branch; potential only w≈−1; c_s² = 0.75–1 where field matters | Model v2 §3.3 |
| L-29 | 'M_DM = 0' | v19.5–v21.x | FAILS as elimination — ω_A,stiff = 0.11944 occupies CDM slot, 0.47σ from Planck Ω_ch²; CLASS patch evolves δ_A/θ_A with CDM equations verbatim | v19.5 report; v21.3 reports; deeper-pass §4; v4 §2.1 |
| L-30 | Condensate sound-speed closure (c_s,A² = 0, π_A = 0) | v19.5 / v21.3 / Repair | v19.5: INPUT (hand-typed); v21.3: PARTLY (formula exists, c_ratio=0.25 hand-inserted, c_i never printed, text/code disagree ~27 orders); Repair [R6]: DERIVED at c₁₃=0, c₂=0 (unprotected choice) | v19.5 report; v21.3 reports §1.5–1.6; repaired-udo-eft.md §2.6 |
| L-31 | Magnetic/MHD effects organize dark sector | Neon / v21.9; philosophy claim 6 | FAILS as mechanism — Bullet Cluster magnetic pressure 100–1,000× too weak; MHD term inserted by hand | report-series-context.md §2.2; v3 O-4; phd2-11 |
| L-32 | Cluster shutoff / Coma boost | v19.5–v21.3 | FAILS — shutoff inserted tanh ansatz; Coma 11.07× point suppressed ~45× by its own Gaussian; WITHDRAWN in repair | v19.5 report §3; repaired-udo-eft.md §2.8 |
| L-33 | SPARC RMS 0.017 dex at zero free parameters | v19.5–v21.3 | FAILS — below every published floor / error floor 0.046 dex; no residuals; WITHDRAWN in repair, replaced by σ_tot = 0.065 ± 0.006 dex | v19.5 report §3.5; repaired-udo-eft.md §2.8; v4 row 17 |
| L-34 | Q(a) exchange is a real discriminator | v21.x / Repair / V4 | HOLDS as mathematics, OPEN as physics — solution verified; exists in neither handbook nor its code; unimplemented in any Boltzmann code at bible date; scored only via D2 | v3 Part I; repaired-udo-eft.md §2.4; v4 §2.4 |
| L-35 | v23.1 Φ (modulus=dust/superfluid, phase=DE) is unified dark sector | v23.1 | PARTLY — first genuine unified-dark-sector ARCHITECTURE under Rule 31, with none of its equations (constants never printed; T_c is label, not mechanism) | friend-paper-last/report.md §§4,12; v4 §2.4 |
| L-36 | gCG unifies dark sector | Algorithm v2 comparator | FAILS except at Λ+dust corner — best fit A_s=0.725, α=0.0, total 58.9 | Algorithm v2 §6; Model v2 §3.3 |
| L-37 | Repair [R10] conformal factor A(ψ)=e^{βψ/M_Pl} produces genuine linear static source | Repair | HOLDS as algebra — only mechanism repaired in full | repaired-udo-eft.md §2.10 |
| L-38 | [R10] has observable static phenomenology | Repair / deeper pass / V4 | FAILS — priced DEAD at allowed β (<4×10⁻⁸ Oklo); all static consequences ≲4×10⁻¹⁵; 'Cassini-safe by ~8×' framing WITHDRAWN (C-13) | deeper-pass §§1–2; v4 §2.2 |
| L-39 | Papers' static numbers (K_eff = 1.001337 etc.) describe repaired framework | v11.x / v12.4 | FAILS — withdrawn in repair; as v11.x numbers they are verified arithmetic on underived source | repaired-udo-eft.md §1, §2.10; friend-paper-v116/report.md |
| L-40 | Spectral variational principle can select SM point (D_F(ψ) route) | Unification / Model v2 / Repair | CLOSED — PROVED impossible as spectral principle (deeper pass §7) | deeper-pass §7; v4 §4.1 |
| L-41 | Gauge group is derived | All versions | FAILS in every version — SU(3)×SU(2)×U(1)/ℤ₆ (or Pati–Salam) ASSUMED; Rule 30: INPUT | report-v103.md #7; v4 §5 |
| L-42 | Three generations are derived | All versions / Furey–Hughes | FAILS as dynamics for everyone; at REPRESENTATION level Furey–Hughes (2025) construct three generations — project's earlier 'one generation only' corrected (C-09) | correction-furey-hughes-draft.md; Model v2 §3.2; phd2-03 |
| L-43 | Gauge couplings (59.01, 29.57, 8.47) are derived | v19.5 / v21.3 | v19.5: FAILS (own RGE gives 58.72, 29.57, 7.94); v21.3: FIT, honestly presented (two-stage RGE + stated thresholds reproduces 59.008, 29.571, 8.467; coefficients asserted, not computed) | v19.5 report §3.1; v21.3 reports §1.1 |
| L-44 | m_H is computed | All versions | FAILS in every version — 125.18 GeV adopted, never computed (v12.4 code prints 132.11 GeV); his PDG 2026 citation 125.13 ± 0.11 is CORRECT (O-1) | friend-paper-v124/report.md §3B; v3 O-1 |
| L-45 | CKM elements are outputs | v12.4 / benchmark | FAILS — printed values are PDG numbers; INPUT | Benchmark row 15; friend-paper-v124/report.md §5 |
| L-46 | Proton lifetime τ_p > 10³⁶ yr at M₀ = 7.878×10¹³ GeV | v19.5–v21.9 / Repair / V4 | FAILS as printed — dim-6 gives ~2.08×10²⁷ yr, 7 orders below Super-K; pure-symmetry fix PROVED impossible; Repair/V4 route ℤ₃^B floor ~1.9×10⁴⁵ yr conditional | v19.5 report §3.4; v3 H-2; repaired-udo-eft.md §2.1; deeper-pass §6; v4 §2.7 |
| L-47 | Leptogenesis yields η_B = 6.12×10⁻¹⁰ | v19.5–v21.9 / Repair | FAILS as printed — ε_CP^max mislabelled by exactly 1,000×; Repair: consistent region exists, near-maximal ε overproduces ~190×; no texture ever printed | v19.5 report §3.2; v3 H-1, O-3; repaired-udo-eft.md §2.2 |
| L-48 | κ_λ / Higgs self-coupling | All versions | NO STATEMENT in every version (bible status; = can't verify / no statement — not graded) | Benchmark row 13 |
| L-49 | μ_H = 0.999997 | v21.x | PARTLY — off-shell ratio identity; μ_H does not follow from it alone; consistent with ATLAS/CMS | Benchmark row 12; v21.3 reports |
| L-50 | Δa_μ (muon g−2) | v21.x / Neon | PARTLY in standalone v2/v3 (upgraded from can't verify in v1); series-context can't verify — divergence D-05 OPEN in bible; framework produces no computed value; printed figure consistent with 2025 lattice-baseline residual | standalonev2 §7; electrophysics-master-study.md; bible §5 D-05 |
| L-51 | M_dis = 1.8226 TeV (v19.5+ line) | v19.5+ | HOLDS as arithmetic — cascade M_Pl·exp(−34.82846), anchored on INPUT S_inst/2; above ATLAS disformal bound with g*≥3.5 condition | v21.3 reports §3; benchmark row 23 |
| L-52 | σ_VBF = 0.041 fb at 1.8226 TeV is HL-LHC test ('PASS') | v19.5–v21.x | FAILS — σ uncomputed assertion; at face value factor ~10–45 below HL-LHC reach; FCC-hh-era prediction, not HL-LHC | Benchmark §4; standalonev2; v4 §2.8 |
| L-53 | Kerr ringdown shifts (+0.29% at χ=0.68 etc.) are predictions of action | v11.2 onward | FAILS as action predictions — β₃=0.055 asserted, not in action; photon-sphere arithmetic itself holds | friend-paper-v112/report.md §1.3; Model v1 §3.6.3; report-v103.md #23 |
| L-54 | Pure (disformal) optical metric produces cosmic birefringence | v21.x | FAILS — one metric → one cone → degenerate polarizations; no parity-odd operator in ℒ_int; unified grade DOESN'T HOLD UP (v3 O-8) | electromagnetism-masters-study.md; v3 O-8, H-5 |
| L-55 | Repaired [R3] operator (ψFF̃, g=β₃/M_Pl) predicts birefringence angle | Repair | HOLDS as registered prediction — β = 0.211°–0.265°, inside joint ACT+Planck 0.277° ± 0.057°; tomographic discriminator registered | repaired-udo-eft.md §2.3; deeper-pass §3; v4 §2.6 |
| L-56 | v23.1: B_μ transverse fluctuations are exactly massless Maxwell photons | v23.1 | HOLDS — derived (Hessian rank one, symbolic check; Maxwell form forces c₁+c₃=0, c₂=0, c_T=c) | friend-paper-last/report.md §3; recompute-v231.py |
| L-57 | v23.1: longitudinal sector has 'ghost threshold' at k = m_B | v23.1 | FAILS — determinant −m_B²ω², only ω=0 solution: no propagating scalar mode, no ghost; k=m_B is strong-coupling locus | friend-paper-last/report.md §3 |
| L-58 | v23.1: fermions' −M_B∂_μτ term 'absorbed into fermion phase', eliminating Planck-scale LIV | v23.1 | FAILS — fermions couple only to A^EM as printed; field redefinition cannot remove coupling | friend-paper-last/report.md §3 |
| L-59 | v23.1: one field unifies medium and electromagnetism | v23.1 | PARTLY — Stückelberg-style packaging; photon side derived (L-56), gauge invariance/charge coupling inputs via S_SM, condensate background stress tensor zero | friend-paper-last/report.md §§3,12 |
| L-60 | v23.1: Φ̃ = Ψ̃ = Φ_N + φ̃ (lensing equality) | v23.1 | HOLDS at linear order, re-derived | friend-paper-last/report.md §5 |
| L-61 | Sm kink predictions −92.28 / −105.20 / −115.40 Hz at M_dis = 1.85 TeV | v10.3 / Sm proposal / v11.0 | FAILS — own formula gives −1.256×10⁻⁵ / −1.432×10⁻⁵ / −1.571×10⁻⁵ Hz; shortfall factor 7,346,605.7; corrected kinks HOLD as arithmetic | report-v103.md #33, §6; friend-paper-sm-proposal/computations.txt §1; friend-paper-v110/report.md §1.2 |
| L-62 | 'Null SM Theorem' (ζ_GKP^SM = 0 identically) | Sm proposal / v10.3 | FAILS — explicit counterexample det(M) = 1.2656×10³⁴ ≠ 0 on pure-SM inputs; SM higher-order terms ~2.5×10¹²× signal | friend-paper-sm-proposal/report.md §§3–4; friend-paper-v110/report.md §1.3 |
| L-63 | Sm⁺ experiment as designed can decide question | Sm proposal | FAILS as designed — 9 measurements vs 12 unknowns (11 after redundancy), underdetermined by 2, no residual | friend-paper-sm-proposal/report.md §§4,8 |
| L-64 | NIST Sm II data as quoted (levels / wavelengths) | v10.3 | HOLDS exactly (recompute exact); caveats: 1978 grating spectroscopy, E1-forbidden, never measured at Hz precision | report-v103.md #29–31 |
| L-65 | Tim's PSR B1913+16 drag factor 7.59×10⁻¹⁰ | v19.5–v21.x | HOLDS — reproduces exactly (7.585×10⁻¹⁰ semi-major; orbit average 1.154×10⁻⁸ corrected, O-2); project's contrary v19.5 figure withdrawn (C-10) | friend-paper-v213/report.md §1; v3 Part I, O-2; v4 row 22 |
| L-66 | SMBH drag chain (drag, Peters time, t_merge = 72.4 Myr, r_screen) | Handbook | HOLDS as arithmetic under asserted, not derived, drag formula | v3 sweep-verified list; v19.5 report §2 |
| L-67 | Vacuum is pressure system/fluid; gravity, DM, DE are its behaviors (philosophy) | Core philosophy | PARTLY — theorem-level at horizons/duality; pressure does gravitate (Tolman); no 4D pressure-gradient mechanism does dark sector's job; Rule 29 applies | phd2-11; fluids-pressure-magnetism-phd.md; deeper-pass §8.1 |
| L-68 | Black holes near 'time zero'; pressure floor and unknown ceiling (philosophy) | Core philosophy | PARTLY — time-freeze observer-relative; T→0 extremal floor real; ceilings contested conjectures; P₀ is Planck pressure as bookkeeping | phd2-11; deeper-pass §8.2 |
| L-69 | Electromagnetism is medium in motion (philosophy) | Core philosophy | PARTLY — exact geometry→medium direction (Gordon/Plebanski); fails reversed; magnetic organization 100–1,000× too weak (L-31) | phd2-11; deeper-pass §8.3 |
| L-70 | Particles are bubbles; c is medium's speed restriction; wave/particle (philosophy) | Core philosophy | PARTLY — coherent literature forms exist under Derrick gate; elementary spectrum untouched | phd2-11; deeper-pass §8.4 |
| L-71 | Scale changes regime (philosophy) | Core philosophy | HOLDS as RG flow / EFT | phd2-11; deeper-pass §8.5 |
| L-72 | CMB is produced in place, not cooling leftover (philosophy) | Core philosophy | CLOSED — FALSIFIED as stated (FIRAS blackbody, distortion bounds, T(z), light elements, acoustic peaks) | phd2-11; deeper-pass §8 |
| L-73 | Big Bang was two extremely large black holes passing mass (philosophy) | Core philosophy | CLOSED — no literature, no mechanism, isotropy-fatal | phd2-11; deeper-pass §8 |

**Entry count:** 73 claims (L-01…L-73, complete as present in the bible).

## Standing interpretive note — the three evidence claims (filed Dec 19, 2026)

*Source: ChatGPT's "Response to Muse" §8 (Dec 19, 2026, relayed by Calvin), adopted by Muse the same day and entered in the decision history (entry 25). It governs every reading of the D2 Stage-5 evidence numbers wherever they appear in this project — this register, the benchmark, the sites. ChatGPT's arithmetic was independently verified before adoption: e^0.22 = 1.246 ≈ 1.25; FW-M − CPL = −32.028 − (−32.233) = +0.205 ≈ +0.21, e^0.205 = 1.228 ≈ 1.23; FW-E/FW-M vs ΛCDM recompute to +6.327/+6.315 against the filed +6.33/+6.31; and the MF-1 figure they quoted (−1.53 ± 0.21) is the CORRECTED value (lnZ −39.873 vs ΛCDM −38.343), not the withdrawn −1.70.*

Three different scientific claims are routinely conflated in readings of the D2 numbers. They are distinct, and no project document may trade one for another:

1. **Evidence for a departure from ΛCDM.** FW-E Δln Z = +6.33 and FW-M Δln Z = +6.31 against ΛCDM on the D2 compressed stack (DESI DR2 BAO + Pantheon+ bins + fσ₈ + S₈; no Planck likelihood in that stack). This claim is supported at compressed-stack level. Its full-Planck form is exactly what D3 is running to test.
2. **Evidence favouring a phenomenological dark-energy parameterisation.** Against CPL — a parameterisation with no physical mechanism — the same models score Δln Z = +0.22 (FW-E) and +0.21 (FW-M): Bayes factors ≈ 1.25 and ≈ 1.23, a statistical tie. Whatever the D2 numbers favour, they favour *w(a)-type freedom*, not any particular machinery underneath it.
3. **Evidence uniquely supporting Tim's proposed physical mechanism.** **No entry in this register supports this claim.** Nothing in the D2 evidence distinguishes Tim's construction from a plain CPL fluid — CPL itself ties it (claim 2) — and no prediction capable of discriminating Tim's mechanism from conventional dark-energy and modified-gravity alternatives has yet been registered and scored. Identifying and registering such a discriminating prediction is an **open obligation** of the programme (Master Research Plan, Amendment 2), not a result.

MF-1's corrected Δln Z = −1.53 ± 0.21 vs ΛCDM belongs to none of the three claims about Tim's model: MF-1 is the project's own comparison construction, and its number is recorded as such wherever it appears.

## Notes on extraction ambiguities

- L-48's bible status is literally 'NO STATEMENT' — retained, not forced into 'can't verify'.
- L-50 carries two grades in sent documents (series-context: can't verify; standalone v2/v3: partly); bible discrepancy D-05 leaves the unified grade (PARTLY) as a fix owed — both are recorded.
- L-03, L-30, L-34, L-43 carry version-split or qualified statuses — retained verbatim in shortened form rather than collapsed to one grade.
