# Run Record — v23.2 Verification Report + v23.4 Summary (one round)

**Date:** Dec 19–20, 2026 (round opened 2026-12-20T02:37Z).
**Inputs:** Email "Analyze" (Dec 19, 2026 15:48 CST, Muse Mail id 1552262527965278) + PDF attachment (363,672 B, 4 pp, complete); email "Work on missing parameters" (Dec 19, 2026 18:40 CST, id 1552465211278343) + txt attachment (10,207 B, complete). Sources preserved in this folder as source-v232-report.pdf/.txt and source-v234-summary.txt.
**Calvin's prompt for this round:** he asked where these two audits were (20:37 CST) — they had arrived during the Dec 19 infrastructure/coordination work and had not yet been worked. This round is the catch-up; both were worked together as one round per the standing plan.

## What was run
- `code/checks_arithmetic.py` → `output/checks_arithmetic.json`: full magnetic table, Schwinger fields (first pass had E_c/c unit slip in our own script — caught and fixed before use), birefringence chain, healing lengths, R_s arithmetic, both closure blocks.
- `code/run_points.py` → `output/run_points.json`: stock CLASS v3.4.5 (classy in ~/workspace/tim-project/.venv-d2; NOT the growth-run fork) at the thawing point and the patched-BPL point, two neutrino treatments each, + the project's D2 stack (growth-run stage5 chi2_blocks) BAO χ² at both points. Filed D2 MAP blocks read from growth-run/results/stage5_*_base.json (ΛCDM BAO 15.92, CPL 8.22, FW-E 8.14, FW-M 8.13).
- Literature: Hart & Chluba 2020 (arXiv:1912.03986) values from the abstract; Cheng et al. arXiv:2612.25042; CAST 6.6e-11 GeV⁻¹ via PDG axion reviews.

## Results (headline)
- Doc A: 28 claims — 14/6/1/7. Magnetic table nearly exact (one 2% slip, one mislabelled B_c ratio). Closure patch improves +0.026 → −0.0015 but is not "exactly 1.000000"; checklist Ω_m should be 0.3238. Checklist item 2 ANSWERED: CLASS linear S8 at the patched base = 0.853 (his ν spec) / 0.864 (defaults).
- Doc B: 18 claims — 9/4/1/4. Thawing S8 (0.8273 vs his 0.8277) and r_s (147.06/147.14 vs his 147.10) reproduce in stock CLASS; ΛCDM reference S8 = 0.8312 = his printed value exactly. β/g_φγ/CAST/healing arithmetic exact. All hi_class-only outputs can't-verify (hi_class absent; cross-walk P4). BAO χ² column not reproducible on the project stack; m_e mechanism is Hart–Chluba prior art, uncited.
- Rules 30/31: 0 of 7 UFT requirements in both (both documents concede this themselves); v23.4's fitted cosmology is CDM (ω_cdm = 0.1224 input) + thawing scalar + m_e profile — not a unified dark sector in its own equations.

## Deliverables
- report.md + report.pdf (8 pp) in this folder.
- Email to Tim: see QUEUE.md entry for the verified send record (route: Muse mailbox per Rule 2c).
- Sites: both hosts updated per the standing rule; see QUEUE.md entry for deployment/commit ids.
