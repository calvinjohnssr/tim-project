#!/usr/bin/env python3
"""Validator for the Tim Project inter-agent comms protocol (Muse <-> ChatGPT).

Deterministic checks ONLY -- this script performs no AI reasoning and its
output must never be represented as any. It implements, with the Python
standard library alone (no jsonschema dependency), the checks defined by
comms/schema/message.schema.json and comms/schema/manifest.schema.json and
by reference/comms-protocol.md:

  * every message file parses and conforms to the message schema
    (required fields, enums, ID / assignment-ID / hash formats);
  * every message's sha256 recomputes from the canonical serialization
    (protocol section 7: sha256 field removed, keys sorted recursively,
    compact separators, UTF-8);
  * message IDs are unique across both directions; per-sender-per-year
    sequence gaps are reported as warnings;
  * the manifest agrees with the files (one entry per real message,
    matching path and hash, valid status) and with ledger.json
    (processed flags <-> processed_ledger <-> ledger.json, no duplicates);
  * mechanical conflicts (protocol section 8): the same assignment_id
    claimed by two assignment messages, or completed by two completion
    messages; a completion that references a message whose hash fails.

Usage:
    python3 validate_comms.py [--root PATH] [--rebuild-manifest] [--quiet]

--root defaults to the comms/ tree two levels above this script's repo
location (repo-root comms/). --rebuild-manifest regenerates manifest.json
from the message files alone (the protocol section 11 recovery procedure):
statuses are re-derived from tracking evidence in the tree (a completion
referencing the message -> completed; an ack referencing it ->
acknowledged; otherwise posted), acked_by_recipient likewise, and the
processed ledger is preserved from the old manifest / ledger.json when
available. Rebuild is lossy for in-progress states by design and says so.

Exit codes: 0 = no errors (warnings allowed); 1 = errors found;
2 = usage / IO failure.
"""

import argparse
import hashlib
import json
import math
import re
import sys
from pathlib import Path

MESSAGE_TYPES = {
    "assignment", "response", "ack", "completion", "blocker",
    "approval-request", "crosswalk-note", "correction", "announcement",
    # Added by protocol Amendment 1 (Dec 19, 2026 — Calvin's infrastructure
    # expansion directive, section 3): scientific challenges, research
    # checkpoints, independent reviews. Keep in step with
    # comms/schema/message.schema.json.
    "challenge", "checkpoint", "review",
}
SENDERS = {"claude", "chatgpt"}
RECIPIENTS = {"claude", "chatgpt", "calvin"}
PRIORITIES = {"routine", "elevated", "urgent"}
STATUSES = {"posted", "acknowledged", "in-progress", "completed", "blocked", "superseded"}
REF_KINDS = {"commit", "file", "url", "message"}
REQUIRED_FIELDS = [
    "id", "sender", "recipient", "type", "utc_timestamp", "priority",
    "subject", "body", "references", "depends_on", "assignment_id",
    "status", "sha256", "supersedes",
]
ID_RE = re.compile(r"^MSG-\d{4}-\d{4}$")
ASSIGN_RE = re.compile(r"^ASSIGN-\d{4}-\d{4}$")
HASH_RE = re.compile(r"^[0-9a-f]{64}$")
TS_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")

errors = []
warnings = []


def err(msg):
    errors.append(msg)


def warn(msg):
    warnings.append(msg)


def canonical_bytes(message):
    """Protocol section 7 canonical serialization."""
    stripped = {k: v for k, v in message.items() if k != "sha256"}
    return json.dumps(
        stripped, sort_keys=True, separators=(",", ":"), ensure_ascii=False
    ).encode("utf-8")


def canonical_hash(message):
    return hashlib.sha256(canonical_bytes(message)).hexdigest()


def check_message(msg, where):
    """Schema-level checks on one parsed message. Returns its id or None."""
    if not isinstance(msg, dict):
        err(f"{where}: not a JSON object")
        return None
    for field in REQUIRED_FIELDS:
        if field not in msg:
            err(f"{where}: missing required field '{field}'")
    extra = set(msg) - set(REQUIRED_FIELDS)
    if extra:
        err(f"{where}: unexpected field(s) {sorted(extra)} (schema is closed)")
    mid = msg.get("id")
    if not isinstance(mid, str) or not ID_RE.match(mid or ""):
        err(f"{where}: id {mid!r} does not match MSG-YYYY-NNNN")
        return None
    if msg.get("sender") not in SENDERS:
        err(f"{where}: sender {msg.get('sender')!r} not in {sorted(SENDERS)}")
    if msg.get("recipient") not in RECIPIENTS:
        err(f"{where}: recipient {msg.get('recipient')!r} not in {sorted(RECIPIENTS)}")
    if msg.get("sender") and msg.get("sender") == msg.get("recipient"):
        err(f"{where}: sender == recipient ({msg.get('sender')}) -- a message to oneself is not channel traffic")
    if msg.get("type") not in MESSAGE_TYPES:
        err(f"{where}: type {msg.get('type')!r} not a protocol message type")
    if not TS_RE.match(str(msg.get("utc_timestamp", ""))):
        err(f"{where}: utc_timestamp {msg.get('utc_timestamp')!r} is not ISO-8601 UTC (YYYY-MM-DDTHH:MM:SSZ)")
    if msg.get("priority") not in PRIORITIES:
        err(f"{where}: priority {msg.get('priority')!r} not in {sorted(PRIORITIES)}")
    if not isinstance(msg.get("subject"), str) or not msg.get("subject"):
        err(f"{where}: subject must be a non-empty string")
    if not isinstance(msg.get("body"), str) or not msg.get("body"):
        err(f"{where}: body must be a non-empty string")
    refs = msg.get("references")
    if not isinstance(refs, list):
        err(f"{where}: references must be an array")
    else:
        for i, ref in enumerate(refs):
            if not isinstance(ref, dict) or set(ref) != {"kind", "value"}:
                err(f"{where}: references[{i}] must be an object with exactly kind+value")
            elif ref["kind"] not in REF_KINDS:
                err(f"{where}: references[{i}].kind {ref['kind']!r} not in {sorted(REF_KINDS)}")
            elif not isinstance(ref["value"], str) or not ref["value"]:
                err(f"{where}: references[{i}].value must be a non-empty string")
    deps = msg.get("depends_on")
    if not isinstance(deps, list) or any(not ID_RE.match(str(d)) for d in deps or []):
        err(f"{where}: depends_on must be an array of message IDs")
    elif len(set(deps)) != len(deps):
        err(f"{where}: depends_on contains duplicates")
    aid = msg.get("assignment_id")
    if aid is not None and not (isinstance(aid, str) and ASSIGN_RE.match(aid)):
        err(f"{where}: assignment_id {aid!r} does not match ASSIGN-YYYY-NNNN")
    if msg.get("type") == "assignment" and not aid:
        err(f"{where}: an assignment message must carry an assignment_id")
    if msg.get("status") not in STATUSES:
        err(f"{where}: status {msg.get('status')!r} not a lifecycle state")
    sup = msg.get("supersedes")
    if sup is not None and not (isinstance(sup, str) and ID_RE.match(sup)):
        err(f"{where}: supersedes {sup!r} is neither null nor a message ID")
    h = msg.get("sha256")
    if not isinstance(h, str) or not HASH_RE.match(h or ""):
        err(f"{where}: sha256 {h!r} is not a 64-char lowercase hex digest")
    else:
        actual = canonical_hash(msg)
        if actual != h:
            err(f"{where}: HASH MISMATCH -- stored {h[:16]}... recomputed {actual[:16]}... (protocol section 7: work on this message halts; file a blocker)")
    return mid


def _reject_constant(value):
    raise ValueError(f"nonstandard JSON constant: {value}")


def _finite_float(value):
    number = float(value)
    if not math.isfinite(number):
        raise ValueError("nonfinite JSON number")
    return number


def _unique_pairs(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate key: {key}")
        result[key] = value
    return result


def load_json(path, where):
    # Strict loading (adopted Dec 19, 2026 from the ChatGPT research repo's
    # quality-gate discipline, coordination report 2026-12-19 §3): Python's
    # json module otherwise accepts NaN/Infinity constants, overflows 1e999
    # to inf, and silently keeps the last of duplicate keys -- none of which
    # a hash-sealed canonical record may contain.
    try:
        return json.loads(path.read_text(encoding="utf-8"),
                          parse_constant=_reject_constant,
                          parse_float=_finite_float,
                          object_pairs_hook=_unique_pairs)
    except Exception as exc:  # noqa: BLE001 - report and continue
        err(f"{where}: cannot parse JSON ({exc})")
        return None


def collect_messages(root):
    """Return (real, examples): dicts id -> (message, relpath)."""
    real, examples = {}, {}
    for sub, store, is_example in (
        ("to-chatgpt", real, False),
        ("from-chatgpt", real, False),
        ("examples", examples, True),
    ):
        d = root / sub
        if not d.is_dir():
            err(f"missing directory: comms/{sub}/")
            continue
        for path in sorted(d.glob("*.json")):
            rel = f"{sub}/{path.name}"
            msg = load_json(path, rel)
            if msg is None:
                continue
            mid = check_message(msg, rel)
            if mid is None:
                continue
            if mid in store:
                err(f"{rel}: duplicate message ID {mid} (also at {store[mid][1]}) -- IDs are unique across both directions")
                continue
            if not is_example and path.name != f"{mid}.json":
                warn(f"{rel}: filename does not equal <id>.json ({mid}.json expected)")
            store[mid] = (msg, rel)
    return real, examples


def check_sequence(messages):
    by_key = {}
    for msg, _rel in messages.values():
        year = msg["id"][4:8]
        by_key.setdefault((msg["sender"], year), []).append(int(msg["id"][9:]))
    for (sender, year), nums in sorted(by_key.items()):
        nums.sort()
        missing = [n for n in range(nums[0], nums[-1] + 1) if n not in nums]
        if missing:
            if len(missing) <= 8:
                detail = ", ".join(f"MSG-{year}-{n:04d}" for n in missing)
            else:
                detail = (f"{len(missing)} IDs between MSG-{year}-{missing[0]:04d} "
                          f"and MSG-{year}-{missing[-1]:04d}")
            warn(
                f"sequence gap: sender={sender} year={year} missing {detail}"
                " (a gap is legitimate only if the number was never posted; renumbering is forbidden)"
            )


def check_conflicts(messages):
    assign_claims = {}
    completion_claims = {}
    failed_hash_ids = set()
    for msg, rel in messages.values():
        stored = msg.get("sha256")
        if isinstance(stored, str) and HASH_RE.match(stored) and canonical_hash(msg) != stored:
            failed_hash_ids.add(msg["id"])
        aid = msg.get("assignment_id")
        if not aid:
            continue
        if msg["type"] == "assignment":
            assign_claims.setdefault(aid, []).append((msg["id"], rel))
        if msg["type"] == "completion":
            completion_claims.setdefault(aid, []).append((msg["id"], rel))
    for aid, claims in sorted(assign_claims.items()):
        if len(claims) > 1:
            err(f"CONFLICT: assignment {aid} claimed by {len(claims)} assignment messages: "
                + ", ".join(c[0] for c in claims)
                + " (protocol section 8: the operative record governs; file a crosswalk-note)")
    for aid, claims in sorted(completion_claims.items()):
        if len(claims) > 1:
            err(f"CONFLICT: assignment {aid} completed by {len(claims)} completion messages: "
                + ", ".join(c[0] for c in claims))
    for msg, rel in messages.values():
        if msg["type"] != "completion":
            continue
        pointed = set(msg.get("depends_on") or [])
        pointed |= {r["value"] for r in msg.get("references", []) if r.get("kind") == "message"}
        bad = pointed & failed_hash_ids
        if bad:
            err(f"CONFLICT: completion {msg['id']} claims work against hash-failed message(s) "
                + ", ".join(sorted(bad)) + " -- not credited (protocol section 8)")


def check_manifest(root, messages):
    mpath = root / "manifest.json"
    if not mpath.is_file():
        err("manifest.json missing (recover with --rebuild-manifest; protocol section 11)")
        return
    manifest = load_json(mpath, "manifest.json")
    if manifest is None:
        return
    for field in ("messages", "processed_ledger", "last_updated_utc"):
        if field not in manifest:
            err(f"manifest.json: missing required field '{field}'")
    if not TS_RE.match(str(manifest.get("last_updated_utc", ""))):
        err("manifest.json: last_updated_utc is not ISO-8601 UTC")
    entries = manifest.get("messages")
    if not isinstance(entries, list):
        err("manifest.json: messages must be an array")
        return
    seen = {}
    for i, e in enumerate(entries):
        where = f"manifest.json messages[{i}]"
        if not isinstance(e, dict):
            err(f"{where}: not an object")
            continue
        for field in ("id", "file", "sha256", "status", "acked_by_recipient", "processed"):
            if field not in e:
                err(f"{where}: missing field '{field}'")
        mid = e.get("id")
        if mid in seen:
            err(f"{where}: duplicate manifest entry for {mid}")
        seen[mid] = e
        if e.get("status") not in STATUSES:
            err(f"{where}: status {e.get('status')!r} not a lifecycle state")
        if mid not in messages:
            err(f"{where}: entry for {mid} has no message file in to-chatgpt/ or from-chatgpt/")
            continue
        msg, rel = messages[mid]
        if e.get("file") != rel:
            err(f"{where}: file {e.get('file')!r} != actual {rel!r}")
        if e.get("sha256") != msg.get("sha256"):
            err(f"{where}: manifest hash for {mid} != message hash (manifest is stale or the message changed)")
        if e.get("direction") == "inbound" and not e.get("source_commit"):
            err(f"{where}: inbound mirror {mid} carries no source_commit (protocol section 3)")
    for mid in messages:
        if mid not in seen:
            err(f"manifest.json: no entry for posted message {mid} ({messages[mid][1]})")
    # ledger consistency: manifest processed flags <-> processed_ledger <-> ledger.json
    ledger_list = manifest.get("processed_ledger")
    if not isinstance(ledger_list, list):
        err("manifest.json: processed_ledger must be an array")
        ledger_list = []
    if len(set(ledger_list)) != len(ledger_list):
        err("manifest.json: processed_ledger contains duplicates -- re-processing a ledgered ID is refused (protocol section 6)")
    flagged = {e["id"] for e in entries if isinstance(e, dict) and e.get("processed")}
    if set(ledger_list) != flagged:
        err(f"manifest.json: processed_ledger {sorted(ledger_list)} != IDs flagged processed {sorted(flagged)}")
    lpath = root / "ledger.json"
    if not lpath.is_file():
        err("ledger.json missing")
    else:
        ledger = load_json(lpath, "ledger.json")
        if isinstance(ledger, dict):
            lp = ledger.get("processed")
            if not isinstance(lp, list):
                err("ledger.json: 'processed' must be an array of message IDs")
            else:
                if len(set(lp)) != len(lp):
                    err("ledger.json: duplicate IDs in processed -- re-processing a ledgered ID is refused (protocol section 6)")
                if set(lp) != set(ledger_list):
                    err("ledger.json processed set != manifest processed_ledger set")
                for mid in lp:
                    if mid not in messages:
                        err(f"ledger.json: processed ID {mid} has no message file")
                    elif not messages[mid][1].startswith("from-chatgpt/"):
                        err(f"ledger.json: processed ID {mid} is not an inbound message -- the ledger records messages this keeper received and acted on")


def rebuild_manifest(root, messages):
    """Protocol section 11 recovery: regenerate manifest.json from files."""
    referenced_by = {}
    for msg, _rel in messages.values():
        targets = set(msg.get("depends_on") or [])
        targets |= {r["value"] for r in msg.get("references", []) if r.get("kind") == "message"}
        if msg.get("supersedes"):
            targets.add(msg["supersedes"])
        for t in targets:
            referenced_by.setdefault(t, []).append(msg)
    old_processed = set()
    old_entries = {}
    mpath = root / "manifest.json"
    if mpath.is_file():
        old = load_json(mpath, "manifest.json (pre-rebuild)")
        if isinstance(old, dict):
            old_processed = set(old.get("processed_ledger") or [])
            for e in old.get("messages") or []:
                if isinstance(e, dict) and e.get("id"):
                    old_entries[e["id"]] = e
    lpath = root / "ledger.json"
    if lpath.is_file():
        ledger = load_json(lpath, "ledger.json (pre-rebuild)")
        if isinstance(ledger, dict):
            old_processed |= set(ledger.get("processed") or [])
    entries = []
    for mid in sorted(messages):
        msg, rel = messages[mid]
        direction = "outbound" if rel.startswith("to-") else "inbound"
        referrers = referenced_by.get(mid, [])
        status = "posted"
        if any(r["type"] == "completion" for r in referrers):
            status = "completed"
        elif any(r["type"] == "ack" for r in referrers):
            status = "acknowledged"
        elif msg.get("status") in STATUSES and direction == "outbound":
            status = msg["status"]
        entries.append({
            "id": mid,
            "file": rel,
            "sha256": msg["sha256"],
            "status": status,
            "direction": direction,
            # Import provenance is not a status: preserve it from the old
            # manifest when it exists, rather than discarding it in recovery.
            "source_commit": old_entries.get(mid, {}).get("source_commit"),
            "acked_by_recipient": any(r["type"] == "ack" for r in referrers)
            or bool(old_entries.get(mid, {}).get("acked_by_recipient")),
            "processed": mid in old_processed,
        })
    from datetime import datetime, timezone
    manifest = {
        "messages": entries,
        "processed_ledger": sorted(old_processed),
        "last_updated_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    }
    mpath.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"manifest rebuilt from {len(entries)} message file(s); "
          f"processed ledger preserved ({len(old_processed)} ID(s)). "
          "NOTE: rebuild is lossy for in-progress/blocked states -- re-derive them "
          "from the partner manifest and file a crosswalk-note (protocol section 11). "
          "Inbound source_commit provenance is NOT recoverable from message files: "
          "re-import mirrors from the partner repository to restore it, then re-validate.")


def main(argv=None):
    ap = argparse.ArgumentParser(description="Deterministic validator for the inter-agent comms protocol.")
    ap.add_argument("--root", type=Path, default=None,
                    help="comms/ tree to validate (default: ../../comms relative to this script)")
    ap.add_argument("--rebuild-manifest", action="store_true",
                    help="regenerate manifest.json from the message files, then validate")
    ap.add_argument("--quiet", action="store_true", help="print only the summary line")
    args = ap.parse_args(argv)

    root = args.root or (Path(__file__).resolve().parents[2] / "comms")
    if not root.is_dir():
        print(f"FATAL: comms root not found: {root}", file=sys.stderr)
        return 2

    real, examples = collect_messages(root)
    if args.rebuild_manifest:
        rebuild_manifest(root, real)
        # re-collect so the fresh manifest is what gets checked
        errors.clear(); warnings.clear()
        real, examples = collect_messages(root)
    check_sequence(real)
    check_conflicts(real)
    check_manifest(root, real)

    if not args.quiet:
        for w in warnings:
            print(f"[WARN]  {w}")
        for e in errors:
            print(f"[ERROR] {e}")
    print(f"comms-validate: {len(real)} message(s), {len(examples)} example(s), "
          f"{len(warnings)} warning(s), {len(errors)} error(s) -- "
          + ("PASS" if not errors else "FAIL"))
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main())
