# Sprint Round 6 — Rendered-Inspection Pack (for the parent browser session)

**Status of verification in the sprint:** every sprint page was verified at the
retrieval + content level (HTTP 200 on both hosts, byte-compared, content
markers checked) — the CG-DT10 level the sprint can honestly claim. **Rendered
verification was NOT performed by the sprint agent** (no browser in the
subagent environment). This pack is the checklist for the parent agent's
browser session to complete the rendered level. Do not mark any item passed
from this document — each needs eyes on the rendered page.

**Hosts:** https://tim-project.pages.dev/ and
https://calvinjohnssr.github.io/tim-project/ — spot-check both; GitHub Pages
can lag a push by minutes.

## Per-page checks (each page, both hosts where noted)

For every page: (1) layout holds at desktop width — no horizontal scroll, no
overlapping text; (2) narrow width (~380px) — nav wraps without covering
content, tables scroll or wrap inside their containers, charts scale to the
column; (3) the nav shows the full link set (Home, Dashboard, Search, Explore,
Models, Reproduce, Glossary, Documents, Versions, Claims, Predictions, Code,
AI Library, Comms) with the current page marked active; (4) focus is visible
when tabbing (accent outline), and tab order follows the visual order;
(5) text remains readable over the starfield background (body text sits on
panels — confirm no paragraph renders directly on a bright star region).

### index.html (Home)
- Hero + stat band render; the data-driven counts match the dashboard's.
- No leftover pre-sprint layout artefacts from the Round 1 chrome swap.

### dashboard.html (new, Round 2)
- Four progress tiles read as four separate dimensions (not one blended bar).
- Both SVG charts render with legible axis labels; chart colours distinguishable
  (ΛCDM grey-blue, CPL blue, FW-E teal, FW-M gold, MF-1 violet).
- The three-claims warnbox is visually distinct; S₈ chart shows survey bands
  and model markers without overlap at the right edge.

### search.html (new, Round 3)
- With JS on: the search UI appears (static listing hides), typing filters
  live, filters combine; a superseded result shows its warning badge.
- With JS off: the full static listing (both tables) is present and browsable.
- Result links open the document; the "verification record" link lands on the
  library index pages.

### explore.html (new, Round 4)
- Five SVG charts render; model toggle checkboxes hide/show the matching
  series in ALL charts; the z-slider readout updates (values match the tables).
- MF-1 appears in the fσ₈ chart as points only (no line) — confirm visually.
- BAO panels: data error bars visible; model markers offset per model and
  legible against the data points; residuals table aligns.
- The #discriminating anchor lands at the discriminating-predictions section.

### models.html / reproduce.html / glossary.html (new, Round 5)
- Models: the plain-terms paragraph is visually distinct from the technical
  table in each of the six sections; long formulas (MF-1 action) do not
  overflow on narrow width.
- Reproduce: hash strings render in monospace without breaking the table.
- Glossary: five tables render; captions sit with their tables.

### Pre-existing pages (chrome regression check)
- docs.html, versions.html, claims.html, predictions.html, code.html, ai.html:
  new nav present, active state correct, no layout breakage from the added
  links; one docs/* document page spot-checked end-to-end.

## Frame-protection compatibility check (decides the open proposal)
The frame-protection headers proposal (registers/security-headers-proposal.md)
stays a PROPOSAL until this check passes: load both hosts' homepages inside a
simple iframe embed on a test page and confirm nothing the project itself
relies on breaks (the sites are not currently embedded anywhere by the project;
the check is whether adopting DENY/SAMEORIGIN would break any legitimate use
Calvin has). Record the outcome in the proposal file; do not adopt headers
from this pack alone.

## Sign-off block (parent completes)
- [ ] All pages above rendered-checked on Cloudflare host
- [ ] Spot checks rendered-checked on GitHub Pages host
- [ ] Narrow-width pass done
- [ ] Keyboard/focus pass done
- [ ] Frame-protection compatibility outcome recorded in the proposal
