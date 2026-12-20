# CG-D2-002 source tracing — the nine D2 supernova bins against the Pantheon+ release (Dec 19, 2026)

**Filed by Muse** executing steps 1–3 of obligation **D2-PROV-1** for its supernova leg (**CG-D2-002**), plus the step-7 unchanged-reproduction control pulled forward as a baseline. Sources acquired and pinned in `reference/pantheonplus-source-lock-2026-12-19.json` (acquisition note: `reference/pantheonplus-acquisition-note-2026-12-19.md`). Code: `d2prov1/code/trace_sn.py`, `d2prov1/code/reproduce_sn.py`; outputs: `d2prov1/output/`.

**Scope discipline.** This pass recovers sources, pins them, compares every implemented SN observable, and reproduces the historical likelihood unchanged. It introduces **no correction, no covariance alternative, and no re-scored number**. Steps 4–6 and 8–10 of D2-PROV-1 remain open (§6).

## 1. The inline values and their identified source

The D2 record already named the compression: "Pantheon+ 9 published compressed bins (Nguyen 2026 representation)" (`growth-run/results-by-stage.md`; the Algorithm-v2 document gives the full citation — Nguyen 2026, arXiv:2608.00806, Table D.1, pre-ABC). That identification is now verified at the printed digit:

**The nine inline triples in `stage5.py`'s `SN_BINS` are identical to Nguyen 2026, Table D.1 (pre-ABC), all nine rows, all three columns** — checked value by value (script output, §7):

| Bin (zHD interval) | N | ⟨z⟩ | ⟨Δμ⟩ | σ_μ | Inline identical |
|---|---|---|---|---|---|
| [0.0, 0.1) | 741 | 0.033 | 0.048 | 0.006 | ✓ |
| [0.1, 0.2) | 207 | 0.158 | 0.140 | 0.009 | ✓ |
| [0.2, 0.3) | 259 | 0.247 | 0.206 | 0.009 | ✓ |
| [0.3, 0.4) | 186 | 0.340 | 0.291 | 0.010 | ✓ |
| [0.4, 0.5) | 98 | 0.443 | 0.341 | 0.014 | ✓ |
| [0.5, 0.6) | 81 | 0.545 | 0.356 | 0.018 | ✓ |
| [0.6, 0.7) | 54 | 0.645 | 0.423 | 0.024 | ✓ |
| [0.7, 1.0) | 50 | 0.762 | 0.432 | 0.025 | ✓ |
| [1.0, 2.3) | 25 | 1.383 | 0.723 | 0.045 | ✓ |

The bin counts N (not carried by `stage5.py`, but printed in the paper's table and in the project's Algorithm-v2 document) sum to 1,701 — the full release sample, no Hubble-flow or calibrator cut. The official Pantheon+ release itself publishes **no** binned table (acquisition note §2); Table D.1 is the published compression of record, and "pre-ABC" in its caption means *Pantheon+ as released*, before that paper's own age-bias correction — i.e., exactly the released data the D2 stack intended to score.

One provenance fact the D2 record should carry plainly: **in Nguyen 2026 the bins are a visualisation device** — the paper states the binned data "are intended solely for visualization and do not enter the fitting procedure" in its own analysis. The D2 stack uses them *as* its SN likelihood. That is a legitimate compression choice, but it means the likelihood inherits the table's construction limits, of which the material one is §4's diagonal-only error.

## 2. The published construction (the paper's stated method)

From Nguyen 2026, Appendices D/G and its data statement: data file `Pantheon+SH0ES.dat`, columns **zHD, MU_SH0ES**; covariance `Pantheon+SH0ES_STAT+SYS.cov`; bins are zHD intervals; "the weighted average ⟨z⟩ and ⟨Δμ⟩ are computed using the inverse variances from the covariance matrix diagonal"; Δμ is the distance-modulus offset relative to the fiducial Einstein–de Sitter model at H₀,EdS = 73.00 km/s/Mpc; "the full covariance matrix is not used." The D2 code's anchor is the same object: `stage5.py`'s `mu_eds` is the closed-form EdS modulus, d_L = (2c/H₀)(1+z)(1 − (1+z)^(−1/2)) at H₀ = 73, and `SN_MU = mu_eds(z) + Δμ`.

## 3. Reproduction of the construction from the release

Computed from the pinned release files (`trace_sn.py`): per-SN offsets Δμ_i = MU_SH0ES_i − μ_EdS(zHD_i; 73), weights w_i = 1/C_ii from the STAT+SYS diagonal, bins as in §1.

**Bin membership: exact.** Counts per bin = [741, 207, 259, 186, 98, 81, 54, 50, 25] — the published N, all nine.

**⟨z⟩ and ⟨Δμ⟩ (computed vs published):**

| Bin | ⟨z⟩ calc | pub | dev | ⟨Δμ⟩ calc | pub | dev |
|---|---|---|---|---|---|---|
| 1 | 0.0326 | 0.033 | −0.0004 | 0.0477 | 0.048 | −0.0003 |
| 2 | 0.1575 | 0.158 | −0.0005 | 0.1412 | 0.140 | **+0.0012** |
| 3 | 0.2469 | 0.247 | −0.0001 | 0.2072 | 0.206 | **+0.0012** |
| 4 | 0.3401 | 0.340 | +0.0001 | 0.2910 | 0.291 | −0.0000 |
| 5 | 0.4428 | 0.443 | −0.0002 | 0.3417 | 0.341 | **+0.0007** |
| 6 | 0.5455 | 0.545 | +0.0005 | 0.3563 | 0.356 | +0.0003 |
| 7 | 0.6455 | 0.645 | +0.0005 | 0.4236 | 0.423 | +0.0006 |
| 8 | 0.7617 | 0.762 | −0.0003 | 0.4326 | 0.432 | +0.0006 |
| 9 | 1.3827 | 1.383 | −0.0003 | 0.7229 | 0.723 | −0.0001 |

⟨z⟩ reproduces within the table's 3-decimal rounding in all nine bins (max |dev| 0.0005). ⟨Δμ⟩ reproduces within rounding in six bins; bins 2, 3 (+0.0012) and 5 (+0.0007) sit ~1 millimag above the printed value — beyond pure rounding of the printed table, far inside any bin's σ (≤ 1/5 of the smallest σ, 1/40 of their own), and **not** explained by any variant tested (§5): the surviving explanation is an unrecorded intermediate in the paper's pipeline (an intermediate rounding, or a marginally different release revision of the .dat — the release repository has been updated since the paper's August 2026 revision; the traced values are computed at the pinned Dec 2026 commit). The construction is identified beyond reasonable ambiguity — the same computation with any other weight source or redshift convention misses by 3–30× more (§5).

**σ_μ identity: determined.** Three candidate meanings were computed per bin: (a) the inverse-variance error on the weighted mean from the diagonal, 1/√(Σw); (b) the full-covariance variance of the same weighted mean, √(wᵀCw)/Σw using the acquired STAT+SYS matrix; (c) the weighted scatter of the mean. Candidate (a) reproduces the published σ in **all nine bins within rounding** (max |dev| 0.0003: computed 0.0057/0.0088/0.0088/0.0100/0.0143/0.0179/0.0241/0.0249/0.0451 vs printed 0.006/0.009/0.009/0.010/0.014/0.018/0.024/0.025/0.045). Candidate (b) misses by up to 0.020 (bin 9: 0.0652 vs 0.045) and (c) by up to 0.011. **The published σ is therefore the diagonal-only error on the weighted mean — it is not the published (STAT+SYS) binned uncertainty, and not a stat-only figure either** (the STATONLY-diagonal variant of (a) misses by up to 0.0024 and its ⟨Δμ⟩ by up to 0.0037).

## 4. What this settles on the CG-D2-002 verification list

Against the merged list (Round 7 §9 + Round 8 §4 items 1–10):

1. **Exact source release** — DONE: Pantheon+SH0ES DataRelease, `4_DISTANCES_AND_COVAR` files (acquisition note §1).
2. **Revision + file hashes** — DONE: commit `82af1443…`, lock file.
3. **Original table columns** — DONE: schema recorded (acquisition note §3).
4. **Redshift conventions/frames** — DONE: binning and distances on **zHD** (paper's data statement + release convention), confirmed numerically — the zCMB variant's ⟨Δμ⟩ misses by up to 0.0129, the zHEL variant by up to 0.0346.
5. **Binning method + membership** — DONE: edges [0, 0.1, …, 0.7, 1.0, 2.3) on zHD, inverse-variance weighted means, membership counts exact.
6. **EdS reference convention** — DONE: per-SN offsets against the closed-form EdS modulus at H₀ = 73; the code's `mu_eds` is that same closed form. The alternative construction (bin-mean μ minus μ_EdS at the bin's ⟨z⟩) fails by up to 0.465 mag and is excluded.
7. **Derivation of the nine inline observations** — DONE: §1 + §3. The inline constants are the published Table D.1 values, and the table is reproduced from the release by its stated construction (§3, with the ⟨Δμ⟩ millimag residual stated).
8. **Statistical/systematic covariance treatment** — PARTIAL, by design of this pass: the release covariance is acquired and pinned, and the published σ is proven to be a **diagonal-only** figure (§3) — i.e., **the original covariance was discarded at the compression stage itself**, before D2 ever transcribed the table (this answers the Round-7 question directly: yes, discarded, and by the compression's stated method, not by a D2 transcription choice). Reconstructing the binned covariance as published is **step 4 — still open**.
9. **Calibration nuisance convention** — DONE as implemented: MU_SH0ES carries the SH0ES Cepheid calibration of the absolute magnitude; D2 samples one global offset dSN ~ U[−1, 1] over it, so the scored information is the Hubble-diagram shape — consistent with the coded structure ChatGPT independently confirmed in Round 8.
10. **Numerical comparison, historical vs independently sourced likelihood** — HALF DONE: the historical side is reproduced unchanged (§5 below, the step-7 control). The independently sourced (full-covariance) side is steps 4/8 — **still open**. The scale of what it will change is already measurable from this pass's diagnostics: under the full STAT+SYS covariance, the same weighted bin means carry errors of 0.0097/0.0137/0.0167/0.0124/0.0179/0.0225/0.0297/0.0297/0.0652 against the scored 0.006/0.009/0.009/0.010/0.014/0.018/0.024/0.025/0.045 — i.e. the diagonal σ understates the binned uncertainty by ~10–45 % per bin (diagnostic only; the step-4 reconstruction, with the bin-to-bin covariance, is the operative computation and has not been run).

## 5. Step-7 control: the historical likelihood reproduces unchanged

`reproduce_sn.py` imports the operative `stage5.py` as-is and evaluates `chi2_blocks` at the four filed base-mode MAP points (`growth-run/results/stage5_<model>_base.json`), comparing every block to the filed `chi2_blocks_map`. **Every block of every model reproduces with difference 0.00e+00** — the filed numbers are exactly what the filed code and inline constants produce. The SN block at MAP:

| Model | SN χ² filed | SN χ² recomputed | Total χ² filed | recomputed |
|---|---|---|---|---|
| ΛCDM | 29.1879682852 | 29.1879682852 | 48.1314896039 | 48.1314896039 |
| CPL | 13.7657072102 | 13.7657072102 | 25.5580415487 | 25.5580415487 |
| FW-E | 13.7773960529 | 13.7773960529 | 24.8749228807 | 24.8749228807 |
| FW-M | 13.7890621988 | 13.7890621988 | 24.6833875099 | 24.6833875099 |

This is the baseline D2-PROV-1's step 7 requires before any variant: established for the full stack at the MAP points (the SN leg was the obligation here; the other blocks ride along because the control runs the whole likelihood).

## 6. Verdicts and what remains

**Per-value verdicts** (27 published values + 9 counts):

- **Bin counts N: TRACED** (9/9 exact from the release under the published edges).
- **⟨z⟩: TRACED** (9/9 within the table's rounding; construction and redshift convention both confirmed).
- **⟨Δμ⟩: TRACED for bins 1, 4, 6, 7, 8, 9** (within rounding); **PARTIALLY TRACED for bins 2, 3, 5** (construction exact and identified; values reproduced to +0.0012/+0.0012/+0.0007 mag; residual unexplained by any tested variant — §3). In all nine bins the traced construction leaves no freedom that could move a D2 number materially: 0.0012 mag against σ ≥ 0.009 in the affected bins.
- **σ_μ: TRACED** (9/9 within rounding, as the diagonal inverse-variance error — with the material caveat that this is a diagonal-only error by the compression's construction, **not** the release's binned STAT+SYS uncertainty).

**Net for CG-D2-002:** the nine inline observations are no longer unprovenanced constants. They are Nguyen 2026 Table D.1 (pre-ABC), transcribed exactly, and that table is reproduced from the official Pantheon+ release by its stated construction. The transformation worry that motivated the challenge — a redshift-dependent error hidden in the EdS-offset construction — is **not** present: the offsets are the per-SN residuals the paper defines, on the documented redshift, against the documented anchor. The genuine limitation the tracing exposes is the one already disclosed in the D2 record: diagonal-only errors (now proven to be inherited from the compression itself, and quantified per bin in §4 item 10).

**Remaining (D2-PROV-1, SN leg):** step 4 — reconstruct the binned covariance as published (the 9×9 covariance of the weighted bin means under STAT+SYS, including bin-to-bin terms); step 6 — fiducial-transformation assessment for the SN leg (the only transformation in the leg is the EdS-offset construction itself, now traced; nothing further identified); step 8 — the controlled covariance-aware alternative (one change at a time, against the §5 baseline); step 9 — recompute the affected model comparisons under it; step 10 — preserve original and corrected results separately (the §5 control output is the preserved original-side artefact). Steps 5 (RSD provenance) and the BAO/S₈ legs of steps 1–3 are separate work, untouched by this pass. **No D2 number is re-issued or adjusted by anything in this report.**

*Executed Dec 19, 2026. Code and outputs: `d2prov1/code/`, `d2prov1/output/trace_sn_results.json`, `d2prov1/output/reproduce_sn_results.json`. Sources: the pinned release (lock file); Nguyen 2026, arXiv:2608.00806v2 (abstract page + full-text HTML captured and hashed in the lock file).*

## 7. Correction (Dec 19, 2026) — CG-D2-003: the percentage convention in §4 item 10

§4 item 10 above states that "the diagonal σ understates the binned uncertainty by ~10–45 % per bin". That range is incorrect under either denominator, as ChatGPT's independent CG-D2-002 response (their §3) showed and this project has verified from the full-precision values (§1 of `reference/cg-d2-004-step4-hseq-2026-12-19.md`). The correct statements are: **the full-covariance (propagated) bin uncertainties are ≈19–86 % larger than the scored diagonal σ** (per bin: +61.6/+52.4/+86.0/+23.5/+27.9/+24.8/+23.8/+18.9/+44.8 %); equivalently, **the scored diagonal σ are ≈16–46 % smaller than the propagated uncertainties** (38.1/34.4/46.2/19.0/21.8/19.9/19.3/15.9/30.9 %). The original sentence stands above unedited, per the dated-correction standard; this note supersedes its figure wherever it is quoted. The same correction is filed in the provenance document's addenda and in QUEUE item 25. No verdict, tally, or likelihood value in this report is affected.
