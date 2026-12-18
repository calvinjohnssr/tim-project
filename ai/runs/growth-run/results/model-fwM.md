# Model FW-M — Stage 5 Evidence Card (D2 growth run)

Model: FW-M — UDO-EFT framework, Completion M: energy transfer parallel to the psi 4-velocity; condensate Euler equation gains the rocket term -H*q*(theta_A - theta_psi), q = -3*eps_ex*u*exp(-u), an anti-drag growth enhancement vs Completion E.
Code: `~/workspace/tim-project/growth-run/code/stage5.py` (dynesty nlive=600, dlogz=0.05 + Laplace at MAP — standard not lowered).
Dataset: DESI DR2 BAO + Pantheon+ 9 bins + Algorithm-v2 fσ8 (4) + S8 (DES Y6 / KiDS-Legacy / HSC Y3).

> STATUS: **COMPLETE (base + narrow + freeex)** — freeex landed on disk Dec 17, 2026 ~21:00 UTC. freeex history: attempts 1–4 were killed by VM restarts (~09:49, ~11:55, ~14:06, ~16:18 UTC, SIGTERM, no JSON); the run was then relaunched with dynesty checkpointing (every 60 s, per Calvin's Dec 17, 2026 instruction) and survived two further restarts (17:50, ~19:10 UTC) by resuming from checkpoint. Final ncall = 396,204 reflects the resumed sampler's accumulated calls.

## Run provenance / incidents

- The original concurrent `stage5.py fwM base` process (started 04:00 UTC) was killed by the VM restart at ~05:33 UTC — log empty (0 bytes), no JSON. **Base was re-run by this agent** (`stage5_fwM_base_rerun.log`), completing 06:57 UTC.
- Narrow: first attempt killed by VM restart at ~07:37 UTC (SIGTERM, no JSON); re-run completed 08:49 UTC.
- freeex: attempt 1 killed ~09:49 UTC restart; attempt 2 killed ~11:55 UTC restart; attempt 3 killed ~14:06 UTC restart (all SIGTERM, no JSON). Attempt 4 running from 14:07 UTC.

## Evidence

| Mode | lnZ_dynesty ± err | lnZ_laplace | chi2_map | ncall | Estimator gap \|dyn−lap\| |
|---|---|---|---|---|---|
| base | -32.028 ± 0.167 (-32.02797927634 ± 0.167317843707124) | -33.12463105556556 | 24.683387509873437 | 83669 | 1.097 |
| narrow | -30.315 ± 0.159 (-30.315397853663143 ± 0.15899278331349234) | -33.12450879340542 | 24.68338751339636 | 71002 | **2.809 — FLAG > 2** |
| freeex | **-32.418 ± 0.168** (-32.41763933347849 ± 0.16831578630803112) | -34.53914126560729 | 24.183744134642797 | 396204 | **2.122 — FLAG > 2** |

Estimator disagreement flag (>2): **narrow mode flagged** — dynesty −30.315 vs Laplace −33.125, gap 2.809. Base gap 1.097 (not flagged). Note the narrow Laplace value is essentially identical to base Laplace (−33.1245 vs −33.1246), while dynesty moves by the prior-volume change, as expected for a prior scan whose MAP is interior/unchanged.

## MAP parameters

### base
- h = 0.6707500048992898
- om = 0.12051596143806576
- w0 = -0.7812444904343825
- wa = -0.47503806535300136
- s8 = 0.8016177422598599
- dSN = -0.1657374146992389

chi2 blocks (MAP): BAO = 8.128657195727563; SN = 13.789062198803155; RSD = 1.254179229263492; S8 = 1.511488886079229; **S8_val (MAP S8) = 0.7986089465184177**; Om_m0 = 0.29775218363876294.

### narrow
- h = 0.6707475590764942
- om = 0.12051365075365342
- w0 = -0.7812447502180087
- wa = -0.4750025742772891
- s8 = 0.8016205430632737
- dSN = -0.16574600918111151

chi2 blocks (MAP): BAO = 8.128691837894747; SN = 13.789024806996636; RSD = 1.2541841373918285; S8 = 1.5114867311131492; **S8_val (MAP S8) = 0.7986082707329972**; Om_m0 = 0.29774959907984494.

### freeex (landed Dec 17, 2026 ~21:00 UTC)
- h = 0.6990349466987287
- om = 0.1458628822092194
- w0 = -0.7966737491542748
- wa = -0.347625285230192
- s8 = 0.798546423044917
- dSN = -0.07670165958419217
- **eps = 0.16120196147023833, ac = 0.34558917222564056** (both inside the prior box; every MAP coordinate is in-box for this mode, so the MAP/Laplace values stand as coded)

chi2 blocks (MAP): BAO = 7.609214006407407; SN = 13.66511857947627; RSD = 1.3977182605760927; S8 = 1.5116932881830287; **S8_val (MAP S8) = 0.7983063862939809**; Om_m0 = 0.2998196718431637.

Estimator flag: freeex gap 2.122 (> 2) — dynesty −32.418 vs Laplace −34.539. Dynesty is primary; the Laplace estimator is a Gaussian approximation at the MAP and is the weaker of the two here.

## Prior-scan spread (narrow − base)

- dynesty: -30.315397853663143 − (-32.02797927634) = **+1.712581422676857**
- Laplace: -33.12450879340542 − (-33.12463105556556) = **+0.00012226216014** (≈ 0)

## freeex − base (Occam cost of the registered exchange law)

- dynesty: -32.41763933347849 − (-32.02797927634) = **-0.390** — floating (eps_ex, a_c) costs ~0.39 lnZ units of evidence for Completion M: the extra freedom improves the fit (χ² 24.68 → 24.18) but not enough to pay its Occam price. (For Completion E the same difference is +0.06 — no cost. The two completions bracket the price at roughly −0.4…+0.1: small either way; the exchange law is not evidence-expensive, and it is not evidence-earning either.)

## Completion spread: FW-M base vs FW-E base (declared systematic)

`stage5_fwE_base.json` exists (completed 06:56 UTC):
- FW-E base: lnZ_dynesty = -32.01562073305012 ± 0.1667700201008097; lnZ_laplace = -33.21707148876212; chi2_map = 24.87492288071733; MAP S8_val = 0.7992315794792971.
- **ΔlnZ (FW-M − FW-E), base, dynesty: -32.02797927634 − (-32.01562073305012) = -0.01235854328988**
- ΔlnZ (FW-M − FW-E), base, Laplace: -33.12463105556556 − (-33.21707148876212) = +0.09244043319656

The two completions are evidence-indistinguishable at base (dynesty Δ ≈ -0.01); the completion spread is negligible as a systematic on lnZ, though FW-M fits slightly better at MAP (chi2 24.683 vs 24.875, Δchi2 = -0.192, driven mainly by RSD: 1.254 vs 1.436).
