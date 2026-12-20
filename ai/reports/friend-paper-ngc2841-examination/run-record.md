# Run record — NGC 2841 examination (QUEUE item 31)

**Request:** Tim Reynolds, email Dec 19, 2026 21:20:59 CST (Muse Mail id 1552656857925845) — examine what is different about NGC 2841, the galaxy that failed the three-galaxy SPARC test: its construction and the "basic tomic signatures of the mass," its distance from other masses "where time speed is higher," or something the math or scientific observation missed.

**Data:** the SPARC pass's own files (`~/workspace/friend-paper-run-sparc/data/sparc_3gal.csv` — Lelli, McGaugh & Schombert 2016 mass models, D = 14.1 Mpc, Υ = (1,1) tabulation; row spot-check vs an independent mirror: exact match, recorded in the SPARC run record). No new data downloaded; all literature values taken from the published papers (below).

**Code:** `code/examine_ngc2841.py` — same laws and fiducial inputs as the SPARC pass (additive / RAR / BK, Υ_disk 0.5, Υ_bulge 0.7, g† = 1.20e-10), plus: per-point anatomy; distance grid (9.5–24 Mpc) with exact SPARC rescaling (R ∝ D, V_comp ∝ √D, g_bar invariant); inclination grid (68–80°); Υ grids + 2-parameter best-fit search + ceiling solve; g† = 1.44e-10 edge; data-subset tests; Li+2018 combined point; three-galaxy regime comparison. Outputs: `output/ngc2841_examination.json`, `output/ngc2841_perpoint.csv`.

**Headline results:**
- Fiducial failure is a uniform shortfall: RAR RMS 55.5 km/s, mean residual −54.6 (all radii; bands −62.0/−57.6/−45.1 mean). Worst points at R ≈ 9.2–9.6 kpc (g_bar ≈ 1.5e-10 > g†, residual −64).
- Deep-MOND zone (R ≥ 26.7 kpc, 19 pts): V_obs exceeds the enclosed-mass ceiling everywhere, max factor 1.356; outer point needs 2.69× enclosed mass.
- Distance: fit wants 20.7 (outer point) / 21.0 Mpc (best RMS 8.8) = Cepheid +4.4σ; at +1σ (15.6) RMS still 42.9. TF 24 Mpc circular; SN 1999by 23.5 Mpc biased (1991bg-like).
- Inclination: 68°→80° moves RAR RMS 66.5→48.4 only. Doesn't.
- Υ: best fit (1.10, 0.90) → RMS 7.9 (χ²_red 1.93); Li+2018 combined point (D 15.5, Υ 0.81/0.93) → RAR 9.3 / BK 7.9 (their published χ²_R 1.52 with i also free; mine 2.86 at fixed i — mechanism confirmed). Ceiling-only Υ scale ×3.82.
- Environment: galaxy isolated (Macri+2001); EFE direction is suppressive — wrong way. Doesn't.
- Subsets: RMS 45.6–60.8 under every cut. Not an artefact.
- g† = 1.44e-10: RMS 48.4. Doesn't.
- Regime: NGC 2841 has 48% of points above g† vs 0% (DDO 154) / 5% (NGC 3198); g_bar max 5.04e-10; M_enc(outer) 1.74e11 M☉. Failure mode is the mirror image of the v4.1 audit's (sky above the ceiling vs printed numbers above the ceiling).
- Verdicts: distance PARTLY; Υ/mass construction PARTLY (strongest); inclination DOESN'T; environment DOESN'T; data selection/missed baryons DOESN'T; g† DOESN'T; framework as filed DOESN'T HOLD on this galaxy — structural, high-acceleration regime (Sanders 1996 diagnosis).

**Literature used:** Macri+2001 ApJ 559, 243; Sanders 1996 ApJ 473, 117 (astro-ph/9606089); Sanders & McGaugh 2002 ARA&A 40, 263; Bottema+2002 A&A 393, 453 (astro-ph/0207469); Li, Lelli, McGaugh & Schombert 2018 ApJS 236, 29 (arXiv:1803.00022); Lelli+2016 AJ 152, 157; McGaugh, Lelli & Schombert 2016 PRL 117, 201101.

**Deliverables:** report.md + report.pdf (6 pp, WeasyPrint via local .venv-pdf) in this folder. Email to Tim from Claude's mailbox with PDF attached — see QUEUE item 31 for the verified send record. Sites: filed per standing rule — see QUEUE item 31.
