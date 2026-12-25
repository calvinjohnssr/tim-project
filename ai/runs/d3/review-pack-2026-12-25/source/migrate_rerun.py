#!/usr/bin/env python
"""Re-run transition tool (Dec 25, 2026).

Creates the provenance sidecars for the three emulator-gate artefacts
produced by the Calvin-authorized AWS re-run of the CPL / FW-E / FW-M
stages (Dec 23–25, 2026, instance tim-project-d3), their registry
legacy blocks in d3/expected-runs.json, and the integrity-manifest
entries — the same transition mechanism the adopted legacy transition
(calvin-2026-12-21, migrate_legacy.py) established, applied to
artefacts that were produced by the un-enveloped producer on the
instance and therefore carry no envelope.

Why this exists: the S-8 publication gate (d3_status) judges a bare
artefact UNVERIFIED — a publication blocker — unless a transition
sidecar establishes its provenance. The re-run's provenance IS
establishable (chain log + run record + S3 sync + hash-verified pull),
so it is recorded here, field by field, with bases. Fields that were
not captured at production time are recorded as UNRESOLVED with
reasons — never backfilled, never invented (the migrate_legacy.py
honesty rules, applied unchanged).

Transition input manifests were computed on the instance (the pools
live there) by replicating train_emu.load_set's scan read-only and
asserting the counts against each payload; they are filed at
d3/runs/rerun-transition-2026-12-25/. The full record of this
transition is d3/runs/rerun-transition-2026-12-25/TRANSITION.md.

Idempotent-refusing: aborts if any sidecar already exists or any of
the three registry entries already carries a legacy block.
"""
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
D3 = os.path.dirname(HERE)
ROOT = os.path.dirname(D3)
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, "site-tools"))

import artifact_envelope as ae  # noqa: E402
import atomic_write  # noqa: E402
import d3_status  # noqa: E402

TRANSITION = "aws-rerun-2026-12-25"
RUN_DIR = os.path.join("d3", "runs", "rerun-transition-2026-12-25")
SPEC_SHA = "56513fdcf6c0d2f7ee5419ee640773be2da47746daf7c9f606e29f692806e1ee"

# registry id, artefact filename stem, completed_at (artefact mtime on
# the instance, corroborated by the chain-log gate line), started_at
# (chain-log line for the final, artefact-producing training run)
MODELS = [
    ("cpl", "cpl", "2026-12-23T04:42:14Z", "2026-12-23T04:40:29Z"),
    ("fwe", "fwE", "2026-12-24T04:59:45Z", "2026-12-24T04:51:00Z"),
    ("fwm", "fwM", "2026-12-25T05:02:59Z", "2026-12-25T05:01:21Z"),
]

CODE_MD5_BASIS = ("md5 verified identical at transition, local tree "
                  "vs instance: theory_routes.py "
                  "c02e57b16ba1883c503d3f9ec62f88de, train_emu.py "
                  "a3d08c886fe5f4cb145223329a0eaea9, gen_focused.py "
                  "7e75cf25f7779391b644a23484c43abb, scout.py "
                  "1b265e4921f76715e812db8c281859a5, stageC.py "
                  "6699e672a6cb0426096da9c9437aec80")


def _sha_file(rel):
    with open(os.path.join(ROOT, rel), "rb") as f:
        buf = f.read()
    return hashlib.sha256(buf).hexdigest(), len(buf)


def _fail(msg):
    print(f"TRANSITION ABORTED: {msg}", file=sys.stderr)
    sys.exit(1)


def main():
    reg_path = os.path.join(ROOT, "d3", "expected-runs.json")
    registry = json.load(open(reg_path, encoding="utf-8"))

    # ---- preconditions: payloads strict-decode; nothing pre-exists
    payloads = {}
    for reg_id, stem, _done, _start in MODELS:
        rel = os.path.join("d3", "results", f"emu_{stem}.json")
        payload, err = d3_status.strict_decode(
            open(os.path.join(ROOT, rel), "rb").read())
        if err:
            _fail(f"{rel} fails strict decode: {err}")
        payloads[reg_id] = (rel, payload)
        sc_rel = rel + ".provenance.json"
        if os.path.exists(os.path.join(ROOT, sc_rel)):
            _fail(f"{sc_rel} already exists — the transition runs once")
    targets = [e for e in registry["entries"]
               if e["stage_id"] == "stageB_gate"
               and e["model_id"] in {m[0] for m in MODELS}
               and e["artifact_kind"] == "emulator_gate"]
    if len(targets) != 4:  # cpl, fwe, and the migration's duplicate fwm stub
        _fail(f"expected 4 stub entries for the three pairs, "
              f"found {len(targets)}")
    for e in targets:
        if isinstance(e.get("legacy"), dict):
            _fail(f"registry entry {e['model_id']} already carries a "
                  f"legacy block — the transition runs once")

    _spec, spec_sha = ae.load_acceptance_spec(ROOT, "emulator_gate")
    if spec_sha != SPEC_SHA:
        _fail(f"acceptance spec hashes to {spec_sha}, not {SPEC_SHA}")
    _m, tree_sha, src_manifest_sha, src_commit, src_kind = \
        ae.build_source_manifest(ROOT, "emulator_gate")
    src_identity = {"source_tree_sha256": tree_sha,
                    "source_manifest_sha256": src_manifest_sha,
                    "source_identity_kind": src_kind,
                    "source_commit": src_commit}

    now = "2026-12-25T05:20:00Z"  # transition execution (record time)
    sidecar_info = {}
    for reg_id, stem, completed, started in MODELS:
        rel, payload = payloads[reg_id]
        sha, nbytes = _sha_file(rel)
        man_rel = os.path.join(RUN_DIR, f"emu_{stem}-input-manifest.json")
        man = json.load(open(os.path.join(ROOT, man_rel),
                             encoding="utf-8"))
        input_sha = ae.canonical_sha256(man)
        rev = ae.compute_model_revision(reg_id)
        cfg_sha = ae.canonical_sha256(ae.emu_configuration(reg_id,
                                                           0.1, 0.5))
        best = next(c for c in payload["candidates"]
                    if c["name"] == payload["best"])
        sidecar = {
            "kind": "legacy-provenance-sidecar",
            "sidecar_version": 1,
            "transition": TRANSITION,
            "original": {
                "path": rel.replace(os.sep, "/"),
                "sha256": sha,
                "bytes": nbytes,
                "model_id": reg_id,
                "artifact_kind": "emulator_gate",
            },
            "verified_provenance": {
                "producer": {
                    "value": "d3/code/train_emu.py",
                    "basis": "the producing script, named in the "
                             "re-run chain log and run record (AWS "
                             "instance tim-project-d3, Dec 23–25, "
                             "2026); the instance's code tree is "
                             "byte-identical to this tree for the "
                             "producing files (" + CODE_MD5_BASIS + ")",
                },
                "model_revision": {
                    "value": rev,
                    "basis": "computed at transition by "
                             "artifact_envelope.compute_model_revision "
                             "from theory_routes' structures (the "
                             "model definition the re-run executed; "
                             "theory_routes.py byte-identical local "
                             "vs instance, md5 above)",
                },
                "configuration_sha256": {
                    "value": cfg_sha,
                    "basis": "canonical hash of the configuration "
                             "the payload itself records (gate "
                             "targets 0.1/0.5, candidate set, n_pca "
                             "rule)",
                },
                "input_manifest_sha256": {
                    "value": input_sha,
                    "basis": "transition input manifest at "
                             + man_rel.replace(os.sep, "/")
                             + " — the producers' selection scan "
                               "replicated read-only on the "
                               "instance (the pools live there) and "
                               "asserted against the payload's "
                               "counts; the manifest's canonical hash "
                               "recomputed identically on this tree",
                },
                "acceptance_spec_sha256": {
                    "value": spec_sha,
                    "basis": "SHA-256 of "
                             "d3/specs/emulator_gate-acceptance-v1.json, "
                             "the versioned filing of the gate "
                             "definition the payload asserts",
                },
                "started_at_utc": {
                    "value": started,
                    "basis": "chain.log timestamp on the instance "
                             "for the final (artefact-producing) "
                             "training run of this model",
                },
                "completed_at_utc": {
                    "value": completed,
                    "basis": "the artefact file's mtime on the "
                             "instance (UTC), corroborated by the "
                             "chain log's gate line at the same "
                             "second",
                },
                "gate_outcome": {
                    "passed": payload["gate"]["passed"],
                    "best": payload["best"],
                    "rms": best["rms"],
                    "maxabs": best["maxabs"],
                    "n_train": payload["n_train"],
                    "n_valid": payload["n_valid"],
                },
            },
            "unresolved": [
                {"field": "run_id",
                 "reason": "no run identity was minted at production "
                           "time; the re-run is identified in the "
                           "record by its chain-log timestamps and "
                           "the run record, not by a run identifier; "
                           "a run_id minted now would be a "
                           "fabrication"},
                {"field": "environment_manifest_sha256",
                 "reason": "no environment manifest was written at "
                           "production time; the instance environment "
                           "was rebuilt bit-for-bit from this "
                           "project's environment record at the "
                           "Dec 22, 2026 migration (run record), but "
                           "no manifest of the running process was "
                           "produced, and none is reconstructed after "
                           "the fact"},
                {"field": "source_identity",
                 "reason": "the envelope-schema source identity of "
                           "the code as run was not captured at "
                           "production time. The producing files "
                           "survive unedited on the instance and are "
                           "byte-identical to this tree (md5 values "
                           "in the producer basis above), but no "
                           "source manifest was built by the run "
                           "itself; not backfilled"},
            ],
        }
        sc_rel = rel + ".provenance.json"
        atomic_write.write_json_atomic(os.path.join(ROOT, sc_rel),
                                       sidecar)
        sc_sha, sc_bytes = _sha_file(sc_rel)
        sidecar_info[reg_id] = {
            "rel": rel, "sha": sha, "bytes": nbytes,
            "sc_rel": sc_rel, "sc_sha": sc_sha, "sc_bytes": sc_bytes,
            "rev": rev, "cfg_sha": cfg_sha, "input_sha": input_sha,
        }
        print(f"{reg_id}: sidecar written {sc_rel} sha {sc_sha[:16]}…")

    # ---- integrity-manifest entries (artefacts + sidecars)
    for reg_id, _stem, _d, _s in MODELS:
        info = sidecar_info[reg_id]
        ae.append_integrity_manifest(ROOT, {
            "path": info["rel"].replace(os.sep, "/"),
            "artifact_id": None, "bytes": info["bytes"],
            "sha256": info["sha"], "schema_version": "legacy",
            "run_id": None, "recorded_at_utc": now,
            "note": "entered by the adopted re-run transition "
                    "(" + TRANSITION + ")"})
        ae.append_integrity_manifest(ROOT, {
            "path": info["sc_rel"].replace(os.sep, "/"),
            "artifact_id": None, "bytes": info["sc_bytes"],
            "sha256": info["sc_sha"],
            "schema_version": "legacy-sidecar",
            "run_id": None, "recorded_at_utc": now,
            "note": "entered by the adopted re-run transition "
                    "(" + TRANSITION + ")"})
    print("integrity manifest: 6 entries appended")

    # ---- registry: stubs -> full entries with legacy blocks
    for e in targets:
        info = sidecar_info[e["model_id"]]
        e.update({
            "expected_producer": "d3/code/train_emu.py",
            "expected_model_revision": info["rev"],
            "expected_configuration_sha256": info["cfg_sha"],
            "expected_acceptance_spec_sha256": spec_sha,
            "expected_input_manifest_sha256": info["input_sha"],
            "accepted_source_identities": [src_identity],
            "expected_source_note":
                "the accepted source identity is computed at the "
                "re-run transition from the producing files of this "
                "tree (byte-identical to the instance tree the "
                "re-run executed); it authorises FUTURE enveloped "
                "artefacts for this pair. The re-run artefact's own "
                "envelope-schema source identity was not captured "
                "at production and is not asserted (see its "
                "sidecar's unresolved list).",
            "legacy": {
                "artifact_sha256": info["sha"],
                "sidecar_path": info["sc_rel"].replace(os.sep, "/"),
                "sidecar_sha256": info["sc_sha"],
                "transition": TRANSITION,
            },
        })
    atomic_write.write_json_atomic(reg_path, registry)
    print("registry: 4 entries completed (cpl, fwe, fwm x2)")
    print("TRANSITION DONE")


if __name__ == "__main__":
    main()
