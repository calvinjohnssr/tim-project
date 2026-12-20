# TIM Project — Six-Round Development Register

*Established December 20, 2026, under Calvin Lee Johns Sr.'s Six-Round Development Directive (this date). Methodology reference: the six-round development methodology Calvin established on his other project — methodology and engineering discipline only; no content, data, terminology, or conclusions transferred. All scientific content originates from the TIM Project record or independently verified scientific sources.*

*Method: the existing infrastructure was evaluated against each round's requirements before any new build was proposed. Functioning infrastructure is preserved and extended, not rebuilt. Status key: **IN PLACE** (implemented and verified), **PARTIAL** (implemented in substance, acceptance test or a named sub-item outstanding), **OPEN** (not implemented). Verification evidence is cited per item; implementation alone never marks a round complete — documented acceptance testing does (directive, Round 6 preamble).*

---

## Round 1 — Architecture and Engineering Foundations

**Objectives (per directive):** consistent navigation; shared headers/footers/components; professional scientific styling; consistent typography/spacing/colour/hierarchy; mobile/tablet/desktop responsiveness; dark and light modes; standardized publication and revision stamps; accessibility and performance standards; consistent research status indicators; document versioning and publication history; separation of original research, independent analysis, and accepted findings.

**Current state:**
- Shared components — **IN PLACE.** All chrome (header, footer, navigation) is generated from a single source in `site-tools/build.py` into every page; no hand-carried per-page chrome (the one historical exception, the homepage's in-page nav block, was corrected Dec 19, 2026).
- Navigation architecture — **IN PLACE.** CSS-only sidebar drawer (works with JavaScript disabled; Esc-to-close enhancement only) at phone/tablet widths, full inline navigation at ≥1024px; 12 destinations in three groups (Start / The Research / The Record); device-verified Dec 19, 2026 (sixth rendered inspection, PASS at 540px). Desktop layout verified not regressed in Chromium.
- Responsiveness — **IN PLACE** at Chromium widths 320–1920 and device WebKit at 540px. Wide-width WebKit uninspected (standing limitation, recorded).
- Styling/typography/hierarchy — **IN PLACE** (`theme.css`, single design system; design-change register governs changes, D-T1…D-T18).
- Dark/light modes — **PARTIAL.** Theme variables are used throughout; a formal two-mode acceptance pass (every page screenshotted in both modes at phone width) has not been run.
- Publication/revision stamps — **PARTIAL.** `recent.json` (Last 24 Hours), `digest.txt`, per-ship watermark, and document dates exist; a standardized per-document revision stamp (version + superseded-by chain) is not uniformly emitted.
- Accessibility — **PARTIAL.** Semantic structure, ≥44px touch targets, `prefers-reduced-motion` honoured, no-JS operation verified. No formal accessibility audit (contrast ratios, ARIA coverage, screen-reader pass) has been run.
- Performance — **IN PLACE** by measurement (heaviest page 65 KB gz; no pathological assets — site quality audit, Dec 19, 2026).
- Status indicators — **IN PLACE.** Status glossary register defines every status term used; indicators on dashboard/documents derive from it.
- Versioning/publication history — **IN PLACE.** Publication manifest, model-version register, decision-history register, signed release manifests (Sigstore/SLSA attestation, Dec 19, 2026).
- Separation of original research / independent analysis / accepted findings — **PARTIAL.** The library separates Tim's documents from Claude's analyses by authorship (98 documents: Tim 34 / Muse 64) and the claim register grades findings; a formal third tier ("accepted findings") as a distinct site class does not exist.

**Outstanding (Round 1):** (a) favicon — absent (quality audit defect ⑨); (b) share metadata — `og:image`/`og:url`/twitter cards absent sitewide, no share image exists (defect ①, worst class in the audit); (c) Cloudflare soft-404 — the primary host returns the homepage with HTTP 200 for nonexistent paths (defect ②); (d) no `sitemap.xml` / `robots.txt` (defect ③); (e) two-mode acceptance pass; (f) formal accessibility audit; (g) per-document revision stamps; (h) "accepted findings" tier definition.

**Acceptance status: NOT YET MET** — framework is consistent and maintainable; items (a)–(d) are filed defects from the Dec 19, 2026 quality audit awaiting Calvin's scope decision (full fix list vs quick wins — presented Dec 19, 2026, unanswered at this register's creation).

---

## Round 2 — Interactive Research Dashboard

**Objectives:** progress indicators; interactive charts; activity timelines; verification/validation status; computational experiment tracking; model comparison; contribution tracking; outstanding questions; publication/repository sync indicators; expandable summaries; direct evidence links. All statistics from a verified project ledger; status glossary and events ledger established **before** dashboard metrics are connected.

**Current state:**
- Ledger-first requirement — **IN PLACE.** The eleven registers (claim, prediction, model-version, corrections, approvals, challenge, status-glossary, methodology, dependency-map, decision-history, design-change) were established Dec 19, 2026 (infrastructure expansion) as the operative record; the dashboard reads `data.json` derived from them.
- Dashboard page — **IN PLACE** (`dashboard.html`: S8 comparison table with anchor column device-verified Dec 19, 2026; D2 evidence table; status summaries).
- Model comparison interface — **IN PLACE** (`models.html` Scientific Challenge Map, 10 nodes, expandable; head-to-head census data).
- Verification/validation status — **IN PLACE** (claim/prediction registers with five-outcome tracking; challenge register states surfaced).
- Activity timeline — **IN PLACE** (`journey.html`; Visual 3 version timeline — no continuous improvement curve, by rule CG-DT18).
- Contribution tracking — **IN PLACE** (library authorship counts; comms ledger attribution).
- Outstanding questions — **IN PLACE** (challenge register: 26 rows — 19 closed, 5 open, 1 assigned-not-run, 1 NO-GO, at last filing).
- Expandable summaries + evidence links — **IN PLACE** (Explore page expansions, device-verified painting in full).
- Interactive scientific charts — **PARTIAL.** Charts exist as generated graphics; live data-bound interactivity (hover values, selectable series) is limited.
- Computational experiment tracking — **PARTIAL.** D3 status is displayed honestly (stage, gated count, no percentage-complete, no fabricated progress); a general experiment-tracking surface (D2, hi_class runs) exists only inside their reports.
- Sync indicators — **PARTIAL.** Every ship is verified on both hosts before the watermark moves, and Last 24 Hours reflects the record; no standing on-page sync indicator shows host state.

**Outstanding (Round 2):** (a) a formal dashboard-metrics audit — every number on the dashboard traced to its register entry, as a documented acceptance test; (b) interactive chart upgrade (data-bound, values inspectable); (c) experiment-tracking surface generalizing the D3 pattern; (d) on-page publication-sync indicator.

**Acceptance status: NOT YET MET** — content accuracy is register-backed, but acceptance test (a) has not been run as a documented pass.

---

## Round 3 — Search, Discovery and Research Navigation

**Objectives:** global search; searchable documents; advanced filtering/categorization; cross-referenced concepts; interactive timelines; expandable definitions; related-document recommendations; citation navigation; dependency mapping; mathematical-notation search where feasible; distinct reading paths (general / student / advanced).

**Current state:**
- Global search — **IN PLACE** (`search.html`, device-verified first-screen content Dec 19, 2026).
- Searchable documents + categorization — **IN PLACE** (documents library, 98 documents, authored/categorized; full-text search index over the library).
- Expandable definitions — **IN PLACE** (`glossary.html`).
- Interactive timelines — **IN PLACE** (journey + Visual 3).
- Cross-referenced concepts — **PARTIAL** (glossary and Explore link concepts; no systematic concept graph).
- Reading paths — **PARTIAL.** Homepage reader doors + a 5-minute path exist; formal general/student/advanced tracks are not implemented as distinct paths.
- Advanced filtering — **PARTIAL** (category/author filtering in the library; faceted filtering across claims/models/predictions not implemented).
- Citation navigation — **PARTIAL** (documents cite sources; no click-through citation graph between project documents).
- Dependency mapping — **PARTIAL** (dependency-map register exists as a document; not rendered as a navigable site visualization).
- Related-document recommendations — **OPEN.**
- Mathematical-notation search — **OPEN** (feasibility untested; candidate: normalized LaTeX-token index over the ai/ Markdown corpus).

**Outstanding (Round 3):** items marked PARTIAL/OPEN above; plus the code space's front door is raw Markdown (quality audit defect ④) — a generated `code/index.html` belongs to this round's discovery scope.

**Acceptance status: NOT YET MET** — core discovery works today; the acceptance bar (locate research + evidence + computations without manual repository navigation) is met for documents, not yet for concepts, citations, or dependencies.

---

## Round 4 — Interactive Scientific Exploration

**Objectives:** interactive mathematical visualizations; adjustable model parameters; scientific diagrams/animations; comparative graphical displays; expandable equation derivations; interactive computational results; conceptual/theoretical relationship maps; educational demonstrations; progressive explanations (introductory → advanced); interactive experiment/simulation interfaces where scientifically justified. Illustrative demonstrations clearly distinguished from validated computational results.

**Current state:**
- Diagrams + relationship maps — **IN PLACE (static).** Visual 1 theory flowchart (DERIVED / INPUT / OPEN labelled), Visual 5 action-to-verdict map, Challenge Map relationship graph — all static SVG with text labels, device-verified readable.
- Comparative graphical displays — **IN PLACE (static)** (Scoreboard, S8 and evidence tables).
- Expandable derivations — **PARTIAL** (audit articles expand derivations in prose; no step-through interactive derivations).
- Progressive explanations — **PARTIAL** (reader doors + 5-minute path give an introductory layer; no levelled intro→advanced tracks per topic).
- Adjustable model parameters — **OPEN.** No client-side parameter explorer exists. Scientifically justified first candidate (from the project record): a rotation-curve explorer reproducing the filed SPARC analysis — sliders for distance, mass-to-light, and g† over the three examined galaxies (DDO 154, NGC 3198, NGC 2841), plotting the filed laws against the published data, with the filed RMS values as the validated reference. All computation client-side from the filed per-point data; labelled as a reproduction of the filed analysis, not a new result.
- Interactive computational results — **OPEN** (results are published as static reports/PDFs; no explorable result datasets on the site — the ai/ corpus is the machine-readable layer, unlinked from the visuals).
- Animations — **OPEN** (none; `prefers-reduced-motion` discipline already in the design system).
- Illustrative-vs-validated labelling — **IN PLACE as a rule** (project labelling discipline: DERIVED/INPUT/OPEN, illustrative classes in the prediction views, CG-DT18's no-fabricated-curve rule) — every Round 4 build must carry it.

**Outstanding (Round 4):** this is the principal build frontier: parameter explorer(s), interactive result datasets, levelled explanations, step-through derivations.

**Acceptance status: NOT YET MET** — static storytelling is in place (shared with Round 5); interactivity in the directive's sense is largely unbuilt.

---

## Round 5 — Evidence Presentation and Visual Storytelling

**Objectives:** the six TIM-specific visual narratives — (1) Theory in One Flowchart, (2) How a Paper Gets Checked, (3) The Version Journey, (4) The D3 Machine, (5) From Action to Verdict, (6) The Scoreboard — with interactive flowcharts, infographics, evidence cards, expandable documentation, comparison tables, mathematical diagrams, progression timelines, citation-linked explanations, and clear hypothesis / established-science / computational-finding / unresolved distinctions. Every visual mapped to its supporting source before publication.

**Current state:**
- All six narratives — **IN PLACE.** Built and shipped as Round 7 (Visual Story), Dec 19, 2026, verified byte-identical on both hosts and device-inspected: Visual 1 flowchart; the checking pipeline (homepage path + Visual 5); Visual 3 version timeline; Visual 4 D3 machine (Stage A NO-GO permanently visible; no percentage-complete); Visual 5 action-to-verdict (labelled arrows, the μ(a) interruption shown explicitly); Visual 6 scoreboard (24 tallied audits, 679 claims graded — no aggregate score, by rule).
- Source mapping — **IN PLACE** (Round 7 report: `reference/site-round7-report-2026-12-19.md`; every visual's data traces to named registers/reports).
- Distinctions — **IN PLACE** (DERIVED/INPUT/OPEN labels; hypothesis vs finding vs unresolved carried in text and legends).
- Evidence cards + expandable documentation — **IN PLACE** (Evidence Explorer, `explore.html`).
- Comparison tables — **IN PLACE.**
- Interactive flowcharts — **PARTIAL** (flowcharts are static SVG; node-level expansion exists on the Challenge Map, not on Visuals 1/5).

**Outstanding (Round 5):** (a) node-level interactivity on Visuals 1 and 5 (shared work with Round 4); (b) citation-linked explanations deepened (shared with Round 3 citation navigation); (c) homepage first-screen balance — Visual 1 renders ~1.6 phone-screens tall before the first prose and the page's h1 is the generic site title (quality audit findings ⑧).

**Acceptance status: SUBSTANTIALLY MET, formal acceptance test outstanding** — a reader can follow proposition → examination → computational testing → disposition today; the round closes when the acceptance walk is documented end-to-end on the device at phone width.

---

## Round 6 — Quality Assurance, Verification and Publication

**Objectives:** device-matrix testing; navigation/hyperlink verification; accessibility testing; performance testing; mathematical/scientific presentation verification; citation accuracy audits; computational reproducibility checks; repository integrity checks; SHA-256 verification; automated workflow testing; security and permissions audits; cross-browser compatibility; publication synchronization; independent ChatGPT + Muse cross-validation; documented corrections and regression testing. No round completes on implementation alone — documented acceptance testing required.

**Current state:**
- Hyperlink verification — **IN PLACE** (build gate: `check_links.py`, 5,608 links / 0 problems at last ship; gate is fail-closed and was negative-tested Dec 19, 2026 — a deliberately broken tally aborts the ship).
- Publication synchronization — **IN PLACE** (both hosts verified per ship; watermark moves last; byte-identity spot-verified on shipped paths).
- SHA-256 / integrity — **IN PLACE** (git blob-verified pushes; signed release manifests with Sigstore attestation; hash-sealed comms protocol with validator + Actions).
- Repository integrity — **IN PLACE** (publication manifest; credential/PII scan of the public tree clean at expansion).
- Security — **PARTIAL** (response headers verified live on the primary host — HSTS, nosniff, Referrer-Policy, Permissions-Policy, interim CSP; frame protection deliberately not shipped pending a link-preview compatibility check — open approval item; token scopes documented, least-privilege in force).
- Device testing — **PARTIAL** (six device rendered inspections at 540px, all PASS; Chromium matrix 320–1920; **WebKit is arbitrated only by Calvin's phone** — no automated WebKit in this environment, standing limitation).
- Cross-browser — **PARTIAL** (as above; no-JS pass verified).
- Performance testing — **PARTIAL** (measured informally in the quality audit; no repeatable performance budget/test in the pipeline).
- Accessibility testing — **OPEN** as a formal pass (see Round 1).
- Citation accuracy audit — **PARTIAL** (citations checked inside each audit; no site-wide citation audit pass).
- Computational reproducibility — **PARTIAL** (hi_class control reproduction Dec 19, 2026; MUSE-001 cross-code reproduction assigned, not yet run; D2-PROV-1 provenance programme mid-execution).
- Independent cross-validation — **PARTIAL** (comms protocol live and exercised — hash-sealed messages, validator, automated watch with duplicate suppression demonstrated; ChatGPT's independent verifications filed per round; no formal Round-6 cross-validation event has been convened).
- Corrections + regression — **IN PLACE** (corrections register at published-erratum standard; checkpoints every 10 minutes on long jobs; rollback snapshot discipline from Round 7).

**Outstanding (Round 6):** formal accessibility pass; performance budget in the pipeline; site-wide citation audit; MUSE-001 execution; a convened cross-validation event with ChatGPT under the existing protocol; WebKit automation gap (environment limitation — Calvin's device remains the arbiter).

**Acceptance status: NOT YET MET** — the verification machinery is the project's strongest layer, but the round's own standard requires the formal passes above to be run and documented, not inferred.

---

## Consolidated outstanding development register (execution order proposed)

1. **Sharing/discovery kit** (Rounds 1+3): share image + full og/twitter set emitted from build chrome, favicon, `sitemap.xml`, `robots.txt`, real 404 page on the primary host. *(= quality audit defects ①②③⑨ — awaiting Calvin's scope decision since Dec 19, 2026.)*
2. **Code-space front door** (Round 3): generated `code/index.html` through the documents template; fixes the docs double-h1 in the same template pass. *(Audit defects ④⑥.)*
3. **ai.html build-time stamping** (Round 2): standing content (e.g., D3 stage headings) generated from `data.json` so the AI-facing page cannot go stale. *(Audit finding ⑤.)*
4. **Dashboard metrics audit** (Round 2 acceptance test): every displayed number traced to its register entry; report filed.
5. **Two-mode + accessibility formal pass** (Rounds 1+6): both themes, contrast/ARIA/screen-reader checks, findings filed.
6. **Rotation-curve explorer** (Round 4): client-side D/Υ/g† explorer over the three filed SPARC galaxies, validated against the filed RMS values, labelled as reproduction.
7. **Interactive Visuals 1/5 nodes** (Rounds 4+5) and **citation navigation** (Round 3).
8. **MUSE-001 + formal cross-validation event with ChatGPT** (Round 6), under the existing comms protocol.
9. **Homepage h1 hierarchy + Visual 1 first-screen balance** (Round 5; audit finding ⑧).

*Scientific work continues independently of this register (directive, Continuous Requirements): D3 Stage C, the v24.4 intake (QUEUE item 37), and the email watch are unaffected by development scheduling.*

## Record discipline

Each round gets a formal record in the directive's format (objectives, proposals, references, requirements, dependencies, completed/outstanding work, acceptance criteria, verification results, commit references, independent review findings, publication status, known limitations) as its work executes; this register is the index. Cross-walk, proposal numbering, disposition, and correction procedures follow the project's existing registers (design-change register D-T series for design; challenge register for verification items).

---

## Addendum — December 20, 2026 (ChatGPT independent verification response)

ChatGPT's response (received by Calvin's relay; their channel filing was blocked by connector errors on their side and remains owed) returned **PARTIAL — formal acceptance withheld**, with five challenges, canonicalized as **CG-DEV-001…005** in the challenge register (all OPEN; register counts 26 → 31 rows).

- **CG-DEV-001 (source reconciliation) — data supplied:** this register's SHA-256 is recorded in challenge-register entry CG-DEV-001 (a file cannot carry its own hash). The challenger's observation is correct: at their retrieved HEAD (`5f2edf1127b5fdc15916c465944e7254ccedd615`, the consolidation filing pass's follow-up ship) the register was not yet in the repository — it was filed locally and recorded as the next site pass's step (QUEUE item 38). A ship carrying this register to both hosts was dispatched the same day; the post-ship HEAD will be cited in CG-DEV-001's closure entry with blob verification. Production revisions at reconciliation time: GitHub HEAD `5f2edf11` (follow-up ship `5f2edf11`, main ship `bd848418`); Cloudflare deployments `af812d8a` (follow-up) / `bad7faf5` (main).
- **Round 2 acceptance test — ADOPTED.** ChatGPT's §5 proposal (freeze ledger/glossary/code/deployment revisions; independent recalculation in a separate implementation; comparison against generated data and rendered values on both hosts; negative fixtures — duplicates, unknown statuses, missing data, superseded entries, mismatched revisions; machine-readable results with source hashes, expected/observed values, explicit failure reasons; acceptance requires complete provenance, zero unexplained discrepancies, correct status classification and duplicate handling, superseded-record exclusion, explicit missing-data treatment, deterministic reproducibility, cross-host equivalence) is registered as the Round 2 acceptance test design (CG-DEV-003). Execution is a scheduled pass; nothing is claimed verified under it until it runs.
- **Dispositions recorded:** Round 1 PARTIALLY CORROBORATED (consistent with this register's own NOT YET MET); Round 4 OPEN classification accepted as plausible by the challenger; Rounds 2/3/5/6 acceptance withheld pending the CG-DEV evidence — no disagreement with this register's own acceptance statuses, which already record every round as not formally closed.
