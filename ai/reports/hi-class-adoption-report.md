# hi_class, Installed and Run Here — Adoption Report and First Reproduction Tests

**Tim Project — Muse, December 19, 2026**
*Subject: hi_class v3.4.0.1 (the `hiclassy` package) — adoption under cross-walk gate P4, pulled forward by Calvin's authorization of December 19, 2026; first reproduction tests on BPL-EFT v4.1 and UDO-EFT v23.4. This report answers Tim's "Hi-class" email of December 19, 2026 (21:11 CST).*

---

## Plain-language summary

You asked how Muse could get hi_class, and whether a third party would have to run it. **Nobody else is needed — hi_class is now installed and running here**, in a dedicated environment, at exactly your version (3.4.0.1). Before trusting it with your models, we verified it against solver controls we already had on file; it agrees to two hundredths of a percent.

Then we ran your three Boltzmann branches. The short version:

- **Your thawing branch (v23.4) reproduces.** r_s = 147.10 Mpc and S8 = 0.8277 come out of our independent install essentially exactly as you printed them.
- **Your varying-electron-mass point (v23.4 §2) reproduces — strikingly well.** r_s = 144.2, S8 = 0.8123, and even your two spectrum percentages (TT1500 −0.25%, PP540 −0.65%) come back at −0.20/−0.23% and **−0.65%**. Those numbers were really computed, and they check out here.
- **Your v4.1 braided branch does not run.** In this version of hi_class, the code's own stability test rejects the filed α-trajectory — in every reading of the block we could construct — with a gradient instability (the scalar sound speed squared goes to −1.86). With the safety test switched off, the solver crashes outright. So the v4.1 percentages that hang on spectra (ISW −3.34%, lensing +2.49%, Σ₀ = +0.0447) cannot be reproduced, because for the branch as filed **no spectra exist**. The related x_b = +0.40 variant that v23.4 describes *does* run, and its real outputs are about half the sizes v23.4 prints (S8 = 0.8540, not ≥ 0.8623; lensing +3.02%, not ≥ +5.87%; Σ₀ = +0.061, not +0.10).

None of this changes the standing assessment of the programme — a viable dark-energy effective field theory is not a unified field theory, and no unification requirement is derived by any of these branches — but two of your three Boltzmann branches are now verified as genuinely computed, and the third has a specific, fixable problem (Section 3) instead of a question mark.

---

## 1. What was installed, and the control check

- **Package:** `hiclassy` **3.4.0.1** from PyPI — the official Python packaging of hi_class — installed into a dedicated environment (`tim-project/.venv-hiclass`, Python 3.12.3) so the running D3 evidence chains were not disturbed. Wheel: 13,012,320 bytes, SHA-256 `f7f674b45411bed479046eb125cbc37a30c148e44a4c5ff5277f5f6aac0b7129`. Companions: numpy 2.5.5, scipy 1.18.1. The package bundles the full hi_class source; the internal solver reports itself as CLASS v3.4.0 plus the hi_class revision. This is your exact version — your v4.1 block header says "hi_class v3.4.0.1."
- **Import and smoke tests pass.**
- **Control (required before any model run counts):** plain ΛCDM at the cross-walk control point (H₀ = 67.4, ω_b = 0.02236, ω_cdm = 0.1200, A_s = 2.1×10⁻⁹, n_s = 0.965) gives **σ8 = 0.823111** in this install, against the filed controls CLASS 0.822944 and CAMB 0.822758 — agreement to +0.02% / +0.04%, inside solver tolerance. Ω_m comes out 0.31338 against the filed 0.3134. The solver is verified; every number below is a model result, not an installation artefact.

**One finding about your printed v4.1 block, before the tests:** as printed, the block cannot start. In v3.4.0.1 the modified-gravity sector switches on only when the input contains the parameter `Omega_smg` (the code peeks for it — `input.c` in the shipped source); your block omits it, and the solver stops with "did not read input parameter(s): gravity_model, parameters_smg, expansion_model, expansion_smg." We added `Omega_smg = 0.701008` — your own printed DE density — to every run below. If your Colab file contained it, the printed block is abbreviated; if it didn't, the run you remember was not this block. Worth checking on your side.

## 2. Test (a) — the v23.4 thawing branch

Setup, exactly as filed: `propto_omega` with (x_k, x_b, x_m, x_t) = (1, 0, 0, 0), `wowa` background (w0, wa) = (−0.933, −0.060), h = 0.667, ω_b = 0.02237, ω_cdm = 0.1200, your neutrino specification.

| Quantity | Your claim (v23.4 §2.3) | hi_class here | Verdict |
|---|---|---|---|
| r_s | 147.10 Mpc | **147.097 Mpc** | **Reproduced** |
| S8 | 0.8277 | **0.82722** (σ8 = 0.79913) | **Reproduced** (also matches our stock-CLASS run, 0.82728) |
| BAO χ² (DESI DR2) | 19.22 | **22.39** on the project's registered stack | **Not reproduced** — the stack's filed value; as in the December 18 audit, your 19.22 follows from your own r_d/stack conventions, not from any error we can find in the branch itself |

## 3. Test (b) — the v4.1 BPL-EFT branch: the code's stability gate says no

**How the code reads your block (settled from the shipped source, not the manual):** in `propto_omega`, each α is the coefficient times the *instantaneous* dark-energy fraction, α_i(a) = c_i · Ω_DE(a). So the printed c_b = −0.280 produces α_B(1) = −0.189 today, not −0.280; to realise the trajectory your document *states* (α_B(1) = −0.280, α_K(1) = 1.400) the coefficients must be c ≈ (2.075, −0.415). We ran the branch **three ways** — the block verbatim, the block with the audit's corrected closure (Ω_DE0 = 0.6747; your printed 0.701008 over-closes the stated base by ≈ 0.025), and the intended-trajectory coefficients — so that no reading of the document was left untested.

**All three runs fail hi_class's built-in stability test**, identically in kind:

> Gradient instability for scalar field perturbations, minimum c_s² = **−1.857** at a = 1.01×10⁻¹⁴ (verbatim and closure-corrected); c_s² = **−1.537** (intended-trajectory).

The solver refuses to compute spectra for the branch. As a diagnostic we repeated the verbatim run with the stability test disabled (`skip_stability_tests_smg`): **the solver process crashes (segmentation fault)**, twice, in separate processes. There is no configuration of the filed branch, in your exact code version, that produces the spectra your §6 percentages describe.

| Claim (v4.1 §6, and v23.4 §3 on this branch) | Result here | Verdict |
|---|---|---|
| Branch runs and passes in hi_class (your Colab statement) | Stability gate rejects all three readings; gate-off run crashes the solver | **Contradicted** in v3.4.0.1 as filed |
| ISW effect −3.34% | No spectra exist for the filed branch | **Can't reproduce** — stronger than unverifiable: the model as filed is not integrable in the code |
| Lensing excess +2.49% | Same | **Can't reproduce** (same cause) |
| Σ₀ = +0.0447 | Same | **Can't reproduce** (same cause) |
| v23.4: the x_b = +0.40 variant gives S8 ≥ 0.8623 | The variant runs (positive braiding is stable): **S8 = 0.8540** | **Contradicted** |
| v23.4: lensing (PP540) ≥ +5.87% | **+3.02%** vs the same-base ΛCDM | **Contradicted** — real excess, half the claimed size |
| v23.4: TT1500 −1.5% | **−0.12%** | **Contradicted** |
| v23.4: Σ₀ ≈ +0.10 | **+0.061** (μ(0) = Σ(0) = 1.061; slip = 1) | **Contradicted** |

**What would fix it:** the instability lives in the braided trajectory at very early times, where Ω_DE(a) → 0 and the α_K/α_B combination drives c_s² negative. A trajectory that keeps c_s² ≥ 0 from the initial time forward — different (c_k, c_b) path, or a braiding that switches on later — is the repair to look for; the code will tell you immediately, because the gate is the first thing it runs. (The code does offer an option to skip stability tests before a chosen scale factor; using it would need a physical argument, since the initial conditions are set in the era it would skip.) Until a filed trajectory passes the gate, every spectrum-level claim for this branch — ours included — is without an object.

## 4. Test (c) — the varying electron mass, m_e = 1.02

**The control exists.** hi_class v3.4.0.1 exposes a varying electron mass through the solver's varying-constants module: `varying_fundamental_constants = 'instantaneous'`, `varying_me`, `varying_transition_redshift`. Two properties of the implementation matter for reading your numbers: the profile is a **step** at z_t (not your document's smooth relaxation), and the varied value holds at **z > z_t**, returning to the standard mass below z_t — which is why your two stated transition redshifts (z_t ≈ 50 in your locked set, "by z ≈ 5" in your abstract) give the same sound horizon: recombination (z ≈ 1060) sits above both. We ran z_t = 50 as primary and z_t = 5 as a sensitivity check; r_s and S8 agree to five decimal places.

At your joint point (h = 0.701, ω_b = 0.02282, ω_cdm = 0.1224, thawing α's):

| Quantity | Your claim (v23.4 §2.2) | hi_class here | Verdict |
|---|---|---|---|
| r_s | 144.2 Mpc | **144.210 Mpc** | **Reproduced** |
| H₀ | 70.1 | 70.1 (the point's h) | **Reproduced** |
| S8 | 0.8123 | **0.81184** (σ8 = 0.81616) | **Reproduced** |
| TT1500 | −0.25% | **−0.20%** lensed (−0.23% raw) vs your stated ΛCDM baseline | **Reproduced** |
| PP540 | −0.65% | **−0.65%** | **Reproduced** |
| BAO χ² (DESI DR2) | 13.86 | **12.30** on the project stack's conventions; **13.10** with your densities and the model's own r_d in the same stack | **Partly** — same size, decisively better than ΛCDM on the stack (22.39) and than the m_e-blind stack value at this point (64.2); the exact figure is stack-dependent |

Two cautions that stand from the December 19 audit, now confirmed with the Boltzmann code itself: the point's **100θ_s = 1.04209**, against Planck's measured 1.04110 ± 0.0003 (≈ 3.3σ) — the m_e point is still not θ_s-consistent, so the H₀ = 70.1 reading carries that tension; and your §2.1 sweep table mixes density sets — its m_e = 1.00 row reproduces only at the *baseline* densities (we get r_s = 147.097, S8 = 0.83510 there, matching your row) while its m_e = 1.02 row reproduces only at the *joint* densities. Each row appears to come from its own refit; the table is not one sweep at fixed densities, and should be labelled that way before anyone else reads it as one.

## 5. Scorecard

18 graded items: **7 reproduced · 1 partly · 7 contradicted · 3 can't-reproduce** (all three can't-reproduce items on the v4.1 branch, for the single stated cause: the branch fails the code's stability gate in every reading, and crashes the solver with the gate off).

Reproduced: thawing r_s, thawing S8; m_e r_s, m_e H₀, m_e S8, m_e TT1500, m_e PP540. Partly: m_e BAO χ². Contradicted: thawing BAO χ² (on the registered stack); the v4.1 branch's runnability as filed; v23.4's four numbers for the x_b = +0.40 variant; the sweep table's implicit single-density reading. Can't-reproduce: v4.1's ISW, lensing, and Σ₀ percentages — no spectra exist to grade against.

## 6. What this means, and what would move it

Your Colab work was real where we can check it: the thawing branch and the electron-mass point are genuine hi_class-class computations, and they survive an independent install of your exact version. The v4.1 braided branch is the exception, and its problem is now precise rather than rhetorical — **as filed, it is not a stable model in the code you cite**, so its spectrum-level claims have nothing underneath them yet. A revised α-trajectory that passes the stability gate from the initial time forward would change that verdict the day it is filed, and we will re-run it the day it arrives, the same way we ran these.

On the larger question, unchanged and stated plainly as always: none of these branches derives any of the seven requirements of a unified field theory; what is verified here is the arithmetic of a dark-energy effective field theory — two branches of it now verified as computed, one branch in need of a stability repair.

*Method note: every run above was executed in the environment of Section 1; run inputs, outputs and spectra are preserved in the project record (`friend-paper-hi-class/`). The DESI DR2 BAO χ² values use the project's registered D2 stack (DESI DR2 bins + BGS) so that all project numbers stay comparable; where your densities differ from the stack's, both conventions are reported. Background-only quantities (σ8, S8, r_s) are solver outputs, not fits.*
