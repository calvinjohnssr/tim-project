# Website Sprint Round 7 — Visual Story (Dec 19–20, 2026)

**Scope as executed:** 7A source mapping → 7B homepage hero + Visual 1 + Visual 6 →
7C Visual 2 + Visual 3 (new `journey.html`) → 7D Visual 4 + Visual 5 → 7E Evidence
Explorer + Scientific Challenge Map (approved by Calvin Dec 19, 2026 19:43 CST,
mid-round) → 7F rendered verification → 7G publication cross-check. ChatGPT's
Round 7 design cross-walk adopted in full; its eight requirements registered as
CG-DT16…CG-DT23 and its two proposed experiences as D-T16 / D-T17 (see the
design-change register). Tim Project only; no email sent; free resources only.

## What shipped, per sub-round

| Ship | Content | Cloudflare deployment | GitHub commit |
|---|---|---|---|
| Round 7B | Homepage hero ("Can one framework explain the dark universe?"), three first-screen questions, reader nav (Start Here — 5 Minutes / Explore the Theory / Follow the Research / See the Evidence), 5-minute path, Visual 1 theory flowchart (SVG, text-labelled DERIVED/INPUT/OPEN), Visual 6 scoreboard (6 labelled cards, no aggregate score); `journey.html` (7C content) rode this ship because the homepage links to it | 8d2c61e9-38f9-464e-9aea-0c657b6a1169 | f8f63156b382c33a1f1f72534b29cd8bdaab3ad5 |
| Round 7C | Global nav gains "Journey" (build.py LINKS + active key) | 2bfca596-a752-495d-9a8f-e87473f13592 | 9111cb16d260ef5f2d9560738cbf7cd4e98ff217 |
| Round 7D | Visual 4 D3 pipeline on the dashboard (Stage A NO-GO card first, amended route, per-model static table, likelihood qualifications adjacent — no percentage-complete); Visual 5 action-to-verdict chain on Models (labelled arrows, explicit INTERRUPTION at the μ(a) break, CG-PHYS-001/002/003 in place, three reader views over one record) | 415dbc65-8775-4555-84d0-a1e73df76547 | e29daa05dfc19b69cec557c08ae4af9d726ae510 |
| Round 7E | Evidence Explorer on Explore (5 filed questions, Prediction → Comparison → Evidence → Verdict → Caveat → Still needed; no simulated data); Scientific Challenge Map on Models (10 registered challenge nodes with Established / Unresolved / Why it matters / What would resolve it / Constrains) | 50df0be3-c8f3-4a39-81a7-3d9c2da5c422 | 0857411cc7e9ff0a8ff4d5bc810488408e39af1f |
| Round 7F fixes | Rendered-verification fixes (below) | aac3385e-b071-479c-a4da-bf4fd87104f6 | e66678a5b532ee8b73593de58802ed74645bc43f |

The first 7E ship attempt was killed by SIGTERM before any deploy (watermark and
both hosts verified still at 7D); it was re-run in full and shipped clean.

**Content discipline (CG-DT16/17):** every visual renders filed-record content
only. Scoreboard arithmetic verified against `site/data.json` at build time:
24 tallied audits, 679 claims scored = 178 hold / 240 partly / 141 don't /
118 can't verify + 1 not run + 1 split. Epistemic states (DERIVED / INPUT /
OPEN) and verification states (independently reproduced / publisher-executed /
consistent-not-scored / not yet tested) are always text labels; colour is the
second channel only. Visual 3 carries no improvement curve (CG-DT18); Visual 4
carries no checkpoint-size percentage (CG-DT19); every visual has a title,
plain-English summary, crawlable text equivalent and a data-table equivalent
(CG-DT20–23). All interaction is native buttons / `<details>` — everything
reads with JavaScript off (verified: no-JS pass shows all three Visual 5 view
panels and all Explorer/Challenge content in the DOM). No animation is used in
the Round 7 blocks, so nothing needs reducing under `prefers-reduced-motion`.

## 7F verification — what was actually executed

- **Chromium** (sandbox build + puppeteer-core, file:// — the sandbox cannot
  reach the loopback HTTP server; same method as the Round 6 fix passes):
  index / journey / dashboard / models / explore × widths
  320 / 375 / 390 / 540 / 768 / 1024 / 1440 / 1920, plus a no-JS pass.
  Structure checks per page: hero + 4 reader-nav links + 6 score cards (index);
  14 timeline nodes + pipeline SVG (journey); 4 D3 stage cards (dashboard);
  Visual 5 SVG + 10 challenge nodes (models); 5 explorer questions (explore).
- **Defects found and fixed in-round:** (1) index horizontal overflow at
  320 px (scoreboard cards' min-content) — grid columns now `minmax(0,1fr)`,
  cards `min-width:0`, break-word on values; (2) dashboard overflow at 768 px
  (pipeline grid) — 4-column breakpoint moved 700 → 1100 px, stage chips wrap;
  (3) Visual 1 SVG group node: sub-box status text painted outside its box —
  height math in the generator rewritten. All three re-probed clean and
  screenshot-inspected after the fix.
- **WebKit: NOT executed — capability gap.** WebKitGTK (used by the Round 6
  fix passes on a previous VM generation) is not obtainable in this VM
  generation: no PyGObject/WebKit2 typelibs on disk, apt lists locked with no
  candidate, Playwright browser cache empty. The WebKit leg of 7F is therefore
  **unclaimed**; the parent's device re-inspection remains the WebKit arbiter,
  as it is for the Round 6 defects.
- **Both-hosts byte-identity (7G):** after the final ship settled, all six
  Round 7 files — index.html, journey.html, dashboard.html, models.html,
  explore.html, theme.css — were re-fetched from both hosts and are
  **sha256-identical to the local tree and to each other**.
- **Round 6 obligations preserved:** the Round 7 CSS is an appended,
  marker-delimited block; no table/fade rules were touched by this round. (The
  concurrent fourth fix pass removed the mask fade entirely and shipped it;
  the Round 7 ships carried that state unchanged — the settled theme.css
  compare above covers the merged result.)

## Rollback

Pre-Round-7 tree snapshot: `expansion/round7-prestore/site-preround7.tar.gz`
(623 entries; site = 554 files, 18 MB) plus a loose copy beside it. Taken
before the first Round 7 edit, at watermark "Rendered-defect pass 3 records"
(deployment 66bab429…, commit fb695e3a…).

## Register outcome

CG-DT16…CG-DT23 filed as adopted with their controls (design-change register,
Round 7 section). D-T16 (Evidence Explorer) and D-T17 (Scientific Challenge
Map): PROPOSED → APPROVED / BUILT in this round, on Calvin's Dec 19, 2026
19:43 CST authorization. (Numbering note: the brief's suggested D-T15/D-T16
were already taken — D-T15 is the conditional-evidence-labelling entry — so
the proposals took the next free IDs, D-T16/D-T17, and the CG-DT series
continued at CG-DT16 with no collision.)

*Filed Dec 20, 2026. Generator: `site-tools/round7_gen.py` (idempotent,
marker-delimited; re-running a sub-round replaces its block in place).
Verification artefacts: `expansion/round7-verify/` (probe scripts, Chromium
results JSON, screenshots). Checkpoint: `expansion/round7-visual-checkpoint.md`.*
