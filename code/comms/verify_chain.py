#!/usr/bin/env python3
"""Verify the Amendment 9 prev_hash chain (comms/chain.jsonl).

Protocol Amendment 9.5 (Dec 23, 2026): every filing-ledger entry since
claude:MSG-2026-0032 is chained -- each entry carries prev_hash (the
previous entry's entry_hash) and entry_hash = SHA-256 over the
canonical form (protocol section 7 serialization: keys sorted
recursively, compact separators, UTF-8) of the entry with entry_hash
removed. The first entry's prev_hash is the GENESIS: the section 7
seal of the last pre-Amendment-9 message, claude:MSG-2026-0031
(4d4d75a2e87970fe5a355ab0b4a5140a7e0828ed8335821ea4d6c33f4f7134af),
recorded in the amendment itself. Historical entries are never
modified or back-filled; the chain binds forward from the genesis.

This walk recomputes every link genesis->head and reports any break:
an edited, reordered, inserted, or deleted-middle entry fails here.
It cannot detect truncation of the tail -- that is what the external
anchor (comms/chain-anchor.json in the collaboration repo, posted each
filing round) is for; this script reports the head hash and entry
count so a caller can compare them against the anchor.

Deterministic check only; performs no AI reasoning (protocol section 9).

Usage:
    python3 verify_chain.py [--root PATH]

--root defaults to the comms/ tree two levels above this script.
Exit codes: 0 = chain intact; 1 = break found; 2 = usage / IO failure.
"""

import argparse
import hashlib
import json
import sys
from pathlib import Path

GENESIS_PREV_HASH = "4d4d75a2e87970fe5a355ab0b4a5140a7e0828ed8335821ea4d6c33f4f7134af"
GENESIS_IDENTITY = "claude:MSG-2026-0031"


def canonical_bytes(obj):
    stripped = {k: v for k, v in obj.items() if k != "entry_hash"}
    return json.dumps(
        stripped, sort_keys=True, separators=(",", ":"), ensure_ascii=False,
        allow_nan=False,
    ).encode("utf-8")


def entry_hash(entry):
    return hashlib.sha256(canonical_bytes(entry)).hexdigest()


def verify(root):
    """Returns (ok, lines, head_hash, count)."""
    lines = []
    path = root / "chain.jsonl"
    if not path.is_file():
        return False, [f"FAIL: chain file missing at {path} -- "
                       "DO: restore comms/chain.jsonl from the repository "
                       "record; if it never existed, Amendment 9.5 is not "
                       "in force on this tree."], None, 0
    entries = []
    for i, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not raw.strip():
            continue
        try:
            entries.append(json.loads(raw))
        except Exception as exc:  # noqa: BLE001
            return False, [f"FAIL: chain.jsonl line {i} does not parse ({exc}) -- "
                           "DO: treat the chain as broken from this line; recover "
                           "the line from the repository record, never by editing "
                           "a later entry."], None, 0
    prev = GENESIS_PREV_HASH
    for i, entry in enumerate(entries, 1):
        where = f"entry {i} ({entry.get('identity', '?')})"
        if entry.get("seq") != i:
            lines.append(f"FAIL: {where}: seq is {entry.get('seq')!r}, expected {i} -- "
                         "DO: an entry was inserted, removed, or reordered; reconcile "
                         "against the collaboration-repo anchor before trusting any "
                         "later entry.")
            return False, lines, None, len(entries)
        if entry.get("prev_hash") != prev:
            lines.append(f"FAIL: {where}: prev_hash {str(entry.get('prev_hash'))[:16]}... "
                         f"!= expected {prev[:16]}... -- DO: the chain is broken at "
                         "this link; the previous entry (or this entry's prev_hash) "
                         "was altered. Recover from the repository record and the "
                         "external anchor; never re-seal forward.")
            return False, lines, None, len(entries)
        recomputed = entry_hash(entry)
        if recomputed != entry.get("entry_hash"):
            lines.append(f"FAIL: {where}: entry_hash {str(entry.get('entry_hash'))[:16]}... "
                         f"does not recompute (got {recomputed[:16]}...) -- DO: this "
                         "entry's content changed after chaining; treat the entry as "
                         "untrusted and reconcile against the anchor and the message "
                         "file it names.")
            return False, lines, None, len(entries)
        prev = entry["entry_hash"]
    lines.append(f"OK: chain intact -- {len(entries)} entr"
                 f"{'y' if len(entries) == 1 else 'ies'}, genesis bound to "
                 f"{GENESIS_IDENTITY}, head {prev[:16]}...")
    return True, lines, prev, len(entries)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Verify the Amendment 9 prev_hash chain.")
    ap.add_argument("--root", type=Path, default=None,
                    help="comms/ tree (default: ../../comms relative to this script)")
    args = ap.parse_args(argv)
    root = args.root or (Path(__file__).resolve().parents[2] / "comms")
    if not root.is_dir():
        print(f"FATAL: comms root not found: {root}", file=sys.stderr)
        return 2
    ok, lines, head, count = verify(root)
    for line in lines:
        print(line)
    print(f"chain-verify: {count} entr{'y' if count == 1 else 'ies'}, head "
          f"{(head or 'none')[:16]}..., " + ("PASS" if ok else "FAIL"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
