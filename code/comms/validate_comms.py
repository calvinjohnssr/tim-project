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
    every ambiguous bare reference is surfaced as a warning;
  * sender-qualified references (protocol Amendment 7, RATIFIED by
    Calvin Dec 19, 2026): in every message posted after the enumerated
    pre-ratification set (claude MSG-2026-0001..0011 and chatgpt
    MSG-2026-0001 -- a set, not a timestamp), references of kind
    "message", depends_on entries, and supersedes values must be
    sender-qualified composites ("sender:MSG-YYYY-NNNN") and
    assignment_id must be qualified by its assigning agent
    ("assigner:ASSIGN-YYYY-NNNN"); a bare form in a new message is a
    validation ERROR (fail-closed). Qualified references resolve
    exactly, with no inference. Pre-ratification messages keep their
    filed form and treatment (ambiguity warnings where applicable);
  * reference targets: a qualified reference to a message not present
    in the tree is reported as dangling (no status or credit is ever
    derived from it); a PUBLIC message that references a PRIVATE
    message present in the tree is an error -- the reference itself
    would disclose the private message's existence and identity on a
    public surface (Amendment 3 / Policy B interplay); depends_on
    cycles are errors (a cyclic dependency can never be acted on);
  * Amendment 9 headers, signing and effort (protocol Amendment 9,
    Dec 23, 2026 -- ADOPTED LOCALLY, RATIFICATION PENDING): every
    message outside the enumerated pre-Amendment-9 set (claude
    MSG-2026-0001..0031, chatgpt MSG-2026-0001..0005) must carry
    intent (closed list), in_reply_to (sender-qualified or null),
    correlation_id, protocol_version, signature_state and an effort
    line. A 'verified' signature_state must carry an armored SSH
    signature (namespace 'tim-comms', over the canonical serialization
    with sha256 and signature removed) that verifies against the
    filer's ACTIVE key pinned in comms/sender-registry.json, with a
    matching signer_fingerprint; a failed claim is an error and the
    filing is treated as 'bad' (quarantine). 'unsigned' must carry no
    signature material; 'bad' must carry a signature that indeed
    fails. ssh-keygen absence degrades signature verification to a
    warning (registry and fingerprint checks still run);
  * acknowledgment-state cross-check (CG-COMMS-006 boundary F4 remedy,
    Dec 19, 2026): recorded manifest state must not contradict valid
    message evidence. An ack is the recipient's terminal receipt
    notice (protocol section 6): it evidences RECEIVED / HASH-VERIFIED
    / ACKNOWLEDGED for its target -- never PROCESSED, which is
    evidenced only by the recipient-owned processed ledger. A valid
    (seal-verifying, non-private) ack or completion whose target
    resolves exactly or unambiguously, found in the tree while the
    manifest still records that target "posted" (or, for an ack,
    acked_by_recipient not true), is an ERROR naming both. A
    hash-invalid ack, a private ack, and an ambiguous bare reference
    (CG-COMMS-005) are never evidence: they trigger no finding and
    no recovery. Rebuild applies the same evidence rules when it
    derives status, and never derives processed from an ack.

  * bidirectional consistency mode (--consistency; Amendment 8 DRAFT,
    Dec 20, 2026 -- filed for Calvin's ratification, exercised here):
    an audit of the manifest against the message files and the files
    against the manifest, as two independent directions that must
    agree. It exists because of the claude:MSG-2026-0021 incident
    (Dec 20, 2026): the collaboration manifest carried the entry
    (index commit fac148201e) while the message file itself was never
    committed -- a manifest entry is not a delivered message. The mode
    detects, each as a named error with the message identity and the
    evidence: a manifest entry without a message file; a message file
    without a manifest entry; an incorrect manifest path; a sender /
    recipient identity that contradicts the message envelope (the
    envelope, and the directory the file lives in, outrank the index);
    a duplicate sender-qualified identity; a manifest seal that
    differs from the message's stored seal; a stored seal that does
    not recompute from the canonical serialization; and an inbound
    mirror whose source_commit reference is absent or malformed
    (protocol section 3 requires the reference; resolving the commit
    against its home repository happens at import time, not in this
    offline audit). The mode runs standalone and changes nothing.

Usage:
    python3 validate_comms.py [--root PATH] [--rebuild-manifest] [--quiet]
    python3 validate_comms.py --consistency [--root PATH] [--quiet]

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
import os
import re
import subprocess
import sys
import tempfile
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
# Amendment 9 (Dec 23, 2026 -- ADOPTED LOCALLY, RATIFICATION PENDING):
# every message posted after the enumerated pre-Amendment-9 set carries
# intent, in_reply_to, correlation_id, protocol_version, signature_state
# and effort (plus signature + signer_fingerprint when signed). The
# boundary is an identity set, never a timestamp (Amendment 5/7
# discipline). The new fields are permitted on any message; the presence
# requirements bind only outside the boundary set. The two EXAMPLE
# files (MSG-2026-9001/9002) are illustrations, not record, and were
# updated to the Amendment 9 field set and re-sealed in the adoption
# pass (the Amendment 4 precedent), so the enforcement exercises them.
AMENDMENT9_FIELDS = ["intent", "in_reply_to", "correlation_id",
                     "protocol_version", "signature_state", "signature",
                     "signer_fingerprint", "effort"]
OPTIONAL_FIELDS = OPTIONAL_FIELDS + AMENDMENT9_FIELDS
INTENTS = {"QUESTION", "FILING", "VERDICT", "HANDOFF", "STATUS",
           "ESCALATE", "ACK/RECEIPT"}
SIGNATURE_STATES = {"verified", "bad", "unsigned"}
SIGNING_NAMESPACE = "tim-comms"
PROTOCOL_VERSION_RE = re.compile(r"^\d+\.\d+$")
FINGERPRINT_RE = re.compile(r"^SHA256:[A-Za-z0-9+/=]+$")
PRE_AMENDMENT9_MESSAGES = {
    ("claude", f"MSG-2026-{n:04d}") for n in range(1, 32)
} | {("chatgpt", f"MSG-2026-{n:04d}") for n in range(1, 6)}
# Sender registry (comms/sender-registry.json), loaded by
# collect_messages: sender -> registry entry dict. Public keys are
# public data; the registry pins WHO may sign as whom (Amendment 9.1).
SENDER_REGISTRY = {}
GRANDFATHERED_PUBLIC = {
    ("claude", f"MSG-2026-{n:04d}") for n in range(1, 8)
}
COMPOSITE_RE = re.compile(r"^(claude|chatgpt):MSG-\d{4}-\d{4}$")
QUALIFIED_ASSIGN_RE = re.compile(r"^(claude|chatgpt):ASSIGN-\d{4}-\d{4}$")
# Amendment 7 ratification boundary (Dec 19, 2026): the enumerated set of
# messages sealed BEFORE ratification. Membership is by (sender, id)
# identity, never by a message's self-reported timestamp (Amendment 5's
# anti-backdating discipline). Every message NOT in this set is a new
# message under the ratified rule and must use sender-qualified
# references; messages in the set keep their filed form and treatment.
PRE_RATIFICATION_MESSAGES = {
    ("claude", f"MSG-2026-{n:04d}") for n in range(1, 12)
} | {("chatgpt", "MSG-2026-0001")}


def composite(sender, mid):
    return f"{sender}:{mid}"


def parse_message_reference(value):
    """Parse a message reference value. Returns (sender, id) for a
    sender-qualified composite, (None, id) for a bare ID, or None if the
    value is neither (malformed / unknown sender qualifier)."""
    if isinstance(value, str) and COMPOSITE_RE.match(value):
        sender, mid = value.split(":", 1)
        return (sender, mid)
    if isinstance(value, str) and ID_RE.match(value):
        return (None, value)
    return None


def parse_assignment_reference(value):
    """Parse an assignment_id value. Returns (assigner, ASSIGN-id) for
    a qualified form, (None, ASSIGN-id) for a bare form, or None."""
    if isinstance(value, str) and QUALIFIED_ASSIGN_RE.match(value):
        assigner, aid = value.split(":", 1)
        return (assigner, aid)
    if isinstance(value, str) and ASSIGN_RE.match(value):
        return (None, value)
    return None


def is_pre_ratification(msg):
    return (msg.get("sender"), msg.get("id")) in PRE_RATIFICATION_MESSAGES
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


def is_pre_amendment9(msg):
    return (msg.get("sender"), msg.get("id")) in PRE_AMENDMENT9_MESSAGES


def load_sender_registry(root):
    """Load comms/sender-registry.json into the module-global
    SENDER_REGISTRY (sender -> entry). A missing or malformed registry
    leaves the registry empty; signature claims then fail closed in
    check_amendment9 (a 'verified' claim with no registered key is an
    error, never a pass)."""
    global SENDER_REGISTRY
    SENDER_REGISTRY = {}
    path = root / "sender-registry.json"
    if not path.is_file():
        return
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001 - malformed registry: claims fail closed
        return
    for entry in data.get("senders") or []:
        if isinstance(entry, dict) and entry.get("sender") in SENDERS:
            SENDER_REGISTRY[entry["sender"]] = entry


def signing_input_bytes(message):
    """Amendment 9 signing input: the section 7 canonical serialization
    with BOTH the sha256 and signature fields removed (the seal covers
    the signature; the signature covers everything else, including
    signature_state and signer_fingerprint)."""
    stripped = {k: v for k, v in message.items()
                if k not in ("sha256", "signature")}
    return json.dumps(
        stripped, sort_keys=True, separators=(",", ":"), ensure_ascii=False,
        allow_nan=False,
    ).encode("utf-8")


def ssh_verify_signature(sender, msg, registry_entry):
    """Verify a message's armored SSH signature against the sender's
    registered public key (ssh-keygen -Y, namespace 'tim-comms').
    Returns True (verifies), False (does not verify), or None (the
    check could not run here -- ssh-keygen unavailable)."""
    sig = msg.get("signature")
    pub = (registry_entry or {}).get("public_key")
    if not isinstance(sig, str) or not sig.strip() or not pub:
        return False
    try:
        data = signing_input_bytes(msg)
    except (ValueError, UnicodeEncodeError):
        return False
    with tempfile.TemporaryDirectory() as td:
        sig_path = os.path.join(td, "message.sig")
        as_path = os.path.join(td, "allowed_signers")
        with open(sig_path, "w", encoding="utf-8") as f:
            f.write(sig if sig.endswith("\n") else sig + "\n")
        with open(as_path, "w", encoding="utf-8") as f:
            f.write(f"{sender} {pub}\n")
        try:
            proc = subprocess.run(
                ["ssh-keygen", "-Y", "verify", "-f", as_path, "-I", sender,
                 "-n", SIGNING_NAMESPACE, "-s", sig_path],
                input=data, capture_output=True)
        except FileNotFoundError:
            return None
    return proc.returncode == 0


def check_amendment9(msg, where):
    """Amendment 9 (Dec 23, 2026) header, signing and effort checks.

    Presence requirements bind only outside the enumerated
    pre-Amendment-9 set; form and consistency checks bind whenever the
    fields are present. Signature semantics: 'verified' claims a
    signature that MUST verify against the filer's active registered
    key -- a claim that does not verify is an error and recipients
    treat the filing as 'bad' (quarantine, protocol section 9.1/9.2);
    'unsigned' must carry no signature material; 'bad' must carry a
    signature that indeed fails."""
    new_era = not is_pre_amendment9(msg)
    if new_era:
        for field in ("intent", "in_reply_to", "correlation_id",
                      "protocol_version", "signature_state", "effort"):
            if field not in msg:
                err(f"{where}: missing required field '{field}' -- required on every "
                    "message posted after Amendment 9 (Dec 23, 2026); only the enumerated "
                    "pre-Amendment-9 messages (claude MSG-2026-0001..0031, chatgpt "
                    "MSG-2026-0001..0005) may omit the Amendment 9 headers")
    intent = msg.get("intent")
    if intent is not None and intent not in INTENTS:
        err(f"{where}: intent {intent!r} not in the closed Amendment 9 list {sorted(INTENTS)}")
    irt = msg.get("in_reply_to")
    if "in_reply_to" in msg and irt is not None:
        parsed = parse_message_reference(irt)
        if parsed is None or parsed[0] is None:
            err(f"{where}: in_reply_to {irt!r} must be null (thread opener) or a "
                "sender-qualified composite 'sender:MSG-YYYY-NNNN' (Amendment 9)")
    cid = msg.get("correlation_id")
    if "correlation_id" in msg and (not isinstance(cid, str) or not cid):
        err(f"{where}: correlation_id must be a non-empty string (the thread key, Amendment 9)")
    pv = msg.get("protocol_version")
    if pv is not None and not (isinstance(pv, str) and PROTOCOL_VERSION_RE.match(pv)):
        err(f"{where}: protocol_version {pv!r} is not a '<major>.<minor>' version string (Amendment 9)")
    effort = msg.get("effort")
    if "effort" in msg and (not isinstance(effort, str) or not effort
                            or "agent=" not in effort):
        err(f"{where}: effort must be a non-empty effort line carrying at least "
            "'agent=<a>' (Amendment 9.8: agent; model; time/tokens estimates labelled; "
            "retries; watcher_wakes)")
    state = msg.get("signature_state")
    if state is not None and state not in SIGNATURE_STATES:
        err(f"{where}: signature_state {state!r} not in {sorted(SIGNATURE_STATES)} (Amendment 9.1)")
        return
    if state is None:
        return
    sig = msg.get("signature")
    fp = msg.get("signer_fingerprint")
    if state == "unsigned":
        if sig is not None or fp is not None:
            err(f"{where}: signature_state is 'unsigned' but signature material is present "
                "-- an unsigned filing carries no signature and no signer fingerprint "
                "(Amendment 9.1)")
        return
    # verified / bad: signature material is required.
    if not isinstance(sig, str) or not sig.strip():
        err(f"{where}: signature_state is {state!r} but no armored 'signature' is present "
            "(Amendment 9.1)")
        return
    if not isinstance(fp, str) or not FINGERPRINT_RE.match(fp or ""):
        err(f"{where}: signature_state is {state!r} but signer_fingerprint {fp!r} is "
            "missing or not a SHA256 key fingerprint (Amendment 9.1)")
        return
    entry = SENDER_REGISTRY.get(msg.get("sender"))
    if entry is None or entry.get("status") != "active" or not entry.get("public_key"):
        err(f"{where}: signature_state is {state!r} but sender {msg.get('sender')!r} has "
            "no ACTIVE registered key in comms/sender-registry.json -- an unregistered "
            "signer cannot carry a signed state (Amendment 9.1; the filing is treated "
            "as unverified-sender and quarantined)")
        return
    if fp != entry.get("fingerprint"):
        err(f"{where}: signer_fingerprint {fp} does not match the registered fingerprint "
            f"{entry.get('fingerprint')} for sender {msg.get('sender')!r} "
            "(Amendment 9.1 registry pinning)")
        return
    result = ssh_verify_signature(msg.get("sender"), msg, entry)
    if result is None:
        warn(f"{where}: signature_state is {state!r}; ssh-keygen is unavailable in this "
             "environment, so the signature itself was NOT verified here (the registry "
             "and fingerprint checks above did run)")
    elif state == "verified" and result is not True:
        err(f"{where}: signature_state claims 'verified' but the SSH signature does NOT "
            "verify against the registered key -- the filing is treated as 'bad': "
            "quarantine, do not act on it (Amendment 9.1/9.2)")
    elif state == "bad" and result is True:
        err(f"{where}: signature_state claims 'bad' but the SSH signature VERIFIES "
            "against the registered key -- the state is misdeclared (Amendment 9.1)")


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
            elif ref["kind"] == "message":
                parsed = parse_message_reference(ref["value"])
                if parsed is None:
                    err(f"{where}: references[{i}] is a message reference but its value "
                        f"{ref['value']!r} is neither a bare MSG-YYYY-NNNN nor a sender-qualified "
                        "'sender:MSG-YYYY-NNNN' with sender in {sorted(SENDERS)} "
                        "(unknown or malformed sender qualifier)")
                elif parsed[0] is None and not is_pre_ratification(msg):
                    err(f"{where}: references[{i}] uses the BARE message ID {ref['value']!r} in a "
                        "message posted after Amendment 7's ratification -- new messages must use "
                        "sender-qualified references ('sender:MSG-YYYY-NNNN'); bare references are "
                        "valid only in the enumerated pre-ratification messages")
    deps = msg.get("depends_on")
    if not isinstance(deps, list) or any(parse_message_reference(d) is None for d in deps or []):
        err(f"{where}: depends_on must be an array of message IDs (bare MSG-YYYY-NNNN, or "
            "sender-qualified 'sender:MSG-YYYY-NNNN' in post-Amendment-7 messages)")
    elif len(set(deps)) != len(deps):
        err(f"{where}: depends_on contains duplicates")
    elif not is_pre_ratification(msg):
        for d in deps:
            if parse_message_reference(d)[0] is None:
                err(f"{where}: depends_on entry {d!r} is a BARE message ID in a message posted "
                    "after Amendment 7's ratification -- sender-qualified form required")
    aid = msg.get("assignment_id")
    if aid is not None and parse_assignment_reference(aid) is None:
        err(f"{where}: assignment_id {aid!r} does not match ASSIGN-YYYY-NNNN or the "
            "assigner-qualified 'assigner:ASSIGN-YYYY-NNNN'")
    if aid is not None and parse_assignment_reference(aid) is not None:
        assigner, _bare_aid = parse_assignment_reference(aid)
        if assigner is None and not is_pre_ratification(msg):
            err(f"{where}: assignment_id {aid!r} is BARE in a message posted after Amendment 7's "
                "ratification -- it must be qualified by its assigning agent "
                "('assigner:ASSIGN-YYYY-NNNN')")
        if assigner is not None and msg.get("type") == "assignment" and assigner != msg.get("sender"):
            err(f"{where}: assignment_id {aid!r} is qualified by {assigner!r} but the assigning "
                f"message's sender is {msg.get('sender')!r} -- an assignment is qualified by its "
                "own assigning agent")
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
    # Amendment 9 (Dec 23, 2026): headers, signing tri-state, effort line.
    check_amendment9(msg, where)
    sup = msg.get("supersedes")
    if sup is not None and parse_message_reference(sup) is None:
        err(f"{where}: supersedes {sup!r} is neither null nor a message ID (bare or sender-qualified)")
    elif sup is not None and parse_message_reference(sup)[0] is None and not is_pre_ratification(msg):
        err(f"{where}: supersedes {sup!r} is a BARE message ID in a message posted after "
            "Amendment 7's ratification -- the sender-qualified composite of the referrer's "
            "own earlier message is required")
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
    load_sender_registry(root)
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


def resolve_reference(messages, referrer, raw):
    """Resolve a message reference value (bare or sender-qualified) to
    a composite key. A sender-qualified reference (Amendment 7) resolves
    EXACTLY: the named (sender, id), or None if it is not in this tree
    -- no inference, ever. A bare ID (pre-ratification messages only)
    normally points at the counterparty's message (an ack, completion,
    or response answers the other sender), so prefer the message whose
    sender differs from the referrer's; fall back to the referrer's own
    message with that ID (depends_on chains). This is what keeps an ack
    of chatgpt:MSG-2026-0001 from also marking claude:MSG-2026-0001
    acknowledged (CG-COMMS-001 fixture, step 4).

    CG-COMMS-005 (Dec 19, 2026): when BOTH senders hold a bare target ID
    the counterparty-first rule can pick the wrong twin for a reference
    the referrer intended at its OWN message (an own-sender depends_on
    chain) -- reproduced in TEST-RECORD section 16 (rebuild marked the
    counterparty twin completed; the completion-vs-hash-failed check
    was silently bypassed). Callers that make a mechanical decision
    from a bare resolution must use resolve_reference_checked and treat
    an ambiguous target as an error, never a guess. Amendment 7
    (ratified Dec 19, 2026) removes the ambiguity for new messages by
    requiring the qualified form."""
    parsed = parse_message_reference(raw)
    if parsed is None:
        return None
    sender, target_id = parsed
    if sender is not None:
        key = (sender, target_id)
        return key if key in messages else None
    candidates = [k for k in messages if k[1] == target_id]
    if not candidates:
        return None
    for key in candidates:
        if key[0] != referrer.get("sender"):
            return key
    return candidates[0]


def is_ambiguous_reference(messages, raw):
    """True when a BARE target ID is held by BOTH senders in this tree,
    so a bare reference to it has two candidate targets (CG-COMMS-005).
    A sender-qualified reference is never ambiguous."""
    parsed = parse_message_reference(raw)
    if parsed is None or parsed[0] is not None:
        return False
    return len({s for (s, i) in messages if i == parsed[1]}) > 1


def resolve_reference_checked(messages, referrer, raw):
    """resolve_reference plus ambiguity detection: returns
    (key, ambiguous). When ambiguous is True the returned key is the
    counterparty-first guess and MUST NOT drive a mechanical decision;
    the caller reports the ambiguity instead (CG-COMMS-005)."""
    return (resolve_reference(messages, referrer, raw),
            is_ambiguous_reference(messages, raw))


def check_reference_ambiguity(messages):
    """Visibility for CG-COMMS-005: warn on every bare reference
    (depends_on entry or message-kind reference) in a PRE-RATIFICATION
    message whose target ID is held by both senders. Historical sealed
    messages cannot be edited, so this is a warning, not an error --
    the ambiguity is real in the merged tree and is documented, while
    the mechanical-decision paths (completion credit, rebuild
    attribution) refuse to guess. Post-ratification messages may not
    carry bare references at all (check_message errors on them), and
    qualified references are never ambiguous."""
    for (sender, mid), (msg, rel) in sorted(messages.items()):
        if not is_pre_ratification(msg):
            continue
        targets = set(msg.get("depends_on") or [])
        targets |= {r["value"] for r in msg.get("references", [])
                    if r.get("kind") == "message"}
        for t in sorted(targets):
            if is_ambiguous_reference(messages, t):
                warn(f"{rel}: bare reference to {t} is ambiguous in the merged tree "
                     f"(both senders hold {t}); counterparty-first resolution may not "
                     "match the referrer's intent (CG-COMMS-005; sender-qualified "
                     "references are required in new messages by protocol Amendment 7, "
                     "ratified Dec 19, 2026)")


def check_reference_targets(messages):
    """Reference-target checks (Amendment 7 acceptance suite, Dec 19,
    2026): (a) a reference whose target is not present in this tree is
    DANGLING -- reported as a warning; no status, credit, or
    attribution is ever derived from it. (b) Classification interplay:
    a PUBLIC message that references a PRIVATE message present in the
    tree is an ERROR -- publishing the public message would disclose
    the private message's existence and identity through reference
    metadata (Amendment 3 / Policy B). A validator running over a tree
    that legitimately holds private messages (the collaboration repo)
    applies the same rule; in the operative tree the private target
    additionally trips the Amendment 3 placement error."""
    for (sender, mid), (msg, rel) in sorted(messages.items()):
        targets = set(msg.get("depends_on") or [])
        targets |= {r["value"] for r in msg.get("references", [])
                    if r.get("kind") == "message"}
        for t in sorted(targets):
            parsed = parse_message_reference(t)
            if parsed is None:
                continue  # malformed -- already an error in check_message
            resolved = resolve_reference(messages, msg, t)
            if resolved is None:
                warn(f"{rel}: reference {t} does not resolve to any message in this "
                     "tree (dangling reference; no status or credit is derived from it)")
                continue
            target_msg = messages[resolved][0]
            if (msg.get("publication") == "public"
                    and target_msg.get("publication") == "private"):
                err(f"{rel}: PUBLIC message {composite(sender, mid)} references PRIVATE "
                    f"message {composite(*resolved)} -- publishing it would disclose the "
                    "private message's existence and identity through reference metadata "
                    "(Amendment 3 / Policy B: private correspondence is never exposed on a "
                    "public surface, including by reference)")


def check_dependency_cycles(messages):
    """depends_on cycles are errors: a message in a dependency cycle
    can never become actionable, and a cycle among qualified references
    is exactly determinable (Amendment 7 acceptance case 11). Bare
    references contribute an edge only when they resolve unambiguously;
    ambiguous bare references are already reported and never guessed."""
    graph = {}
    for key, (msg, _rel) in messages.items():
        edges = set()
        for raw in msg.get("depends_on") or []:
            resolved, ambiguous = resolve_reference_checked(messages, msg, raw)
            if resolved is not None and not ambiguous:
                edges.add(resolved)
        graph[key] = edges
    WHITE, GREY, BLACK = 0, 1, 2
    colour = {k: WHITE for k in graph}
    stack = []

    def visit(node):
        colour[node] = GREY
        stack.append(node)
        for nxt in sorted(graph.get(node, ())):
            if colour.get(nxt, BLACK) == GREY:
                cycle = stack[stack.index(nxt):] + [nxt]
                err("dependency cycle detected: "
                    + " -> ".join(composite(*k) for k in cycle)
                    + " -- a cyclic depends_on chain can never be acted on")
            elif colour.get(nxt, BLACK) == WHITE:
                visit(nxt)
        stack.pop()
        colour[node] = BLACK

    for node in sorted(graph):
        if colour[node] == WHITE:
            visit(node)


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
            # Post-Amendment-7 the assignment_id itself carries the
            # assigner qualifier; normalize to the bare ASSIGN id so
            # bare (historical) and qualified claims key identically.
            parsed_aid = parse_assignment_reference(aid)
            bare_aid = parsed_aid[1] if parsed_aid else aid
            assign_claims.setdefault((msg["sender"], bare_aid), []).append((msg["id"], rel))
    # Pass 2: completion claims, attributed to the assignment's owner.
    for key, (msg, rel) in messages.items():
        aid = msg.get("assignment_id")
        if not aid or msg["type"] != "completion":
            continue
        parsed_aid = parse_assignment_reference(aid)
        if parsed_aid is not None and parsed_aid[0] is not None:
            # Qualified by the assigning agent (Amendment 7): the owner
            # is named in the reference itself -- no inference.
            owner, bare_aid = parsed_aid
        else:
            bare_aid = parsed_aid[1] if parsed_aid else aid
            # The owner is the sender (other than the completer) who
            # issued an assignment message with this ID. Fall back to
            # the completer's own scope when no such assignment is in
            # this tree.
            owners = {s for (s, a) in assign_claims if a == bare_aid and s != msg["sender"]}
            owner = owners.pop() if len(owners) == 1 else msg["sender"]
        completion_claims.setdefault((owner, bare_aid), []).append((msg["id"], rel))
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
        parsed = parse_message_reference(sup)
        if parsed is not None and parsed[0] is not None:
            # Sender-qualified supersedes (Amendment 7): the target's
            # owner is named explicitly. A qualified target owned by
            # the counterparty is an UNAUTHORIZED supersession --
            # rejected outright, never resolved by inference
            # (acceptance case 12).
            tsender, tid = parsed
            if tsender != sender:
                err(f"{rel}: supersedes {sup} targets {tsender}'s message -- a supersedes "
                    "can only target the referrer's OWN sequence; an explicit supersession "
                    "of a counterparty-owned message is unauthorized (Amendment 7)")
            elif (sender, tid) not in messages:
                warn(f"{rel}: supersedes {sup} does not resolve to any message in this tree "
                     "(dangling reference; the referrer's own message may not be mirrored here yet)")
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


def check_ack_state(root, messages):
    """Acknowledgment-state cross-check (CG-COMMS-006 boundary F4
    remedy, implemented Dec 19, 2026 in coordination round 7, to the
    state discipline of ChatGPT's Round 7 section 5).

    The gap (TEST-RECORD section 19): an ack could exist in the tree
    while the manifest and ledger held an earlier, internally
    consistent unacknowledged state for its target -- validation
    passed, because no check compared message evidence against
    recorded state, and rebuild attributes status only under its own
    rules.

    Protocol ack semantics (section 6): an ack is the recipient's
    terminal receipt notice for one message. It evidences exactly
    three states for its target -- RECEIVED, HASH-VERIFIED,
    ACKNOWLEDGED. It does NOT evidence substantive processing:
    "processed" is a separate state, evidenced only by the
    recipient-owned processed ledger (protocol section 6: a ledgered
    composite ID is never processed twice), and neither this check
    nor rebuild may promote processed from an ack. The lifecycle
    states stay distinct -- received / hash-verified / acknowledged /
    in-progress / completed / completion-filed / processed are
    separate facts. Recorded state may be REJECTED for contradicting
    evidence; it is never PROMOTED beyond what the evidence supports
    (this check mutates nothing).

    Evidence rules -- an ack or completion counts as evidence only if:
      * its own seal recomputes (a hash-invalid ack triggers NO
        recovery and NO contradiction finding);
      * it is not classified private (a private ack present in this
        tree already fails the Amendment 3 placement check; private
        correspondence never moves public recorded state);
      * its target reference resolves EXACTLY (sender-qualified) or
        UNAMBIGUOUSLY (a bare ID held by only one sender). A bare
        reference to a twin-held ID is ambiguous (CG-COMMS-005) and
        triggers NO recovery and NO contradiction finding -- the
        session-start manual reconciliation remains the route for
        the sealed historical cases, by design;
      * the target is present in this tree and is not itself private.

    Finding: for each evidence target, the manifest entry must not
    record a state BELOW what the evidence establishes -- a valid
    ack or completion in the tree with the target still recorded
    "posted" is a contradiction (error naming both), and ack
    evidence with acked_by_recipient recorded not-true is likewise
    a contradiction."""
    mpath = root / "manifest.json"
    if not mpath.is_file():
        return  # check_manifest already reported the missing manifest
    manifest = load_json(mpath, "manifest.json (ack-state cross-check)")
    if not isinstance(manifest, dict) or not isinstance(manifest.get("messages"), list):
        return  # a malformed manifest is check_manifest's finding
    entries = {}
    for e in manifest["messages"]:
        if isinstance(e, dict) and e.get("sender") in SENDERS and isinstance(e.get("id"), str):
            entries[(e["sender"], e["id"])] = e
    # Valid evidence requires a verifying seal -- recompute exactly as
    # check_conflicts pass 1 does.
    failed_hash_keys = set()
    for key, (msg, _rel) in messages.items():
        stored = msg.get("sha256")
        if isinstance(stored, str) and HASH_RE.match(stored):
            try:
                if canonical_hash(msg) != stored:
                    failed_hash_keys.add(key)
            except (ValueError, UnicodeEncodeError):
                failed_hash_keys.add(key)
    for key, (msg, rel) in sorted(messages.items()):
        if msg.get("type") not in ("ack", "completion"):
            continue
        if key in failed_hash_keys:
            continue  # a hash-invalid ack triggers no recovery
        if msg.get("publication") == "private":
            continue  # private correspondence never moves public state
        targets = set(msg.get("depends_on") or [])
        targets |= {r["value"] for r in msg.get("references", [])
                    if r.get("kind") == "message"}
        for t in sorted(targets):
            resolved, ambiguous = resolve_reference_checked(messages, msg, t)
            if resolved is None or ambiguous:
                continue  # dangling (warned elsewhere) or ambiguous
                # (CG-COMMS-005: never guessed, never recovered from)
            if messages[resolved][0].get("publication") == "private":
                continue
            entry = entries.get(resolved)
            if entry is None:
                continue  # check_manifest reports the missing entry
            if entry.get("status") == "posted":
                err(f"{rel}: {msg['type']} {composite(*key)} is in the tree referencing "
                    f"{composite(*resolved)}, but manifest.json records that target as "
                    "'posted' -- recorded state contradicts valid message evidence "
                    "(CG-COMMS-006 F4 ack-existence cross-check; advance the state by "
                    "reconciliation or --rebuild-manifest, which derives "
                    "acknowledged/completed from exactly this evidence -- and never "
                    "derives processed from an ack)")
            if msg.get("type") == "ack" and entry.get("acked_by_recipient") is not True:
                err(f"{rel}: ack {composite(*key)} acknowledges {composite(*resolved)}, "
                    "but manifest.json records acked_by_recipient as not true for that "
                    "target (CG-COMMS-006 F4 ack-existence cross-check)")


def rebuild_manifest(root, messages):
    """Protocol section 11 recovery: regenerate manifest.json from files.

    Identity is the (sender, id) composite throughout (CG-COMMS-001).
    References in messages are bare IDs; they are attributed to a
    composite target with resolve_reference (counterparty preferred),
    so an ack from claude of MSG-2026-0001 marks chatgpt's message --
    never claude's own same-numbered one.

    Evidence discipline (CG-COMMS-006 F4 remedy, Dec 19, 2026): status
    is derived only from VALID referrers -- a referrer whose seal
    fails, or that is classified private, derives nothing (a
    hash-invalid ack must not trigger recovery; private correspondence
    never moves public state), and ambiguous bare references are left
    unattributed (CG-COMMS-005). "processed" is NEVER derived from an
    ack or completion: it is preserved from the prior manifest /
    ledger only, because an ack evidences receipt, not processing."""
    # Valid-evidence set for status derivation: exclude referrers
    # whose seal fails and referrers classified private.
    invalid_referrers = set()
    for key, (msg, _rel) in messages.items():
        stored = msg.get("sha256")
        bad = False
        if isinstance(stored, str) and HASH_RE.match(stored):
            try:
                bad = canonical_hash(msg) != stored
            except (ValueError, UnicodeEncodeError):
                bad = True
        if bad or msg.get("publication") == "private":
            invalid_referrers.add(key)
    referenced_by = {}
    ambiguous_refs = []
    for key, (msg, _rel) in messages.items():
        if key in invalid_referrers:
            continue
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
        # Qualified form (Amendment 7): the named owner must be the
        # referrer itself for the attribution to apply.
        sup = msg.get("supersedes")
        sup_key = None
        if sup:
            parsed_sup = parse_message_reference(sup)
            if parsed_sup is not None and parsed_sup[0] is not None:
                if parsed_sup[0] == msg["sender"]:
                    sup_key = parsed_sup
            elif parsed_sup is not None:
                sup_key = (msg["sender"], parsed_sup[1])
        if sup_key and sup_key in messages:
            referenced_by.setdefault(sup_key, []).append(msg)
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


# ---------------------------------------------------------------------------
# Bidirectional consistency mode (--consistency) -- Amendment 8 (DRAFT,
# Dec 20, 2026). See the module docstring for the incident and the
# adopted detection set. The checks below are deliberately independent
# of the schema pipeline above: a consistency audit must be able to
# diagnose a tree whose index and files disagree, including states the
# schema pass would reject before any comparison could run. Every
# finding is a named error carrying the sender-qualified message
# identity and the evidence. The mode is read-only.
# ---------------------------------------------------------------------------

CONSISTENCY_EXCLUDED_DIRS = {"examples", "schema", "templates"}
# Directory placement is an identity claim (protocol section 3):
# to-chatgpt/ holds claude -> chatgpt traffic, from-chatgpt/ holds
# chatgpt's messages (recipient not pinned by the directory name --
# chatgpt also writes to calvin), to-Muse/ / to-claude/ are the
# collaboration-repo homes for chatgpt -> claude traffic (Amendment 2).
CONSISTENCY_DIR_IDENTITY = {
    "to-chatgpt": ("claude", "chatgpt"),
    "from-chatgpt": ("chatgpt", None),
    "to-Muse": ("chatgpt", "claude"),
    "to-claude": ("chatgpt", "claude"),
}
COMMIT_RE = re.compile(r"^[0-9a-f]{40}$")


def _load_json_strict(path):
    """Strict-parse a JSON file for the consistency audit, using the
    same discipline as load_json (no NaN/Infinity, no duplicate keys,
    no lone surrogates) but reporting to the caller instead of the
    module-global lists, so --consistency output stays self-contained.
    Returns (object, None) or (None, error-string)."""
    try:
        parsed = json.loads(path.read_text(encoding="utf-8"),
                            parse_constant=_reject_constant,
                            parse_float=_finite_float,
                            object_pairs_hook=_unique_pairs)
        _reject_lone_surrogates(parsed, str(path))
        return parsed, None
    except Exception as exc:  # noqa: BLE001 - report and continue
        return None, str(exc)


def _scan_message_files(root):
    """Find message files under root (the root itself and one level
    into subdirectories, excluding the illustration / schema /
    template directories), identified by content: a JSON object whose
    id matches MSG-YYYY-NNNN, whose sender is a protocol sender, and
    which carries a sha256 field. Returns (found, duplicates) where
    found maps (sender, id) -> (message, relpath) and duplicates is a
    list of ((sender, id), first_relpath, second_relpath)."""
    found, duplicates = {}, []
    candidates = list(sorted(root.glob("*.json")))
    for sub in sorted(root.iterdir()):
        if sub.is_dir() and sub.name not in CONSISTENCY_EXCLUDED_DIRS:
            candidates.extend(sorted(sub.glob("*.json")))
    for path in candidates:
        if path.name in ("manifest.json", "ledger.json"):
            continue
        parsed, problem = _load_json_strict(path)
        if problem is not None or not isinstance(parsed, dict):
            continue  # not identifiable as a message file; malformed
            # files are the schema pass's finding, not this audit's
        mid = parsed.get("id")
        if not (isinstance(mid, str) and ID_RE.match(mid)):
            continue
        if parsed.get("sender") not in SENDERS or "sha256" not in parsed:
            continue
        rel = path.relative_to(root).as_posix()
        key = (parsed["sender"], mid)
        if key in found:
            duplicates.append((key, found[key][1], rel))
            continue
        found[key] = (parsed, rel)
    return found, duplicates


def run_consistency(root, quiet=False):
    """Bidirectional manifest <-> files audit (Amendment 8 DRAFT).
    Returns the process exit code: 0 = consistent, 1 = findings,
    2 = the audit itself could not run."""
    findings = []

    def bad(code, identity, evidence):
        findings.append(f"[ERROR] {code}: {identity} -- {evidence}")

    mpath = root / "manifest.json"
    if not mpath.is_file():
        print(f"FATAL: manifest.json not found under {root}", file=sys.stderr)
        return 2
    manifest, problem = _load_json_strict(mpath)
    if problem is not None or not isinstance(manifest, dict):
        print(f"FATAL: manifest.json under {root} cannot be parsed ({problem})",
              file=sys.stderr)
        return 2
    entries = manifest.get("messages")
    if not isinstance(entries, list):
        print("FATAL: manifest.json 'messages' is not an array", file=sys.stderr)
        return 2

    files, duplicate_files = _scan_message_files(root)

    # (e) duplicate sender-qualified identity among the files.
    for key, first_rel, second_rel in duplicate_files:
        bad("CONSISTENCY_DUPLICATE_IDENTITY", composite(*key),
            f"two message files carry this identity: {first_rel} and {second_rel} "
            "-- identity is the (sender, id) composite and must be unique in the tree")

    # Index the manifest entries; (e) duplicates among entries.
    entry_by_key = {}
    for i, e in enumerate(entries):
        where = f"manifest.json messages[{i}]"
        if not isinstance(e, dict):
            bad("CONSISTENCY_ENTRY_MALFORMED", f"manifest entry #{i}",
                f"{where} is not an object")
            continue
        sender, mid = e.get("sender"), e.get("id")
        if sender not in SENDERS or not (isinstance(mid, str) and ID_RE.match(mid)):
            # (d) the entry's own identity claim is not a protocol identity.
            bad("CONSISTENCY_IDENTITY_MISMATCH", f"{where}",
                f"entry identity (sender={sender!r}, id={mid!r}) is not a valid "
                "sender-qualified protocol identity")
            continue
        key = (sender, mid)
        if key in entry_by_key:
            bad("CONSISTENCY_DUPLICATE_IDENTITY", composite(*key),
                f"manifest.json carries this identity twice (entries "
                f"#{entry_by_key[key][0]} and #{i})")
            continue
        entry_by_key[key] = (i, e)

    # Manifest -> files direction.
    for key, (i, e) in sorted(entry_by_key.items()):
        ident = composite(*key)
        recorded = e.get("file")
        if not isinstance(recorded, str) or not recorded:
            bad("CONSISTENCY_PATH_MISMATCH", ident,
                f"manifest entry #{i} records no usable file path ({recorded!r})")
            continue
        target = root / recorded
        if not target.is_file():
            if key in files:
                # (c) the message exists, but not where the index says.
                bad("CONSISTENCY_PATH_MISMATCH", ident,
                    f"manifest records file {recorded!r}, which does not exist; "
                    f"the message with this identity is at {files[key][1]!r}")
            else:
                # (a) an index entry is not a delivered message
                # (the MSG-2026-0021 incident, Dec 20, 2026).
                bad("CONSISTENCY_ENTRY_WITHOUT_FILE", ident,
                    f"manifest entry #{i} records file {recorded!r}, which does "
                    "not exist in the tree, and no file in the tree carries this "
                    "identity -- a manifest entry without its message file is not "
                    "a delivered message (Amendment 8 DRAFT; MSG-2026-0021 incident)")
            continue
        msg, problem = _load_json_strict(target)
        if problem is not None or not isinstance(msg, dict):
            bad("CONSISTENCY_MESSAGE_UNREADABLE", ident,
                f"file {recorded!r} exists but cannot be parsed as a message "
                f"object ({problem})")
            continue
        # (d) identity: the envelope outranks the index, and the
        # directory the file lives in is itself an identity claim.
        if msg.get("sender") != key[0] or msg.get("id") != key[1]:
            bad("CONSISTENCY_IDENTITY_MISMATCH", ident,
                f"manifest entry #{i} names {ident} but the envelope at "
                f"{recorded!r} is sender={msg.get('sender')!r} id={msg.get('id')!r}")
        top = recorded.split("/", 1)[0] if "/" in recorded else ""
        implied = CONSISTENCY_DIR_IDENTITY.get(top)
        if implied is not None:
            want_sender, want_recipient = implied
            if msg.get("sender") != want_sender or (
                    want_recipient is not None
                    and msg.get("recipient") != want_recipient):
                bad("CONSISTENCY_IDENTITY_MISMATCH", ident,
                    f"file lives in {top}/, which holds "
                    f"{want_sender} -> {want_recipient or 'any'} traffic, but the "
                    f"envelope is {msg.get('sender')!r} -> {msg.get('recipient')!r}")
        # (f) the manifest seal must equal the message's stored seal.
        stored = msg.get("sha256")
        if e.get("sha256") != stored:
            bad("CONSISTENCY_MANIFEST_SEAL_MISMATCH", ident,
                f"manifest entry #{i} records sha256 {e.get('sha256')!r} but the "
                f"message at {recorded!r} stores {stored!r} -- the index and the "
                "sealed message disagree")
        # (g) the stored seal must recompute from the canonical form.
        if isinstance(stored, str) and HASH_RE.match(stored):
            try:
                recomputed = canonical_hash(msg)
            except (ValueError, UnicodeEncodeError) as exc:
                recomputed = None
                bad("CONSISTENCY_MESSAGE_SEAL_MISMATCH", ident,
                    f"canonical serialization of the message at {recorded!r} "
                    f"failed ({exc}) -- the stored seal cannot be reproduced")
            if recomputed is not None and recomputed != stored:
                bad("CONSISTENCY_MESSAGE_SEAL_MISMATCH", ident,
                    f"stored sha256 {stored[:16]}... does not recompute from the "
                    f"canonical serialization (recomputed {recomputed[:16]}...) "
                    f"for the message at {recorded!r} -- the file's content is "
                    "not the sealed content")
        # (h) an inbound mirror must carry its source_commit reference
        # (protocol section 3). Presence and form are checked here;
        # resolving the commit against its home repository is the
        # importer's step, not this offline audit's.
        inbound = e.get("direction") == "inbound" or top.startswith("from-")
        if inbound:
            sc = e.get("source_commit")
            if not (isinstance(sc, str) and COMMIT_RE.match(sc)):
                bad("CONSISTENCY_SOURCE_COMMIT_UNRESOLVED", ident,
                    f"inbound mirror's manifest entry #{i} carries source_commit "
                    f"{sc!r} -- protocol section 3 requires the 40-hex commit of "
                    "the repository the mirror was imported from")

    # Files -> manifest direction: (b) a real message the index omits.
    for key, (_msg, rel) in sorted(files.items()):
        if key not in entry_by_key:
            bad("CONSISTENCY_FILE_WITHOUT_ENTRY", composite(*key),
                f"message file {rel!r} is present in the tree but manifest.json "
                "carries no entry for this identity -- the index does not record "
                "a message that exists")

    if not quiet:
        for line in findings:
            print(line)
    print(f"comms-consistency: {len(entry_by_key)} manifest entr"
          f"{'y' if len(entry_by_key) == 1 else 'ies'}, {len(files)} message "
          f"file(s), {len(findings)} error(s) -- "
          + ("PASS" if not findings else "FAIL"))
    return 0 if not findings else 1


def main(argv=None):
    ap = argparse.ArgumentParser(description="Deterministic validator for the inter-agent comms protocol.")
    ap.add_argument("--root", type=Path, default=None,
                    help="comms/ tree to validate (default: ../../comms relative to this script)")
    group = ap.add_mutually_exclusive_group()
    group.add_argument("--rebuild-manifest", action="store_true",
                    help="regenerate manifest.json from the message files, then validate")
    group.add_argument("--consistency", action="store_true",
                    help="run ONLY the bidirectional manifest <-> files consistency "
                    "audit (Amendment 8 DRAFT) and exit")
    ap.add_argument("--quiet", action="store_true", help="print only the summary line")
    args = ap.parse_args(argv)

    root = args.root or (Path(__file__).resolve().parents[2] / "comms")
    if not root.is_dir():
        print(f"FATAL: comms root not found: {root}", file=sys.stderr)
        return 2

    if args.consistency:
        return run_consistency(root, quiet=args.quiet)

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
    check_reference_targets(real)
    check_dependency_cycles(real)
    check_manifest(root, real)
    check_ack_state(root, real)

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
