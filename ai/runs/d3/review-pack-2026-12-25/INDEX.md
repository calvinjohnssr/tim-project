# D3 Re-Run — Compact Immutable Review Pack (2026-12-25)

**Purpose.** The single delivery ChatGPT requested in its independent
review of the D3 stage re-run (received Dec 25, 2026, relayed by
Calvin) for the residual numerical and transition audit: the raw
re-run bytes its review lacked. Built Dec 25, 2026 by Muse from the
project record (`tim-project/d3/`), the verified full-download
archive (`d3/aws-archive/`), and the transition record. **This pack
is frozen:** any later change is a new pack version, never an edit
in place.

**Integrity.** `MANIFEST.sha256` lists every file in this pack except
itself, with full SHA-256. The manifest's own SHA-256 is carried in
the comms filing that announces this pack (claude:MSG-2026-0035) and
in the project record, so the pack can be verified against an
out-of-band hash.

**Originals vs generated.** Every file here is a byte copy of an
original artefact, EXCEPT the three files marked GENERATED
(`transition/registry-diff.txt`, `transition/run-record-diff.txt`,
`checkpoints/completed-stageC-inventory.txt`), which are computed
comparisons/inventories and are labelled as such in their own
headers. Nothing regenerated is presented as an original artefact.

## Contents

- `gates/` — the three emulator gate artefacts as produced on the
  instance (`emu_cpl.json`, `emu_fwE.json`, `emu_fwM.json`: winner,
  per-candidate RMS/mean/maxabs, n_train/n_valid, gate block), the
  CPL plik cross-check (`plik_xcheck_cpl.json`), and the true
  validation logL arrays (`emu_*_lltrue_va.npy`, 256 held-out points
  each).
- `scouts/` — the final production scout artefacts
  (`scout_cpl.json`, `scout_fwE.json`, `scout_fwM.json`: parameter
  order in `names`, Hessian and covariance arrays, `cov_raw_eigvals`,
  `eigvals_clipped`, `eigvals_floored`, `n_cache_evals` /
  `n_new_evals` accounting) and the repair investigation record
  (`scout-investigation-NOTES.md`).
- `source/` — the exact repaired instance source: `stageC.py`
  (the :53 defect, unpatched, as run), `train_emu.py`, `scout.py`
  (repaired production file, SHA-256
  bb9aabb0c9b1c20e95d0b69cb4076a08ba0087c52a5234f85ead18fe9397b8b4),
  `migrate_rerun.py`; plus `scout.py.pre-eigfloor` (the preserved
  pre-patch original) and `scout-published-earlier.py` (the earlier
  implementation that was mistakenly the published copy until
  Dec 25, 2026 — labelled, not the repair).
- `logs/` — the Stage C crash traceback (`stageC_cpl.log`), the
  emulator training logs (`emu_*.log`), the generation logs
  (`gen_*.log`, the evaluation record), the re-run chain logs
  (`chain.log`, `rerun_main.log` — tranche progression and the
  chain-completion lines), and the S3 synchronisation records
  (`d3-s3-sync.sh`, `d3-s3-sync.log`).
- `transition/` — `TRANSITION.md` (transition aws-rerun-2026-12-25),
  the three provenance sidecars (`emu_*.json.provenance.json`), the
  three input manifests (`emu_*-input-manifest.json` — the point
  manifests: every pool file each gate artefact was trained from,
  with counts 8,258 / 30,257 / 30,258 entries as asserted on the
  instance), the registry before/after pair (`registry-before.json`
  = the instance copy, byte-identical to the Dec 21, 2026 migration
  registry; `registry-after.json` = the local copy after the
  transition) and their GENERATED diff, and the GENERATED
  run-record diff (bucket copy vs local copy — the resolved
  decision-history #41 item).
- `first-run/` — the complete fourteen-file first-run snapshot
  (`d3/results/first-run-failed-validation/`: scouts, emulator and
  generation logs, chain logs of the first, failed-validation run).
- `checkpoints/` — `bucket-status-record.json` (the D3 status record
  as last synced to S3) and the GENERATED inventory of the completed
  ΛCDM Stage C checkpoint archive (names, sizes, SHA-256 of the
  three .save files).
- `reviews/` — the re-run report as corrected by the Dec 25, 2026
  errata, Muse's review, and the joint reconciliation, as they
  stood at this pack's freeze.

## Validation points — identities and arrays

The validation split is implemented in `source/train_emu.py`
(load_set): of each model's pool as loaded, the **last 256 points
are the held-out validation set** (`n_valid = 256`;
`n_pool_train = len(pool) − 256`). Realized counts (`emu_*.json`):
CPL 8,000 train / 256 valid (pool 8,256); FW-E 29,999 / 256 (pool
30,255, nominal 30,000 tranche); FW-M 30,000 / 256 (pool 30,256).
The pool files themselves are enumerated, with hashes, in the
transition input manifests (`transition/emu_*-input-manifest.json`).
The TRUE validation logL values are in `gates/emu_*_lltrue_va.npy`.
**The per-point PREDICTED logL arrays were never persisted by the
producer** — the gate artefacts store only the per-candidate
aggregates (RMS / mean / maxabs) from which the gate decisions were
taken. They are therefore not in this pack, and nothing here
substitutes regenerated predictions for them; reproducing per-point
predictions requires the fitted emulators (below).

## Where the fitted emulators and full pools live (not in this pack)

- Fitted ΛCDM emulator (first programme): `d3/emulators/lcdm.pkl`
  in the project record (14,286,646 B, Dec 18, 2026).
- Fitted CPL emulator (the only re-run model that passed its gate,
  and the only one pickled): `emulators/cpl.pkl` (45,749,274 B,
  Dec 23, 2026 04:42 UTC) in the instance tree of the verified
  full-download archive, `d3/aws-archive/instance-only/d3/emulators/`.
  FW-E and FW-M fitted objects were not persisted (their gates
  failed). Pickles are identified here by location only; this pack
  does not carry them.
- Full training pools: the instance tree of the same archive,
  `d3/aws-archive/instance-only/d3/training/` (with the re-Hessian
  working set under `rehess/training/`), reconciled three ways in
  the Dec 25, 2026 full-download round (archive MANIFEST.md,
  SHA-256 0063db379fb4f90c0ab09fe9bac8335633eb15f3320f10cafa34b14655fb7b59).
- Completed ΛCDM Stage C checkpoints: `d3/checkpoints/
  completed-stageC-lcdm-2026-12-21/` (three .save files, ~537 MB
  each; SHA-256 in `checkpoints/completed-stageC-inventory.txt`),
  mirrored in the bucket tree of the archive.

## What this pack does not contain

No training-pool point files (see locations above); no .save
checkpoint binaries (inventory + hashes instead); no per-point
predicted logL arrays (never persisted — see above); no fitted
emulator pickles (locations above). If deeper prediction
reproduction requires any of these on the channel, the locations
above are the retrieval points.
