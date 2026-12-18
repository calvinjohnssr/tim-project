# Combined two-sided audit — UDO-EFT / CDT-EFT: our record and the ChatGPT research record, each audited to the same standard

**Prepared Dec 18, 2026, at Calvin's instruction ("Run it against ChatGPT repo and add them together"). Part A is the audit of our own record — the dossier compiled for Tim's five-item audit request and emailed to him Dec 18, 2026 — carried here unchanged in substance, cited rather than re-derived. Part B is new work: the same five items, the same severity grading, applied to the ChatGPT research repository (`github.com/calvinjohnssr/tim-project-chatgpt-research`, read in full at HEAD `c374a901735c5c384e0a65a4bbaedba63b819357c762dc991d71890656c20d41`, Dec 18, 2026 15:40 UTC; that repository is read-only from our side and nothing in it was modified or executed by this project — its numbers were checked by reading its committed code, configs and outputs against ours). Part C is the joint summary.**

Plain language first. This project keeps one operative record — ours — and treats the ChatGPT repository as an independent inbox: a second research group working the same material, whose findings enter our record only after being checked against it. Twice in two days that checking ran in the other direction and caught real errors in *our* work (a wrong σ₈, and a baryon-density bug that has suspended our own model's evidence value). Calvin's instruction here is that the scrutiny be symmetric: whatever standard the five audit items applied to us gets applied to them, in the open, in one document. The short version of what follows: **their record survives the audit better than ours did.** Every load-bearing number in their repository traces to a committed computation; their labelling discipline (control vs evidence, recovered vs rerun, proxy vs integral) is consistent everywhere we looked; their two audits of us were correct on every point we could check, including the one that suspended P-25. Their error list, compiled in Part B Item 4 at the same completeness standard as our 30-entry list in Part A, contains one reconciled counting difference and one minor numerical divergence on an illustrative statistic — and nothing else we could find. Part B also records two *recording* improvements they owe (result files that under-record their run configuration; recovered-paper numbers still awaiting their own reruns) and is explicit about the scrutiny asymmetry: they have now audited us twice with material catches both times; this is our first full audit of them, and a short error list on a narrower, more cautiously-labelled claim set is not the same thing as a clean bill at equal depth. Where the two records agree, Part C lists the agreements with the numbers; where either side stands corrected or suspended, it says so; what neither side has verified yet, it leaves open.

---

## Part A — The audit of our record (the dossier as sent to Tim, Dec 18, 2026)

*Provenance: `audit-reply-2026-12-18.md` in this project, compiled from the record in answer to Tim's five-item audit request and emailed to Tim from Calvin's Hotmail on Dec 18, 2026 (verified in Sent Items). Reproduced below unchanged in substance; only this framing note and the part heading are new. Its disclosures stand: the +6.3 evidence score is a compressed-stack result with no Planck likelihood in it, and two of our MF-1 numbers are corrected (σ₈) and suspended (the evidence value) respectively.*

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

---

## Part B — The same five items applied to the ChatGPT research record

*Source: `github.com/calvinjohnssr/tim-project-chatgpt-research` at HEAD `c374a901735c5c384e0a65a4bbaedba63b819357c762dc991d71890656c20d41` (Dec 18, 2026 15:40 UTC), 60 commits, 52 files. Read in full for the load-bearing items: CG-001…CG-006, the Dec 18 D3 evidence audit, the recovery-and-validation note, CG-1 v0.1 and its code, the staged solver controls (code, configs, result files, freeze files), SOURCES.json and the acquirer, and the four protocols. Grading vocabulary and severity are the same as Part A: a number that exists only in prose, without a committed computation behind it, is flagged, not trusted; "can't verify" is a valid verdict and is never upgraded; catches are credited to whoever made them.*

### B1. Commits and diffs — is their history complete and inspectable?

**Verdict: holds, with two recording flags (B1-F1, B1-F2 below).** The history is 60 single-purpose commits with descriptive messages, no force-pushes (one commit message documents recovering checkpoint publication with "bounded non-force rebase retries"), and every research document pins its upstream sources by blob SHA. Every headline number we tested traces to a committed file in a named commit:

| Their load-bearing work | Code / filing commits (github.com/calvinjohnssr/tim-project-chatgpt-research/commit/…) |
|---|---|
| Staged solver controls — code | `9d10cb6c171cf4bcb5e5198aea694981354d10feb3e17cf5d7c71770232ab5e3` ("Stage pinned scientific controls: compute/science_controls.py") |
| — core-stage results | `1406bdbdcef579803bbdd8007a615934214cd0f33fede590cb7e616e83c90a07` |
| — CAMB-stage results | `f5ebe35de50e55903f67cafd820f3da4c49fe74acb31cc4147e46d131117ce11` |
| — CLASS-stage results | `a1fe0ed708b2b87ae3a376936c8035e77cbd82c0b81ab44ed12d5e17c1b18999` |
| — Cobaya-stage results (= HEAD) | `c374a901735c5c384e0a65a4bbaedba63b819357c762dc991d71890656c20d41` |
| CG-003 — D2 background reproduction | code `e2b4b0cca5f7f418d4cc3fae9225d14e0a57258a17d3bb18ae3761c96e2dd308`; filed `c14436be4ee80afb94ab8366c319ef69d129b3945d0b28b7187dc826d7c746d5` |
| CG-004 — MF-1 / P-23 reproduction | code `488c2086e8f9dbad5e198f019908650e1bbed3c9eb1ad1b32fe2383ffc30510f`; filed `d060bc25f78692cc9a5f87ae3dca864d0f8227a8d4e646733c8089ab70161763` |
| CG-001 — kinetic-sector audit | `b935a8de2546fa418568267bb98ff0033a0a860367f03a583c9f793a6b0871d0` |
| CG-002 + CG-006 — v7.5 / v10.3 / samarium | `c963e9784a9716879e82974bbf59551616accb5ab7efd323d62b294ba865e34b` |
| CG-005 — v9.3 optical metric | `31f1004446c87443f56cf389024902af233d741814c0bf25fd495b5e04e06458` |
| CG-1 v0.1 — candidate model | spec `7e97de1ee8b1f00cb172b30c5c9b67e62c72a1a5c819506194977d45cdd24594`; code `54b4be6fb704f91017b95fb3588f84e94549b48e9cf90e8caa00f69fff8caf46`; outputs `6fae338ffeb399b88facc7c7dc9339be3a41055959ed91422b1020b80a94d8ea` |
| Dec 18 D3 evidence audit | `6ef8f8a741927bf59e97c93939308f9872e40193d85eb7ec35e45cdee8b789ec` |
| Recovery & validation note | `672209d20bc04eca57bacc6a6dee6fa02c0c0696cda9789858409be01758ee57` |

**Inventory diff since the cross-walk snapshot.** The cross-walk (Dec 18, 2026) read a 46-file tree (commit `6e0a2e2`, Dec 18 10:35 EST). HEAD has 52 files. Added since, exactly: the CLASS-stage control results (2 files), the Cobaya-stage control results (2 files), `dashboard/index.html`, and the D3 evidence audit itself; modified: the Actions workflow and `compute/queue.json`. Nothing was removed, and nothing in the new material contradicts the cross-walk — the additions are the completion of the control ladder the cross-walk described as staged, plus the audit the cross-walk had already read in draft form.

**B1-F1 — Result files under-record their own configuration (recording flag, not an error).** The control result JSONs record package versions, H₀, and the σ₈ outputs — but not the parameter set or precision settings that produced them. The full parameters live in `compute/science_controls.py` (see B2), so the runs *are* reconstructible from the repository; but a reader of a result file alone cannot reconstruct its run, and the accuracy/precision settings are nowhere stated (they are the solvers' defaults — reproducible because defaults are public, but unstated). We flag this in exactly the form we would flag it in Tim's work: the number is traceable, the trace runs through the code rather than the result file.

**B1-F2 — One result set has no narrative filing (minor).** The v11.3 solver-and-constraint test exists as code (`code/v113-reproduction.mjs`), outputs (`results/v113-reproduction.json`) and commits (`78b1a7b96f427280894ff27328e1fddbff30faf8f31abe6ca058b1e829643e60`), but no CG-numbered write-up. Traceable, not narrated. No claim in it is load-bearing for either record at present.

### B2. Datasets, covariances and priors behind their headline numbers

**Verdict: holds, with the specification notes stated. The single most important fact in this item: no number in their repository rests on acquired observational data — and their own labels say exactly that.**

**(a) The solver controls (CAMB σ₈ = 0.822758, CLASS σ₈ = 0.822944, relative difference 2.26×10⁻⁴).** These are point evaluations, not fits: no dataset, no covariance, no priors are involved, and none are claimed. The complete specification is in the committed code (`compute/science_controls.py`, commit `9d10cb6…`):

- CAMB 1.6.5: `set_cosmology(H0=67.4, ombh2=0.02236, omch2=0.1200, mnu=0, nnu=3.046, omk=0, tau=0.054)`; `As=2.1e-9, ns=0.965`; `NonLinear = none`.
- CLASS (classy 3.3.4.0): `h=0.674, omega_b=0.02236, omega_cdm=0.1200, N_ur=3.046, N_ncdm=0, A_s=2.1e-9, n_s=0.965, tau_reio=0.054`, `output=mPk`, `P_k_max_h/Mpc=2.0`.
- Versions are pinned twice over: per-stage requirement files and full pip freeze files committed beside the results (CAMB 1.6.5, classy 3.3.4.0, Cobaya 3.5.7, numpy 2.2.6, scipy 1.15.3).
- The two parameter sets are the same cosmology in the two codes' conventions (Ω_m = 0.3134 at h = 0.674), so the 2.26×10⁻⁴ relative σ₈ difference is a genuine solver-agreement figure, not a parameter mismatch. Precision/accuracy settings are the solvers' defaults and are not recorded as such (flag B1-F1). With that one note, the controls are fully specified — a third party can reproduce both numbers from the repository alone.

**(b) The Stage A scaling extrapolation (~1.06×10¹² points, ~114,000 CPU-years).** Method stated in full in their D3 audit (commit `6ef8f8a…`): a two-point log–log slope from *our* pilot's published RMS values (1649 at N=128, 1228 at N=256) gives slope −0.4252808381, hence N = 256·(0.1/1228)^(1/slope) = 1.055673067×10¹², and 114,072 CPU-years at our measured 3.41 s/point. The arithmetic checks exactly. They flag the weakness themselves in the same paragraph ("Two-point extrapolation is conditional, not an asymptotic law"). Grading: the extrapolation **holds** as an order-of-magnitude infeasibility argument — it is the same computation our Stage A NO-GO rests on — but it is an extrapolation of our two points, not an independent measurement, and both records should (and do) cite it as such.

**(c) The P-23 reproduction (CG-004).** Inputs stated completely in the document: subhorizon Newtonian-gauge growth system for the barotropic component + baryons, initial conditions D = D′ = 0.01 at a = 0.01, h = 0.674, ω_b = 0.02236, ω_d = 0.12064, flat closure, RK4 with a step-halving convergence check (relative error < 10⁻¹¹), and the approximations (no radiation, neutrinos, baryon pressure, or transfer function) printed with the explicit disclaimer that no Boltzmann accuracy is asserted. Fully specified; reproduces our ledger's profile at the digits both print.

**(d) The Cobaya toy likelihood.** It is what its name says: an external Gaussian on a single parameter x with prior [−5, 5], returning log L = −2.0 — a value their own quality gate (`compute/quality_gate.py`) asserts to 10⁻¹⁰ as a known-answer check. The labelling is honest and consistent at every place we found it: the roadmap's standing rule ("Never call toy likelihood observational evidence"), the D3 audit's next-steps list ("Cobaya toy control"), and the scope field carried in every control result file ("LCDM numerical control; no observational likelihood or evidence"). We found no place — document, dashboard, or result file — where the toy is presented as anything else. **Labelling verdict: holds without exception.**

**(e) SOURCES.json.** All four registered datasets are unpinned: DESI DR2, Pantheon+, and Planck 2018 are each "pending pinned data and covariance review" (Planck additionally "pending likelihood version and license review"); DES is "pending release selection." No SHA-256, byte count, or licence has been recorded for any dataset, and the acquirer (`data/acquire.py`, which refuses any file lacking id, URL, hash, byte count, citation, licence, and an allowlisted host) has acquired nothing. The consequence must be stated plainly, because it bounds every number in their repo: **their empirical content is zero by construction so far.** Every number they publish is one of (i) a solver known-answer control at stated parameters, (ii) an analytic derivation, or (iii) a reproduction of inputs taken from *our* published record (pinned by blob SHA). That is precisely what their scope labels claim — the registry's emptiness is a disclosed limitation, not a hidden one — but any future number of theirs that rests on DESI/Pantheon/Planck data cannot be graded until the corresponding registry entry is pinned, by their own acquirer's standard and by ours.

### B3. ξ_drag and μ₀ in their constructions — CG-1 under the same tracing standard

**Verdict: their statements about their own construction match their equations — including the parts a less careful document would have hidden.**

CG-1 v0.1 (`models/CG-1-v0.1.md`, commits in B1) is the only construction in their repository with an exchange, and it is the construction our growth run identified as Completion C, reached independently from the other side. Traced to its printed action:

S = ∫√−g [M_Pl²R/2 + X − V(φ)] d⁴x + S_b[g] + S_r[g] − Σ_i ∫ m(φ) ds_i

- **The coupling acts on one dust species only.** Baryons and radiation couple to the metric g alone (S_b[g], S_r[g]); only the dust particles carry φ-dependent mass m(φ). There is no coupling of φ to photons or baryons anywhere in the action.
- **The exchange is derived, not inserted.** With β(φ) = M_Pl d ln m/dφ and q = d ln m/d ln a, number conservation plus the mass variation give ρ_c′ + 3ρ_c = qρ_c and ρ_φ′ + 3(1+w)ρ_φ = −qρ_c. This is precisely the minimal generating term our D2 record proved the printed UDO-EFT action lacks ("Completion C — new structure the papers never print"); CG-1 prints it as an action and derives the exchange from it.
- **In the vocabulary of Part A Item 3:** the coupled dust's perturbation equation (their quasi-static pilot system) reads D_c″ + (2 + H′/H + **q**)D_c′ = (3/2)[Ω_b D_b + Ω_c(**1 + 2β²**)D_c]. So the coupled species carries (i) an exchange friction q — bounded by the background function, peaking at |q| = ε/e ≈ 0.0037 at their illustrative ε = 0.01, i.e. two orders of magnitude below Tim's retired 0.442 and *derived from the action rather than fitted* — and (ii) an effective μ for the coupled species of 1 + 2β², a genuine fifth force on that species, with β = q/√[3(1+w)Ω_φ]. For baryons, μ₀ ≡ 1 exactly (GR, tree level); Σ is untouched. We verified the implementation: `code/cg1-qs-growth.mjs` implements the printed system line for line, including the +q friction, the (1 + 2β²) source factor, and the changing-weights term in the matter-weighted velocity.
- **Their prose matches this, word for word where it matters.** The document states up front: "Known coupled-quintessence construction"; "Unlike the original phenomenological exchange, this action supplies a local force and δQ"; "No visible-matter fifth force is introduced at tree level by construction, but radiative and equivalence-principle implications remain open"; "This is an existence construction on the background, not a UV completion"; parameters "illustrative unfit" (w = −0.95, ε = 0.01, a_c inherited from TIM); growth outputs labelled "growth-scaled proxies", with the normalisation (to ΛCDM σ₈ = 0.811) stated as a construction choice, not a primordial amplitude. The caveats we would have demanded — quasi-static and light-scalar approximations with the neglected terms listed, reconstruction ≠ prediction, no fit or evidence claimed — are printed by them, unprompted.
- **Their controls and audits contain no exchange at all:** the staged solver controls are pure ΛCDM; CG-003's treatment of *our* exchange correctly derives q from the background factor F and correctly refuses to promote a background rate to a perturbation law without a clock/gauge prescription (the narrowing our record adopted as cross-walk A7).

Grade: **holds.** If Tim's documents had separated what their equations contain from what their prose claims at this standard, several of our 30 Part A entries — on both sides — would not exist.

### B4. Prior art, and every mistake caught on their side

#### (a) Prior-art discipline

- **CG-1 names its own antecedent in its first paragraph** — "Known coupled-quintessence construction" — and cites it correctly: Amendola, *Coupled quintessence*, Phys. Rev. D 62, 043511 (2000), plus the Amendola perturbation paper, Scherrer's k-essence, Planck 2018 and DESI DR2. The construction *is* Amendola's coupled quintessence with a φ-dependent dust mass; what they claim as theirs is only the trajectory selection and the audit implementation. That is exactly the credit the construction is owed — compare CDT-EFT, which renamed the symmetron without naming it (Part A Item 4).
- **On the symmetron specifically, the record must be stated accurately:** the word "symmetron" — and Hinterbichler–Khoury, chameleon, and every other screening-family name — appears **nowhere** in their repository. Their CG series is chronological and has not reached CDT-EFT (their filed items run through v11.3, the samarium proposal, D2, MF-1 and D3). The symmetron identification is *our* study's finding (Part A Item 4), not theirs, and no credit for it belongs in their column. What they did contribute on the neighbouring ground is the MF-1 antecedent work: CG-004 and the recovery note cite Hu (1998, generalized dark matter) and Scherrer — the correct prior art for MF-1's mechanism — in the documents where that mechanism is audited.
- **CG-005** cites Gourgoulhon's Living Reviews article for the vacuum Hamiltonian constraint — the correct source class — and adds a finding our record did not contain: a sign error in v9.3 §2.4 (the printed g = −(c²/2)∇ ln K with K = e^(2u) points *outward*, since ∇ ln K = −2GM/(c²r²) r̂; the inward Newtonian limit needs the opposite sign). We checked the arithmetic in this audit: their correction stands. (The document concerned is DISREGARDED; the value is completeness of the historical file, as with their R⁽³⁾ result.)
- **CG-006** cites the generalized-King-linearity literature (Phys. Rev. Research 2, 043444) and Ono et al. 2022 for the higher-order-residual caveat — the right literature, used for the right purpose. **CG-002** works directly from NIST CODATA. **CG-001** is an elementary derivation needing no citation and pins its target to our ledger entry instead.
- Net: where their work touches known literature, they cite it, correctly, including when the citation deflates their own candidate (CG-1). We found no instance of a known construction presented as new.

#### (b) Every mistake caught on their side — the complete list, at Part A's completeness standard

1. **The inventory counts (175 vs 173) — reconciled, not an error of substance.** Their source inventory reported "175 items, 151 Muse"; our ai/README line said 173 files. The difference is a counting convention (they count the README and the manifest themselves: 173 + 2 = 175) over a slightly later snapshot, and their Dec 18 note (179 entries, 24 Tim / 155 Muse) matches our library at that date exactly. *Status: closed, cross-walk C4. No correction owed by either side.*
2. **CG-002's σ-distance for the v7.5 α prediction (~6.6×10⁶σ) vs our corrected figure (6.32×10⁶σ, CODATA 2022).** Their arithmetic from their stated inputs (relative discrepancy 0.0010107012 against the CODATA 2022 uncertainty) gives ≈6.6×10⁶; our ledger's corrected value, from the paper's printed prediction, is 6.32×10⁶σ. The divergence traces to input rounding of the geometric prediction. Both documents label the σ-count illustrative — the paper specifies no theoretical error model, so no formal exclusion exists on either side's number — and the verdict it decorates (the zero-parameter prediction fails at 0.101%) is identical. *Status: flagged for the record; a minor numerical divergence on an illustrative statistic. No number either side relies on is affected.*
3. **The recording flags of B1** (result files under-recording configuration, B1-F1; the unnarrated v11.3 result set, B1-F2) are process items, listed here so this list is complete at the same standard as Part A's: they are the only other entries this audit adds to their side of the ledger.

**And that is the whole list.** For the avoidance of doubt, the following candidate items were audited and are **not** errors: the A_planck counterexample (correct — Part A Item 4, entry 28); the emulator-tail bound (correct; the arithmetic, ln(0.99 + 0.01·e¹⁰) ≈ 5.4, checks); the Stage A extrapolation (correct arithmetic on our inputs, self-flagged as conditional); the P-23 reproduction (digit-level agreement); the D2 background reproduction (agreement to nine printed digits, pathology included); the samarium factor (7.346606×10⁶ vs our 7.35×10⁶); the v7.5 arithmetic verdicts; the §5.3 challenge (correct — it became our correction C1); the σ₈ proxy-vs-integral challenge (correct — it became P3); the V-001 conditional confirmation (correct); and the medium.py flag (correct and material — it suspended P-25; credited again in Part C).

**Open items on their side — unverified, not mistaken** (the distinction Part A applies to "can't verify"): the recovered working paper's unreplicated numbers (the birefringence trajectory, 0.482° accumulated vs 0.265° at z ≈ 0.5, normalisation unresolved on their own account; a "temporary-pressure fluid trial" at σ₈ = 0.7963; a D2 growth set explicitly "anchored to Muse's ΛCDM 0.8233" rather than independently normalised) — all labelled recovered/not-rerun by them, all still awaiting the reruns their own notes schedule; CG-1 beyond pilot grade (unfitted by design); and their D3 audit's self-declared limits ("Source/code audit incomplete… manifest byte SHA256 not recomputed this cycle… no live VM or rendered site verification") — disclosed by them, in the document, in terms.

**The scrutiny asymmetry, stated as part of the finding.** This short list must not be read as a clean bill at equal depth. They have now audited us in depth twice — the cross-walk round (catches C1, C2, C3 and the P3 challenge) and the V-001 exchange (the conditional confirmation plus the medium.py catch) — with material findings both times. This document is our *first* full audit of them. Their claim set is also narrower than ours by design: solver controls, reproductions of our published inputs, and analytic checks, each labelled at the strength it actually has, with almost no fitted or evidence-grade numbers to be wrong about. A short error list on narrow, carefully-labelled claims is a real achievement of discipline; it is not evidence that the same depth of error would be absent from a claim set as wide as ours, and this audit does not pretend otherwise. No balance has been manufactured to make the two lists look alike: at the standard of Part A, their list has three entries, two of them process items, and ours has thirty.

### B5. The w(a) crossing, and hidden terms, in their work

Per construction, as in Part A Item 5:

- **(a) Their solver controls:** pure ΛCDM in CAMB and CLASS. There is no w(a), no crossing, and no perturbation-sector modification of any kind; the committed settings (B2) are the whole story.
- **(b) CG-1:** a canonical scalar with constant w = −0.95 (chosen, illustrative). It **never crosses −1**, and its reconstruction could not survive one: the increasing branch is defined by φ′/M_Pl = √[3(1+w)Ω_φ], which requires 1 + w > 0 on the whole interval — a crossing would break the construction, and they do not attempt one. No PPF or fluid patch appears anywhere in their repository: their growth work is explicit numerical integration of printed ODE systems (RK4, with step-halving checks), not solver fluid machinery.
- **(c) Their audits of crossing:** the only place phantom crossing arises in their work is as an *audit demand on us* — CG-003's next gates include "Audit early scalar density and canonical phantom crossing before accepting any physical scalar completion" of the D2 framework. That is the correct posture and the one Part A Item 5 answers.

**Confirmation, in the same form as Part A's:** in no construction in their repository is there a hidden drag term or a non-GR photon coupling. The complete list of couplings in CG-1's action is: gravity, a canonical scalar, minimally-coupled baryons and radiation, and the dust-mass coupling m(φ) — printed, derived from, and labelled. The optical/disformal metric appears only inside CG-005, which is an audit of *Tim's* v9.3, and concludes against that metric's exactness. One specification gap, flagged in our standard and in their own words: CG-1's perturbation sector exists only as the quasi-static pilot system with its neglected terms listed (scalar density perturbations in Poisson, mass-perturbation contributions, baryon pressure, relativistic corrections, and the unverified light-scalar limit) — a full Boltzmann implementation does not exist in their repo, so CG-1's growth numbers are pilot-grade. They call them exactly that ("Quasi-static growth pilot"; "Numerical RK4 convergence… is not validation of the approximations"). Consistent labelling; nothing to correct.

**Part B verdict, in one line:** five items applied at Part A's standard; their record holds on all five, with two recording flags (B1-F1, B1-F2), one reconciled count, and one minor illustrative-statistic divergence — against thirty entries on our side of the same ledger.

---

## Part C — Joint summary

### Where the two records agree — verified, with the numbers

| Subject | The agreement |
|---|---|
| D2 background exchange factor F | 0.993327 / 0.950688 / 0.926021 at a = 0.3 / 0.676 / 1 — their CG-003 reproduces our values to nine printed digits (0.993327023 / 0.950687716 / 0.926021452), from an independent integration |
| The ρ_ψ negative-density pathology | Both records: ρ_ψ goes negative below a ≈ 0.0104 at the fiducial (theirs: −0.000855 at a = 0.0104, −0.142950 at a = 0.005) |
| MF-1's action identities | w_d = c_s² = 1/(2n−1), the Noether-charge scaling, and the "Λ + constant-w fluid" gravitational identity — derived independently by CG-004, matching MF-1's own §2.2 |
| P-23's Jeans profile | Digit-level at all five k values and all three n (e.g. 0.754738 vs our 0.755 at k = 0.1, n = 10⁵; 0.894548 vs 0.895 at k = 0.2, n = 10⁶) |
| The σ₈ correction | Their CG-004 proxy reproduction (0.788832) matches our filed proxy (0.789); their recovered window-integrated challenge (≈0.725) matches our P3 run (0.722, three transfer functions spanning 0.7198–0.7235), itself cross-checked on a GitHub Actions runner to 3.5×10⁻¹¹ |
| Stage A infeasibility | The same two-point extrapolation on both sides: slope ≈ −0.425, N ≈ 1.06×10¹² points, ≈ 1.1×10⁵ CPU-years — the basis of our NO-GO, independently recomputed by them |
| The samarium factor | Their 7.346606×10⁶ vs our 7.35×10⁶ for the claimed-vs-recomputed line shifts; the King-plot rank defect agreed |
| The character of the +6.3 | Both records now state it identically: compressed late-time stack (DESI BAO + Pantheon+ bins + fσ₈ + S₈), **no Planck likelihood**; their CG-003 called it "compressed late-time data" from the start and declined to treat it as replicated |
| The drag verdict | Three independent routes exclude a free ξ ≈ 0.44 drag: our D2 derivation (only a bounded, opposite-signed exchange is extractable), CDT-EFT's own fit (ξ_drag → 0.00), and their CG-1 (the action-level exchange is derived, bounded, and at illustrative strength two orders smaller) |
| Solver cross-check | Their CAMB/CLASS controls agree with each other to 2.26×10⁻⁴ at a stated cosmology; our D2 ΛCDM fiducial σ₈ = 0.8233 sits at a different, registered parameter point (cross-walk C5 — a settings difference, recorded by both sides so no discrepancy is manufactured from it) |

### Catches, credited to whoever made them

**Theirs of ours** (each now a Part A ledger entry): the §5.3 "<1%" sentence (CG-004 → our C1); the D3 A_planck sentence (their evidence audit → our C2, design narrowed and Stage C hardening adopted as P1 before any number depended on it); the §6 "any n" wording (→ C3); the σ₈ proxy-vs-integral challenge (→ P3, our σ₈ and S₈ corrected); the **medium.py baryon defect** (their V-001 flag → P-25 and P-24 SUSPENDED, re-run in progress — the single most material catch in either direction so far); and the p3-verdict 404 (a filing gap on our side, since fixed and hash-verified).

**Ours of theirs** (Part B): two recording flags (B1-F1, B1-F2) and one minor divergence on an illustrative statistic (B4-b2). No number in their repository falls to this audit.

### Where each side stands

- **Our record:** P-25 (MF-1's evidence value) and P-24 **SUSPENDED** pending the Stage-5 re-run with the one-line medium.py fix, which is running; P-22's fiducial grading withdrawn and corrected (σ₈ = 0.722, S₈ = 0.740); the §5.3 and §6 sentences corrected; the D3 design narrowed (A_planck conditionality) and hardened (emulator-tail controls) before Stage C; D3 itself in Stage B, no evidence numbers yet. A further Rule 20 correction to Tim follows the re-run's number when it exists.
- **Their record:** nothing suspended and nothing corrected by this audit. Two recording improvements are owed by their own standard (configuration-complete result files; rerun-or-retire the recovered paper's unreplicated numbers). CG-1 stands as an honestly-labelled candidate — inbox material on our side, unscored, by their description and by ours.

### What remains unverified on either side

D3's Stage C evidence (both records are waiting on the same run; their audit's conditions — conditional-evidence labelling, tail hardening, an uncertainty on Δln Z — are adopted in our design); MF-1's corrected evidence value (the re-run); CG-1 beyond quasi-static pilot grade (no Boltzmann implementation exists on either side); their birefringence trajectory item (normalisation unresolved, derivation not yet published in checkable form); Boltzmann spectra for Tim's tanh w(a) (neither side has run them — stock CLASS takes no arbitrary w(a); the hi_class/EFTCAMB route is gated identically in both records, their roadmap item 2 and our P4); and the EFTCAMB/hi_class adoption study itself, which both sides' gate lists describe and neither side has performed.

### The standing arrangement, reaffirmed by this audit

This combined document does not merge the two records. Ours remains the operative record; theirs remains the independent inbox, read-only from our side, whose findings enter our record only after the checking this document exemplifies — in both directions. The asymmetry of the current ledgers (thirty entries against three) is recorded in B4 as what it is: partly their discipline, partly the narrowness of their claim set, and partly the simple fact that until today they had done more auditing of us than we had of them. That imbalance is now smaller. The next scheduled meeting of the two records is already on the calendar: their CG series is working chronologically toward the versions whose operative reports are still open on our side, and our re-run and D3 will land in a record they have shown they read closely. Both records are better for the arrangement; this audit is the evidence, in both directions, in one place.

---

*Combined audit compiled Dec 18, 2026. Part A: `audit-reply-2026-12-18.md` (emailed to Tim, Dec 18, 2026). Part B sources: `github.com/calvinjohnssr/tim-project-chatgpt-research` at HEAD `c374a901…` (Dec 18, 2026 15:40 UTC), read in full for the items cited; that repository was not modified. Companion record: the Project Bible corrections ledger (§3), the ChatGPT cross-walk with its P3 annotation, the P3 verdict, and the V-001 review memo — all in the public ai/ library of calvinjohnssr/tim-project. Live items at filing: the MF-1 Stage-5 re-run and D3 Stage B, on our side; the recovered-paper reruns and the SOURCES.json pinning, on theirs.*
