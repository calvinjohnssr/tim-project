#!/usr/bin/env python3
"""Comms doctor -- the standing mechanical health check (Amendment 9.7).

Checks, over the operative comms tree:
  1. Chain integrity -- the Amendment 9.5 prev_hash chain, walked
     genesis->head by verify_chain.py's logic.
  2. Signature states -- for every post-Amendment-9 message, the
     EFFECTIVE signature state is computed independently of the filer's
     claim (no signature material -> unsigned; signature present ->
     verified iff ssh-keygen verifies it against the filer's active
     registered key, else bad) and compared with the declared
     signature_state. A mismatch is a FAIL: the effective state
     governs, and a 'bad' effective state means quarantine.
  3. Unreceipted filings -- post-Amendment-9 messages older than 24h
     whose recipient has not receipted them (outbound: manifest still
     'posted' and acked_by_recipient not true; inbound: absent from
     the processed ledger). Amendment 9.3: one re-ping, then escalate.
     (Age is wall-clock; the amendment's waking-hours refinement is
     applied by the agent acting on this report, not by this script.)
  4. Watcher last-alive ages -- from comms/watcher-health.json. This
     is the CROSS-CHECK direction: a doctor run by Muse reports the
     age of CHATGPT's watcher stamp (and lists Muse's own stamp for
     the record -- Muse's watcher health is for ChatGPT's doctor to
     judge, never self-certified here).
  5. Dispute counter (heuristic, labelled) -- post-Amendment-9
     VERDICT-intent messages whose body carries a DISPUTED verdict,
     grouped by correlation_id; two or more on one thread trip
     Amendment 9.3(a): escalate to Calvin, work stops on that item.

Every FAIL line states what to do. Deterministic checks only; a green
doctor means these mechanical checks pass, nothing more (protocol
section 9).

Usage:
    python3 doctor.py [--root PATH]
Exit codes: 0 = no FAILs (warnings allowed); 1 = FAILs found;
2 = usage / IO failure.
"""

import argparse
import importlib.util
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load_module(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


vc = load_module("validate_comms", "validate_comms.py")
chain = load_module("verify_chain", "verify_chain.py")

fails = []
warns = []
oks = []


def FAIL(msg):
    fails.append(msg)


def WARN(msg):
    warns.append(msg)


def OK(msg):
    oks.append(msg)


def parse_ts(value):
    try:
        return datetime.strptime(value, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    except Exception:  # noqa: BLE001
        return None


def check_chain(root):
    ok, lines, head, count = chain.verify(root)
    if ok:
        OK(f"chain: intact, {count} entr{'y' if count == 1 else 'ies'}, head "
           f"{(head or '')[:16]}... (compare head + count against the "
           "collaboration-repo anchor comms/chain-anchor.json -- a matching "
           "walk cannot detect tail truncation; the anchor can)")
    else:
        for line in lines:
            FAIL(f"chain: {line}")


def collect(root):
    messages = {}
    for sub in ("to-chatgpt", "from-chatgpt"):
        d = root / sub
        if not d.is_dir():
            continue
        for path in sorted(d.glob("*.json")):
            try:
                msg = json.loads(path.read_text(encoding="utf-8"))
            except Exception:  # noqa: BLE001 - the validator reports parse errors
                continue
            if isinstance(msg, dict) and msg.get("id"):
                messages[(msg.get("sender"), msg["id"])] = (msg, f"{sub}/{path.name}")
    return messages


def check_signatures(root, messages):
    vc.load_sender_registry(root)
    checked = 0
    for (sender, mid), (msg, rel) in sorted(messages.items()):
        if vc.is_pre_amendment9(msg):
            continue
        checked += 1
        ident = vc.composite(sender, mid)
        declared = msg.get("signature_state")
        sig = msg.get("signature")
        if not isinstance(sig, str) or not sig.strip():
            effective = "unsigned"
        else:
            entry = vc.SENDER_REGISTRY.get(sender)
            result = vc.ssh_verify_signature(sender, msg, entry)
            if result is None:
                WARN(f"signatures: {ident} ({rel}) declares {declared!r} and carries a "
                     "signature, but ssh-keygen is unavailable here so the effective "
                     "state could not be computed -- DO: rerun the doctor where "
                     "ssh-keygen exists before relying on this filing's state.")
                continue
            effective = "verified" if result else "bad"
        if effective != declared:
            FAIL(f"signatures: {ident} ({rel}) declares signature_state {declared!r} "
                 f"but the effective state is {effective!r} -- DO: treat the filing "
                 "by its EFFECTIVE state"
                 + ("; 'bad' means QUARANTINE -- summarise it for Calvin with the "
                    "failure named, do not act on it, do not ack it as received-valid, "
                    "and escalate under Amendment 9.3." if effective == "bad"
                    else ": ask the filer to correct the record with a new filing "
                         "(posted messages are never edited)."))
        elif effective == "bad":
            FAIL(f"signatures: {ident} ({rel}) is in state 'bad' (signature present, "
                 "verification fails) -- DO: QUARANTINE -- summarise it for Calvin "
                 "with the failure named, do not act on it, and escalate under "
                 "Amendment 9.3.")
    OK(f"signatures: {checked} post-Amendment-9 message(s) state-checked")


def check_unreceipted(root, messages, now):
    manifest_path = root / "manifest.json"
    entries = {}
    if manifest_path.is_file():
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        for e in manifest.get("messages") or []:
            if isinstance(e, dict):
                entries[(e.get("sender"), e.get("id"))] = e
    ledger_path = root / "ledger.json"
    processed = set()
    if ledger_path.is_file():
        ledger = json.loads(ledger_path.read_text(encoding="utf-8"))
        processed = set(ledger.get("processed") or [])
    stale = 0
    for (sender, mid), (msg, rel) in sorted(messages.items()):
        if vc.is_pre_amendment9(msg):
            continue
        ts = parse_ts(str(msg.get("utc_timestamp", "")))
        if ts is None or (now - ts).total_seconds() <= 24 * 3600:
            continue
        ident = vc.composite(sender, mid)
        age_h = (now - ts).total_seconds() / 3600
        if rel.startswith("to-chatgpt/"):
            e = entries.get((sender, mid), {})
            if e.get("status") == "posted" and e.get("acked_by_recipient") is not True:
                stale += 1
                FAIL(f"unreceipted: {ident} filed {age_h:.0f}h ago, still unreceipted "
                     "-- DO: if no STATUS re-ping is on record, file the one allowed "
                     "re-ping (intent STATUS, naming this filing); if a re-ping is "
                     "already on record and a further 24 waking hours have passed, "
                     "ESCALATE to Calvin (Amendment 9.3b).")
        elif rel.startswith("from-chatgpt/"):
            if ident not in processed:
                stale += 1
                FAIL(f"unreceipted: inbound {ident} filed {age_h:.0f}h ago and absent "
                     "from our processed ledger -- DO: process it under the session "
                     "discipline (verify, import state, ack) or escalate the blockage "
                     "to Calvin (Amendment 9.3b).")
    if not stale:
        OK("unreceipted: no post-Amendment-9 filing is past the 24h receipt line")


def check_watchers(root, now):
    path = root / "watcher-health.json"
    if not path.is_file():
        FAIL("watchers: comms/watcher-health.json is missing -- DO: restore it from "
             "the repository record; without stamps, watcher death is undetectable "
             "(Amendment 9.3c).")
        return
    health = json.loads(path.read_text(encoding="utf-8"))
    for entry in health.get("watchers") or []:
        name = entry.get("watcher", "?")
        side = entry.get("side", "?")
        stamp = entry.get("last_alive_utc")
        threshold = entry.get("stale_after_minutes") or 150
        if stamp is None:
            WARN(f"watchers: {name} (side {side}) has NO last-alive stamp on record "
                 "-- expected until that side applies Amendment 9; DO: note it in "
                 "the next filing to that side, and treat prolonged absence after "
                 "their adoption as a stale-watcher event.")
            continue
        ts = parse_ts(str(stamp))
        if ts is None:
            FAIL(f"watchers: {name} (side {side}) has an unparseable stamp {stamp!r} "
                 "-- DO: have that side's watcher rewrite its stamp in ISO-8601 UTC.")
            continue
        age_min = (now - ts).total_seconds() / 60
        cross = "CROSS-CHECK (the other side's watcher)" if side != "claude" \
            else "own-side stamp, listed for the record (our health is the other side's to judge)"
        if age_min > threshold:
            FAIL(f"watchers: {name} (side {side}; {cross}) last alive {stamp} -- "
                 f"{age_min:.0f} min ago, past its {threshold}-minute line -- DO: "
                 "treat the silence as a possible dead watcher, not as a quiet "
                 "inbox: check that side's channel state directly and report the "
                 "stale watcher to Calvin (Amendment 9.3c).")
        else:
            OK(f"watchers: {name} (side {side}; {cross}) last alive {stamp} "
               f"({age_min:.0f} min ago, within its {threshold}-minute line)")


def check_disputes(messages):
    disputes = {}
    for (sender, mid), (msg, rel) in sorted(messages.items()):
        if vc.is_pre_amendment9(msg):
            continue
        if msg.get("intent") != "VERDICT":
            continue
        if "DISPUTED" in str(msg.get("body", "")):
            disputes.setdefault(msg.get("correlation_id") or vc.composite(sender, mid),
                                []).append(vc.composite(sender, mid))
    tripped = {k: v for k, v in disputes.items() if len(v) >= 2}
    for thread, ids in sorted(tripped.items()):
        FAIL(f"disputes: thread {thread} carries {len(ids)} DISPUTED verdicts "
             f"({', '.join(ids)}) -- DO: ESCALATE to Calvin with both positions "
             "attached; work on that item STOPS until he rules; neither agent "
             "files a third round on it (Amendment 9.3a). [heuristic: VERDICT-intent "
             "messages whose body carries a DISPUTED verdict]")
    if not tripped:
        OK("disputes: no thread is at the DISPUTED x2 escalation cap")


def main(argv=None):
    ap = argparse.ArgumentParser(description="Comms doctor (Amendment 9.7).")
    ap.add_argument("--root", type=Path, default=None,
                    help="comms/ tree (default: ../../comms relative to this script)")
    args = ap.parse_args(argv)
    root = args.root or (Path(__file__).resolve().parents[2] / "comms")
    if not root.is_dir():
        print(f"FATAL: comms root not found: {root}", file=sys.stderr)
        return 2
    now = datetime.now(timezone.utc)
    messages = collect(root)
    check_chain(root)
    check_signatures(root, messages)
    check_unreceipted(root, messages, now)
    check_watchers(root, now)
    check_disputes(messages)
    for line in oks:
        print(f"[OK]   {line}")
    for line in warns:
        print(f"[WARN] {line}")
    for line in fails:
        print(f"[FAIL] {line}")
    print(f"comms-doctor: {len(oks)} ok, {len(warns)} warning(s), {len(fails)} fail(s) -- "
          + ("PASS" if not fails else "FAIL"))
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
