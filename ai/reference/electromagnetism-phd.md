# PART B — ELECTROMAGNETISM / ELECTROPHYSICS (PhD upgrade)

**Canon:** Jackson *Classical Electrodynamics*; Hehl & Obukhov *Foundations of Classical Electrodynamics* (constitutive theory); Birrell & Davies (Euler–Heisenberg).

## B.1 Muon g−2: the 2025 lattice resolution, at computation level **[CONSENSUS-shift, with a relocated dispute]**
- Experiment (final, Fermilab Run 1–6, 2025): a_μ = **116 592 070.5 ± 14.8 ×10⁻¹¹ (127 ppb)**; world average with BNL 116 592 071.5(14.5)×10⁻¹¹.
- Theory Initiative White Paper 2025: a_μ(SM) = **116 592 033 ± 62 ×10⁻¹¹**, based **exclusively on lattice-QCD HVP** (a_μ^HVP,LO = 7132±61 ×10⁻¹¹, average of 17 results / 8 collaborations). Difference exp−SM = **38±63 ×10⁻¹¹ = 0.6σ — no anomaly** against WP25.
- What actually happened computationally: WP20 (data-driven dispersive HVP from e⁺e⁻→hadrons) gave 116 591 810±43 — 5σ-class below experiment. Lattice HVP (BMW 2020/21 first sub-%; then RBC/UKQCD, Mainz, ETMC, Fermilab/HPQCD/MILC window quantities agreeing) sits higher. Meanwhile the e⁺e⁻ data themselves became internally inconsistent (CMD-3 ππ vs KLOE/BaBar), so WP25 *declined to quote a data-driven HVP*. **The anomaly did not get explained; it relocated** into a ~4–5σ lattice-vs-data-driven HVP discrepancy, unresolved. Quoting either "5σ new physics" (WP20 baseline) or "g−2 is fully solved" (ignoring HVP dispute) is a **[TRAP]** — state the baseline.
Sources: https://cerncourier.com/fermilabs-final-word-on-muon-g-2/ ; WP25 arXiv:2505.21476 — index, 2026-12-15.

## B.2 α: Rb vs Cs; light-by-light; photon mass
- **α discrepancy [EVIDENCE/DISPUTE]:** Cs recoil (Parker et al., *Science* 2018): α⁻¹=**137.035999046(27)**; Rb recoil (Morel et al., *Nature* 2020): α⁻¹=**137.035999206(11)** — **5.5σ apart**; CODATA-2022 inflates errors, α⁻¹=137.035999177(21). Consequence: electron a_e theory–experiment sign flips with the α input (Δa_e ≈ −8.8×10⁻¹³ with Cs vs +4.8×10⁻¹³ with Rb, ~10⁻¹² scale) — QED itself is not the limiting factor; α metrology is.
Source: https://www.nature.com/articles/s41586-020-2964-7
- **Light-by-light scattering [EVIDENCE]:** observed in ultraperipheral Pb–Pb at ATLAS/CMS (2017–19, >8σ combined lineage) at rates consistent with QED — a real loop-level vacuum nonlinearity, at γγ energies, *not* a static-field birefringence detection (§3.5 keeps these distinct).
- **Photon mass [THEOREM-scope]:** limits are **mechanism-dependent**: a Proca mass, a Stueckelberg mass, and plasma/Higgsed masses have different phenomenology (longitudinal mode, dispersion, Yukawa suppression). Quoted bounds range from ~10⁻¹⁸ eV (dispersion/FRB-type, assumption-laden) to lab Coulomb-law ~10⁻¹⁴ eV-class; PDG's headline m_γ < 1×10⁻¹⁸ eV rests on Jupiter-field / galactic-field arguments with stated assumptions. Never quote one number without its mechanism and assumptions.

## B.3 Media / constitutive theory; topological photonics; transformation optics
- Constitutive theory **[CONSENSUS]**: D=ε₀**E**+**P**, etc.; in general media ε, μ are tensors / nonlocal / dispersive (Kramers–Kronig constrains them **[THEOREM given causality+passivity]**); "the vacuum has ε, μ" in GR is a *coordinate/optical representation* (Gordon metric) of a given spacetime — §4a/4b scope applies.
- Topological photonics **[THEOREM-scope]:** topology (Chern numbers of photonic bands, in stated symmetry classes) protects *existence and chirality of edge modes against perturbations that don't close the gap or break the protecting symmetry / non-Hermitian assumptions*. It does not protect against absorption, gap-closing disorder, or radiation loss, and photonic "topological protection" is weaker than electronic (no Pauli filling, bosonic, often pseudo-spin constructions). Claims beyond the gap/symmetry hypotheses are **[TRAP]**.
- Transformation optics **[THEOREM as a design method]:** Maxwell's equations are form-invariant under coordinate transformations with transformed ε, μ (Pendry et al.) — enabling cloaks/beam-benders *as materials engineering*, requiring extreme, dispersive, lossy metamaterials. **Where the metric analogy stops:** it engineers ε(x), μ(x) in the lab for EM waves only; it does not curve spacetime, does not affect non-EM matter universally, and no transformation-optics device is a gravity analogue beyond ray kinematics.

## B.4 Disformal couplings; the three real birefringences; lab status
- Disformal: g̃_μν = A(φ,X)g_μν + B(φ,X)∂_μφ∂_νφ (Bekenstein). Brax–Burrage–Davis lineage: disformal couplings change photon propagation / effective metrics *per species*, hence are bounded by (i) GW170817 speed equality (kills O(1) disformal differences between GW and EM metrics at LIGO frequencies, for stated EFT assumptions), (ii) atom-interferometry / fifth-force tests, (iii) collider / astrophysical photon tests. A disformal PV-type model must quote which of these it passes.
- **Three distinct birefringence mechanisms — never conflate:** (1) *QED vacuum* (Euler–Heisenberg, §3.5: Δn∝B², lab-undetected); (2) *plasma* birefringence (magnetized plasma, Faraday rotation/conversion — astrophysically dominant, frequency-dependent); (3) *Lorentz/CPT-violating or axion-like* cosmic birefringence (isotropic rotation β≈0.3°-class hints from Planck polarization, **[DISPUTE]** — foreground/instrumental angle-calibration degenerate; LiteBIRD is the designed test, **[PROJECTION]**).

## B.5 Strong-field QED programs **[PROJECTION/EVIDENCE boundary]**
LUXE (DESY): 16.5 GeV electrons × high-intensity laser, designed χ up to ~3–4 (Phase-1 lower), first data mid-2020s program — measures nonlinear Compton + Breit–Wheeler in the transition regime; ELI-NP/ELI-Beamlines: 10 PW, focus intensities ~10²³ W cm⁻² class. FACET-II / European XFEL HIBEF similar niches. None reaches static E_c; all claims must be phrased in χ / rest-frame field. Pure Schwinger tunneling from a macroscopic static field: **unobserved [OPEN]**.

## B.6 Emergent electromagnetism — established vs candidate; the circularity objection; missing SM features
- Established: spin-ice Coulomb phase (§3.6) **[CONSENSUS]**; emergent gauge fields in spin liquids / cold-atom simulators as *effective* theories **[CONSENSUS within those systems]**.
- Candidate: quantum-spin-ice emergent photon **[DISPUTE]**; "EM itself is emergent" (e.g. from spin systems / pregeometry) **[OPEN speculation]**.
- **Circularity objection [logical, CONSENSUS among critics]:** condensed-matter emergent-U(1) constructions start from atoms whose interactions are themselves electromagnetic (exchange, dipolar couplings) in a lab spacetime with fundamental EM — deriving *an* effective U(1) inside a system already built with *the* U(1) does not derive fundamental EM.
- **No emergent model reproduces (checklist — all [OPEN] for every emergent-EM proposal):** the exact SM gauge group SU(3)×SU(2)×U(1) with its hypercharge assignments; chiral fermions with anomaly cancellation; three generations; quantitative α; non-Abelian dynamics + confinement; Lorentz invariance to 10⁻²⁰-class test precision; coupling universality / equivalence principle. A proposal addressing none of these has explained, at most, why U(1)-like structures are generic.

---
---
