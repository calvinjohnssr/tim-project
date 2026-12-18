# CDT-EFT — internal cross-check note (NOT a report; do not send)

**Purpose:** this chat ran an independent partial recomputation of CDT-EFT before the
stand-down arrived (Dec 17, 2026, ~19:35 CST). The operative fact-check is the main
chat's report — `~/workspace/tim-project/cdt-eft/report.md` (22 claims: 6 hold, 7 partly,
4 don't, 5 can't verify), SENT to Tim at Calvin's tap, 19:33 CST. This note only
compares numbers. **Verdict of the comparison: agreement on every load-bearing claim.
No Rule 20 correction is triggered.**

Working files: `recompute.py` / `recompute-output.txt` in this folder (project datasets:
DESI DR2 BAO Table IV 13 pts; RSD set and S₈ trio from Algorithm v2 / D2).

## ΛCDM BAO anchor (the headline claim)

| Evaluation (r_d = 147.09 Mpc frozen unless stated) | Sent report | This cross-check | Match |
|---|---|---|---|
| Ω_m = 0.2930 (paper's gate value) | 120.25 | **120.25** | exact |
| Ω_m = 0.2930, r_d profiled | 10.78 @ r_d = 151.2 | **10.78 @ 151.2** | exact |
| Planck point, r_d frozen | 30.69 @ Ω_m = 0.315 | 33.89 @ Ω_m = 0.3134 (ω_b=0.02236, ω_c=0.1200, h=0.674) | same value to anchor choice (~3 units from the Ω_m 0.315 vs 0.3134 difference); same conclusion |
| Planck point, r_d profiled | 14.72 @ r_d→148.6 | 14.02 @ r_d = 148.8 | consistent |
| Ω_m = 0.30 | 80.47 ("76.75 ↔ unstated Ω_m ≈ 0.30") | not run; bracketed by my 0.2930→120.25 and 0.3134→33.89 curve | consistent |
| Paper's printed ΛCDM | 76.75 | 76.75 | — (the disputed input) |

Both computations agree on the load-bearing facts: (1) 76.75 is **not** the
Planck-anchored ΛCDM value (~31–34 at Planck's parameters); (2) at the paper's own
Ω_m = 0.2930 the frozen-anchor figure is 120.25; (3) the spread is an r_d-anchoring
artefact — the document's baseline has ω_m = 0.13310, whose self-consistent sound
horizon (Aubourg+15) is **149.60 Mpc**, not the frozen 147.09; the 1.7% ruler mismatch
against DESI's ~1% errors manufactures the χ². My additional rows: self-consistent r_d
at Ω_m = 0.2930 collapses ΛCDM to 26.20; the project's long-standing ΛCDM BAO figure
(≈14.6, Algorithm v1/v2, scale-fitted) sits in the same place as both profiled rows.

## Gate 5 (growth) arithmetic

| Quantity | Document | This cross-check |
|---|---|---|
| S₈ χ² at ΛCDM S₈ = 0.8136 | 4.45 | 4.44 |
| S₈ χ² at CDT S₈ = 0.7964 | 1.57 | 1.57 |
| ΛCDM RSD χ² | 1.53 | 1.53 (integrating the standard growth eq. at the document's own baseline: Ω_m = 0.2930, σ₈ = 0.8233 implied by its S₈ = 0.8136) |
| ΛCDM growth total | 5.98 | 5.97 |

Agreement: the growth-block arithmetic is internally honest; the dispute is the
baseline (their "ΛCDM" carries S₈ = 0.8136, a nonstandard anchor — the sent report's
claim #22; Planck's S₈ = 0.832 scores χ² = 15.89 on the same trio in my run, the D2
fiducial 0.8415 scores 25.20). Also consistent with the sent report's claims #8/#18:
at β̃ = 0.02 the printed G_eff/G − 1 is only 8.0×10⁻⁴ (1.7×10⁻³ at ψ = 1.46ψ_void), so
the printed growth equation cannot by itself move σ₈ by the claimed −2.1% — any such
move must come from the background solution the document does not supply.

## CDT-EFT's own numbers — an independent reason they don't reproduce

The sent report grades CDT's empirical numbers **can't verify** (no code, no ψ(a), no
physical units for ψ_void or α, ω_c omitted from the baseline). My integration of the
printed action — in the document's apparent normalisation (ψ in units of ψ_void,
densities in ρ_crit,0, V = V₀(ψ²−1)², ψ(a=10⁻³) = 1.46ψ_void, ψ′ = 0, coupling source
included) — supplies a concrete mechanism for that verdict:

- For every K ≡ (M_Pl/ψ_void)² ∈ {0.3, 1, 3, 10} and V₀ ∈ {0.1, 0.3, 0.552, 0.8, 1.5, 3.0},
  the field **rolls to its minimum and ρ_ψ(today) lands at 0.005–0.07** — one to two
  orders of magnitude below the 0.707 the scorecard needs. The printed potential has
  V(ψ_void) = 0 exactly, so a field that reaches its minimum early contributes nothing
  today; the displacement energy dissipates.
- Holding ρ_ψ(1) = 0.707 is possible only on the still-frozen branch, m_ψ ≲ H₀, which
  under this normalisation forces **K ≲ 0.075, i.e. ψ_void ≳ 3.7 M_Pl** — a
  super-Planckian vev that appears nowhere in the document. (The frozen branch's own
  χ² was not scored; the probe was stopped at the stand-down, and no claim is made
  for it either way.)
- Gate 1 corroboration: 0.7070 = 1 − 0.2930 = Ω_ψ(z = 0) exactly (sent report claim
  #17) — and on the frozen branch that is also what "min ρ_ψ" would have to be, since
  ρ_ψ is still decreasing today. The gate as printed shows no scan and no units.

## Other spot agreements

- **KG sign / symmetron structure:** my derivation from the action gives
  V_eff = V + (β/2)ρ_mψ² and density-restored symmetry at ψ = 0 with the printed sign
  (T^μ_μ = −ρ_m, −+++ signature) — same as sent report claim #4 (holds up).
- **Gate 4 arithmetic:** 2β̃²ψ_SS² at ψ_SS = 3.3×10⁻⁵ gives 8.71×10⁻¹³ vs the printed
  8.89×10⁻¹³ (exact at ψ_SS ≈ 3.33×10⁻⁵): the formula reproduces, the input ψ_SS is
  asserted — same as sent report claim #10 (partly).
- **AIC parameter count:** sent report claim #16 charges ξ_drag as scanned (Δk = 3,
  ΔAIC = +1.46). My read adds α̃ and ψ_ini as further calibration inputs; the
  direction is the same (the printed −0.54 uses the most favourable count).

## Bottom line

Independent recomputation from a second route lands on the sent report's numbers —
twice to the digit (120.25; 10.78 @ 151.2) — and on its verdicts. **Nothing in this
cross-check materially disagrees with the report Tim received.** The one addition this
chat contributes is the roll-down result above: a from-the-action reason, beyond
missing documentation, why CDT-EFT's printed numbers cannot come out of its printed
specification under any sub-Planckian reading of ψ_void.

*Filed Dec 17, 2026. Internal only.*
