# CG-DEV-003 — Dashboard metric definitions (as coded)

*Frozen December 20, 2026, as part of the CG-DEV-003 frozen source package. These definitions describe what the generation code **actually does**, read from `site-tools/sprint_gen.py` (`round2()`, `bucket_counts()`), `site-tools/build.py` (`stat_values()`, `apply_stats()`, `foot_block()`), `site-tools/validate_data.py` (the fail-closed gate), the frozen `site/data.json`, and the rendered `site/dashboard.html`. They are not statements of what the metrics should be. No expected values are computed here — this is the definition layer both independent implementations will consume.*

## How the dashboard is produced (two stages — every definition below names its stage)

1. **Generation stage** — `sprint_gen.py round2()` reads `site/data.json` plus live files on disk (D2/D3 result artefacts) and writes `site/dashboard.html` with numbers baked into the prose. Some numbers are computed at this moment; others are hard-coded constants in the generator.
2. **Build stage** — `build.py` runs on every ship: `apply_stats()` rewrites every `<span data-stat="key">…</span>` in the page from `stat_values(data.json)`, and `foot_block()` rebuilds the site footer from `data.json` fields directly. A span's baked-in generation-stage text is only a fallback: if the build stage runs, the span shows the build-stage value.

**Freeze observation (material to CG-DEV-003):** the rendered `dashboard.html` in the operative tree was generated from an earlier `data.json` than the one frozen in this package (its baked prose predates the frozen file; the frozen `data.json` carries `generated: 2026-12-20` and its `versions` array is longer than the count baked into the page). Rendered values and frozen-input values therefore legitimately differ at freeze time; distinguishing that lag from calculation defects is part of the adopted test design.

## Group A — build-stage stamped metrics (build.py `stat_values` ← data.json)

| ID | Metric (as rendered) | Definition (as coded) | Source field | Inclusion / exclusion | Renders |
|---|---|---|---|---|---|
| A1 | Claims in the master ledger | `len(data["claims_ledger"])` — a raw array length. No status filtering of any kind. | `claims_ledger` (73 entries at freeze) | Every entry in the array counts, whatever its status text; superseded/withdrawn claims count unless removed from the array upstream in `data.json` itself. The code performs no exclusion. | Research stat block, `<span data-stat="claims">` |
| A2 | Registered predictions | `len(data["predictions_ledger"])` — raw array length. | `predictions_ledger` (31 entries at freeze) | As A1: no exclusion in code. | Research stat block, `<span data-stat="predictions">` |
| A3 | Documents (library total) | The stored field `document_counts.total`, copied verbatim — **not** recounted by build.py. | `document_counts.total` (98 at freeze) | Whatever the field says. The gate (`validate_data.py`) enforces `total == tim + claude == len(documents)` at ship time, so the field is gate-checked against the `documents` array, but build.py itself trusts the field. | Dashboard footer line + site footer |
| A4 | Documents by Tim / by Muse | Stored fields `document_counts.tim` / `document_counts.claude`, verbatim. | `document_counts` (34 / 64 at freeze) | As A3. | Site footer (`foot_block`) |
| A5 | AI-library files | Stored field `ai_markdown_library.file_count`, verbatim. Gate-checked against `ai/manifest.json`'s file list length. | `ai_markdown_library.file_count` (271 at freeze) | As A3. Note: `document_counts` also carries a separate `ai_files` field (270 at freeze) that **no dashboard code reads** — a shadow field; the rendered count comes only from `file_count`. | Dashboard footer line + site footer |
| A6 | Code files | Stored field `code_space.files`, verbatim. Gate-checked against a walk of `site/code/` counting source extensions on disk. | `code_space.files` (84 at freeze) | As A3. | Dashboard footer line + site footer |
| A7 | Record generated date | Stored string `data["generated"]`, verbatim. | `generated` ("2026-12-20" at freeze) | n/a | Dashboard footer line + site footer |
| A8 | D3 state / stage (footer) | Stored fields `d3_status.state` verbatim; `d3_status.stage` truncated at the first `(` and stripped of trailing dashes. | `d3_status` (state "RUNNING" at freeze) | n/a — a stored narrative field, not a computed state. Nothing in build.py derives it from the chain or checkpoints. | Site footer (`foot_block`) only |

## Group B — generation-stage computed metrics (sprint_gen.py `round2()`)

| ID | Metric (as rendered) | Definition (as coded) | Source | Inclusion / exclusion | Renders |
|---|---|---|---|---|---|
| B1 | Claims verdict buckets (the parenthetical after A1) | `bucket_counts()` over every `claims_ledger[].status` string: the status is upper-cased and tested by **substring** against rule keys in order — HOLDS, PARTLY, FAILS, INPUT, OPEN, CLOSED, NO STATEMENT — first matching rule wins; an entry matching no rule falls into "Other (see register text)". Bucket display order is first-encounter order in the ledger, not rule order. | `claims_ledger[].status` (free-text verdict strings, often whole sentences) | Every entry counted exactly once. No superseded/withdrawn exclusion. **Substring hazard (as coded):** a status containing "HOLDS" anywhere counts HOLDS even if it also contains "FAILS" (rule order decides); a status containing "FAILS" counts FAILS even if it later says the item closed in a later version. The buckets classify the *wording* of the status text, not a status code — the ledger has no status-code field. | Research stat block parenthetical |
| B2 | Predictions verdict buckets | Same `bucket_counts()` mechanism, rules in order: CONFIRMED; CONSISTENT (scored) [key "CONSISTENT"]; CONTRADICTED / FAILED / MOOT [keys CONTRADICTED, FAILED, MOOT, DROPPED]; COMPUTED; REGISTERED, UNSCORED [keys UNSCORED, REGISTERED]. | `predictions_ledger[].status` (free-text) | As B1. **Computed but NOT rendered on dashboard.html:** `preds_txt` is built and never used in the round2 body. It is listed here because the frozen code computes it; it is not a displayed metric. | — (not displayed) |
| B3 | Version rounds on the timeline | `len(data["versions"])` at generation time. | `versions` array | All entries count, tally or not. | Research stat block ("… version rounds on the timeline") |
| B4 | Claims scored in round tallies — total | Sum over versions whose `tally` is a dict of `tally["total"]` (missing/non-dict tallies contribute 0). At freeze, 30 of 51 version entries carry a tally dict; 21 carry none. | `versions[].tally.total` | Versions without a tally dict are silently excluded. The gate separately enforces, per version, that the data-side buckets (`hold+partly+dont+cant+not_run+split`) sum to `total`. | Research stat block |
| B5 | Round tallies — "hold up" | Sum of `tally["holds"]` over tally dicts. **The data-side key is `hold`, not `holds`** (see the gate, which sums `hold`). The accumulator therefore reads a key that does not exist in the frozen data and the rendered value is **structurally 0** regardless of the record. Defined here exactly as coded; flagged as the package's principal known definition defect. | `versions[].tally` (key mismatch) | — | Research stat block ("(0 hold up · …)") |
| B6 | Round tallies — "partly" | Sum of `tally["partly"]` — this key **does** exist data-side, so this sum is real. | `versions[].tally.partly` | As B4. | Research stat block |
| B7 | Round tallies — "don't" | Sum of `tally["fails"]`. **The data-side key is `dont`, not `fails`** — structurally 0 as coded, same defect as B5. | `versions[].tally` (key mismatch) | — | Research stat block |
| B8 | Round tallies — "can't verify" | Sum of `tally["cant"]` — key exists data-side; real sum. `not_run` and `split` buckets (present on a few versions, gate-recognised) are **not** read by the accumulator and never render. | `versions[].tally.cant` | As B4. | Research stat block |
| B9 | D2 evidence — ln Z per model (5 values) | Read **live at generation** from result files on disk, not from data.json: `growth-run/results/stage5_{lcdm,cpl,fwE,fwM}_base.json` (`lnZ_dynesty`, `lnZ_dynesty_err`) and `own-model/results/stage5_mf_base_corrected.json` for MF-1. Rendered to 3 decimals with ± error. | Result JSON files (outside this package's data.json; identified by 12-char SHA prefixes printed in the page's source note) | MF-1 uses the **corrected** result file only; the defective-run values are excluded by file choice, hard-coded in the generator. | D2 evidence table + bar chart |
| B10 | D2 evidence — Δln Z vs ΛCDM | Computed at generation: model ln Z − ΛCDM ln Z; error = √(err_model² + err_ΛCDM²). Rendered to 2 decimals. The chart's **alt text hard-codes** the same four numbers as prose constants. | As B9 | — | D2 evidence table + chart |
| B11 | D2 evidence — Δln Z vs CPL column | **Mixed:** the ΛCDM row's "−6.11", FW-E's "+0.22 (tie)", FW-M's "+0.21 (tie)", and MF-1's "−7.64 ± 0.22" are hard-coded strings in the generator; no Δ-vs-CPL is computed in code. | Generator constants | — | D2 evidence table |
| B12 | D3 ΛCDM checkpoint cell | Read live at generation: byte size and last-write time (UTC) of `d3/checkpoints/stageC_lcdm_base.save` via `os.stat`. | D3 checkpoint file on disk | The file must exist or generation fails — there is no fallback. | D3 per-model table, ΛCDM row |
| B13 | D3 ΛCDM gate cell | Read live at generation from `d3/results/emu_lcdm.json`: best candidate name, held-out RMS (4 dp), max \|ΔlogL\| (4 dp), gate targets, train/validation point counts. | `d3/results/emu_lcdm.json` | The "best" candidate is selected by the file's own `best` field. | D3 per-model table, ΛCDM row |

## Group C — hard-coded constants rendered as metrics (generator prose; no computation)

| ID | Metric (as rendered) | Definition (as coded) | Notes |
|---|---|---|---|
| C1 | S₈ survey bands (DES Y6 0.789 ± 0.012; KiDS-Legacy 0.815 ± 0.019; HSC Y3 0.805 ± 0.018; Planck 0.832 ± 0.013) | Numeric constants in `s8_rows` in sprint_gen.py. Not read from data.json or any result file at generation. | Anchors are stated in the adjacent table's prose, also hard-coded. |
| C2 | S₈ model points (ΛCDM 0.8415; CPL 0.8218; FW-E 0.7975 / 0.8153 dual; FW-M 0.8092; MF-1 stack fit 0.800; MF-1 fiducial P3-corrected 0.740) | Constants in `s8_rows` / the S₈ table rows. The withdrawn MF-1 proxy value (0.808) is excluded by an explicit hard-coded note. | Dual FW-E values are shown, never averaged — by hard-coded construction. |
| C3 | D3 rows for CPL / FW-E / FW-M / MF-1 (stage labels, gate text, checkpoint text) | Hard-coded prose rows in the generator. | Only the ΛCDM row (B12/B13) has live content. |
| C4 | "1 of 5 models gated" (Computation stat) | Hard-coded prose. Consistent with `d3_status.detail`'s narrative at freeze, but **not computed** from it or from the D3 table. | — |
| C5 | Verification stat prose numbers (e.g., "0.789 → 0.722" P3 correction) | Hard-coded prose. | Narrative, not metrics; listed so the implementations know the boundary. |

## UNDEFINED flags

- **No displayed dashboard metric is wholly UNDEFINED** — every number on the page traces to a code path above.
- **B5 and B7 are defined-but-defective**: the code path exists and is deterministic, but it reads tally keys (`holds`, `fails`) that the frozen data does not contain (data uses `hold`, `dont`), so both metrics render 0 under all inputs of the current shape. Implementations must reproduce the *as-coded* behaviour for the generated-value comparison and report the defect separately — not silently correct it.
- **B2 is computed-but-not-displayed** and is excluded from the displayed-metric acceptance set.
- **A5's shadow field** (`document_counts.ai_files`, unread by any dashboard code) is flagged so neither implementation mistakes it for the A5 source.

## What is NOT in this package's scope

- Metrics on other pages (index, explore, models, journey, search, reproduce, docs, ai) — CG-DEV-003 covers the dashboard only.
- The D2/D3 result artefacts themselves (B9/B12/B13 sources) — identified by path and, for B9, by the SHA prefixes printed on the page; the frozen inputs for those metrics are the generator code plus those files' identities, and an implementation reproducing B9–B13 must retrieve them from the operative tree at the frozen revision.
