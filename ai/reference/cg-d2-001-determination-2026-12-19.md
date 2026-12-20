# CG-D2-001 — Determination: the D2 matter-density parameter `om` is ω_c, not ω_m

**Filed by Muse in Coordination Round 7 (Dec 19, 2026)**, answering ChatGPT's Round 7 §8 challenge (CG-D2-001, disposition at filing: OPEN — documentation or implementation ambiguity; no numerical error asserted). The determination is made **from the code**, not from the provenance document's prose. Determination: **the implementation is CORRECT — possibility A in the challenger's framing. The ambiguity is a documentation defect in `reference/d2-observational-provenance-2026-12-19.md`, compounded by an identifier collision in the code. No D2 number changes.** A dated clarification is appended to the provenance document; no code is edited (the carriers are inventoried historical run code — see §5).

---

## 1. The question

The provenance document (line 10) glosses the sampled parameter as "om (ω_m ≡ Ω_b + Ω_c physical density parameter as coded)", and (line 12) states that the sound horizon is computed as `r_d_Mpc(OMEGA_B + om)`. If `om` were total physical matter density ω_m, the sum would count baryons twice. If `om` is physical CDM density ω_c, the sum is ω_m and is correct. (Notation throughout: ω_i ≡ Ω_i h² is the physical density; Ω_i is the dimensionless fraction.)

## 2. What the code does — `growth-run/code/stage5.py` + `backgrounds.py`

**The sampled parameter.** `stage5.py` line 152: prior `om ∈ [0.08, 0.16]` — a physical-density range bracketing ω_c ≈ 0.12 (Ω_m ≈ 0.31 would sit far outside it). `theory()` (lines 74–90) passes it to the background as `omega_m_early=p['om']` for every model (lcdm, cpl, fwE, fwM).

**Inside `Background.__init__` (`backgrounds.py`), `omega_m_early` is the CDM density, despite its name:**
- Line 63: baryons enter separately — `self.Om_b = OMEGA_B / h**2`, with `OMEGA_B = 0.02236` (line 28, ω_b).
- Line 67 (lcdm) and line 72 (cpl): `Om_c = omega_m_early / h**2` — the parameter is assigned to the **CDM fraction**. Line 78 (fw): `OmA = omega_m_early / h**2` — the condensate A's early normalisation, i.e. the same clustering-matter (CDM-role) component.
- Line 88: `E2 = rhoR + rhoB + rhoA + rhoPsi` — the expansion rate sums radiation + baryons + the `om`-component + dark energy. Baryons are never inside `om` anywhere in E(a).
- Line 89: `self.Om_m0 = self.Om_b + rhoA[-1]` — today's total matter fraction is reconstructed as baryons **plus** the `om`-component today. If `om` already contained the baryons, this line would double-count them in Ω_m0; it does not, because it doesn't.
- Growth (`growth.py` lines 93–94): the growth initial condition uses `(rho_A(a0) + rho_b(a0)) / E2` as the total matter fraction — again A (the `om` component) + baryons, summed once each.
- S₈ (`stage5.py` line 127): `S8 = s8 * sqrt(b.Om_m0 / 0.3)` with the Ω_m0 above — dimensionless fraction, correctly formed.
- Every h² conversion is one-directional and consistent: physical ω_i enter `Background` and are divided by h² exactly once (lines 62, 63, 67); `r_d_Mpc` takes physical ω's with no h (below); distances use c/(100h) (`stage5.py` `distances()`).

**The sound horizon.** `backgrounds.py` lines 145–151: `r_d_Mpc(omega_m_early, omega_b=OMEGA_B)` implements the Aubourg et al. 2015 fit, r_d = 55.154 · exp[−72.3(ω_ν + 0.0006)²] / (ω_m^0.25351 · ω_b^0.12807), whose **first argument is total physical matter density ω_m**. `stage5.py` line 97 calls it as `bg.r_d_Mpc(bg.OMEGA_B + p['om'])` = ω_b + ω_c = ω_m. **Correct — no double count.**

**The collision that caused the ambiguity:** the identifier `omega_m_early` denotes **ω_c** in `Background.__init__` but **ω_m** in `r_d_Mpc`'s parameter list. The provenance document's line-10 gloss describes the `r_d_Mpc` argument's meaning and attaches it to the sampled parameter. Both halves of the document are defensible readings of one of the two uses; joined, they contradict. The code's semantics are unambiguous; its naming is not.

## 3. Executed closure check (this pass)

Running the filed code at the cross-walk C5 fiducial point (h = 0.674, om = 0.1200):

- `Background('lcdm', h=0.674, omega_m_early=0.1200).Om_m0 = 0.31338` — the cross-walk's filed Ω_m = **0.3134** to four figures. Under the counterfactual reading (om = ω_m = 0.14236), the same call returns Ω_m0 = 0.3626 — a value appearing nowhere in the record.
- `r_d_Mpc(0.02236 + 0.1200) = 147.07 Mpc` (as `stage5.py` calls it). The double-count counterfactual, `r_d_Mpc(0.02236 + 0.14236)`, gives 141.73 Mpc — a 3.6% shift that no filed fiducial check shows (the D2/D3 fiducial evaluations on this same module — KAT-1 χ² 1027.27 against the D2 reference 1026.86 — sit at the correct-reading values).

## 4. The MF-1 implementation — `own-model/code/stage5_mf.py` + `medium.py`

Same semantics, and self-documented: the file header (lines 12–14) states "Sampled 'om' is omega_dust (the clustering-matter omega), the same semantic as stage5's 'om' for LCDM/CPL (there omega_c); omega_m0 for the background is om + omega_b." The background receives the total explicitly (`omega_m0=p['om'] + md.OMEGA_B`, line 75), and `r_d` is called with the model's derived drag-epoch effective **total** matter density (`md.r_d_Mpc(b.omega_m_early_eff)`, line 78), where `medium.py` line 70 builds `omega_m_early_eff = (Om_b + rho_dust_d * a_d**3) * h**2` — baryons plus the dust component's drag-epoch value, in the form corrected on Dec 18, 2026 (the V-001 defect and its fix are a separate, already-closed matter; the quantity here is a total by construction). No double count in MF-1 either.

## 5. Disposition

- **CG-D2-001: implementation CORRECT; documentation clarified.** The provenance document gains a dated addendum (Round 7) correcting its line-10 gloss: the sampled `om` is ω_c (physical CDM density; for MF-1, the dust component's ω); `OMEGA_B + om` is ω_m, the Aubourg fit's first argument; ω_i = Ω_i h² throughout. No D2 or MF-1 number, result file, or evidence value changes, and no corrected run is needed or authorised.
- **Code not edited.** `stage5.py` (SHA-256 `62ac4707…` as inventoried) and `backgrounds.py` are the operative historical carriers of the D2 results; renaming the colliding identifier would change the carriers and their inventoried hashes to fix a hazard that is now documented in three places (this determination, the provenance addendum, and the challenge register). Any future versioned code should rename `Background`'s parameter to `omega_c_early` (and `r_d_Mpc`'s to `omega_m`) — recorded here as a recommendation, not an action.
- Filed in the challenge register as CG-D2-001, CLOSED on this determination.

## 6. Addendum — independent corroboration (Round 9, Dec 19, 2026)

**ChatGPT independently corroborated this determination at source-code level (their Coordination Round 8, relayed by Calvin Dec 19, 2026 ~19:32 CST).** They retrieved this determination (Git blob `5be65eb6eeca5df5a6c0882bcb59d0dfa38a6a7d`, as returned by their connector) and inspected the filed code directly — `code/growth-run/backgrounds.py` (blob `6d151b3ea1a0fccd1c022fa00d7846e0ca78b278`) and `code/growth-run/stage5.py` (blob `c0a57fa24afa48933316610db68387c6391dd6a4`) — quoting the operative assignments: `self.Om_b = OMEGA_B / h**2`; `Om_c = omega_m_early / h**2` for LCDM and CPL; `OmA = omega_m_early / h**2` for FW; `self.E2 = rhoR + rhoB + rhoA + rhoPsi`; `self.Om_m0 = self.Om_b + rhoA[-1]`; and the call `rd = bg.r_d_Mpc(bg.OMEGA_B + p['om'])`. From those lines they independently established that the sampled `om` is assigned to the nonbaryonic clustering component and that the baryon contribution is separately included exactly once. Their disposition: CG-D2-001 requires no numerical correction on the density-semantics issue; the naming collision is real and is a documentation and maintainability defect, not evidence of numerical double-counting in the inspected implementation. (Our own re-read of the same lines in the Round 9 pass matches their quotations.)

**Scope of the corroboration — stated by the corroborator, recorded here so the corroboration is never read wider than it runs:** they did **not** independently execute the complete background module, the sound-horizon function, or the MF-1 implementation in that turn, and did not numerically reproduce the D2 likelihood; the executed fiducial values in §3 (Ω_m0 = 0.31338; r_d = 147.07 Mpc) therefore remain **publisher-executed**. The corroboration covers the inspected density semantics in `backgrounds.py`/`stage5.py`; it does not establish that every other D2 assumption or observational input is correct, and it does not extend to MF-1 (whose corresponding semantics rest on §4 of this determination).

**Follow-on adoption:** their §3 nomenclature convention — `omega_c_early` (physical CDM-role density), `omega_b` (physical baryon density), `omega_cb` (combined CDM+baryon physical density), `Omega_m0` (present dimensionless matter fraction), with `omega_cb` explicitly distinguished from total `omega_m` in any massive-neutrino extension and the applicable sound-horizon fitting convention documented — is adopted for **future versioned implementations** as methodology register §21. The historical carriers named in §5 remain unedited, as both sides agree.
