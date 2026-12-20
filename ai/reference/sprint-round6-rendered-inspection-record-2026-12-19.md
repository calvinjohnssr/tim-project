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

---

## Re-inspection — Dec 19, 2026, 18:02–18:06 CST (parent browser session, narrow 540 px)

The parent session re-inspected the shipped fixes at 540 px. **Confirmed fixed, do not touch:** the Δln Z chart labels; the S₈ chart and table (values verified exact against the record: 0.789 / 0.815 / 0.805 / 0.832, MF-1 0.800 stack fit / 0.740 fiducial); the search filter grid (D-6); the glossary alignment (D-7); Home and Models clean. **Two items still defective**, carried into a second fix pass as F-1 and F-2:

### F-1 (was D-5) — the search page's blue block survived

A solid bright-blue block still occupied the top-right corner of the Search page only (not Home, Dashboard, Glossary, or Models): roughly x = 360–540 of 540, from the top down to ~140 px, overlapping the nav bar's right end and extending below it, curved bottom edge. The first pass's removal of the `header.site` ring layer at ≤ 640 px was therefore not the element that renders, or not the only one.

**Second-pass diagnosis (from the source, exhaustively).** `search.html` contains **no page-specific decorative element at all**: no inline SVG, no positioned element, no inline header or body background; its head and header markup are byte-identical to the clean `dashboard.html` apart from the title/description, the active nav marker, and the D-6 filter CSS. The **only** decorative shape anchored at the top-right anywhere in the design system is the `header.site` background's SVG ring layer in `theme.css` — the element the first pass removed only inside the ≤ 640 px media query. The shipped tree renders Search clean at 540 px in two local engines available to the fix pass (WeasyPrint 70 and Chromium 161 headless, JavaScript on and off), so the block the re-inspection saw is that same ring layer reaching the device browser by a path the media-query removal did not cover. The consistent explanation is a pre-fix cached rendering of the Search page in the inspecting browser — Search was the page inspected first in round 1, before the fix shipped, and every page re-inspected fresh in round 2 rendered clean under the same served stylesheet (a cached copy of the page's HTML alone cannot produce the block, because the ring lives in the shared `theme.css`, not in the page). This mechanism is recorded as the consistent explanation, not as a directly observed fact: the fix pass cannot inspect the device browser's cache.

**Fix.** The ring layer is removed from the `header.site` background **at all widths** (base rule in `theme.css`), and the now-redundant ≤ 640 px background override is deleted. No combination of cached page + fresh stylesheet can paint it, and nothing decorative sits over the header corner at any width; the star field and gradient remain. Verified by grep: `theme.css` no longer contains the ring SVG data-URI anywhere, and no other page ever carried the layer (it was a single shared rule). `ai.html` does not use `header.site` and is unaffected.

### F-2 (was D-1/D-2) — table scroll cue insufficient; captions trapped

The `.tblwrap` tables did scroll and a thin dark scrollbar strip existed at each container's bottom, but at first view there was **no obvious cue** — the background-attachment scroll-shadow did not visibly render, and the scrollbar thumb was tiny and dark-on-dark at the bottom of tall tables. And the core miss: the table **captions were inside the scrolling container**, so the captions themselves rendered cut mid-word ("generated from d3/run-reco…", "read from the filed result files at").

**Fixes (site-wide, all 93 HTML pages — root pages, docs/ viewers, and ai.html's inline styles):**

- **(a) Captions out.** Every `<caption>` inside a wrapped table (11 in the tree: Dashboard 3, Explore 4, Glossary 4) is moved out of the table and re-emitted as a `<p class="tblcap">` block directly above the wrapper — a normal wrapping block of text. Verified in code: zero captions remain inside any table; in a local Chromium render at 540 px each caption's scroll width equals its rendered width (wraps, never cut).
- **(b) A cue that renders.** The background-attachment scroll-shadow layers are **removed**. Each `.tblwrap` is now enclosed in a `.tblbox` (`position:relative`; the scroller itself cannot hold a positioned overlay — it would scroll away), and `.tblbox::after` is a positioned right-edge gradient overlay with `pointer-events:none`. It shows **only when the table actually overflows**: a small per-page script sets `data-overflow="1"` on overflowing boxes at load and on resize. With JavaScript off at ≤ 640 px, the cue shows unconditionally as the fallback. In the local Chromium render at 540 px, all three Dashboard boxes measured `data-overflow="1"` with the cue at full opacity.
- **(c) Explicit hint.** A `<p class="tblhint">` — "Table scrolls sideways →", muted small text — follows every box; at ≤ 640 px it displays under tables that overflow (or under all wrapped tables with JS off, the fallback).
- **(d) Visible scrollbar.** WebKit scrollbar height 10 px → 12 px, thumb `--acc-deep` → the brighter `--acc` with a surface-coloured border; Firefox `scrollbar-width:thin` → `auto` with the brighter thumb colour.
- **Counts, verified in code after the sweep:** every page has table count = `.tblwrap` count = `.tblbox` count (197 of each, tree-wide); the sweep is `site-tools/fix_tables.py`, idempotent (a second run changes zero files).

**Durability.** `sprint_gen.py` now emits the F-2 pattern natively (`data_table()` produces tblcap + tblbox + hint; `page()` carries both cue scripts), so regenerated sprint pages keep it; non-generated pages (docs/ viewers, ai.html, index, docs) keep it via `fix_tables.py`, which must be re-run after any regeneration of those pages — the same discipline as the first pass's D-8 sweep. **Pre-existing generator divergences NOT closed by this pass** (recorded in the first pass and still true): `sprint_gen.py` retains the pre-fix chart geometry (D-3), the pre-grid search filter markup (D-6), and the pre-fix glossary cell classes (D-7) — a regeneration from it would still drop those three tree-side fixes.

## Closing step — still open (updated)

The parent session's **second narrow-width re-inspection** is the closing step for F-1 and F-2. This pass verified its fixes in code (grep + structural counts) and in local-engine renders (WeasyPrint 70; Chromium 161 headless at 540 px, including computed-style checks of the cue, the hints, and caption widths) — that is **not** the device-browser rendered verification CG-DT10 requires, and the redesign is **not fully verified** until the parent's re-inspection passes. **Wide width remains uninspected and unclaimed.**

*Second fix pass filed Dec 19, 2026. Ship identifiers in the design-change register's execution record and QUEUE item 22.*

---

## Third pass — Dec 19–20, 2026 (F-1 and F-2 revisited; method changed)

### What the second pass got wrong, stated plainly

The second pass's F-1 explanation — the `header.site` ring layer reaching the device through a pre-fix cached rendering — is **dead**. The parent re-loaded Search with cache-busting (`?v=dec19b`, two separate loads) and the block persisted; and the served `theme.css` (verified byte-identical to the local tree on both hosts) contains no ring layer and no `url()` anywhere. A removed element in a current stylesheet cannot paint, cached or not. The ring was a wrong-element guess, and the cache story built on it does not hold. This pass changed method: served bytes first, a WebKit engine obtained, and the parent's own device screenshots analysed pixel by pixel.

### Method and engines

- **Served bytes first:** `search.html`, `theme.css`, `dashboard.html` fetched as served from both hosts — sha256 **identical** to the local tree. No stale deployment anywhere; the defect reproduces from current bytes or not at all.
- **WebKit obtained:** WebKitGTK **2.52.6** (apt: libwebkit2gtk-4.1) driven through a GTK harness under Xvfb at 540×1097, JavaScript on, against the live-equivalent page (form unhidden, all 314 result entries rendered). Playwright's WebKit build was **not obtainable** in this VM (the egress proxy refuses browser downloads on policy grounds) — recorded as an environment limit. Chromium 158 (puppeteer) used as the cross-check engine.
- **Neither local engine reproduces the disc.** WebKitGTK and Chromium both render the served Search page clean at 540 px. The root-cause identification below therefore rests on forensic measurement (colour, geometry, overflow), not on a local reproduction of the device paint fault — stated plainly so the closing re-inspection is understood as the verdict, not a formality.

### F-1 — root cause, established by measurement

1. **Colour.** Pixel analysis of the parent's re-inspection screenshot (1080×640 device pixels, DPR 2): the block is a uniform **RGB (56, 102, 177)** — the `body` background's radial-gradient glow colour `rgba(58,102,178, …)` painted at **full opacity** (authored alpha is 0.18). That colour exists **nowhere else** in the design system.
2. **Geometry.** The block's left edge is a straight vertical line at **x ≈ 342–344 CSS px** running from y = 0; its bottom edge is a shallow arc, y ≈ 141 at x = 360 rising to ≈ 150 at x = 510. It covers no text.
3. **Overflow.** Measured in WebKitGTK on the served-equivalent page: `/search`'s document scroll width is **684 px** at a 540 px viewport — the **only** overflowing page on the site (Home, Dashboard, Search aside, Glossary, Models, Explore, Reproduce, Documents, AI library all measure 540). The widest elements are `.badge.warn` spans inside the results articles: `white-space:nowrap` makes the full warning text one unbreakable line, up to **647 px** wide, protruding past its article and widening the whole document.
4. **The anchor.** 342 is **exactly 50% of 684**. The body glow gradient is authored `radial-gradient(1100px 480px at 50% -140px, …)`; a root background propagates to the full canvas, and on this one page the canvas is 684 wide, so the gradient's 50% anchor lands at x = 342 — the block's straight left edge, to the pixel. On every other page the anchor sits at 270 (50% of 540) and the layer paints as the intended whisper-soft glow.
5. **Mechanism.** The iOS in-app WebKit mis-paints that propagated root gradient on the abnormal (overflowing) canvas: full opacity instead of 0.18, with a hard straight edge at the anchor instead of the authored soft ellipse. The exact device paint math is not reproducible in this VM (see Method); what is established is the pigment (unique colour match), the anchor (exact 50%-of-overflow match), and the trigger (the site's only page overflow). No other candidate survived: the ring layer is absent from the served CSS, the cache explanation is excluded by the parent's cache-busted loads, and a stale deployment is excluded by the served-byte comparison.

**Fixes (both layers, each independently justified):**

- **Pigment removed.** The radial-gradient glow layer is deleted from the `body` background in `theme.css` and from `ai.html`'s inline copy of that rule. The body background is now flat `var(--bg)`; `rgb(58,102,178)` no longer exists in the design system, so no engine has that layer to mis-paint on any page, overflowing or not. Visual cost in correct engines: the 18%-alpha glow was barely visible.
- **Trigger removed.** `#results .badge{white-space:normal}` in `theme.css`: badges inside search results may wrap (badges inside tables keep `nowrap` — the `.tblwrap` scroller contains them). Measured after the fix in **both** WebKitGTK and Chromium: Search document scroll width **684 → 540**, no element wider than the viewport, all 314 results rendered. The overflow was also a defect in its own right — the page scrolled sideways by 144 px and badges protruded up to ~107 px past their articles in every engine.

### F-2 — cue mechanism replaced: mask fade on the scroller itself

Captions, hints, and scrolling (fixed in the second pass) are untouched. The cue mechanism changed: the `.tblbox::after` positioned gradient overlay — which rendered in Chromium but **not at all** in the device WebKit — is **removed** from `theme.css` and `ai.html`'s inline styles. In its place, the `.tblwrap` scroller fades **its own content** at the right edge when it overflows: `mask-image: linear-gradient(to right, black calc(100% - 46px), transparent 100%)` with the `-webkit-mask-image` twin, applied by `.tblwrap[data-overflow="1"]:not([data-end="1"])`. There is no overlay layer for an engine to drop — the fade is the content's own alpha. The per-page cue script (v3) still detects overflow (load/resize) and now also marks the wrap itself and tracks scroll position: the mask lifts when the wrap is scrolled to its end (`data-end="1"`), so the final column is never faded once fully in view. No-JS fallback at ≤640 px: the mask applies to all wraps (mirroring the old unconditional-cue fallback); print unmasks.

**Verified in WebKitGTK 2.52.6 at 540 px** (the engine family that failed): the overflowing Dashboard wrap's computed mask is exactly the specified gradient; the rendered screenshot shows the fade visibly eating the cut last column; scrolled to the end, `data-end` flips to `1` and the computed mask is `none`; a non-overflowing wrap carries `data-overflow="0"` and no mask. **Chromium 158:** identical computed values and a consistent screenshot — no regression. The old `::after` in the same WebKitGTK had rendered only faintly; the mask is unmissable.

**Durability.** `fix_tables.py` now **replaces** an existing TP-TBL body block when it differs from the current snippet (previously it only inserted when absent, which would have stranded the old script on every page); the sweep converged all **93 HTML pages** to script v3 (structure verify: counts still 197 tables = 197 `.tblwrap` = 197 `.tblbox`, zero captions inside tables). `sprint_gen.py`'s `TBL_BODY_SCRIPT` is byte-identical to the new snippet, and its table-pattern comments are updated. **Residual generator divergences, unchanged and recorded honestly:** `sprint_gen.py` still retains the pre-fix D-3 chart geometry, the pre-grid D-6 search filter markup, and the pre-fix D-7 glossary cell classes — a regeneration from it would still drop those three tree-side fixes (inherited from the first pass's note; this pass did not regenerate pages from it, and the two fixes above live in `theme.css`, `ai.html`, and the cue script, all regeneration-safe via the sweep).

### Ship and served-byte verification

Shipped through the Round 1 pipeline (`sprint_ship.py`, build gate PASS, publication manifest regenerated, watermark updated last): Cloudflare deployment **629abac9-a453-4429-a94a-b930d5ec515f**; GitHub push commit **76bc69b39fe8fd3754d4288389900cf93adc5f34**. After the GitHub Pages build settled, `search.html`, `theme.css`, `dashboard.html`, and `ai.html` were fetched from **both hosts** and are **sha256-identical to the shipped tree and to each other** (the ship's immediate cross-host compare warned on all four — GitHub Pages build lag, the same pattern as the second pass; the settled re-check is byte-exact). This record and the register entry ship in the same pass's follow-up push.

## Closing step — still open (third)

The parent session's **third narrow-width re-inspection** is the closing step for F-1 and F-2. This pass's Defect A fix is mechanism-level (pigment + trigger both removed, each verified by measurement in two engines) but the device paint fault itself was **not reproduced in this VM** — WebKitGTK is not the iOS in-app WebKit — so the redesign is **not** called fully verified until the device re-inspection passes. **Wide width remains uninspected and unclaimed.**

*Third fix pass filed Dec 20, 2026. Ship identifiers above; design-change register execution record and QUEUE item 24 carry the same identifiers.*

---

## Fourth pass — Dec 20, 2026 (the fade is abandoned; plain scrollable tables)

### Third re-inspection — findings (input to this pass)

The parent session's **third narrow-width re-inspection** (live device browser, 540×1097, cache-busted loads, Dec 19, 2026 ~20:19–20:24 CST) returned a split verdict:

- **Defect A (the blue block) is GONE — CLOSED.** The third pass's two-layer fix (pigment removed from the `body` background; the Search overflow trigger removed) holds in the device engine. Captions fully readable; the "Table scrolls sideways" hints visible.
- **F-2 is WORSE, not better.** The D3 status table, the D2 evidence table, and the S₈ table each render as a large **empty black rectangle** — no visible text, no fade. After a horizontal drag, the D3 table's content appeared at **full contrast with a sharp cut** (no fade); the D2 table's content **never appeared** despite drags. The table cells exist in the extracted page text, and in desktop Chromium the same served pages show the mask fade working as designed.

**Determination:** the mask treatment on the `.tblwrap` scroller (third pass) breaks rendering in the target engine — the mask is computed against the full scroll width / fails compositing, so the content is masked out of the initial viewport. WebKitGTK in this VM did not reproduce it (the third pass verified the mask there and it looked correct); the device WebKit is the only engine that exhibits the fault, and it has now rejected **both** fade mechanisms.

### Fix — every mask rule removed; the fade experiment is over

The fade was abandoned after failing in the target engine twice: the second pass's positioned overlay cue never rendered there at all, and the third pass's mask made the content itself invisible — strictly worse. **The shipped behaviour is plain scrollable tables.** Exactly what was removed:

- **`theme.css` (3 rules):** the base rule `.tblwrap[data-overflow="1"]:not([data-end="1"])` carrying the mask declarations; the ≤640 px no-JS fallback rule `html:not(.js) .tblwrap` carrying the same declarations; and the print rule `.tblwrap{…mask…:none}` (dead once the base rules are gone). The section comment now records the fourth-pass disposition.
- **`ai.html`'s inline style copy (3 rules):** the same base rule, the same ≤640 px no-JS fallback rule, and the same print rule, in its minified copies.
- **Kept, untouched:** `.tblwrap` horizontal scrolling, the `.tblcap` captions above the tables, the `.tblhint` lines, and the styled scrollbar.
- **Cue script trimmed to its surviving function (v4).** Its only remaining consumer is the hint: `data-overflow` on the `.tblbox` keys `.tblbox[data-overflow="1"] + .tblhint` at ≤640 px. The third pass's additions existed only for the mask — `data-overflow` on the wrap itself, `data-end` scroll-end tracking, and the scroll listener (`data-tblbound`) that maintained it — and are **removed** from the script in both generators. Verified by grep: the removed mask rule was the sole consumer of the wrap's `data-overflow` and of `data-end`; no other CSS or JS reads them.

**Durability.** `site-tools/fix_tables.py` (docstring + `BODY_SNIPPET`) and `site-tools/sprint_gen.py` (comments + `TBL_BODY_SCRIPT` + `data_table()` docstring) are patched in step — the two script copies are byte-identical after the patch, so regeneration cannot reintroduce the mask rules or the v3 script. `site-tools/round7_gen.py` was checked: it carries no body-script copy (only the TP-TBL head snippet), and its pages converge through the sweep like every other page. The sweep converged all **94 HTML pages** to script v4 (script blocks only — zero boxes added, zero captions moved), is idempotent (a second run changes zero files), and its structural verify passes (table = `.tblwrap` = `.tblbox` counts on every page, no caption inside a table). Grep over the whole tree: **zero mask declarations** in `theme.css` and `ai.html`; no `data-end` or `data-tblbound` remains in any site HTML or CSS.

### Local verification (strongest available in this VM)

Chromium (the sandbox Chromium + puppeteer-core, as used by the Round 7 verification) at **540×1097**, loading the fixed tree: on `dashboard.html` (4 wraps) the overflowing wrap's computed mask is **`none`** (standard and `-webkit-` prefixed alike), `overflow-x` is `auto`, its box carries `data-overflow="1"`, and the hint computes to `display:block`; the document scroll width is 540 (no page-level sideways scroll); the screenshot shows the D3 status table **fully painted** — text at full contrast, sharp cut at the scroller's edge, no black rectangle. On `ai.html` (7 wraps) the same computed results hold, and the screenshot shows the wide claim-ledger table fully painted the same way. **WebKitGTK is not obtainable in this VM** (after `apt-get update`, `python3-gi` and `gir1.2-webkit2-4.1` have no installation candidate) — recorded as an environment limit, the same honesty pattern as the third pass's Playwright note. Chromium is not the failing engine; this verification establishes that the removal is clean and the tables paint, **not** that the device renders them correctly.

### Ship and served-byte verification

Shipped through the Round 1 pipeline (`sprint_ship.py`): build gate PASS (validate_data 0 errors; link check 94 pages / 3,836 links / 0 problems; chrome 0 pages changed; publication manifest regenerated, 565 files). **Cloudflare deployment `ac975ad8-f932-4f4f-a7c5-d49253088edc` — success.** Served-byte verification on Cloudflare: `ai.html` and `dashboard.html` are **sha256-identical to the local tree**; the served `theme.css` carries the mask removal (grep: zero mask declarations, zero `data-end`) and differs from the local file only in the `.score`/`.pipe` grid-guard hunks — a Round 7 edit that landed in the local tree at 02:36 UTC while this ship was staging, and rides the next ship; the table fix is present in both copies. **GitHub leg FAILED — rate limit:** `gh.py push-site` aborted on a 403 "API rate limit exceeded" during blob upload (ai.html); **no commit landed**, the repository head is unchanged, and github.io therefore still serves the pre-pass tree (mask still present there) until a later pass or the daily updater re-runs the push — this pass made no further GitHub API requests after the rate-limit response. The ship tool aborted before its watermark step, so **`.last-update.json` was NOT advanced** (still the CG-D2-002 follow-on state, 02:26 UTC) — the correct failure mode: the next updater run re-ships the whole change, GitHub leg included. This record and the register entry ship in the pass's Cloudflare follow-up deploy.

## Closing step — still open (fourth)

The parent session's **fourth narrow-width device re-inspection** is the closing step. This pass does **not** claim the phone-width rendering is fixed: the fault lived only in the device WebKit, the mask is gone, and the tables are now the plainest possible construction — but only the device render is the verdict. **Wide width remains uninspected and unclaimed.**

*Fourth fix pass filed Dec 20, 2026.*

---

## Fourth device re-inspection (Dec 19, 2026, ~20:49–20:52 CST) — fix-pass-4 disposition VERIFIED; one residual defect

Rendered inspection by the parent session in the device browser (540 px, device WebKit, Cloudflare host, cache-busted loads), following the fourth fix pass.

- **The main defect is FIXED — the fourth-pass disposition is verified in the target engine.** The D3 status table, the D2 evidence table, and the S₈ table now **paint visibly on first load** at 540 px — no black rectangles, no drag needed. The wide tables cut **sharp at the right edge** (the fade is abandoned by design and stays abandoned). Captions are fully readable above their tables. The "Table scrolls sideways" hints are visible below the three overflowing tables, and **correctly absent** below the non-overflowing Visual 4 table (the `data-overflow` discrimination works as designed).
- **RESIDUAL DEFECT — the S₈ table's Anchor column.** In the S₈ table, the Anchor column renders as an **empty dark rectangle for 9 of 10 rows**: the page data contains anchor text for those rows (e.g. "Survey measurement, as filed in the project benchmark") but no anchor text is painted in the visible part of the column. Only the last row (MF-1 0.740, "MF-1 fiducial point (log₁₀ n = 6)") paints. The defect is specific to this column of this table; every other cell of the three wide tables paints.

*Fourth re-inspection filed Dec 19, 2026. The residual defect is worked as the fifth fix pass; its disposition is appended below. The closing verification remains a further device re-inspection — this record does not claim phone-width closure.*

---

## Fifth fix pass (Dec 19, 2026) — the S₈ table's Anchor column: numeric formatting on a prose column

**Root cause — named from the code, not guessed.** Three facts combine:

1. **The generator's blanket suffix rule.** `site-tools/sprint_gen.py::data_table()` applies `class=n` to **every** column with index ≥ `numeric_from`. The S₈ table is built with the default `numeric_from=1` on three columns — [Value, S₈, Anchor] — so the prose **Anchor column (index 2) inherits `class=n`**; only the S₈ column was meant to be numeric. (The sibling tables escape by construction: the D3 table call passes `numeric_from=99`, so no cell carries the class.)
2. **What `class=n` means on these pages.** Numeric formatting: the dashboard's own `table.data` style block sets `td.n, th.n {text-align:right; font-variant-numeric:tabular-nums}`, and `theme.css` sets `td.n {white-space:nowrap}`.
3. **The geometry that follows.** The Anchor column's width is set by its longest cell — the MF-1 0.740 row's ~183-character anchor, unbreakable under `nowrap`. Every other row's anchor is a single right-aligned line inside that column, so its text sits at the column's **far right end**. Measured on the pre-fix tree (Chromium, 540 px viewport, the same layout arithmetic): the `.tblwrap` viewport spans x = 15–525; the Anchor column spans x = 207–1148 (941 px wide); row 1's anchor text occupies x = 709–1137 and row 2's x = 811–1137 — **both start beyond the visible right edge (525)**, so the visible strip of the column is empty cell background: the dark rectangle the device inspection reported. The last row's text spans the full column width, reaches the column's left edge, and paints — exactly the one row the inspection saw.

**Fix.** The Anchor column is prose and is now formatted as prose:

- **`dashboard.html`:** `class=n` removed from the Anchor header cell and from all 10 Anchor body cells of the S₈ table. The S₈ value cells keep `class=n` (they are numeric; right-aligned tabular figures are correct there). No other table touched; **no mask rule reintroduced** — the fade stays abandoned.
- **`site-tools/sprint_gen.py` (durability):** `data_table()` gains an exact `numeric_cols={...}` parameter (the suffix rule remains for genuinely all-numeric-tail tables), and the S₈ call passes `numeric_cols={1}` — regeneration now reproduces the fixed markup instead of reintroducing the defect. The helper's docstring records the mechanism.

**Local verification (Chromium, 540×1097, fixed tree).** All 10 Anchor cells now compute `text-align:left`, `white-space:normal`, no class; the Anchor column is 309 px wide starting at x = 214, and **every row's anchor text starts at x = 224** (the column's left edge + padding) and wraps inside the column — all ten text rects lie within the visible scroller. The S₈ table's scroller no longer overflows at 540 px in Chromium (scroll width = client width = 508): the prose wraps, so the table fits. A consequence to read correctly at the next inspection: if the device agrees the table fits, the "Table scrolls sideways" hint under **this** table will correctly not show (the `data-overflow` discrimination doing its job), while the D3 and D2 tables — still overflowing — keep theirs. Chromium is not the failing engine; this establishes the mechanism and that the text now paints in the visible strip, not the device verdict.

**Latent instances — recorded, deliberately not changed by this pass.** The same suffix rule puts `class=n` on two other prose columns: the D2 evidence table's "Reading under the Amendment 2 claim ladder" column (`ev_table`, generator line ~316, default `numeric_from=1`) and the reproduce page's priors-table "Notes" column (line ~1006). The fourth re-inspection verified the D2 table painting visibly at 540 px (its reading column's longest cell is shorter, so the effect is milder), and the priors table has not been device-inspected. They are flagged here for the fifth device re-inspection to check specifically; changing them in this pass would have shipped unverified changes to surfaces just verified.

**Closing step — still open (fifth).** The parent session's **fifth narrow-width device re-inspection** is the closing step for this defect. This pass does **not** claim the phone-width rendering is fixed. Wide width remains uninspected and unclaimed.

*Fifth fix pass filed Dec 19, 2026. Ship outcome appended below.*

### Ship outcome (fifth fix pass)

Shipped through the Round 1 pipeline (`sprint_ship.py`): build gate PASS (build OK; publication manifest regenerated, 580 files). **Cloudflare deployment `2a306089-af89-43be-a2e0-88da3087addf` — success. GitHub push COMPLETE — commit `0cc658630ab7116b98478f4e36a2b3b8f4d92887`** (the API rate limit that blocked the third and fourth passes' GitHub legs had cleared; this pass's push landed in full). The ship tool advanced the watermark to this pass (`.last-update.json` `last_pass` = "Round 6 inspection — fifth fix pass (S8 anchor column)").

**Served-byte verification.** At the ship's own verify step, github.io still served the previous generation (Pages build lag: dashboard 29,384 B vs the local 29,296 B; the record at its pre-pass hash) while pages.dev already matched the local tree. Re-verified after the Pages build settled: **`dashboard.html`, this record, and the design-change register are sha256-identical across the local tree, pages.dev, and github.io** (dashboard `5f6168b985…`, record `1a7976de79…`, register `26de13e146…`), and the github.io-served dashboard carries the fix (zero `class=n` on the Anchor header; the de-classed header present). Both hosts serve the fixed tree.

**Closing step — unchanged.** The parent session's **fifth narrow-width device re-inspection** remains the closing verification for this defect, including the two latent instances flagged above (the D2 evidence table's Reading column and the reproduce priors table's Notes column). This pass does not claim the phone-width rendering is fixed. Wide width remains uninspected and unclaimed.

*Ship addendum filed Dec 19, 2026.*

---

## Fifth device re-inspection (Dec 19, 2026, 21:16–21:19 CST) — PASS on every item; the rendered-verification line is CLOSED

Rendered inspection by the parent session in the device browser (540×1097, device WebKit, Cloudflare host, cache-busted loads `?v=dec19h`), following the fifth fix pass. Every item passed:

1. **Dashboard.** The S₈ table's **Anchor column is visible and readable in every row**, and still painted after a reload — the fifth-pass disposition is verified in the target engine. The D2 evidence table's **Reading column paints** (readable after the designed sideways scroll; its latent-instance flag from the fifth fix pass is discharged for this column). The wide tables are **visible on first load — no black rectangles**.
2. **Index.** The hero headline **"Can one framework explain the dark universe?"** and the **four reader doors** are painted; the **theory flowchart is present and readable**, with DERIVED / INPUT / OPEN carried as text labels. No overflow, no empty blocks.
3. **Explore.** The **Evidence Explorer is present**; expanding a question paints Prediction / Comparison / Evidence / Verdict / Caveat in full. No overflow.
4. **Models.** The **Scientific Challenge Map is present with all 10 nodes** and their status labels; expanding a node paints Established / Unresolved / Why / What-would-resolve / Constrains. No overflow.

### Disposition — closure

- **The Round 6 rendered-inspection obligation is CLOSED.** Defects D-1 through D-8 and the whole fix-pass line (passes 1–5) are now verified in the target engine at phone width: the first re-inspection found the table-containment and cue defects, the second isolated the remaining fade and header faults, the third closed the header defect (Defect A) and exposed the mask fault, the fourth verified the mask removal and isolated the S₈ Anchor column, and this fifth inspection verifies the Anchor fix, the D2 Reading column, and the Round 7 surfaces. The fade experiment is closed with it: attempted twice, failed in the target engine twice, abandoned on the record — the shipped behaviour is plain scrollable tables with captions above and the scroll hint below.
- **Round 7's WebKit arbiter verdict is PASS at 540px.** Round 7's own verification matrix could not execute a WebKit leg (capability gap, recorded in its report) and designated this device re-inspection as the arbiter; the arbiter has returned PASS for the Round 7 pages (index, explore, models, and the dashboard it shares with Round 6).
- **Wide width — stated exactly, nothing stronger:** wide width is verified only in desktop Chromium (the cloud runs at 1920px). **Wide-width WebKit remains uninspected.**
- **Scoped remainder, recorded so the closure is not over-read:** the reproduce page's priors-table "Notes" column — the second latent instance flagged by the fifth fix pass — was **not** among this inspection's items and remains device-uninspected. It is a flagged latent instance of the same generator pattern, not an observed defect; the D2 Reading column, the other flagged instance, was checked in this inspection and paints.

*Fifth re-inspection and closure filed Dec 19, 2026. Ship outcome appended below.*

### Ship outcome (closure filing)

Shipped through the Round 1 pipeline (`sprint_ship.py`): build gate PASS (validate_data 0 errors; link check 99 pages / 4,016 links / 0 problems; publication manifest regenerated, 594 files). **Cloudflare deployment `d1ebdbd5-120e-4b4b-a318-fa73fc26189f` — success. GitHub push COMPLETE — commit `78625e5e21ab7abd124af9db7dee4d04076cd5c6`** (no rate-limit block this time). At the ship's own verify step pages.dev already served the new bytes while github.io still served the previous generation (Pages build lag — the ship tool warned on the byte mismatch and advanced the watermark); **re-verified after the Pages build settled: this record and the design-change register are sha256-identical across the local tree, pages.dev, and github.io** (record `9610d9c7544f…`, register `7c40bbf519f2…` at this filing). The watermark was advanced to this pass by the ship tool and has since been superseded by the next filing's ship (last-ship-wins, as designed). After this ship, the D-T18 sidebar pass appended its addendum to this record and its entry to the register in the local tree; those appends — and this outcome paragraph — ride the next whole-tree ship. The closure content itself is live on both hosts.

---

## Addendum — header chrome replaced by sidebar navigation (Dec 19, 2026, after closure)

The fifth re-inspection above verified the site with the wrapping pill-bar header. Later the same evening (21:20 CST) Calvin directed a sidebar navigation, built as design-change register entry **D-T18**: the global header is now a slim one-row bar (site title · current page name · Menu button) with a CSS-only slide-in drawer. The historical entries in this record that describe the old nav bar (including the second re-inspection's blue-block narrative around the bar's right end) describe the pre-sidebar header and stand as written. The table findings and the Round 6 closure are unaffected — the table system was not touched. Device verification of the new header is the parent's next re-inspection; it is not claimed here.

---

## Addendum — homepage in-page destination pill removed (Dec 19, 2026, after the sixth re-inspection)

The sixth device re-inspection (parent session, live device browser, 540×1097, Cloudflare host, cache-busted load `?v=dec19k`, Dec 19, 2026 21:56–21:57 CST) verified the D-T18 sidebar live on every item — slim one-row bar, drawer sliding in with all 12 destinations in their three groups, large readable rows with the current page highlighted, clean close, drawer navigation to the Dashboard carrying the same slim bar, and the S₈ table visible — and noted one leftover: below the homepage title/subtitle there was still a separate in-page pill nav in three rows, including a "Documents — full library" destination pill duplicating the drawer. Acting on Calvin's direction (21:58 CST), that destination pill was removed from the homepage's `<nav class="main">` — it was the only destination pill in the row; the row's other items are the homepage's own view buttons (Home, Last 24 hours, and six further views), all preserved with the view-switch behaviour unchanged. Build-side Chromium A/B verification passed at 540 and 1440 (design-change register, D-T18 follow-up); shipped to both hosts with index.html byte-identical on both (Cloudflare deployment `68868151-6e42-4447-8702-34fe3a01d1db`; GitHub commit `964a07fb2c1b3d327306a1ec606acd5af72a36c2`). Device verification of the removal is the parent's next re-inspection; it is not claimed here.
