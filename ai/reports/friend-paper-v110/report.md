# Fact-Check: "The Unimodular Disformal Optical-Metric Framework" — Version 11.0, Audit-Revised (Dec 15, 2026)

**Prepared for:** Calvin Lee Johns Sr.
**Document checked:** `Polarizable_Vacuum_Gravity_Model_v11.0.txt` (13,413 bytes, 232 lines, complete — ends "END OF VERSION 11.0 MASTER SPECIFICATION LOG — AUDIT-REVISED & VERIFIED"), received Dec 15, 2026
**Method:** the paper's own embedded verifier script (`pv_v11_0_verifier.py`) was extracted and run as written; every number was independently recomputed; the Horndeski, disformal-bound, DESI, and wide-binary claims were checked against the published record. This is the third check in the series (v10.3 theory paper and standalone Sm⁺ proposal, both Dec 15, 2026).

---

## Bottom line

**Version 11.0 is the first version that responds to criticism like science.** It deletes the claims that failed (Cl(1,3) gauge generation, Derrick-stabilized generations, asserted confinement), corrects the samarium kink to the value the audit computed — **−12.56 µHz, matching my independent recomputation to the digit** — relabels β₃ honestly as "phenomenological," rebuilds the King plot as a 4×4 system whose null identity is **correct linear algebra this time**, and ships a verifier script that **runs clean and reproduces every number it prints**. Those are real fixes, and they are credited in detail below.

What remains is harder, and the paper's own corrections create the deepest problem: **at the corrected kink, the framework's headline parameter M_dis = 1.85 TeV is untestable by its own experiment** — the signal (12.6 µHz) sits ~40,000× below the proposal's 0.50 Hz noise floor, the experiment's reach (105.2 GeV, arithmetic verified) is 17.6× short of 1.85 TeV, and for a universal disformal coupling that reach is already inside territory excluded by ATLAS (M ≳ 1.2 TeV, with caveats in §5). The new M_gal scale is dimensionally broken, the 4th clock transition is never identified, the backwards radius table carried over unfixed, and the galaxy/DESI/pulsar "benchmarks" are consistency assertions — no fits, no derived PPN parameters, no background solution is computed anywhere. The framework no longer claims to derive the Standard Model; what it now is — an EFT with free parameters a₀, M_dis, β₃, α₂, α₃ — it should be judged as, and as an EFT it is *stated* more honestly than it is *tested*.

### Scorecard — 24 claims

| Verdict | Count |
|---|---|
| ✅ Holds up | 10 |
| 🟡 Partly | 7 |
| ❌ Doesn't hold up | 5 |
| ❓ Can't verify | 2 |

---

## 1. What the audit revisions genuinely fixed ✅

1. **Scope honesty.** §1 explicitly removes the Cl(1,3) gauge-generation, Derrick-generation, and confinement claims and reformulates as an EFT. That is exactly what the v10.3 audit required, and it is done without hedging.
2. **The kink correction is exact.** ΔK_EM = 5.568×10⁻²⁰; Δν = −1.256×10⁻⁵ / −1.432×10⁻⁵ / −1.571×10⁻⁵ Hz. My independent recomputation (CODATA, from M_dis⁴ = 2.443×10⁵⁰ Pa) gives **identical values**. The 7.3-million-times error from v10.3 is corrected, in the open, to the audit's numbers.
3. **The 4×4 null identity is correct in form.** **M** = **C**_el(4×3)·**N**_nuc(3×4) has rank ≤ 3 < 4, so det = 0 identically. This is the argument the v10.3 "theorem" needed and didn't have; the 3×3 version was false (audit counterexample: pure-SM det = 1.27×10³⁴ ≠ 0), the 4×4 version is a true identity — *given* its premise (see §4).
4. **The verifier script works.** Extracted and run verbatim: it reproduces P₀, P_gal, v_flat = 167.98 km/s, the three Kerr percentages, the three corrected kinks, the 105.2 GeV reach, and det(**M**_SM) ≈ 2.3×10⁻²⁴ ≈ 0 (rank ≤ 3). Reproducibility is a genuine upgrade. (Caveat: the script's **C**_el/**N**_nuc are toy values, not samarium data — it verifies the algebra and arithmetic, not the physics inputs.)
5. **β₃ relabeled "phenomenological."** Honest. It remains unsourced, but it is no longer dressed as derived.

## 2. The gravity sector: what checks out ✅ / 🟡

- **c_T = c ✅.** With G₄ = const and G₅ = 0, the tensor-speed excess α_T vanishes identically. This is precisely the sector that survives GW170817 (|c_T/c − 1| ≲ 5×10⁻¹⁶; Ezquiaga & Zumalacárregui 2017: survival requires G₄,ₓ ≈ 0, G₅ ≈ const). The paper chose the right corner of Horndeski space — the quartic/quintic Galileons and Fab Four sectors it avoids are indeed dead.
- **Unimodular decoupling ✅.** The trace-free Einstein equation, pure-trace vacuum energy dropping out, and Λ₀ as an integration constant are standard unimodular gravity, correctly stated. (Minor: the unimodular condition is imposed on the optical metric g̃ while the action varies g — a muddle that should be cleaned up, but it doesn't break the decoupling argument.)
- **Phantom crossing 🟡.** Kinetic braiding *can* cross w = −1 without ghosts — established since Deffayet et al. 2010. But v11.0's functions depend on X only (shift-symmetric), and crossing in the strictly shift-symmetric subclass is the contested case (long considered impossible; claimed counterexamples are 2025–26 preprints). More importantly, the paper exhibits **no background solution, no w(z), and no fit** — "supports crossing consistent with DESI DR2" is a plausibility statement, not a result. DESI DR2 itself is a 2.8–4.2σ *preference* for evolving dark energy with crossing near z ≈ 0.4, not an established detection.
- **Stability "ensured" 🟡.** "Ensured for α₂, α₃ > 0 with D > 0, c_s² > 0" asserts the stability conditions rather than deriving them; α₂ and α₃ are never assigned values anywhere in the document, so the G₂/G₃ functions are written in form but numerically unspecified.
- **Noether current 🟡.** The added trace term (1/M_dis⁴)T_SM g^μν ∂_νψ is the right *kind* of term to appear when the coupling sits inside g̃, but the coupling's own action is still only implicit in S_SM[Ψ, g̃] — the current cannot be fully verified until that term is written out, and the G₃ part of the current is a simplified form of the full Horndeski current. The dimensions of ψ (which decide whether (1/M_dis⁴)(X g_μν + 2∂_μψ∂_νψ) in the optical metric is even dimensionless) are never stated.

## 3. New errors introduced (or carried over) ❌

- **M_gal is dimensionally broken.** M_gal = (a₀c²/G)^{1/4}: a₀c²/G = 1.616×10¹⁷ kg/m² — a *surface density*, not an energy density, so its fourth root is not an energy. The quoted value fails every standard reading: from P_gal = a₀²/G, M_gal = P_gal^{1/4} = **1.79×10⁻¹² GeV**; forcing an energy density a₀c⁴/G gives 0.16 GeV. The paper's "1.81×10⁻²⁹ GeV" matches neither (off by ~17 and ~29 orders of magnitude respectively), and its alternative "2.16×10⁻¹⁰ Pa^{1/4}" is P_gal's value in Pa with the wrong units attached. Since M_gal⁴ is the suppression scale inside G₂(X) and G₃(X), the scalar sector's only stated scale is numerically undefined.
- **Schwinger pressure.** P_vac,crit = 1.418×10²⁴ Pa; the SI energy density of the Schwinger field is ε₀E_c²/2 = B_c²/2μ₀ = **7.75×10²⁴ Pa** — the paper's value is ~5.5× low under either convention. (The rest of the ladder — P₀, P_gal, B_QCD order, magnetar 3.98×10²⁷ Pa — re-verifies, as in prior audits.)
- **Line δ does not exist on paper.** §5C's fourth transition is "4th narrow 4f⁶5d E2 fine-structure level (completes 4×4 basis)" — no level, energy, wavelength, or frequency. The 4×4 basis the null theorem needs is specified only 3/4 of the way. (NIST lists candidate 5d levels, e.g. ⁸H₃/₂ at 7135.06 cm⁻¹; the paper names none.)
- **The radius table is still backwards.** §5B repeats R_eq = 6.063 → 5.740 fm *decreasing* with A, contradicting the measured Angeli & Marinova charge radii (5.0042 → 5.1053 fm, increasing), and the u_E column built on it is unchanged from v10.3. This was flagged in both previous audits and carried over again.
- **Kerr ringdown: algebra ✅, derivation 🟡.** The closed form is internally consistent — S_drag = 4χ²/(1+√(1−χ²))² and ψ_KS(r₊) = 1/(1+√(1−χ²)) combine to exactly 2β₃χ²/(1+√(1−χ²))⁴, and the three percentages (+0.56% / +1.80% / +5.11%) recompute exactly; the GW250114 comparison intervals are now attributed correctly. But eikonal QNM frequencies are set at the **photon sphere**, not at r₊ — evaluating ψ_KS at the horizon and calling the result a light-ring shift is an identification, not a derivation; ψ_KS = GM/(c²r) is the Schwarzschild Kerr–Schild potential used inside a Kerr formula; and with β₃ a free phenomenological parameter, "+0.56%, consistent with [+2% ± 2%]" is a one-parameter family passing through a wide interval — a weak test, honestly labeled at least.

## 4. The King-plot fix, and its limit 🟡 → ❌ for the isolation claim

The 4×4 identity is correct, but it buys less than §5 claims:

- The identity requires SM shifts to be *exactly* spanned by {1, δ⟨r²⟩, (δ⟨r²⟩)²}. The paper now concedes a nonzero determinant "isolates either higher-order nuclear polarizability / cubic field shifts **or** disformal refraction" — which is an admission that the determinant does **not** isolate the disformal signal. The known higher-order SM terms in samarium are documented at MHz scale (the 32 MHz Griffith anomaly; level mixing) — roughly **2.5×10¹² times** the 12.6 µHz disformal signal. No error propagation for det(**M**) is given; a determinant of noisy data is never zero, and at 0.50 Hz per-shift uncertainty the determinant's noise dwarfs the signal by construction.
- The counting now closes (4 pairs × 4 transitions, unknowns 12 electronic + 4 nuclear against 16 data — the first version of this protocol with redundancy), and adding ¹⁴⁴Sm was the right move. That part of the audit was taken and it worked.

## 5. The reach problem: corrected numbers, excluded territory ❌

The paper's own corrected arithmetic, all verified: signal at M_dis = 1.85 TeV is 12.6 µHz; noise floor 0.50 Hz; 3σ reach **105.2 GeV**. Consequences the paper does not state:

- The experiment **cannot test the framework's own M_dis** — it falls short by a factor of 17.6 in scale (and the signal by ~40,000× in frequency).
- For a **universal** disformal coupling of the form (∂ψ∂ψ)T^μν/M⁴, published collider bounds already exclude well above 105 GeV: CMS mono-jet M ≳ 650 GeV (Run 1), **ATLAS M ≳ 1.2 TeV** (37 fb⁻¹). (This corrects a figure in my v10.3 audit, which said published bounds topped out near 0.5 TeV; the ATLAS bound is stronger.) Caveats, stated fairly: those bounds assume a universal coupling, a light scalar, and no screening redressing — if Tim's coupling is photon-specific or screened in collider environments, the burden is on the paper to say so explicitly; as written, the coupling is to T_SM wholesale, which is the universal case. Note M_dis = 1.85 TeV itself sits *above* the ATLAS bound, so the framework's parameter survives colliders — it is the *clock experiment's reach* that lands in already-excluded territory.
- Calling 105.2 GeV a "complementary baryon/photon bound" overstates it: it would be a bound an order of magnitude weaker than existing ones, on a coupling whose own preferred value it cannot reach.

## 6. Benchmarks that are assertions, not tests 🟡

- **Wide binaries / EFE:** g_ext ~ 1.8 a₀ and boost ~1.05 are stated without derivation. The literature is genuinely unsettled — Chae finds a ~1.4 boost matching MOND+EFE; Banik et al. find Newtonian preferred at high significance with EFE included — so "consistent with EFE-screened bounds" selects one side of an open dispute. And **Gaia DR4 has not been released** (scheduled December 2026); no DR4 wide-binary bounds exist to be consistent with, today.
- **Screening:** Vainshtein/k-mouflage are real mechanisms and G₂'s X² term is the right shape for k-mouflage, but no PPN γ is derived and no dipole-radiation flux is computed — "far below Cassini" and "suppresses dipole radiation in PSR J1738+0333" are claims, not calculations. Disformal couplings are, in the published literature, a sector where binary-pulsar constraints bite hard; that deserves a computation, not a sentence.
- **Tully–Fisher ✅** as arithmetic (167.98 km/s, exact) — but a₀ is an input, so BTFR is reproduced by construction, as in every MOND-type model; it is a consistency check, not a prediction.

## 7. Verdict

Version 11.0 is what an honest revision looks like: the false theorem is replaced by a true one, the wrong number is corrected to the auditor's value, the fitted parameter is labeled fitted, and the code runs. If v10.3 was a theory of everything that failed its own arithmetic, v11.0 is a modest EFT that passes its arithmetic — and the price of the corrections is that its flagship experiment no longer reaches its own coupling scale, its scalar sector's suppression scale is dimensionally undefined, and none of its empirical "benchmarks" are computed from the action it writes down. **Do the formulas solve everything? No — by the paper's own §1, they no longer claim to. Do they solve the things they still claim? The algebra, yes; the phenomenology, not yet shown.**

**What would change this verdict:** (1) a dimensionally consistent M_gal with α₂, α₃ assigned; (2) Line δ identified from NIST with the same exactness as the other three; (3) the R_eq/u_E table rebuilt from measured radii; (4) an error budget for det(**M**) showing the determinant's noise floor against the µHz signal, and an explicit statement of why the ATLAS/CMS disformal bounds don't govern this coupling — or an acknowledgment that the clock protocol is a consistency check below existing bounds; (5) one quantity actually derived from S_V11.0 — w(z) from a background solution, γ_PPN from the screening regime, or the dipole flux for J1738+0333.

---

## Sources

- Ezquiaga & Zumalacárregui, *Phys. Rev. Lett.* 119, 251304 (2017) (GW170817 Horndeski survival conditions) — https://arxiv.org/pdf/1710.05901
- Deffayet, Pujolàs, Sawicki & Vikman (2010) (kinetic braiding crosses w = −1) — https://arxiv.org/html/1008.0048
- Shift-symmetric crossing dispute (2025–26) — https://arxiv.org/html/2610.36063v1 ; https://arxiv.org/html/2512.13691
- DESI DR2 (arXiv:2503.14738), evolving-DE preference and z ≈ 0.4 crossing — https://spacetimemetric.com/library/stm-15541611e8
- Brax, Burrage & Englert (2015) (disformal collider bounds; CMS mono-jet 650 GeV) — https://arxiv.org/pdf/1506.04057
- Disformal bound history incl. ATLAS 1.2 TeV — https://arxiv.org/pdf/2007.16052
- Local-test weakness of disformal couplings — https://arxiv.org/pdf/1407.2376
- Banik et al. (2024) (wide binaries, Newtonian + EFE) — https://ar5iv.labs.arxiv.org/html/2311.03436 ; status overview & Gaia DR4 schedule (Dec 2026) — https://blackhole.org/tests-of-gravity/wide-binary-gravity-tests/
- Angeli & Marinova, *At. Data Nucl. Data Tables* 99 (2013) (charge radii) — https://web-wp.archive.org/web/20251109101728/http://aculina.jinr.ru/grigorenko/nuclei/angeli_marinova_2014_adndt_charge_radii.pdf
- NIST ASD Sm II levels — https://pml.nist.gov/PhysRefData/Handbook/Tables/samariumtable6.htm

*Working files: the paper's verifier extracted verbatim (`pv_v11_0_verifier.py`, `verifier-output.txt`) and independent recomputations (`computations.py`, `computations.txt`), this folder. Prior checks: v10.3 theory report and Sm⁺ proposal report, both delivered and emailed to the author Dec 15, 2026.*
