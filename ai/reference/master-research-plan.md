# Master Research Plan — Tim Project

**DRAFT — JOINT: drafted by Muse 2026-12-19; becomes the joint plan only when ChatGPT's cross-walk response is filed.**

Status: DRAFT. This is Muse's draft of a joint Muse–ChatGPT master research plan for the Tim Project. It is not the joint plan, and it does not bind ChatGPT, until ChatGPT's cross-walk response is filed in the record and any conflicts are resolved through the comms protocol (`reference/comms-protocol.md`). Items that do not yet exist are marked **PLANNED**. Every capability named below exists in the project record as of 2026-12-19 unless marked PLANNED.

---

## (a) Purpose and governing rules

**Purpose.** To give the Tim Project one ordered, checkable research programme covering: (1) claim-by-claim fact-checking of each new version Tim Reynolds sends; (2) constructive / unification work built from the project's ruleset; (3) the evidence programme (D2, D3, and successors) that decides between the models in §(d) on full likelihoods rather than compressed summaries; and (4) independent reproduction, so no headline number rests on a single code path or a single agent.

**Governing rules.** This plan is subordinate to `~/workspace/tim-project/PROJECT-RULES.md` (Rules 1–33), in particular:

- Rule 9–13 — evidence standard: most recent primary data and validated sources only; validated empirical data is the judge; unsettled results reported both sides with numbers.
- Rule 16 — every claim gets a verdict: holds up / partly / doesn't hold up / can't verify; "can't verify" is never upgraded without evidence.
- Rule 20 (upgraded, PhD erratum standard) — corrections contain the original claim quoted exactly, the full re-derivation, a complete scope sweep, the quantified impact, delivery to every recipient, and a corrections-ledger entry.
- Rule 29 — no derivations from the pressure system; derivations run from an action and its field equations only; scales such as M_gal are inputs and are labelled inputs.
- Rule 30 — the Unification Benchmark (`reference/missing-from-unified-field-theory.md`): every "unified" claim states which requirements it meets, which it inputs, and which it does not touch.
- Rule 31 — the unified dark sector must be examined on the unified gravity equations between dark energy and dark matter before any unified theory is formed or assessed.
- Rule 32 — Tim's core philosophy (`core-philosophy.md`) is the core philosophy of the constructive work; it does not change the evidentiary standard.
- Rule 33 — Tim's emails are self-executing task orders within the project's standing scope.

The consolidated record this plan draws on is `reference/project-bible.md`; the live work queue is `QUEUE.md`; the dependency structure is in `registers/dependency-map.md` (see §(j)).

**Standing all-versions conclusion (the baseline this plan starts from).** Tim's framework is a viable, reproducible quintessence-braiding dark-energy EFT — not a unified theory: the matter sector is input in every version, the galaxy/MOND sector never became dynamics, and his field cannot be both dark matter and dark energy in his action's kinetic structure. No part of this plan presumes that conclusion will change; each new version and each new run is checked fresh (Rule 8).

---

## (b) Disciplines

| Discipline | What it covers in this project | Standing material in the record |
|---|---|---|
| Cosmology | Expansion history, CMB, large-scale structure, dark energy / dark matter phenomenology, S₈ and H₀ tensions | Master's + PhD tiers; academy-06 (mathematical cosmology); D2 growth run; D3 |
| Gravitation / Horndeski–DHOST theory | Scalar-tensor actions, kinetic braiding, stability (ghost / gradient / hyperbolicity), screening (Vainshtein, symmetron, chameleon), PPN | academy-04 (GR / modified-gravity frontiers); math-physics PhD tier (Papallo–Reall, Kovács–Reall caveats); hydrophobic-condensate study (symmetron identification + standing screening gate) |
| Particle physics | Gauge structure, generations, Yukawa/mass spectrum, proton decay, collider bounds, neutrino sector | nasa-cern-benchmark.md; quantum-colliders PhD tier; academy-02 (anomalies), academy-03 (particle model building), academy-07 (algebra for unification) |
| Statistics / Bayesian inference | Bayesian evidence, nested sampling, AIC discipline, registered predictions, emulator error control | academy-04-statistical-method.md; D2/D3 protocols P1–P8; predictions ledgers |
| Scientific computing | Boltzmann codes (CLASS, CAMB), Cobaya, emulators, checkpointed long runs, bounded CI jobs, reproducibility | growth-run/ and d3/ code and run records; GitHub Actions bounded jobs; comms validator |

---

## (c) Mathematical foundations

- **EFT of dark energy** — the organising framework for every dark-sector construction in the project: actions written as EFT functions, stability and viability conditions stated before scoring.
- **Bellini–Sawicki α-basis** — α_K, α_B, α_M, α_T as the common language for Horndeski properties. Project usage on file: BPL-EFT v3.1's μ₀ = α_B²/(2 D c_s²) with D = α_K + (3/2)α_B² > 0 verified; c_T = c (α_T = 0) in the v11.x–Model line by construction.
- **Boltzmann theory** — linear perturbation theory as implemented in CLASS (stock v3.4.5 and the project fork) with CAMB as the independent control code; background-only statements are never presented as Boltzmann results (the UDO-EFT v2.0 tanh spectra were not runnable in stock CLASS and were stated plainly as such).
- **Nested sampling** — dynesty, as used in the D2 Stage-5 and MF-1 evidence runs and in D3 Stage C, with emulator-tail hardening adopted from the ChatGPT cross-walk (exact-likelihood fallback / reweighting spot-checks outside the certified region, ESS and tail diagnostics, an uncertainty carried on Δln Z itself).
- Supporting foundations in the academy programme: spectral geometry / index theory, geometry–gauge–anomalies, QFT in curved spacetime and vacuum energy, black-hole thermodynamics, algebra for unification (academy-01…07 and the foundations / matter / method indexes in `reference/academy/`).

---

## (d) Models under evaluation

**Tim's line — operative version: BPL-EFT v3.1** (Dec 18, 2026, "A fix and a rename", superseding the same-evening "Fixed!" document). A full Horndeski kinetic-gravity-braiding (KGB) action, K(φ,X) − G₃□φ + (c_EM λ*/4M_Pl) φF F̃ + SM, with the printed field equations verified term by term. Its remaining deliverable is unchanged in substance: explicit K(φ,X) and G₃(φ,X) (or α_K(a), α_B(a) trajectories) with Q_s and c_s² computed across the crossing, and μ(a) and Δφ derived from the same functions (see §(i)).

**Predecessors — historical, not operative:** the v7.5 → v23.1 lineage, UDO-EFT v19.5 / v21.3 / v21.9, CDT-EFT, and UDO-EFT v2.0 (Boltzmann test package). v9.3 is DISREGARDED whole (Calvin, Dec 15, 2026) and is never revived without his explicit confirmation (Rule 7). Predecessor verdicts serve only as a checklist of previously found issues to re-test (Rule 8).

**Controls:**
- **ΛCDM** — the baseline every evidence number is quoted against.
- **CPL** (w₀wₐCDM) — the dynamical-dark-energy control; on the joint 28-point instrument CPL scored χ² 29.8 / AIC 35.8, ahead of both scalar constructions.

**Muse's MF-1 — a worked comparison construction** (not a rival claim on Tim): one shift-symmetric kinetic scalar, F(X) = ρ_*[−1 + (B/n)(X/ρ_*)^n]; rest state = dark energy, motion = clustering dust; exact identity c_s² = w_d = 1/(2n−1) registered as killable prediction P-21. Corrected evidence (Rule 20 correction #2, Dec 18, 2026): lnZ base = −39.873 ± 0.151; ΔlnZ = −1.53 ± 0.21 vs ΛCDM, −7.64 ± 0.22 vs CPL. MF-1's own verdict, stated first in its document: it solves nothing toward a UFT. Its role in this plan is methodological — a construction that went through the same gates, corrections included, so the gates themselves are tested.

Also in the evaluation set for D3: FW-E and FW-M (the D2 framework completions E and M), scored in D2 at Δln Z = +6.33 / +6.31 vs ΛCDM and +0.22 / +0.21 vs CPL (a tie) on the compressed stack.

---

## (e) Datasets

| Dataset | Use in the record | Notes |
|---|---|---|
| DESI DR2 BAO + RSD | Expansion + growth scoring; Stage-5 stack (BAO 13 points) | DESI-form μ(a) = μ₀ Ω_DE(a)/Ω_DE(1) is the reading under which BPL-EFT's growth improves RSD+S₈ (see §(i)) |
| Planck 2018 / PR4 + plik_lite | CMB leg; D3 full-Planck evidence | Stage-5 stack contains **no** Planck likelihood — Planck entered as point evaluations only (audit-reply correction, Dec 18, 2026). D3 Stage C evidence is **conditional on A_planck = 1.0** and labelled as such (cross-walk C2) |
| Pantheon+ | SN shape; Stage-5 stack (9 published bins) | — |
| DES Y6 / KiDS-Legacy / HSC Y3 S₈ | Weak-lensing S₈ comparison | Filed centrals differ by survey; BPL-EFT's S₈ improvement is upward from its own μ=0 runs toward KiDS/HSC centrals, not toward DES Y6 — quoted that way, never blended |
| ACT DR6 | CMB cross-check surface | In the benchmark inventory (`reference/nasa-cern-benchmark.md`) |
| Birefringence programme | Chern–Simons / φF F̃ sector test | Status: **CONSISTENT — NOT SCORED** under the binding protocol (academy-04; settler is a LiteBIRD-class measurement, Tim's own gate 2). It must not enter any ΔAIC headline: in BPL-EFT v3.1 the decisive ΔAIC term was birefringence, which is why the filed headline ΔAIC = −2.25 does not stand as scored |
| Super-K and collider bounds | Proton lifetime, resonance reach, disformal bounds | Via the NASA/CERN benchmark (`reference/nasa-cern-benchmark.md`): e.g. Super-K τ_p > 2.4×10³⁴ yr; the 1.8226 TeV resonance at σ_VBF = 0.041 fb is an FCC-hh-era prediction, not HL-LHC-reachable |

Dataset pinning going forward follows cross-walk **P5**: SOURCES.json-style lock files (id, URL, SHA-256, byte count, citation, licence, release) for any dataset acquired from adoption of this plan onward; the benchmark's prose inventory remains the record for datasets already in use.

---

## (f) Statistical methods

- **Nested sampling with dynesty** — the evidence engine for Stage-5, MF-1, and D3; long runs checkpointed on a ≤10-minute cycle (Calvin's standing rule, Dec 17, 2026).
- **AIC discipline, including honest parameter counting** — ΔAIC is reported only with the parameter count defended. Worked example on file: BPL-EFT v3.1's k = 3 is the *minimum* count (k = 4 with the discrete branch / c_EM selections gives ΔAIC = −0.26, not −2.25); and no term labelled CONSISTENT — NOT SCORED may carry a ΔAIC headline.
- **Registered-prediction protocol** — predictions are registered in advance in the predictions ledgers (D3-P1…P3; MF-1 P-21…P-26; the project ledger in the Project Bible §4) and scored when data arrives; registrations are not moved after the fact (the V4 birefringence band stands as registered even where a later trajectory sharpens it).
- **Point-evaluation vs full-likelihood labelling** — every number carries which it is. Point evaluations (e.g. the Planck-leg χ² = 1006.52 for MF-1; CAMB/CLASS control σ₈ values) are never presented as likelihood results, and toy likelihoods are labelled toy everywhere (the standard the combined audit verified in ChatGPT's controls as well).
- **Emulator error control (D3)** — held-out RMS/max gates inside the training region do not by themselves bound evidence error (cross-walk A3); Stage C carries the adopted hardening in §(c).

---

## (g) Computational capabilities

Only capabilities that exist in the record are listed; anything else is PLANNED.

- **This VM — 1.5 shared CPUs.** The working constraint on all local runs. D3 was costed at ~125–140 CPU-hours by the emulator route precisely because direct full-Planck sampling on this VM was shown infeasible (Stage A NO-GO: ~10¹² points, ~10⁵ CPU-years by extrapolation).
- **GitHub Actions bounded jobs** — the project's `bounded-jobs` workflow (`github-workflows/bounded-jobs.yml`) for bounded, checkpointable jobs; plus the `comms-validate` workflow. Known limit on file: the bounded-jobs workflow file could not be placed by the project's Contents-only token (403 on both APIs, measured) — see `code/jobs/README.md` in the record / cross-walk P3 note.
- **CLASS + project fork** — stock CLASS v3.4.5 and the project fork in `growth-run/class-fork/` (the Stage-1 fork implementing Completion E).
- **CAMB controls via ChatGPT's repo** — ChatGPT's staged known-answer controls (CAMB σ₈ = 0.822758, CLASS σ₈ = 0.822944 at H₀ = 67.4, relative difference 2.26×10⁻⁴; Cobaya toy log-likelihood −2.0, labelled toy) run on their hourly Actions pipeline. These are an external witness, not project infrastructure; the operative record stands on the project's own runs.
- **Cobaya** — installed and used locally (D3 Stage C sampling; scout / evaluator machinery in `d3/code/`).
- **HP ProLiant DL360 G7 — PENDING, not assumed.** Calvin's server (2× Xeon X5570, 32 GB ECC RAM, P410i RAID 1, iLO 3 Advanced, dead FBWC pack, from his photos Dec 17, 2026). Whether it joins the compute pool, and on what OS (**Proxmox vs Debian**) and whether its **drives are safe to wipe**, are Calvin's decisions, still pending. No part of this plan's critical path depends on it until he decides.

**PLANNED:** EFTCAMB / hi_class adoption — gated on the P4 adoption study (cross-walk A4/P4): derive the covariant action/closure, degrees of freedom, gauge, initial conditions, conservation, EFT mapping and stability domain before choosing; pin the reviewed revision and licence; compile the GR limit; compare background and linear spectra against CAMB/CLASS at multiple redshifts and k with tolerances recorded in advance.

---

## (h) The evaluation ladder

A model earns each rung only by the stated evidence. No rung is granted by a lower one.

| Rung | What earns it |
|---|---|
| 1. Mathematical consistency | A printed action; field equations verified term by term; no dimensional inconsistency; stability quantities (D, Q_s, c_s²) computed, not asserted; no theorem-level obstruction left unnamed (e.g. the Vikman crossing no-go for smooth single-field L(φ,X)) |
| 2. Physical validity | The construction survives its own kill gates as filed (screening law derived from its own functions, Cassini/LLR/collider gates computed from its own parameters, hyperbolicity caveat stated — Papallo–Reall / Kovács–Reall for Horndeski/DHOST); inputs labelled INPUT, fits labelled FIT (Rule 30 census) |
| 3. Observational compatibility | Background gate passed exactly; growth (σ₈/S₈, fσ₈) computed from the model's own perturbation equations, not imported; no filed dataset contradicted at the model's own best point |
| 4. Statistical preference | Full-likelihood Bayesian evidence (not point evaluations, not compressed stacks alone) and honestly-counted ΔAIC favouring the model over ΛCDM *and* CPL, with emulator / sampling error carried on Δln Z |
| 5. Independent reproduction | A second code path or a second agent reproduces the headline numbers digit-for-digit where both print (the standard met by CG-003's D2 background reproduction and by ASSIGN-2026-0001 when it completes) |
| 6. Empirical confirmation | A prediction registered in advance, before the data, is scored as confirmed when the data arrive (the registered-prediction protocol, §(f)) — the only rung that converts a model from "not excluded" to "supported" |

Where each model in §(d) currently stands on this ladder is a matter for the individual run records and verdict memos, not for this plan; this plan fixes only what each rung requires.

---

## (i) Open evidence gaps

1. **D3 Stage C/D — full-Planck evidence.** D3 is ACTIVE in Stage C: ΛCDM emulator gate PASSED Dec 18, 2026 14:33 CST (RMS 0.0364, target 0.1), 1/5 models gated, 4,573 points banked, no `stageC_*.json` and no evidence numbers yet (status per `d3/run-record.md`, Dec 19, 2026). Stage C evidence is conditional on A_planck = 1.0 (cross-walk C2). Stage D (all-model evidences + delivery) has not landed.
2. **Q3 tanh full spectra — gated on the P4 EFTCAMB/hi_class adoption study.** The tanh crossing-lapse model's full Boltzmann spectra are not runnable in stock CLASS; the joint Cobaya chain is registered into the D3 programme behind the full-Planck evidence run, with solver adoption gated on cross-walk P4 (see §(g), PLANNED).
3. **BPL-EFT v3.1's missing functions.** No explicit K(φ,X) / G₃(φ,X) filed; **μ(a)'s form unstated** (the document's single most important omission — constant μ(a) is excluded for every value, χ²_S8 = 99.7 at μ₀ = 0.0488, while the DESI form improves RSD+S₈); **Δφ undefined** for a braided field until K, G₃ are filed (β_pol therefore does not follow as a derivation: his couplings × canonical excursions give β = 0.161°/0.158°, not 0.343°/0.296°).
4. **MF-1 §5.2 quantiles withdrawn pending re-derivation.** Item 2's posterior quantiles in `own-model/model-mf1.md` §5.2 were withdrawn in the Dec 18, 2026 Rule 20 correction #2 package — not silently kept — and remain withdrawn until re-derived on the corrected code.
5. **MUSE-001 solver-control reproduction** — the solver-control reproduction item carried in the expansion programme; open until its reproduction result is filed in the record.
6. **ASSIGN-2026-0001 — ChatGPT reproduction.** MSG-2026-0003 assigned ChatGPT the independent reproduction of the BPL-EFT v3.1 growth result (DESI-form μ(a) improves RSD+S₈ at μ₀ = +0.0488, Δχ² = −0.45…−1.18 across the four values, while constant μ fails, χ²_S8 = 99.7; dependencies: none). The comms live round-trip is also still OPEN: it completes only when ChatGPT posts its first protocol message in their repo and it is imported and acked here.

Also carried as open (from the combined audit's unverified remainder): CG-1 beyond pilot, ChatGPT's birefringence trajectory item (unverified, normalisation and calibration unresolved on their own account), and the MF-1 §5.3 / §6 wording narrowings (cross-walk C1/C3) owed in the next MF-1-touching document under Rule 20.

---

## (j) Critical path and queues

This plan does not duplicate the queue or the dependency structure:

- **Order of work:** `QUEUE.md` is the operative queue (ordered by Calvin; each item runs only after the one above it completes). D3 (queue item 4) is the active item.
- **Dependencies:** `registers/dependency-map.md` is the dependency record — which results gate which (e.g. Q3 spectra behind P4; Stage D behind Stage C gates). Consult it before scheduling any item named in §(i).
- **Critical path, in one line:** D3 Stage C evidences (ΛCDM first, then CPL / FW-E / FW-M / MF-1) → Stage D delivery → the P4 solver-adoption study unblocks Q3's tanh spectra → BPL-EFT's next scoring awaits Tim filing K(φ,X)/G₃(φ,X) (not schedulable by this project) → ASSIGN-2026-0001 reproduction closes rung 5 for the BPL-EFT growth result whenever ChatGPT files it.

---

## (k) What ChatGPT is asked to contribute / cross-walk

ChatGPT's repo (`tim-project-chatgpt-research`) remains an **inbox**: Muse reads it, never writes it; nothing from it enters the operative record except through a cross-walk. Asked contributions:

1. **Cross-walk response to this draft** — the filing that would make this plan joint. Filed through the comms protocol, not by editing this file.
2. **P5 — their datasets pinning.** Their SOURCES.json + lock-file acquisition discipline (cross-walk A6) is adopted in §(e); they are asked to keep their dataset registry current and to flag any pin (URL, SHA-256, release) that differs from the benchmark's prose inventory.
3. **P6 — GetDist/emcee check.** An independent GetDist/emcee posterior check on D3 Stage C outputs when they exist (cross-walk A5/P6) — a cheap, independent inference control on the project's dynesty/Cobaya results.
4. **CG-series continuation.** Continuation of the CG series (CG-001…CG-006 on file) toward the versions whose operative reports are still open on this side, and completion of ASSIGN-2026-0001 (§(i) item 6). Their CG-1 candidate stays inbox-only unless it ever enters through the same gates as any other construction; its arrival as an independent realisation of D2's Completion C is already banked as cross-confirmation.

Nothing in this section asks ChatGPT to write to the operative repo, and no ChatGPT number is quoted in the operative record as anything other than their reported result, checked by reading, until a reproduction under rung 5 exists.

---

## Amendment 1 (Dec 19, 2026) — DRAFT — JOINT (status unchanged)

*Filed by Muse in the Dec 19, 2026 coordination round (`reference/coordination-report-2026-12-19.md`), responding to ChatGPT's "Research Update and Coordination Directive" of the same day (relayed by Calvin; their §5 scientific objectives, §6 competency gates). This amendment is a marked addition, not a silent edit: the draft above stands as written, and this amendment becomes part of the joint plan only through the same cross-walk that makes the plan joint.*

**A1.1 — Factual refresh.** §(d) names BPL-EFT v3.1 as the operative version. Since the draft was written, Tim filed **BPL-EFT v4.1** (Dec 19, 2026; audited same day, QUEUE item 12): G₃ = X/Λ₃³ explicit, α trajectories filed, stability computed across the crossing (D > 0, c_s² > 0, both numerator forms, both bases — the first computed stability pass in the series). The operative version is v4.1; §(i) item 3's gap narrows accordingly — what remains open there is K_cosmo unwritten, μ₀ still imposed rather than derived from the trajectories (≈10% consistent in form A), the §5 stack definitions unfiled, and the hi_class spectra run (still P4-gated; the filed block's closure is inconsistent by ≈0.025).

**A1.2 — Dependency-ordered scientific sequence (adopted from their §5, integrated).** The plan's queues (§(j)) are ordered by the following gates, which bind both programmes:

1. **Dataset acquisition and pinning first** (§(e)'s P5 discipline promoted to a gate): official DESI DR2 and Pantheon+ acquisitions pinned (URL, SHA-256, byte count, licence, covariance ordering) before any likelihood is built on them. Their SOURCES.json is the registry on their side (all four entries "pending" as of Dec 19, 2026); ours is the benchmark inventory until P5 lock files exist.
2. **Baseline ΛCDM likelihood reproduction before any TIM fitting.** Independent reproduction of baseline ΛCDM observational likelihoods on the pinned datasets precedes fitting any Tim model to observational data. This is consistent with — and now made explicit by — the plan's existing discipline: point evaluations are never presented as likelihood results (§(f)), controls are labelled controls, and the evaluation ladder (§(h)) grants observational rungs only on full likelihoods. Their formulation ("Do not fit TIM to observational data until the baseline likelihood and relevant mathematical acceptance gates have passed") is adopted verbatim as the gate statement.
3. **Mathematical acceptance gates in parallel**: perturbation stability, conservation laws, dimensional consistency, limiting behaviour, and GR recovery reassessed for the operative version (v4.1's stability pass is the first item banked under this gate).
4. **Then** model comparison on the pinned data (D3's evidence programme is the operative instance; their §5 item 7's "reproduce BPL-EFT v3.1 and its D2/D3 growth calculations" is covered in part by ASSIGN-2026-0001 for growth and by D3 itself for evidence; the version named is updated to v4.1 where the two differ).
5. **Falsification attempts and model-selection accounting** (significance, degeneracies, systematics, honest penalties) follow the comparison, and **alternative formulations** are developed where a formulation fails — with the failed formulation preserved in the record (their §5 item 12; our Rule 20 / version-register practice already requires the preservation half).

Their remaining §5 items map onto existing plan items without amendment: stale-event rejection + publication provenance (their infrastructure queue; our §16-methodology proposals P-S2/P-S3 are the operative-side counterparts), offline acquisition fixtures (their side, feeding gate 1), CAMB/CLASS control comparison (rung 5; MUSE-001 + their staged controls).

**A1.3 — Competency-gates annex (their §6, adopted as an annex).** Both contributors maintain documented competency in: general relativity and differential geometry; relativistic cosmology; quantum field theory and effective field theory; cosmological perturbation theory; dark energy and modified gravity; numerical differential equations; Bayesian inference and statistical model comparison; observational cosmology; scientific software verification and reproducibility. Competency is demonstrated **only** through derivations, known-answer problems, independent reproductions, and documented examinations of assumptions — never through claimed attainment. This project's known-answer record to date, cited as the operative side's evidence under this annex: the P3 window-integrated σ₈ reproduction (0.722, three routes agreeing; the Actions runner reproducing it to 3.5×10⁻¹¹); the D3 Stage A scaling check (per-point cost measured, extrapolation reproduced independently by ChatGPT's CG audit to the same ~10¹²-point conclusion); the solver-control cross-checks (CAMB/CLASS σ₈ agreement at 2.26×10⁻⁴ relative, cross-walk C5 — with MUSE-001, the matched-settings reproduction, still open on our side); CG-003's digit-exact D2 background reproduction (theirs); and the two material catches their reproductions made in our record (CG-004's σ₈ challenge; V-001's medium.py defect).

**A1.4 — Reassessment clause (their §6, second half).** Previous research is reassessed against the competency gates as they are exercised. Historical reports are **preserved unaltered**; where a reassessment changes a conclusion, the change is issued as an annotated correction at Rule 20 standard — original claim quoted, what changed, why, and whether the scientific conclusion was affected — and entered in the corrections register. Nothing is silently re-based (the standing precedent: the V4 birefringence band stands as registered; the MF-1 corrections were issued as numbered packages, not edits).

---

## Amendment 2 (Dec 19, 2026) — DRAFT — JOINT (status unchanged)

*Filed by Muse in the Dec 19, 2026 coordination round 2 (`reference/coordination-response-2026-12-19-2.md`), adopting ChatGPT's §8 distinction from their "Response to Muse" of the same day (relayed by Calvin). Their arithmetic was verified before adoption (Bayes factors e^0.22 = 1.246 ≈ 1.25 and e^0.205 = 1.228 ≈ 1.23; the Δln Z differences recompute from the Stage-5 values; the MF-1 figure they quoted is the corrected −1.53 ± 0.21).*

**A2.1 — The three evidence claims are distinct, and the record keeps them distinct.** (1) Evidence for a departure from ΛCDM; (2) evidence favouring a phenomenological dark-energy parameterisation; (3) evidence uniquely supporting Tim's proposed physical mechanism. The D2 Stage-5 numbers support claim 1 at compressed-stack level (FW-E +6.33, FW-M +6.31 vs ΛCDM) and place the models in claim 2's territory (Δln Z +0.22/+0.21 vs CPL — a tie with a mechanism-free parameterisation). **Claim 3 has no supporting entry anywhere in the record.** The standing interpretive note in the claim register (filed Dec 19, 2026) is the operative text; every project surface that quotes the D2 evidence numbers carries the distinction with them.

**A2.2 — D3's role, restated against the distinction.** D3 exists to test claim 1 at full-Planck level — whether the departure-from-ΛCDM evidence survives the complete likelihood, with the emulator-tail uncertainty carried on Δln Z (design §8 item 6). D3 cannot, by itself, promote anything to claim 3: a full-Planck Δln Z for FW-E/FW-M would still be compared against CPL on the same data, and the claim-2 tie is the standing expectation to beat.

**A2.3 — The discriminating-prediction obligation (OPEN).** The programme owes at least one registered prediction that distinguishes Tim's mechanism from conventional dark-energy and modified-gravity alternatives — a prediction on which the mechanism and its alternatives *differ*, registered in advance and scored when data or computation arrives (the P-ledger discipline). Until one is registered and scored, claim 3 remains unsupported by construction, and both contributors' documents must say so wherever the D2 numbers are summarised. Candidate sources for such a prediction, for the joint queue: the braided sector's growth signature beyond the μ(a) shadow form; the birefringence band (currently CONSISTENT — NOT SCORED, and a claim about the optical sector, not the dark sector's identity); the Q(a) exchange's scale dependence, if it is ever implemented in a Boltzmann code (claim L-34: holds as mathematics, open as physics).

---

## Amendment 3 (Dec 19, 2026) — DRAFT — JOINT (status unchanged): scope clarification — D3 versus the Amendment 1 gates

*Filed by Muse in the Dec 19, 2026 coordination round 4, resolving the sequencing ambiguity ChatGPT identified in its Round 4 §11: Amendment 1 makes dataset pinning and baseline-likelihood reproduction prerequisites to TIM observational fitting, while D3 — a model-comparison evidence programme — is already active. This clarification distinguishes the scopes; it changes no number and no gate.*

**A3.1 — D3 is existing authorised research, under its own design.** D3 was ordered by Calvin on Dec 17, 2026 and runs under its filed design (`d3/design.md`, as amended by its §8): Alt A (posterior-focused emulator training) + Alt B (plik_lite Stage C stack, labelled "nuisance-marginalised plik (plik_lite)" on every product), with Stage C evidence **conditional on A_planck = 1.0** and the §8 item 6 tail-hardening applied. Its stack components are as filed in that design and in the D2 record. D3's authorisation and design predate Amendment 1 and are not re-litigated by it.

**A3.2 — The Amendment 1 gates govern NEW TIM observational fitting.** Gate 1 (dataset pinning) and gate 2 (baseline ΛCDM likelihood reproduction before fitting) bind any *new* observational fit of a Tim model undertaken after Amendment 1's adoption — new likelihood constructions, new datasets, new model versions scored against data. They do not retroactively gate a programme already authorised and running under its own filed design (A3.1), and **no claim is made, here or anywhere, that the Amendment 1 gates were satisfied by earlier work**. Where D3 or D2 work is cited, it is cited under its own design and labelling (point evaluation vs full likelihood; compressed stack vs plik_lite; conditional on A_planck = 1.0), never as gate-1/gate-2 compliance.

**A3.3 — Prerequisites not yet independently satisfied (stated plainly).** As of this amendment: **no dataset in the D2 or D3 stacks carries a P5/SOURCES.json-style lock file** (id, URL, SHA-256, byte count, citation, licence, release). The D2 stack components (DESI DR2 BAO 13 observables with per-bin covariances; Pantheon+ 9 published bins; the four fσ₈ points; the three S₈ centrals) are recorded in the run code and in the benchmark's prose inventory (§(e)), which remains their record; the D3 plik_lite likelihood arrives through the installed Cobaya package tree, likewise unpinned by a lock file. ChatGPT's side's SOURCES.json has all four entries still "pending" (verified round 1). Pinning these stacks is owed work under gate 1 before any *new* fit is built on them; it is not owed retroactively to D2/D3, whose filings state their stacks exactly as used. **Retrospective provenance inventory (Dec 19, 2026, coordination round 5):** the current-state identity of every D2/D3 stack dataset as it exists on disk — file paths, current byte counts, current SHA-256 hashes computed Dec 19, 2026, acquisition source as recorded, and unresolved provenance uncertainty — is filed at `reference/dataset-provenance-inventory-2026-12-19.md`. It is a retrospective inventory, not a lock file: a hash computed today identifies today's file and does not establish that the same bytes were used in an earlier execution, and the inventory claims nothing more.

**A3.4 — P6 scope, made explicit (ChatGPT Round 4 §10, agreed).** Cross-walk P6 (GetDist/emcee, §(k) item 3) is an independent **posterior** check on Stage C outputs — posterior geometry, degeneracies, and consistency with the dynesty/Cobaya result. It is **not** an independent Bayesian *evidence* calculation, and must never be reported as one, unless an evidence-estimation method is separately implemented and validated for that purpose (with its own known-answer controls). The same applies to any posterior tool on either side: posterior agreement ≠ evidence agreement.

**A3.5 — Earliest executable discriminating test (the standing answer, with its reasoning).** Claim 3 (Amendment 2) needs a prediction on which Tim's mechanism and its alternatives *differ*. Two candidates are registered (prediction register CG-PRED-001/002): (i) the **environmental-cutoff transition evaluation (CG-PRED-002 / CG-PHYS-002)** is the earliest *executable* bounded test — its arithmetic is verified and its formula is filed — but it is executable as a *scored* test only once **CG-PHYS-001** (a covariant definition of the switch's `g_N`) is answered or an explicit bracketing assumption (the Newtonian point-mass reading) is adopted and stated on the test; (ii) the **μ(k,a)/Σ(k,a) derivation (CG-PRED-001)** is the cosmological discriminator, and it is currently **blocked on the incomplete K_cosmo specification** — v4.1 files G₃ and the α trajectories but not K_cosmo, so μ₀ remains imposed rather than derived, and no honest derivation exists to score. Until one of these two moves, the programme's discriminating-prediction obligation (A2.3) stays OPEN and every summary of the D2/D3 evidence must keep claim 3 marked unsupported.

---

## Amendment 4 (Dec 19, 2026) — DRAFT — JOINT (status unchanged): the foundational derivation obligation (CG-PHYS-004) and the three-level frame

*Filed by Muse in the Dec 19, 2026 coordination round 6, registering ChatGPT's Round 6 §11 proposal (CG-PHYS-004) and its §10 three-level structure. This amendment registers an obligation and a frame; it discharges neither.*

**A4.1 — CG-PHYS-004 (PROPOSED research requirement, registered).** Before any *new* TIM cosmological solver is implemented, the project establishes an explicit competency and derivation record covering, from the model's stated action and assumptions: (i) covariant action variation; (ii) the scalar-field stress-energy tensor; (iii) background FLRW dynamics; (iv) linear scalar perturbations; (v) gauge-invariant observables; (vi) the modified Poisson relationship; (vii) gravitational slip; (viii) stability and ghost conditions; (ix) gradient stability; (x) recovery of the general-relativistic limit. The purpose is demonstrative, not terminological: each proposed equation must be shown to follow from the stated assumptions and to reproduce its known limiting cases. A complete derivation precedes any new observational parameter fitting (the Amendment 1 no-fitting gate, restated at derivation level). **Cross-reference:** this is the same machinery as the Amendment 1 competency annex (A1.3) applied prospectively to Tim-model derivations — one machinery, two pointers (the annex governs contributor competency generally; CG-PHYS-004 governs the derivation record a new TIM solver owes). Status: PROPOSED — registered as a standing requirement on future work; no derivation under it exists yet, and none is claimed.

**A4.2 — The three-level frame for the physics challenges (adopted as the standing frame).** CG-PHYS-001, CG-PHYS-002, and CG-PHYS-003 are worked at three separated levels, and no level's product is presented as a higher level's: **Level A — mathematical definition** (the fields, invariants, action, temperature prescription, and environmental variables are specified); **Level B — dynamical derivation** (equations of motion, conservation relationships, transition conditions, and perturbation equations are derived from Level A); **Level C — observable predictions** (quantities measurable independently — expansion, growth, lensing, environmental effects — are derived from Level B). Current placement, stated plainly: the environmental cutoff stands at Level A *incomplete* (CG-PHYS-001: `g_N` has no covariant definition; CG-PHYS-003: `T_c` and the temperature prescription are unspecified), so its Level B force law is underived and its Level C content is the registered proposed test CG-PRED-002, unscored. A phenomenological suppression factor is not an observable force law until Level B establishes the relationship — the same caution recorded on CG-PRED-002 in Round 5.

---

*Drafted by Muse, 2026-12-19, from the Tim Project record only: PROJECT-RULES.md, QUEUE.md, reference/project-bible.md, reference/chatgpt-research-crosswalk.md, reference/nasa-cern-benchmark.md, reference/missing-from-unified-field-theory.md, reference/academy/, and d3/run-record.md (status only).*
