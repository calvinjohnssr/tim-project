# Run record — BPL-EFT v4.1 + Origins audit (Dec 19, 2026)

**Task:** full standing-plan (Rule 33) audit of Tim's two Dec 19, 2026 morning emails.
**Subagent session:** fcc17cde-dca5-4647-ab07-6c2168b49151. Parent delivers (no email/post from this run).

## Sources
- "Test" — Muse Mail id 1551595384698659 (Dec 19, 2026 08:04 CST), body: "Back towards the unified field theory. This test needs run and check what's missing from an actual unified field theory." Attachment: `bpl-eft-v4-1-finalized-specification-verification-package.txt`.
- "Origins" — Muse Mail id 1551625314695666 (Dec 19, 2026 08:23 CST), body: "We can add this after we verify the boltzmann's test. This is most likely the true universal origins of what we know of our universe." Attachments: the same v4.1 filename + `two-black-hole-tidal-bridge-origin-hypothesis.txt`.
- **Byte-identity:** both v4.1 copies SHA-256 `b4d3cc4ceeb6fec085939d413fc9c67bc6196519d036316881f4f85b3aef73a8` (7,533 B) — audited once; "Test" = precursor, "Origins" operative. Origins doc SHA-256 `d01462fed33dafe39b9d2f156da5cea1e5fb174f0e8db8598d9197cf89173b15` (4,515 B). Working copies: `v41-package.txt`, `origins-hypothesis.txt` in this folder.
- **Completeness:** both documents complete (v4.1 §1–§6 ends with its deliverables list; origins §1–§4 ends with the quarantine note). No truncation.

## Code and outputs (all in this folder)
- `code/arithmetic.py` → `output/arithmetic_results.json` — Solar-System table (16 numbers), Saturn margin, g_crit ratio + 77 AU cutoff radius, Λ₃, pressure ladder, (E/Λ)², origins tidal routes (3 conventions), saturation masses, r_s ratios, pocket mass budget.
- `code/excursion_fix.py` → `output/excursion_results.json` — canonical / unsigned / non-phantom excursions at both bases and both a-ranges; β under his couplings at each excursion; SPARC formula evaluation + deep-MOND ceilings + mass factors; §5 block-sum and ΔAIC recomputation incl. k=4.
- `code/stability_growth.py` → `output/stability_growth_results.json` — α trajectories under both readings (normalised propto_omega / literal) at both bases; D(a), c_s²(a) in both BS numerator forms (α̇_B from the trajectory); μ(a); QS growth integration (project integrator, Tim's printed QS equation) with stock-CLASS anchor σ₈(μ=0) = 0.76191 at his BPL point (A_s = 2.10e-9); S₈, χ²_RSD, χ²_S8 at his point.
- `code/fit_attempt.py` → `output/fit_LCDM.json`, `fit_CPL.json`, `fit_BPL.json`, `fit_results.json`, `fit_attempt.log` — defined reconstruction of his §5 stack (Planck (R, l_A, ω_b) diagonal priors from stock-CLASS derived parameters; stage-5 DESI BAO/RSD/S8 sets) minimised over (h, ω_b, ω_cdm) per model; at-his-point and best-fit blocks.
- `output/origins_extras.json` — free-fall time from midpoint 9,175.5 Gyr; pair orbital period 115,302.8 Gyr.
- Checkpoints: `checkpoints/checkpoint-01.md`, `checkpoint-02.md` (10-minute checkpoint rule).

## Environment note (own-side, disclosed in the report §8)
This environment's classy build mishandles an explicit `m_ncdm = 0.06`: H(z=1100) inflates +1.65% and rs_rec shrinks −3.5% (139.51 vs 144.27 Mpc at identical ω's), inconsistent with the project's stock-CLASS .ini runs (Boltzmann package, r_d = 148.73 vs Aubourg 148.67). `omega_ncdm` is not an accepted input name in this build. The fit therefore runs on the standard massless-neutrino background (ω_ν = 0 in the floated budget; 0.15% Ω_m bookkeeping offset, immaterial). First fit run (with the artefact) was discarded in full; its at-his totals (14,538 / …) are superseded by the corrected run (223.12 / 197.06 / 137.04 at his points; best fits 25.47 / 28.95 / 29.64).

## Record searches
- No "v3.2" and no "BPL v4.0" anywhere in the project record (QUEUE.md, project Bible, v3.1/boltzmann/open-questions folders) — claims citing them are can't-verify.
- No hi_class anywhere in the project tree — the §5 hi_class block cannot be executed in this environment; v4.1 §6 itself lists the run as owed.

## Headline results (full detail in report.md)
- Score lines: v4.1 package 30 claims — 12 hold / 7 partly / 4 don't / 7 can't verify. Origins 9 claims — 3 / 3 / 1 / 2. Combined 39 — 15 / 10 / 5 / 9.
- Stability: D > 0 and c_s² > 0 across the crossing under the normalised reading, both numerator forms, both bases — first computed stability pass in the series. Caveats: c_s² ≈ 2.8×10³ at a = 0.1; Q_s ∝ D → ~4×10⁻⁵ of today's value early; literal reading of the printed trajectories contradicts his own α_B0.
- Lock: trajectories imply μ(1) = 0.0445 / 0.0418 (form A) vs printed 0.0488 — imposed, ~10% consistent.
- β: arithmetic exact (0.2777°) at the adopted old-base unsigned excursion 0.4339; his own base gives 0.266–0.273°; c_EM retuned 1/3 → 0.143 unexplained. Protocol labelling ✅.
- §5: itemisation ✅, arithmetic ✅, RSD blocks ✅; totals can't verify (stack undefined); S₈ column doesn't hold (0.863–0.868 at his points, A_s = 2.10e-9); minimised ordering reverses his.
- SPARC: printed velocities don't hold (formula gives 121.4 / 47.5; ceilings 128.3 / 48.6).
- Solar-System table: 16/16 recompute ✅.
- Origins: point 1 convention-dependent (6.18e-7 / 4.93e-6 / 5.14e-5); pocket outweighs each parent ~200,000:1; point 2 retirement ✅ absorbed.
- UFT verdict: nothing solved toward a UFT (0 of 7 Rule-30 requirements derived; DM advanced to a named candidate). His own §6 concedes the scope.

## Deliverables
- `report.md` + `report.pdf` (17 pp, project toolchain: friend-paper/.venv, Georgia CSS via build_pdf.py copied from the v3.1 folder).
- QUEUE.md items 12 (v4.1) and 13 (origins) registered.
- NOT emailed or posted — parent delivers (Muse mailbox route + both sites per the standing rule).
