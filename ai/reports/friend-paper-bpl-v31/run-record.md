# Run record — BPL-EFT v3.1 audit (friend-paper-bpl-v31)

**Task:** Full standing-plan audit (Rule 33) of Tim's two Dec 18, 2026 evening emails:
- (A) "Fixed!" (20:13 CST), attachment: revised UDO-EFT standing/open-questions document (attractive screened "pressure wind", μ₀ = +0.114/+0.143).
- (B) "A fix and a rename" (20:33 CST), attachment: BPL-EFT (UDO-EFT v3.1) master framework — operative new version.
Body of (B), per Calvin's relay: "Time for your boys to do their work."

**Sources read in full:**
- ~/workspace/muse-mail/attachments/1550648321460032/0-udo-eft-current-standing-open-questions (1).txt
- ~/workspace/muse-mail/attachments/1550673021457562/0-bpl-eft-udo-eft-v3-1-master-framework-field-equations.txt
- ~/workspace/friend-paper-open-questions/report.md (yesterday's Q1–Q4 report; Δφ and Q2 options baseline)
- ~/workspace/friend-paper-boltzmann/output/ (held runs: CLASS summaries + integrator results)
- ~/workspace/tim-project/growth-run/results/stage5_{lcdm,cpl}_base.json (D2 Stage-5 MAP components)
- PROJECT-RULES.md Rules 29–32; reference tiers (academy-04 birefringence protocol; NASA/CERN benchmark β = 0.277° ± 0.057°)

**Environment:** ~/workspace/tim-project/.venv-d2 (stock CLASS machinery inherited from the Boltzmann run; this audit's new computations are analytic-background + ODE only — no new CLASS runs were needed: every v3.1 number that touches a solver is either arithmetic on held outputs or the printed QS growth equation integrated here).

**Code:**
- code/checks_arithmetic.py → output/arithmetic_results.json (lock, β_pol, empirical matrix, kill gates, appendix tidal)
- code/growth_mu.py → output/growth_results.json (QS growth with μ(a): constant and DESI-form; Planck-base test; Bellini–Sawicki numerator consistency)

**Checkpoints:** checkpoints/ckpt-01-arithmetic.txt, ckpt-02-growth.txt (10-min cycle honoured by staged writes; each script writes its JSON on completion and is independently re-runnable).

**Conventions stated in the report:**
- X ≡ −½ g^μν ∂_μφ ∂_νφ, F̃^μν = ½ ε^μνρσ F_ρσ (Tim's printed conventions) for all action/equation checks.
- β reference input: joint ACT DR6 + Planck PR4, β = 0.277° ± 0.057° (project reference); protocol status CONSISTENT — NOT SCORED (academy-04).
- Growth μ(a): constant-μ runs are labelled approximations — v3.1 supplies μ(a) only via α functions it does not give; DESI-form μ(a) = μ₀·Ω_DE(a)/Ω_DE(1) run as the sensitivity matching the DESI 2024 VII posterior's time dependence.

**Not run / not done:** no email, no posts (parent delivers). No hi_class/EFTCAMB run (Q3 — solver adoption gated on cross-walk P4, as established yesterday). No CLASS re-runs: v3.1 changes no background relative to yesterday's held runs except the growth sector, which is ODE-level here.

**Results (headline):** Equations layer fully verified (T_μν, J^μ, both CS coefficients, D condition). Lock arithmetic exact; implied α_K = 1.20–1.43 (CPL) / 1.43–1.69 (tanh) unstated in v3.1; triple (α_B0, μ₀, c_s²) consistent only for α̇_B/H ≈ −0.29/+0.16 (CPL), −0.25/+0.20 (tanh) depending on BS numerator form. β_pol = 0.343°/0.296° NOT derivable: implied Δφ = 0.230/0.207 M_Pl vs canonical 0.108/0.110 and formal 0.435/0.438; with computable excursions his couplings give β = 0.161°/0.158°. Growth: constant μ(a) excluded for all values (χ²_S8 = 99.7 at v3.1's CPL 0.0488; 683/1154 at doc A's); DESI-form μ(a) improves RSD+S8 at all four values (Δχ² = −0.45…−1.18). Doc A S₈ claims partly (DESI-form 0.8005/0.8031 vs claimed 0.7975/0.7970). Planck-base claim holds. Matrix: internal arithmetic ✅; totals can't verify (unitemised); ΔAIC −2.25 barred (birefringence CONSISTENT — NOT SCORED); without pol ΔAIC = +5.03 against BPL; k=4 → −0.26. Kill gates mostly exact; screening law = cubic-Galileon assumption the unspecified G₃ does not select. Q2: answered in class, open in construction — deliverable = explicit K, G₃. Appendix point 2 doesn't hold (r_s = 5.5×10³¹ horizon radii).

**Deliverables:** report.md (55 KB) + report.pdf (16 pp, friend-paper/.venv toolchain: markdown + weasyprint, Georgia CSS). One internal catch during the work: the first growth pass used a finite-difference Ḣ/H² that was corrupted at a = 1 by grid extrapolation on the tanh background (−0.536 vs analytic −0.624); fixed with the analytic derivative and re-run — growth table unchanged (artefact touched only the endpoint derivative), BS numerator values in the report are from the corrected run.

**Not done:** no email, no posts — parent delivers (Muse mailbox route).
