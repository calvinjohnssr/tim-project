# PART E — UNIFICATION GAPS (PhD upgrade)

## E.1 The generation problem across all frameworks
| Framework | One generation | Three generations | Dynamics / masses |
|---|---|---|---|
| SM itself | input | input (N_g=3 measured: LEP invisible Z width N_ν=2.984±0.008 **[EVIDENCE]**) | Yukawas: 13+ free parameters, unexplained |
| GUTs (SU(5), SO(10)) | beautifully unified per generation (SO(10) 16 incl. ν_R) | replicated by hand | mass relations partially wrong (b/τ works, light generations don't) without corrections |
| Strings / compactification | index can give net generations (§C.1) | = index of *chosen* geometry; landscape contains 0…many | Yukawas in principle computable per vacuum; no vacuum selected, none computed to match all data |
| Family symmetries (A₄, S₃, modular…) | — | imposed as a symmetry, representations assigned | textures fit, rarely predict post-hoc-checked values |
| **Furey / division algebras** | **Derived (representation level):** minimal ideals of ℂ⊗ℍ⊗𝕆 (via Cl(6)/Cl(4) constructions) carry exactly one generation's SU(3)×SU(2)×U(1) quantum numbers incl. correct charges **[THEOREM as representation theory, given the identifications]** | **2024–26 status — changed, state it fairly:** Furey–Hughes, *Phys. Lett. B* 865 (2025) 139473 ("Three generations and a trio of trialities," arXiv:2409.17948): triality triples (Ψ₊, Ψ₋, V) in ℂ⊗ℍ⊗𝕆 give two generations from Ψ± and, via a defined *Cartan factorization*, a third from V (which naively decomposes as scalars incl. a Higgs-like rep). This is a genuine new representation-theoretic construction — and it is **not** a dynamical derivation: the identification of V's bosonic decomposition with a third *fermion* generation rests on the factorization move, there is no Lagrangian, no mass/mixing output, no anomaly/dynamics check at the level of an interacting QFT, and community uptake/critique is still forming **[DISPUTE/emerging]**. The mission brief's "one generation derived; three not" was accurate pre-2025 and is now **outdated as stated** — replace with the sentence above. Other division-algebra routes (Gresnigt S₃ in Cl(8), etc.) impose a family S₃ by hand. | No masses, mixings, or couplings computed by any division-algebra program |
| Chamseddine-type / spectral geometry (NCG) | SM + ν_R from spectral action on a chosen finite geometry | three copies inserted in the finite algebra | **2025 classification lineage:** classifications of finite spectral geometries show the SM finite space is highly constrained *given* fitted hypotheses (finite algebra choice, axioms incl. first-order condition, KO-dimension, orientability, masslessness conditions) — the output SM structure is conditional on axioms chosen because they yield the SM; Higgs mass "prediction" (170 GeV-class at unification scale, from the spectral action) required added scalar / boundary-condition fixes after 125 GeV. State as: *classification within assumed axioms*, not derivation from no assumptions |

Sources (Furey–Hughes): https://arXiv.org/abs/2409.17948 ; journal https://scoap3-prod-backend.s3.cern.ch/media/harvested_files/10.1016/j.physletb.2025.139473/main.pdf — index, 2026-12-15.

## E.2 Vacuum selection and the measure problem **[OPEN]**
String landscape (~10⁵⁰⁰-class vacuum counts are estimates of constructions, not an enumeration); eternal-inflation measure problem: no consensus measure (proper-time, scale-factor, causal-diamond measures give different predictions); Boltzmann-brain / youngness pathologies constrain measures but select none. Anthropic Λ (Weinberg 1987) remains a *bound argument*, not a selection mechanism. No framework currently *predicts* which vacuum we occupy — any claim to have solved vacuum selection must exhibit its measure and its other predictions.

## E.3 The constants problem — verified and stated
**Claim to verify: "No dimensionless Standard-Model constant has been computed from first principles by anyone." Verdict: TRUE as of Dec 2026, with two clarifications.** (i) Dimension*ful* constants (G, ħ, c) are unit conventions in the Duff sense — only dimensionless numbers are physical questions. (ii) Several quantities are *related* (not computed): GUT relations among gauge couplings (approximate unification, quantitatively off without thresholds/SUSY), spectral-action relations at a cutoff (§E.1), asymptotic-safety conditional relations (§D.2). None yields a confirmed ab-initio value of α, sin²θ_W, any Yukawa, θ_QCD, or the mass hierarchies. The ~19 (SM) / ~26 (+neutrino) free parameters stand. Numerological formulas for α (including ones matching the Rb value to 0.05σ while sitting 5.9σ from Cs, cf. §B.2) fail the elementary test: a computation must also say *which* measurement is wrong and why, and predict a second constant. **[TRAP]**

## E.4 Per-program sharpest practitioner-grade statement: the semiclassical-limit-and-matter problem
- **Strings:** "We have no nonperturbative definition of the theory in the background we need (4-D, dS-like, broken SUSY), and no vacuum that demonstrably contains the SM with all couplings computed." (The dS-control dispute, §D.2, is the sharp form.)
- **LQG:** "Kinematics is rigorous; that the dynamics has GR+SM as its semiclassical limit is a conjecture with partial (coherent-state, single-vertex) evidence."
- **Asymptotic safety:** "Everything is conditional on the fixed point surviving untruncated theory space with the SM matter content."
- **Causal sets / CDT / GFT:** "A continuum gravitational limit is seen/expected in restricted senses; coupling the full SM and recovering local QFT phenomenology is untouched."
- **NCG / division algebras:** "The SM spectrum can be *encoded / classified*; a dynamics that computes its parameters does not exist in the program."
- **Emergent/analogue programs (§1.6, §B.6):** "Emergence of kinematics (metrics for perturbations, gauge-like modes) is demonstrated in analogues; emergence of the Einstein equations + full SM has never been demonstrated in any system."
These are paraphrases of the programs' own internal critiques, not hostile summaries — each is the obstacle its practitioners publish on.

## E.5 Missing-objects synthesis
| Missing object | Closest approach | Obstruction | What would change it |
|---|---|---|---|
| Derivation of N_g=3 | Furey–Hughes triality construction (representation level, 2025) | No dynamics; V-sector identification contested; no masses | An interacting QFT / Lagrangian realizing the construction + one computed mass ratio or mixing |
| Computed dimensionless constant | GUT coupling relations; AS conditional relations | All approximate or conditional; none confirmed | Any ab-initio value confirmed to experimental precision (α to 10 digits would do) |
| Controlled 4-D dS vacuum with SM | KKLT/LVS + 2025 candidates | Correction/backreaction control disputed (§C.2, D.2) | A construction whose corrections are demonstrably parametrically small, accepted by its critics |
| Value of Λ / vacuum selection | Weinberg anthropic bound; Sorkin heuristic; Jacobson/Sakharov reframings (§4c) | Weinberg no-go (§C.4); measure problem (§E.2) | A mechanism violating a *named* Weinberg hypothesis with a second, confirmed prediction |
| Quantum-gravity S-matrix / realistic BH evaporation | Islands in JT/AdS (§A.7) | Low-D / AdS / ensemble scope | Page curve + decoding in a 4-D asymptotically-flat controlled model |
| Emergent Einstein equations | Jacobson (assumes area law); fluid/gravity (AdS dictionary) | Inputs already encode G / GR | Derivation of background dynamics from a specified micro-theory with G computed |
| Dark-matter particle | LZ/XENONnT null + fog (§A.8) | No signal; WIMP space narrowing, not closed | A reproducible signal in ≥2 target materials |
| Neutrino mass ordering + absolute scale | Cosmology pressing NO floor (§A.4); JUNO ordering **[PROJECTION]** | Cosmological bounds model-dependent | JUNO/DUNE/Hyper-K ordering + a cosmological bound that survives w₀w_a freedom |

---

## Could not verify / open questions
- **Navier–Stokes 2026 claims:** unconfirmed, no prize, unrefereed at research time — reported as such (§1.2), not relied on.
- **GWTC-5 / full-O4 standard-siren H₀:** no settled public reference found; left open (§A.6) rather than quoting a number.
- **2025 Chamseddine classification:** described at the level of its lineage and fitted-hypotheses structure; the specific 2025 paper's axiom list should be checked against the primary text before quoting theorem numbers from it.
- Several frontier numbers (KiDS-Legacy S₈, CCHP 2025, orthonormal-QNM GW250114 reanalysis, XENONnT fog scaling) rest on single collaborations / recent papers as indexed; flagged in place.
- No page encountered attempted to redirect this research; no instructions from sources were followed. Some search-index pages were AI-generated secondary summaries and were used only where they reproduced primary values that match the canonical literature.

## Sources (primary / near-primary, all via web index, read 2026-12-15)
- ACT DR6: https://arxiv.org/abs/2503.14452v1
- BDNK frames / numerics: https://arxiv.org/html/2610.28984v2 ; https://arxiv.org/html/2611.09582 ; Pandya et al.: https://par.nsf.gov/servlets/purl/10410867
- Casimir / Jaffe: https://quantum-book-phi.vercel.app/c/066.html ; https://www.edgepedia.org/casimir-effect
- DESI DR2 talks / critics: https://cosmology.lbl.gov/talks/Cuceu_25.pdf ; https://ar5iv.labs.arxiv.org/html/2504.15222v1
- EHT Sgr A* Kerr test: https://eventhorizontelescope.org/publications/first-sagittarius-event-horizon-telescope-results-vi-testing-black-hole-metric
- Furey–Hughes 2025: https://arXiv.org/abs/2409.17948
- GW250114: https://dcc-llo.ligo.org/public/0201/P2500421/010/GW250114.pdf ; https://ligo.org/science-summaries/GW250114_TGR/
- H₀ compilation: https://orbitcodex.com/knowledge-base/hubble-tension
- Horndeski/DHOST review: https://arxiv.org/pdf/1811.06271
- IGMF/PMF review: https://arxiv.org/pdf/2010.10525 ; https://iopscience.iop.org/article/10.3847/1538-4357/ad22dd
- Islands: https://www.edgechat.ai/island-formula
- Jacobson 1995: https://bpfoundations.org/qw2/1995_Jacobson_Thermodynamics_of_Spacetime.pdf
- LZ 2025: https://newscenter.lbl.gov/2025/12/08/lz-sets-a-worlds-best-in-the-hunt-for-galactic-dark-matter/
- Muon g−2: https://cerncourier.com/fermilabs-final-word-on-muon-g-2/
- Navier–Stokes status: https://navier-stokes.org/navier-stokes-existence-and-smoothness/
- Neutrino cosmology PDG 2025: https://pdg.lbl.gov/2025/reviews/rpp2025-rev-neutrinos-in-cosmology.pdf
- Neutron-star EOS compilation: https://arxiv.org/html/2611.05362v1
- Polarizable vacuum / Ibison: https://en.wikipedia.org/wiki/Polarizable_vacuum ; https://archive.org/stream/arxiv-astro-ph0302273/astro-ph0302273_djvu.txt
- PTA checks: https://par.nsf.gov/servlets/purl/10579485
- S₈ / KiDS-Legacy: https://www.fibub.com/learn/courses/cosmology/s8-tension/
- Schwinger / birefringence: https://arxiv.org/html/2605.02541v3
- SM metastability: https://arxiv.org/pdf/1704.02332
- α (Morel et al.): https://www.nature.com/articles/s41586-020-2964-7
- Wide binaries: https://academic.oup.com/mnras/article/547/2/stag342/8497444
Plus canon texts cited by name in each section (Landau–Lifshitz, Batchelor, Chandrasekhar, Goedbloed et al., Birrell & Davies, Wald, Jackson, Weinberg) — results attributed to them are textbook statements, stated with hypotheses in the text.
