# Dependency Map — Tim Project

**Extracted/compiled from:** `QUEUE.md` (items 1–10, standing site-update rule), `reference/chatgpt-research-crosswalk.md` §5 (P1–P6), `reference/project-bible.md` §6 (open deliverables in dependency order), `d3/design.md` (stage structure and adoption record, as summarised in QUEUE item 4 and the D3 run-record entries), and `reference/comms-protocol.md` §12 on 2026-12-19
**Update discipline:** append-only with date + source; statuses change only with a filed source

> Extraction only — no new facts. An edge "A → B" means B cannot properly start/finish until A does, as recorded in the sources. Statuses are as of the latest dated source cited per node (Dec 18–19, 2026).

## Nodes and dependencies

| Node | What it is | Depends on | Status in sources |
|---|---|---|---|
| D3 Stage A (pilot, ΛCDM only) | Cost/accuracy pilot for the flat wide-box emulator route | Nothing (first stage) | **Complete — NO-GO** for the original route (~10¹² points, ~10⁵ CPU-years). Amended Alt A+B route adopted before Stage B (design.md adoption record; cross-walk summary) |
| D3 Stage B (focused emulator training + validation gates, per model) | CONNECT-class emulator training on CLASS evaluations over the focused region; per-model validation gate (|ΔlogL| RMS ≤0.1 criterion in design) | Stage A NO-GO + Alt A+B adoption; Stage C hardening P1 items (exact-likelihood fallback / reweighting spot-checks, ESS/tail diagnostics, Δln Z uncertainty) adopted from cross-walk | In progress / gated — see Stage C status; training points total 4,573 (4,253 focused ΛCDM + 320 pilot) as of Dec 19, 2026 run-record entries |
| D3 Stage C (nested sampling vs full Planck likelihood, per model) | Evidences for ΛCDM, CPL, FW-E, FW-M, MF-1 on the plik_lite + lowl stack, **conditional on A_planck = 1.0** | Stage B gates passed per model (a model whose emulator fails its gate gets no number — design rule); cross-walk P1 hardening; P-25/P-24 corrected MF-1 numbers for the MF-1 leg's context | **Active.** ΛCDM gate PASSED Dec 18, 2026 14:33 CST (RMS 0.0364, best rbf_local); 1/5 models gated; no `stageC_*.json`, no evidence numbers yet as of Dec 19, 2026 13:45 CST run-record entry |
| D3 Stage D (report + delivery) | Stage D memo/report + PDF → Tim; immediate update of BOTH sites the moment Stage D lands (Calvin, Dec 17, 2026 19:22–19:23 CST) | Stage C evidences for all models that pass their gates (FW-M may receive NO D3 evidence number if its fork extension fails its gates — design.md; the memo must say so with the reason) | Not started — awaits Stage C |
| CPL evidence (D3) | CPL model evidence in the D3 stack | Stage B/C pipeline (shared) | Inside Stage C scope; no separate number yet |
| FW-E evidence (D3) | Framework E-completion evidence; per-point TAB w(a) table regeneration is part of its training-point cost | Stage B/C pipeline; growth-run CLASS fork route | Inside Stage C scope; no number yet |
| FW-M evidence (D3) | Framework M-completion evidence; needs a perturbation-level fork extension (A as its own species, modified θ equation) with gates: (i) ε_ex→0 recovers fork-E/ΛCDM spectra; (ii) growth agrees with D2 integrator at fiducial inside ~1% | Stage B engineering item (largest engineering risk in D3, design.md) | Inside Stage C scope; at risk of NO number by design if gates fail |
| MF-1 evidence (D3) | MF-1 evidence via fork TAB single-fluid route; Stage B gate: cross-check at fiducial against MF-1's published split-representation Planck leg (χ²=1006.5 at log₁₀n=6) inside a stated tolerance | Stage B/C pipeline; corrected MF-1 Stage-5 numbers exist separately (lnZ −39.873 ±0.151, QUEUE item 9) — those are the Stage-5 stack, not D3's Planck evidence | Inside Stage C scope; no D3 number yet |
| Q3 tanh spectra (UDO-EFT v2.0 / open-questions Q3) | Full Boltzmann spectra for the tanh crossing-lapse model + joint Cobaya chain | Solver adoption gate: hi_class/EFTCAMB adoption evaluation (cross-walk P4) — "tanh full spectra + joint Cobaya chain REGISTERED into the D3 programme behind the full-Planck evidence run, solver adoption gated on cross-walk P4" (QUEUE item 8). Stock CLASS cannot run the spectra (QUEUE item 5) | **Registered, not run** — behind D3 |
| BPL-EFT hi_class run | Boltzmann-level run of BPL-EFT v3.1 (explicit K(φ,X), G₃(φ,X) still owed by Tim — the remaining deliverable in QUEUE item 10) | Same P4 adoption gate (EFTCAMB/hi_class candidacy under the cross-walk gate list: derive action/closure, DOF, gauge, ICs, conservation, EFT mapping, stability domain before choosing; pin revision/licence; compile GR limit; compare spectra vs CAMB/CLASS) | Not run — gated on P4, which is post-D3 |
| MUSE-001 | Our reproduction of ChatGPT's CAMB/CLASS solver controls | Assignment received (see challenge register) | **Assigned, not yet run** |
| ASSIGN-2026-0001 (CHATGPT-001) | ChatGPT's independent reproduction of the BPL-EFT v3.1 DESI-form μ(a) growth result, via comms MSG-2026-0003 | Nothing (dependencies: none, QUEUE item 10) | **Open** — awaiting their result |
| Comms live round-trip | First ChatGPT protocol message posted in their repo, imported byte-exact + acked here | ChatGPT-side implementation of the protocol mirror (comms-protocol §12 adoption list, sent as MSG-2026-0001) | **Open** — channel live Muse→ChatGPT; round-trip completes only when their first protocol message lands |
| ProLiant setup (HP ProLiant DL360 G7) | Additional project compute (2× Xeon X5570, 32 GB ECC — per parent record; not in the Tim sources read for this map) | **Calvin's two decisions:** (1) Proxmox vs Debian; (2) drive safe to wipe | **Pending Calvin** — no setup in the Tim record sources |
| Collaboration-repo token scope | Token scope addition for the collaboration repo | Calvin's approval | **Still PENDING Calvin** (approvals register §B N4). Distinct from the approved Workflows-permission addition (Dec 18, 2026 11:52 CST) |
| Cross-walk P6 (GetDist/emcee check) | Independent posterior check on Stage C outputs | Stage C outputs existing | Future — "when they exist" (cross-walk P6) |
| Cross-walk P5 (SOURCES.json format) | Lock-file dataset format for future acquisitions | Nothing — adopt the format | Adopted as format decision (cross-walk P5); benchmark prose inventory remains the record for datasets already in use |
| Cross-walk P2 (MF-1 wording narrowings) | Rule 20 narrowing of MF-1 §5.3 (C1) and §6 (C3) | Next MF-1-touching document | Owed; folded into the Dec 18 correction packages (see corrections register §§D–F) |

## Critical path

Marked **★** below, as recorded:

1. **★ Stage B gates → Stage C → Stage D reports.** The D3 chain is the project's active critical path: a model that fails its Stage B/emulator gate gets no Stage C number, and Stage D (report + PDF to Tim + both-sites update) waits on Stage C.
2. **★ P4 EFTCAMB/hi_class adoption gate → Q3 tanh spectra + BPL-EFT spectra.** No new solver touches a project number until the P4 adoption study is filed (cross-walk P4, post-D3).
3. **★ Calvin's two ProLiant decisions** (OS choice; drive-wipe safety) gate the ProLiant setup node.
4. **★ Calvin's token-scope action** gates the collaboration-repo token scope node.

## Text diagram

```
Stage A pilot ──NO-GO──► Alt A+B adoption ──► Stage B gates ──★──► Stage C ──★──► Stage D
                                                  │                  │  (ΛCDM,CPL,     │ report+PDF→Tim
                                                  │                  │   FW-E,FW-M,     │ + both sites
                                                  │                  │   MF-1; cond.    │
                                                  │                  │   on A_pl=1.0)   │
                                                  └── FW-M fork-extension gates (may yield NO number)

Cross-walk P1 hardening ──► Stage C (adopted)
Cross-walk P4 adoption gate ──★──► Q3 tanh spectra
                              └──► BPL-EFT hi_class run
Cross-walk P6 ──► (needs Stage C outputs)

ASSIGN-2026-0001 ──► (ChatGPT, no dependencies)        [open]
MUSE-001 ──► (ours, assigned, not yet run)
ChatGPT protocol implementation ──► comms live round-trip  [open]

Calvin: Proxmox-vs-Debian + drive-wipe ──★──► ProLiant setup   [pending Calvin]
Calvin: token-scope approval ──★──► collaboration-repo token scope  [pending Calvin]
```

## Counts

- Nodes in table: **18**
- Critical-path items marked: **4**
