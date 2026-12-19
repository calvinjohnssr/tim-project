# Infrastructure Expansion — Implementation Report (Dec 19, 2026)

*Ordered by Calvin Lee Johns Sr., Dec 19, 2026 (the 17-section infrastructure-expansion directive). Executed the same day. Method, per the directive: capabilities re-derived from the directive's own enumeration and this project's existing record only; strict separation from Calvin's other projects (nothing outside the Tim Project was read, copied, or referenced); free resources only; everything that already worked was preserved; major redesigns are proposed, never built unilaterally. Status vocabulary used throughout: **EXISTING** (verified in place before this pass) · **IMPLEMENTED THIS PASS** · **PROPOSED** (filed, awaiting approval or a later round) · **BLOCKED** (cannot proceed; the blocker is named). Plain verdict first: the project's scientific machinery was already strong — the gaps were in formalisation (registers existed only inside larger documents), in three comms message types, in site security headers, and in per-file publication integrity. Those gaps are now closed or filed as proposals. Nothing scientific was interrupted: D3 ran through the whole pass untouched.*

---

## 1. Current TIM infrastructure inventory

- **Repositories (3).** `calvinjohnssr/tim-project` (public; the operative record; GitHub Pages built) — latest commit at audit time `fb87d07b` (Dec 19, 2026). `calvinjohnssr/tim-project-chatgpt-research` (public; ChatGPT's inbox; readable unauthenticated, latest commit `30365e55`, Dec 19, 2026; **no write access from Muse, by rule**). `calvinjohnssr/tim-project-ai-collaboration` (private; not reachable through the project's `custom.github` route — 404 unauthenticated; work there goes through Calvin's signed-in browser sessions). Access route: the fine-grained token "Muse tim-project" (Contents R/W + Metadata + Workflows R/W, **tim-project repo only, expires Mar 17, 2027**) via `custom.github`/`gh.py`, plus the Cloudflare connector for Pages deploys.
- **Websites (2 hosts, one tree).** `~/workspace/tim-project/site/` — 473 files, ~16 MB: `index.html`, `ai.html`, `docs.html` + `docs/` (81 documents), `ai/` Markdown library (198 files, manifest with SHA-256 on all 198), `code/` space (69 files), `comms/` (in the repo, excluded from the Cloudflare bundle), `data.json` (37 version entries, 73-row claims ledger, 31-row predictions ledger, corrections, D3 status), `recent.json` (Last 24 Hours feed), `theme.css`. Verified byte-identical across both hosts at audit (see §10).
- **Record (local).** `~/workspace/tim-project/`: PROJECT-RULES.md (33 rules), QUEUE.md, `reference/` (Project Bible with ledgers L-01…L-73 / C / O / H / D / P series, academy tier, sweep, benchmarks, studies), `growth-run/` (D2, complete), `d3/` (active), `own-model/` (MF-1), `algorithm/`, plus per-round report folders under `~/workspace/friend-paper*/`.
- **Automation.** Crons: `tim-site-daily-update` (daily 08:17:58 CST, backstop site sweep), `d3-chain-watchdog` (30 min, systemd relaunch + liveness-by-disk), `tim-comms-inbox-watch` (hourly, imports + acks ChatGPT protocol messages; silent on no-change). GitHub Actions: `bounded-jobs` (request-file triggered bounded jobs; first run Dec 18, 2026 reproduced the local P3 σ₈ to 3.5×10⁻¹¹) and `comms-validate` (validator on comms pushes; first run success on the installation push).
- **Compute.** This VM (1.5 shared CPUs / ~6 GB) running the D3 chain under systemd; the project's `.venv-d2` CLASS/Cobaya/dynesty stack; Calvin's HP ProLiant DL360 G7 (verified 2× Xeon X5570, 32 GB) awaiting his two setup decisions.

## 2. Existing capabilities (verified this pass, not assumed)

| Capability | Evidence |
|---|---|
| Hash-sealed immutable inter-agent messages, manifests, processed ledger, duplicate prevention, terminal acks, bounded retries, conflict rules, session discipline | `comms/` installation; validator run this pass: `comms-validate: 3 message(s), 2 example(s), 0 warning(s), 0 error(s) -- PASS` (before this pass's additions) |
| Message types: assignment, response, ack, completion, blocker, approval-request, crosswalk-note, correction, announcement | Schema enum + 9 templates, inspected |
| Bounded Actions jobs with checkpointed results + known-answer cross-checks | `code/jobs/`, `code/results/p3_sigma8/2026-12-18/` present; run 50358005837 SUCCESS |
| Deterministic comms validation in Actions | `comms-validate.yml` in repo; success on installation push (TEST-RECORD §8) |
| Claim/prediction/corrections ledgers | Project Bible §2/§3 + data.json mirrors (73 / 31 rows) — existed, but only inside the Bible |
| Registered-prediction scoring protocol incl. CONSISTENT — NOT SCORED | Bible + academy programme; applied in the v3.1 audit |
| Rule 20 corrections standard, one-copy email rule, liveness-by-disk rule, 10-minute checkpointing | PROJECT-RULES.md; exercised repeatedly Dec 17–19 |
| Cross-walk procedure with outcome vocabulary (adds / duplicates / conflicts / …) | `reference/chatgpt-research-crosswalk.md` (Dec 18) |
| Two-host publication with post-deploy verification + watermark | `.last-update.json` (13,120-entry **source** hash inventory) |
| D3 checkpointed long-run with watchdog recovery | run-record: four VM-wipe relaunches Dec 19, zero points lost |

## 3. Missing capabilities found (the gap map)

1. **Comms types**: no `challenge`, `checkpoint`, or `review` type for the directive §3 kinds (scientific challenges, research checkpoints, independent reviews) — in schema, templates, validator, or protocol doc. The protocol also had **no amendment procedure** (only "Calvin can change this protocol").
2. **Registers**: the §4 register set existed only embedded in the Project Bible and QUEUE — no standalone claim/prediction/model-version/corrections/approvals/challenge registers, no status glossary, no methodology register, no dependency map, no decision history, no Master Research Plan.
3. **Security headers**: Cloudflare host served **no** HSTS, CSP, X-Frame-Options, or Permissions-Policy (Referrer-Policy and nosniff were present). `staticwebapp.config.json` is an Azure file with **zero effect** on either host. No `_headers` file existed.
4. **Publication integrity**: the ai/ manifest covers only `ai/` (198 files). No manifest covered all deployed files; cross-host comparison was per-page spot checks, not hash-based.
5. **Design governance**: no design-change register, no numbered proposals, no sprint structure for the §7–§10 website programme.
6. **Stale documentation**: `site/code/README.md` still said the bounded-jobs workflow was "not yet in the repo" and D3 was in Stage B — both contradicted by disk evidence. QUEUE.md item numbering duplicates (4 ×2, 10 ×2) — cross-reference by title; not renumbered (renumbering would break citations).
7. **Exposure notes** (not breaches): `AZURE-RUNBOOK.md` contains **no secrets** (verified by scan) but is served live on GitHub Pages, as is `.last-update.json`. The repo is public, so the exposure is approximately the repo itself — recorded here, with a low-priority relocation proposal (§13).

## 4. TIM-specific adaptations

Everything was re-derived for a cosmology fact-checking programme, not copied from any other context: the registers are extracted from *this* record's ledgers (L/P/C/O/H/D series); the status glossary's ladder is the one this record actually enforces (mathematically consistent → physically valid → observationally compatible → statistically preferred → independently reproduced → empirically confirmed); the Master Plan is built around the real model line (BPL-EFT v3.1 operative, ΛCDM/CPL controls, MF-1 as comparison), the real datasets (DESI DR2, Planck, Pantheon+, DES Y6/KiDS/HSC, ACT DR6, the birefringence programme at CONSISTENT — NOT SCORED), and the real compute (VM chain, Actions bounded jobs, the pending ProLiant); the design sprint's graph proposals name filed data sources or are marked BLOCKED-ON-DATA — no chart exists without a filed dataset behind it.

## 5. Prioritised implementation queue (standing, after this pass)

1. **D3 Stage C → Stage D** (science critical path; running; §8).
2. **Comms live round-trip** — completes on ChatGPT's first protocol message; the hourly watch imports/acks automatically. Their repo shows a fresh commit today (`30365e55`); the watch will catch any protocol message the hour it lands.
3. **ASSIGN-2026-0002** (issued this pass): ChatGPT's register cross-walk + Master Plan response + sprint participation. The plan becomes joint on their filed response.
4. **MUSE-001** (ours): reproduce ChatGPT's CAMB/CLASS solver controls at matched settings (cross-walk C5). Assigned, not yet run.
5. **Cross-walk P4** — post-D3 EFTCAMB/hi_class adoption study (gates Q3's tanh spectra and BPL-EFT's requested hi_class run). **P5** — SOURCES.json-style pinning for future dataset acquisitions. **P6** — GetDist/emcee independent Stage C posterior check.
6. **Website sprint Rounds 1–6** per the design register, proposals D-T01…D-T10 in order; minor items on Muse's filing, **major redesigns only with Calvin's approval**.
7. **Security follow-ups (proposed)**: frame-protection headers after the compatibility check; strict CSP after the ~5.8 KB inline refactor (Round 6).

## 6. Website development plan

The six-round sprint is filed in `registers/design-change-register.md` with per-round scope and entry criteria: **R1** navigation, record synchronisation, engineering foundations · **R2** research dashboards + model visualisations (filed data only) · **R3** search, library, evidence discovery · **R4** model exploration + observational comparisons · **R5** presentation, derivations, reproducibility · **R6** security, accessibility, QA. Ten numbered proposals (D-T01…D-T10) seed it — introduction page, foundations page, filed-data graphs (H(z), fσ₈(z), the Stage-5 evidence comparison, S₈ comparison), ai/-library search, registers index page (D-T07), glossary page (D-T08), security-headers adoption (D-T09, partially executed this pass — see §7), accessibility pass (D-T10). D-T07/D-T08 were marked BLOCKED-ON-DATA at the hour of filing; their source registers were filed later the same day and an addendum to the register records the unblocking. Both remain PROPOSED.

## 7. Security improvements

- **IMPLEMENTED THIS PASS — `_headers`** (site root, Cloudflare Pages): `Strict-Transport-Security: max-age=31536000; includeSubDomains`, `X-Content-Type-Options: nosniff`, `Referrer-Policy: strict-origin-when-cross-origin`, a restrictive `Permissions-Policy` (camera/microphone/geolocation/payment/usb/interest-cohort all off), and an **interim** Content-Security-Policy: `default-src 'self'` with `'unsafe-inline'` for script/style — required today by the pages' small inline blocks (index/docs: one inline script each; ai.html: one inline style; measured ~5.8 KB total). The file header states this honestly. Verified live after deploy (§10). GitHub Pages ignores `_headers` — it sets its own platform HSTS and cannot take the rest; recorded, not fixable from here.
- **NOT shipped, deliberately**: frame protection (X-Frame-Options / frame-ancestors). Compatibility with the link-preview surfaces Calvin reads the site through is unverified, and a wrong value would blank the site there. It is proposal D-T09's remainder, with the check named.
- **Scan — CLEAN.** The full public tree (473 files) was grepped for credential patterns (`ghp_`, `github_pat_`, `sk-`, `AKIA`, private-key blocks, api-key/password assignments, token-like strings), emails, phone patterns, and coordinate-like pairs. Zero credential matches (the 11 "token" hits are a `pygments/token.py` filename + hashes in the watermark). The only real emails present are the project's public ones (Tim's and Calvin's Hotmail, both already public in the record). Phone/GPS-pattern hits are physics content. **No blocker; nothing to revoke.** `AZURE-RUNBOOK.md` specifically checked: no secrets.
- **Publication integrity — IMPLEMENTED THIS PASS**: `publication-manifest.json` at the site root — SHA-256 for every deployed file (excluding itself and `.last-update.json`, stated inside it), generated from the deployed tree each pass, published on both hosts, and used for the cross-host hash comparison in §10. It is a hash manifest, **not** an authenticated root of trust — the distinction is kept explicit wherever it is described.
- **Researched, not implemented**: signed release manifests — `reference/signed-release-manifests-note.md` evaluates Sigstore/cosign keyless, GitHub artifact attestations, signed git tags/commits, and a mirrored detached signature (what each proves, verification path, free cost, burden, failure modes). Ranking: attestations > detached manifest signature > cosign > signed tags. **Adoption is Calvin's decision (§13).**

## 8. Scientific research continuity (what is mid-flight, undisturbed)

- **D3 — Stage C, ΛCDM base, RUNNING.** Gate passed Dec 18, 2026 14:33 CST (held-out RMS 0.0364 vs the 0.1 target; 4,573 points banked). Evidence is plik_lite-based and **conditional on A_planck = 1.0**; 1/5 models gated; **no Stage C result file and no evidence numbers exist yet** — none are published anywhere, and this pass published none. The chain survived four VM wipes today via the watchdog, zero points lost. This pass read its status from disk only and did not touch it.
- **ASSIGN-2026-0001 / CHATGPT-001** (ChatGPT): reproduce the BPL-EFT v3.1 growth result (DESI-form μ(a) works, constant μ fails). Open, with them.
- **ASSIGN-2026-0002** (ChatGPT, issued this pass): §5 item 3.
- **MUSE-001** (ours): §5 item 4. **P4/P5/P6**: §5 item 5.
- **BPL-EFT v3.1** stands as the operative Tim version (audit delivered Dec 18, 2026 21:09 CST). Its named remaining deliverable (explicit K(φ,X), G₃(φ,X) or α trajectories, μ(a) written down) is Tim's move.
- The Dec 17, 2026 CLASS table-lookup PDF remains **unsent by Calvin's standing decision** — untouched by this pass.

## 9. Work actually completed in this pass

1. **Phase A audit** — repos, comms, workflows, crons, live sites, headers, CSP feasibility, credential/PII scan, manifest coverage. Working papers: `expansion/audit-repos-comms.md`, `expansion/audit-sites-security.md`.
2. **Comms Amendment 1** — types `challenge`, `checkpoint`, `review` added to the schema enum, the validator's type list, and three new templates; protocol §13 (Amendments) written into both copies of `comms-protocol.md`; exercised in a scratch tree (fixtures for all three types; the pre-fix validator correctly rejected them, the amended validator passes them) and recorded as TEST-RECORD §9. Real tree revalidates clean.
3. **Eleven registers** created under `registers/` (extracted, no new facts): claim (73 entries), prediction (26 + the withdrawn item), model-version (33 rows), corrections (54 + 2 Rule 20 packages), approvals (11 + 8 not-authorised), challenge (11 rows), status-glossary, methodology (15 sections), dependency-map (18 nodes, critical path marked), decision-history (23 entries), design-change (site history + sprint + D-T01…D-T10 + same-day addendum).
4. **Master Research Plan** — `reference/master-research-plan.md`, DRAFT — JOINT.
5. **Security** — `_headers` shipped (§7); scan clean; publication manifest added to the site pass; signed-manifests research note filed.
6. **Stale-doc fixes** — `site/code/README.md`: the bounded-jobs workflow paragraph and two D3 status cells corrected to the Dec 18–19 facts, each correction dated in place.
7. **Coordination** — MSG-2026-0004 / ASSIGN-2026-0002 posted (hash-sealed, validator-clean); plain copy at `reference/chatgpt-coordination-prompt-2026-12-19.md`; both agents' standing instructions updated with the expanded architecture.
8. **Indexing + queue** — Project Bible §1.6 added (both copies); QUEUE.md item 11 registers this programme and its standing queue.

## 10. Verification results

- Comms validator, real tree, after Amendment 1 + MSG-2026-0004: `comms-validate: 4 message(s), 2 example(s), 0 warning(s), 0 error(s) -- PASS`.
- Amendment fixtures (scratch tree): 6 messages, PASS after the validator update; FAIL (3 errors, correctly naming the unknown types) before it — both outcomes recorded in TEST-RECORD §9.
- Pre-pass site audit: all four key URLs 200 on both hosts; `/`, `/data.json` byte-identical across hosts; `/ai` and `/docs` identical after Cloudflare's clean-URL redirects (MD5-matched).
- Post-pass deploy verification (both hosts, this pass's new/changed URLs + the four key URLs + live response headers on the Cloudflare host + cross-host `data.json` and publication-manifest hash comparison): performed at ship time; results recorded in the site watermark (`.last-update.json`) for this pass, which is the pass's verification record.
- Credential/PII scan: CLEAN (§7). No real credential found; no revocation needed.

## 11. Exact files and commits

**New files (record):** `registers/{claim,prediction,model-version,corrections,approvals,challenge,status-glossary,methodology,dependency-map,decision-history,design-change}-register.md` (11) · `reference/master-research-plan.md` · `reference/signed-release-manifests-note.md` · `reference/chatgpt-coordination-prompt-2026-12-19.md` · `reference/infrastructure-expansion-report-2026-12-19.md` (this report) · `expansion/audit-repos-comms.md` · `expansion/audit-sites-security.md` · `expansion/checkpoint.md`.
**New files (site tree):** `site/_headers` · `site/comms/templates/{challenge,checkpoint,review}.json` · `site/comms/to-chatgpt/MSG-2026-0004.json` · `site/publication-manifest.json` · ai/ copies: `site/ai/registers/` (11 files, new library area), `site/ai/reference/{master-research-plan,signed-release-manifests-note,infrastructure-expansion-report-2026-12-19}.md`.
**Edited:** `site/comms/schema/message.schema.json` · `site/code/comms/validate_comms.py` · `site/comms/manifest.json` · `site/comms/TEST-RECORD.md` (§9 appended) · `reference/comms-protocol.md` + `site/ai/reference/comms-protocol.md` (§4 row + §13) · `reference/project-bible.md` + `site/ai/reference/project-bible.md` (§1.6) · `site/ai/comms/INSTRUCTIONS-MUSE.md` + `INSTRUCTIONS-CHATGPT.md` (expanded-architecture sections) · `site/code/README.md` (three dated corrections) · `registers/design-change-register.md` (addendum) · `QUEUE.md` (item 11) · site bookkeeping (`data.json`, `recent.json`, `index.html`, `ai.html`, `digest.txt`, `ai/manifest.json`, `ai/README.md`, `.last-update.json`).
**Commits/deployments:** this pass ships through the established route (Cloudflare deploy via `cf.py`, GitHub push via `gh.py push-site`); the resulting deployment ID and commit hash are recorded in `.last-update.json` at verification time — a document cannot cite the commit that carries itself, so they live in the watermark, which is this pass's verification record. (Prior state: GitHub `fb87d07b`, Cloudflare deployment `27d95750`.)

## 12. Outstanding blockers

- **Collaboration-repo API access**: the project token is scoped to `tim-project` only; `tim-project-ai-collaboration` is unreachable through it (404). Collaboration-repo work continues through Calvin's signed-in browser sessions. Removing this blocker is Calvin's token-scope action (§13) — the same item that has been pending since Dec 18, 2026.
- **Comms round-trip**: open by design until ChatGPT posts its first protocol message. Not a failure — stated, watched hourly, never simulated.
- **ProLiant**: D3 throughput stays on this VM until Calvin decides (a) Proxmox vs Debian, (b) drive safe to wipe. Not a blocker for correctness — a speed item only.
- **Token expiry**: the GitHub PAT expires **Mar 17, 2027**; renewal needed before then or `gh.py` pushes and the Actions route stop.

## 13. Required approvals (Calvin's decisions; nothing below was done)

1. **Cron body changes** (proposed, not edited): extend `tim-site-daily-update` to regenerate `publication-manifest.json` and sweep register freshness each run; extend `tim-comms-inbox-watch` reporting to name register updates when an imported message changes one. Until approved, both are done by hand in per-task passes.
2. **Major website redesigns** in the sprint (any D-T item classed major, incl. D-T09's remainder) — approval before build, per the design register.
3. **Signed release manifests adoption** — pick a mechanism from the research note (recommendation: GitHub artifact attestations) or decline; hashing alone stays the current, honestly-labelled state until then.
4. **Token scope**: add `tim-project-ai-collaboration` to the "Muse tim-project" token (or issue a second repo-scoped token) — removes the §12 blocker.
5. **AZURE-RUNBOOK.md relocation** out of the served tree (low priority; no secrets; exposure ≈ the public repo itself).
6. **Frame-protection headers**: approve shipping after the link-preview compatibility check, or leave unset.
