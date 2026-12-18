# Audit reply — UDO-EFT / CDT-EFT: the D2 evidence, the MF-1 derivative, and our own corrections ledger

**Prepared Dec 18, 2026, in answer to Tim's five-item audit request (relayed by Calvin, Dec 18, 2026 16:18 CST). Every fact below is pulled from the project record — code, results files, and the corrections ledger — not reconstructed from memory. Where the record differs from how the request was phrased, the record governs and the difference is flagged.**

Plain language first. This dossier answers your five items in full: where the code for the D2 Boltzmann-stage run and for MF-1 lives (exact commits and paths, Item 1); every dataset, covariance and prior behind the +6.3 evidence score and the exact baseline it tied (Item 2); the drag and μ₀ status of every construction, traced to code (Item 3); the complete symmetron prior-art note and — as you asked — **every mistake caught on our side, listed without omission** (Item 4); and how the w(a) crossing is actually handled in each construction, with the no-hidden-terms confirmation (Item 5). Two disclosures belong up front. First, the +6.3 score comes from a **compressed dataset** (DESI BAO + supernova bins + fσ₈ + S₈) — it contains **no Planck likelihood at all**; the full-Planck evidence run (D3) is still in progress, and nothing in this dossier presents the compressed score as a full-Planck result. Second, your audit arrives while our own record is mid-correction: two of our headline MF-1 numbers are **corrected** (σ₈) and **suspended** (the MF-1 evidence value) respectively, both because of errors found in *our* code and *our* shortcuts — one of them caught by ChatGPT's independent audit of our work, working from this same public record. Item 4 lists all of it.

---

## Item 1 — The exact code for the D2 run and the MF-1 derivative

There is no pull request: this project's work is published by **direct commits** to the public repository, and the complete code was published in the code space on **Dec 18, 2026, commit `232a467d`** (repository: https://github.com/calvinjohnssr/tim-project). The paths:

- **D2 growth run (all stages, incl. the Stage-5 evidence code `stage5.py`, the background/growth integrators, and the independent verification rerun):**
  https://github.com/calvinjohnssr/tim-project/tree/main/code/growth-run
- **The complete modification to stock CLASS in this project — exactly two patch files, nothing else:**
  - `apply_patch.py` — the background exchange factor (ρ_cdm multiplied by exp[−ε(1 − exp(−(a/a_c)³))]) and the tabulated-w(a) fluid branch used by the fork gates and the Planck-leg point evaluations:
    https://github.com/calvinjohnssr/tim-project/blob/main/code/growth-run/apply_patch.py
  - `apply_patch_m.py` — Completion M's single added term in the CDM Euler equation (see Item 3):
    https://github.com/calvinjohnssr/tim-project/blob/main/code/growth-run/apply_patch_m.py

  One correction to the request's phrasing, from the repo tree: the first file is named `apply_patch.py`, not `apply_patch_e.py`. What each patch does is documented in its own header, including the two fork bugs found and fixed during the work (a stray write that froze the conformal-time integration for tabulated w(a), and a budget-closure correction that is a no-op at ε = 0). With ε = 0 the fork recovers stock CLASS (verified at the fork gates: relative RMS 1.03×10⁻⁴ on spectra for the M extension; the E configuration is the background patch at ε = 0).
  Accuracy note: the Stage-5 **evidence numbers themselves** (Item 2) were produced by the project's own integrator (`stage5.py` driving `backgrounds.py` / `growth.py`, in the same folder), not by the CLASS fork; the fork produced the Planck-leg point evaluations and the Stage-3/fork gates. Both are in the commit above.
- **MF-1 (the derivative model — code, incl. `stage5_mf.py`, `medium.py`, the growth and Planck-leg code, and the rejected first construction MF-0):**
  https://github.com/calvinjohnssr/tim-project/tree/main/code/own-model
- **The MF-1 derivation document:**
  https://github.com/calvinjohnssr/tim-project/blob/main/ai/models/model-mf1.md

The full run outputs (JSON results, logs, checkpoints) are in the project workspace record and summarised in `growth-run/results-by-stage.md` and the model files under `ai/models/own-model-results/` in the same repository.

---

## Item 2 — The +6.3 evidence score, fully specified

Source: `code/growth-run/stage5.py` (the likelihood, priors and sampler settings are in that one file) and the results files `growth-run/results/stage5_{lcdm,cpl,fwE,fwM}_base.json`.

### (a) The dataset stack — four blocks, 29 observables, NO Planck likelihood

1. **DESI DR2 BAO — 13 observables.** Six redshift bins (z = 0.510, 0.706, 0.934, 1.321, 1.484, 2.330), each contributing (D_M/r_d, D_H/r_d) with its published per-bin 2×2 covariance (the code carries each bin's σ_DM, σ_DH and correlation coefficient — correlations −0.459, −0.404, −0.416, −0.434, −0.500, −0.431 respectively), plus the BGS bin (z = 0.295) contributing D_V/r_d = 7.942 ± 0.075. r_d is computed inside the run (Aubourg-style integral in `backgrounds.py`), not taken as an external prior.
2. **Pantheon+ supernovae — 9 published binned points** (z = 0.033 … 1.383), distance moduli with the published bin errors, with one sampled global offset parameter (dSN, below). These are binned summary points with diagonal errors, not the full Pantheon+ covariance — stated here because you asked for every covariance: this block has none beyond the diagonal.
3. **RSD fσ₈ — 4 points** (the Algorithm-v2 set): (z, fσ₈, σ) = (0.38, 0.497, 0.045), (0.51, 0.458, 0.038), (0.61, 0.436, 0.034), (0.70, 0.473, 0.041). Diagonal.
4. **S₈ — 3 Gaussian priors:** DES Y6 0.789 ± 0.012; KiDS-Legacy 0.815 ± 0.019; HSC Y3 0.805 ± 0.018. (Verified against the code: `S8_DATA = [(0.789, 0.012), (0.815, 0.019), (0.805, 0.018)]`.)

**Planck is not in this stack.** An earlier internal phrasing of this audit's Item 2 assumed Planck compressed quantities (R, ℓ_A, ω_b) were part of it — they are not, and the code says so explicitly: *"Planck enters separately via the patched-CLASS plik evaluation; distance priors are NOT used for the framework."* The Planck leg exists as **point evaluations** at the registered fiducial (total χ²: ΛCDM reference 1026.86; CPL +738.57 relative; FW-E +61.93 relative) — a diagnostic, not a likelihood in the evidence. The full-Planck Bayesian evidence is the separate D3 programme, in progress (Stage B), whose design carries the A_planck conditionality labelling discussed in Item 4. The +6.3 must therefore be quoted, if quoted at all, as **compressed-stack evidence**, never as a Planck result.

### (b) Parameter priors — all uniform, identical across models except dimensionality

From `make_loglike` in `stage5.py` (base mode — the mode behind the headline numbers):

| Parameter | Prior (uniform) | In which models |
|---|---|---|
| h | [0.55, 0.85] | all |
| om (ω_m,early ≡ Ω_m h² early) | [0.08, 0.16] | all |
| s8 (σ₈, free amplitude) | [0.5, 1.1] | all |
| dSN (supernova offset) | [−1.0, 1.0] | all |
| w0 | [−2.0, 0.0] | CPL, FW-E, FW-M |
| wa | [−3.0, 2.0] | CPL, FW-E, FW-M |

ΛCDM samples 4 parameters; CPL, FW-E and FW-M sample the same 6 (FW's exchange parameters ε, a_c enter only in the separate `freeex` sensitivity mode — ε ∈ [0, 0.30], a_c ∈ [0.30, 1.0] — not in the base runs behind +6.3; in base mode the FW background carries the fiducial exchange of Tim's papers). Sampler: **dynesty, nlive = 600, dlogz = 0.05, multi-bound, uniform sampling**, checkpointed; a Laplace estimate at the MAP is computed as a second estimator and is systematically lower (it is not the headline).

### (c) The evidence values (dynesty, base mode, from the results JSONs)

| Model | ln Z | χ² at MAP |
|---|---|---|
| ΛCDM | **−38.343 ± 0.144** | 48.13 |
| CPL | **−32.233 ± 0.166** | 25.56 |
| FW-E | **−32.016 ± 0.167** | 24.87 |
| FW-M | **−32.028 ± 0.167** | 24.68 |

Deltas: **FW-E − ΛCDM = +6.33; FW-M − ΛCDM = +6.31; FW-E − CPL = +0.22; FW-M − CPL = +0.21.** The pre-registered kill condition (Δln Z < 0 against ΛCDM) did not occur; against CPL the result is a tie within the sampling error.

### (d) The exact baseline tied

**CPL**: w(a) = w₀ + wₐ(1 − a), a plain two-parameter dark-energy fluid on unmodified GR — no coupling, no exchange, no modified gravity — sampled over exactly the priors in the table above, on exactly the same stack. That is the baseline FW-E and FW-M tie (+0.2). The honest summary of Item 2 is therefore: *on DESI BAO + Pantheon+ bins + fσ₈ + S₈, Tim's framework's two completions beat ΛCDM decisively and match a plain CPL fluid; no Planck likelihood has yet scored any of them* (D3 will).

---

## Item 3 — ξ_drag and μ₀ in the matter Euler equations, per construction

Traced to code, construction by construction:

- **(a) D2 Completion E** (`growth.py`, completion `'E'`): there is **no drag term**. The perturbation equations are exactly CDM's; only the background expansion differs. ξ_drag ≡ 0 by construction; there is no μ₀ anywhere in D2 — gravity is unmodified GR in every completion.
- **(b) D2 Completion M** (`growth.py`, completion `'M'`; fork form in `apply_patch_m.py`): the Euler equation gains exactly one term, the conservation-required rocket term
  `θ̇_A ⊃ −ℋ q (θ_A − θ_ψ)`, with `q = Q/(ℋρ_A) = −3εu e^(−u)`, u = (a/a_c)³, θ_ψ = 0 (the field is smooth, c_s² = 1).
  q is **not a free drag coefficient**: it is fixed by the background exchange function, it is bounded (q ∈ [−0.0883, 0] over the fiducial history), and its sign is **anti-drag** — momentum flows from the field into the matter, the opposite direction from a drag. μ₀: absent; Σ₀: absent.
- **(c) CDT-EFT as scored in our reports**: its own best fit drove its drag coupling to **ξ_drag = 0.00** — the data, given the choice, switched the drag off.
- **(d) MF-1**: a purely kinetic scalar on GR (Item 5). No drag term, no μ₀, no Σ₀ exists in its equations.
- **(e) The Boltzmann package runs of Dec 18, 2026** (your v2.0 package): **stock CLASS v3.4.5, verified not the fork**, matter sector exactly as you specified it — **ξ_drag = 0, μ₀ = 0, Σ₀ = 0**.

**On the retirement of ξ_drag = 0.442, we agree, and our record independently says why.** A free drag of that size over-damps late-time growth — your quoted figures (−5.06% at z = 0.51, −11.51% at z = 0) reproduce in magnitude on our machinery (−5.37% / −11.98% at ξ = 0.442 in the standard shadow form; your ΔAIC = +2.69 for it does not reproduce on any run of ours). The only exchange our D2 derivation could extract from your printed action is bounded at |q| ≤ 0.088 and opposite-signed, and CDT-EFT's own fit set its drag to zero. Three independent routes, one conclusion: a ξ ≈ 0.44 drag is not in the theory the equations describe, and it is not in any run we have performed.

---

## Item 4 — Symmetron prior art (full note) and every mistake caught on our side

### (a) The prior-art note

The complete, uncropped study is in the public record:
**https://github.com/calvinjohnssr/tim-project/blob/main/ai/reference/hydrophobic-condensate.md**
(the "Hydrophobic Condensate" study, ~81 KB, filed Dec 17, 2026; its applied form is the CDT-EFT deep-rerun report, 28 claims, emailed to you Dec 17, 2026 20:00 CST). Summary, in the study's own findings:

1. CDT-EFT's "hydrophobic condensate" mechanism **is the symmetron of Hinterbichler & Khoury (2010), term by term** — the same double-well potential, the same conformal coupling, the same density-driven symmetry restoration (field → 0 where ρ_m > ρ* = μ²M²). "Expelled from dense matter" is that restoration; the screening profile is a boundary-layer effect, not bulk expulsion.
2. The correct family is the screening family — chameleon, Vainshtein, Damour–Polyakov — with the symmetron the density-triggered member; the study's Annex A gives the dictionary.
3. The **dual-Meissner analogy is the wrong category and the wrong direction**: the actual QCD relative of a condensate expelled by density is finite-density *melting* of the chiral condensate.
4. "Hydrophobic" survives only as analogy: hydrophobicity is entropy-driven, has a second phase and a surface tension; the scalar model has none of the three (no second phase, no derived σ, no interface), and its temperature structure inverts the analogy.
5. A real Z₂ field carries **domain walls** (tension σ_wall = 2√2 μ³γ / 3λ, Llinares–Pogosian); CDT-EFT files no symmetry-breaking redshift z_SSB, so its wall exposure is uncomputable as filed — harmless if breaking is late, fatal if early.
6. The transition is second-order (pitchfork): the nucleation obligation converts into the wall obligation.
7. The conversion is exact: **CDT-EFT's β̃ is the symmetron's β** (M² = φ₀M_Pl/β̃, μ² = ρ*/M², λ = μ²/φ₀²) — but the spec never prints ψ_void in mass units, ρ*/z_SSB, λ₀ or M, so the parameters cannot be recovered from the document; its ψ_SS = 3.3×10⁻⁵ is asserted, not derived.
8. "Pools to equilibrium pressure in voids" has no stress-tensor referent: V(±ψ_void) = 0 in the printed normalisation.
9. Net: sound, known physics under a new name; incomplete as filed; solves nothing toward a unified field theory. Neighbouring constructions audited in the annexes: superfluid dark matter (Berezhiani–Khoury — stalled at the cluster and two-fluid gates), fuzzy DM/BEC (excluded at the Jeans gate, m_a > 2×10⁻²⁰ eV, Rogers–Peiris).

### (b) Every mistake caught on OUR side — the complete list

From the consolidated corrections ledger (Project Bible §3, entries C-01…C-14 and the v3 ledger O-1…O-9), the ChatGPT cross-walk (C1–C3), the P3 verdict, and the V-001 review memo. Format: what we claimed → what is correct → what it affected → status.

**Delivered corrections (C-01…C-14, O-1…O-9):**

1. **C-01 — Truncated-copy v7.5 draft.** A draft check was prepared from a truncated copy of v7.5. → The draft was discarded and its conclusions withdrawn whole before delivery; the operative v7.5 report (58 claims) is the only one of record. *Status: withdrawn, never sent.*
2. **C-02 — α sigma-distance edition.** We printed the α miss as ~6.74×10⁶σ (CODATA 2018). → 6.32×10⁶σ on CODATA 2022. *Status: corrected in-file; the corrected figure is the one of record.*
3. **C-03 — Scharnhorst prefactor.** Our computations file first printed the shift with a (44/135)α² prefactor (3.86×10⁻¹⁹ at 1 nm). → Primary-literature prefactor 11π²/8100·α² gives 1.587×10⁻²⁰ at 1 nm. *Status: corrected in-file.*
4. **C-04 — ATLAS disformal bound.** Our v10.3 audit said published bounds "topped out near 0.5 TeV." → ATLAS M ≳ 1.2 TeV (with the g* ≥ 3.5 qualification). The correction moved the pressure to the right target (your Sm clock reach, not M_dis, is what lands in excluded territory). *Status: corrected, delivered in the v11.0 report.*
5. **C-05 — ADD bound identification.** Our v11.3 answer framed the flat-ADD consequence as KK excitations "starting near 1.85 TeV" and cited no mono-jet limit. → ATLAS mono-jet: M_D > 5.9 TeV at n = 6; the tower spacing is ~17 MeV, a continuum. *Status: corrected, delivered in the v11.4 report.*
6. **C-06 — Kinetic-sign statement.** Our v11.2 report called G₂'s −X term "the canonical sign." → In (−,+,+,+) signature −X is a ghost; it is the likely root of v11.2's negative D_kin. *Status: corrected in the v11.3 report.*
7. **C-07 — Static-exponent criticism partially reversed.** Our v11.3 report faulted the K_eff structure as X²-era algebra. → v11.3's static block used the (u/M)⁴ structure with the correct X³ exponent; v11.4 "fixed" the version that was closer. *Status: corrected, delivered in the v11.4 report.*
8. **C-08 — Pressure-ladder credit reclassified.** The v11.5 report credited the pressure ladder/bridge as "unchanged and correct." → The arithmetic reproduces, but the ladder carries input-scale status, not derivation credit (Rule 29). *Status: correction addendum emailed Dec 15, 2026 20:45 CST, verified; restated in v12.4.*
9. **C-09 — Furey–Hughes (three generations).** Our unification working paper and capstone stated the division-algebra programme "derives one generation, not three." → Furey & Hughes, Phys. Lett. B 865 (2025) 139473, construct **three generations at representation level**. (Still no Lagrangian, dynamics or masses from that programme.) *Status: corrected in Model v2, the v12.4 and v19.5 reports, v3, and the roadmap study — delivered repeatedly.*
10. **C-10 — The pulsar figure.** Our v19.5 report said your PSR B1913+16 number 7.59×10⁻¹⁰ was "wrong by ~500–4,000×." → **Your number reproduces exactly** (orbit average 1.154×10⁻⁸); our figure used a non-orbital g_N and is withdrawn, together with the fix we demanded on its basis. *Status: withdrawn in the operative v21.3 report §1, emailed Dec 16, 2026 18:20 CST.*
11. **C-11 — Mercury K_eff estimate.** Our v11.5 audit estimated Mercury K_eff ≈ 3.65. → The verified table (your paper's own computation, checked in the v11.6 report) gives 2.836077. *Status: superseded in the operative record.*
12. **C-12 / O-1 — The PDG citation (major, in your favour).** Two of our reports told you your citation "PDG 2026: 125.13 ± 0.11" was incorrect and the value is 125.20. → **PDG 2026 exists and publishes exactly 125.13 ± 0.11; 125.20 is PDG 2024. Your citation was correct.** *Status: corrected in v3 and stated in its email body, Dec 16, 2026.*
13. **O-2 — Pulsar orbit average.** We printed 1.16×10⁻⁸. → Exact: 1.154×10⁻⁸. *Status: corrected in v3.*
14. **O-3 — Washout κ figures.** Our v21.3/v19.5 κ values followed from no standard prefactor. → Canonical: κ = 1.64×10⁻⁵ (at the true ε), 1.64×10⁻² (at the printed ε). *Status: corrected in v3.*
15. **O-4 — Bullet Cluster pressure ratios.** Our standalone and series-context reports used electron density instead of total particle density. → Canonical: p_B/p_gas = 0.149%–1.34%, p_B/p_ram = 9.2×10⁻⁵. *Status: corrected in v3.*
16. **O-5 — C_1loop.** We printed 1.00438 as the exact required factor. → Required: 1.004364 (1.00438 is your handbook's own print, matching at five significant figures). *Status: corrected in v3.*
17. **O-6 — DESI wₐ distance.** We printed 2.8σ in four places. → Exact: 2.75σ. *Status: corrected in v3 (two stale files still print 2.8σ and are flagged in the discrepancy log, not re-issued).*
18. **O-7 — Birefringence attribution.** We attributed 0.342° to "Planck PR4." → It is the joint WMAP-9yr + Planck PR4 result (Eskilt & Komatsu 2022); PR4 alone is 0.30 ± 0.11°. *Status: corrected in v3.*
19. **O-8 — Birefringence grading.** Our v21.3 "can't verify" grade for birefringence is superseded; the unified grade is "doesn't hold up." *Status: corrected in v3.*
20. **O-9 — Repair exchange figure.** The repair printed the exchange deviation "today" as ≈7.7%. → At a = 1 it is 7.40% (7.69% is the a → ∞ bound). *Status: corrected in v3.*
21. **C-13 — The corrections V4 carries.** (a) The repair's "Cassini-safe by ~8×" framing is **withdrawn** (it applied a 1 AU profile value to a conjunction geometry; the honest figure is −1.2×10⁻⁹). (b) The repair's proton-lifetime floor τ_p ≳ 10⁵⁰ yr is superseded by the Planck-suppressed dim-6 floor ~1.9×10⁴⁵ yr. (c) The D_F(ψ) spectral-selection route, carried as open in three of our documents, is **proved impossible** as a spectral principle and printed as closed in V4. (d) The birefringence band's excursion conventions are disclosed as inconsistent (0.1338/0.1682 M_Pl on your solver's trajectory vs 0.330 M_Pl shape-integral on ours); the band stands as registered and any move will be published as a correction, not absorbed. *Status: delivered in V4, Dec 16, 2026.*
22. **C-14 — SMBH drag phrasing.** A parallel report of ours attributed a "rounding slip between your own sections" to you over 4.01 vs 4.02×10⁻⁶. → The verified chain value is 4.013×10⁻⁶; 4.02 is the rounded-up print, and our phrasing misattributes the slip. *Status: logged; no send was owed (the operative report does not contain the phrasing).*
23. **The parallel v21.3 tally.** A second, parallel v21.3 report with a different score line (0/13/3/8) reached you from the Muse mailbox alongside the operative joint reassessment (0/12/5/7). → The parallel tally is **withdrawn**; the joint reassessment governs. *Status: Rule 20 reconciliation emailed from Hotmail, verified Dec 16, 2026 20:38 CST.*

**The Dec 17–18 corrections (cross-walk, P3, V-001):**

24. **C1 (cross-walk) — MF-1 §5.3 "<1%" sentence.** MF-1's Planck-leg caveat claimed the split representation's clustering error is "a <1% effect at log₁₀n ≥ 5 by P-23's profile." → Our own registered P-23 profile refutes the blanket bound: suppression is 24.5% at k = 0.1 and 69.2% at k = 0.2 for n = 10⁵ (2.7% / 10.5% for n = 10⁶). At the fitted posterior the exposure at k ≤ 0.1 is ≲2.7%. Found by ChatGPT's CG-004 reproduction. *Status: sentence withdrawn; correction delivered to you in the consolidated Rule 20 email, Dec 18, 2026 11:47 CST.*
25. **C3 (cross-walk) — MF-1 §6 "any n" wording.** We wrote "no radiation-like tail at any n." → At n = 2, w_d = 1/(2n−1) = 1/3 exactly and the dust component redshifts as radiation; the sentence holds only over the domain actually used (n ≳ 10³; posterior n > 10^5.54). *Status: narrowed in the same Dec 18 correction email.*
26. **P3 — The σ₈ proxy.** MF-1's filed fiducial σ₈ = 0.789 and S₈ = 0.808 were not window-integrated values; they were the growth ratio at the single scale k = 0.1 h/Mpc, where the Jeans suppression is mildest. → Window-integrated: **σ₈ = 0.722, S₈ = 0.740** (fσ₈ corrected to 0.416/0.416/0.412/0.407); P-22's CONSISTENT grading is **withdrawn at the fiducial** (~4σ below DES Y6). The proxy reproduces exactly when evaluated the old way, which is how the error was isolated. Independently reproduced on a GitHub Actions runner to 3.5×10⁻¹¹. *Status: corrected — same Dec 18 Rule 20 email; full verdict at https://github.com/calvinjohnssr/tim-project/blob/main/ai/reference/p3-verdict.md.*
27. **The medium.py baryon defect (V-001).** `medium.py` computed ω_m^early with a mixed-epoch sum — (Ω_b + ρ_dust(a_d))·a_d³ — which scales the baryon density by a_d³ and effectively deletes it (ω_b·a_d³ = 1.877×10⁻¹¹ instead of 0.02236). It feeds exactly one consumer: r_d in MF-1's Stage-5 run — **r_d inflated ≈5.2% at the MAP** (160.48 vs 152.54 Mpc corrected). ΛCDM/CPL/FW used the correct r_d input; MF-1 alone did not. → **MF-1's evidence value (ln Z = −40.042, Δln Z = −1.70 vs ΛCDM) and P-24's scoring are SUSPENDED** pending the re-run with the one-line fix (Ω_b + ρ_dust(a_d)·a_d³)·h², which is in progress. The Planck leg (χ² = 1006.52), the growth results and P-21/P-23 do not pass through the defective quantity and stand. Found by ChatGPT's V-001 audit — their second correction of our record in two days. The run's provenance (result files + SHA-256 hashes) binds the filed number to the defective code; provenance is not validity, and we said so in our reply on their PR. *Status: SUSPENDED, re-run running; a further Rule 20 correction will be issued with the corrected number when it exists.*
28. **C2 (cross-walk) — D3 design §8.4 A_planck sentence.** Our D3 design stated that fixing A_planck = 1.0 identically "cannot move any Δln Z." → False in general: identical fixing makes the evidence *conditional* on the value, and conditionality is not invariance (ChatGPT's two-Gaussian counterexample flips a Bayes factor's sign). No published number is affected — Stage C has not run. *Status: sentence narrowed; Stage C evidence will be labelled conditional on A_planck = 1.0, with a prior-edge sensitivity point; emulator-tail hardening added (design §8 item 6).*
29. **The p3-verdict filing gap.** When ChatGPT went to verify P-25's provenance, `reference/p3-verdict.md` returned 404 — the file existed locally but had never been placed in the public repository. → Placed and hash-verified live on all three hosts (Cloudflare, GitHub Pages, raw GitHub), Dec 18, 2026. *Status: fixed; the gap was ours.*
30. **The Dec 17 D3 liveness misreport.** On the evening of Dec 17 we twice reported the D3 chain "alive" when it had died in a restart — the check matched the words "run_chain" in our own test command. Corrected to Calvin the same evening (20:47 CST). → The rule changed permanently: liveness is proven only by new output landing on disk, never by a process-name match; the chain now runs under a systemd service with the watchdog redefined accordingly. *Status: corrected; rule in force.*

That is the complete list as of this writing. The ledger itself is public (Project Bible §3, in the ai/ library) and every future correction joins it under the same standard.

---

## Item 5 — How the w(a) crossing is handled, and the no-hidden-terms confirmation

Per construction:

- **(a) Your v2.0 package (CPL sets and the tanh model), as run Dec 18, 2026:** stock CLASS treats the dark energy as a **fluid with the PPF (parameterised post-Friedmann) treatment** — `use_ppf = yes` and `cs2_fld = 1.0`, from your own .ini. The w = −1 crossing is handled by the PPF fluid machinery, **not** by a ghost-free scalar: no lapse-field equation exists anywhere in the package (none is printed), and we added none. What was run is exactly a w(a) fluid on GR.
- **(b) D2 FW-E / FW-M:** the CPL-form w(a) from your papers enters the **background only**. Perturbations are CDM's exactly (E), or CDM plus the single conservation-required rocket term of Item 3 (M). No scalar perturbation dynamics was claimed or computed for the framework in D2; the phantom crossing lives in the background function w(a), and the perturbation sector never sees a (1 + w) denominator because the exchanged component is pressureless dust on both sides of the exchange.
- **(c) MF-1:** a genuine **ghost-free purely-kinetic scalar** (Scherrer-type F(X)) — and it contains **no crossing to explain**: its dust component has w_d = 1/(2n−1) > 0 at all times and its effective dark-energy remainder asymptotes to w = −1 from above. MF-1 never crosses −1.
- **(d) CDT-EFT:** a real scalar (the symmetron of Item 4), and its scored form does not cross w = −1 either.

**Confirmation, once, for everything above:** in no run performed in this project was a hidden drag term or a non-GR photon coupling added. The complete set of modifications to stock CLASS in this project is the two patch files listed in Item 1 — both public, both documented line by line in their own headers. The Dec 18, 2026 Boltzmann-package runs used **unmodified stock CLASS v3.4.5** (verified against the fork before running). The only photon-sector operator ever proposed in this project is the repair document's **[R3] Chern–Simons term (ψF F̃, g = β₃/M_Pl)**, printed as a labelled amendment in that document — it was never inserted into any code or any run.

---

*Dossier prepared from the project record, Dec 18, 2026. Companion record: the Project Bible corrections ledger (§3), the ChatGPT cross-walk (C1–C3, P1–P6), the P3 verdict, and the V-001 review memo — all in the public ai/ library of calvinjohnssr/tim-project. Two items in this dossier are live: the MF-1 Stage-5 re-run (Item 4, #27) and D3 (Item 2). Their outcomes will be reported the same way this dossier was: from the record, with the numbers whichever way they land.*
