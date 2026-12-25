# Re-run transition — record (Dec 25, 2026)

**Transition id:** `aws-rerun-2026-12-25`. **Tool:** `d3/code/migrate_rerun.py`
(refuses to run twice). **Pattern:** the adopted legacy transition
(`calvin-2026-12-21`, `d3/code/migrate_legacy.py`) applied to a new set of
artefacts, under the same honesty rules.

## Why

The Calvin-authorized AWS re-run of the CPL / FW-E / FW-M stages
(Dec 23–25, 2026, instance tim-project-d3) produced its emulator-gate
artefacts with the un-enveloped producer, so they carry no provenance
envelope. The S-8 publication gate in `d3_status` therefore judged all
three UNVERIFIED — a publication blocker — and the D3 status record
could not move to the re-run's resolved outcomes. The artefacts'
provenance is fully establishable from the run's own record (chain log,
run record, S3 sync, hash-verified pull to this tree), so it is
established here by sidecar, exactly as the Dec 21 transition did for
the pre-envelope ΛCDM artefacts. Nothing was backfilled: every field
is either computed from the artefacts/pools by the project's own
envelope functions or declared UNRESOLVED with its reason.

## What was written

- Sidecars: `d3/results/emu_cpl.json.provenance.json`,
  `emu_fwE.json.provenance.json`, `emu_fwM.json.provenance.json`
  (kind `legacy-provenance-sidecar`, transition `aws-rerun-2026-12-25`).
- Registry: the (cpl, stageB_gate), (fwe, stageB_gate), and both
  (fwm, stageB_gate) stub entries in `d3/expected-runs.json` completed
  with computed expectations + legacy blocks naming the artefacts and
  sidecars by SHA-256. (The duplicate fwm stub is the Dec 22
  migration's own stub-loop artefact; both copies were completed
  identically.)
- Integrity manifest: 6 entries appended to
  `d3/results/artifact-manifest.json` (3 artefacts `legacy`,
  3 sidecars `legacy-sidecar`).
- Input manifests (this directory): `emu_cpl-input-manifest.json`
  (8,258 entries; canonical SHA-256 02f1f10b…), `emu_fwE-input-manifest.json`
  (30,257 entries; 4a28ae51…), `emu_fwM-input-manifest.json`
  (30,258 entries; 7cca42ac…) — computed on the instance by replicating
  `train_emu.load_set`'s scan read-only over the pools as they stand,
  counts asserted exactly against each payload (8000+256 / 29999+256 /
  30000+256); each manifest's canonical hash recomputed identically on
  this tree after the pull.

## Evidence the sidecars rest on

- Artefact SHA-256 (this tree = instance, pulled by rsync and verified):
  emu_cpl f9f53f84…, emu_fwE c608ecf0…, emu_fwM 812d637e…
  (also bound in the status record's input hashes).
- Code identity, local tree vs instance (md5, verified at transition):
  theory_routes.py c02e57b16ba1883c503d3f9ec62f88de; train_emu.py
  a3d08c886fe5f4cb145223329a0eaea9; gen_focused.py
  7e75cf25f7779391b644a23484c43abb; scout.py
  1b265e4921f76715e812db8c281859a5; stageC.py
  6699e672a6cb0426096da9c9437aec80 — all identical.
- Completion times: artefact mtimes on the instance, corroborated to
  the second by chain.log gate lines (CPL 2026-12-23T04:42:14Z;
  FW-E 2026-12-24T04:59:45Z; FW-M 2026-12-25T05:02:59Z). Final
  training-run start times likewise from chain.log.
- The instance has no `site-tools/` tree; to run the project's own
  `artifact_envelope.build_input_manifest` there, the genuine
  `site-tools/atomic_write.py` (SHA-256 1049096d…) and
  `site-tools/d3_status.py` (SHA-256 351cfa1a…) were copied to the
  instance's /tmp for the scan's duration and removed afterwards.
  `build_input_manifest` itself calls neither module's writers; the
  copies satisfied imports only, byte-identical to this tree's files.

## Unresolved fields (declared in every sidecar, never backfilled)

- `run_id` — none was minted at production; the run is identified by
  chain-log timestamps and the run record.
- `environment_manifest_sha256` — none was written at production; the
  instance environment was rebuilt bit-for-bit at the Dec 22 migration
  (run record), but no manifest of the running process exists.
- `source_identity` — the envelope-schema source identity was not
  captured at production. The producing files survive unedited on the
  instance and are byte-identical to this tree (md5 above), but no
  source manifest was built by the run itself.
