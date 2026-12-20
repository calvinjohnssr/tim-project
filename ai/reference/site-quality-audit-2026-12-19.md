# Site Quality Audit — Tim Project websites, Dec 19, 2026

**Commissioned by:** Calvin Lee Johns Sr., Dec 19, 2026 ~21:22 CST ("check and verify" —
the site feels sloppy the way another of his sites did before its rebuild; audit against
those failure classes).
**Auditor:** Muse, Tim Project side chat. Audit + findings only. No page design or
content was changed by this pass; navigation/header was explicitly out of scope (the
sidebar pass owns it and was in flight during this audit — its drawer chrome is already
in the tree and is noted where relevant, not audited).
**Method:** every claim below was checked against the **served** site on both hosts —
https://tim-project.pages.dev/ (Cloudflare, primary) and
https://calvinjohnssr.github.io/tim-project/ (GitHub Pages) — with HTTP status,
content-type and byte counts recorded, and cross-checked against the source tree at
`~/workspace/tim-project/site/`. Checks ran Dec 19, 2026, ~21:25–21:40 CST. Where the
served bytes and the local tree differ, both are stated (the tree was ahead of both
hosts during the audit because other passes were mid-ship).

---

## Class 1 — Sharing metadata: INCOMPLETE, and no share image exists

Evidence (source sweep of all main pages + served spot-checks):

| Page | og:title/desc/type | og:url | og:image | twitter: card |
|---|---|---|---|---|
| index.html | yes | **no** | **no** | **no** |
| docs.html | yes | **no** | **no** | **no** |
| ai.html | yes | **no** | **no** | **no** |
| docs/*.html articles (~87) | yes (3 tags) | **no** | **no** | **no** |
| dashboard, search, explore, journey, models, reproduce, glossary | **none at all** | no | no | no |

- `grep og:image` across every HTML file in the tree: **0 hits**. There is no share
  image file anywhere in the site tree (no .png/.jpg/.svg at the site root at all), so
  there is nothing to point og:image at. When a link to the site is pasted into
  Facebook, Messenger, X, or a chat app, the preview is built from scraped page text
  with no image and — on 7 of the 10 main pages — no curated title/description either.
- Nothing in the build tooling emits these tags: `site-tools/build.py` and the
  generators contain no `og:`/`twitter:` emission at all. The tags that exist are
  hand-carried in individual page sources, which is exactly how 7 pages came to have
  none. This is the same failure shape as the comparison site's (homepage-only tags,
  no image), one step less bad: here three pages + the docs articles carry the
  partial 3-tag set.
- Every main page **does** carry a hand-written `name="description"`, so plain search
  snippets are covered; it is the social/link-preview layer that is missing.
- Related one-liner: there is **no favicon** — no file and no `rel="icon"` link on any
  page. Served check: GitHub Pages `/favicon.ico` → **404**; Cloudflare → **200
  text/html** (the fallback page, see Class 2), so the browser tab shows the generic
  globe and the CF host serves a 187 KB HTML page as the "icon".

## Class 2 — Discovery: no sitemap, no robots.txt; Cloudflare masks every 404

- `sitemap.xml`: **absent** in the tree. Served: GitHub Pages → **404** (honest).
  Cloudflare → **200, text/html, 187,414 B** — the Pages SPA fallback serving the
  homepage HTML under the sitemap URL. A crawler asking for the sitemap receives an
  HTML page, not a sitemap.
- `robots.txt`: **absent**. Same served behaviour: GitHub 404; Cloudflare 200
  text/html fallback.
- The fallback is site-wide on Cloudflare: a nonsense URL
  (`/no-such-page-xyz`) returns **200 text/html** (the homepage), and
  `/favicon.ico` returns 200 text/html. Cloudflare therefore has **no working 404**:
  every mistyped or stale link lands on the homepage with a success status. GitHub
  Pages returns a proper 404 for the same paths. (This also means any future
  link-rot on the CF host is invisible to status-code checks.)
- "What's new" surface — **present and working**: `recent.json` is served on both
  hosts as `application/json`. Cloudflare copy: 54 entries, newest
  **2026-12-19T21:20:00-06:00** (the SPARC filing — current to within minutes of this
  audit). GitHub copy: 53 entries, newest **2026-12-19T20:47:47-06:00** — one ship
  behind (the known GitHub push lag; it converges on the next successful push).
  The homepage's **Last 24 Hours** view reads this feed in the browser (section at
  byte 31,784 of index.html, linked from the top of the page): from the homepage it
  is **0 extra taps** (scroll), from any other page **2 taps** (Home → section) —
  inside the two-tap bar. ai.html carries a static snapshot of the same feed,
  stamped "as of Dec 19, 2026, 8:47 PM CST" — labelled honestly, but it only moves
  when a pass regenerates ai.html, so it drifts behind the live feed between ships.

## Class 3 — Reading paths for library documents: formatted path is good; the raw path is raw

Traced for the three named documents, phone reader starting at the homepage:

| Document | Formatted form | Taps from homepage | Download beside it |
|---|---|---|---|
| BPL-EFT v4.1 + Origins audit | `docs/claude-bpl-v41-report.html` (styled HTML article, 73,781 B served) | **1** (linked from index.html and from docs.html) | PDF (`docs/files/claude-bpl-v41-report.pdf`, linked from docs.html) |
| v23.2 report + UDO-EFT v23.4 audit | `docs/claude-v232-v234-report.html` (styled HTML article) | **1** (index + docs.html) | PDF, linked from docs.html |
| D2 growth run report | `docs/claude-growth-stages.html` ("Results by Stage", styled HTML article) | **1** (index + docs.html) | **Inconsistent:** the stages doc's own download is a raw `.md` (`docs/files/claude-growth-stages.md`); the PDF belongs to the separate verdict memo (`claude-growth-memo.pdf`) |

- The formatted path is genuinely good: every audited report is one tap from the
  homepage into a styled, viewport-correct HTML article (theme.css, single content
  column) — not a PDF-first or download-first flow. On Cloudflare each such link
  costs one extra hop: every `.html` URL **308-redirects** to its clean-URL form
  (`/docs/claude-bpl-v41-report.html` → `/docs/claude-bpl-v41-report`, 200, same
  bytes). GitHub Pages serves the `.html` URL directly. Minor, but it is a redirect
  on essentially every internal tap on the primary host.
- The **raw path is the friction**: the ai/ Markdown twins and the Code space are
  served as `text/markdown` on both hosts (verified: `ai/reports/friend-paper-bpl-v41/report.md`
  → 200 `text/markdown`, 59,182 B; `code/README.md` → 200 `text/markdown`,
  24,517 B). On a phone that is unstyled raw text with Markdown syntax visible —
  by design for AI readers in ai/'s case, but the **Code space's front door is that
  raw file**: the nav's Code link lands a human reader on 24.5 KB of unrendered
  Markdown. There is no HTML index page for code/ at all (`code/index.html` does
  not exist).
- Docs article template defect: `docs/claude-bpl-v41-report.html` and
  `docs/claude-growth-stages.html` each contain **two `<h1>` elements** — the
  template's title h1 followed immediately by the converted Markdown's own h1
  (heading sequence 1,1,2,2,…), i.e. the title is printed twice at the top of the
  article, once in short form and once in full. `claude-v232-v234-report.html`
  has a single h1 — the template behaviour is inconsistent across generations of
  the docs build.

## Class 4 — First screen at 540px (excluding header/nav, owned by the sidebar pass)

Per main page, from source structure (byte offsets in index.html; block order
elsewhere). The site-title `<h1>` + header block precedes all of these.

- **index** — hero block opens at byte 7,530: the h2 question "Can one framework
  explain the dark universe?", reader-door links ("Start Here" at byte 8,605), the
  "One field, three jobs" section at 9,186, and the Visual 1 flowchart SVG at
  byte 9,561. The flowchart's viewBox is 360×1150, so at 540 px wide it renders
  ~1,725 px tall — **about 1.6 phone screens of diagram** before the prose under
  it. It is substantive content and it is labelled (role="img" + aria-label), but
  the first *prose* a new reader meets sits below a very tall diagram. Also note
  the page's only `<h1>` is the generic site title; the actual headline question
  is an `<h2>` under it.
- **dashboard** — h1 "Research dashboard" then "Progress, in four separate
  dimensions": substantive content starts immediately. Cleanest first screen.
- **explore** — h1, then "Model explorer — curves from the filed integrators":
  substantive immediately; charts are inline SVG (5 on the page).
- **journey / models / reproduce / glossary** — h1 + first section heading:
  substantive immediately. No hero stacks, no banners.
- **search** — h1 + search box first (correct), but the page inlines the **full
  listings of both libraries** below the box (158 KB HTML) as the no-JS fallback;
  first screen is fine, the weight is noted in Class 6.
- **docs** — h1 + the library listings; substantive immediately.
- **ai** — h1 + §1 directly; substantive immediately (it is a reference dump by
  design).
- No page carries a decorative banner, cookie bar, or promo block. Apart from the
  homepage's tall flowchart, the first-screen problem on this site was the header
  itself — which is the sidebar pass's brief, already in flight.

## Class 5 — Consistency: one design language for pages, two for everything else

- **Titles:** main pages follow "X — The Tim Project"; docs articles follow
  "… — Tim Project Documents"; ai.html's title is the site title + a suffix
  ("The Tim Project — UDO-EFT Fact-Checks & Unification Work — Complete Record
  for AI Readers") — long and duplicative in a tab. Two dialects, both systematic.
- **Heading hierarchy:** main pages are clean — exactly one `<h1>` each, no level
  skips (measured on index/dashboard/explore/models). The docs articles break it
  with the double-h1 above.
- **Images/alt:** the main pages use **zero `<img>` elements** — all visuals are
  inline SVG, and the sampled SVGs carry `role="img"` + descriptive `aria-label`
  (the V1 flowchart's label is a full sentence). Alt-text risk is therefore low;
  the gap is that this is a sampled property, not a build-gated one.
- **Stale content in a standing heading:** served ai.html §5 is headed "D3 status
  (in progress — **Stage A results filed**, no evidence numbers yet)". Stage A was
  the pilot; D3 has been in **Stage C** sampling since Dec 18 and the dashboard
  says so. The ai.html snapshot heading lags the operative state — a reader (or an
  AI quoting it) gets a superseded stage. Same class as its Last-24-Hours snapshot
  lag (Class 2): ai.html only updates when a pass regenerates it.
- **Two generations visible:** the Round 7 pages (index/journey/dashboard/models/
  explore) carry the newer visual system (flowcharts, explorer, challenge map);
  docs/ai/code are the older plainer system on the same theme.css. They read as
  one site with a newer front half — not two sites — but the docs article template
  (double h1, no og beyond 3 tags) is visibly the older generation.

## Class 6 — Performance basics: healthy; no pathological assets

Served weights, gzip-compressed, Cloudflare host (raw HTML in parentheses):

| Page | gz | raw | Notes |
|---|---|---|---|
| ai.html | 65,144 B | 216,281 B | heaviest page; it is the whole-record dump by design |
| index.html | 60,284 B | 191,615 B | includes inlined scoreboard + recent feed markup |
| search.html | 34,872 B | 160,797 B | + search-index.json 39,196 B gz (179,757 B raw) fetched by the search JS |
| docs.html | 17,490 B | 98,021 B | 87-document listing |
| explore.html | 17,584 B | 79,771 B | charts are inline SVG, no image payloads |
| theme.css | 7,361 B | 24,350 B | single shared stylesheet |

- No `data:`-URI media, no external scripts or fonts, no render-blocking third-party
  anything. Inline `<script>` counts are small (3–4 per page). Nothing multi-MB is
  inlined anywhere. The 22 MB tree total is the docs/ PDFs (11 MB) and ai/ files
  (6.8 MB), which are downloads, not page weight.
- Verdict: performance is **not** one of this site's problems. The raw-HTML sizes
  look big and compress ~3–4×; on a phone the pages are light where it counts.

---

## Defect list, ranked by reader impact

1. **No share image + incomplete share metadata (Class 1).** Every link shared
   anywhere renders a text-only preview; 7 of 10 main pages don't even supply the
   preview title/description. This is the site's public face in every chat and
   feed — highest impact, and it is the exact failure the comparison site had.
2. **Cloudflare soft-404 (Class 2).** Any wrong/stale link on the primary host
   silently lands on the homepage with a 200. Readers can't tell a link broke;
   neither can our own link checks by status code.
3. **No sitemap.xml / robots.txt (Class 2).** Search engines get no map of a
   580-file publication; on Cloudflare they get HTML served under those URLs.
4. **Code space front door is a raw Markdown file (Class 3).** The nav's Code
   link lands human readers on unrendered `text/markdown`; code/ has no HTML
   index at all.
5. **ai.html standing content goes stale between regenerations (Classes 2, 5).**
   Its D3 heading still says Stage A (Stage C is current) and its Last-24-Hours
   snapshot lags the live feed. ai.html is the page other AIs quote.
6. **Docs articles print the title twice — two `<h1>`s (Class 3/5).** Visible at
   the top of the highest-value reading pages; inconsistent across docs
   generations (v23.2/v23.4 article has one).
7. **GitHub host one ship behind on the live feed (Class 2).** recent.json on
   GitHub Pages lacked the newest entry at audit time (push-lag; converges, but
   a reader on that host sees a staler "what's new").
8. **Homepage headline hierarchy (Class 4).** The page's h1 is the generic site
   title; the real headline is an h2. Plus the 1.6-screen-tall flowchart before
   the first prose — a judgement call, recorded, not counted a defect outright.
9. **No favicon (Class 1).** Generic tab icon; on Cloudflare the icon request
   returns a 187 KB HTML page.
10. **Cloudflare 308 on every `.html` link (Class 3).** One redirect hop per
    internal tap on the primary host. Minor latency/friction.

## Quick wins (one-line metadata/file additions — noted, NOT shipped by this pass)

- Add `og:url`, `og:image`, `twitter:card` lines to the 3 pages that already carry
  og tags, and the 3-tag og set + twitter lines to the 7 that don't — once a share
  image file exists to point at (the image itself is a small build item, below).
- Drop a `favicon.ico` (or an SVG icon + `rel="icon"` line) at the site root.
- Add a minimal `robots.txt` (allow-all + sitemap line) — one small file.
- Fix the ai.html §5 heading text ("Stage A" → current stage wording) at its next
  regeneration — a one-line source edit in the generator input.

## Rebuild proposal — scoped to the evidence only

Not a redesign. Four work items, in impact order:

1. **Sharing kit (fixes #1, #9):** generate one share image (1200×630, the
   scoreboard/verdict card design language already on the homepage), emit the
   complete og + twitter set from **build.py's chrome** for every page — main
   pages, docs articles, code index — so no future page can ship without it,
   and add the favicon. Gate it in validate_data.py (fail the build if a page
   lacks the set), the same fail-closed pattern as the ai/ README gate.
2. **Discovery files (fixes #2, #3):** generate `sitemap.xml` from
   publication-manifest.json at build time (it already enumerates every file)
   and add `robots.txt` pointing at it; add a Cloudflare `_redirects`/404
   configuration so missing paths return a real 404 page instead of the
   homepage — or, if Pages fallback behaviour can't be scoped per-path,
   publish a `404.html` and record precisely which behaviour each host shows.
3. **Code index page (fixes #4):** generate `code/index.html` from
   code/README.md's content through the same docs-article template, so the
   Code destination is a styled page; keep the raw .md beside it for machines.
   While that template is open, fix the double-h1 (item #6) in the same pass —
   one template, two fixes.
4. **ai.html freshness (fixes #5):** stamp ai.html's generated sections with
   the operative D3 stage from data.json at build time (the data-stat pattern
   already exists for other numbers) so its headings can't silently lag the
   dashboard again; keep the snapshot's as-of stamp.

Explicitly **not** proposed: any visual redesign of the Round 7 pages (they
verified clean at phone width tonight), any change to the table system, any
performance work (Class 6 is healthy), and anything touching navigation (the
sidebar pass owns it and lands separately; this audit's first-screen findings
should be re-read after it ships).

— End of audit. Filed as QUEUE item 32 (site quality audit).
