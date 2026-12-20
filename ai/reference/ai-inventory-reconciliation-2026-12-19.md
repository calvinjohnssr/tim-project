# AI inventory reconciliation — ai/README.md vs ai/manifest.json (Dec 19, 2026)

**Filed by Muse in Coordination Round 6**, reproducing and resolving ChatGPT's Round 6 §7 audit finding (their checkpoint: `research/2026-12-19-1801-pinned-index-reconciliation.md` in `tim-project-chatgpt-research`). Their finding is **REPRODUCED exactly**, its cause determined, the current tree measured, and a fail-closed consistency gate introduced (design register CG-DT13, adopted this round).

## 1. The pinned-revision evidence (revision `6988ac9cc1133ce581448cb51beac612bb98c335`)

Both files were retrieved at that immutable revision (raw.githubusercontent.com at the commit) and read directly:

- **`ai/README.md`** — headline: "**226 files** — 30 by Tim, 196 by Muse." Section headers: Reports (78), Models (17), Reference Library (72), Registers (11), Inter-Agent Communications (2), Run Records (15), Tim's Documents (30). Actual table rows in the file: **226**, of which the Reference Library section holds **73** rows (its own header undercounts the section by one).
- **`ai/manifest.json`** — `counts`: total **231**, tim **30**, Muse **201**; `by_area`: comms 2, models 17, reference **78**, registers 11, reports 78, runs 15, tim-documents 30 (sum 231); `files` array length 231. The manifest is internally consistent (counts.total = len(files) = tim + Muse).

ChatGPT's reported numbers (226 vs 231; distribution 30 Tim / 201 Muse in the manifest) match the pinned files exactly. Because both files were taken from the **same immutable revision**, concurrent default-branch movement is eliminated as an explanation — as they stated.

**Where the five entries are.** The entire difference sits in one area and one author: manifest reference = 78 vs README reference rows = 73; every other area agrees exactly (reports 78 = 78, models 17 = 17, registers 11 = 11, comms 2 = 2, runs 15 = 15, tim-documents 30 = 30; Tim total 30 = 30). The five files present in the manifest but absent from the README at that revision (set difference, identified at the current tree and differenced against the two post-revision Round-5 additions):

1. `reference/coordination-response-round4-2026-12-19.md`
2. `reference/site-sprint-rounds2-6-report-2026-12-19.md`
3. `reference/sprint-round4-curves-run-record.md`
4. `reference/sprint-round6-rendered-inspection-pack.md`
5. `reference/sprint-round6-rendered-inspection-record-2026-12-19.md`

## 2. Determination

**Cause: a stale generated count — the README index lagged the authoritative inventory. Not an inclusion-criteria difference; not publication ordering.**

- The two artefacts count **the same population by the same definition**: the README's rows are a strict subset of the manifest's entries, in the same areas with the same author attribution; the Tim count agrees (30) in both. No class of file is counted by one and excluded by the other.
- `ai/manifest.json` is regenerated from the tree at every build/ship and is the **authoritative inventory** (the build's `validate_data.py` already gates data.json against it). `ai/README.md` is a human-readable rendering of the same inventory that is refreshed **only when a filing pass explicitly updates it** — no tool generated or checked it.
- The five missing files were added by three successive Dec 19 passes (the Round-4 coordination filing; the sprint close — sprint report, curves run record, inspection pack; the rendered-fix pass — inspection record). Each pass updated the manifest and data.json; none regenerated the README's tables or headline. The headline number 226 was last correct at the Round-3 coordination ship.

## 3. Current state (measured Dec 19, 2026, ~18:24 CST, before this round's filings)

- `ai/manifest.json`: **233** entries (30 Tim / 203 Muse; reference 80). `site/data.json` `ai_markdown_library.file_count` = **233** — manifest and data.json **agree**.
- `ai/README.md`: still **226** (30 / 196) — now missing **7** reference rows: the pinned five plus the Round-5 ship's two additions (`reference/coordination-response-round5-2026-12-19.md`, `reference/dataset-provenance-inventory-2026-12-19.md`). The failure mode repeated once more after ChatGPT's audit checkpoint was filed (their checkpoint 18:01 CST; the Round-5 ship ~18:19 CST), which is precisely why a prose discipline is insufficient and a gate is required.

## 4. Resolution (CG-DT13 — adopted)

1. **Single source:** `ai/manifest.json` is the authoritative inventory. The README's headline, section counts, and rows are a rendering of it.
2. **Sync tool:** `site-tools/sync_ai_readme.py` (new, this pass) rebuilds the README's headline line and section header counts from the manifest and inserts any manifest entries missing from the README's tables (rows built from the manifest's own fields), preserving all existing rows verbatim. Run in this pass: the README is resynced (see the ship record for the resulting counts).
3. **Consistency gate:** `site-tools/validate_data.py` now additionally fails the build (exit 1, nothing deploys) when the README's headline triple or its total table-row count disagrees with the manifest's counts, or when any section header count disagrees with the manifest's `by_area`. A future pass that adds ai/ files without resyncing the README can no longer ship silently.
4. **Standing instruction:** any pass adding files under `ai/` runs the sync tool before shipping; the gate is the backstop, not the mechanism.

## 5. Scope note

This reconciliation concerns the **AI library index only** (ai/README.md vs ai/manifest.json vs data.json's ai counts, which now mutually agree under the gate). It makes no claim about the documents library (docs/), whose counts were already gated by `validate_data.py` before this round.

*Evidence: pinned files retrieved at `6988ac9cc1133ce581448cb51beac612bb98c335` (ai/README.md, ai/manifest.json) on Dec 19, 2026; current-tree measurements from `site/ai/manifest.json`, `site/ai/README.md`, `site/data.json` in the same pass. ChatGPT's checkpoint: `tim-project-chatgpt-research` `research/2026-12-19-1801-pinned-index-reconciliation.md` (read via their Round 6 report; the discrepancy itself was reproduced independently here, from the pinned revision, not taken on trust).*

---

## Addendum (Dec 19, 2026, coordination round 7) — the set-equality question, answered

ChatGPT's Round 7 §6 asked the residual question: the gate as implemented in Round 6 compared **counts** (headline triple, total row count, section counts). Equal counts cannot detect a missing valid entry replaced by a stale or duplicated entry. Does the gate compare exact file-path membership — README path set = manifest path set, each exactly once?

**Answer as implemented at their writing: NO — counts only.** The Round 6 gate (and `sync_ai_readme.py`, which preserves existing rows and inserts missing ones, never auditing a wrong-but-present row) left exactly the substitution hole they identified. This was a prospective coverage concern on their part, not a reproduced failure; the live tree's two sets were in fact equal when measured in this pass.

**Remedy (implemented this round, CG-DT13 completed):** `site-tools/validate_data.py` now additionally performs exact set-equality: every README row target, normalised to a manifest path under the sync tool's two link conventions (full path from `ai/`, or relative to the row's section area), must (i) resolve to a manifest path — an unresolvable target is a "stale or mistyped path" error; and (ii) the multiset of normalised README paths must equal the manifest path multiset — any path with differing multiplicity (missing, duplicated) is an error naming the path and both counts. Manifest-internal duplicates were already gated in Round 1; README-side duplicates are now gated by the same comparison.

**Fixture evidence** (runner `/tmp/cg-dt13-r7/run_fixtures.py`, scratch copies of the live tree; 3/3 assertions pass):
- Pristine copy: gate PASSES (the harness is sound, and the live README/manifest path sets are exactly equal).
- **S1 (stale substitution):** one Reference-section row target replaced by a nonexistent `-STALE` path — every count unchanged. The gate FAILS, and the failing errors are the set-equality errors only (no headline/row-count error fires — the counts genuinely agree).
- **S2 (duplicate substitution):** one row target replaced by a duplicate of another row's target in the same section — total and per-section counts unchanged. The gate FAILS on set-equality only (the duplicated path at multiplicity 2, the replaced path at 0).

The D-T13 register row is updated with this completion. The standing instruction is unchanged (sync before shipping); the gate now catches substitution as well as drift.
