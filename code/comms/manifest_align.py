#!/usr/bin/env python3
"""OCLP Phase 3 manifest convention alignment (Dec 29, 2026).

Adds the three genuinely missing One-Commit Lane Protocol convention
fields to every entry of comms/manifest.json, ADDITIVELY — every
existing field and value is preserved exactly, in its existing order:

  bytes           byte size of the message file at comms/<file>
  note            one line derived from the message file itself (its
                  subject if present, else its type; whitespace
                  collapsed; truncated to 160 chars)
  prev_entry_hash SHA-256 hex of the UTF-8 string
                  "<sender>:<id>:<sha256>" of the PREVIOUS entry in
                  manifest order; for the first entry, the SHA-256 of
                  the empty string. (A manifest-order hash chain —
                  distinct from, and not a replacement for,
                  comms/chain.jsonl, whose format is unchanged.)

Mapping note (recorded in the Phase 3 checkpoint; no renames): this
lane's `file` is the convention's path field and `status` is the
convention's state field — both are validator-bound pre-existing names
and stay; identity is the (sender, id) composite.

Also refreshes last_updated_utc to the migration time. Nothing else at
top level changes. The write goes through the project's atomic writer
(site-tools/atomic_write.py, write_bytes_atomic) with the manifest's
existing on-disk style (json.dumps indent=1, ensure_ascii=False, UTF-8,
trailing newline).

Idempotent: an entry that already carries all three fields with the
correct values is left untouched; a run that would change nothing
prints NO-CHANGES and writes nothing.

Usage: python3 manifest_align.py [--root PATH]
--root defaults to the comms/ tree two levels above this script.
"""
import argparse
import hashlib
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "site-tools"))
from atomic_write import write_bytes_atomic  # noqa: E402

EMPTY_SHA256 = hashlib.sha256(b"").hexdigest()


def derive_note(msg):
    text = msg.get("subject") or msg.get("type") or ""
    return " ".join(str(text).split())[:160]


def align(root):
    mpath = root / "manifest.json"
    manifest = json.loads(mpath.read_text(encoding="utf-8"))
    entries = manifest["messages"]
    prev_hash = EMPTY_SHA256
    changed = 0
    for e in entries:
        fpath = root / e["file"]
        want = {
            "bytes": fpath.stat().st_size,
            "note": derive_note(json.loads(fpath.read_text(encoding="utf-8"))),
            "prev_entry_hash": prev_hash,
        }
        for k, v in want.items():
            if e.get(k) != v:
                e[k] = v
                changed += 1
        prev_hash = hashlib.sha256(
            f"{e['sender']}:{e['id']}:{e['sha256']}".encode("utf-8")
        ).hexdigest()
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    if changed == 0 and manifest.get("last_updated_utc") == now:
        print("NO-CHANGES: manifest already aligned")
        return 0
    manifest["last_updated_utc"] = now
    data = (json.dumps(manifest, indent=1, ensure_ascii=False)
            + "\n").encode("utf-8")
    digest = write_bytes_atomic(str(mpath), data)
    print(f"aligned {len(entries)} entries ({changed} field values set); "
          f"manifest sha256 {digest}; last_updated_utc {now}")
    return 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=None)
    a = ap.parse_args()
    root = Path(a.root) if a.root else Path(__file__).resolve().parents[2] / "comms"
    sys.exit(align(root))
