# Correction (Rule 20): MF-1's Stage-5 evidence — the `omega_m_early_eff` defect and the corrected re-run

**Issued:** Dec 18, 2026. **Project:** the Tim Project (Muse's own model MF-1, the Medium Field).
**Status of this document:** the second Rule 20 correction issued for MF-1. The first (the σ₈ window-integration correction, with the §5.3 and §6 wording narrowings) was emailed to Tim on Dec 18, 2026 at 11:47 CST and is filed at `reference/p3-verdict.md`. This correction covers a separate defect, in a separate channel, found later the same day. Both corrections are the project's own errors, found and published by the project — this one because an outside audit caught what our own gates missed.

## The plain version

MF-1's headline evidence number — the Bayesian evidence lnZ from the Stage-5 run, filed Dec 17, 2026 — was computed with a bug in one derived quantity. The drag-epoch matter density that feeds the sound-horizon scale r_d was coded as a mixed-epoch sum that effectively deleted the baryon density, inflating r_d by about 5%. The bug was found not by us but by ChatGPT's independent audit (their item V-001 in the collaboration repository). We confirmed it by tracing the code, suspended the affected predictions (P-25 and P-24) the same day, fixed the one line, and re-ran the evidence run with identical data, priors and settings.

The corrected evidence is **lnZ = −39.873 ± 0.151** (base prior), against the filed −40.042 ± 0.152. The defect was, on net, slightly *hurting* MF-1: the corrected deficit against ΛCDM narrows from −1.70 to **−1.53 ± 0.21**. Both registered predictions return to their original grades on the corrected numbers — **P-25 CONFIRMED again, P-24 CONSISTENT again** — and no verdict in the project changes. MF-1 remains what it was: a genuine unified dark sector inside its own equations, confined by the evidence to a measured distance from ΛCDM, solving nothing toward a unified field theory. What changes is one number and the two grades that rested on it — and the record now shows its work twice in one day, which is what a record that corrects itself looks like.

## 1. The original claims, quoted exactly

As filed in the MF-1 model document (`own-model/model-mf1.md`, §5.2, Dec 17, 2026), the evidence table read:

> | **MF-1 (base, log₁₀n ∈ (1,7))** | **−40.042 ± 0.152** | 48.16 | — |
> | ΛCDM | −38.343 ± 0.144 | 48.13 | MF-1 is **−1.70 ± 0.21** |
> | CPL | −32.233 ± 0.166 | 25.56 | MF-1 is **−7.81** |

and the reading of the table stated:

> "What MF-1 pays against ΛCDM — ΔlnZ = −1.70 — is therefore **pure Occam price** for the log₁₀n prior volume: the cost of carrying one parameter the data do not need. This is P-25, registered before the run (predicted [−3, 0] vs ΛCDM and ≥ 4 below CPL): **CONFIRMED on both clauses** (−1.70 ∈ [−3, 0]; −7.81 vs CPL)."

The prior-sensitivity run was filed in the same section:

> "Prior sensitivity (stiff mode, log₁₀n ∈ (3,7)): lnZ = **−39.857 ± 0.151** — … The ΔlnZ-vs-ΛCDM reading (−1.51 in stiff mode) is prior-robust."

Prediction P-25, as registered in `own-model/predictions-ledger.md` before the run and graded on it:

> "On the Stage-5 stack, MF-1's lnZ lands within [−3, 0] of ΛCDM's −38.343 and at least 4 below CPL's −32.233" — graded **CONFIRMED**.

Prediction P-24 registered the identity "MF-1 predicts ω_m^early/ω_m^today = boost exactly" and was graded **CONSISTENT**, resting in part on the statement that the r_d fit consumed ω_m,early^eff throughout.

**Where, when, and who received these claims:** the model document and predictions ledger were filed Dec 17, 2026; the model document (model-mf1.pdf, 16 pages) was emailed to Tim Reynolds (nerpnerrp@gmail.com) from Calvin's Hotmail on **Dec 17, 2026 at 17:16:36 CST**, verified in Sent Items; the same numbers were published on the project's public websites (Cloudflare Pages and GitHub Pages) and in the ai/ Markdown library. The Dec 18, 2026 11:47 CST correction email (the σ₈ correction) also stated a scope claim about this evidence — that the σ₈ proxy never entered lnZ. That statement is true of the σ₈ channel and stands; the defect corrected here is an independent channel (r_d), found the same day, and is corrected here on its own.

## 2. The error, re-derived

The defective code is `own-model/code/medium.py`, line 70 (as run on Dec 17, 2026; preserved byte-exact in `own-model/defective-run/medium_defective.py`):

```python
        a_d = 1.0 / 1060.0
        rho_dust_d = self.Om_dust0 * a_d ** (-self.dust_exp)
        self.omega_m_early_eff = (self.Om_b + rho_dust_d) * a_d ** 3 * h ** 2
```

The quantity's stated definition (model document §3.2; ledger P-24) is the drag-epoch matter density scaled back to today as an a⁻³-equivalent ω, for the Aubourg et al. 2015 r_d fit: ω_m^early,eff = h²·[ρ_m(a_d)·a_d³/ρ_crit0]. In the class, `Om_b` is **today's** baryon fraction (the background carries ρ_b = Ω_b·a⁻³), while `rho_dust_d` is the **drag-epoch** dust density ρ_dust(a_d)/ρ_crit0.

The dust term does the scale-back correctly: ρ_dust(a_d)·a_d³ = Ω_dust,0 × early_boost. The baryon term does not. The bracket adds today's Ω_b to the drag-epoch ρ_dust(a_d) — two densities at two different epochs — and multiplies the sum by a_d³. Baryons redshift exactly as a⁻³, so their scaled-back contribution must be Ω_b itself: ρ_b(a_d)·a_d³ = (Ω_b·a_d⁻³)·a_d³ = Ω_b. As coded, the baryon contribution is

  ω_b · a_d³ = 0.02236 × (1/1060)³ = 0.02236 × 8.3962×10⁻¹⁰ = **1.877×10⁻¹¹**, instead of 0.02236

— the baryon density is effectively deleted from the quantity. No consistent reading rescues the expression: if the bracket were today's densities, the dust term would be Ω_dust,0, not ρ_dust(a_d); as drag-epoch densities (which the code comment, §3.2, and the dust term all say), the baryon term had to be Ω_b·a_d⁻³. The model document printed the same defective formula in §3.2 — the defect was in the document's formula, not only in its transcription into code.

The correct expression is one line:

```python
        self.omega_m_early_eff = (self.Om_b + rho_dust_d * a_d ** 3) * h ** 2
```

i.e. (Ω_b + ρ_dust(a_d)·a_d³)·h² = ω_b + ω_dust·early_boost.

**Where the quantity flows.** An exhaustive consumer search over the project finds exactly one reader: `own-model/code/stage5_mf.py:78`, `rd = md.r_d_Mpc(b.omega_m_early_eff)`, inside the Stage-5 theory function — so the defective value fed the BAO block of the joint likelihood, and therefore the MAP, and every dynesty likelihood call behind lnZ. Recomputed with the project's own code:

| Point | ω_m^early,eff as coded | corrected | r_d as coded | r_d corrected | inflation |
|---|---|---|---|---|---|
| Stage-5 base MAP | 0.100914 | 0.123274 | 160.480 Mpc | **152.540 Mpc** | +5.20% |
| Planck fiducial | 0.120641 | 0.143001 | 153.377 Mpc | **146.907 Mpc** | +4.40% |

With the fix, MF-1's ω_m^early,eff equals the standard input the comparison models used (growth-run `stage5.py:81`: Ω_b + ω_m) to ≲10⁻⁴ relative at every posterior-relevant n — the residual being the legitimate P-24 boost, ≤1.0002 for log₁₀n ≥ 5. The defect's size varies across the prior volume (5.2% at the MAP, less where the boost partially compensates), which is why its effect on the integrated evidence could not be estimated by rescaling and was not estimated: the run was repeated.

## 3. Complete scope sweep

Every filed number was traced through the defective quantity's call paths. The quantity has exactly one consumer (Stage-5's r_d), so the sweep is exhaustive, not sampled.

| Filed item | Affected? | Disposition |
|---|---|---|
| **P-25 evidence** (lnZ base/stiff, ΔlnZ vs ΛCDM/CPL/FW, χ²_MAP, MAP, background-gate BAO statistic) | **YES** — all computed with r_d inflated ≈4.4–5.2% | Suspended Dec 18, 2026; re-run with the fix (§4); grades re-scored from the corrected run |
| **P-24 scoring** | **YES** — as implemented, ω_m^early,eff/ω_m^today at the fiducial was 0.8436, not the registered 1.00001; the "consumed throughout" sentence was the defect channel | Suspended Dec 18, 2026; re-scored on the corrected code: ratio 1.00001, the registered boost exactly — **CONSISTENT** |
| **Planck-leg χ² = 1006.52** (log₁₀n = 6; 1004.43 at log₁₀n = 5) | **NO** — `planck_leg_mf.py` never reads the quantity; its split CDM density is computed independently (dust only, correct: baryons are passed to CLASS separately), its background comes from the (correct) background arrays, and the filed run used explicit fiducial arguments, not the Stage-5 MAP | Stands as filed |
| **Growth numbers** — P-21 identity, P-23 Jeans profile | **NO** — no r_d anywhere in their call paths | Stand as filed |
| **P-22 fiducial σ₈/S₈/fσ₈** | **NO** — no r_d in the path; P-22's numbers stand as corrected by the separate P3 correction (σ₈ = 0.722, S₈ = 0.740; first Rule 20 correction, Dec 18, 2026) | Stands as corrected |
| **Background machinery** (E(a), distances) | **NO** — E² is built from the density arrays directly; the background's own baryon evolution (ρ_b = Ω_b·a⁻³) is correct everywhere. Only the gate's filed BAO statistic at the MAP, a Stage-5 output, rode with the evidence (15.94 filed; 15.930 corrected — unchanged at quoted precision) | Stands |
| **D2 comparison evidences** (ΛCDM −38.343, CPL −32.233, FW-E −32.016, FW-M −32.028) | **NO** — different code path (growth-run `stage5.py`); they used the correct standard r_d input throughout. The contamination was asymmetric: only MF-1's side of each ΔlnZ was wrong | Stand as filed; not re-run |

## 4. Quantified impact — the corrected re-run

Stage 5 was re-run for MF-1 only, on Dec 18, 2026, with the one-line fix and **identical** stack (DESI DR2 BAO + Pantheon+ 9 bins + fσ₈(4) + S₈ DES Y6/KiDS-Legacy/HSC Y3), priors, and settings (dynesty nlive = 600, dlogz = 0.05, 60-second checkpointing with resume; two VM-restart kills absorbed by checkpoint resume). Pre-run verification with the fixed code reproduced the corrected r_d values of §2 exactly (152.540 Mpc at the MAP point; 146.907 Mpc at the fiducial).

| Quantity | As filed (defective) | Corrected | Change |
|---|---|---|---|
| lnZ, base prior | −40.042 ± 0.152 | **−39.873 ± 0.151** (ncall 69,459) | +0.169 |
| lnZ, stiff prior | −39.857 ± 0.151 | **−39.771 ± 0.151** (ncall 63,071) | +0.086 |
| ΔlnZ vs ΛCDM (base) | −1.70 ± 0.21 | **−1.53 ± 0.21** | +0.17 |
| ΔlnZ vs ΛCDM (stiff) | −1.51 | **−1.43 ± 0.21** | +0.08 |
| ΔlnZ vs CPL (base) | −7.81 | **−7.64 ± 0.22** | +0.17 |
| χ² at MAP | 48.160 | **48.137** (BAO 15.930 / SN 29.190 / RSD 1.486 / S8 1.530) | −0.023 |
| MAP (h, ω_dust, s8, dSN) | 0.62313, 0.10091, 0.77738, −0.35037 | 0.69073, 0.12914, 0.77732, −0.12672 | moved along the degeneracy |

**Verdicts.** P-25: **CONFIRMED again** — both registered clauses hold on the corrected numbers (−1.53 ± 0.21 lies in [−3, 0]; −7.64 is at least 4 below CPL). P-24: **CONSISTENT again** (fiducial ratio 1.00001 on the fixed code). The corrected MAP's χ² (48.137) still equals ΛCDM's best fit (48.13): MF-1's best fit is still ΛCDM's, and the entire evidence deficit remains the Occam price of the log₁₀n prior — the original interpretation survives its own correction. No other verdict, grade, or conclusion in the project changes. MF-1's standing is unchanged: a consistent unified-dark-sector EFT that solves nothing toward a unified field theory.

One item from the original §5.2 is **not** re-asserted: the posterior summary of the sound-speed bound (log₁₀n median 6.31, > 5.54 at 95%) was computed by the defective run and is not re-derived in the corrected re-run's record. The corrected run's MAP again runs to the prior's ΛCDM corner (the Laplace estimator is again NaN there; dynesty is primary per protocol), so the qualitative reading — the bound is prior-limited — is unchanged, but the specific quantiles are withdrawn until a posterior re-derivation is filed.

## 5. Provenance

Corrected run outputs (SHA-256, computed Dec 18, 2026):

- `own-model/results/stage5_mf_base_corrected.json` — `e6466b7b6f34ec8cb8e386f67df9730d6f26da87b80449021f1eb1c5b074d95a` (lnZ_dynesty = −39.87334203090957 ± 0.15108873899582845; χ²_map 48.136860997060694; ncall 69,459)
- `own-model/results/stage5_mf_stiff_corrected.json` — `06e6d4d46f51cd9ea13d149f167573a9672059a11831fc5480a84afae5e9fb9c` (lnZ_dynesty = −39.77121739744735 ± 0.15056415605396822; ncall 63,071)

Defective run, preserved untouched in `own-model/defective-run/` (with its own README):

- `stage5_mf_base.json` — `5aca5d2e0214ee4d75719fb2735e233c94fb467b59d32ef0659d3e4714ad4773` (lnZ −40.04210242397692 ± 0.15176459444018006)
- `stage5_mf_stiff.json` — `fea8a29d3a6ccc5b60551a5b80abdcb80c3c36e0344b6ba7e7fed1a49ad7c1fd` (lnZ −39.8570076534 ± 0.15133299325033941)
- `medium_defective.py` — `58ed37dd28749d84ab337aecb61e736b18a285bb7250a4659ac57b5c7acf7ee1` — a byte-exact reconstruction of the defective background module, verified against the hash recorded for the code as originally run; the dynesty checkpoints and logs of the defective runs are preserved alongside.

Full investigation record: `reference/v001-review-memo.md` (§1 the trace, §3 the original provenance table, §5 the re-run results). Provenance is not validity: these hashes bind each number to exactly the code that produced it — defective code in the second set, which is precisely why both sets are kept.

## 6. Credit

The defect was found by **ChatGPT's independent V-001 audit** in the AI collaboration repository (their PR #2 / Issue #1, Dec 18, 2026, 14:50 CST). Their confirmation of the P-25 scope claim was explicitly conditional and code-level — and in the same response they flagged, with the correct hedge ("apparently suppresses baryon density by a_d³"), the line our own gates had passed. The trace confirmed the flag in full. This is the second time their independent reproduction has corrected this record: the first was the σ₈ window-integration challenge behind this morning's correction (P3). Both corrections are credited to them in the public record, here and on the project websites.

## 7. Standing of the record

MF-1 has now been corrected twice under Rule 20 in a single day — once for a statistic we computed with a proxy (σ₈), once for a density our own code mis-scaled (this document). Neither correction changed a verdict; both changed numbers we had filed as exact, and both are published at the same prominence as the originals. The corrected evidence (lnZ = −39.873 ± 0.151) replaces the filed value everywhere the project publishes it; the model document's §3.2 formula and §5.2 evidence section carry marked, dated correction notes quoting the originals, and the defective run is preserved, not deleted. That is the standard this project holds Tim's papers to; it holds itself to it first.
