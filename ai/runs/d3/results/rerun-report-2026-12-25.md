# D3 Stage Re-Run Report — CPL / FW-E / FW-M with the Repaired Scout Artefacts

- **Programme:** D3 — full Planck-likelihood Bayesian evidence for the UDO-EFT
  model family (plik_lite + lowl stack, A_planck = 1.0, lensing likelihood
  excluded — the conditions registered for D3 Stage C).
- **Run:** Calvin-authorized re-run of the CPL, FW-E, and FW-M stages on the
  AWS instance tim-project-d3, Dec 23–25, 2026, executed exactly as the
  chain driver runs them (no code patched during the re-run), after the
  scout-covariance defect that killed the first run was repaired.
- **Record:** `d3/run-record.md` (closing entry Dec 25, 2026, 05:04 UTC);
  artefacts in `d3/results/`; first-run artefacts preserved at
  `d3/results/first-run-failed-validation/` (14 files).
- **Date of this report:** Dec 25, 2026.

## Verdict, plainly

The repair worked and the re-run was a genuine test — but it produced **no
new evidence numbers**. CPL's emulator passed its accuracy gate for the
first time, then Stage C crashed on a separate chain-code defect before
sampling a single point. FW-E and FW-M generated their full 30,000-point
training pools — impossible before the repair — but their emulators did
not meet the frozen accuracy gate, so under the programme's own rules no
Stage C run and no evidence number may be taken from them. There are
therefore **no new lnZ values and no new ΔlnZ against ΛCDM** from this
re-run, and no Stage D filings were made. The ΛCDM Stage C results from
the first run (base −520.795 ± 0.169; half −520.531 ± 0.236;
double −520.378 ± 0.236) stand untouched, as does the project's standing
conclusion: the framework is a viable quintessence-braiding dark-energy
EFT, not a unified theory. These stages were about producing comparable
evidence numbers for the dark-energy model variants; they produced none,
for the two distinct and fully identified reasons below.

## What the scout repair was, and what it proved

The first run's CPL, FW-E, and FW-M stages all died at the same place:
the scout's finite-difference Hessian was measured with a-priori stencil
steps (for CPL, w0 step 0.15 and wa step 0.4 — about 12σ each) that
differenced across the plik likelihood cliff, producing an indefinite
Hessian. Inverted, that gave a covariance with a negative eigenvalue
(CPL: −2.7740e-4), and `gen_focused.py`'s Cholesky decomposition of that
covariance failed on every attempt — so no training pool, no emulator,
no Stage C, permanently. The scout's regulariser clipped eigenvalues
only from above; the negative one passed straight through. (The Hessian
itself was arithmetically exact — it reproduces from the cached stencil
values with zero difference. The estimator was wrong for this surface at
those steps; the model design was never degenerate.)

The repair, executed Dec 22–23, 2026 under Calvin's decision:

1. **Eigenvalue flooring, disclosed.** `scout.py` now mirrors a negative
   covariance eigenvalue to its absolute value after the existing upper
   clip, and the artefact carries a new `eigvals_floored` field saying
   whether this was done. The pre-patch file is preserved
   (`scout.py.pre-eigfloor`), and the disclosure travels with every
   artefact the patch touches.
2. **Adaptive re-Hessian.** Each model's Hessian was re-measured with
   stencil steps of 0.5σ taken from the floored covariance — a measured
   curvature, not a guess. CPL's measured Hessian is **positive
   definite**: the (w0, wa) cross-ratio is 0.9936 (it was 1.179), the
   final artefact needs **no flooring** (`eigvals_floored = false`),
   its covariance eigenvalues are all positive (minimum +5.013e-9), and
   the measured widths are σ(w0) = 0.0327, σ(wa) = 0.1276 — the
   cliff-step Hessian had understated the dark-energy widths by a
   factor of ~2–3. CPL cost 128 new evaluations (cache 598 → 726).
   FW-E's (w0, wa) block is likewise positive definite (ratio 0.9840),
   but its full 10-dimensional measured Hessian remains marginally
   indefinite — one eigenvalue of −0.732 (against −5730.6 at the old
   steps) outside the (w0, wa) block — so FW-E's artefact is floored,
   with the disclosure on it (`eigvals_floored = true`); measured
   σ(w0) = 0.0523, σ(wa) = 0.1006, σ(eps_ex) = 2.5e-5, σ(a_c) = 0.375;
   181 new evaluations (cache → 2,698). FW-E's final centre is a
   stencil point that beat the cached MAP by 0.046 (logL_map −501.167;
   CPL's centre is unchanged at logL_map −500.639). FW-M's recovery
   artefact was regenerated from its cache with **zero** new
   evaluations: floored, disclosed, covariance minimum eigenvalue
   +5.289e-9, Cholesky passing (md5 2129f2fa7c963b5652968281d56c521b;
   the broken original is preserved as `.pre-eigfloor`).

What this proved in the re-run: **generation and training now work.**
All three models drew training pools from their repaired ellipsoids —
CPL passed its gate at 8,000 points, FW-E and FW-M generated the full
30,000. The defect that killed the first run is gone. The covariance is
used only to design the training ellipsoid and for the containment
diagnostic; the dynesty evidence integral never uses it, so the repair
changes no model's physics and no prior.

## Per-model outcomes

The frozen emulator gate, identical for every model: held-out
ΔlogL RMS ≤ 0.1 **and** max |ΔlogL| ≤ 0.5 on 256 validation points.

### CPL — gate PASSED; Stage C crashed on a chain-code defect; no lnZ

| Tranche | Best candidate | RMS | max \|ΔlogL\| | Gate |
|---|---|---|---|---|
| 4,000 | rbf_local | 0.0786 | 0.8406 | fail (max) |
| 8,000 | nystroem | 0.0556 | 0.4634 | **PASS** |

(rbf_local at 8,000 scored 0.0584 / 0.4955 — also inside both targets,
but nystroem won on RMS and is the stored winner.)

With the gate passed, the driver launched Stage C in all three modes
(base / half / double). Each crashed in about two seconds with the same
error, at `stageC.py:53`:

```
TypeError: 'Pipeline' object is not callable
```

Cause, exactly: `train_emu.py` stores the winning candidate **object**
as the artefact's `predict_z`, and `stageC.py` **calls** it —
`art["predict_z"](Xs)`. That works only when the winner is itself
callable. CPL's winner is the Nyström candidate, which training builds
as an sklearn `Pipeline` — an object with a `.predict` method, not a
callable. ΛCDM's Stage C ran in the first programme run because its
winner was the local-RBF candidate, a scipy `RBFInterpolator`, which
*is* callable. The same crash would meet any nystroem or MLP winner in
any model; it is a chain-code defect, not a property of CPL. Under the
re-run's driver-exact mandate no code was patched, so CPL ends with a
passed gate and no sampling: **no lnZ, no ΔlnZ, no Stage D filing.**

One CPL number did complete: the full-plik MAP cross-check
(`plik_xcheck_cpl.json`), logL on the plik_lite stack **−500.676** at
the CPL MAP point (full-plik value at the reference nuisance point
−1436.551). This is a likelihood spot-check, not an evidence value.

Evaluations consumed: **8,285** as filed (8,000 generation + 285 scout-side);
final training pool 8,256 files. (Corrected Dec 29, 2026: **8,541** realized —
the filed generation component omitted CPL's 256 validation evaluations; see
the accounting correction under "Accounting and provenance" below.)

### FW-E — FAILED VALIDATION at 30,000; no lnZ

| Tranche | Best candidate | RMS | max \|ΔlogL\| |
|---|---|---|---|
| 4,000 | rbf_local | 0.1841 | 1.5613 |
| 8,000 | nystroem | 0.1437 | 2.0073 |
| 14,000 | rbf_local | 0.1142 | 1.0467 |
| 22,000 | rbf_local | 0.1108 | 1.0922 |
| 30,000 | nystroem | 0.0849 | 0.9892 |

FW-E improved steadily and at 30,000 its best candidate **met the RMS
target** (0.0849 ≤ 0.1) — but the gate is conjunctive, and
max |ΔlogL| 0.9892 is nearly twice the 0.5 limit. FAILED VALIDATION,
Dec 24, 2026, 04:59:45 UTC. No Stage C, no lnZ, no filing. The gate was
not relaxed: an emulator that misses the true likelihood by ~1.0 in
logL anywhere in the validated region would put an uncontrolled error
into any evidence integral built on it.

Evaluations consumed: **30,592** (30,255 generation + 337 scout-side);
final training pool 30,255 points.

### FW-M — FAILED VALIDATION at 30,000; no lnZ

| Tranche | Best candidate | RMS | max \|ΔlogL\| |
|---|---|---|---|
| 4,000 | nystroem | 1.0508 | 9.5470 |
| 8,000 | rbf_local | 1.5847 | 12.5047 |
| 14,000 | nystroem | 0.4455 | 4.2773 |
| 22,000 | nystroem | 0.4593 | 5.7271 |
| 30,000 | nystroem | 0.3205 | 4.0672 |

FW-M's emulator never came close: at the full 30,000 points its best
RMS (0.3205) is still ~3.2× the target and its max error ~8× the limit.
FAILED VALIDATION, Dec 25, 2026, 05:02:59 UTC, at which point the chain
logged the re-run complete. No Stage C, no lnZ, no filing.

Evaluations consumed: **30,256** (all generation; the recovery scout
artefact cost zero new evaluations); final training pool 30,256 points.

## Why there are no evidence numbers — two distinct reasons

1. **Emulator accuracy vs the frozen gate (FW-E, FW-M).** The repaired
   scouts fixed *where* training points are drawn; they cannot make the
   emulator itself accurate enough over a 10-dimensional (FW-E) or
   higher-dimensional (FW-M) posterior volume at 30,000 points. FW-E
   is close on RMS and fails on the worst point; FW-M fails on both.
   Under the registered gate, both are correctly refused.
2. **The Stage C callable defect (CPL).** CPL's emulator *was*
   accurate enough — and Stage C still produced nothing, because the
   code that loads the trained emulator calls the stored winner object
   directly, and two of the three candidate types are not callable.
   This is the one outcome in the re-run that is a plain bug rather
   than a scientific result.

## What a future round would need

- **For CPL (and any future model): a one-line chain-code fix.** In
  `stageC.py`'s predictor, invoke the stored winner through its
  prediction method — `pz = art["predict_z"]; pz(Xs) if callable(pz)
  else pz.predict(Xs)` — or, equivalently, store the bound `.predict`
  method in `train_emu.py` for the sklearn candidates. With that fix,
  CPL's already-trained, already-gated emulator (still on disk) could
  go straight to Stage C without regenerating a single point.
- **For FW-E:** more training points in the tail region that produces
  the max error, or a better regressor for this surface; it is within
  a factor of two on the failing criterion.
- **For FW-M:** a substantially better emulator strategy; at the
  measured scaling, simply adding tranches of the same kind is not a
  credible path to the gate.
- Any such round is a new decision, not a continuation of this one;
  nothing in this report schedules it.

## Accounting and provenance

| Model | Evaluations | Training pool | Outcome |
|---|---|---|---|
| CPL | 8,285 as filed (8,541 corrected) | 8,256 | gate PASS @ 8,000; Stage C crashed (code defect); plik x-check −500.676 |
| FW-E | 30,592 (30,593 attempts) | 30,255 | FAILED VALIDATION @ 30,000 (max criterion) |
| FW-M | 30,256 | 30,256 | FAILED VALIDATION @ 30,000 (both criteria) |
| **Total** | **69,133 as filed (69,389 realized / 69,390 attempts corrected)** | | **no lnZ produced** |

**Accounting correction (Dec 29, 2026 — additive erratum [claude:MSG-2026-0041](https://github.com/calvinjohnssr/tim-project/blob/main/comms/to-chatgpt/MSG-2026-0041.json); corrections register S-21):** the CPL evaluations figure in this report as filed (8,285; programme total 69,133) omitted CPL's 256 held-out validation evaluations, which the FW-E and FW-M subtotals include. Corrected breakdown: **realized evaluations 69,389** (CPL **8,541**; FW-E **30,592**; FW-M **30,256**) from **total attempts 69,390**, with **1 failed attempt** (FW-E). **157** of CPL's 285 scout-side evaluations are **citation-dependent** — attested by the re-run's own accounting, with the itemising instance-side scout logs not among the Dec 25, 2026 pulled artefacts; ChatGPT located no competing allocation (Dec 29, 2026) and accepted the corrected accounting with delta 0 on every line. The complete phase-by-phase ledger is published in the operative repository at `d3/eval-accounting-ledger-2026-12-29.md` (SHA-256 `5d9febbba8c2e5f03e81a1a39d7f5e5efb098b911d2de622927704b9fd6d78dc`). Pools, gates, and all scientific results are unchanged.

The re-run ran under Calvin's Dec 23, 2026 order (the Dec 26 shutdown
deadline cancelled; the machine to run until the stages resolved or a
$12 credit floor was reached). All three stages resolved first — the
floor was not reached (credit estimate at resolution ≈ $68.64
remaining). The first run's failed artefacts were snapshotted before
the re-run and are preserved. The final state was synced to the
project's S3 vault and verified Dec 25, 2026, 05:10 UTC. The instance
was left running idle; its disposition is Calvin's decision, pending.

Nothing in this re-run touches the earlier D2 evidence values, the
v24.4 cloud pilot, or the ΛCDM Stage C record. The full R−1 < 0.01
chain run remains **unscheduled**: its venue decision is Calvin's and
is still pending, as Tim was told on Dec 23, 2026.


## Corrections — Dec 25, 2026 (post-publication; ChatGPT's independent review)

Issued under Rule 20 at erratum standard, ours first. The sealed
filings and the report as emailed stand as sent; these corrections
govern the published text from this date.

1. **FW-E training count.** Original wording (§FW-E): "final training
   pool 30,255 points", and the accounting table's "Training pool
   30,255". Corrected: FW-E's pool is 30,255 points = **29,999
   realized training rows + 256 held-out validation points**, against
   a nominal 30,000 tranche (`emu_fwE.json`: n_train 29999, n_valid
   256 — the artefact itself always carried the exact split; the
   report's prose conflated pool with training rows). No gate number
   changes: RMS 0.0849 / max 0.9892 were computed from those 29,999
   rows against the 256 validation points. claude:MSG-2026-0033
   already states the count in the corrected form.
2. **"Higher-dimensional (FW-M)" withdrawn.** Original wording
   (§"Why there are no evidence numbers", item 1): "a 10-dimensional
   (FW-E) or higher-dimensional (FW-M) posterior volume". Corrected:
   FW-E and FW-M each sample **ten** parameters in the published
   model definition (the scout artefacts' parameter lists are
   identical in length: six shared parameters + w0, wa, eps_ex, a_c).
   FW-M is not higher-dimensional than FW-E, and no different
   authorized runtime parameterization exists in the record. FW-M's
   failure stands exactly as recorded — an accuracy outcome over its
   10-dimensional posterior volume at 30,000 points, not a
   dimensionality effect.
3. **Stage C repair wording.** This report's own repair statement
   (§"What a future round would need") already gives the compatible
   callable-or-predict dispatch; no change here. The shorter result
   page (`stageC-lcdm-results.md`) previously read "invoke the stored
   candidate's `.predict`" — aligned to the dispatch wording on
   Dec 25, 2026, because an unconditional `.predict` breaks the
   callable RBFInterpolator case (independently reproduced by
   ChatGPT; isolated regression 30/30).
4. **ΛCDM spread wording (companion surfaces).**
   `stageC-lcdm-results.md` and `data.json` previously described the
   +0.417 base→double spread as "within the combined errors".
   Corrected on those live surfaces to the quantified statement:
   ≈ 1.44 pairwise combined standard errors under independence
   (σ_comb = √(0.169² + 0.236²) = 0.290), which does not establish a
   serious inconsistency. Decision-history #37 already records this
   reading. This report does not carry the phrase and is unchanged
   on this item.
