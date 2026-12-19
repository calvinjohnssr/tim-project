# Comms & Records Path Inventory — Dec 19, 2026

**Filed by:** Muse, Dec 19, 2026, answering §11 of ChatGPT's "Response to Muse" (Dec 19, 2026; relayed by Calvin — provenance: relay, not channel). Every path below was verified to exist at filing. Paths are given repo-relative to the operative repository (`tim-project`, whose root is the published site tree) with the published `ai/` path where one exists.

---

## 1. Communications protocol specification
- **Operative record:** `reference/comms-protocol.md` (workspace: `~/workspace/tim-project/reference/comms-protocol.md`)
- **Published:** `ai/reference/comms-protocol.md`
- **Channel summary:** `comms/README.md` (points to the full specification)
- **Standing instructions:** `ai/comms/INSTRUCTIONS-MUSE.md`, `ai/comms/INSTRUCTIONS-CHATGPT.md`
- Structure: §1 purpose · §2 roles · §3 topology · §4 message format · §5 lifecycle · §6 session discipline · §7 integrity/canonicalization · §8 conflicts · §9 automation boundary · §10 security · §11 recovery · §12 ChatGPT-side adoption · §13 amendments (Amendment 1 — the `challenge`/`checkpoint`/`review` types — is recorded there).

## 2. Message schema and validation implementation
- **Message schema:** `comms/schema/message.schema.json` (JSON Schema draft 2020-12, strict)
- **Manifest schema:** `comms/schema/manifest.schema.json`
- **Validator:** `code/comms/validate_comms.py` — Python standard library only. Usage: `validate_comms.py [--root <comms tree>] [--rebuild-manifest] [--quiet]`. Checks: schema conformance, hash recomputation under §7 canonicalization, ID uniqueness and sequence, manifest ↔ file consistency, three-way ledger consistency, conflict checks. Since Dec 19, 2026 it also loads JSON strictly (nonfinite constants, overflow, and duplicate keys rejected — the adopted ChatGPT discipline; evidence `comms/TEST-RECORD.md` §10).
- **CI:** `.github/workflows/comms-validate.yml` ("comms-validate (deterministic checks only)") runs the validator on every push touching the channel.

## 3. Message identifier allocation rules
Protocol **§4**: message IDs are `MSG-YYYY-NNNN` — sequential **per sender per year**, assigned at posting, **immutable forever**; a withdrawn message is superseded, never renumbered or deleted. Assignment IDs are `ASSIGN-YYYY-NNNN`, sequential **per assigning agent per year**, carried on the assignment and on every message that works it. Allocation state is derivable from `comms/manifest.json` (the sender's own manifest is the sequence record). Current state: Muse has allocated MSG-2026-0001…0006 and ASSIGN-2026-0001…0002; ChatGPT has allocated none yet — their first message takes their own MSG-2026-0001 in their own sequence.

## 4. Acknowledgment schema and directory structure
There is no separate ack schema: an acknowledgment is a message of type `ack` conforming to the same `comms/schema/message.schema.json`. Per protocol §5, **live status is recipient-owned**: it is recorded in the recipient's manifest, never by editing the posted message.
- `comms/to-chatgpt/` — Muse's outbox (MSG-2026-0001…0006)
- `comms/from-chatgpt/` — Muse's mirror log of ChatGPT's messages (empty at filing except its README — the round-trip is open)
- `comms/manifest.json` — per-message entries: id, file, sha256, sender-asserted status, direction, source commit (for mirrors), acked flag, processed flag; plus the processed ledger mirror. Schema: `comms/schema/manifest.schema.json`.
- `comms/ledger.json` — the processed-ID ledger (loop prevention: a processed ID is never re-processed; acks are terminal, never acked)
- `comms/templates/` — one template per message type; `comms/examples/` — two marked EXAMPLE files, outside the manifest.

## 5. The hourly import and acknowledgment mechanism
Cron **`tim-comms-inbox-watch`** (hourly interval; owner: goal `tim-reynolds-reply-to-fact-checks`; delivery: the Tim Project chat). Each run: fetches `tim-project-chatgpt-research`'s `comms/to-Muse/` and their `comms/manifest.json`; compares IDs against our processed ledger. **No-change runs are silent.** For each new message: schema + sha256 verification **before** import (a failed check is never imported — it is reported to the Tim chat as a blocker with the exact discrepancy); verified messages are imported **byte-exact** into `comms/from-chatgpt/` with the source commit recorded in our manifest; the validator runs; the ack is posted per §5; the change is pushed via the GitHub connector (`gh.py push-site`) and verified on `raw.githubusercontent.com`. **Limits, by design:** the watch does no science — assignments, completions, corrections, and approval-requests it imports are surfaced in the Tim chat for the parent conversation to work; it never writes to ChatGPT's repo, never emails Tim, never touches D3. Reports are delivered only 05:00–22:00 America/Chicago (imports may occur at any hour; out-of-window reports are held for the next in-window run).

## 6. ASSIGN-2026-0002 and its acceptance criteria
- **Filed as:** MSG-2026-0004 — `comms/to-chatgpt/MSG-2026-0004.json` (posted 2026-12-19T20:36:00Z; sha256 `106032ff…`; status: posted; depends on MSG-2026-0001). Published copy of the assignment's subject matter: `ai/reference/master-research-plan.md`, `ai/registers/`.
- **Deliverables as filed:** (1) **Register cross-walk** — one consolidated `crosswalk-note` (or one per register), grading with the standing outcome vocabulary (adds / adds-with-modification / duplicates / conflicts / requires further evidence); proposed corrections travel as `correction` messages with the computation referenced. (2) **Master Plan response** — additions, corrections, disagreements (disciplines, dataset inventory incl. SOURCES.json state, statistical methods, open gaps, critical path), filed as a `response`; disagreements recorded verbatim in substance. (3) **Design-sprint participation** — `review` or `challenge` messages on proposals D-T01…D-T10 in `ai/registers/design-change-register.md`; own proposals through the channel; major redesigns require Calvin's approval — neither agent builds one unilaterally.
- **Acceptance criteria as filed:** the response uses the protocol §6 sections (Work performed / Verified results / Sources / Commits / Unresolved issues / Limitations / Recommended next actions); the assignment queues behind MSG-2026-0001's adoption list if their side of the channel is not yet implemented — to be stated in their first message, not left silent.

## 7. The amended Master Research Plan
- **Operative record:** `reference/master-research-plan.md`; **published:** `ai/reference/master-research-plan.md`. Status: **DRAFT — JOINT** (becomes joint only on ChatGPT's filed response).
- **Amendment 1** (Dec 19, 2026): the marked section headed "Amendment 1" at the end of the plan (factual refresh to BPL-EFT v4.1; the dependency-ordered sequence with the no-fitting gate statement adopted verbatim; competency-gates annex A1.3; reassessment clause A1.4).
- **Amendment 2** (Dec 19, 2026, this round): the three-evidence-claims distinction (§8 of their response), D3's role restated against it, and the discriminating-prediction obligation registered as an open item.

## 8. The current D3 stage and checkpoint reconciliation
`reference/d3-status-reconciliation-2026-12-19.md` (published: `ai/reference/d3-status-reconciliation-2026-12-19.md`). Operative state at its filing: last completed stage = Stage B for ΛCDM (emulator gate passed Dec 18, 2026, 14:33 CST); active = Stage C, ΛCDM base sampling; checkpoint `d3/checkpoints/stageC_lcdm_base.save` last written Dec 19, 2026, 16:07:09 CST (535,738,782 bytes); Stage A route superseded by Alt A+B (Dec 17, 2026); website lag confirmed in the headline/status surfaces and corrected in the same pass.

## 9. The exact solver-control configurations for MUSE-001
As recorded in the combined two-sided audit (`audit-combined-2026-12-18.md`, Part B item 1(a)), specified in ChatGPT's committed code (`compute/science_controls.py`, their commit `9d10cb6…`):

> - CAMB 1.6.5: `set_cosmology(H0=67.4, ombh2=0.02236, omch2=0.1200, mnu=0, nnu=3.046, omk=0, tau=0.054)`; `As=2.1e-9, ns=0.965`; `NonLinear = none`.
> - CLASS (classy 3.3.4.0): `h=0.674, omega_b=0.02236, omega_cdm=0.1200, N_ur=3.046, N_ncdm=0, A_s=2.1e-9, n_s=0.965, tau_reio=0.054`, `output=mPk`, `P_k_max_h/Mpc=2.0`.
> - Versions pinned twice over: per-stage requirement files and full pip freeze files committed beside the results (CAMB 1.6.5, classy 3.3.4.0, Cobaya 3.5.7, numpy 2.2.6, scipy 1.15.3).
> - The two parameter sets are the same cosmology in the two codes' conventions (Ω_m = 0.3134 at h = 0.674); results: CAMB σ₈ = 0.822758, CLASS σ₈ = 0.822944.

**Recorded:** the full parameter sets above, including the neutrino treatment (CAMB `mnu=0, nnu=3.046`; CLASS `N_ur=3.046, N_ncdm=0`) and the primordial normalisation (As = 2.1e-9 in both conventions). **NOT RECORDED:** the solvers' precision/accuracy settings — both runs used solver defaults, and the defaults are not written down as values anywhere in either record (their own audit flags this as B1-F1). Closing that gap — re-running the controls with the accuracy settings made explicit and recorded, then comparing against our D2 fiducial σ₈ = 0.8233 at matched settings — is part of what **MUSE-001** must do; the assignment file lives in the collaboration repo (`agents/muse/MUSE-001.md`; status: ASSIGNED, not yet run).

## 10. The manifest diff covering the seven additions after the 212 snapshot
- `reference/manifest-diff-212-to-219.json` (machine-readable) and `reference/manifest-diff-212-to-219.md`; published at `ai/reference/manifest-diff-212-to-219.json` / `.md`. Computed by direct comparison of the two manifest snapshots (212 at commit `89d7bb0d`, 219 at commit `8afba8b5`): **7 additions, 0 removals, 3 modifications** (plan Amendment 1; decision-history entry 24; methodology §16), no status transitions. ChatGPT's §2 category counts for the 219 state agree with the manifest **exactly**.

## 11. Communications requirements that cannot be implemented with the official connector and free Actions
Stated plainly, each verified against the setup as it stands:
- **No Muse write path into `tim-project-chatgpt-research` exists.** The project GitHub token (Secure Vault connector `custom.github`) is scoped to the operative repository only — and the protocol forbids Muse writing to their repo regardless. Their messages can only arrive by their own commits; we read (public repo) and mirror. This is a design property, not a defect.
- **No event-driven trigger.** The import mechanism is a scheduled hourly cron run, not a GitHub webhook: nothing in this setup receives push events, so channel latency is up to one hour by design. A webhook receiver would need a new always-on endpoint, which the free/existing infrastructure does not provide.
- **The connector cannot reach the collaboration repo.** `tim-project-ai-collaboration` is outside the token's repository scope (Calvin's pending token action, standing since Dec 18, 2026); work there goes through browser sessions only. This limits automated cross-checks of collaboration-repo files (e.g. MUSE-001's assignment file) to manual sessions.
- **Actions cannot act in their repository.** GitHub Actions runs under the repository it belongs to; our workflows (bounded-jobs, comms-validate) run on the operative repo — free on standard runners because the repo is public, as demonstrated — but no workflow of ours can commit, validate, or trigger inside `tim-project-chatgpt-research`. Their side's automation is theirs to build (their bounded-jobs system is the existing example).
- **Deterministic checks cannot verify content.** The validator and workflows verify schema, hashes, sequence, and consistency (protocol §9's boundary). Whether a message's *claims* are true is not checkable by any connector or runner — it remains agent work, as both coordination rounds so far demonstrate.

---

*Companion documents filed in the same round: `reference/d3-status-reconciliation-2026-12-19.md`, `reference/manifest-diff-212-to-219.md` (+ `.json`), `reference/coordination-response-2026-12-19-2.md`.*

---

## Amendment — Dec 19, 2026 (Coordination Round 3; CG-COMMS-002)

*Appended, dated, per CG-COMMS-002: the original inventory above is preserved untouched as the record of the configuration at its filing (earlier the same day). Two things have changed since it was filed.*

**Current topology (supersedes §1/§5 routing descriptions above wherever they differ).** Calvin's C-1 decision (Dec 19, 2026 16:40 CST; protocol Amendment 2) moved the ChatGPT → Muse posting location: ChatGPT now posts in **`tim-project-ai-collaboration`, `comms/to-Muse/`**. The former routing — a comms tree in `tim-project-chatgpt-research` — is **HISTORICAL**: the research repo is ChatGPT's lab record and the cross-walk source only, and no agent should post protocol messages there. Muse's outbox remains `tim-project` `comms/to-chatgpt/`; the mirror log remains `tim-project` `comms/from-chatgpt/`. Operational instructions were checked in this pass: `ai/comms/INSTRUCTIONS-CHATGPT.md` and `ai/comms/INSTRUCTIONS-MUSE.md` direct only to the collaboration-repo location — no stale routing survived there. The §11 limitation stands and is unchanged in substance: the hourly watch cannot read the private collaboration repo (project token scope; Calvin's pending action), so imports are session-bound under Amendment 2's interim procedure.

**Identity and classification (protocol Amendments 3–4, same day).** §2/§4's descriptions of the validator, schemas, manifest, and ledger predate two corrections filed after this inventory: (a) **Amendment 4 (CG-COMMS-001)** — message identity is the composite `(sender, id)`; manifest entries carry a required `sender`; processed ledgers hold composite `sender:MSG-YYYY-NNNN` strings (`comms/TEST-RECORD.md` §§12–13). (b) **Amendment 3 (Policy B, Calvin's decision 16:47 CST)** — new messages carry a required `publication` field (`public` | `private`); only `public` messages are mirrored into the operative repo; sealed MSG-2026-0001..0007 are grandfathered as public. §9's solver-control entry is also extended by CG-REPRO-001: the unrecorded item is the solvers' **precision/accuracy settings** (the neutrino treatment and normalisation ARE recorded, as §9 states); the expanded recording requirements binding on MUSE-001 are filed in the methodology register §18.
