#!/usr/bin/env python3
"""Zero-token wake gate for the Tim comms inbox watch (Amendment 9.4).

Run as the FIRST step of every tim-comms-inbox-watch cycle. The gate
fetches two cheap values from the collaboration repo through the API --
the main branch head SHA and the blob SHA of comms/manifest.json --
and compares them with the last values the watch fully processed
(recorded in ~/workspace/tim-project/.wake-gate-state.json):

  * NO-CHANGE -> print the NO-CHANGE line; the watch run ends at once
    (no message fetching, no validation, no imports, no report).
  * CHANGED   -> print the CHANGED line and record the new values as
    PENDING; the watch proceeds with its full procedure and, as its
    LAST step on success, runs `wake_gate.py --mark-processed` to
    commit the pending values. If the watch dies mid-run the pending
    values are never committed, so the next cycle re-detects the
    change -- the gate can delay work by one cycle, never lose it.
  * UNKNOWN   -> the fetch failed; print the UNKNOWN line and the
    watch proceeds (fail-open: a broken gate must never blind the
    watch; the failure belongs in the run record).

Every invocation (any verdict) also stamps the Muse comms watcher's
last_alive_utc in comms/watcher-health.json (Amendment 9.3 watcher
health): the stamp is written by this gate precisely so that a quiet
inbox still proves the watcher is alive, and the OTHER side's health
check reads the stamp's age.

LAYER, stated honestly (Amendment 9.4): this gate runs inside the
watch's worker run -- the cron runtime exposes no pre-agent hook -- so
it eliminates all downstream processing on no-change runs, but not
the minimal worker turn that executes the gate itself.

Deterministic check only; performs no AI reasoning (protocol section 9).

Usage:
    python3 wake_gate.py [--mark-processed]
Exit code is 0 on every completed gate decision (including UNKNOWN);
2 means the gate itself could not run (e.g. state file unreadable).
"""

import importlib.util
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path("/home/hatch/workspace/tim-project")
STATE_PATH = ROOT / ".wake-gate-state.json"
HEALTH_PATH = ROOT / "site" / "comms" / "watcher-health.json"
GH_PATH = "/home/hatch/workspace/custom-connectors/custom.github/bin/gh.py"
REPO = "/repos/calvinjohnssr/tim-project-ai-collaboration"
WATCHER = "tim-comms-inbox-watch"


def now_utc():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def load_gh():
    spec = importlib.util.spec_from_file_location("gh", GH_PATH)
    gh = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(gh)
    return gh


def stamp_health():
    """Write this watcher's last-alive stamp (every cycle, any verdict)."""
    try:
        health = json.loads(HEALTH_PATH.read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001 - a missing health file starts fresh
        health = {"watchers": []}
    stamp = now_utc()
    for entry in health.get("watchers", []):
        if entry.get("watcher") == WATCHER:
            entry["last_alive_utc"] = stamp
    health["updated_utc"] = stamp
    HEALTH_PATH.write_text(json.dumps(health, indent=1, ensure_ascii=False) + "\n",
                           encoding="utf-8")


def fetch_remote(gh):
    """Returns (head_sha, manifest_blob_sha) or raises."""
    st, ref = gh.request("GET", f"{REPO}/git/ref/heads/main")
    if st != 200:
        raise RuntimeError(f"ref fetch returned HTTP {st}")
    head = ref["object"]["sha"]
    st, mref = gh.request("GET", f"{REPO}/contents/comms/manifest.json")
    if st != 200:
        raise RuntimeError(f"manifest fetch returned HTTP {st}")
    return head, mref["sha"]


def main(argv=None):
    mark = "--mark-processed" in (argv or sys.argv[1:])
    try:
        state = json.loads(STATE_PATH.read_text(encoding="utf-8")) \
            if STATE_PATH.is_file() else {}
    except Exception as exc:  # noqa: BLE001
        print(f"WAKE-GATE: ERROR -- state file unreadable ({exc}); "
              "proceed with the full watch procedure and report the gate failure.")
        return 2
    stamp_health()
    if mark:
        pending = state.get("pending")
        if pending:
            state["committed"] = pending
            state["pending"] = None
            state["committed_utc"] = now_utc()
            STATE_PATH.write_text(json.dumps(state, indent=1) + "\n", encoding="utf-8")
            print(f"WAKE-GATE: MARKED-PROCESSED head {pending['head'][:8]}... "
                  f"manifest {pending['manifest'][:8]}...")
        else:
            print("WAKE-GATE: MARKED-PROCESSED -- no pending values recorded; nothing to commit.")
        return 0
    gh = load_gh()
    try:
        head, manifest = fetch_remote(gh)
    except Exception as exc:  # noqa: BLE001 - fail-open by design
        print(f"WAKE-GATE: UNKNOWN -- fetch failed ({exc}); proceed with the full "
              "watch procedure (fallback route included) and record the gate "
              "failure in the run record.")
        return 0
    current = {"head": head, "manifest": manifest}
    committed = state.get("committed")
    if committed == current:
        print(f"WAKE-GATE: NO-CHANGE (head {head[:8]}..., manifest {manifest[:8]}...) -- "
              "end this run now: no fetching, no validation, no imports, no report.")
        return 0
    state["pending"] = current
    state["seen_utc"] = now_utc()
    STATE_PATH.write_text(json.dumps(state, indent=1) + "\n", encoding="utf-8")
    old = (f"head {committed['head'][:8]}... -> {head[:8]}..., manifest "
           f"{committed['manifest'][:8]}... -> {manifest[:8]}...") if committed \
        else f"first gated observation: head {head[:8]}..., manifest {manifest[:8]}..."
    print(f"WAKE-GATE: CHANGED ({old}) -- proceed with the full watch procedure; "
          "run `wake_gate.py --mark-processed` as the run's LAST step on success.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
