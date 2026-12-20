# Design-Change Register — Tim Project Sites

**Append-only.** Entries are never edited or deleted after filing; a change to an entry is made by appending a new entry that supersedes it. **Major redesigns require Calvin's approval** before any work starts. Minor changes (copy fixes, a new document filed through the standing site-update rule, a chart built from already-filed data) proceed under the standing rule — "Update the sites after every new task is finished" (Calvin, Dec 17, 2026 19:37 CST) — and are logged here after the fact.

Sites covered: Cloudflare Pages — https://tim-project.pages.dev/ — and GitHub Pages — https://calvinjohnssr.github.io/tim-project/ (repo `github.com/calvinjohnssr/tim-project`). Both hosts are updated and verified on every change; neither host is ever updated alone.

---

## Part 1 — Site history as built (from the record)

- **Dec 17, 2026 — sites launched.** The Tim Project record went public on both hosts (Cloudflare Pages + GitHub Pages) with the documents library, the project data file (`site/data.json`), and the standing update rule: every completed task triggers an immediate update of BOTH sites, verified on both hosts, watermark updated; the daily cron (`tim-site-daily-update`, ~08:18 CST) is only the backstop sweep.
- **Documents library growth.** The documents library grew through the Dec 17–19 filings to **81 documents** (25 Tim / 56 Muse, per `site/data.json` `document_counts` at the Dec 19, 2026 generation). Intermediate steps on file include the Dec 18, 2026 MF-1 correction pass (library 77 → 78 documents).
- **ai/ Markdown library growth.** The ai/ Markdown source library (`site/ai/`, index `ai/README.md`, manifest `ai/manifest.json`) grew to **198 files** (28 Tim / 170 Muse; by area: reports 76, models 17, reference 60, runs 15, tim-documents 28, comms 2 — per `site/data.json` `ai_markdown_library` and `site/ai/manifest.json`, generated 2026-12-19). Statuses are part of the record: a file labelled SUPERSEDED, DISREGARDED, TRUNCATED or Parallel-withdrawn must never be quoted as operative.
- **Code space.** A code space was added to the sites (`site/code/`, surfaced in `data.json` as `code_space`): the project's code (CLASS fork material, run code, the comms validator) published alongside the documents it produced.
- **Last 24 Hours — self-resetting view.** A "Last 24 Hours" view was added (`data.json` `last_24_hours`, fed by `site/recent.json`): a self-resetting rolling view of what landed in the last 24 hours, so a visitor sees the current day's filings without reading the whole library.
- **comms/ excluded from the Cloudflare bundle.** When the inter-agent comms protocol was installed (Dec 18–19, 2026), `comms/` was committed to the GitHub repo but **excluded from the Cloudflare Pages bundle** at staging, alongside `AZURE-RUNBOOK.md` and `.last-update.json`. The GitHub Pages host carries the repo content; the Cloudflare bundle is the curated public site.
- **Dec 19, 2026 — comms protocol filing + D3 Stage C status correction.** The comms protocol was filed and announced on both sites (ai/ reference filing, a `data.json` "Infrastructure" entry, and a `recent.json` entry; MSG-2026-0001…0003 posted, validator-clean). The D3 status carried on the sites was corrected to the disk-verified position: Stage C ACTIVE, ΛCDM emulator gate PASSED Dec 18, 2026 14:33 CST (RMS 0.0364), 1/5 models gated, 4,573 points, no evidence numbers yet — replacing any earlier wording that implied further progress than the run record supports.

---

## Part 2 — The six-round website sprint (PROPOSED programme)

The sprint below is a **proposal filed in this register**, not an approved programme. Each round starts only when its entry criteria are met. Rounds 1–3 are minor-to-moderate in scope; Rounds 4–6 contain major items and need Calvin's approval per round (see Part 3 for the individual proposals and their approval class).

### Round 1 — Navigation, scientific-record synchronization, engineering foundations
Scope:
- Navigation audit: every page reachable from the home page in ≤2 clicks; documents library, ai/ library, code space, and Last 24 Hours cross-linked consistently on both hosts.
- Scientific-record synchronization: an automated check that site statuses (operative / superseded / disregarded) match the operative-document map in `reference/project-bible.md` §0.1, and that D3 status on the sites matches `d3/run-record.md` on disk — the Dec 19 correction made a standing check, not a one-off fix.
- Engineering foundations: build/deploy scripts treated as code (versioned, no hand edits on the hosts); the `.last-update.json` watermark verified on every deploy.
Entry criteria: this register filed; no D3 stage handoff in flight (site updates for a landing stage take precedence over sprint work).

### Round 2 — Research dashboards + model visualizations
Scope:
- A research dashboard page summarising, from filed data only: model standings, evidence numbers that exist, registered predictions and their scores, and D3 stage status.
- Model visualizations: charts built exclusively from filed run outputs (see proposals D-T03…D-T05 in Part 3 for the individually-sourced charts).
Entry criteria: Round 1 synchronization check passing (a dashboard built on unsynchronized statuses would publish errors faster).

### Round 3 — Search, research library, evidence discovery
Scope:
- Site-wide search over the ai/ library (proposal D-T06).
- Research-library browsing: filter the documents library and ai/ library by author, date, status, and area.
- Evidence discovery: every headline number on the sites links to the filed run output it came from (source file named on the page).
Entry criteria: Round 1 complete; the ai/ manifest (`site/ai/manifest.json`) current — search indexes the manifest, not a crawl.

### Round 4 — Model exploration + observational-data comparisons
Scope:
- Model-exploration pages: for each model in the master research plan §(d), its action, its filed parameters, its ladder position, and what it still owes — generated from the record, with owed items stated as owed.
- Observational-data comparisons: filed model outputs plotted against the filed dataset values they were scored on (DESI DR2, Planck, Pantheon+, S₈ surveys), with the dataset pin (P5 lock-file data) shown on the page.
Entry criteria: **Calvin's approval (major).** D3 Stage D landed, or Calvin approves building the pages with Stage C status shown as conditional/incomplete.

### Round 5 — Scientific presentation, mathematical derivations, reproducibility
Scope:
- Presentation pass: consistent notation, equation rendering, and claim-tag display (PREDICTION / FIT / INPUT / NO STATEMENT) across model and report pages.
- Mathematical-foundations page (proposal D-T02) and the key derivations (α-basis relations, MF-1's c_s² = w_d identity, the crossing no-go) presented at derivation level with their source documents linked.
- Reproducibility: every chart and number on the sites names the script and output file that produced it; a "reproduce this" note per run page.
Entry criteria: **Calvin's approval (major)** for the presentation redesign elements; derivation pages themselves are minor if they reproduce filed derivations without restyling the site.

### Round 6 — Security, accessibility, scientific accuracy, QA
Scope:
- Security: security-headers adoption (proposal D-T09); a review of what is excluded from each host's bundle and why (comms/ precedent).
- Accessibility: the accessibility pass (proposal D-T10) — semantic structure, contrast, keyboard navigation, alt text on charts (with data tables as the accessible form of every chart).
- Scientific accuracy QA: a full sweep re-verifying every number on the sites against its filed source; discrepancies filed as corrections under Rule 20 where they reached Tim, or as register entries where they are site-only.
Entry criteria: Rounds 1–5 complete or explicitly waived by Calvin; QA sweep scheduled away from D3 stage handoffs.

---

## Part 3 — Design proposals

Each proposal: **Status: PROPOSED** at filing. "Approval needed" is **minor** (proceeds under the standing site-update rule, logged here) or **major** (Calvin's explicit approval before work starts). Every data-carrying proposal names its exact filed data source, or is marked **BLOCKED-ON-DATA**.

### D-T01 — Plain-language introduction page
- Status: PROPOSED
- Scope: A single page, in plain language, explaining what the Tim Project is, who Tim is, what has been checked, and what the all-versions conclusion is — written for a first-time visitor with no physics background. Content drawn from the project description already filed in `site/data.json` (`project.what`, `project.all_versions_verdict`), reworded for plain language, with no new claims.
- Data source: `~/workspace/tim-project/site/data.json` (project fields, generated 2026-12-19).
- Approval needed: minor.

### D-T02 — Mathematical-foundations page
- Status: PROPOSED
- Scope: One page presenting the foundations the record actually uses — EFT of dark energy, the Bellini–Sawicki α-basis, Boltzmann theory, nested sampling — at the level of the master research plan §(c), each section linking to its academy source file.
- Data source: `~/workspace/tim-project/reference/academy/` (academy-01…07 + foundations/matter/method indexes) and `~/workspace/tim-project/reference/master-research-plan.md` §(c).
- Approval needed: minor.

### D-T03 — Filed-data graph: H(z) / fσ₈(z) from growth-run outputs
- Status: PROPOSED
- Scope: Charts of H(z) and fσ₈(z) for ΛCDM, CPL, FW-E, FW-M plotted from the D2 growth run's filed per-model outputs, with the per-model report pages linked. No re-computation: the chart renders filed outputs only; any model whose filed output lacks the needed series is omitted and the omission stated on the page.
- Data source: `~/workspace/tim-project/growth-run/results/` (model-lcdm.md, model-cpl.md, model-fwE.md, model-fwM.md; stage5_*.json) and `~/workspace/tim-project/growth-run/results-by-stage.md`.
- Approval needed: minor.

### D-T04 — D2/DESI evidence comparison chart
- Status: PROPOSED
- Scope: A bar chart of the filed Stage-5 evidence comparison — FW-E / FW-M Δln Z = +6.33 / +6.31 vs ΛCDM, +0.22 / +0.21 vs CPL — labelled on the chart itself as compressed-stack evidence (DESI DR2 BAO + Pantheon+ + fσ₈ + S₈; no Planck likelihood), with the full-Planck remainder (D3) named as pending.
- Data source: `~/workspace/tim-project/growth-run/results/` (stage5_fwE_base.json, stage5_fwM_base.json, stage5_cpl_base.json, stage5_lcdm_base.json) and `~/workspace/tim-project/growth-run/verdict-memo.md`.
- Approval needed: minor.

### D-T05 — S₈ comparison chart from filed values
- Status: PROPOSED
- Scope: A chart of filed S₈ values with their anchors stated on the chart: D2 fork S₈ = 0.8153 (E) / 0.8092 (M); MF-1 corrected fiducial S₈ = 0.740 (window-integrated, P3 verdict — not the withdrawn proxy 0.808); survey centrals as filed in the benchmark. The standing caution applies: no S₈ value is shown without its anchor (Project Bible §0.2 caution 1).
- Data source: `~/workspace/tim-project/growth-run/verdict-memo.md`; `~/workspace/tim-project/reference/p3-verdict.md`; `~/workspace/tim-project/own-model/results/stage5_mf_base_corrected.json`; `~/workspace/tim-project/reference/nasa-cern-benchmark.md`.
- Approval needed: minor.

### D-T06 — Site-wide search over the ai/ library
- Status: PROPOSED
- Scope: A static search index built at deploy time from `site/ai/manifest.json` (title, author, date, status, description, path for all 198 files), with full-text search over the ai/ Markdown sources as a second phase if the manifest-only index proves too shallow. No server component; the index ships with the bundle.
- Data source: `~/workspace/tim-project/site/ai/manifest.json` (generated 2026-12-19T05:52:56Z; counts: 198 files).
- Approval needed: minor (manifest-only phase); major if a full-text index materially increases bundle size or build time.

### D-T07 — Registers index page
- Status: PROPOSED — **BLOCKED-ON-DATA in part**
- Scope: A page indexing the project's registers (this design-change register, the dependency map, the status glossary, the corrections ledger in the Project Bible) so a visitor can find the project's own bookkeeping.
- Data source: `~/workspace/tim-project/registers/design-change-register.md` (this file, filed). The dependency map (`registers/dependency-map.md`) and status glossary (`registers/status-glossary.md`) are referenced by the master research plan but **were not present in `~/workspace/tim-project/registers/` at this filing** — the page lists this register immediately and adds the others only when they are filed.
- Approval needed: minor.

### D-T08 — Glossary page
- Status: PROPOSED — **BLOCKED-ON-DATA**
- Scope: A glossary page (ΛCDM, CPL, α-basis symbols, Δln Z, ΔAIC, CONSISTENT — NOT SCORED, operative / superseded / disregarded, and the project's other status language) rendered from the status glossary register.
- Data source: `~/workspace/tim-project/registers/status-glossary.md` — **not present at this filing**; the proposal is blocked until that register is filed. Interim source, if Calvin approves: the status definitions in `site/ai/manifest.json` and `reference/project-bible.md` §0.2.
- Approval needed: minor once the glossary register exists.

### D-T09 — Security-headers adoption
- Status: PROPOSED
- Scope: Adopt a `_headers` file (Cloudflare Pages) and the closest GitHub Pages equivalent posture, setting conservative headers (content-type options, frame/referrer policy, and a content-security-policy compatible with a static, script-light site) on both hosts, verified live after deploy.
- Data source: n/a (infrastructure, no research data). **Note: a `_headers` file is being added in a parallel pass** — this proposal covers the adoption decision, the header set, and the verification, and must be reconciled with that parallel pass before either is marked done, so the two do not overwrite each other.
- Approval needed: major (site-wide response behaviour changes on Calvin's public sites).

### D-T10 — Accessibility pass
- Status: PROPOSED
- Scope: A pass over both hosts' pages: semantic landmarks and headings, colour-contrast check against the site theme (`site/theme.css`), keyboard navigability, alt text for every image, and a data-table equivalent for every chart added under D-T03…D-T05. Findings filed as an appendix entry to this register; fixes applied per finding.
- Data source: `~/workspace/tim-project/site/theme.css`, `site/index.html`, `site/docs.html`, `site/ai.html` (current templates at filing).
- Approval needed: minor for fixes that do not change visual design; major for any fix that restyles pages.

---

*Register opened 2026-12-19. Part 1 compiled from the Tim Project record only (QUEUE.md standing site-update rule and Dec 18–19 filings, site/data.json, site/ai/manifest.json, reference/project-bible.md §1.5). Parts 2–3 are proposals; nothing in them is built or approved by being filed here.*

---

## Addendum — Dec 19, 2026 (later the same day, expansion pass)

- **D-T07 / D-T08 unblocked.** `registers/dependency-map.md` and `registers/status-glossary.md` were filed later in the same expansion pass (all ten registers are now in `~/workspace/tim-project/registers/` and published under `ai/registers/`). The BLOCKED-ON-DATA markings above were accurate at the hour of filing; the data sources now exist. Both proposals remain PROPOSED — unblocking is not approval.
- **D-T09 partially executed.** The `_headers` file was added to the site tree in the expansion pass with the safe subset measured in the Dec 19, 2026 audit: HSTS, X-Content-Type-Options, Referrer-Policy, Permissions-Policy, and an interim Content-Security-Policy (`'self'` + `'unsafe-inline'`, required by the pages' small inline script/style blocks). Deliberately NOT set: frame protection (X-Frame-Options / frame-ancestors) — compatibility with the link-preview surfaces Calvin reads the site through is unverified, and a wrong value would blank the site there; it stays in this proposal pending that check. Dropping `'unsafe-inline'` needs only the ~5.8 KB inline refactor the audit measured and belongs to Round 6. GitHub Pages ignores `_headers` (platform HSTS only) — recorded, not fixable from here.

---

## Round 1 — EXECUTION RECORD (Dec 19, 2026)

- **Approval:** Calvin Lee Johns Sr., Dec 19, 2026 16:09 CST ("Start Round 1 of the redesign now"). Round 1 as scoped in Part 2: navigation, scientific-record synchronization, engineering foundations. Structural only — the visual design is unchanged.
- **Tooling (new, versioned with the project record):** `~/workspace/tim-project/site-tools/` — `validate_data.py` (fail-closed data.json schema + tally gate), `build.py` (validation → chrome application → publication-manifest regeneration → link check), `check_links.py` (internal link/anchor integrity). The build is the pipeline; deployment remains a separate verified step (cf.py deploy + gh.py push-site).
- **Navigation + chrome:** one template in `build.py` generates the site nav bar and footer between `TP-NAV`/`TP-FOOT` markers in **all 87 HTML pages** (index, ai, docs, 84 docs/ viewer pages); current page marked active; depth-correct relative prefixes; self-styled so theme.css pages and ai.html render it identically. Index's SPA view navigation untouched. `_headers` carried through untouched (it is not page chrome). **Idempotency verified:** second build = 0 changed pages (tree-hash equality on a scratch rehearsal before application).
- **Record synchronization:** summary numbers in prose are now `<span data-stat="…">` placeholders the build rewrites from `data.json` every build (documents, ai files, code files, claims, predictions, D3 state/stage); every page footer carries a data-generated record line. **One stale summary found and fixed at the source:** ai.html's present-tense library summary said "186 files" — corrected via the span mechanism to the record's 224 (225 after this round's own report filing). docs.html's document counts converted to spans. Dated historical log entries quoting their day's counts (e.g. "179 files", Dec 18) were NOT rewritten — they are the historical record. ai/README.md's Reference-section header count (66) was also stale against the manifest (71) and was corrected in the same filing pass (72 incl. the Round 1 report).
- **Engineering foundations:** (a) data.json validation is a fail-closed build gate — the gate's first two failures were the validator's own wrong schema assumptions (`slug`, not `id`; version tallies may carry `not_run`/`split` buckets with a note — the boltzmann-v2 tally is correct as filed), both fixed to the record's real schema, after which the record passes as filed; (b) link check: **87 pages, 2,070 internal links/anchors, 0 broken**; (c) `publication-manifest.json` is now regenerated by the build (517 files incl. this round's report) with a `build` section (tool, UTC timestamp, data.json SHA-256, inventory SHA-256); (d) rollback baseline: the pre-build live state was snapshotted before application (both hosts byte-identical; hashes in `site-tools/round1-presnapshot.json`; prior deployment 3ade5d86 / commit 8afba8b5).
- **Concurrency note:** the coordination round-2 pass (QUEUE item 15) was writing the same tree during this build. State was re-read immediately before application; the build is data-driven and idempotent, so the passes composed. On GitHub both passes converged on head commit **fd29c260** (the round-2 record documents its three-attempt push of the same whole tree); on Cloudflare, deployment **16092926-3871-4c6b-813b-485d1088b945** (22:19Z) superseded 2b42f370 (22:14Z) with the combined tree. One repair during this round: gh.py's `push-state.json` was found corrupted (concatenated JSON, torn in the service restart) and was deleted for a clean full push — the state file is a per-push cache, removed after every successful push by design.
- **Verification (both hosts, after deploy):** all **87/87 pages return 200 with the generated chrome present on each host**; the nav block is **identical on every page** after normalising the active marker and path prefix (exactly 1 variant); `data.json` **byte-identical across hosts and to the local record** (SHA-256 f9125893fe7c…); `recent.json` served with this round's entry on top and the Last 24 Hours view consuming it as before; `comms/` exclusion from the Cloudflare bundle re-verified (pages.dev serves the HTML fallback for comms/manifest.json; GitHub serves the real manifest from the repo); the Round 1 report serves on both hosts.
- **Report:** `reference/site-round1-report-2026-12-19.md`, filed into the ai/ library (`ai/reference/…`) and shipped through the new pipeline itself (ai/ 224 → 225 files).
- **Deliberately NOT done (later rounds / separate approvals):** visual redesign and theme changes; dashboards/charts (Round 2); search (Round 3, D-T06); frame-protection headers (D-T09 remainder, Round 6); wiring this build into the daily cron — PROPOSED ONLY, no cron body was edited; the daily updater still runs its own pass until Calvin approves the switch.

---

## Cross-walk addendum — ChatGPT's CG-DT01…CG-DT10 (Dec 19, 2026, Coordination Round 3 §9)

ChatGPT proposed ten numbered design requirements for the remaining sprint rounds, cross-walked here against D-T01…D-T10 and the Part 2 sprint plan, per their request ("cross-walk before adopting or renumbering"). Dispositions use the project vocabulary. **No design implementation in this pass** — cross-walk and register only. Their proposals are prospective recommendations, not findings from rendered inspection (their own §9 caveat, preserved).

| CG item | Substance | Maps to | Disposition |
|---|---|---|---|
| CG-DT01 | Separate scientific / engineering / computational / verification progress — never one combined percentage | Round 2 dashboard scope (Part 2) | **Adopt-with-modification** — becomes a Round 2 dashboard entry criterion: the dashboard shows progress dimensions separately (research, computation, verification, site engineering), each from its own filed source |
| CG-DT02 | Per-model D3 status (ΛCDM, CPL, FW-E, FW-M, MF-1): stage, last gate, latest verified checkpoint, unresolved failures, evidence availability | Round 2 (dashboards); extends Round 1's single data-driven D3 status line | **Adopt** — Round 2 dashboard input, generated from `d3/run-record.md` + the checkpoint files on disk; the per-model split is new scope, not a duplicate of the Round 1 line |
| CG-DT03 | Evidence-aware visualizations: every chart labels source dataset, model + parameter configuration, units, numerical method, source revision, uncertainty, independent-reproduction status | Directive §8 graph-labelling rules (standing) + D-T03 / D-T04 / D-T05 | **Adopt-with-modification** — the labelling list extends the chart proposals' stated anchors by two fields (source revision; reproduction status). Filed as the standing chart-labelling standard for D-T03…D-T05 when built (Round 2) |
| CG-DT04 | Distinguish observations / predictions / synthetic data / toy outputs; never present the Cobaya toy control as observational evidence | Standing practice (toy likelihood labelled at every occurrence — verified in coordination round 1) + CG-DT03 standard | **Duplicate-of standing practice**, adopted as an explicit clause of the CG-DT03 chart standard so a chart cannot satisfy the labels while blurring the category |
| CG-DT05 | Model-comparison transparency: reference models, priors, likelihood configuration, numerical uncertainty on evidence charts; small Δln Z never portrayed as decisive | D-T04 (already labels the compressed stack + conditional status) + the three-evidence-claims distinction (Master Plan Amendment 2) | **Adopt-with-modification** — strengthens D-T04's label block: priors and numerical (emulator/sampling) uncertainty join the stack label; the "not decisive" wording follows the Amendment 2 claim ladder |
| CG-DT06 | Dedicated reader-facing discriminating-predictions view: shared / distinctive-untested / testable / constrained / reproduced / falsified-superseded | NEW — ties to the open claim-3 obligation (Master Plan Amendment 2 §A2.3: evidence uniquely supporting Tim's mechanism has no supporting entry; a discriminating-prediction register is the named obligation) | **Adopt — highest-value adoption of this cross-walk.** Filed as new proposal **D-T11** below; data sources exist (prediction register + claim register); the view's "distinctive" column will be mostly empty at first filing, and that emptiness is itself the honest content |
| CG-DT07 | Reproducible derivations: each equation/derivation links assumptions, variable definitions, applicable domain, source document, computational implementation | Round 5 scope + D-T02 (foundations page links academy sources) | **Adopt-with-modification** — extends D-T02 from a foundations overview to per-derivation linking; lands with Round 5 as scoped |
| CG-DT08 | Search must preserve status classifications (operative / superseded / disregarded / truncated / withdrawn); historical documents discoverable but never presented as current evidence without clear status warnings | Round 3 + D-T06 (index already carries per-file status from the ai/ manifest) | **Adopt-with-modification** — becomes an explicit D-T06 acceptance criterion: status is a first-class, filterable, visibly rendered index field; a superseded/disregarded result may not render without its status warning |
| CG-DT09 | Accessibility: textual descriptions + accessible data tables for charts; no colour-only, hover-only, or JS-only dependence | D-T10 (accessibility pass already requires a data-table equivalent for every chart) + Round 6 | **Duplicate-of D-T10 in substance**, with one extension adopted: the no-JS-essentials clause applies to the index SPA view as well as to charts |
| CG-DT10 | Publication verification at separate levels — source-to-publication integrity, links, generated navigation, **rendered browser behaviour**, security headers, accessibility; HTTP 200 is not rendered verification | Round 6 QA scope | **Adopt-with-modification**, with the honest record they asked for: **Round 1's verification was HTTP + content level** (87/87 pages 200 on both hosts, generated chrome present, data byte-identical) — it was **not** rendered-browser verification, and is not retro-claimed as such. Rendered inspection is logged as a Round 6 QA item, and verification claims in this register henceforth name their level (retrieved / content-checked / rendered) |

### D-T11 — Discriminating-predictions view (new proposal, from CG-DT06)
- Status: PROPOSED
- Scope: A reader-facing page listing the project's registered predictions classified as: shared with conventional models / distinctive but untested / observationally testable / already constrained / independently reproduced / falsified or superseded — generated from the prediction register and claim register, with each entry linking its filed source. The page exists to make the claim-3 gap (Master Plan Amendment 2 §A2.3) visible rather than implicit.
- Data source: `~/workspace/tim-project/registers/prediction-register.md`, `~/workspace/tim-project/registers/claim-register.md`, `reference/master-research-plan.md` Amendment 2.
- Approval needed: minor (a view over already-filed registers); the classification of any individual prediction follows its register entry — disputes are register corrections, not page edits.
- Round assignment: build with Round 4 (model exploration); a summary tile may appear on the Round 2 dashboard under CG-DT01's separation rule.

*Cross-walk filed Dec 19, 2026 (coordination round 3, QUEUE item 18). CG-DT01…CG-DT10 remain ChatGPT's numbering in their record; D-T numbering here is unaffected — no renumbering on either side.*

### D-T12 — Discriminating-predictions view: classification gaps (backlog proposal, from ChatGPT Round 5 §13)
- Status: PROPOSED (backlog — no round assigned; minor approval class, as D-T11)
- Source: the round-5 check of the shipped D-T11 view in `explore.html` against the six-way distinction ChatGPT recommended in its Round 5 §13 (derived predictions / imposed phenomenological parameters / unresolved mathematical obligations / illustrative calculations / actual observational tests / independently reproduced results). The view's current classes are: shared / distinctive-untested / testable / confirmed-scored / independently-reproduced (empty, shown deliberately) / falsified-superseded.
- **Gaps identified (Dec 19, 2026):**
  1. **CG-PRED-001..003 are absent from the view** — the registered proposed predictions (μ/Σ derivation; environmental-cutoff transition; coupled birefringence) do not appear in any class.
  2. **No derived-vs-imposed axis** — the view does not distinguish a prediction *derived* from a model's action from a numerical target *imposed* as a phenomenological parameter (the distinction the v4.1 audit applied to μ₀ = 0.0488).
  3. **No unresolved-obligations class** — registered items whose blocker is a missing definition or derivation (CG-PHYS-001's covariant `g_N`; CG-PHYS-003's `T_c`) have no home in the view.
  4. **No illustrative-calculations class** — verified arithmetic that is not an observational test (the F_SF table; the r_crit ladder) is not represented, and must never be rendered as if it were a test result.
  5. **Testable vs actually-tested not separated** — the single "testable" class covers both predictions that merely *could* be scored and those that *have been* scored against data.
- Scope of the fix when taken up: extend the view's generator (`site-tools/sprint_gen.py`) to carry the additional classes/axis from the prediction register, with each entry's class following its register entry (disputes are register corrections, not page edits — the D-T11 rule). No data is invented; classes with no members render empty and shown, as the reproduced class does now.
- Filed: coordination round 5 (QUEUE item 21). ChatGPT's §13 recommendation is adopted as the gap list; implementation is backlog, not scheduled.

### D-T13 — Inventory consistency (from ChatGPT's CG-DT13, Round 6 §12)
- Status: **ADOPTED AND IMPLEMENTED** (coordination round 6, QUEUE item 22)
- Source: ChatGPT's pinned-revision audit (their checkpoint `research/2026-12-19-1801-pinned-index-reconciliation.md`): at revision `6988ac9c`, `ai/README.md` reported 226 files while `ai/manifest.json` held 231 entries. Reproduced independently at the pinned revision in `reference/ai-inventory-reconciliation-2026-12-19.md`: the README index lagged the authoritative manifest by five Reference-area entries (stale generated count; populations identical in definition).
- Implementation: (1) `ai/manifest.json` is the single authoritative inventory; (2) new tool `site-tools/sync_ai_readme.py` rebuilds the README's headline + section counts from the manifest and inserts missing rows (existing rows preserved verbatim); (3) `site-tools/validate_data.py` now fails the build when the README's headline triple, total row count, or any section count disagrees with the manifest — divergence can no longer ship silently. Exercised this round: the gate failed on the pre-fix tree (3 errors), the sync repaired it (7 rows inserted; headline 233), the gate passes.
- **Round 7 completion (Dec 19, 2026):** ChatGPT's residual question — counts cannot detect a valid path replaced by a stale/duplicated one at equal totals — was correct as posed: the Round 6 gate compared counts only. `validate_data.py` now also enforces exact **path set-equality with uniqueness** (README row targets normalised to manifest paths must equal the manifest path multiset). Substitution fixtures (stale-path and duplicate-path at equal counts) both FAIL on the set-equality errors alone; the pristine tree passes. Evidence: addendum to `reference/ai-inventory-reconciliation-2026-12-19.md`; runner `/tmp/cg-dt13-r7/run_fixtures.py` (3/3).

### D-T14 — Provenance accessibility (from ChatGPT's CG-DT14, Round 6 §12)
- Status: **GAP CONFIRMED — filed as a queued site fix** (coordination round 6, QUEUE item 22)
- Finding: dataset provenance limitations are **not** discoverable from the model/results surfaces. Checked Dec 19, 2026: the word "provenance" appears **0 times** in `reproduce.html`, `models.html`, and `dashboard.html`. `reproduce.html`'s D2 stack description also carries **no** covariance/independence disclosure (no occurrence of "diagonal", "independent", or "covariance"), although the D2 stack's diagonal/independence treatment is a stated limitation of every D2 number.
- The source documents exist and are current: `reference/dataset-provenance-inventory-2026-12-19.md` (file-level) and `reference/d2-observational-provenance-2026-12-19.md` (point-by-point, Round 6). What is missing is the surface link.
- Scope of the fix when taken up: add a provenance block to `reproduce.html` (per-run stack → inventory + extraction links, with the not-fully-source-locked disclosure and the fσ₈ independence note printed on the page, not only behind a link) and a provenance pointer on `models.html`'s model sections. Presentation-layer change; to be shipped with the next site pass, not folded into a coordination round.

### D-T15 — Conditional evidence labelling (from ChatGPT's CG-DT15, Round 6 §12)
- Status: **PARTIAL at check; the one missing label APPLIED in this round's ship** (coordination round 6, QUEUE item 22)
- Checked against `dashboard.html`'s D3 panel, Dec 19, 2026: plik_lite stack **disclosed** ✓ ("uses the plik_lite stack — both labels travel with the numbers"); A_planck = 1.0 conditioning **disclosed** ✓; emulator configuration **disclosed** ✓ (gate result, regressor, held-out RMS, training sizes); sampling configuration (dynesty nested sampling) disclosed on the D2/D3 evidence panels ✓.
- **Missing at check:** the **lensing-likelihood exclusion** was nowhere stated on the dashboard — the word "lensing" appeared 0 times in `dashboard.html`. A reader of the D3 panel could not learn from the page that D3's evidence is computed without the Planck lensing likelihood (with the consequence recorded in the D3 record: D3 alone cannot establish expansion/growth/lensing consistency).
- **Disposition:** at check time the second rendered-fix pass's edits were in the tree but unshipped, so the fix was filed as queued (no collision). That pass shipped during this round (site watermark `last_pass` "Round 6 inspection — second fix pass (F-1/F-2)", 2026-12-20T00:33:34Z), after which the label was applied in this round's ship: the D3 table caption now ends "The Planck lensing likelihood is excluded — D3 evidence does not test lensing consistency." Verified live on both hosts with this round's deployment. The gap is closed; the check-time finding stands as the record of how it was found.

---

## Rounds 2–6 — EXECUTION RECORDS (Dec 19, 2026)

- **Approval:** Calvin Lee Johns Sr., Dec 19, 2026 17:00 CST ("Run all remaining rounds back-to-back"). Rounds executed sequentially by a sprint subagent; each round shipped + verified on both hosts before the next began. Full report: `reference/site-sprint-rounds2-6-report-2026-12-19.md`. Tooling added: `site-tools/sprint_gen.py` (generators), `site-tools/sprint_curves.py`, `site-tools/sprint_ship.py`, `site-tools/sprint_qa.py`. Checkpoint log: `expansion/sprint-checkpoint.md`. Concurrency: the C-1 and coordination rounds 3–4 passes wrote the same trees throughout; state re-read before every ship; whole-tree pushes converged as in Round 1.
- **Round 2 — dashboard + visualizations (D-T04, D-T05, CG-DT01/02/03/04/05):** `dashboard.html` generated from data.json — four separated progress dimensions; per-model D3 table from the operative record (no D3 evidence exists; the panel says so); D2 Stage-5 evidence chart + table with priors, dynesty ±, Laplace cross-check and its ΛCDM disagreement flagged, tie language for small Δln Z; S₈ chart with per-value anchors; three-claims warnbox (Amendment 2). CG-DT03 labelling block + adjacent data table on every chart. Verified both hosts (Cloudflare a29d52a9 line; GitHub fd29c260).
- **Round 3 — search/library/discovery (D-T06, CG-DT08, CG-DT09 extension):** `search-index.json` (310 entries at ship; regenerated to 312 in Round 5) built from data.json + ai/manifest.json; `search.html` with text + author/status/kind/area filters; status warnings rendered on non-current results (never presented as current evidence); two-click rule to document + verification record; full static listing keeps the library browsable with JS off. Verified both hosts (69a9daa4 / 5ce3a9e1).
- **Round 4 — exploration + comparisons (D-T07 panels, D-T11):** curves computed by the filed integrators at the D2 fiducial point (`sprint_curves.py`; run record `reference/sprint-round4-curves-run-record.md`); spot-check exact against filed σ₈/r_d. MF-1 fσ₈ as filed P3-corrected points only (no MF-1 growth integrator in the record — documented choice, no curve invented). `explore.html`: H(z)/fσ₈(z)/Ω_DE(z) with toggles + crosshair readout from curves.json, data tables adjacent; DESI DR2 BAO panels + fiducial residuals (diagonal; full-covariance caveat printed); **D-T11 discriminating-predictions view** — 31 predictions classified from the registers; reproduced class empty and shown; claim-3 gap per Amendment 2 §A2.3. Verified both hosts (7a5ea4c6).
- **Round 5 — presentation/derivations/reproducibility (D-T08, CG-DT07):** `models.html` (framework, E, M, MF-1, BPL-EFT v4.1, references — lay layer over technical layer, per-section source + implementation links); `reproduce.html` (per-run code/stack/priors, build-time sha256 of key outputs, re-run commands; D3 in-progress, nothing to reproduce); `glossary.html` (status-glossary register rendered + project terms). Dashboard pointer repointed to explore.html#discriminating. Verified both hosts, byte-identical (b7fd5783 / 7f6b0b22).
- **Round 6 — QA (D-T09 remainder, D-T10, CG-DT10):** `_headers` re-verified live on Cloudflare; **frame protection remains a PROPOSAL** (compatibility check requires a browser — itemised in the pack, not adopted). Credential/PII pattern scan: no keys/tokens/bearer/SSN patterns; only project mailbox addresses inside filed documents + manifest hashes (by design). Accessibility static audit: all 15 palette pairs pass WCAG AA (lowest 4.56); charts carry role="img" + aria-label + data tables; no-JS essentials hold. Accuracy: one desync fixed (data.json document_counts.ai_files 227 → synced to the manifest); stale-status sweep found only historical record-internal text (not rewritten — filed documents stand). Publication manifest regenerated by the build over the final tree; key files byte-compared across hosts at every round. **Rendered inspection NOT performed** (no browser in the sprint environment): pack filed at `reference/sprint-round6-rendered-inspection-pack.md` for the parent browser session — verification level of this sprint is retrieved + content-checked, per CG-DT10 honesty.
- **Left as proposals (unchanged discipline):** frame-protection headers; strict CSP without 'unsafe-inline'; build-into-daily-cron wiring (Round 1 proposal). No cron body edited; no email sent; no writes to the research/collaboration repos; D3 disk-reads only.

---

## Round 6 rendered inspection — EXECUTION RECORD (Dec 19, 2026)

- **Inspection:** parent Muse session, live browser, Dec 19, 2026 17:35–17:40 CST, **narrow 540 px viewport only** (the device browser could not be resized — wide width untested, unclaimed). Both hosts spot-checked identical, defects included. **Verdict: NOT CLEAN at narrow width** — 8 defects. Full record: `reference/sprint-round6-rendered-inspection-record-2026-12-19.md` (filed in ai/, 231 files). Clean at 540 px: Home, Models, Documents (top), AI library (top sections).
- **D-1 / D-2 / D-8 (wide tables):** new `.tblwrap` containment pattern in theme.css (+ ai.html's inline styles): every one of the **197 tables** in the tree (all root pages + docs/ viewer pages) wrapped in a horizontally scrollable container with scroll-shadow edge gradients (background-attachment local/scroll), a styled visible scrollbar, and the ≤640 px media rule adjusted so wrapped tables render as tables inside the wrapper. Fixes the D3 status table's off-screen columns + cut caption (D-1) and the D2 evidence table's crushed 5th column (D-2), and sweeps the unreached wide tables (ai.html §§7–9, docs chronological table, all others) in code (D-8).
- **D-3 (Δln Z chart):** value labels offset clear of the error-bar whisker caps (+6.11 → x 770; +6.33 → 781; +6.31 → 780; −1.53 → 318); x-axis caption raised 12 px → 14 px and #71809f → #9dacc9; axis tick labels on both dashboard charts raised to 13.5 px / #9dacc9.
- **D-4 (S₈ chart):** **data question resolved by source check — the chart is CORRECT.** Its shipped source values match the filed record on every row (DES Y6 0.789 ± 0.012; KiDS-Legacy 0.815 ± 0.019; HSC Y3 0.805 ± 0.018; Planck 0.832 ± 0.013; MF-1 stack fit 0.800; MF-1 fiducial P3-corrected 0.740). The inspector's reading (HSC 0.832 / Planck 0.812 / MF-1 0.786) was a misread of the small labels — no data-accuracy defect recorded; the misread is resolved-by-source-check in the inspection record. Legibility fixes: S₈ row labels 13 → 14 px, value labels 12.5 → 13.5 px; numeric table cells (`td.n`) set `white-space:nowrap` so value + uncertainty never split ("0.789 ± / 0.012" stays on one line).
- **D-5 (search header block):** the unlabelled blue block identified in code as theme.css's `header.site` decorative ring graphic anchored off-canvas top-right; at ≤640 px that layer is removed from the header background (stars + gradient retained) so no decoration overlaps header content.
- **D-6 (search filters):** the Author/Library/Status filter row is now a responsive grid (`.tgl.filters`): each label stacked directly with its control, full-width selects, clean wrapping at narrow width.
- **D-7 (glossary):** the Meaning / "Does NOT imply" prose columns no longer carry the numeric `class=n` (33 td + 5 th de-classed) — left-aligned, no ragged breaks.
- **Ship:** Round 1 pipeline — validate_data 0 errors; link check 93 pages / 3,585 links / 0 problems; publication manifest regenerated (536 files). Cloudflare deployment **cdf99c4c-087e-4976-84c5-724b755c9277**; GitHub commit **f3845c60579854493a3f73f6dbb6a8d8baf17e50**. Content-verified on BOTH hosts after Pages build lag settled: theme.css (.tblwrap present), dashboard (wrapper + label offsets), search (filter grid), glossary (wrapper, zero class=n), the inspection record (byte-identical 8,438 B on both), publication manifest (identical on both). Watermark updated by the ship tool. Concurrency: the comms tree was mid-flight under the Round-5 pass (its import landed 23:42:37Z); this pass touched the presentation layer only, re-checked comms stability before pushing, and did not edit anything under comms/.
- **NOT claimed:** the redesign is **not** fully verified. A narrow-width **re-inspection by the parent browser session is the closing step** for every fix above; wide-width rendering remains uninspected. Note for regenerations: `site-tools/sprint_gen.py` retains the pre-fix chart geometry and page markup — regenerating pages from it would reintroduce D-3/D-6/D-7 (the .tblwrap wrapping and theme.css pattern would also need reapplication).

---

## Round 6 rendered inspection — SECOND FIX PASS (Dec 19, 2026)

- **Re-inspection:** parent Muse session, live browser, Dec 19, 2026 18:02–18:06 CST, narrow 540 px. **Confirmed fixed (untouched by this pass):** D-3 (Δln Z labels), D-4 (S₈ chart + table, values verified exact), D-6 (search filters), D-7 (glossary), Home, Models. **Still defective: two items**, executed here as F-1 / F-2. Full record: the re-inspection section appended to `reference/sprint-round6-rendered-inspection-record-2026-12-19.md`.
- **F-1 (was D-5) — root cause:** there is **no search-page-specific decorative element** — an exhaustive source audit shows `search.html` carries no inline SVG, no positioned element, and no inline header/body background, and its head + header are byte-identical to the clean `dashboard.html` apart from title/text, the active nav marker, and the D-6 CSS. The only top-right-anchored decoration in the system was the `header.site` SVG ring layer in `theme.css`, which the first pass removed only at ≤640 px. The shipped tree renders Search clean at 540 px in WeasyPrint 70 and Chromium 161 (JS on/off), so the surviving block is that ring layer reaching the device browser by a path the media-query removal did not cover — consistently, a pre-fix cached rendering of the Search page (first page inspected in round 1; every freshly loaded page in round 2 rendered clean under the same served stylesheet, and the ring lives in the shared stylesheet, not the page). Recorded as the consistent explanation, not an observed fact. **Fix: the ring layer is removed from `header.site` at ALL widths** and the redundant ≤640 px background override deleted — no cached-page + fresh-CSS combination can paint it; stars + gradient remain. Grep-verified: no ring SVG data-URI remains in `theme.css`; no other page carried the layer.
- **F-2 (was D-1/D-2) — captions out, cue that renders, hint, scrollbar:** (a) all **11 `<caption>`s** trapped inside wrapped tables (Dashboard 3, Explore 4, Glossary 4) moved out as `<p class="tblcap">` blocks above the wrapper — zero captions remain inside any table; (b) the background-attachment scroll-shadow stack (which did not visibly render) is **removed**, replaced by a positioned right-edge gradient overlay `.tblbox::after` (`pointer-events:none`) on a new non-scrolling `.tblbox` around every `.tblwrap`, shown only when the table overflows (`data-overflow="1"`, set by a small per-page script on load/resize; unconditional at ≤640 px with JS off); (c) a `<p class="tblhint">` "Table scrolls sideways →" follows every box, displayed at ≤640 px under overflowing tables (all wrapped tables with JS off); (d) scrollbar made visible: 12 px height, thumb `--acc-deep` → `--acc` with a surface border, Firefox `scrollbar-width:auto`. Applied to **all 93 HTML pages** (root + docs/ viewers via theme.css; **ai.html's inline style copy patched in step**) by the new idempotent sweep `site-tools/fix_tables.py`. Verified in code: **197 tables = 197 `.tblwrap` = 197 `.tblbox`** on every page; second sweep run changes zero files. Local Chromium render at 540 px: all three Dashboard boxes `data-overflow="1"`, cue opacity 1, hints visible, captions wrap at full width (scrollWidth == rendered width).
- **Durability:** `sprint_gen.py` patched — `data_table()` emits the F-2 pattern natively (tblcap + tblbox + tblwrap + hint) and `page()` carries both cue scripts, so regenerated sprint pages keep F-2. Non-generated pages keep it via `fix_tables.py` (re-run after regenerating docs/ viewers or ai.html). **Regeneration would still drop, precisely:** the D-3 chart-label geometry, the D-6 search filter grid (markup + CSS), and the D-7 glossary cell de-classing — all tree-side fixes the generator retains in pre-fix form (inherited from the first pass's note, unchanged by this pass); the F-1 ring removal lives in theme.css and is regeneration-proof.
- **Ship:** Round 1 pipeline (`sprint_ship.py`) — validate_data gate PASS; link check clean; publication manifest regenerated. Cloudflare deployment **438a0ecd-9e14-49fa-8023-f3828c8a9bac**; GitHub push commit **daa01adcb743134625c2d1e27feb6d3b4be9a187**; repository head at verification **4edd16434aaf9d010d5a34a922a3cd059125f093**, whose tree carries this pass's files byte-exact (verified blob-by-blob via the GitHub API). GitHub Pages initially served the previous build (build lag — the ship's immediate byte-compare warned on every path); after the Pages build settled (status: built), github.io was re-verified serving the new theme.css (ring absent, F-2 pattern present), the new design register, and the new inspection record. Content-verified on BOTH hosts: search.html (no ring layer in the served theme.css; header intact), dashboard.html (tblcap above wrapper, data-overflow script present), theme.css (ring absent; .tblbox/.tblcap/.tblhint present), glossary.html, explore.html, ai.html. Watermark updated by the ship tool. Concurrency: presentation layer only; comms/ untouched (the Round-5 pass had completed its ship before this pass pushed; tree state re-checked immediately before pushing).
- **NOT claimed:** the redesign is **not** fully verified. The parent's **second narrow-width re-inspection is the closing step** for F-1/F-2; this pass's verification level is code + local-engine rendered (WeasyPrint / Chromium headless), not the device browser. **Wide width remains uninspected.**
