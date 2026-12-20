# Design Notes — design-v2 staging pass (Dec 20, 2026)

Staging only: `site-staging/design-v2/`. Nothing in `site/` was modified,
nothing shipped, no repo or comms writes. Contents:

| File | What it is | Size |
|---|---|---|
| `design-audit.md` | Content-first audit of the live site, findings ranked by reader impact | 9,775 B |
| `index.html` | Redesigned homepage (drop-in replacement for `site/index.html`; single-scroll + anchor strip, approvals #17) | 43,085 B |
| `docs/claude-bpl-v41-report.html` | The real v4.1 + Origins audit article with redesigned front matter (drop-in for `site/docs/claude-bpl-v41-report.html`) | 84,226 B |
| `theme.css` | Byte copy of the shipped stylesheet, so the staging pages render standalone. **Not a deliverable** — the ship pass uses the live theme.css plus the dv2 block (below) | 24,350 B |

## What changed, and why the content calls for it

**Homepage (`index.html`)** — audit findings 1–5, 7.
- **One copy of everything.** The shipped home view prints the hero, Visual 1
  and Visual 6 three times each (~47 KB of duplication, triplicated ids). The
  staging page carries each exactly once. Chrome (TP-NAV sidebar block,
  TP-FOOT), the Visual 6 scoreboard and the full Visual 1 flowchart + table
  are **byte-verbatim extracts** of the shipped blocks — no content was
  rewritten, only deduplicated and re-ordered.
- **Story order.** Hero (question) → 30-second chain → scoreboard (verdict) →
  D3 status band (live) → NGC 2841 failure → journey strip → full flowchart →
  the existing prose ("What this project is / The plain verdict / Where things
  stand / The five headline numbers", verbatim). The page now runs the way
  the content argues: question, verdict, evidence, failure, machinery.
- **First screen.** The hero is followed by a compact four-node chain
  (medium → field → three jobs → testing) built as cards with text status
  chips — a flowchart-grade summary at ~0.8 phone screens instead of the
  1.6-screen diagram before any verdict. The full Visual 1 remains on the
  page, once, below the story sections.
- **Anchor strip (approvals #17).** Directly under the hero, a slim strip
  of five plain anchor links — Verdict · D3 · NGC 2841 · Journey ·
  Flowchart — jumping to the page's own sections (`#visual-6`, `#d3-now`,
  `#ngc2841`, `#the-journey`, `#visual-1`). Plain anchors: works with
  JavaScript disabled. The hero's fuller in-hero contents list stays as
  built; the strip is the persistent jump row Calvin asked for in place
  of the switcher.
- **The h1 is the headline.** The banner brand renders as styled text
  (`.dv2-brand`, visually identical to the shipped banner h1) and "Can one
  framework explain the dark universe?" is the page's single `<h1>`.
- **D3 band.** A designed status band stamped with the dashboard's own
  data-stat values (RUNNING — Stage C, ΛCDM base; 1 of 5 models gated),
  stating what D3 is, that no numbers exist yet, and the conditions the
  numbers will carry (plik_lite; A_Planck = 1.0). Status, not promise.
- **NGC 2841 section.** New, written from the filed record (SPARC run +
  examination): the 294 vs 229.6 km/s ceiling breach as the headline number,
  RMS 55.51, the 2.69× mass factor, the five ways out tested, Sanders 1996.
  Links to the SPARC explorer (failure is its default view), the run report
  and the examination.
- **Journey strip.** Five stops (1998 → first audit → plain verdict → v4.1 →
  now), each 1–2 lines, linking to journey.html.

**Article (`docs/claude-bpl-v41-report.html`)** — audit finding 6.
- The ~10 KB single-paragraph abstract that sat **before** the title is
  gone from the body's opening. In its place: docnav → verdict card →
  contents → body. The card carries the kicker (Audit report · Dec 19, 2026 ·
  Operative), the article's full title as its heading, a two-sentence plain
  answer, both score lines as labelled tally bars (segments are colour;
  counts are text — the site's standing rule), "What he fixed" / "What
  doesn't hold" lists, and the PDF button. Every number in the card is taken
  from the filed abstract and is recomputed in the body below it; the full
  abstract text remains where it already lives (the page's meta/og
  description and the PDF).
- Contents: anchor list generated from the article's own 14 body sections
  (ids added to the h2s — the only body change besides removing the wall).
- The body from "The plain answer first" to the end — all six tables, the
  claims summaries, the companion-files endnote — is byte-faithful to the
  shipped article.

## Verification (executed here, no browser engine)

Static suite over both staging pages — **all pass**:
- exactly one `<h1>` per page; **no duplicate ids** (the shipped homepage
  has three each of `start-here` / `visual-1` / `visual-6`);
- complete metadata set on both (description, og:title/description/url/
  image, twitter:card, favicon links — the TP-META block is verbatim);
- every relative link target exists at its ship location (staging paths
  resolved against the real `site/` tree and `site/docs/`); every in-page
  fragment link resolves to an id in the same page;
- no fixed width/min-width over 540 px anywhere outside media queries and
  max-width rules (the first sweep's apparent hits were `@media` breakpoints
  and the nav's `max-width:880px` — re-checked with context, none are real);
- no `mask-image` anywhere (standing rule); all wide tables remain inside
  `.tblwrap` scrollers (homepage 1/1, article 6/6);
- sidebar drawer + footer chrome present and byte-identical to shipped.

**Ship-time closure items (NOT done here — no browser engine in this
environment, stated honestly):** rendered check at 540 px and desktop on
both hosts after integration; WebKit/device inspection per the standing
Round 6/7 practice (Calvin's phone is the arbiter); the in-page visual check
of the tally bars and chain cards at 320 px.

## What the ship pass must do to integrate

1. **theme.css:** fold the two pages' `<style>` blocks (`.dv2-*`, ~40 rules,
   theme variables only) into theme.css as one marker-delimited
   "DESIGN-V2" block, and remove the inline copies. No existing rule is
   modified by either block.
2. **Homepage:** replace the homepage's content in the index generator
   with the staging page's `<main>` content — **one route only
   (approvals #17, Calvin's decision, Dec 20, 2026): the homepage is
   single-scroll and the view-switcher is retired.** The switcher's other
   destinations already exist as their own surfaces (dashboard, journey,
   models, documents, AI library) or as sections of this page reached by
   the anchor strip; do not reintroduce the switcher and do not slot this
   in as one view among several. One build detail remains: the banner on
   the homepage needs the brand-as-text variant (build.py conditional
   for index only) so the hero question can be the h1.
3. **Article template:** the front matter is generated per-article from data
   the build already has (score lines and the abstract are in data.json's
   document entries) — implement it in the docs-article template, not as a
   one-off edit of this file, so all 100+ articles gain it; the h2-id
   anchoring and contents list generate from the converted body. Apply to
   report-class articles first; Tim's own documents keep their plainer
   front matter unless Calvin says otherwise.
4. Re-run the standard gates (validate_data incl. the page-meta gate,
   check_links) and the both-hosts byte checks; update the watermark last,
   per standing practice.

## Deliberately NOT changed

- **The sidebar navigation** — approved by Calvin, byte-verbatim. The
  homepage pill nav does not come back in any form; the in-page contents
  strip in the hero is anchor links to sections of the same page, not a
  destination nav.
- **The view-switcher** — flagged as finding 7 with a recommendation
  during the audit; **Calvin decided Dec 20, 2026 (approvals #17):
  retired.** The homepage ships single-scroll with the anchor strip
  under the hero; the switcher does not come back.
- **Visual 1 and Visual 6 content** — wording, numbers and labels verbatim;
  only placement and count changed.
- **The table system** — no fade, no mask, scrollers untouched.
- **The SPARC explorer and ai.html** — audit notes only (findings 9, 10).
- **No new numbers anywhere.** Every figure on both staging pages is
  traceable to the filed record (scoreboard, D2/D3 record, SPARC run,
  NGC 2841 examination, v4.1 audit abstract).
