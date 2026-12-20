# Build-Gate Hardening — Report (Dec 20, 2026)

Staging pass only. Nothing in `site-tools/` or `site/` was modified
(verified: the live `site-tools/validate_data.py` still hashes to the
base copy's SHA-256, 87554604…). Integration into the live pipeline
is a later pass. All work is in
`~/workspace/tim-project/site-staging/gate-hardening/`.

## Deliverables

| File | What it is |
|---|---|
| `validate_data.py` | The hardened validator: the current tool **verbatim** (data + `--pages` modes byte-identical in behaviour — regression-diffed, see evidence/) plus an appended structure-gate section and a `__main__` dispatch for the new modes. The only structural edit to the original text is that dispatch block. |
| `validate_data.py.orig` | Pristine base copy (SHA-256 875546046440842e7c2e9825b7b58b62478cab616b077fcda0dd0937bc905a — matches the live tool). |
| `gate_section.py` | The appended section on its own, for review before integration. |
| `census.csv` | Check H: all 115 generated pages with h1 count, duplicate-id count/names, heading skips, fragment refs/errors, drawer status, failed checks. |
| `census.md` | Census summary, homepage first. |
| `fixtures/` | Clean fixture tree + five defect-injected variants. |
| `evidence/` | Raw outputs of every run cited below. |

New modes: `--structure SITE [--profile shipped|design-v2]`,
`--census SITE [--out FILE]`, `--parity LEFT RIGHT`,
`--idempotence SITE WORKDIR`. All fail closed (exit 1 on any error).

## Per-check status (ChatGPT §9 lettering)

**A — Duplicate identifiers. IMPLEMENTED, TESTED.**
Regex id census per page; any id occurring >1 time is a named
`A DUP_ID` error. Live tree: **1 page fails — the homepage**, with
`start-here` ×3, `visual-1` ×3, `visual-6` ×3. Negative test neg-a
(injected second `visual-6`): gate fails with `A DUP_ID` (+ the
consequent C and E errors). Clean fixture: passes.

**B — Build idempotence. IMPLEMENTED, TESTED END-TO-END.**
`build.py` accepts `--site`, so the full double-build ran in this
sandbox against two scratch copies of the live tree (evidence/
idempotence.txt): both builds clean, and the outputs are
**byte-identical except the documented volatile allowlist** —
exactly two JSON fields of `publication-manifest.json`, the UTC
build timestamps `generated` and `build.built_at` written by
build.py's `main()`. The manifest's inventory hash (computed over
file hashes) is *not* allowlisted and matched, so no content drift
hides in the allowance. The component-duplication leg compares
id/component counts input → output: **the build introduces zero
duplication** — the homepage triplication is present in the build's
*input* (the sprint-generated body content) and carried through
unchanged (×3 → ×3, reported as INFO). Diagnostic consequence: the
triplication's fix belongs to the content-generation layer / the
design-v2 replacement, not to build.py's chrome step. Exit 0.

**C — Component cardinality. IMPLEMENTED, TESTED, TWO PROFILES.**
Signatures counted in index.html; exactly 1 required. Shipped
profile: hero `id:start-here`, scoreboard `id:visual-6`, Visual 1
`id:visual-1`, nav marker `TP-NAV:BEGIN`, footer marker
`TP-FOOT:BEGIN`, D3 band as the scoreboard stat card
(`stat-v:"D3 RUNNING"` — the shipped homepage has no dedicated D3
section), featured challenge `id:ngc2841`. Design-v2 profile: same
except the D3 band is `id:d3-now`. Live homepage under the shipped
profile: **hero ×3, scoreboard ×3, visual-1 ×3, featured-challenge
×0 — FAIL**; nav, footer, D3 card ×1 pass. Design-v2 staging
homepage under its profile: **all 7 components exactly once —
PASS**. Negative test neg-c (footer block removed): fails with
`C CARDINALITY … "footer" … occurs 0 times`.

**D — Heading hierarchy. IMPLEMENTED, TESTED. Scope stated:**
D1 (exactly one `<h1>`) gates **all 115 pages**, fail-closed —
§9H requires the template repair to be verified library-wide.
D2 (no downward level skip, e.g. h2→h4) gates **template-controlled
pages only** (the 12 root pages + `code/index.html`, whose headings
the build/sprint templates own); on docs/ article pages — author
content converted from source documents — skips are recorded in
the census and printed as warnings, not gate errors. Live tree:
**64 pages fail D1** (55 with 2 h1, `docs/claude-v3.html` with 5,
8 with 0 — the zero-h1 pages are Tim email/document pages, listed
in census.md); **0 heading skips anywhere**, gated or recorded.
The homepage itself passes D (h1 = 1). Negative tests: neg-d1
(second h1 injected) fails `D H1_COUNT`; neg-d2 (h3→h4 promotion
creating an h2→h4 skip on a root page) fails `D HEADING_SKIP`.

**E — Fragment integrity. IMPLEMENTED, TESTED.**
Every `href="#x"` and `href="page.html#x"` must resolve to exactly
one element with that id in the target page; 0 = unresolved,
>1 = ambiguous, both named `E FRAGMENT` errors. Live tree: **1 page
fails — the homepage**, whose three reader-nav `#start-here` links
are ambiguous (3 targets) *because of* the triplication: check E
independently catches the same defect from the reader's side.
Every other page's fragments resolve, including the cross-page
`explore.html#discriminating` and `models.html#visual-5`.
Negative test neg-e (injected `#no-such-target`): fails
`E FRAGMENT … unresolved`. Clean fixture: passes.

**F — JavaScript-independent navigation. IMPLEMENTED, TESTED.**
The canonical destination set is read at gate time from the
reference homepage's sidebar drawer (`nav.tp-drawer`); every page's
own drawer — static HTML, checkbox-driven, no JS — must carry the
same set modulo its `../` prefix; a page with no drawer fails
`F NAV_MISSING`. The drawer carries **13 links: 12 HTML
destinations + `digest.txt`** (this reconciles the "sidebar's 12":
the HTML destinations number 12). Live tree: **0 failures** — all
115 pages carry the complete drawer.

**G — Dual-host parity. TOOL IMPLEMENTED; LIVE RUN IS A SHIP-TIME
ITEM.** `--parity LEFT RIGHT` accepts two directories or two
http(s) base URLs: it compares the publication-manifest inventory
hash, the sha256 of every manifest file (712 files), and the
essential rendered values (dashboard.html's `data-stat` map —
claims 73, predictions 31, documents 102, ai_files 320,
code_files 84, generated date — plus the footer D3 stamp and
footer counts from index.html). Demonstrated locally
(evidence/parity-*.txt): site vs a byte-identical copy → **0
differences, exit 0**; site vs a copy with one rendered value
perturbed (claims stat 73 → 999) → **fails**, naming both the file
hash difference and the essential-value difference. Running it
against the two live hosts belongs to the ship pass, which owns
deployment verification.

**H — Template-wide census. DELIVERED.** `census.csv` enumerates
all 115 generated pages (12 root + 102 docs + code/index) with
per-page h1 count, duplicate ids, heading skips, fragment status,
drawer status, and failed checks; `census.md` summarises with the
homepage first.

## Census headline

- **115 pages enumerated.**
- Homepage (shipped): fails **A** (3 ids ×3), **C** (hero/scoreboard/
  Visual 1 ×3, featured challenge ×0), **E** (3 ambiguous fragment
  refs). Passes D, F. The triplication is caught independently by
  A, C, and E.
- Library: A-fail **1** page · D1-fail **64** pages · D2-fail **0** ·
  E-fail **1** page · F-fail **0**.
- Design-v2 staging homepage: passes **all** checks under its
  profile — the design ship, when it lands, turns the homepage's
  A/C/E failures off at the source.
- The live tree therefore fails the hardened gate today (74 errors:
  64 D1 + 4 C + 3 A + 3 E), which is the honest state of a tree
  whose double-h1 sweep and homepage replacement are already
  queued repairs. The gate's job is to keep them from coming back
  once fixed — and to fail the build the day any of them does.

## Negative-test summary

| Fixture | Injection | Result |
|---|---|---|
| clean | none (dv2 homepage + shipped root pages + 1 clean docs page) | **PASS**, exit 0 |
| neg-a | duplicate `id="visual-6"` in homepage | FAIL — `A DUP_ID`, `C CARDINALITY`, `E FRAGMENT` (ambiguous) |
| neg-c | TP-FOOT block removed from homepage | FAIL — `C CARDINALITY` footer ×0 |
| neg-d1 | second `<h1>` in dashboard.html | FAIL — `D H1_COUNT` |
| neg-d2 | h3→h4 promotion (h2→h4 skip) in dashboard.html | FAIL — `D HEADING_SKIP` |
| neg-e | `href="#no-such-target"` in a docs page | FAIL — `E FRAGMENT` unresolved |

Raw outputs: `evidence/neg-*.txt`. One process note: the fixture
tree initially failed E on cross-page fragments pointing outside
the 4-page fixture (`explore.html#discriminating`,
`models.html#visual-5`) — a fixture-completeness artefact, fixed by
building the fixture from the full root-page set; the gate was
behaving correctly throughout.

## Integration notes (for the later pass)

1. Drop `validate_data.py` into `site-tools/` (the original modes
   are untouched; build.py's two invocations are unaffected) and
   add to build.py, after the `--pages` gate:
   `validate_data.py --structure SITE --profile shipped`
   (switch the profile to `design-v2` in the same pass that ships
   the design-v2 homepage).
2. Run `--parity` against both hosts post-deploy (ship-time), and
   `--idempotence` on pipeline changes.
3. The gate will fail the build until the double-h1 sweep (64
   pages) and the homepage replacement land — that is the intended
   fail-closed behaviour, and the order of those repairs is a
   scheduling decision for the parent, not something this pass
   pre-empts.
