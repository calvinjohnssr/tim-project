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
  * message identity is the composite (sender, id): IDs are allocated
    sequentially PER SENDER per year, so the same bare ID issued by two
    senders denotes two different messages and both may coexist in the
    merged tree (challenge CG-COMMS-001, Dec 19, 2026). Manifest entries,
    the processed ledger, and conflict keys are all sender-qualified;
  * publication classification (protocol Amendment 3, Dec 19, 2026):
    every message posted after the amendment carries a required
    "publication" field ("public" | "private"), enforced fail-closed.
    The sealed messages grandfathered by the amendment (claude
    MSG-2026-0001..MSG-2026-0007) predate the field and are treated as
    public. A message classified "private" must never be present in
    this (operative, public) tree at all -- its presence here is an
    error, because only public messages are mirrored into this repo;
  * message IDs show no per-sender-per-year sequence gaps beyond what
    is reported as warnings;
  * the manifest agrees with the files (one entry per real message,
    matching path and hash, valid status) and with ledger.json
    (processed flags <-> processed_ledger <-> ledger.json, no duplicates);
  * mechanical conflicts (protocol section 8): the same assignment_id
    claimed by two assignment messages, or completed by two completion
    messages; a completion that references a message whose hash fails;
  * reference ambiguity (CG-COMMS-005, Dec 19, 2026): a bare reference
    whose target ID is held by BOTH senders cannot be resolved by rule
    when the referrer may have intended its own twin -- the mechanical
    decision paths (completion credit, manifest-rebuild attribution)
    refuse to guess (conflict error / unattributed + reported), and
    every ambiguous bare reference is surfaced as a warning.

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
# Amendment 3 (Dec 19, 2026): "publication" is required on every message
# posted after the amendment and is a permitted field on any message.
# The sealed messages below predate it and are grandfathered as public;
# they are never edited (protocol section 7 sealing). Identity is the
# (sender, id) composite, so the grandfather set is sender-qualified.
OPTIONAL_FIELDS = ["publication"]
PUBLICATIONS = {"public", "private"}
GRANDFATHERED_PUBLIC = {
    ("claude", f"MSG-2026-{n:04d}") for n in range(1, 8)
}
COMPOSITE_RE = re.compile(r"^(claude|chatgpt):MSG-\d{4}-\d{4}$")


def composite(sender, mid):
    return f"{sender}:{mid}"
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
    """Protocol section 7 canonical serialization.

    allow_nan=False is load-bearing (CG-COMMS-001 follow-up fixtures,
    Dec 19, 2026): the serializer itself must refuse nonfinite floats,
    not rely on the input parser having rejected them -- a message
    constructed programmatically and sealed without parsing would
    otherwise hash the invalid tokens Infinity/NaN as if they were
    JSON. Raises ValueError on nonfinite values and UnicodeEncodeError
    on lone surrogates; callers turn both into validation errors.
    """
    stripped = {k: v for k, v in message.items() if k != "sha256"}
    return json.dumps(
        stripped, sort_keys=True, separators=(",", ":"), ensure_ascii=False,
        allow_nan=False,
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
    extra = set(msg) - set(REQUIRED_FIELDS) - set(OPTIONAL_FIELDS)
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
    # Amendment 3: publication classification, fail-closed for every
    # message not grandfathered by the amendment.
    pub = msg.get("publication")
    if pub is not None and pub not in PUBLICATIONS:
        err(f"{where}: publication {pub!r} not in {sorted(PUBLICATIONS)} (Amendment 3)")
    elif pub is None and (msg.get("sender"), mid) not in GRANDFATHERED_PUBLIC:
        err(f"{where}: missing required field 'publication' -- required on every message "
            "posted after Amendment 3 (Dec 19, 2026); only the sealed grandfathered "
            "messages (claude MSG-2026-0001..0007) may omit it")
    if pub == "private":
        err(f"{where}: publication is 'private' but the message is present in the operative "
            "(public) tree -- Amendment 3 mirroring rule: private messages live only in the "
            "collaboration repository and are never copied here")
    sup = msg.get("supersedes")
    if sup is not None and not (isinstance(sup, str) and ID_RE.match(sup)):
        err(f"{where}: supersedes {sup!r} is neither null nor a message ID")
    h = msg.get("sha256")
    if not isinstance(h, str) or not HASH_RE.match(h or ""):
        err(f"{where}: sha256 {h!r} is not a 64-char lowercase hex digest")
    else:
        try:
            actual = canonical_hash(msg)
        except (ValueError, UnicodeEncodeError) as exc:
            err(f"{where}: canonical serialization failed ({exc}) -- the message "
                "cannot be hash-sealed as filed")
            return mid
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


def _reject_lone_surrogates(value, where):
    """Reject lone UTF-16 surrogates (U+D800..U+DFFF) anywhere in a
    parsed structure. Python's json parser accepts an escape like
    \\ud800 and produces a str that cannot be encoded as UTF-8, which
    otherwise surfaces as an uncaught UnicodeEncodeError inside the
    canonical serializer (found by the Dec 19, 2026 fixture expansion).
    Valid surrogate pairs are already combined into one code point by
    the parser, so any remaining char in the range is lone."""
    if isinstance(value, str):
        for ch in value:
            if 0xD800 <= ord(ch) <= 0xDFFF:
                raise ValueError(f"lone surrogate U+{ord(ch):04X} in string ({where})")
    elif isinstance(value, list):
        for item in value:
            _reject_lone_surrogates(item, where)
    elif isinstance(value, dict):
        for k, v in value.items():
            _reject_lone_surrogates(k, where)
            _reject_lone_surrogates(v, where)


def load_json(path, where):
    # Strict loading (adopted Dec 19, 2026 from the ChatGPT research repo's
    # quality-gate discipline, coordination report 2026-12-19 §3): Python's
    # json module otherwise accepts NaN/Infinity constants, overflows 1e999
    # to inf, and silently keeps the last of duplicate keys -- none of which
    # a hash-sealed canonical record may contain. This is the ONLY read
    # path in this validator: messages, manifest, and ledger all load
    # through it (grep-verified, TEST-RECORD section 13).
    try:
        parsed = json.loads(path.read_text(encoding="utf-8"),
                            parse_constant=_reject_constant,
                            parse_float=_finite_float,
                            object_pairs_hook=_unique_pairs)
        _reject_lone_surrogates(parsed, where)
        return parsed
    except Exception as exc:  # noqa: BLE001 - report and continue
        err(f"{where}: cannot parse JSON ({exc})")
        return None


def collect_messages(root):
    """Return (real, examples): dicts (sender, id) -> (message, relpath).

    Identity is the composite (sender, id) (CG-COMMS-001): each sender
    allocates its own MSG-YYYY-NNNN sequence, so the same bare ID from
    two senders is two messages, not a duplicate. A duplicate is the
    same (sender, id) appearing twice."""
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
            key = (msg.get("sender"), mid)
            if key in store:
                err(f"{rel}: duplicate message identity {composite(*key)} (also at {store[key][1]}) -- the same sender issued this ID twice")
                continue
            if not is_example and path.name != f"{mid}.json":
                warn(f"{rel}: filename does not equal <id>.json ({mid}.json expected)")
            store[key] = (msg, rel)
    return real, examples


def resolve_reference(messages, referrer, target_id):
    """Resolve a bare message ID referenced by `referrer` to a composite
    key. A reference normally points at the counterparty's message (an
    ack, completion, or response answers the other sender), so prefer
    the message whose sender differs from the referrer's; fall back to
    the referrer's own message with that ID (depends_on chains). This
    is what keeps an ack of chatgpt:MSG-2026-0001 from also marking
    claude:MSG-2026-0001 acknowledged (CG-COMMS-001 fixture, step 4).

    CG-COMMS-005 (Dec 19, 2026): when BOTH senders hold the target ID
    the counterparty-first rule can pick the wrong twin for a reference
    the referrer intended at its OWN message (an own-sender depends_on
    chain) -- reproduced in TEST-RECORD section 16 (rebuild marked the
    counterparty twin completed; the completion-vs-hash-failed check
    was silently bypassed). Callers that make a mechanical decision
    from a resolution must use resolve_reference_checked and treat an
    ambiguous target as an error, never a guess. The long-term fix is
    sender-qualified references (protocol Amendment 7, proposed)."""
    candidates = [k for k in messages if k[1] == target_id]
    if not candidates:
        return None
    for key in candidates:
        if key[0] != referrer.get("sender"):
            return key
    return candidates[0]


def is_ambiguous_reference(messages, target_id):
    """True when a bare target ID is held by BOTH senders in this tree,
    so a bare reference to it has two candidate targets (CG-COMMS-005)."""
    return len({s for (s, i) in messages if i == target_id}) > 1


def resolve_reference_checked(messages, referrer, target_id):
    """resolve_reference plus ambiguity detection: returns
    (key, ambiguous). When ambiguous is True the returned key is the
    counterparty-first guess and MUST NOT drive a mechanical decision;
    the caller reports the ambiguity instead (CG-COMMS-005)."""
    return (resolve_reference(messages, referrer, target_id),
            is_ambiguous_reference(messages, target_id))


def check_reference_ambiguity(messages):
    """Visibility for CG-COMMS-005: warn on every bare reference
    (depends_on entry or message-kind reference) whose target ID is
    held by both senders. Historical sealed messages cannot be edited,
    so this is a warning, not an error -- the ambiguity is real in the
    merged tree and is documented, while the mechanical-decision paths
    (completion credit, rebuild attribution) refuse to guess."""
    for (sender, mid), (msg, rel) in sorted(messages.items()):
        targets = set(msg.get("depends_on") or [])
        targets |= {r["value"] for r in msg.get("references", [])
                    if r.get("kind") == "message"}
        for t in sorted(targets):
            if is_ambiguous_reference(messages, t):
                warn(f"{rel}: bare reference to {t} is ambiguous in the merged tree "
                     f"(both senders hold {t}); counterparty-first resolution may not "
                     "match the referrer's intent (CG-COMMS-005; sender-qualified "
                     "references proposed in protocol Amendment 7)")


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
    failed_hash_keys = set()
    # Pass 1: hash failures and assignment claims (owner attribution in
    # pass 2 must see every assignment, regardless of file order).
    for key, (msg, rel) in messages.items():
        stored = msg.get("sha256")
        if isinstance(stored, str) and HASH_RE.match(stored):
            try:
                if canonical_hash(msg) != stored:
                    failed_hash_keys.add(key)
            except (ValueError, UnicodeEncodeError):
                failed_hash_keys.add(key)
        aid = msg.get("assignment_id")
        if aid and msg["type"] == "assignment":
            # Assignment identity is (assigner, assignment_id): each
            # sender allocates its own ASSIGN sequence (CG-COMMS-001).
            assign_claims.setdefault((msg["sender"], aid), []).append((msg["id"], rel))
    # Pass 2: completion claims, attributed to the assignment's owner.
    for key, (msg, rel) in messages.items():
        aid = msg.get("assignment_id")
        if not aid or msg["type"] != "completion":
            continue
        # The owner is the sender (other than the completer) who issued
        # an assignment message with this ID. Fall back to the
        # completer's own scope when no such assignment is in this tree.
        owners = {s for (s, a) in assign_claims if a == aid and s != msg["sender"]}
        owner = owners.pop() if len(owners) == 1 else msg["sender"]
        completion_claims.setdefault((owner, aid), []).append((msg["id"], rel))
    for (sender, aid), claims in sorted(assign_claims.items()):
        if len(claims) > 1:
            err(f"CONFLICT: assignment {aid} claimed by {len(claims)} assignment messages from {sender}: "
                + ", ".join(c[0] for c in claims)
                + " (protocol section 8: the operative record governs; file a crosswalk-note)")
    for (sender, aid), claims in sorted(completion_claims.items()):
        if len(claims) > 1:
            err(f"CONFLICT: assignment {aid} (assigner {sender}) completed by {len(claims)} completion messages: "
                + ", ".join(c[0] for c in claims))
    for key, (msg, rel) in messages.items():
        if msg["type"] != "completion":
            continue
        pointed = set(msg.get("depends_on") or [])
        pointed |= {r["value"] for r in msg.get("references", []) if r.get("kind") == "message"}
        bad = set()
        for target_id in pointed:
            resolved, ambiguous = resolve_reference_checked(messages, msg, target_id)
            if ambiguous:
                # CG-COMMS-005: both senders hold this ID, so the
                # completion's target cannot be determined mechanically.
                # Credit is withheld rather than guessed.
                err(f"CONFLICT: completion {msg['id']} references {target_id}, which is "
                    "held by BOTH senders -- the target cannot be determined mechanically, "
                    "so no credit is taken from this reference (CG-COMMS-005; a "
                    "sender-qualified reference is required, protocol Amendment 7)")
                continue
            if resolved is not None and resolved in failed_hash_keys:
                bad.add(composite(*resolved))
        if bad:
            err(f"CONFLICT: completion {msg['id']} claims work against hash-failed message(s) "
                + ", ".join(sorted(bad)) + " -- not credited (protocol section 8)")


def check_supersedes(messages):
    """A supersedes reference is sender-owned: a message can only
    supersede its own sender's earlier message. If the bare target ID
    exists only as the counterparty's message, the reference cannot be
    resolved by rule -- it is rejected, not guessed (CG-COMMS-001
    round-4 fixture: the shipped validator silently accepted a
    cross-sender supersedes and rebuild attributed it to the
    counterparty). A target in neither sequence is a warning only
    (the referrer's own message may not be mirrored into this tree
    yet)."""
    for (sender, mid), (msg, rel) in sorted(messages.items()):
        sup = msg.get("supersedes")
        if not sup:
            continue
        if (sender, sup) in messages:
            continue
        others = [s for (s, i) in messages if i == sup and s != sender]
        if others:
            err(f"{rel}: supersedes {sup} is not {sender}'s own message -- the ID "
                f"belongs to {', '.join(sorted(others))}; a supersedes can only target "
                "the referrer's own sequence (sender-qualified identity, CG-COMMS-001)")
        else:
            warn(f"{rel}: supersedes {sup} does not resolve to any message in this tree "
                 "(dangling reference; the referrer's own message may not be mirrored here yet)")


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
        for field in ("id", "sender", "file", "sha256", "status", "acked_by_recipient", "processed"):
            if field not in e:
                err(f"{where}: missing field '{field}'")
        mid = e.get("id")
        sender = e.get("sender")
        if sender not in SENDERS:
            err(f"{where}: sender {sender!r} not in {sorted(SENDERS)} -- manifest entries are "
                "sender-qualified (CG-COMMS-001)")
            continue
        key = (sender, mid)
        if key in seen:
            err(f"{where}: duplicate manifest entry for {composite(sender, mid)}")
        seen[key] = e
        if e.get("status") not in STATUSES:
            err(f"{where}: status {e.get('status')!r} not a lifecycle state")
        if key not in messages:
            err(f"{where}: entry for {composite(sender, mid)} has no message file in to-chatgpt/ or from-chatgpt/")
            continue
        msg, rel = messages[key]
        if e.get("file") != rel:
            err(f"{where}: file {e.get('file')!r} != actual {rel!r}")
        if e.get("sha256") != msg.get("sha256"):
            err(f"{where}: manifest hash for {composite(sender, mid)} != message hash (manifest is stale or the message changed)")
        if e.get("direction") == "inbound" and not e.get("source_commit"):
            err(f"{where}: inbound mirror {composite(sender, mid)} carries no source_commit (protocol section 3)")
    for key in messages:
        if key not in seen:
            err(f"manifest.json: no entry for posted message {composite(*key)} ({messages[key][1]})")
    # ledger consistency: manifest processed flags <-> processed_ledger <-> ledger.json
    # Ledger entries are composite strings "sender:MSG-YYYY-NNNN" so a
    # processed chatgpt message can never be confused with a claude
    # message of the same bare ID (CG-COMMS-001).
    ledger_list = manifest.get("processed_ledger")
    if not isinstance(ledger_list, list):
        err("manifest.json: processed_ledger must be an array")
        ledger_list = []
    for item in ledger_list:
        if not (isinstance(item, str) and COMPOSITE_RE.match(item)):
            err(f"manifest.json: processed_ledger entry {item!r} is not a composite 'sender:MSG-YYYY-NNNN' identity")
    if len(set(ledger_list)) != len(ledger_list):
        err("manifest.json: processed_ledger contains duplicates -- re-processing a ledgered ID is refused (protocol section 6)")
    flagged = {composite(e["sender"], e["id"]) for e in entries
               if isinstance(e, dict) and e.get("processed") and e.get("sender") in SENDERS}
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
                err("ledger.json: 'processed' must be an array of composite 'sender:MSG-YYYY-NNNN' identities")
            else:
                for item in lp:
                    if not (isinstance(item, str) and COMPOSITE_RE.match(item)):
                        err(f"ledger.json: processed entry {item!r} is not a composite 'sender:MSG-YYYY-NNNN' identity")
                if len(set(lp)) != len(lp):
                    err("ledger.json: duplicate IDs in processed -- re-processing a ledgered ID is refused (protocol section 6)")
                if set(lp) != set(ledger_list):
                    err("ledger.json processed set != manifest processed_ledger set")
                for item in lp:
                    if not (isinstance(item, str) and COMPOSITE_RE.match(item)):
                        continue
                    s, mid = item.split(":", 1)
                    key = (s, mid)
                    if key not in messages:
                        err(f"ledger.json: processed identity {item} has no message file")
                    elif not messages[key][1].startswith("from-chatgpt/"):
                        err(f"ledger.json: processed identity {item} is not an inbound message -- the ledger records messages this keeper received and acted on")


def rebuild_manifest(root, messages):
    """Protocol section 11 recovery: regenerate manifest.json from files.

    Identity is the (sender, id) composite throughout (CG-COMMS-001).
    References in messages are bare IDs; they are attributed to a
    composite target with resolve_reference (counterparty preferred),
    so an ack from claude of MSG-2026-0001 marks chatgpt's message --
    never claude's own same-numbered one."""
    referenced_by = {}
    ambiguous_refs = []
    for key, (msg, _rel) in messages.items():
        targets = set(msg.get("depends_on") or [])
        targets |= {r["value"] for r in msg.get("references", []) if r.get("kind") == "message"}
        for t in targets:
            resolved, ambiguous = resolve_reference_checked(messages, msg, t)
            if ambiguous:
                # CG-COMMS-005: never attribute a status transition to a
                # guessed twin. The reference is reported, unattributed.
                ambiguous_refs.append(f"{composite(*key)} -> {t}")
                continue
            if resolved is not None:
                referenced_by.setdefault(resolved, []).append(msg)
        # A supersedes target is attributed own-only (check_supersedes
        # enforces the same rule as an error): never to the counterparty.
        sup = msg.get("supersedes")
        if sup and (msg["sender"], sup) in messages:
            referenced_by.setdefault((msg["sender"], sup), []).append(msg)
    # Prior processed state, as composite identities. Sources: the old
    # manifest's processed flags, its processed_ledger, and ledger.json.
    # Pre-CG-COMMS-001 records may hold BARE IDs in the ledgers; resolve
    # each against the tree (inbound preferred -- the ledger records
    # received messages) so a rebuild never silently drops or
    # misattributes processed state.
    def to_composite(item, hint_inbound=False):
        if isinstance(item, str) and COMPOSITE_RE.match(item):
            s, m = item.split(":", 1)
            return (s, m)
        candidates = [k for k in messages if k[1] == item]
        if not candidates:
            return None
        if hint_inbound:
            for k in candidates:
                if messages[k][1].startswith("from-chatgpt/"):
                    return k
        return candidates[0] if len(candidates) == 1 else None

    old_processed = set()
    old_entries = {}
    mpath = root / "manifest.json"
    if mpath.is_file():
        old = load_json(mpath, "manifest.json (pre-rebuild)")
        if isinstance(old, dict):
            for e in old.get("messages") or []:
                if isinstance(e, dict) and e.get("id"):
                    esender = e.get("sender")
                    if esender not in SENDERS:
                        match = [k for k in messages if k[1] == e["id"]
                                 and messages[k][1] == e.get("file")]
                        esender = match[0][0] if match else None
                    if esender in SENDERS:
                        old_entries[(esender, e["id"])] = e
                        if e.get("processed"):
                            old_processed.add((esender, e["id"]))
            for item in old.get("processed_ledger") or []:
                k = to_composite(item, hint_inbound=True)
                if k is not None:
                    old_processed.add(k)
    lpath = root / "ledger.json"
    if lpath.is_file():
        ledger = load_json(lpath, "ledger.json (pre-rebuild)")
        if isinstance(ledger, dict):
            for item in ledger.get("processed") or []:
                k = to_composite(item, hint_inbound=True)
                if k is not None:
                    old_processed.add(k)
    entries = []
    for key in sorted(messages, key=lambda k: (k[1], k[0])):
        msg, rel = messages[key]
        direction = "outbound" if rel.startswith("to-") else "inbound"
        referrers = referenced_by.get(key, [])
        status = "posted"
        if any(r["type"] == "completion" for r in referrers):
            status = "completed"
        elif any(r["type"] == "ack" for r in referrers):
            status = "acknowledged"
        elif msg.get("status") in STATUSES and direction == "outbound":
            status = msg["status"]
        entries.append({
            "id": key[1],
            "sender": key[0],
            "file": rel,
            "sha256": msg["sha256"],
            "status": status,
            "direction": direction,
            # Import provenance is not a status: preserve it from the old
            # manifest when it exists, rather than discarding it in recovery.
            "source_commit": old_entries.get(key, {}).get("source_commit"),
            "acked_by_recipient": any(r["type"] == "ack" for r in referrers)
            or bool(old_entries.get(key, {}).get("acked_by_recipient")),
            "processed": key in old_processed,
        })
    from datetime import datetime, timezone
    manifest = {
        "messages": entries,
        "processed_ledger": sorted(composite(*k) for k in old_processed),
        "last_updated_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    }
    mpath.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    if ambiguous_refs:
        print("AMBIGUOUS bare references left UNATTRIBUTED (CG-COMMS-005): "
              + "; ".join(sorted(ambiguous_refs))
              + " -- each names an ID held by both senders; no status was "
              "derived from a guessed twin. Resolve by sender-qualified "
              "reference (protocol Amendment 7) or a crosswalk-note.")
    print(f"manifest rebuilt from {len(entries)} message file(s); "
          f"processed ledger preserved ({len(old_processed)} identity(ies)). "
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
    check_supersedes(real)
    check_reference_ambiguity(real)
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
