# Known-Defect Register — Tim Project Websites

**Established:** Dec 20, 2026, with the design ship (approvals register #17).
**Governing policy (adopted Dec 20, 2026):** the hardened structure gate
(`site-tools/validate_data.py --structure`, checks A–H) fails any ship on NEW
violations or on violations on pages the ship touches. Pre-existing census
defects ride in this register, which **may only shrink**. When the register
reaches zero the gate is absolute — no weakening the validator, no silent
exemptions; any future transition policy must be explicit, narrow,
documented, and removed upon correction.

## Census before the design ship (Dec 20, 2026, pre-ship tree)

115 pages enumerated (12 root + 102 docs + code/index). Structure gate:
**74 errors**.

| Check | Failing pages | Detail |
|---|---|---|
| A — duplicate ids | 1 | index.html: `start-here` ×3, `visual-1` ×3, `visual-6` ×3 (homepage triplication) |
| C — component cardinality | 1 | index.html: hero ×3, scoreboard ×3, visual-1 ×3, featured-challenge ×0 |
| D1 — exactly one h1 | 64 | 55 pages ×2 h1; docs/claude-v3.html ×5 h1; 8 Tim pages ×0 h1 (tim-hiclass-missing-links-email, tim-ngc2841-examination-email, tim-ngc2841-fifth-force-email, tim-ngc2841-missing-variable-email, tim-udo-eft-v243, tim-udo-eft-v244-void-protocol, tim-v232-report, tim-v234-summary) |
| D2 — heading skips | 0 | — |
| E — fragment integrity | 1 | index.html: three reader-nav `#start-here` links ambiguous (same defect as A, from the reader's side) |
| F — JS-independent navigation | 0 | — |

Filed census: `design-ship-census-before-2026-12-20.csv` (this library).

## What the design ship cleared (Dec 20, 2026)

- **A, C, E (homepage):** the triplicated homepage was replaced wholesale by
  the single-scroll design (approvals #17). Each component now appears
  exactly once; the anchor strip (Verdict / D3 / NGC 2841 / Journey /
  Flowchart) provides section jumps without the retired view switcher.
- **D1 (all 64 pages):** the docs front-matter generator
  (`site-tools/docs_frontmatter.py`) applied the title rule in generated
  HTML — the first h1 is the title and is kept; every later body h1 is
  demoted one level; the 8 zero-h1 Tim pages gained a `header.site` title
  block from their data.json entries. **The original source artifacts and
  their scientific text are not altered; the byte-preservation claim
  applies to the source files, not to the generated HTML.** This is a
  structural transformation of generated pages, recorded as such.

## Census after the design ship (Dec 20, 2026)

115 pages. Structure gate: **0 errors**. A-fail 0 · D1-fail 0 · D2-fail 0 ·
E-fail 0 · F-fail 0. Every page carries exactly one h1. Filed census:
`design-ship-census-after-2026-12-20.csv` (this library).

## Register state: EMPTY — 0 open defects

Before: 74 gate errors across 66 pages. After: 0. The register opens empty
by construction of this ship; from here it may only be added to by a future
census that finds a defect a ship does not clear, and entries leave only by
being fixed and re-censused. The build gate (`build.py` Gate 3) is
fail-closed with no baseline exemptions.

## Carried observation (not a gate defect)

`fix_tables.py --check` reports table/wrap count notes on 8 newer-template
docs pages (claude-hi-class-adoption-report, claude-hiclass-missing-links,
claude-ngc2841-examination, claude-ngc2841-fifth-force-fix,
claude-ngc2841-missing-variable, claude-run-sparc-report,
claude-udo-eft-v243-report, claude-udo-eft-v244-void-protocol-report): their
tables were never wrapped in the scroll pattern. This is a rendering-style
note, not an A–H structure check; it predates this ship (recorded in the
Dec 20, 2026 consolidated and package-publication passes) and is unchanged
by it. It is recorded here for transparency and is **not** a register
defect; a table-wrapping repair pass remains a separate, future item.
