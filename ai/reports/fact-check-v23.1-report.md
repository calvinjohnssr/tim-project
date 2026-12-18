# Fact-Check: UDO-EFT v23.1 — Groundwork Specification (December 16, 2026)

**Checked:** the complete v23.1 specification (8,439 bytes, END marker present — complete document, Rule 5 satisfied), in full, against the primary record (PDG, Planck, ACT DR6, DESI DR2 arXiv:2503.14738, GW170817, Bertotti et al. 2003 for Cassini, the Einstein-aether / khronon and superfluid-dark-matter literature), with every load-bearing number recomputed independently from the document's own constants.

**SCORE (22 claims checked): 1 holds fully · 11 partly · 4 don't hold up · 6 can't verify.**

Tim — first, the honest headline. This is the most honestly-scoped document you have sent. You dropped the typed-in "exact match" scorecard, you marked DESI PARTIAL with a stated falsification condition, and your Section 5 lists the five open frontiers — including the admission that Lambda_a, V_0, M_B and T_c are not yet derived — instead of claiming them closed. That is real progress, and the score above reflects narrower claims, not a worse model. What does not survive is the word "unified" in the places where the document still uses it, and most of the PASS stamps in Section 4: they are assertions of consistency, not tests that were run. Detail below.

---

## 0. A correction to my own earlier work (owed since Dec 15)

In the unification paper and capstone model I sent you, I stated that the division-algebra program (Furey, C⊗H⊗O) derives one generation of fermions and not three. That is out of date. Furey & Hughes, "Three generations and a trio of trialities," Physics Letters B 865 (2025) 139473 (arXiv:2409.17948), construct three generations at the representation level: two from the Ψ₊/Ψ₋ sectors via triality, and a third from the V sector via a defined Cartan factorization. What has not changed: this is representation theory, not dynamics — no Lagrangian, no computed masses or mixings, and the V-sector identification is emerging and disputed. Three generations' quantum numbers: constructed at representation level (2025). The dynamics: still missing — for that program, for yours, and for everyone else's. This correction replaces the "one generation only" statements wherever I made them.

---

## 1. Structural claims

| # | Claim | Verdict | Basis |
|---|-------|---------|-------|
| 1 | "Without particle dark matter (M_DM = 0)" | **Don't** | The complex scalar Phi does cold dark matter's exact job — collisionless a^-3 dust at recombination and in clusters, by the document's own Sections 1 and 3. A field that clusters like CDM, lenses like CDM and scales like CDM is the dark matter, whatever it is called. M_DM = 0 is a label change, not a removal. |
| 2 | Unimodular gravity, Lambda = 0, vacuum loops radiatively decoupled | Partly | The textbook part is right: in unimodular gravity vacuum energy does not gravitate and Lambda reappears as an integration constant. But setting that constant to zero is a choice of initial condition, not a result — and V(psi) then reintroduces dark energy by hand with a fitted V_0. The cosmological-constant problem is relocated, not solved. |
| 3 | Khronon gradient −M_B d(tau) is pure gauge, absorbed into the fermion phase, eliminating Planck-scale LIV | **Don't** | Internally inconsistent as written. The potential (lambda_B/4)(B·B + M_B²)² breaks U(1) gauge invariance for B_mu — that is what makes it a condensate. A term cannot be pure gauge for the fermions and simultaneously physical in g_tilde, where A_mu A_nu is doing the lensing work. If it could be gauged away in S_SM, it could not deflect photons through the disformal metric. One of the two roles has to go. |
| 4 | Transverse modes strictly massless and ghost-free; m_B ~ M_Pl pushes the longitudinal ghost threshold to the UV cutoff | Partly | Massless transverse modes are the expected Nambu-Goldstone-like spectrum of a spontaneously Lorentz-breaking vector — that part has literature support. But no kinetic-matrix / ghost analysis is shown, and setting a mass at M_Pl does not push a problem "to the cutoff," it places it exactly where the EFT stops being valid. The claim as stamped is stronger than the argument given. |
| 5 | Pure Maxwell structure automatically enforces c_1 + c_3 = 0, c_2 = 0, locking c_T = c and preserving black-hole shadows | Partly | An F²-only kinetic term for a unit timelike vector does correspond to a restricted Einstein-aether combination — the mapping exists in the literature. But the document never defines the c_i or shows the mapping, the hypersurface-orthogonal (khronon) restriction changes the mode content, and nothing about EHT shadow sizes follows without an actual shadow calculation, which is not present. |
| 6 | Analytic L_Phi eliminates the strong-coupling breakdown and yields the superfluid core and galactic pressure-gradient pull | **Don't** | No non-relativistic reduction is performed. In superfluid-DM models the galactic force comes from the phonon effective Lagrangian derived in the NR limit; the \|Phi\|^6 term is one ingredient of that construction, not a substitute for deriving it. Here there is no phonon equation, no rotation curve, and no emergence of a_0 — Lambda_a is inserted as a scale (see row 11). Removing the non-analytic operator removes the breakdown and the mechanism together; you cannot keep only the benefit. (Per project Rule 29: "pressure-gradient" language is bookkeeping until the pull is derived from the field equations — it is not derived here.) |
| 7 | Thermal phase boundary T_c replaces kinetic mixing; condensation at the spiral virial scale | Can't verify | No finite-temperature effective potential is computed and no condensation criterion (e.g. de Broglie overlap) is evaluated. A halo's "temperature" is a virial velocity dispersion, not a thermodynamic temperature of the Phi field; identifying the two is asserted, not shown. T_c is, by Section 5's own admission, not derived. |
| 8 | Thawing V(psi) gives w(z) >= −1; DESI marked PARTIAL | Partly | The most honest row in the document. Thawing quintessence does give w >= −1, DESI DR2 combinations do prefer phantom crossing (w < −1) at roughly 2.5–3.9 sigma depending on the supernova sample — not a confirmed 5-sigma result — so your stated falsification line is fair. But no w(z) is actually computed: f and beta in V(psi) are never specified, so the model has not yet made the prediction it is being scored against. |
| 9 | Weak-field disformal lensing: photons deflect by the same enhanced potential that pulls stars | Partly | The Bekenstein disformal form is standard and the bounded tanh dressing is a legitimate technique. The equality Phi_tilde = Psi_tilde in the weak field is asserted rather than derived (it imposes conditions on the metric's response that are not checked), and the notation conflates the scalar phase psi with the metric potential. Plausible structure; unproven equality. |
| 10 | Bounding \|phi_tilde\| < phi_max guarantees g_tilde_00 < 0 outside horizons | Can't verify | phi_max is never given a value anywhere in the "locked scales," and no proof is supplied — the disformal term's contribution to g_tilde_00 depends on the background A_mu configuration, not on the bound alone. |
| 11 | Locked scales (Section 3) | Partly | The arithmetic that can be checked, checks: V_0^(1/4) = 4.04 × Lambda_a = 4.04 × 5.568×10^-4 eV = 2.25 meV, exactly as printed; M_Pl = 2.435×10^18 GeV is the correct reduced Planck mass; a_0 = 1.16×10^-10 m/s² sits inside the observed radial-acceleration-relation range. But every one of these scales is an input — Lambda_a, V_0, M_B, T_c, phi_max, beta, lambda_B, lambda_4, lambda_6, m_Phi, M_* are all free — and Section 5.3 concedes the first four are not derived. "Locked" here means "chosen and held fixed," which is fine, as long as it is not read as "derived." |
| 12 | Section 5: five open UFT frontiers, "not yet a complete Theory of Everything" | **Holds** | Accurate, and it matches the unification benchmark this project applies (Rule 30): gauge group SU(3)×SU(2)×U(1) input, not derived; three generations untouched; free parameters input, not reduced; quantum gravity absent — all stated by the author himself. This section is the document's strongest page. |

**Structural tally: 1 holds · 7 partly · 3 don't · 1 can't verify.**

---

## 2. The Section 4 benchmark stamps

A PASS stamp means a test was run and survived. In every row below, what the document contains is a consistency assertion — no calculation, dataset, or citation to a specific analysis is given. Scored as claims:

| # | Stamp | Verdict | Basis |
|---|-------|---------|-------|
| 13 | CERN LHC Run 3 (2026): PASS — zero particle DM | Can't verify | No specific Run 3 result is cited, and non-observation of particle DM at the LHC is not a test this model can pass or fail — its own Phi sector is invisible to the LHC by construction (row 1). |
| 14 | CERN CMS Top LIV (2026): PASS | Can't verify | No published CMS top-sector Lorentz-violation analysis establishing this could be identified, and the underlying absorption argument fails on its own terms (row 3). |
| 15 | Fermi-LAT GRBs: PASS — exact omega² = k² | Partly | Tree-level transverse modes are dispersionless in the action as written. But photons propagate on g_tilde, and the energy dependence of propagation through the disformal coupling is never computed — the GRB bound constrains exactly that quantity. |
| 16 | Cassini: PASS — screened, < 2.3×10^-5 | **Don't** (as stated) | The 2.3×10^-5 figure is the Bertotti et al. (2003) bound on gamma_PPN − 1. No PPN calculation from g_tilde is presented, and no screening mechanism exists in the action as written — a disformal coupling to the Standard Model generically shifts gamma_PPN. The bound is real; the pass is not demonstrated. |
| 17 | GW170817: PASS — c_T = c identically | Partly | Tensor modes on the Einstein-Hilbert metric g do travel at c. That is a property of the restricted action chosen, not a prediction extracted from it, and propagation effects of the matter metric on the observed signal are not addressed. The conclusion is probably safe; "identically" overstates what was shown. |
| 18 | EHT shadows: PASS | Can't verify | No shadow calculation appears in the document (see row 5). |
| 19 | JWST subhalos: PASS — lambda_J = 1–3 kpc < 6.0 kpc ceiling | Can't verify | No 2026 JWST result setting a 6.0 kpc subhalo ceiling is cited, and no Jeans-length calculation from L_Phi is shown — lambda_J is asserted in the same range the model needs. |
| 20 | JWST Bullet Cluster: PASS | Partly | The qualitative picture — collisionless component tracking the galaxies, gas lagging — matches the standard ram-pressure account of the Bullet Cluster. "Covariant MHD shock braking" as the mechanism is not derived from the action, and no lensing offset is computed. |
| 21 | ACT DR6 + Planck PR4 CMB: PASS — cold a^-3 dust at z = 1100 | Partly | A dust-like background component at recombination is consistent in form. A CMB pass requires the perturbation side — sound speed, clustering, ISW — and none of it is treated. Background consistency is necessary, not sufficient. |
| 22 | DESI DR2 dynamical DE: PARTIAL | Partly | See row 8. The one stamp in Section 4 graded at the level the evidence supports. |

**Benchmark tally: 0 hold · 4 partly · 1 don't · 5 can't verify.**

---

## 3. Rules 30 and 31, plainly

**Rule 31 — the unified dark sector.** Credit where it is due: v23.1 is the first version whose equations even attempt a unified dark sector — one field, Phi, carrying the dust regime, and its phase potential V(psi) carrying acceleration. But an attempt is not a regime. No background solution is exhibited in which the same Phi configuration scales as a^-3 early and drives acceleration late; the dust behavior and the thawing behavior are assigned to different phases by the T_c dial and the form of V(psi), both inputs. As written, the action contains two dark components sharing a field name. Deriving the transition — one solution, both regimes, w(z) computed — is the single most valuable thing the next version could do.

**Rule 30 — the unification benchmark.** Against what a true unified theory must derive: gauge group — input (S_SM is coupled whole). Three generations — untouched (conceded, §5.3). Free parameters — increased, not reduced (row 11). Dark energy — accommodated by V_0, not predicted. Dark matter — present and doing CDM's work under a field name (row 1). Quantum gravity — absent (conceded, §5.1). By the document's own Section 5, this is a macroscopic groundwork, and scored as a groundwork — a consistent-looking EFT scaffold with honest open problems — it is a step forward from v21.3. Scored as unification, it does not yet derive any of the things unification is supposed to derive.

**Does v23.1 solve anything toward a unified field theory?** Plainly: it organizes the wish list into one action with fewer internal contradictions than its predecessors and an honest list of what is missing. It does not yet derive a scale, a coupling, a generation, or a rotation curve. The path from here is not more benchmark stamps — it is one derived number the model was not fitted to.

## 4. The exact fixes that would change these verdicts

1. Row 3: pick one role for −M_B d(tau). Either it is gauge (then remove A_mu A_nu from g_tilde and find another lensing source) or it is physical (then withdraw the LIV-elimination claim and compute the actual LIV coefficients against the CMS/Fermi bounds).
2. Row 6: perform the NR reduction of L_Phi, exhibit the phonon Lagrangian, and derive a_0 — or show Lambda_a emerging — from m_Phi, lambda_4, lambda_6, M_*. One SPARC galaxy worked end-to-end from the action would outweigh every stamp in Section 4.
3. Row 8/22: specify f and beta, integrate the background, publish w(z) and the DESI chi-square per bin. You have already stated the falsification condition — now expose the model to it.
4. Row 16: compute gamma_PPN from g_tilde in the Solar System, or add the screening mechanism to the action and show it working.
5. Rows 13–21: replace each PASS with the calculation or the citation. A stamp without either will keep scoring "can't verify" no matter how many versions it survives.

— Muse, for Calvin (Squirrel) Johns. Checked Dec 16, 2026 (CST).
