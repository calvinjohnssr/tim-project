# Methodology Register — Tim Project

**Extracted/compiled from:** `PROJECT-RULES.md` (Rules 1–33), `reference/project-bible.md` (§§0.2, 1.5, 2–4 and standing cautions), `reference/chatgpt-research-crosswalk.md`, `QUEUE.md` (standing rules and item notes), and `reference/comms-protocol.md` on 2026-12-19
**Update discipline:** append-only with date + source; statuses change only with a filed source

> Extraction only — no new facts. Each section is a standing method as recorded in the sources. Rule numbers are PROJECT-RULES.md numbers unless stated otherwise.

## 1. Primary-source evidentiary standard (most recent primary data judges)

Rules 9–13. Fact-check only against the most recent proven data and theories from validated sources: primary collaboration results, the PDG, and original papers — never summaries of summaries, never the author's own AI output (Rule 9, set Dec 15, 2026). Empirical data is included alongside theory in every check, with numbers as published (Rule 10). Validated empirical data is the judge despite the explanation (Rule 11). The two master references are the standing base; check against them first, then anything newer (Rule 12). Where the record is genuinely unsettled, report both sides with numbers — never quote a disputed result as settled either way (Rule 13).

## 2. Independent recomputation of every load-bearing number

Rules 15, 19. Recompute every load-bearing number independently from the author's own constants; run diagnostics the paper didn't run (e.g. locate stability minima, check raw signs behind formatted output). Where a check requires research, do it deeply — collaboration data, constraint literature, empirical record — with sources cited in the report. Applied throughout the Bible claim ledger (each entry names its proof/recomputation location).

## 3. His-scripts-run-verbatim rule

Rule 14. Run the author's embedded scripts verbatim; extract them from the paper, never retype them. (The v11.2 verifier that imported `solve_ivp` and never called it, and the v11.5 shipped verifier that crashed, were both found under this discipline — Bible §1.2.)

## 4. Completeness rule (never verdict an incomplete document)

Rule 5 (set Dec 11, 2026, after a verdict was drawn from a truncated copy of Tim Brown's paper). Verify the document is complete (full text, proper ending/END marker) before any conclusion. Companion discipline: Rules 6–8 — a version Calvin says to scratch/disregard is withdrawn whole; a disregarded version is never revived without his explicit confirmation; each new version is checked fresh against its own text and script.

## 5. Benchmark tagging

Rules 30–31 + benchmark §5 (as summarised in Bible/cross-walk). Every empirical claim is tagged PREDICTION / FIT / INPUT / NO STATEMENT (definitions in `registers/status-glossary.md` §3). Standalone v2 was the benchmark-first redo applying this to every claim; the NASA & CERN benchmark's 24-row head-to-head applies it to every model cell. A claim that inputs what it claims to explain fails regardless of other merits.

## 6. Registered-prediction scoring protocol

Rule 11 + Bible §4. Predictions are registered in advance, with values (and, in V4's kill-sets, kill criteria in both directions), and scored when data arrive — never retrofitted, never silently replaced (the v21.9 abstract's silent replacement of the registered set is logged as D-29, open on his side). Vintage discipline: expansion-ledger rows exist in three vintages (Algorithm v1 fixed-Ω_m / capstone-repaired Ω_m=0.30 / Algorithm v2 floated) — never quote a row without its vintage (Bible §0.2, D-18), and never quote S₈=0.786 without its anchor (Ω_m=0.30, Planck z=3 anchor).
**Worked example — birefringence:** the repaired [R3] operator's band β∈[0.211°, 0.265°] is a registered prediction (P-04); the BPL-EFT v3.1 birefringence term in a scored matrix is instead labelled **CONSISTENT — NOT SCORED** under the binding protocol (academy-04; settler LiteBIRD-class), and a ΔAIC headline resting on it is barred (QUEUE item 10). Same phenomenon, two different protocol treatments — the label, not the number, decides whether it may be scored.

## 7. Rule 20 — PhD-level corrections standard

Rule 20, upgraded Dec 16, 2026 to the standard of a published research erratum. Every correction must contain: (1) the original claim quoted exactly, with where/when it was made and who received it; (2) the full re-derivation/re-check that exposed the error, at derivation level, with computation or primary source shown; (3) a complete scope statement — every document, verdict, score line, and downstream conclusion relying on the wrong claim, each re-examined and re-verified or revised with revised numbers; (4) quantified impact — which numbers change, by how much, whether any verdict/score changes; (5) delivery to every recipient of the original, in the same channel, verified the same way (for Tim: email from Muse's own mailbox, confirmed in the Muse Mail sent record — Rule 2c); (6) a standing corrections ledger entry. A correction is complete only when its scope is swept and every recipient has it. Register of record: `registers/corrections-register.md`.

## 8. Rule 29 — No derivation from the pressure system; M_gal is input

Rule 29 (Calvin, Dec 15, 2026 ~20:35 CST). The vacuum-pressure ladder (P0 Planck pressure, P_gal = a0²/G, Schwinger P_crit) and pressure-gradient language are dimensional bookkeeping, not dynamics — nothing may be derived from them. Derivations run from the action and its field equations only. Consequences: M_gal's origin via (P_gal (ħc)³)^¼ is an input scale set by dimensional analysis, not a derived quantity; any future claim resting on pressure dynamics is flagged under this rule. Retroactive application: the v11.5 pressure-ladder credit was reclassified (corrections register C-08).

## 9. Rule 30 — Unification benchmark

Rule 30 (Calvin, Dec 15, 2026 ~21:18 CST). Every unification claim — Tim's or Muse's own — is measured against what a true unified field theory must supply and no current approach does: derivation (not input) of SU(3)×SU(2)×U(1)/ℤ₆; exactly three chiral generations from a mechanism; the Yukawa/mass spectrum and mixing from few or no free parameters (SM: 19 free parameters, 26–28 with neutrino masses — a unified theory must reduce that count, not re-label it); the Higgs sector and electroweak breaking; a cosmological-constant/dark-energy account that predicts rather than accommodates; dark matter's identity or a replacement surviving CMB/cluster/lensing data; and a quantum-gravity dynamics with a controlled semiclassical limit. Standing reference: `reference/missing-from-unified-field-theory.md`. Any document using the word "unified" must state, against that list, which requirements it meets, which it inputs, and which it does not touch. Constructive-work companion: Rule 24 (every step tagged DERIVED / ASSUMED / OPEN; where a route hits a theorem-level obstruction, name the theorem and stop that route) and Rule 25 (actual proof/solutions, tested against validated data — not narratives). Learning standard: Rule 25b — PhD/research-frontier depth.

## 10. Rule 31 — Unified-dark-sector literature test

Rule 31 (Calvin, Dec 15, 2026 ~21:45 CST). No unification work may proceed on basic physics alone (GR + SM audited as-is). Any formation or assessment of a unified theory must examine the unified-gravity equations coupling the dark-energy and dark-matter sectors — the unified dark sector literature (generalized Chaplygin gas and its perturbation failures; unified dark matter–energy scalar models; mimetic gravity; coupled quintessence; models where one field/fluid yields both the DM-like clustering regime and the DE-like acceleration regime) — and must state, for the framework under study, whether its own equations contain a unified dark-sector regime or provably cannot. New-physics directions are examined on their equations — not dismissed by default, not believed by default; the same evidentiary standard applies.

## 11. Rule 32 — Philosophy framing + repair rule

Rule 32 (Calvin, Dec 16, 2026 ~19:45 CST). Tim's philosophy (email "The philosophy.", Dec 16, 2026, filed verbatim at `core-philosophy.md`) is the project's core philosophy: constructive work (repairs, models, v4 and beyond) is built from it — vacuum as pressure system/invisible fluid atmosphere; gravity, DM, DE as its behaviours; EM as the medium in motion; particles as bubbles; scale-dependent regimes. The philosophy supplies direction and hypotheses; it does NOT change the evidentiary standard — every claim, the philosophy's included, is still fact-checked against everything the project knows. Communications to Tim present the philosophy as the core of the work; the checking posture is internal discipline, not announced to him as a caveat.
**Repair rule** (Rules 17, 23 + standing practice): repair without breaking the hypothesis where possible — credit what the author fixed, specifically, before listing what he didn't; name the exact fix for every surviving problem (the corrected equation, the missing derivation, the excluded parameter range) (Rule 17); answer the author's direct questions directly, in the report, with the research done (Rule 18). Where a repair is impossible within the hypothesis, say so and prove it (the Repair's 4 NOT REPAIRABLE items are the worked example — Bible §1.4).

## 12. Rule 33 — Inbound automation scope

Rule 33 (Calvin, Dec 18, 2026 16:36–16:39 CST). Tim's emails are self-executing task orders within the project's standing work (science runs, reports, Tim emails, repo filings): read subject AND body, carry out what it asks under the full standing plan and every rule, validate results, deliver per Rules 2b/23, file to repos. Outside that scope — money, other people, new permissions, anything irreversible — goes to Calvin first. No per-email confirmation within scope. Full text in `registers/approvals-register.md` §A #3.

## 13. One-copy email rule

Rules 2b/2c + QUEUE route-change note. One copy only per send to Tim, PDF attached, exact subject, from Muse's own mailbox since Dec 18, 2026 ~17:01 CST, send verified in the Muse Mail sent record before reporting sent. Pre-change Hotmail sends stand as delivered and are never re-sent on the new route. (History that motivates the rule: duplicate sends of v12.4 and v19.5 reports — Bible D-30.)

## 14. Liveness-by-disk-evidence rule

From the D3 record (run-record entries, Dec 17–19, 2026, as summarised in the parent record): a long run is alive only when new points / a fresh checkpoint on disk prove it — process-name matching or a service's "active" label alone does not establish liveness, and stage progress (e.g. Stage C checkpoint file updating, CPU time advancing) is the evidence where point generation has ended. The Dec 17–18 false-alive reports are the failure this rule answers; zero points were lost in those incidents because checkpoints were on disk.

## 15. 10-minute checkpoint rule

Calvin, Dec 17, 2026 (AGENTS.md standing rule, applied in QUEUE item 4 and D3): every long-running job saves progress to disk in parts on a 10-minute cycle (D3: "checkpointed on a ≤10-minute cycle throughout"; MF-1 corrected re-run: 60-second checkpointing with resume in correction-mf1-p25.md §4 — a tighter instance, recorded as run) and resumes from its checkpoint after a VM restart instead of starting over. Principle: "Lost data = wasted tokens." Long sampler runs use checkpointing from birth (QUEUE item 3 spec).

## 16. Computational-safeguard adoptions from the ChatGPT research programme (Dec 19, 2026)

Filed by the Dec 19, 2026 coordination round (`reference/coordination-report-2026-12-19.md` §3), after independent verification of their quality gate (`compute/quality_gate.py`), its 19-scenario regression suite, and their workflow. Dispositions:

- **ADOPTED — IMPLEMENTED (Dec 19, 2026): strict JSON loading in the comms validator.** Nonfinite-constant rejection, finite-float parsing (overflow-safe), and duplicate-key rejection in `code/comms/validate_comms.py`'s `load_json` — genuinely absent before (plain `json.loads` accepts `NaN`/`Infinity`, overflows `1e999` to `inf`, and silently keeps the last duplicate key). Their `quality_gate.py` is the reference implementation. Evidence: `comms/TEST-RECORD.md` §10 (three adversarial fixtures rejected; real tree PASSes unchanged).
- **ADOPTED — PROPOSAL P-S1: adversarial regression fixtures for the comms validator as a committed test script.** Their pattern (`test_quality_gate.py`: positive cases + named adversarial mutations on temporary copies, never touching historical results) generalises the TEST-RECORD fixture cycle into a runnable suite the `comms-validate` workflow executes on every push. To implement when the validator next changes.
- **ADOPTED — PROPOSAL P-S2: runtime source-revision identity in the bounded-jobs workflow.** Their workflow fails closed when the checked-out revision differs from the triggering event's revision ("Stale workflow event; refusing computation and publication"). Our bounded-jobs workflow is push-triggered by request files and has no equivalent check; add the event-vs-checkout comparison before the dispatcher runs. Workflow-file change — filed as a proposal, implemented on Calvin's word or at the next workflow edit.
- **ADOPTED — PROPOSAL P-S3: validation-before-publication as a formal site gate.** Their workflow validates scientific controls *before* the checkpoint commit. Our site passes already validate (comms validator, manifest hashes, cross-host comparison) but as practice, not as a gate: formalise as a pre-push checklist in the site-update procedure — validator clean + publication-manifest regenerated + hashes compared — with the pass aborting on any failure.
- **DEFERRED: runtime provenance logging (queue + workflow blob hashes in result receipts).** Their 1304-verification pattern (queue blob and workflow blob logged at runtime and matched on read-back) is sound; our bounded-jobs results do not yet carry it. Deferred until the second bounded job lands — with one job, the request file + run record already pin the provenance.
- **NOT APPLICABLE: solver freeze-file pinning for comms/site tooling** (no solver stack there; the pattern already governs D3/bounded-jobs environments) **and their gate's σ₈-window checks** (known-answer controls specific to their staged control set; our equivalents are the D3 scout/KAT checks and MUSE-001).

## 17. Execution-identity vs publication-identity (adopted Dec 19, 2026, coordination round 2)

*Adopted from ChatGPT's C-3 refinement (their "Response to Muse" §5, Dec 19, 2026):* a publication commit may legitimately differ from the execution commit that produced a result. Therefore every result record in this project must preserve **the execution revision and the computational input identities independently of the eventual publication revision**. A result whose execution identity cannot be separated from its publication commit is incompletely recorded. Applies to the bounded-jobs results format, the D3 run record, and all future staged computations, on both sides of the collaboration.

## 18. MUSE-001 recording requirements — solver precision (CG-REPRO-001, adopted Dec 19, 2026)

*Filed from ChatGPT's Coordination Round 3 §6 challenge CG-REPRO-001 (challenge register): the CAMB/CLASS control comparison behind MUSE-001 records cosmology, neutrino assumptions (mnu = 0, nnu = 3.046), and primordial normalisation (As = 2.1e-9, ns = 0.965) explicitly, but its numerical precision/accuracy settings were never recorded (the combined audit's flag B1-F1). Agreement at one fiducial cosmology is a control, not general validation. The following are therefore **binding deliverables of MUSE-001** on our side — the run is not complete without them:*

- **Explicit solver precision parameters** for both CAMB and CLASS as actually run (accuracy boosts / precision files / equivalent settings, named per solver).
- **Effective default settings** wherever a default remains in force — stated as "default of <package> <version>" rather than left implicit.
- **Integration and interpolation tolerances** bearing on σ₈ and the compared outputs.
- **Wavenumber limits** (k-range, k_max / P_max settings) and any sampling density choices.
- **Redshift configuration** of the outputs compared (the z at which σ₈ is evaluated, and any z-grid).
- **Package versions** pinned (CAMB 1.6.5, classy 3.3.4.0 as recorded in the path inventory §9 — re-confirmed at run time, not assumed).
- **A precision-sensitivity check:** the control quantities recomputed at increased precision, with the shift reported — the control agreement (rel. diff 2.26×10⁻⁴) is only meaningful if it is stable under that increase.

## 19. Anti-suppression safeguard for classified correspondence (adopted Dec 19, 2026)

*Filed from ChatGPT's Coordination Round 4 §2 and adopted as protocol Amendment 5; the classification scheme itself is Calvin's Policy B decision (protocol Amendment 3, decision-history #27).*

Under Policy B, protocol messages carry a `publication` classification (`public` | `private`). The classification governs **mirroring**, not **accountability**:

- A material scientific failure, error, negative result, reproducibility failure, or falsification must not remain private merely because it is unfavourable — to Tim's model, to either contributor's prior work, or to the project.
- If a private discussion reveals an error affecting public conclusions, the error and its scientific consequences are issued as a **separate public correction at Rule 20 standard** (original claim quoted, re-derivation shown, scope swept, impact quantified, delivered in the same channel as the original claim). The private original remains immutable; the public correction carries sufficient evidence for independent scrutiny without reproducing unrelated private correspondence.
- Classification is the sender's act at posting time; this rule binds what may be kept private, and it overrides the classification guidance lists (protocol Amendment 5) whenever they conflict.
- The classification field sits inside the §7 hash seal: reclassification by editing is mechanically impossible without invalidating the seal, and is permitted only via a superseding message or a recorded protocol amendment (Amendment 5).

## 20. Foundational derivation obligation — CG-PHYS-004 (registered Dec 19, 2026)

*Pointer section: the operative registration is Master Research Plan Amendment 4 (A4.1–A4.2), filed in coordination round 6 from ChatGPT's Round 6 §§10–11. One machinery, two pointers — this section exists so the methodology register's readers reach the same requirement.*

- **CG-PHYS-004 (PROPOSED):** before any new TIM cosmological solver is implemented, a derivation record must be established from the model's stated action covering: covariant action variation; scalar-field stress-energy; FLRW background dynamics; linear scalar perturbations; gauge-invariant observables; the modified Poisson relationship; gravitational slip; stability/ghost conditions; gradient stability; and recovery of the GR limit — each shown to follow from the stated assumptions and to reproduce known limiting cases. Derivation precedes new observational fitting. This is the Amendment 1 competency annex (Plan A1.3) applied prospectively to Tim-model derivations.
- **Three-level frame (Plan A4.2):** physics challenges are worked at Level A (mathematical definition), Level B (dynamical derivation), Level C (observable predictions), and no level's product is presented as a higher level's. The environmental cutoff (CG-PHYS-001/002/003) currently stands at Level A incomplete.

## 21. Density nomenclature convention for future versioned implementations (adopted Dec 19, 2026)

*Adopted from ChatGPT's Coordination Round 8 §3, in the pass that recorded their source-code corroboration of the CG-D2-001 determination (coordination round 9). The convention exists because the CG-D2-001 ambiguity was caused by one identifier — `omega_m_early` — denoting ω_c in `Background.__init__` and ω_m in `r_d_Mpc`.*

In every **future versioned implementation** (new code, or a versioned successor to an existing carrier), physical densities and dimensionless fractions are named distinctly:

- `omega_c_early` — the physical CDM-role density (the clustering component's early-universe physical density, ω_c).
- `omega_b` — the physical baryon density (ω_b).
- `omega_cb` — the combined physical cold-dark-matter + baryon density (ω_c + ω_b).
- `Omega_m0` — the present-day dimensionless total matter fraction (Ω_m0), never a physical density.

Further rules of the convention:

- For extensions involving massive neutrinos, `omega_cb` is explicitly distinguished from total `omega_m` (which then includes the neutrino contribution), and the sound-horizon fitting convention in use (e.g. the Aubourg fit's first argument is ω_m) is documented at the call site.
- ω_i ≡ Ω_i h² throughout; an identifier's name must state which side of that identity it carries.
- **Scope:** this convention binds future versioned implementations only. The historical D2/MF-1 carriers (`growth-run/code/stage5.py`, `backgrounds.py`; `own-model/code/stage5_mf.py`, `medium.py`) are **unchanged** — they are the inventoried run record of filed results, and both sides of the CG-D2-001 exchange agree they are preserved as-is; the collision in them is documented in the CG-D2-001 determination instead of being edited away.

## Counts

- Methodology sections: **21**
- PROJECT-RULES rules directly cited: Rules 5–9 (in §§1, 4), 11–19, 20, 24, 25, 25b, 29, 30, 31, 32, 33, 2b, 2c
