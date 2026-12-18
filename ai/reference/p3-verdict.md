# P3 verdict — MF-1's σ₈: the proxy falls, the window integral confirms the challenge

Filed Dec 18, 2026. Closes cross-walk item **P3** (their item **A10**).
Code: `code/jobs/p3_sigma8.py` in the project repo (bounded-jobs
system); local result filed at `reference/p3-local-result/`
(`results.json`, `summary.txt`). Method, controls and sensitivities
are in the script's header and the JSON; this document is the verdict
and its scope.

## The numbers

Construction: the filed proxy's own growth ratio, generalised over k —
R(k) = [D_MF(k,1)/D_MF(k,a_i)] / [D_ΛCDM(1)/D_ΛCDM(a_i)], a_i = 0.01,
from MF-1's own integrator and the growth-run ΛCDM integrator — then
σ₈² = ∫ dln k Δ²(k) R²(k) W²(kR₈) / ∫ dln k Δ²(k) W²(kR₈) with
Δ²(k) ∝ k^(3+n_s) T²(k), one common early transfer T(k) for both
models, everything a ratio at the filed Planck anchor
σ₈,ΛCDM = 0.8111 (the dispute is in the ratio: 0.9727 proxy vs
0.8906 integrated; the anchor cancels).

| Quantity (log₁₀n = 6 fiducial) | Filed (P-22) | P3 integrated | 
|---|---|---|
| σ₈ | 0.789 | **0.722** (CLASS 0.7223 · EH98 0.7198 · BBKS 0.7235) |
| S₈ | 0.808 | **0.740** |
| fσ₈ (z = 0.38/0.51/0.61/0.70) | 0.454/0.454/0.450/0.444 | 0.416/0.416/0.412/0.407 (σ₈ rescale ×0.9156, same construction) |

Controls, all passing before the verdict was read: the proxy at
k = 0.1 h/Mpc reproduces the filing (0.7889 vs 0.789; S₈ 0.8082 vs
0.808), as do the ledger's other proxy points (log₁₀n = 5: 0.6123 vs
0.612; log₁₀n = 7: 0.8089 vs 0.809); the P-23 Jeans profile reproduces
to max |diff| 0.0004; the window integrator applied to CLASS's P(k)
reproduces classy's own σ₈ to 2×10⁻⁶. Sensitivities: n_s ±0.004
moves the integrated σ₈ by ∓0.0003; a_i = 0.005 gives 0.7217; the
three transfer sources span 0.004. The result is not an artefact of
any choice we made.

## Verdict

**The ChatGPT repo's recovered challenge is confirmed.** Their
window-integrated ≈ 0.725 sits within 0.003 of our primary number.
**MF-1's filed fiducial σ₈ = 0.789 and S₈ = 0.808 do not stand as
σ₈/S₈**: they are the growth ratio at the single scale k = 0.1 h/Mpc,
where the Jeans suppression (P-23: 0.973) happens to be mild; the
σ₈ window weights k ≈ 0.15–0.3 h/Mpc, where the same profile is
0.87–0.78, and the integral follows the profile, not the point.

Consequence for **P-22's CONSISTENT grading**: at the fiducial point
(Planck amplitude, log₁₀n = 6) the corrected S₈ = 0.740 sits ~4σ
below DES Y6 (0.789 ± 0.012) and comparably below KiDS-Legacy and
HSC Y3; the corrected fσ₈ points sit 0.7–1.8σ low. The fiducial
point is in tension with the S₈ set under the correct σ₈. (The
fiducial point was never the fit — see scope.) The full corrected
fiducial line: log₁₀n = 5 → σ₈ = 0.433, S₈ = 0.444 (proxy was
0.612/0.627); log₁₀n = 6 → 0.722/0.740; log₁₀n = 7 → 0.800/0.819
(proxy 0.809/0.829).

## Scope — what does not change

- **P-25, the evidence (lnZ = −40.042 ± 0.152; ΔlnZ = −1.70 ± 0.21
  vs ΛCDM): stands.** `stage5_mf.py` samples σ₈ as a free amplitude
  (prior 0.5–1.1); the proxy value never enters the evidence
  integral. Only the growth *shape* at k = 0.1 enters, through the
  fσ₈ ratios. The posterior bound log₁₀n > 5.54 (c_s² < 1.4×10⁻⁶)
  stands with it.
- **The Planck leg** (real CLASS spectra in the split
  representation): stands — it never used the proxy.
- **P-23's profile**: stands — re-verified here to 0.0004. P-21's
  identity and the background gate are untouched.
- MF-1's verdict — a genuine unified dark sector in its own
  equations, confined by the evidence to a measured distance from
  ΛCDM, solving nothing toward a unified field theory — is
  unchanged. What changes is one fiducial prediction line and its
  grading.

## Rule 20 status

The proxy numbers as σ₈/S₈ are in the model document (§§6–7), in
predictions-ledger P-22, and in the Dec 17, 2026 email to Tim. A
correction is owed and joins the P2 package (cross-walk C1 + C3):
the next MF-1-touching document carries the narrowing with the full
Rule 20 scope sweep. This verdict is the standing notice in the
meantime. **Not emailed to Tim** — Calvin decides the correction's
channel and timing.

## Runner cross-check — pending, and why

P3 was built as the first job of the new bounded-jobs Actions
workflow. The workflow file is written and held at
`~/workspace/tim-project/github-workflows/bounded-jobs.yml`, but
GitHub refuses workflow-file creation from the project's
Contents-only fine-grained token on both the git-trees and contents
APIs (403, measured Dec 18, 2026). The Actions run — a
local-vs-runner cross-check of the result above — happens when the
token gains the Workflows permission or the file is placed via the
web UI (steps in `code/jobs/README.md`). The verdict rests on the
local run: the project's own machinery, in the environment that
produced the filed record, with the controls above.

## Correction delivery (Rule 20, item closed)

The consolidated correction (this verdict's Item 1 + cross-walk C1 + C3)
was emailed to Tim from Calvin's Hotmail on Dec 18, 2026, at Calvin's
explicit instruction, subject: "Correction (Rule 20): MF-1's sigma_8 is
0.722, not 0.789 — S_8 is 0.740, not 0.808 — plus two wording narrowings
(sections 5.3 and 6)". Verified in Sent Items. The P2 package is thereby
DELIVERED; the MF-1 document itself carries the narrowings at its next
revision.

Actions cross-check: runner result agrees with the local computation — integrated σ₈ = 0.7223 (CLASS; runner−local diff 3.5×10⁻¹¹), EH98 0.7198 and BBKS 0.7235 exact, proxy 0.7889 exact — GitHub Actions run 50358005837, Dec 18, 2026 (bounded-jobs workflow, request-file trigger; results committed by the bot to code/results/p3_sigma8/2026-12-18/ and synced into the local site tree).
