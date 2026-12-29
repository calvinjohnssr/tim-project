# Code space — the Tim Project's own code

Every script that produced a number in this project's record, in source form. This mirrors the layout of the independent ChatGPT research repo (a `code/` area beside the documents): organised by the run or audit that owns it, one index, nothing else. Data files, training points, virtual environments and solver binaries are **not** here — this is source only, and every entry names the document its output lives in.

**How to run things, honestly.** The audit scripts (`audits/`, `algorithms/`) need only Python 3 with numpy/scipy and run in seconds to minutes. The run machinery (`d3/`, `growth-run/`, `own-model/`) needs the project's Boltzmann stack — CLASS (via `classy`), Cobaya and dynesty, in the project environment `~/workspace/tim-project/.venv-d2` on the project machine — plus the datasets named in each script's header. The `.devcontainer` at the repository root opens a basic Python 3.11 Codespace for reading and for the audit scripts; it does **not** recreate the full CLASS/Cobaya stack.

## d3/ — D3, the full-Planck evidence run (ACTIVE)

| File | What it is | Produced / status |
|---|---|---|
| `run_chain.sh` | The master chain: scout → focused generation (escalating tranches) → emulator gate → Stage C, per model, fully resumable from per-point checkpoints | Running since Dec 17, 2026; Stage C (ΛCDM base) in progress since Dec 18, 2026 — ΛCDM emulator gate PASSED Dec 18, 2026 14:33 CST (held-out RMS 0.0364); 1/5 models gated; corrected Dec 19, 2026 (this entry previously said Stage B) |
| `scout.py` | Posterior scout per model: MAP + Hessian at the Planck peak, defining the ~5σ training ellipsoid (Alt A) | ΛCDM scout complete (MAP χ² = 1001.73); CPL scout run Dec 17 |
| `gen_focused.py` | Focused training-point generation: draws the ellipsoid pool once, computes CLASS spectra point by point, one file per point (the checkpointing unit). Carries the Dec 17 sharding switch (`D3_SHARD`/`D3_STRIDE`) for parallel workers | ΛCDM tranche 1 in progress (1,908+ of 4,256 points at last filing) |
| `train_emu.py` | Emulator training + the validation gate: PCA + competing regressors, held-out ΔlogL RMS ≤ 0.1 / max ≤ 0.5 or the model gets no evidence number | Written; first gate pending the ΛCDM tranche |
| `stageC.py` | Stage C evidence: dynesty (nlive = 600, checkpointed) over the frozen priors, plik_lite stack on the validated emulator. **Refuses to run without a passed-gate artefact** | Running since Dec 18, 2026 (ΛCDM base, plik_lite stack, evidence conditional on A_planck = 1.0); no stageC result file yet; corrected Dec 19, 2026 (this entry previously said "not yet run") |
| `emu_common.py` | Shared emulator/likelihood plumbing for the D3 code | Support module |
| `theory_routes.py` | The five models' theory routes into CLASS (ΛCDM, CPL, FW-E, FW-M, MF-1) | Support module |
| `fixedcl.py` | Fixed-spectra likelihood evaluation helpers (carries the pilot's unit-conversion fixes: FIRAS μK², ℓ to 2508) | Support module |
| `plik_crosscheck.py` | Full-plik (clipy) MAP spot cross-checks against the plik_lite stack (Alt B) | Written for Stage C |
| `fwm_gates.py` | The FW-M fork gates: ε→0 spectra recovery vs ΛCDM and the fiducial σ₈ recovery vs the D2 integrator | **Both gates PASS** (Dec 17, 2026) |
| `pilot_gen.py`, `pilot_emu.py`, `pilot_diag.py` | The Stage A pilot: wide-box training generation, PCA+MLP emulator, accuracy diagnostics | **Stage A verdict: NO-GO as designed** — the measurements that forced the Alt A redesign |
| `pilot_like_timing.py` | Likelihood per-call timing (plik_lite 0.0017 s vs full plik 0.124 s) | Stage A record |

## growth-run/ — the D2 growth run (COMPLETE, Dec 17, 2026)

| File | What it is | Produced / status |
|---|---|---|
| `backgrounds.py` | Background integrators for ΛCDM / CPL / the framework completions | Background gate passed exactly |
| `check_background.py` | The background-gate check against the registered fiducial | PASS (record in the run's results-by-stage) |
| `growth.py` | The growth integrator: σ₈ / S₈ / fσ₈ from the completions' own perturbation equations | FW-E 0.8074/0.7975 · FW-M 0.8192/0.8092 at the fiducial |
| `fiducial_growth.py` | Fiducial-point growth evaluation driver | As above |
| `stage1_fork_gates.py` | CLASS-fork regression gates for Completion E | PASS |
| `stage3_gates.py` | Stage 3 gate checks (frame/closure diagnostics, incl. the Completion G double-counting diagnostic) | Filed with the run record |
| `stage5.py` | Stage 5 evidence: dynesty evidences on the compressed stack (DESI BAO + Pantheon+ bins + fσ₈ + S₈) | lnZ: ΛCDM −38.343 · CPL −32.233 · FW-E −32.016 · FW-M −32.028 — the D2 verdict |
| `planck_test.py` | Planck-leg point evaluations (plik recipe) per model | FW-E fiducial Δχ² = +61.93 vs the ΛCDM reference 1026.86 |
| `verification_rerun.py` | The independent verification rerun: every fiducial value recomputed from scratch | Reproduced the run digit-for-digit (Dec 16, 2026) |
| `apply_patch.py` | The CLASS fork patch implementing **Completion E** (exchange four-vector parallel to the dust frame) | Applied to the project's CLASS fork; gated |
| `apply_patch_m.py` | The CLASS fork patch implementing **Completion M** (exchange parallel to the field frame; θ_ψ = 0 as scored in D2) | Applied; gated by `d3/fwm_gates.py` |

**The CLASS fork itself is not in this repository.** It is a full source tree of CLASS (MontePython-team code, GPL) with the two patches above applied, kept on the project machine at `~/workspace/tim-project/growth-run/class-fork/`. The patches are the project's entire modification: E adds the dust-frame exchange to the perturbation equations; M adds the field-frame exchange with its rocket term. Everything else in the fork is upstream CLASS.

## own-model/ — MF-1, the Medium Field (COMPLETE, Dec 17, 2026)

| File | What it is | Produced / status |
|---|---|---|
| `medium.py` | MF-1's core: the F(X) kinetic function, background solution ρ(a), the c_s² = w_d identity | The model of `ai/models/model-mf1.md` |
| `medium_quad.py` | MF-0, the rejected quadratic-minimum precursor | Computed and **rejected before adoption** (P-26: survives only where indistinguishable from ΛCDM) |
| `growth_mf.py` | MF-1's growth from its own equations (validated against the D2 machinery) | S₈ = 0.808 at the Planck amplitude, log₁₀n = 6 fiducial |
| `check_growth.py`, `debug_growth.py` | Growth validation and debugging drivers | Support |
| `planck_leg_mf.py` | MF-1's Planck-leg point evaluation (split representation, labelled) | Total χ² = 1006.52 at log₁₀n = 6 vs ΛCDM reference 1026.86 — no Planck penalty |
| `stage5_mf.py` | MF-1's evidence on the identical Stage-5 stack as D2 | lnZ = −40.042 ± 0.152 → ΔlnZ = −1.70 ± 0.21 vs ΛCDM (P-25 confirmed) |

## algorithms/

| File | What it is | Produced / status |
|---|---|---|
| `expansion_algorithm_v2.py` | Algorithm v2: the expansion-history scoring of ΛCDM / CPL / Tim v11.6 / Project Model v2 on the joint stack | Total χ² / AIC: CPL 29.8/35.8 · Model v2 34.7/40.7 · v11.6 35.3/41.3 · ΛCDM 57.0/63.0. (Algorithm v1 was document-only; no script survives separately from v2's lineage.) |

## jobs/ — bounded verification jobs (GitHub Actions)

Small, self-contained checks that run on GitHub Actions — one bounded objective per run, mirroring the independent ChatGPT research repo's pattern. Bulk computation (D3's training generation) does **not** live here; it stays on the project machine's chain. Full documentation: `jobs/README.md`.

| File | What it is | Produced / status |
|---|---|---|
| `run_job.py` | The dispatcher: runs the job named by the newest `*.request` file (or `--job <name>`), captures its log, writes `meta.json` | Working; tested locally and in scratch |
| `p3_sigma8.py` | Cross-walk P3: MF-1's σ₈ — the filed single-scale proxy vs the top-hat window integral of the linear P(k) with MF-1's own k-dependent growth | **Ran locally Dec 18, 2026: the proxy falls** — integrated σ₈ = 0.722, S₈ = 0.740 at log₁₀n = 6 (verdict: `reference/p3-verdict.md`); the Actions cross-check run completed Dec 18, 2026 (run 50358005837, SUCCESS; integrated σ₈ agrees with the local run to 3.5×10⁻¹¹; results in `code/results/p3_sigma8/2026-12-18/`) |
| `<date>-<job>.request` | Trigger files: pushing one to `main` runs the job (the project token can push files but cannot call `workflow_dispatch`) | Convention; first request held with the workflow file |

**Workflow status (corrected Dec 19, 2026):** `.github/workflows/bounded-jobs.yml` **is in the repo and live** — Calvin added the Workflows permission to the project token on Dec 18, 2026, the workflow was placed the same day, and the first Actions run (p3_sigma8, run 50358005837) succeeded Dec 18, 2026, reproducing the local integrated σ₈ to 3.5×10⁻¹¹. (This paragraph previously said "not yet in the repo", describing the state before the Dec 18, 2026 token fix.) The canonical file is also held at `~/workspace/tim-project/github-workflows/` on the project machine. Results land in `code/results/<job>/<date>/` as bot commits — **sync that folder into the local site tree before any `push-site`**, or the next site push drops them from the tree.

## audits/ — the per-paper recomputation scripts

Each is the independent recomputation behind one operative report; the report it feeds is named in its header or in the ai/ index.

| File | Audit it serves |
|---|---|
| `v75-computations.py`, `build-v76.py` | The v7.5 fact-check (58 claims) and the repaired v7.6 build |
| `v93-computations.py` | Working computations from the v9.3 folder — the v9.3 preliminary check itself is **DISREGARDED**; kept for provenance |
| `v103-computations.py` | The v10.3 fact-check (36 claims) |
| `recompute-v213.py` | The v21.3 Handbook / v21.9 reassessment |
| `recompute-v231.py` | The v23.1 Groundwork Specification fact-check (28 claims) |
| `recompute.py`, `recompute2.py` | The revised-V4-spec standalone research (40 claims) and its second pass |
| `recompute-neon.py`, `recompute-v2.py`, `recompute-v3.py` | The Neon series: series-context, standalone v2, and the v3 re-research recomputations |
| `repair-computations.py` | The Repair of UDO-EFT (the R1–R10 ledger computations) |
| `v4-computations.py` | V4's computations (birefringence band, PPN profile, GDM placement) |
| `recompute-cdt.py` | The operative CDT-EFT fact-check (22 claims) |
| `cdt-crosscheck-recompute.py` | The independent cross-check of that report (agreed to the digit; filed as internal material in the ai/ library) |

*Status key: a script's presence here means it is the code of record for its document — including where the document it served is superseded or disregarded, which the index says. Nothing in this folder is a library; scripts were written to be run once, read forever.*

## boltzmann/ — the UDO-EFT v2.0 Boltzmann test (Dec 18, 2026)

The execution of Tim's "Full Model Specification & Boltzmann Test Package, Version 2.0" — the run he asked for when his AI could not do a full Boltzmann test. Stock CLASS v3.4.5 (via `classy`, project venv — **not** the growth-run fork) plus the project integrator for the parts stock CLASS cannot take as input. The document of record is the Boltzmann test report (`ai/reports/friend-paper-boltzmann/report.md`); the run record beside it lists every failure-and-fix.

| File | What it is | Produced / status |
|---|---|---|
| `run_class.py` | The CLASS runs: the identical ΛCDM reference (w = −1 fluid at the same base), Option 1 DESI-like CPL (w₀=−0.838, wₐ=−0.620), Option 1 Lapse-Tangent CPL (w₀=−0.807, wₐ=−0.354) — full spectra (tCl/pCl/lCl/mPk), lensing, ℓ_max 2500 | 100θ_s, r_d inputs, σ₈(z), fσ₈ at the package's redshifts; DESI-like CPL ties ΛCDM, the tangent set fails at its own point |
| `integrator.py` | Background + growth integrator (scipy LSODA): the tanh primary model's X(a) by quadrature, the growth equation for all four models, the DESI DR2 BAO / RSD / S₈ scoring blocks, and the retired-drag shadow check at ξ = 0.442 | Tanh primary Δχ² = +1.70 / ΔAIC = +7.70; ISW sign flip reproduced; drag magnitudes reproduced (−5.37% / −11.98%), his ΔAIC = +2.69 not reproduced |
| `cl_analysis.py` | ΔC_ℓ^TT (ℓ = 2–500 bands) and ΔC_ℓ^φφ of each Option 1 run against the identical ΛCDM reference | The low-ℓ ISW + lensing gate, Option 1 |
| `fix_rd.py` | r_d from the CLASS backgrounds (c_s/H integral in a-space, z_d ≈ 1059) | r_d = 148.73 Mpc vs Aubourg+2015 148.67 Mpc (0.04%) |
| `lcdm_reference.ini`, `udo_eft_cpl_desi.ini`, `udo_eft_cpl_tangent.ini` | The CLASS inputs as run. The package's .ini is NOT runnable as printed (it sets both `Omega_Lambda = 0` and `Omega_fld`); the single dropped line is documented in each file's header | The pre-flight finding of the report (§2) |

## open-questions/ — the UDO-EFT standing / open-questions validation (Dec 18, 2026)

Tim's "Equations" email (body: "Missing proof.") and its attachment "UDO-EFT: Current Model Standing, Open Questions & Test Plan", executed under Rule 33: the standing claims re-validated against the Boltzmann run's record, the refit and .ini claims re-run, and Q1–Q4 answered — Q2 a proved no-go, Q3's tanh spectra + joint chain registered into the D3 programme (solver adoption gated on cross-walk P4). Stock CLASS v3.4.5 (via `classy`, project venv — **not** the growth-run fork) plus the Boltzmann run's integrator machinery. The document of record is the open-questions report (`ai/reports/friend-paper-open-questions/report.md`); the run record beside it lists what ran.

| File | What it is | Produced / status |
|---|---|---|
| `refit_and_gates.py` | The tanh-form least-squares refits (X(a) on a ∈ [0.1, 1], 1801 points) against two targets — the DESI-like CPL's X(a) and the original tanh primary's — with Tim's refit set (0.527, 0.739, 0.800) evaluated on both and run through the background/growth gates (DESI DR2 BAO, RSD, S₈, dg/dlna) | His "1.91%" is RMS 1.89%, max 9.95% at a = 0.1; the family's infimum is the CPL itself; his set: Δχ² = −3.14, ΔAIC = +2.86, S₈ = 0.790 |
| `run_fixed_ini.py` | The .ini closure runs: Tim's stated fix literally (control), the closure-corrected supplied-base CPL + ΛCDM partner, and the Planck-anchored base pair | The stated fix alone leaves Ω_Λ = −0.001492245; Ω_fld set to the remainder closes exactly; two-column 100θ_s: 1.037168/1.037075 (supplied base), 1.042064/1.042098 (Planck base) |
| `q1_excursion.py` | Canonical-reconstruction excursion integrals (non-phantom side only) and the implied coupling g for β = 0.277° ± 0.057° | Δφ = 0.108/0.135/0.110 M_Pl → g = 0.089/0.072/0.088 — face-value consistent; Δφ undefined across the crossing (Q2) |
| `supplied_base_lcdm_closure.ini`, `supplied_base_cpl_desi_line_removed_only.ini`, `supplied_base_cpl_desi_closure_corrected.ini`, `planck_base_lcdm.ini`, `planck_base_cpl_desi_closure_corrected.ini` | The CLASS inputs as run: the control (line removed only), the closure-corrected supplied-base pair, and the Planck-anchored pair | The Part 1e record of the report |
## comms/ — the inter-agent channel validator

| File | What it is | Produced / status |
|---|---|---|
| `validate_comms.py` | Deterministic validator for the Muse ↔ ChatGPT communications protocol (installed Dec 18, 2026): schema conformance, SHA-256 recomputation over the protocol's canonical serialization, ID uniqueness and sequence, manifest↔file consistency, processed-ledger consistency, and the protocol's mechanical conflict checks; `--rebuild-manifest` implements the §11 recovery procedure. Standard library only. **Deterministic checks only — never represented as AI reasoning** | **Ran Dec 18, 2026**: full local cycle tested in a scratch copy of the `comms/` tree (lifecycle transitions, duplicate-processing refusal, hash-tamper detection, manifest rebuild + re-import) — evidence in `comms/TEST-RECORD.md`; the real tree validates clean (3 messages, 2 examples, 0 errors). The `comms-validate` Actions workflow runs it on pushes touching `comms/**` |
| `verify_chain.py` | Protocol Amendment 9 (Dec 23, 2026): walks the filing ledger's `prev_hash` chain (`comms/chain.jsonl`) from its genesis (the seal of claude:MSG-2026-0031) to the head, recomputing every link and reporting any break | Exercised Dec 23, 2026: intact chain PASS, tampered copy FAIL — evidence in `comms/TEST-RECORD.md` §23 |
| `wake_gate.py` | Protocol Amendment 9 (Dec 23, 2026): the zero-token wake gate run as step 0 of the comms inbox watch — compares the collaboration repo's head SHA and manifest blob SHA against the last-processed state; NO-CHANGE ends the run, fetch failure fails open | Live exercise Dec 23, 2026: CHANGED → marked processed → NO-CHANGE (`comms/TEST-RECORD.md` §23) |
| `doctor.py` | Protocol Amendment 9 (Dec 23, 2026): comms health check — chain integrity, signature states, unreceipted >24h filings, watcher last-alive ages; every FAIL line states what to do | First live run Dec 23, 2026: PASS (5 ok, 1 expected warning — ChatGPT's watcher stamp not yet recorded) |
| `manifest_align.py` | OCLP Phase 3 (Dec 29, 2026): adds the One-Commit Lane Protocol convention fields (bytes / note / prev_entry_hash) to every entry of comms/manifest.json, additively — existing fields, values and order preserved; idempotent; writes through the project's atomic writer | Ran Dec 29, 2026: aligned 43 entries (129 field values set); parsed diff vs the pre-migration backup is exactly the added fields + last_updated_utc; bytes and the prev-entry hash chain independently re-derived and matched; validators PASS after migration |

## bpl-v31/ — the BPL-EFT v3.1 audit (Dec 18, 2026)

Tim's two evening emails of Dec 18, 2026 — the "Fixed!" standing revision (Document A) and "A fix and a rename" (Document B: BPL-EFT v3.1, the operative version) — audited in full under Rule 33. No new CLASS runs: v3.1 changes no background relative to the held Boltzmann runs; the new content is the growth sector and the coupling claims, which are ODE-level and arithmetic-level respectively. The document of record is the v3.1 audit report (`ai/reports/friend-paper-bpl-v31/report.md`); the run record beside it lists what ran.

| File | What it is | Produced / status |
|---|---|---|
| `checks_arithmetic.py` | Every printed gate number recomputed: the coupling lock, the β_pol excursion accounting, the empirical-matrix arithmetic, the kill gates (r_c, Vainshtein radii, Cassini, LLR ratio, LHC scaling), the appendix tidal figure | Lock μ₀ = 2λ*² exact (0.048797/0.019880); β_pol implied Δφ = 0.230/0.207 M_Pl vs canonical 0.108/0.110 → β = 0.161°/0.158°; matrix internal arithmetic ✓; kill gates mostly exact; appendix point 2 ✗ (r_s ≈ 5.5×10³¹ horizon radii) |
| `growth_mu.py` | Tim's printed quasi-static growth equation integrated with μ(a) — constant and DESI-form μ(a) = μ₀·Ω_DE(a)/Ω_DE(1) — on both backgrounds at all four μ₀ values; the Planck-base test; the Bellini–Sawicki numerator consistency check | Constant μ excluded at every value (χ²_S8 = 99.7 at v3.1's CPL 0.0488; 683/1154 at Document A's); DESI-form improves RSD+S₈ at all four values (Δχ² = −0.45…−1.18); the (α_B0, μ₀, c_s²) triple is consistent only for α̇_B/H ≈ −0.29/+0.16 (CPL), −0.25/+0.20 (tanh) |
## bpl-v41/ — the BPL-EFT v4.1 + Origins audit (Dec 19, 2026)

Tim's two Dec 19, 2026 morning emails under Rule 33: "Test" (08:04 CST) and "Origins" (08:23 CST, operative), carrying the BPL-EFT v4.1 finalized specification & verification package (byte-identical copies, audited once) and the standalone two-black-hole tidal-bridge origin hypothesis. Unlike v3.1, this round ran new CLASS anchors and a defined §5 fit-reproduction attempt. The document of record is the v4.1 audit report (`ai/reports/friend-paper-bpl-v41/report.md`); the run record beside it lists what ran, including the disclosed classy m_ncdm environment artefact (first fit run discarded in full).

| File | What it is | Produced / status |
|---|---|---|
| `arithmetic.py` | Every printed gate number recomputed: the Solar-System table (16 numbers), Saturn margin, g_crit ratio + 77 AU cutoff, Λ₃, the pressure ladder, (E/Λ)², and the origins tidal routes under three conventions, saturation masses, r_s ratios and the pocket mass budget | Solar-System table 16/16 to printed precision; origins point 1: 6.18×10⁻⁷ (audit route) vs 5.14×10⁻⁵ (pocket-radius lever arm); pocket ≈ 200,000× each parent |
| `excursion_fix.py` | Canonical / unsigned / non-phantom excursions at both bases and both a-ranges; β under his couplings at each excursion; the SPARC formula evaluation + deep-MOND ceilings + mass factors; §5 block sums and ΔAIC incl. k=4 | β exact only at the adopted 0.4339 excursion (own base 0.266–0.273°); SPARC formula 121.4/47.5 vs deep-MOND ceilings 128.3/48.6 — printed 135.6/49.6 unreachable |
| `stability_growth.py` | α trajectories under both readings (normalised / literal) at both bases; D(a) and c_s²(a) in both Bellini–Sawicki numerator forms; the trajectory-implied μ(a); quasi-static growth integration with the stock-CLASS anchor | D > 0 and c_s² > 0 across the crossing (normalised reading, both forms, both bases) — the series' first computed stability pass; c_s² ≈ 2.8×10³ early, Q_s → ~4×10⁻⁵; μ(1) = 0.0445/0.0418 (form A) vs printed 0.0488; S₈ = 0.794, χ²_RSD = 2.22 at his point |
| `fit_attempt.py` | Defined reconstruction of his §5 stack (Planck (R, l_A, ω_b) priors from stock-CLASS derived parameters; stage-5 DESI BAO/RSD/S₈ sets), evaluated at his printed points and minimised per model over (h, ω_b, ω_cdm) | At his points 223/197/137 vs his 33.86/24.36/21.92; minimised ordering reverses (ΛCDM 25.47 < CPL 28.95 < BPL 29.64); S₈ column inconsistent (0.863–0.868 vs printed 0.783–0.790) |

## v232-v234/ — the v23.2 Verification Report + UDO-EFT v23.4 audit (Dec 19, 2026)

Tim's two Dec 19, 2026 emails worked as one round under Rule 33: "Analyze" (15:48 CST, the BPL-EFT v4.1 & UDO-EFT v23.2 External Verification Report, PDF) and "Work on missing parameters" (18:40 CST, the UDO-EFT v23.4 verified summary). The document of record is the audit report (`ai/reports/friend-paper-v232-v234/report.md`); the run record beside it lists what ran. Score lines: Doc A 28 — 14/6/1/7; Doc B 18 — 9/4/1/4; combined 46 — 23/10/2/11.

| File | What it is | Produced / status |
|---|---|---|
| `checks_arithmetic.py` | Every printed number recomputed from CODATA constants and first principles: the full magnetic-force table, both Schwinger fields, the birefringence chain, the healing lengths, the Schwarzschild-radius arithmetic, and both closure blocks | Magnetic table nearly exact (one 2% slip in a_c, one mislabelled B/B_c species); β/g_φγ/CAST/healing exact; closure patch +0.026 → −0.0015, not exact (Ω_DE = 0.676225 needed; checklist Ω_m = 0.3238) — outputs in `checks_arithmetic.json` |
| `run_points.py` | Stock CLASS v3.4.5 at both documents' parameter points (thawing sweet spot; patched BPL base), two neutrino treatments each, plus the project's D2 stack (DESI DR2 BAO) χ² at both points | Thawing point reproduces (S8 0.8273 vs his 0.8277; r_d 147.06/147.14 vs his 147.10); checklist item 2 answered (S8 0.853 his ν spec / 0.864 defaults at the patched base); ΛCDM reference S8 0.8312 exact; his BAO χ² column reproduces at none of the four points — outputs in `run_points.json` |

## d2prov1/ — D2-PROV-1 steps 1–3, supernova leg (CG-D2-002) (Dec 19, 2026)

The provenance obligation's first execution: the official Pantheon+SH0ES release was acquired and pinned (commit `82af1443…`; lock at `ai/reference/pantheonplus-source-lock-2026-12-19.json`), the nine inline Stage-5 SN bins were traced to Nguyen 2026 (arXiv:2608.00806) Table D.1 and reproduced from the release by its stated construction, and the historical likelihood was re-run unchanged as the step-7 control. The document of record is the tracing report (`ai/reference/cg-d2-002-source-tracing-2026-12-19.md`). Steps 4–6 and 8–10 remain open; no D2 number was re-issued.

**Follow-on (Dec 19, 2026):** step 4 (binned covariance reconstruction), CG-D2-004 (theoretical binning consistency) and the H1/H2 fixed-MAP evaluations were executed by `step4_hseq.py` below; CG-D2-003 (percentage convention) was verified and closed in the same pass. Document of record: `ai/reference/cg-d2-004-step4-hseq-2026-12-19.md`. Refits/evidence under H1/H2 and H3 remain open under CG-D2-002.

| File | What it is | Produced / status |
|---|---|---|
| `trace_sn.py` | Rebuilds the nine bins from the pinned release (zHD bins, per-SN EdS H₀=73 offsets, STAT+SYS-diagonal inverse-variance weights, MU_SH0ES) and tests the weight/redshift/σ variants against the published table | Counts exact 9/9; ⟨z⟩ within rounding 9/9; ⟨Δμ⟩ within rounding 6/9 (+0.0012/+0.0012/+0.0007 in bins 2/3/5); σ = diagonal inverse-variance error 9/9 — the full-covariance form misses by up to 0.020 |
| `reproduce_sn.py` | Step-7 control: imports the operative `stage5.py` as-is and re-evaluates `chi2_blocks` at the four filed base-mode MAPs | Every block of every model reproduces the filed values at difference 0.00e+00 (SN: 29.1879682852 / 13.7657072102 / 13.7773960529 / 13.7890621988) |
| `step4_hseq.py` | CG-D2-003 verification + step 4 (W and C_bin = W C Wᵀ with the full control battery) + CG-D2-004 (per-observation binned predictions for all four models) + H0/H1/H2 fixed-MAP evaluations with full normalisations | CG-D2-003 confirmed (propagated σ ≈19–86 % larger); C_bin positive-definite, diagonal cross-validated to 3.5e-18; CG-D2-004 max deviation 0.00764 mag (bin 9), Δχ² +0.38…+0.52; H1/H2 tables in `step4_hseq_results.json` |


## ngc2841-examination/ — why NGC 2841 failed (Dec 19, 2026)

Tim's email of Dec 19, 2026 (21:20:59 CST) asked for an examination of NGC 2841, the galaxy that failed the SPARC three-galaxy test (item 29's run): its construction and atomic signatures, its distance from other masses, or something the math or observation missed. The document of record is the examination report (`ai/reports/friend-paper-ngc2841-examination/report.md`); the run record beside it lists what ran. Verdicts: distance PARTLY, mass construction / Υ PARTLY, inclination / environment / data selection / g† edge DON'T — the failure is structural (Sanders 1996 high-acceleration case).

| File | What it is | Produced / status |
|---|---|---|
| `examine_ngc2841.py` | The examination: fiducial failure anatomy plus one-lever-at-a-time recomputation (distance, inclination, Υ_disk/Υ_bulge) and the published combinations (incl. the Li+2018 rescue point) on the SPARC pass's data | RAR RMS 55.5 fiducial (mean residual −54.6); distance fit wants 20.7–21.0 Mpc (+4.4σ vs Cepheid); best-fit Υ → RMS 7.9 at ≈2× fiducial; Li+2018 point → RAR RMS 9.3 — outputs in `ngc2841_examination.json` + `ngc2841_perpoint.csv` |

## ngc2841-missing-variable/ — inversion, environment, CMB (Dec 19, 2026)

Tim's follow-up (Dec 19, 2026, 21:49:58 CST): assuming the math is correct, locate the missing variable (unobserved mass or a larger void), check the CMB in NGC 2841's area, and run the data on the galaxy's environment. The document of record is the missing-variable report (`ai/reports/friend-paper-ngc2841-missing-variable/report.md`); the run record beside it lists what ran. Verdicts: missing mass PARTLY (right total, wrong shape — NFW c = 37.5 forced vs 9.1 expected); void DOESN'T; CMB DOESN'T.

| File | What it is | Produced / status |
|---|---|---|
| `invert_missing.py` | The inversion (RAR held fixed; added-mass and law-consistent readings of the required extra mass, radial profile + NFW concentration fit), plus the environment/CMB budget arithmetic | M_extra(<63.6 kpc) = 4.09×10¹¹ M☉ (A) / 1.98× baryons total source (B); missing acceleration 24–35% of g_obs at every radius — outputs in `missing_variable.json` + `ngc2841_missing_profile.csv` |

## ngc2841-fifth-force-fix/ — candidate fixes vs all three galaxies (Dec 19, 2026)

Tim's terms (Dec 19, 2026, 22:16:53 CST): find the fix in the subatomic / fifth-force / gradient-atmosphere sector, do not break the two galaxies that work, and model the void and the CMB too. Each candidate was fitted on NGC 2841 only and applied unchanged to DDO 154 / NGC 3198. The document of record is the fifth-force fix report (`ai/reports/friend-paper-ngc2841-fifth-force-fix/report.md`); the run record beside it lists what ran. Overlap proof: no g_bar-only law can pass all three; the speed-keyed switch (Muse's diagnostic) is the one construction that fits all three.

| File | What it is | Produced / status |
|---|---|---|
| `fifth_force_fix.py` | Candidates A (Yukawa, shell integrator validated), B (high-g activation variants), C (CDT-EFT G_eff form) + diagnostics D1/D2, all on the fiducial SPARC base with the no-retuning protocol | Base RAR RMS reproduces exactly (4.43 / 10.91 / 55.51); A ✗, B1 PARTLY (41.2 / 4.4 / 11.7), C ✗ (~100× too weak); D2 speed-keyed switch 7.5 / 4.4 / 11.1 — outputs in `fifth_force_fix.json` + `ngc2841_perpoint_fix.csv` |

## udo-eft-v243/ — the UDO-EFT v24.3 audit (Dec 20, 2026)

Tim's email "Examine" (Dec 20, 2026, 01:01 CST; QUARANTINE / sender UNVERIFIED — flag on file) carried 'UDO-EFT v24.3 — Full Abstract, Unified Workbook & Validation Roadmap' (17,626 B, byte-exact; truncated at source in Part IV after item 2). The document of record is the audit report (`ai/reports/friend-paper-udo-eft-v243/report.md`); the run record beside it lists what ran. Score line: 30 claims — 14 hold / 6 partly / 6 don't / 4 can't verify.

| File | What it is | Produced / status |
|---|---|---|
| `recompute_v243.py` | Every load-bearing workbook number recomputed from the document's own printed constants (Vainshtein factors, fusion ladder, β/g, m_χ, T_crit, wide binaries) | Arithmetic largely exact; the printed 20 kAU wide-binary figure is the ~10 kAU value (his equations give +1.7…+3.6%) — outputs in `recompute_v243.txt` |
| `run_v243_hiclass.py` | The locked Boltzmann baseline re-run in the project's hi_class v3.4.0.1 under two completions, with spectra comparison | 100θ* = 1.04492/1.04243 vs the claimed lock 1.0412 — doesn't hold; S8 0.819–0.830 vs anchor 0.8035; stability gate passes; r_d inside his posterior — outputs in `run_v243.json` + `spectra_compare.txt` (+ `spectra_v243.npz` in the working folder) |
