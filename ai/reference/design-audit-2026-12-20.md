# Design Audit — Tim Project site, content-first (Dec 20, 2026)

**Commission:** Calvin Lee Johns Sr., Dec 20, 2026 — keep developing the site's design
based on the content of the project; he wants it better. **Scope of this pass:**
audit + staging builds only. Nothing in `site/` was touched; nothing shipped.
**Method:** the shipped tree at `~/workspace/tim-project/site/` read read-only
(structure, byte offsets, heading/id census), the live Cloudflare homepage
fetched and read as a reader meets it, the Dec 19 quality audit and the Round 7
report read first so this pass builds on the record instead of re-litigating it.

**What the content is.** One man, Tim Reynolds, has held one idea since 1998 —
the vacuum is a pressure medium, and gravity, dark matter and dark energy are
its behaviours — and written it into 50+ versions of a would-be unified theory.
Every version has been audited claim by claim, every load-bearing number
recomputed: 800 claims scored in round tallies. The honest headline is double:
the framework is **not** a unified theory (0 of 7 benchmark requirements
derived) **and** a viable dark-energy EFT whose equations genuinely compute —
its best versions tie the leading standard alternative on the data tested so
far. A full-Planck evidence run (D3) is sampling now. And on real galaxy data
the framework's galaxy law fails one galaxy — NGC 2841 — under every law tried,
in the open, with the failure examined five ways. A first-time reader should
feel, in order: *a real question → a straight verdict → the evidence → the
failure, unhidden → a live experiment still running.* That order is the design
brief. Where the current site departs from it is itemised below.

---

## Findings, ranked by reader impact

### 1. The homepage prints its hero, flowchart and scoreboard THREE TIMES — live, now

The home view of `index.html` contains the hero block, Visual 1 (theory
flowchart) and Visual 6 (scoreboard) **three times in a row** (byte offsets
~8.6k / ~24.4k / ~40.0k; `id="start-here"`, `id="visual-1"`, `id="visual-6"`
each occur 3×). Verified in the local tree and on the live Cloudflare page —
a reader scrolling the homepage meets the same question, the same 1,150-unit
diagram and the same six scoreboard cards three times before reaching "What
this project is". ~47 KB of the 224 KB page is duplication, the duplicate ids
are invalid HTML and break the `#start-here` anchor's uniqueness, and the
5-minute path's step 1 ("the idea, diagram below") points into the thicket.
Whatever assembled the home view appended the Round 7 blocks instead of
replacing them, more than once. **This is the worst defect on the site today
and it is not a styling matter — it is the front door.** Fix: one copy of
each block, in story order (build (a) below).

### 2. The galaxy failure — the project's most dramatic honest result — is invisible from the front door

NGC 2841 is the story a reader remembers: the law's own ceiling at the outer
point is 229.6 km/s, the galaxy is observed at 294; the shortfall needs
2.69× the enclosed baryonic mass; it fails under every law tried (RAR RMS
55.51 km/s at the filed inputs), and the examination then tested distance,
inclination, mass-to-light, environment and missed baryons and found the
failure structural — Sanders' 1996 "most difficult case", unchanged. None of
this is on the homepage. The SPARC explorer exists as a separate page and the
reports sit in the library, but the front door never says the theory was
taken to real galaxies and failed one of them in the open. For a site whose
whole credibility is "we show what doesn't work", the failure is content the
design must surface, not file. Fix: a dedicated homepage section (build (a)).

### 3. First-screen order is machinery before verdict

Calvin's standing test: articles, flowcharts and images on the first screen,
no hunting. The homepage passes the letter (hero + flowchart are immediate)
and misses the point: the first *prose verdict* a new reader meets sits
below a flowchart that renders ~1.6 phone screens tall (viewBox 360×1150 —
the Dec 19 audit's judgement call, now compounded by finding 1). The
scoreboard — the answer to the hero's question — is the third act. The
content's own order is question → verdict → evidence → machinery; the page
runs question → machinery → verdict. Fix: a compact chain diagram (four
nodes, ~0.8 screen) carries the flowchart duty on the first screen; the
scoreboard moves up directly under the hero; the full Visual 1 keeps its
place, once, below the story sections for the reader who wants the detail.

### 4. The homepage's only h1 is the generic site title

`<h1>` on index.html is "The Tim Project — UDO-EFT Fact-Checks &
Unification Work" (the banner); the actual headline — "Can one framework
explain the dark universe?" — is an `<h2>`. Search engines, screen readers
and link previews all take the banner as the page's subject. Fix (build
(a)): on the homepage the banner brand renders as styled text and the hero
question becomes the page's single h1 — a homepage-only chrome variant the
ship pass implements in build.py.

### 5. D3 — the live experiment — has no designed presence on the homepage

The one thing on this site that is *happening now* appears on the homepage
only as scoreboard card 5 ("0 — D3 evidence numbers that exist today"). A
returning reader cannot see at a glance what is running, at what stage,
under what conditions. The dashboard does this properly (data-stat stamped:
"RUNNING — Stage C, ΛCDM base; 1 of 5 models gated"); the homepage should
carry the same stamped status as a designed band, with its conditions
(plik_lite stack, conditional on A_Planck = 1.0) stated beside it — status,
not promise, per the standing rule. Fix: D3 status band (build (a)).

### 6. Article pages open with a ~10 KB wall of prose before the title

`docs/claude-bpl-v41-report.html` — the pattern for the library's report
pages — opens `<main>` with the docnav, then a single unbroken meta
paragraph of ~10 KB (the full abstract: score lines, caveats, counter-values,
all in one `<p>`), and only then the article's `<h1>` at byte ~12,038. The
body underneath is genuinely well built — it literally contains a section
called "The plain answer first" — but a reader arriving from a shared link
meets a dense technical wall before they even learn the article's title.
There is no verdict-at-a-glance and no contents list on a 17-page report.
Fix: article front matter — title first, a verdict card (tally rendered as a
labelled bar, what he fixed / what doesn't hold as two short lists, PDF
button), contents anchors into the existing sections (build (b)).

### 7. The homepage view-switcher hides seven-eighths of the page

`nav.main` on index.html switches eight "views" (Home, Last 24 hours,
Version timeline, Claim ledger, Predictions, Models compared, Corrections,
For AI readers) by script. With JS off — and to crawlers and link previews —
the homepage is one 224 KB stack; with JS on, a reader who lands on the
homepage does not know the timeline and ledgers are *in this page* rather
than at their own addresses (most duplicate surfaces that exist elsewhere:
dashboard, docs). Finding 1 suggests the assembly behind it is fragile.
This is a judgement call, flagged for Calvin rather than silently reversed:
build (a) is a single-scroll homepage; DESIGN-NOTES states the two ways the
ship pass can integrate it. (The Dec 19 pill-nav removal is respected —
nothing here restores a destination pill nav; the sidebar is untouched.)

### 8. The document library lists; it does not introduce

`docs.html` (102 documents) is two listings plus a chronological table. A
first-time reader gets no "start with these three" door — the three
highest-value reports (v4.1 audit, the SPARC/NGC 2841 examination, the D2
growth run) are rows among 102. Ranked below the article fix because
articles are where shared links land; recorded here as the next
documents-surface item.

### 9. The SPARC explorer is a visual cousin, not a sibling

`sparc-explorer.html` re-implements its table/chart styling in a page-local
`<style>` block (its own `table.data`, `.tblwrap`, `.chart` rules) instead of
building on theme.css's system. It reads as the same family — the palette is
matched — but every future theme change must be made twice. Integration
note only; the explorer's content design (fiducial default = the failure,
anti-concealment) is right and is not touched.

### 10. ai.html — left alone, on purpose

A whole-record dump for AI readers, honestly labelled and stamped. Its
design brief is completeness, not reading. No change proposed.

---

## What was built in staging (this pass)

- **(a) `index.html`** — redesigned homepage: shipped chrome (sidebar nav,
  footer, theme) verbatim; banner brand as text, hero question as the
  single h1; compact four-node chain diagram on the first screen;
  scoreboard (one copy, shipped content verbatim) directly under the hero;
  D3 status band; the NGC 2841 failure section; a five-stop journey strip;
  the full Visual 1 flowchart + table (one copy) below the story; the
  existing "What this project is / plain verdict / where things stand"
  prose (one copy); reader doors. No view-switcher (see finding 7).
- **(b) `docs/claude-bpl-v41-report.html`** — the real v4.1 + Origins audit
  article with redesigned front matter: docnav, kicker, h1 title, verdict
  card (tally bar with text labels, fixed/doesn't-hold lists distilled
  faithfully from the filed meta summary, PDF/TXT downloads), contents
  anchors; the article body below the front matter is the shipped body,
  unchanged.

Verification and integration notes: `DESIGN-NOTES.md`.
