# D3 Stage A — Pilot Report (ΛCDM)

**Date:** Dec 17, 2026. **Design:** `../design.md` §5. **Registered
predictions:** `../predictions-ledger.md` (D3-P1…P3, scored in §6 below).

## 0. Verdict first

**NO-GO — for the route exactly as designed.** The design (§4–§5) trains
per-model emulators on a flat Latin-hypercube over the full prior box and
requires evidence-grade accuracy (|ΔlogL| ≲ 0.1 RMS) across that volume.
Measured on this machine, the emulator error at N = 256 is ΔlogL RMS ≈
1228 over the box, and the measured 128→256 scaling (exponent −0.43)
extrapolates to **N ≈ 10¹² points per model** to reach 0.1 — at the
measured 3.4 s/point that is ~10⁵ CPU-years. The route as frozen is not
expensive; it is impossible. Per the brief and design §5 step 5, Stage A
stops here: the measured costing and the feasible alternatives are filed
in §5 for the parent's decision. **No alternative is adopted, and no
likelihood is downgraded, by this report.**

The deeper pass's ~125 CPU-hour estimate is not thereby "wrong" — §5
shows it corresponds to a *different training design* (posterior-focused,
the actual CONNECT/CosmoPower practice) than the flat-box design D3
froze. Closing that gap is a design change, and design changes are the
parent's call, not the pilot's.

## 1. CLASS per-point cost (measured)

320/320 pilot points computed (256 train + 64 test, LHS, seed 20261217;
`training/pilot_lcdm/`, per-point wall times in `manifest.json`):

| statistic | wall s/point |
|---|---|
| median | **3.41** |
| mean | 3.42 |
| min / max | 2.59 / 5.44 |
| total for 320 points | 18.3 CPU-min |

Settings: plik-grade (output tCl,pCl,lCl; lensing; halofit;
l_max_scalars = 2500), stock classy in venv-d2, on the shared VM under
its normal background load. **At 3.41 s/point, 125 CPU-hours buys
≈ 1.3 × 10⁵ CLASS points in total** (≈ 2.6 × 10⁴ per model if spread
over five) — the scale the deeper-pass estimate implicitly assumed.

## 2. Emulator accuracy (measured)

Pipeline per design §4: D_ℓ (TT/TE/EE, ℓ = 2–2500) → per-ℓ
standardisation → PCA → sklearn MLP (256,256) on standardised
parameters. Metric (a): ΔlogL under plik_lite + lowl.TT + lowl.EE,
emulator C_ℓ vs true C_ℓ at the same parameters, identical FixedCl
cobaya harness (`code/fixedcl.py`, `code/pilot_emu.py`).

**Harness validation:** FixedCl serving the *true* spectra reproduces
the classy-theory cobaya logL to |Δ| ≤ 0.07 at three held-out points
(logL range −1925…−25549). The harness is sound; the numbers below are
emulator error, not harness error.

| training N | PCA components | ΔlogL RMS (all 64 test) | ΔlogL max |
|---|---|---|---|
| 128 | 35 | 1649 | 5532 |
| 256 | 36 | **1228** | 4625 |

Scaling 128→256: RMS ratio 0.745 → power-law exponent **−0.43**.

**Error decomposition** (`code/pilot_diag.py`,
`results/pilot_diag.json`) — this is where the failure lives:

| error source | ΔlogL RMS, all test | ΔlogL RMS, near-peak subset* |
|---|---|---|
| PCA truncation alone (36 comps) | 5.20 | **0.248** |
| PCA + MLP (full pipeline, N = 256) | 1228 | 144 |

\* Test points with logL_true within 500 of the best test point
(best = −823; only 4 of 64 LHS test points qualify — the pilot box is
so wide that almost all test points are deep-tail, logL_true down to
−30228).

Two conclusions, both measured:
1. **The representation is nearly adequate; the regression is not.**
   PCA at 36 components already achieves ΔlogL RMS 0.25 near the peak.
   The sklearn MLP's parameter→coefficient regression is the entire
   failure — two-plus orders of magnitude at N = 256, near the peak as
   well as in the tails.
2. **Brute force does not fix it.** At the measured exponent, full-box
   RMS 0.1 needs ~10¹² points (§0). Even the near-peak subset (144 at
   N = 256) would need ~10¹⁰ points at the same scaling. The binding
   constraint is the training *design* (flat, wide, sparse), not a
   small multiple of more points.

## 3. Likelihood per-call costs (measured)

Theory held fixed; sampled inputs jittered every call to force genuine
likelihood recomputation (two caching traps were found and fixed first —
see §7). Stack: high-ℓ + lowl.TT + lowl.EE, cobaya, plc_3.0 data
(`results/likelihood_timing.json`):

| stack | median s/call | min s/call |
|---|---|---|
| plik_lite (nuisance-marginalised) | **0.0017** | 0.0016 |
| full plik via clipy (47 nuisance at shipped defaults) | **0.124** | 0.089 |

Ratio ≈ **73×**. Full-plik logL at the fiducial with shipped-default
nuisances: −1465.7 (plik_lite stack total at the same point: −513.4,
of which plik_lite proper is −303.6 — different normalisations, not
comparable as fits).

**Stage C sampling cost implied** (dynesty at D2-proven settings;
~10⁵–10⁶ likelihood calls/model is the realistic range for 7–12
sampled parameters): with a perfect emulator, plik_lite ≈ 0.05–0.5
CPU-h/model of likelihood time; full plik ≈ 3.4–34 CPU-h/model.
Likelihood cost is therefore **not** the blocker for a plik_lite Stage
C, and is a real but secondary cost for full plik. The blocker is
training (§2).

## 4. What the pilot did not measure

- FW-E per-point cost (fork call + per-point w(a) table regeneration) —
  Stage B item, still unmeasured; will exceed the ΛCDM 3.41 s.
- FW-M fork extension (design §3) — not attempted; remains D3's largest
  engineering risk under any design.
- MF-1 per-point cost (table generation from (n, ρ_*, ρ_d,0)) —
  unmeasured.
- Emulator accuracy for non-ΛCDM parameter dimensions (8–10 params for
  FW/MF-1 vs 6 here) — worse per point at fixed N, by curse of
  dimensionality; the ΛCDM pilot is the *optimistic* case.

## 5. Costing summary and labelled alternatives (NOT adopted)

**As designed (flat wide-box, full-box |ΔlogL| ≲ 0.1):** ~10¹²
points/model → **infeasible at any budget this machine will ever
have.** NO-GO.

Labelled alternatives for the parent's decision:

- **Alt A — posterior-focused training (the literature-standard
  design).** Two-stage: a scout stage locates the Planck posterior
  (D2's compressed results + published Planck covariance give the
  address), then training concentrates in a ~5σ ellipsoid around the
  peak, with the evidence-grade criterion applied *where the posterior
  mass is* and tail behaviour controlled by prior-boundary checks.
  Measured support: near-peak PCA error is already 0.25 at N = 256;
  the literature (CONNECT, CosmoPower) reaches ≲0.1 near-peak with
  10⁴–10⁵ focused points. Costed from measured numbers: ~3 × 10⁴
  points/model × 3.41 s ≈ 28 CPU-h/model → **~140 CPU-hours for five
  models** (framework models somewhat more per point, unmeasured),
  plus Stage C at plik_lite ≈ negligible likelihood cost (full plik
  adds 3–34 CPU-h/model if insisted on). Total ≈ the deeper-pass
  ~125 CPU-hour figure — which is now understood to have been an
  Alt-A estimate all along. **This is a design change** (training
  distribution + accuracy criterion both change) and requires the
  parent's explicit adoption; it also weakens the P8 "cover the prior
  volume" reading, which must be re-frozen in the ledger if adopted.
- **Alt B — plik_lite stack for Stage C** (with Alt A or any design):
  measured 73× cheaper per call; every product labelled
  "nuisance-marginalised plik (plik_lite)" per design §2. Removes the
  secondary cost, not the blocker.
- **Alt C — direct CLASS + dynesty, no emulator:** ~10⁵ theory calls
  × 3.41 s ≈ 95 CPU-h/model at the low-call end — infeasible for five
  models; ~weeks for one. Not recommended.
- **Alt D — external/batch compute** for training-set generation
  (the D2 verdict memo's named remainder route): removes the local
  CPU wall; costing depends on the external resource, not measurable
  from here.

## 6. Registered predictions — scored

- **D3-P1 (CLASS per-point cost 2–10 s median): CONFIRMED.**
  Measured median 3.41 s. The prediction's second clause also lands:
  at this cost, 125 CPU-hours ≈ 1.3 × 10⁵ points total, so the
  deeper-pass route estimate cannot have assumed full-box
  evidence-grade training at 10⁵+ points/model — it assumed a
  focused design (Alt A) or an optimistic per-point cost.
- **D3-P2 (emulator accuracy at N = 256: RMS 1–10; exponent in
  [−1, −0.4]; evidence-grade N in 10⁴–10⁵/model): FAILED.**
  Measured RMS 1228 — two orders above the predicted band. The
  exponent clause alone survives (−0.43, at the shallow edge of the
  band), and it is the exponent that kills the N clause: full-box
  extrapolation gives ~10¹² points/model, not 10⁴–10⁵. (The
  literature's 10⁴–10⁵ figure is a posterior-focused number; the
  prediction applied it to the frozen flat-box design, and as
  registered against that design it fails.)
- **D3-P3 (full plik ≥ 0.5 s/call, ≥ 30× plik_lite, ≥ 15 CPU-h/model
  likelihood time): FAILED as registered, with surviving clauses.**
  Measured median 0.124 s/call — the ≥ 0.5 s headline is wrong by
  ~4×. The ratio clause survives (73× ≥ 30×), and the cost conclusion
  survives only at the high-call end (10⁶ calls → ~34 CPU-h/model;
  10⁵ calls → ~3.4 CPU-h/model, below the predicted ≥ 15). Net:
  full plik is a secondary cost, not the dominant one the prediction
  claimed; training cost dominates everything.

## 7. Incidents and traps (for the Stage B record)

1. **Driver bug (held-phase code):** pilot_gen.py's CLASS `output`
   was `"tCl,lCl"`; this classy build's `lensed_cl()` then omits
   ee/te (KeyError on point 0). Fixed to `"tCl,pCl,lCl"`. Design §3's
   recipe text inherits the correction wherever raw classy is used.
2. **Units trap:** raw `classy.lensed_cl()` returns C_ℓ in **K²**;
   cobaya likelihoods consume FIRAS μK². Conversion factor
   (2.7255 × 10⁶)² = 7.4283 × 10¹², verified numerically against
   cobaya's classy wrapper at the fiducial (ratio at ℓ = 100:
   7.4283 × 10¹²). Any Stage B training pipeline must apply it at
   load; an unconverted spectrum yields logL ≈ −2 × 10⁵ at the
   fiducial with no error raised.
3. **plik ℓ-range:** plik requires spectra to ℓ = 2508; CLASS pilot
   spectra stop at 2500. The FixedCl harness pads by constant
   extrapolation, identically for true and emulator spectra
   (common-mode in ΔlogL). Stage B emulators should be trained on
   spectra generated to ℓ ≥ 2508 to remove the pad entirely.
4. **cobaya caching traps (timing):** parameters declared as fixed
   values are constants — loglikes() inputs for them are ignored and
   repeats are cache hits (~25 μs, logL frozen). Identical sampled
   inputs are likewise cached. All filed timings use sampled,
   per-call-jittered inputs; the naive numbers (25 μs) are artefacts
   and are not used anywhere in this report.
5. **VM restart at pilot point 294/320:** the generation process was
   killed by a runtime restart; per-point disk saves meant zero work
   lost — the driver resumed and completed the remaining 25 points.
   The checkpoint discipline worked exactly as designed.

## 8. Stage A deliverables on disk

- `training/pilot_lcdm/` — 320 points + manifest (per-point walls).
- `results/pilot_emu.json` — emulator metrics (N = 128, 256) +
  harness validation.
- `results/pilot_diag.json` — error decomposition (PCA vs MLP,
  near-peak subsets).
- `results/likelihood_timing.json` — per-call costs, both stacks.
- `code/pilot_gen.py`, `code/pilot_emu.py`, `code/pilot_diag.py`,
  `code/pilot_like_timing.py`, `code/fixedcl.py`.

**Stage A is complete. The run STOPs here per the brief's NO-GO
instruction, awaiting the parent's decision on §5's alternatives.**
