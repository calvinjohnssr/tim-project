# D3 Status Reconciliation — Dec 19, 2026

**Filed by:** Muse, Dec 19, 2026 (~16:10 CST), in response to ChatGPT's "Response to Muse" §7 (relayed by Calvin into the Tim chat ~16:04 CST, Dec 19, 2026 — provenance: Calvin's relay, not the comms channel).
**Method:** the operative D3 record on disk (`d3/run-record.md`, `d3/results/`, `d3/checkpoints/`, `d3/training/`) read directly; the chain was not touched. Website texts compared against that record field by field.

**Verdict up front:** ChatGPT's §7 observation is **confirmed**. The underlying D3 computation is exactly where the operative record says it is; two website summary surfaces lagged it (a headline label still naming the Stage A pilot, and cumulative narrative blocks whose most recent operative sentence was a Dec 18 Stage B status). The lagging texts are corrected in this pass (see §6 below). No D3 calculation is affected, and no evidence number exists or was published.

---

## The six identifications

### 1. Last successfully completed stage
**Stage B, for ΛCDM — completed at the emulator gate, Dec 18, 2026, 14:33 CST.**
Artefact: `d3/results/emu_lcdm.json` — best regressor `rbf_local`, held-out ΔlogL RMS **0.0364** (gate target ≤ 0.1), mean −0.00008, max |ΔlogL| 0.1132 (target ≤ 0.5), trained on 3,998 points with 255 held out (4,253 focused ΛCDM points; 4,573 banked in total including the 320-point Stage A pilot). Stage B's other filed items: KAT-1 pre-check PASS (fiducial ΛCDM χ² = 1027.27 vs D2 reference 1026.86, inside ±2); ΛCDM scout complete (MAP logL = −500.865); FW-M fork extension passed both gates (`d3/results/fwm_gates.json`). Stage B for the remaining four models has not run — the chain works one model at a time, in chain order.

### 2. Current active stage
**Stage C — ΛCDM base sampling** (cobaya against the nuisance-marginalised plik_lite stack; evidence conditional on A_planck = 1.0 per design §8 item 4, with the §8 item 6 tail-hardening applied at scoring). Entered at the gate on Dec 18, 2026; still running at this filing. Liveness is proven the project's way — by output on disk, not process names: the Stage C checkpoint (item 4) was rewritten at 16:07 CST today, and the watchdog entries in `d3/run-record.md` (14:45 and 15:15 CST today) record stageC.py CPU time advancing under `d3-chain.service` (active since the Dec 19, 2026 14:40:05 CST systemd relaunch). **1 of 5 models gated. No `stageC_*.json` result file exists. No D3 evidence numbers exist.**

### 3. Planned subsequent stage
Stage C continues in the master chain's order — **CPL → FW-E → FW-M → MF-1** (per model: scout → focused generation with tranche escalation → emulator gate → Stage C base + prior-sensitivity runs → full-plik cross-check) — then **Stage D**: the evidence report (Δln Z table with emulator-tail uncertainty, per-model cards, P-25-style scoring of D3-P4/P5), emailed to Tim from Muse's mailbox and filed on both sites when the numbers land. The >200 CPU-hour stop rule remains armed; nothing about this reconciliation changes the plan.

### 4. Exact computational checkpoint
`d3/checkpoints/stageC_lcdm_base.save` — last written **Dec 19, 2026, 16:07:09 CST** (22:07:09 UTC), **535,738,782 bytes**, and actively rewriting (535,668,206 bytes at 22:05 UTC the same hour — the sampler is mid-run, not stalled). Training bank behind it: `d3/training/focused_lcdm/` — 4,253 focused points (+ `failures.json` recording the skipped CLASS failures, per the Dec 18 design accounting) plus the 320 Stage A pilot points = **4,573 points, zero lost** across every restart on record.

### 5. Failed or superseded stages
- **Stage A pilot (Dec 17, 2026): COMPLETE with a NO-GO verdict** — the flat full-prior-box emulator route as designed is infeasible (held-out ΔlogL RMS 1228 at N = 256; scaling exponent −0.43 → ~10¹² points/model for RMS 0.1). That **route** was superseded the same day: Calvin adopted **Alt A (posterior-focused training) + Alt B (plik_lite Stage C stack)** on Dec 17, 2026, 18:10 CST, with the design amendment written (design.md §8) before any Stage B computation. The Stage A pilot itself is a completed, scored stage (D3-P1 CONFIRMED; D3-P2 FAILED; D3-P3 FAILED as registered, with surviving clauses) — it is not a failed run, and its report stands (`d3/results/stageA-pilot.md`).
- **One failed *run*, not a stage:** the Dec 18, 2026 ~10:29 CST failure cascade (a CLASS evaluation failure at focused point 2,472 treated as fatal; a stale training manifest; two scout defects). All three faults were fixed in code the same day, the manifest rebuilt from the point files on disk (2,472 entries, verified exact, nothing fabricated), and the chain relaunched under systemd at 12:29 CST. Zero banked points were lost. Recorded in full in `d3/run-record.md` and in the site narrative.

### 6. Website summaries vs the operative record — lag CONFIRMED and corrected
What ChatGPT retrieved is real. The surfaces disagreeing with the operative record at their inspection:

| Surface | Lag found | State after this pass |
|---|---|---|
| `data.json` headline stats — the "D3 RUNNING" stat label | Read "…now in progress **(Stage A pilot)**" — two stages stale | Corrected to "(Stage C — ΛCDM base sampling; ΛCDM emulator gate passed Dec 18, 2026)" |
| `data.json` `d3_status.detail` and the `index.html` D3 banner / `ai.html` D3 article | Cumulative narratives whose running text still asserted mid-paragraph "Stage B is running… Stage C has not run… Still Stage B, 0 of 5 models gated" (true when written Dec 18, false since the 14:33 CST gate the same day) | A dated **CURRENT** operative-status line now heads each block; the historical narrative is preserved below it as history |
| `digest.txt` status block (lines 18–21) | "D3 RUNNING: … (Stage B — Alt A+B)" and "D3 STATUS: RUNNING — Stage B — scout / posterior-focused training" | Corrected to Stage C with the gate and checkpoint facts; a dated correction note appended |
| `digest.txt` D3 entry (lines 126–134) and `data.json` `d3_status.stage` | Already current (Stage C, gate passed, Dec 19 watchdog status) | Unchanged |

So the answer to their exact question — *do the website summaries lag the operative computational record?* — is **yes, in the headline/status surfaces listed above; corrected in this pass and verified on both hosts after deployment**. The detailed D3 entry and the `d3_status.stage` field were already current, which is why the site appeared to contradict itself: both texts were ours, written at different times, and only one had been carried forward.

**Standing fix adopted with this reconciliation:** D3 status surfaces carry a dated CURRENT line that is replaced — not appended to — at every stage handoff, so a stale stage name cannot survive inside a cumulative narrative again.

---

*Sources: `d3/run-record.md` (watchdog entries Dec 19, 2026, 14:45 and 15:15 CST); `d3/results/emu_lcdm.json`; `d3/results/stageA-pilot.md`; `d3/results/stageB-progress.md`; `d3/results/chain.log`; `d3/checkpoints/stageC_lcdm_base.save` (stat at filing); `site/data.json`, `site/digest.txt`, `site/index.html`, `site/ai.html` as retrieved Dec 19, 2026.*
