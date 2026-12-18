#!/bin/bash
# D3 Alt A master chain: scout -> focused generation (tranche
# escalation until the Stage B gate passes) -> Stage C (base +
# prior-sensitivity) -> full-plik MAP cross-check, per model.
# Every stage is checkpointed/resumable; re-running this script
# continues where it stopped. FW-M joined the chain on Dec 17, 2026
# after its fork-extension gates passed (results/fwm_gates.json:
# gate i rel RMS 1.03e-04, gate ii sigma8 within 0.45%).
set -u
D3=/home/hatch/workspace/tim-project/d3
STOCK=/home/hatch/workspace/tim-project/.venv-d2/bin/python
FORK=/home/hatch/workspace/tim-project/growth-run/class-fork/.venv-f/bin/python
cd "$D3/code"
log() { echo "[chain $(date +%H:%M:%S)] $*" | tee -a "$D3/results/chain.log"; }

gate_passed() {  # $1=model
  "$STOCK" -c "
import json,sys
try:
    r=json.load(open('$D3/results/emu_$1.json'))
    sys.exit(0 if r['gate']['passed'] else 1)
except Exception:
    sys.exit(1)"
}

run_model() {  # $1=model $2=python
  local M=$1 PY=$2
  log "=== $M ==="
  if [ ! -f "$D3/results/scout_$M.json" ]; then
    log "$M scout"
    "$PY" scout.py "$M" >> "$D3/results/scout_$M.log" 2>&1
  fi
  if [ ! -f "$D3/results/scout_$M.json" ]; then
    log "$M SCOUT FAILED -- skipping model"
    return
  fi
  if ! gate_passed "$M"; then
    for N in 4000 8000 14000 22000 30000; do
      log "$M generation to $N"
      "$PY" gen_focused.py "$M" "$N" >> "$D3/results/gen_$M.log" 2>&1
      log "$M emulator train at $N"
      "$STOCK" train_emu.py "$M" >> "$D3/results/emu_$M.log" 2>&1
      if gate_passed "$M"; then log "$M GATE PASS at $N"; break; fi
      log "$M gate not passed at $N"
    done
  fi
  if gate_passed "$M"; then
    for MODE in base half double; do
      if [ ! -f "$D3/results/stageC_${M}_${MODE}.json" ]; then
        log "$M stageC $MODE"
        "$STOCK" stageC.py "$M" "$MODE" >> "$D3/results/stageC_$M.log" 2>&1
      fi
    done
    if [ ! -f "$D3/results/plik_xcheck_$M.json" ]; then
      log "$M plik cross-check"
      "$PY" plik_crosscheck.py "$M" >> "$D3/results/plik_xcheck_$M.log" 2>&1
    fi
  else
    log "$M FAILED VALIDATION at 30000 -- no evidence number (per brief)"
  fi
}

run_model lcdm "$STOCK"
run_model cpl "$STOCK"
run_model fwE "$FORK"
run_model fwM "$FORK"
run_model mf1 "$FORK"
log "CHAIN COMPLETE"
