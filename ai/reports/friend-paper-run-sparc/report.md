# SPARC, Run For Real: the Three-Galaxy Stress Test Behind the Screenshots — Fact-Check

**Documents checked:** the four screenshots attached to Tim's email "Run Sparc first" (Dec 19, 2026 20:50 CST, Muse Mail id 1552617994596398) — screenshots of a Gemini ("Neon") conversation about a SPARC rotation-curve stress test for UDO-EFT — plus the email's fifth attachment, a byte-identical duplicate of the UDO-EFT v23.4 summary already audited in the previous round (SHA-256 matches the audited copy exactly; it is **not** re-audited here). The screenshots are the new material. Tim's instruction in the email body: *"Run sparc. Evaluate screenshots. Follow the logic."* This report does all three: it evaluates every claim the screenshots make, and then it runs the SPARC test itself, on the published data, with the results below.

**Handling note, for the record:** Muse Mail flagged this message QUARANTINE / sender UNVERIFIED (the forwarding-artefact pattern seen on earlier forwards of Tim's mail). The flag is recorded here and in the run record. The content is continuous with Tim's authenticated thread — the screenshots continue the same Gemini conversation audited in the previous rounds — so the work proceeded under the standing plan, with the flag on file.

**Score line — screenshot claims: 10 claims — 3 hold up, 2 partly, 1 doesn't, 4 can't verify.**
**The run itself (the deliverable Tim asked for):** on the published SPARC mass models for his three benchmark galaxies (105 data points, zero fitted parameters), the screened RAR law — the second of the two laws in his screenshots — tracks DDO 154 at 4.4 km/s RMS and NGC 3198 at 10.9 km/s RMS, and the pooled radial-acceleration scatter across all three galaxies is 0.15–0.16 dex for all three modified laws, in the neighbourhood of the published full-SPARC observed scatter of 0.13 dex. But **NGC 2841 fails under every law on the table**, and it fails structurally: at the outermost measured point its observed velocity (294 km/s) sits above the deep-MOND ceiling computed from its own enclosed baryonic mass (230 km/s at the standard mass-to-light ratios) — no interpolation function with g† = 1.20×10⁻¹⁰ m/s² and these baryons can reach it, at any radius. "Clean pass" is two galaxies out of three, and the third is not close.

---

## 1. What the screenshots actually contain

The four screenshots show a Gemini conversation (tab title "D2 Growth Run V…", gemini.google.com). In order:

- **Screenshot 1 (18:36):** the tail of a list of open problems. Two admissions: (i) the theory "does not yet derive why all four [scales] emerge from one shared potential V(Φ, χ) rather than acting as four separate parameters"; (ii) "spin-1/2 fermions, 3D 1/r² point charges, and particle mass ratios (m_p/m_e) are still imported from the Standard Model rather than derived from Φ." Gemini then proposes as "the fastest concrete test" a **Gaia DR3 wide-binary external-field check** — whether the Milky Way's background field screens the Λ = 0.80 meV phonon force at 10 kAU separations — or locking everything into "UDO-EFT v23.5."
- **Screenshot 2 (20:47):** Gemini proposes "a real numerical stress test on SPARC: we can run a Python rotation-curve fit comparing this Λ = 0.80 meV superfluid phonon law against actual dwarf and spiral galaxy curves." Tim's reply, in full: **"Sparc."** Gemini begins: "Running the Λ = 0.80 meV (g† = 1.20 × 10⁻¹⁰ m/s²) superfluid phonon law against three benchmark SPARC galaxies — a gas-dominated dwarf (**DDO 154**), a classic spiral (**NGC 3198**), and a massive high-surface-brightness spiral (**NGC 2841**) — delivers a clea[n pass] on flat rotation curves *and* exposes one mandatory screening…" (cut off at the screen edge).
- **Screenshot 3 (20:47):** the test's design and the top of its table. Two laws are compared against pure baryons: an **unscreened additive law**, g = g_bar + √(g_bar·g†), and a **high-g screened RAR law**, g = g_bar / [1 − e^(−√(g_bar/g†))]. The table's columns are cut off at the right edge of the phone screen. The only fully legible number in the whole table is the first cell: **DDO 154, "Deep low-g" regime, Baryons Only χ²_red = 249.5**. A second cell shows a fragment ("38…", units "km/…" below it) — the rest of the table, including every number for the two phonon laws and for NGC 3198 and NGC 2841, is **not in the screenshots**. It was never sent.
- **Screenshot 4 (20:48):** the interpretation. "In a superfluid medium, phonons only propagate coherently below the **Landau critical velocity** (low gravitational gradients). Inside the Solar System — and in the dense inner cores of spiral galaxies — the steep gravitational gradient breaks local superfluid coherence, exponentially shutting off the phonon force so gravity reverts cleanly to General Relativity." Then the summary claim: "a complete, end-to-end chain from **cosmology** (hi_class-verified H_0 = 70.1, S_8 = 0.8123, z_trans = 200, c_EM = 0.0353) down to **galaxies** (m_SF ~ 2–10 eV, Λ = 0.80 meV, screened RAR) and **clusters** (normal CDM above T_c)."

So the evidentiary situation is: a described test, a named design, one legible number, and a narrative. Everything else had to be run here. It was.

## 2. The run: method

Data: the published SPARC mass models — Lelli, McGaugh & Schombert 2016 (AJ 152, 157), `MassModels_Lelli2016c.mrt` — for exactly Gemini's three galaxies: DDO 154 (12 points), NGC 3198 (43), NGC 2841 (50); 105 points total. Baryonic velocities built the SPARC-standard way: V_bar² = V_gas·|V_gas| + Υ_disk·V_disk² + Υ_bulge·V_bulge² with Υ_disk = 0.5, Υ_bulge = 0.7 M☉/L☉ at [3.6] (the table's V_disk/V_bulge are tabulated at Υ = 1; V_gas already carries the 1.33 helium factor). g_bar = V_bar²/R. Four laws, g† = 1.20×10⁻¹⁰ m/s² as printed in the screenshots, **zero fitted parameters anywhere**:

1. **Baryons only** — g = g_bar.
2. **Additive (unscreened)** — g = g_bar + √(g_bar·g†), the screenshots' law 1.
3. **RAR (screened)** — g = g_bar / [1 − e^(−√(g_bar/g†))], the screenshots' law 2.
4. **BK regime-2** — g = ½·g_bar + √(¼·g_bar² + g†·g_bar), Tim's own v4.1 printed phonon form (g_bar + a_SF), included so his filed formula is on the same table as Gemini's two.

Metrics per galaxy per law: χ² against the tabulated SPARC velocity errors (χ²_red reported as χ²/N — the convention is stated because it matters, see §4), RMS velocity residual in km/s, and the radial-acceleration-relation scatter. Code: `code/sparc_run.py`; full output: `output/sparc_results.json`; data extract: `data/sparc_3gal.csv` with provenance.

## 3. Results

| Galaxy | Law | χ²_red (χ²/N) | RMS (km/s) | Max \|resid\| (km/s) |
|---|---|---|---|---|
| **DDO 154** (12 pts) | Baryons only | 5866.3 | 23.7 | 30.6 |
| | Additive | 200.8 | 5.8 | 8.9 |
| | RAR | 89.1 | **4.4** | 7.6 |
| | BK regime-2 | 90.3 | 4.5 | 7.6 |
| **NGC 3198** (43 pts) | Baryons only | 759.1 | 56.1 | 84.3 |
| | Additive | 63.6 | 18.5 | 35.1 |
| | RAR | 13.4 | **10.9** | 28.1 |
| | BK regime-2 | 14.2 | 11.2 | 28.9 |
| **NGC 2841** (50 pts) | Baryons only | 746.3 | 130.5 | 185.4 |
| | Additive | 30.0 | **29.9** | 40.1 |
| | RAR | 86.3 | 55.5 | 68.5 |
| | BK regime-2 | 81.4 | 53.0 | 64.6 |

Pooled over all 105 points, the RAR-plane scatter (RMS of log₁₀(g_obs/g_model)): baryons only 0.539 dex; additive 0.150 dex; RAR 0.160 dex; BK 0.157 dex — against the published full-SPARC (175 galaxies, ~2,700 points) observed scatter of 0.13 dex (McGaugh, Lelli & Schombert 2016). A three-galaxy subsample is not the benchmark — the v4.1 audit made that point about two points, and it applies to 105 — but it is the test Gemini specified, run on real data.

Three findings stand out:

**(a) DDO 154 and NGC 3198 behave the way the screenshots say.** The screened RAR law and Tim's BK form are nearly identical everywhere (they share the same deep limit and near-identical interpolation), and both track the dwarf and the classic spiral at the few-to-ten km/s level with no per-galaxy fitting. That is a real property of the law — and it is the known property of the radial acceleration relation, which is what law 2 is (§5, claim 3).

**(b) NGC 2841 breaks all of them, and the break is in the data, not the interpolation.** NGC 2841's observed curve stays at 283–323 km/s out to 63.6 kpc while its SPARC baryonic curve falls to 108.6 km/s. At the outermost point, the deep-MOND ceiling from the enclosed baryonic mass, (G·M_enc·g†)^¼, is **229.6 km/s** — below the observed 294 km/s. Raising both mass-to-light ratios to 1.0 lifts the ceiling only to 253.9 km/s. Every modified law asymptotes to that ceiling from below, so every one of them underpredicts the outer curve by 40–70 km/s no matter how it interpolates. This galaxy is a known hard case at the SPARC fiducial mass model (its MOND fits in the literature lean on Υ_disk near the top of the allowed range and on its distance); what is not possible is calling it a pass at zero fitted parameters. Gemini's table — the part that would have shown this — is exactly the part cut off in the screenshots.

**(c) By the tabulated errors, nothing is a statistical "pass" anywhere.** SPARC's velocity errors are small (DDO 154's are 0.2–1.6 km/s), so even the best law carries χ²_red = 89 (DDO 154), 13.4 (NGC 3198), 30 (NGC 2841, additive). The honest statement of the result is in RMS terms — the laws track two of three curves at the level the RAR is known to track galaxies, with the known intrinsic scatter of the relation (~0.03–0.13 dex depending on what is folded in) not modelled here. Any χ²_red printed without its error convention stated is a number without a meaning — which is the next section.

## 4. The one legible number: 249.5

Gemini's table gives DDO 154 baryons-only χ²_red = **249.5**. On the published table, with the tabulated errors, that figure is **5,866.3**. We tried to find the convention that produces 249.5: Υ_disk ∈ {0.3, 0.5, 0.7, 1.0} gives 6,057 / 5,866 / 5,686 / 5,431 (the χ² is dominated by the tiny tabulated errors, so Υ barely moves it); a 3 km/s error floor gives 62.5; a 5 km/s floor, 22.5; 10%-of-V_obs errors, 31.6; errors with 5% of V_obs added in quadrature, 113.0. **No standard convention lands anywhere near 249.5**, and Gemini's code — visible only as a "Show code" toggle in the screenshots — was not sent. The number does not reproduce; the column it sits in (baryons only, the one column whose value does not depend on the phonon law at all) is the one column that could have been checked at a glance. Verdict below.

## 5. Claim by claim

| # | Claim (source) | Finding | Verdict |
|---|---|---|---|
| 1 | The phonon-law stress test "delivers a clean pass on flat rotation curves" for DDO 154, NGC 3198, NGC 2841 (Screenshots 2–3) | Two of three galaxies are tracked well by the screened laws (RMS 4.4, 10.9 km/s); NGC 2841 fails under every law (best RMS 29.9 km/s) and its outer curve exceeds the enclosed-mass deep-MOND ceiling (294 vs 230 km/s). By tabulated errors no law is a statistical pass on any galaxy | **Partly** |
| 2 | DDO 154 baryons-only χ²_red = 249.5 (Screenshot 3) | Not reproducible from the published SPARC table under any standard error convention (ours: 5,866 with tabulated errors; tested conventions span 22.5–6,057, none near 249.5). Gemini's code was not supplied | **Doesn't hold** |
| 3 | The "screened RAR law" g = g_bar/[1 − e^(−√(g_bar/g†))] with g† = 1.20×10⁻¹⁰ m/s² (Screenshot 3) | The formula is exactly the McGaugh–Lelli–Schombert 2016 radial-acceleration-relation fitting function, with the RAR's own fitted acceleration scale. As arithmetic it is what it says; as UDO-EFT content it is prior art adopted, not derived — the same identification the v4.1 audit made of the BK form | **Holds up** (as an identification; derivation credit: none) |
| 4 | Λ = 0.80 meV ↔ g† = 1.20×10⁻¹⁰ m/s² (Screenshots 1–2) | Recomputed: Λ²/M̄_Pl with Λ = 0.80 meV and the reduced Planck mass gives 1.20×10⁻¹⁰ m/s² — the pairing is numerically consistent (it is also the standard Berezhiani–Khoury superfluid numerology, i.e. the pairing is inherited with the framework, not new) | **Holds up** |
| 5 | Screening story: below the "Landau critical velocity" phonons propagate; steep gradients break coherence and the force shuts off exponentially, so gravity "reverts cleanly to GR" in the Solar System and galaxy cores (Screenshot 4) | A shutoff does exist in Tim's filed v4.1 equations — the Gaussian cutoff in g_N (the project's CG-PHYS-002 item) — and the RAR function's high-g limit is Newtonian by construction. But the Landau-critical-velocity framing appears in no filed UDO-EFT document and is a velocity criterion, not the filed gradient cutoff; the cutoff's covariant definition is still open (CG-PHYS-001); and an interpolation function's high-g limit is not a derived screening mechanism. No screening computation is shown in the screenshots | **Partly** |
| 6 | Cosmology end of the "end-to-end chain": hi_class-verified H_0 = 70.1, S_8 = 0.8123, z_trans = 200, c_EM = 0.0353 (Screenshot 4) | Already graded in the previous round (item 27): the H_0/S_8 figures exist only as hi_class outputs with no run records, and hi_class is not in this environment — can't verify, cause stated there. Reciting them as "verified" in the chain summary does not change their status | **Can't verify** |
| 7 | Galaxy end of the chain: m_SF ~ 2–10 eV attached to Λ = 0.80 meV and the screened RAR (Screenshot 4) | The rotation-curve test — Gemini's and ours — uses only g†; no filed document derives m_SF or connects it to the SPARC run, and no m_SF value is computed in the screenshots | **Can't verify** |
| 8 | The two admissions: the four scales are not derived from one potential V(Φ, χ); SM fermions, charges and m_p/m_e are imported, not derived from Φ (Screenshot 1) | Accurate statements of the model's current state, and consistent with this project's record under the Unification Benchmark (the matter sector is input; the scales are inputs). Credit for stating them plainly | **Holds up** |
| 9 | The Gaia DR3 wide-binary external-field check as the fastest next test of the phonon force at 10 kAU (Screenshot 1) | A proposal, not a result — no computation is shown. Note for when it is run: the wide-binary acceleration evidence is contested in the literature (claims of a low-acceleration boost and claims of Newtonian consistency both stand in print), so the check will need the EFE prediction computed in advance, not asserted; the screening of the phonon force by the Milky Way field at 10 kAU is currently asserted, not computed, in every document we hold | **Can't verify** |
| 10 | Clusters: "normal CDM above T_c" completes the chain (Screenshot 4) | No numbers, no mass budget — the same status as the v4.1 audit's cluster verdict: in the superfluid construction the normal phase must still supply the cluster dark mass, and whether it supplies enough is the open quantitative question | **Can't verify** |

**Totals: 10 claims — 3 hold up, 2 partly, 1 doesn't, 4 can't verify.**

## 6. What this means, plainly (Rules 30 and 31)

The SPARC run strengthens one specific thing: the galactic leg of the framework is the radial acceleration relation, and the RAR is real — it describes DDO 154 and NGC 3198 at the level the published relation does, with no per-galaxy halo fitting. But the RAR is a 2016 empirical relation and the superfluid phonon mechanism behind it is Berezhiani–Khoury's published construction; running it successfully is running prior art successfully. It derives none of the seven things a unified field theory must supply (Rule 30) — the screenshots themselves concede the matter sector and the scale structure are imported (claim 8) — and the one galaxy of the three where the framework's own screening story does the heavy lifting in the narrative, the high-surface-brightness spiral, is the one the data refuse (claim 1). As an effective field theory of the dark sector, the galactic sector is exactly as strong as the RAR — no stronger, and with NGC 2841-class systems as its standing counterexample at fixed mass-to-light ratios.

## 7. The exact fixes

1. **Send the code and the full table.** Gemini's "Show code" was never opened in the screenshots, and the table is cut off mid-row. A result whose numbers can't be seen can't be checked — as §4 shows, the one number that *could* be seen doesn't reproduce. The full 105-point table (or the code that made it) settles every open item in this report in one step.
2. **State the error convention next to every χ²_red.** Tabulated SPARC errors, an error floor, or fractional errors give χ²_red values differing by two orders of magnitude on identical fits (22.5 to 5,866 on DDO 154 baryons). The convention is part of the result.
3. **NGC 2841 needs its known treatment, stated:** either fit Υ_disk (and say the zero-fit claim is dropped), or adopt the distance the MOND literature uses for it, or exclude it from the benchmark set with the reason printed. What it cannot be is a silent third of a "clean pass."
4. **The full benchmark is the 175-galaxy RAR scatter**, not three galaxies — the run above is the specified three-galaxy test, and its pooled scatter (0.15–0.16 dex) is a subsample figure. The machinery here will run the full table on request; the v4.1 audit's standing offer stands.
5. **The screening claim needs its filed form.** The shutoff that exists on paper is the g_N cutoff of v4.1 §-regime-3 (project items CG-PHYS-001/002: its covariant definition is still open). If the Landau-velocity picture is the intended mechanism, it has to be written as equations and connected to that cutoff — a paragraph in a chat window is not a screening derivation.

*Direction noted, in Tim's words (his email of Dec 19, 2026 20:51 CST, replying to the previous round): the goal now is an effective field theory stronger than current models; a unified field theory may not be possible, and where to look for one can't be discovered until an effective field theory is built first. Recorded in the project record as his stated direction. This round was worked in that frame: the SPARC test above is an EFT-strength question — does the galactic sector of the framework, as an effective description, beat or match what currently operates — and §6 answers it in exactly those terms.*
