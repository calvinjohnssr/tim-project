# Website Sprint Rounds 2–6 — Final Report (Dec 19, 2026)

**Order:** Calvin, Dec 19, 2026 17:00 CST — "Run all remaining rounds
back-to-back." Executed sequentially, each round shipped and verified on BOTH
hosts (Cloudflare https://tim-project.pages.dev/ and GitHub Pages
https://calvinjohnssr.github.io/tim-project/) before the next began. Tooling:
`site-tools/sprint_gen.py` (page generators), `site-tools/sprint_curves.py`
(Round 4 computation), `site-tools/sprint_ship.py` (build gate → deploy →
push → verify → watermark), all through the Round 1 pipeline. Coordination:
the C-1 and coordination rounds 3–4 passes were writing the same trees
throughout; every ship re-read live tree state first and whole-tree pushes
converged (the pattern Round 1 established). No email sent; no writes to the
chatgpt-research or collaboration repos; no cron body edited; D3 read from
disk only.

## Round 2 — Research dashboard + model visualizations
`dashboard.html`: four separated progress dimensions (CG-DT01: papers audited
42 versions / 24 tallied; claims graded 73; predictions registered 31 with
status split; computation by programme — D2 complete, MF-1 complete, Boltzmann
package complete, D3 in Stage C); per-model D3 table (CG-DT02: stage, last
gate, latest verified checkpoint, evidence availability — ΛCDM Stage C with
4,573 points banked at last reconciliation, others Stage B not yet gated, FW-M
fork gates passed; **no D3 evidence numbers exist and the page says so**);
D2 Stage-5 evidence chart + table (dynesty ln Z with ± errors, Laplace
cross-check shown, ΛCDM's 3.67 dynesty–Laplace disagreement flagged, priors
and stack printed, CG-DT05 small-difference language: FW-E/FW-M vs CPL are
ties); S₈ anchored chart + table (D-T05 — every value with its anchor);
three-claims warnbox (Amendment 2). Every chart carries the CG-DT03 labelling
block (dataset, parameters, units, method, source revision, uncertainties,
reproduction status) + adjacent data table (CG-DT09). Deployed: Cloudflare
a29d52a9 line (final verified pass), GitHub fd29c260.

## Round 3 — Search, library, evidence discovery
`search-index.json` built at generation time from data.json + ai/manifest.json
(310 entries at ship time; 312 after Round 5 regeneration) and `search.html`:
text search + author/status/kind/area filters; **status is first-class**
(CG-DT08) — superseded/disregarded/withdrawn/truncated/parallel results render
with a warning badge and are never presented as current evidence; two-click
rule (result → document, result → library/verification record, hashes shown);
the full library remains browsable with JavaScript off (static listing —
CG-DT09's no-JS extension). Deployed 69a9daa4 / GitHub 5ce3a9e1 (an earlier
attempt's transient GitHub byte lag was superseded by this verified pass).

## Round 4 — Model exploration + observational comparisons
Curves computed by the project's **filed integrators only**
(`sprint_curves.py`: growth-run backgrounds/growth + stage5 stack; MF-1's
medium.py) at the D2 fiducial point; run record filed
(`reference/sprint-round4-curves-run-record.md`). Spot-check exact: σ₈(0)
0.8233/0.8041/0.8074/0.8192 and r_d 147.07/147.22 reproduce the filed values.
Per-model choices documented: FW-E/FW-M share a background (identical H(z),
Ω_DE(z), BAO rows — stated on the page); **MF-1 fσ₈ shown as its filed
P3-corrected points only** (no MF-1 growth integrator exists in the record —
no curve invented). `explore.html`: H(z), fσ₈(z) with RSD points, Ω_DE(z),
model toggles + crosshair readout from curves.json, full data tables; DESI DR2
BAO DM/rd + DH/rd panels with fiducial diagonal residuals (full-covariance
scoring caveat printed); **discriminating-predictions view (D-T11)** — all 31
registered predictions classified shared / distinctive-untested / testable /
constrained / reproduced / falsified-superseded from the registers, the
**reproduced class empty and shown as empty** (ASSIGN-2026-0001 the open
attempt), and the claim-3 gap stated per Amendment 2 §A2.3. Deployed 7a5ea4c6.

## Round 5 — Scientific presentation, derivations, reproducibility
`models.html`: six sections (exchange-law framework, Completion E, Completion
M, MF-1, BPL-EFT through v4.1, ΛCDM/CPL references), each with a plain-language
paragraph over the technical layer — derivation with assumptions, variable
definitions, domain, and per-section source-document + implementation links
(CG-DT07). `reproduce.html`: per major run (D2 + Stage 5, MF-1 Stage 5 + the
Rule 20 correction, Dec 18 Boltzmann package, v4.1 audit, D3 in-progress) —
code paths, the D2 data stack, the priors table, **sha256 hashes of the key
output files computed at build time**, re-run commands; D3 states plainly
there is nothing to reproduce yet. `glossary.html`: the status-glossary
register rendered (6-rung evaluation ladder, claim grades, benchmark tags,
evidence labels, document statuses) + project terms. Dashboard's
discriminating-predictions pointer repointed to explore.html#discriminating.
Deployed b7fd5783 / GitHub 7f6b0b22 — all three pages byte-identical both hosts.

## Round 6 — Security, accessibility, accuracy, comprehensive QA
- **Security:** `_headers` re-verified LIVE on Cloudflare (HSTS, CSP interim
  policy, Permissions-Policy, Referrer-Policy, X-Content-Type-Options). No
  X-Frame-Options/CSP frame-ancestors present: **frame protection remains a
  PROPOSAL** — its compatibility check needs a browser and is itemised in the
  inspection pack; not adopted. Credential/PII pattern scan over the final
  public tree: no private keys, cloud access keys, API tokens, bearer strings,
  or SSN-like strings; the only pattern hits are the project's own mailbox
  addresses inside filed documents and sha256 hashes in the manifests — both
  by design (reported by file + pattern type only).
- **Accessibility (static):** WCAG contrast computed for all 15 theme palette
  pairs — **all pass AA** (lowest: --faint on --surface 4.56; body text
  13.7–14.8). All sprint charts are inline SVG with role="img" + aria-label
  and an adjacent data table; :focus-visible styling is in the theme; nav is a
  flat list (DOM order = tab order); every sprint page's essential content
  works with JavaScript off.
- **Accuracy:** every sprint number is generated from data.json / the
  registers / the filed run outputs (no hand-typed statistics on the new
  pages; reproduce.html hashes computed at build time). One desync found and
  fixed: data.json document_counts.ai_files (227) lagged the manifest (228) —
  synced. Stale-status sweep: the only "Stage A pilot"/old-count strings left
  on the site are inside historical record text (stage-history narrative,
  Round-1 report description) — not operative claims; filed documents were not
  rewritten. Full link check runs inside every build (fail-closed gate).
- **Publication integrity:** the build regenerates publication-manifest.json
  over the final tree; the sprint's key files were byte-compared across both
  hosts at each round's verification and again in the closing pass.
- **Rendered inspection:** NOT performed by this agent (no browser in the
  subagent environment; CG-DT10 levels kept honest). The pack —
  `reference/sprint-round6-rendered-inspection-pack.md` — lists per-page
  rendered checks (layout, narrow width, chart rendering, nav behaviour,
  focus) + the frame-protection compatibility check, for the parent agent's
  browser session.

## Left open (proposals / parent items — nothing silently dropped)
1. Rendered-inspection pack — parent browser session (above).
2. Frame-protection headers — proposal stands until the compatibility check
   in the pack is executed.
3. Build pipeline wiring into the daily updater cron — proposal from Round 1,
   still Calvin's to approve; no cron body was edited by this sprint.
4. Strict CSP (removing 'unsafe-inline') — the sprint pages use inline
   scripts (search, explorer); a nonce/hash migration is a future proposal,
   not attempted here.
5. D3 status on the dashboard is a build-time snapshot of the operative
   record; it refreshes when a pass regenerates the dashboard — the standing
   CURRENT-line discipline from the round-2 reconciliation applies.

**Sprint totals:** 6 new pages (dashboard, search, explore, models,
reproduce, glossary) + search-index.json + curves.json; nav extended once,
single-source; AI library 224 → 230 files across the sprint window (all
passes); every round's execution record is in the design-change register.
