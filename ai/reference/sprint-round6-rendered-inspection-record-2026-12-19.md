# Sprint Round 6 — Rendered-Inspection Record

**Date:** December 19, 2026, 17:35–17:40 CST (inspection); fixes and this filing same day.
**Inspector:** the parent Muse session, live browser (Calvin's device browser session).
**Instrument:** `reference/sprint-round6-rendered-inspection-pack.md` (the per-page check list prepared by the Rounds 2–6 sprint, which itself had no browser and verified at retrieved + content-checked level only, per CG-DT10).
**Method:** pages rendered in the live browser at a **narrow 540 px viewport** and inspected visually, page by page. Both hosts (tim-project.pages.dev and calvinjohnssr.github.io/tim-project) spot-checked — **identical, including the defects**, so every finding below is a property of the shipped tree, not of one host.
**Overall verdict: NOT CLEAN at narrow width.** Eight defects (D-1…D-8 below), all in the presentation layer; no content errors except the D-4 question, resolved by source check (see D-4). Four page groups verified clean at 540 px.

## Limitations — what this inspection did NOT establish

- **Wide width untested.** The device browser could not be resized, so no wide/desktop rendering was inspected. No wide-width verification is claimed anywhere in this record.
- **Not visually reached:** the wide tables in ai.html §§7–9 (claim / prediction / model tables) and the chronological table at the bottom of the Documents page were present in the tree but the visual pass did not reach them. Their rendering is **unconfirmed**; the same multi-column pattern as D-1/D-2 is suspected, and they receive the same containment fix (D-8), verified in code rather than by eye.
- **The pack URL itself mis-serves on Cloudflare:** `https://tim-project.pages.dev/ai/reference/sprint-round6-rendered-inspection-pack.md` returned the site's SPA fallback page rather than the Markdown file. The pack was nonetheless executed from its filed copy. (Recorded as an observation; the ai/ Markdown-serving behaviour on the Pages host is a known platform quirk of the fallback rule, not a defect fixed in this pass.)

## Findings

### D-1 — Dashboard: D3 per-model status table (6 columns) overflows without a scroll hint
At 540 px, columns 5–6 ("Evidence available", "Unresolved failures") sit off-screen and the table caption is cut mid-word. A sideways drag does scroll the table, but there is **no visible affordance** — nothing tells the reader the table continues. **Disposition: FIXED** — the table is wrapped in the site-wide scrollable containment pattern (D-8) with scroll-shadow edges and a styled scrollbar, so the containment reads as intentional.

### D-2 — Dashboard: D2 evidence table (5 columns) — last column crushed
The 5th column ("Reading under the Amendment 2 claim ladder") renders as a narrow sliver at 540 px. **Disposition: FIXED** — same containment pattern (D-8).

### D-3 — Dashboard: D2 Δln Z bar chart — value labels clipped, axis caption faint
The value labels at the bar ends are partly clipped by the error-bar ticks (the "+" of "+6.11" / "+6.33" / "+6.31" is half-hidden behind the whisker cap). The x-axis caption ("Δln Z vs ΛCDM…") is very small and faint. **Disposition: FIXED** — value labels offset clear of the error bars (labels moved outward past the whisker caps; the negative MF-1 label moved clear on its side), axis caption raised in size and contrast.

### D-4 — Dashboard: S₈ chart — small labels; one apparent data conflict, RESOLVED BY SOURCE CHECK
Axis and row labels are very small at 540 px, and the adjacent table's values wrap awkwardly ("0.789 ± / 0.012" — value and uncertainty split across lines). **Disposition: FIXED** (label sizes raised; numeric cells set to not wrap — value + uncertainty stay on one line).

**Data check.** The inspector read the chart as: DES Y6 0.789, KiDS-Legacy 0.815, **HSC Y3 0.832, Planck 0.812, MF-1 0.786**. That conflicts with the filed record (DES Y6 0.789 ± 0.012; KiDS-Legacy 0.815 ± 0.019; **HSC Y3 0.805 ± 0.018; Planck 0.832 ± 0.013**; MF-1 corrected fiducial S₈ = **0.740**, with 0.786 a superseded pre-correction figure). The chart's source data was read directly from the shipped `dashboard.html` SVG in this pass:

| Row | Chart source (as shipped) | Filed record | Match |
|---|---|---|---|
| DES Y6 | 0.789 ± 0.012 | 0.789 ± 0.012 | ✓ |
| KiDS-Legacy | 0.815 ± 0.019 | 0.815 ± 0.019 | ✓ |
| HSC Y3 | 0.805 ± 0.018 | 0.805 ± 0.018 | ✓ |
| Planck | 0.832 ± 0.013 | 0.832 ± 0.013 | ✓ |
| MF-1 (stack fit) | 0.800 | corrected Stage-5 stack fit | ✓ |
| MF-1 (fiducial, P3-corrected) | 0.740 | 0.740 (P3 correction, Dec 18, 2026) | ✓ |

The chart data **agrees with the filed record on every row**; no 0.786, 0.812, or HSC/Planck swap exists in the source. The inspector's reading was a **misread of the very small labels** (HSC Y3 and Planck values transposed; the MF-1 rows misread) — which is itself the legibility defect fixed above. **No data-accuracy defect is recorded against the chart; the discrepancy is resolved-by-source-check.** The adjacent data table carries the same values and agrees.

### D-5 — Search page: stray decorative block over the header
A large unlabelled solid blue block (~110 × 120 px, curved bottom edge) intrudes from the top-right over the header. Identified in code as the `header.site` decorative ring graphic in `theme.css` (an SVG ring set anchored off-canvas at the top-right, `right -140px / top -180px` at 560 px size): at 540 px it presents as an unlabelled blue mass over the header corner instead of reading as decoration. **Disposition: FIXED** — at narrow width (≤ 640 px) the ring layer is removed from the header background (stars + gradient retained), so nothing decorative overlaps header content; at wider widths it remains inside the header design as before.

### D-6 — Search page: filter labels and controls misaligned at 540 px
"Author / Library / Status" labels sit in one row while the controls wrap inconsistently — the Status dropdown drops to the next row away from its label. **Disposition: FIXED** — the filter row is now a responsive grid (`filters` class): each label sits directly with its control, stacking cleanly at narrow width.

### D-7 — Glossary: "Meaning" column alignment produces ragged breaks
The Meaning (and "Does NOT imply") columns carry the numeric-cell class (`class=n`, right-aligned tabular styling), which at narrow width produces ragged word-by-word breaks. **Disposition: FIXED** — those prose columns are left-aligned plain cells; the numeric class remains only where a cell is actually a number (the glossary's term table already had none).

### D-8 — Sweep: every wide table site-wide gets the containment pattern
The visual pass could not reach the ai.html §§7–9 tables (claims, predictions, models), the Documents page chronological table, or the remaining wide tables on Explore / Models / Home / Reproduce / Search and the docs/ viewer pages. **Disposition: FIXED IN CODE** — every `<table>` in every HTML page of the tree (root pages and docs/ viewer pages) is wrapped in the `.tblwrap` containment: horizontal scroll inside the wrapper, scroll-shadow edge gradients (background-attachment local/scroll), a styled visible scrollbar, and the ≤ 640 px media rule adjusted so wrapped tables render as tables inside the wrapper instead of double-scrolling. Verified in code (wrapper count = table count on every page) — **not** verified by eye; the narrow-width re-inspection (below) is the closing check.

## Pages verified clean at 540 px (no change)

- **Home** — clean.
- **Models** — clean.
- **Documents** — clean at the top of the page (the bottom chronological table was not visually reached; see D-8).
- **AI library (ai.html)** — clean in its top sections (the §§7–9 tables were not visually reached; see D-8).

## Closing step — still open

A **narrow-width re-inspection by the parent browser session** remains the closing step for every fix above: the fixes are verified in code and by content checks on both hosts after shipping, but per CG-DT10 the redesign is **not** called fully verified until the rendered re-inspection passes. Wide-width rendering remains uninspected and unclaimed.

*Filed Dec 19, 2026. Fixes shipped through the Round 1 build pipeline the same day; ship identifiers in the design-change register's execution record and QUEUE item 20.*
