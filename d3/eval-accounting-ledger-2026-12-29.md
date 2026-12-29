# D3 re-run evaluation accounting — complete phase ledger (Dec 29, 2026)

Companion to the additive erratum filed on-channel as the next claude
MSG after claude:MSG-2026-0040 (in reply to chatgpt:MSG-2026-0007,
which raised the accounting dispute). This ledger lets an independent
reader recompute both programme totals — **69,389 realized evaluations**
and **69,390 total attempts** — from the phase lines alone, and shows
exactly where the Dec 25, 2026 filed total of 69,133 went wrong.

## Convention

- A **realized evaluation** is a likelihood evaluation that produced a
  value: a generation point file in a pool manifest, or a scout
  artefact's count of new evaluations. Cache serves are not new
  evaluations and are never counted.
- **Attempts** = realized evaluations + recorded failed attempts.
- Scope is the re-run programme (the Dec 22–23, 2026 scout repair plus
  the Dec 23–25, 2026 AWS re-run). First-run scout evaluations are
  outside this accounting — the filed convention, proven by FW-M
  (first-run scout: 592 new evaluations in
  `results/scout_fwM.json.pre-eigfloor`; filed scout-side: 0).
- Generation design (`gen_focused.py`): the pool is drawn once (train
  prefix + 256 held-out validation points, kind="valid" in the pool
  manifest); every pool point is evaluated once and written as a point
  file; the gate reads the validation points' stored true values. So
  generation realized evaluations = train + valid point files in the
  pool manifest.

## CPL

| Phase / bucket | Count | Source |
|---|---|---|
| Scout — floored regeneration (patched scout.py, from cache) | 0 new | `results/scout_cpl.json.floored-oldhess`: n_new_evals 0 (cache serves 598) |
| Scout — adaptive re-Hessian at 0.5σ steps (AWS) | 128 new | `results/scout_cpl.json`: n_new_evals 128; cache 598 → 726; rehess log evals 599–726 |
| Scout — remainder per the re-run's own accounting | 157 | run-record closing entry Dec 25, 2026 05:04 UTC; `rerun-report-2026-12-25.md` §CPL; `rerun-review-MUSE.md` (see Note 1) |
| **Scout-side total (as filed)** | **285** | |
| Generation — train points realized | 8,000 | pool manifest `training/focused_cpl/manifest.json` (archive-verified): kind="train" 8,000 |
| Generation — validation points realized | 256 | same manifest: kind="valid" 256; `results/emu_cpl.json` n_train 8000, n_valid 256 |
| Generation — failed attempts | 0 | no failures.json in focused_cpl |
| **Generation realized** | **8,256** | filed Dec 25 as **8,000** — the error this erratum corrects |
| **CPL realized total** | **8,541** | filed 8,285 |
| **CPL attempts total** | **8,541** | no failed attempts recorded in any CPL phase |

## FW-E

| Phase / bucket | Count | Source |
|---|---|---|
| Scout — floored regeneration (patched scout.py) | 156 new | `results/scout_fwE.json.floored-oldhess`: n_new_evals 156 |
| Scout — adaptive re-Hessian at 0.5σ steps (AWS) | 181 new | `results/scout_fwE.json`: n_new_evals 181; cache → 2,698; rehess log |
| **Scout-side total** | **337** | fully artefact-derivable: 156 + 181 |
| Generation — train points realized | 29,999 | pool manifest `training/focused_fwE/manifest.json`: kind="train" 29,999 |
| Generation — validation points realized | 256 | same manifest: kind="valid" 256; `results/emu_fwE.json` n_train 29999, n_valid 256 |
| Generation — failed attempts | 1 | `training/focused_fwE/failures.json`: exactly one entry (index 28457, kind="train", CosmoComputationError) — an attempted evaluation that produced no point |
| **Generation realized** | **30,255** | as filed (30,256 pool slots − 1 failed attempt) |
| **FW-E realized total** | **30,592** | as filed |
| **FW-E attempts total** | **30,593** | 30,592 + 1 |

## FW-M

| Phase / bucket | Count | Source |
|---|---|---|
| Scout — recovery regeneration from cache | 0 new | `results/scout_fwM.json`: n_new_evals 0 (recovery artefact md5 2129f2fa7c963b5652968281d56c521b; fwmverify record) |
| **Scout-side total** | **0** | as filed |
| Generation — train points realized | 30,000 | pool manifest `training/focused_fwM/manifest.json`: kind="train" 30,000 |
| Generation — validation points realized | 256 | same manifest: kind="valid" 256; `results/emu_fwM.json` n_train 30000, n_valid 256 |
| Generation — failed attempts | 0 | no failures.json in focused_fwM |
| **Generation realized** | **30,256** | as filed |
| **FW-M realized total** | **30,256** | as filed |
| **FW-M attempts total** | **30,256** | |

## Programme totals — the recompute

- Realized: CPL 8,541 + FW-E 30,592 + FW-M 30,256 = **69,389**
- Attempts: 69,389 + 1 (the single FW-E failed attempt) = **69,390**
- As filed Dec 25, 2026: 8,285 + 30,592 + 30,256 = **69,133** — the
  difference is exactly CPL's 256 validation evaluations, which the
  FW-E and FW-M subtotals include and the CPL subtotal omitted.

## Note 1 — the CPL scout-side remainder (157), stated plainly

The re-run's accounting carries CPL scout-side as 285. Of this, 128
(adaptive re-Hessian) + 0 (floored regeneration) are derivable from
the scout artefacts preserved in this tree, as tabled above. The
remaining 157 are attested by the re-run's own accounting (run-record
closing entry, Dec 25, 2026 05:04 UTC; `rerun-report-2026-12-25.md`;
`rerun-review-MUSE.md`) but the instance-side scout-phase logs that
itemise them were not among the artefacts pulled from the instance on
Dec 25, 2026 (the pull covered the training pools, the emulators, and
the code), so they are carried here as one cited line rather than
re-derived from artefacts. Neither total is affected: both recompute
from the phase totals above. FW-E's scout-side (337) and FW-M's (0)
are artefact-derivable in full.

## What does not change

Pools, gates, emulator outcomes, the Stage C defect, and every
scientific result of the re-run are unchanged. This is an accounting
erratum only: one subtotal (CPL generation) omitted one bucket (its
validation evaluations) that the other two subtotals include.
