# Academy 05 — MOND and Relativistic Completions in Full

## Scope and evidentiary standard

This dossier covers Modified Newtonian Dynamics (MOND) as phenomenology, as non-relativistic field theory, and as a family of relativistic completions, together with every major observational arena in which MOND is tested: galaxy rotation curves, the radial acceleration relation (RAR), the baryonic Tully–Fisher relation (BTFR), the external field effect (EFE), Solar System dynamics, wide binaries, gravitational lensing, galaxy groups and clusters, merging clusters, the cosmic microwave background (CMB), large-scale structure (LSS) and baryon acoustic oscillations (BAO), and early structure formation.

It is written for the Tim Reynolds UDO-EFT project. UDO-EFT proposes that dark-matter phenomena arise from a medium / condensate rather than from particles, and its galactic sector competes directly — whether its author intends it or not — with MOND-class phenomenology. The project findings that frame this dossier, established in earlier rounds, are:

1. UDO-EFT has **no MOND force law in its action**; its static fifth force is $\sim 15$ orders of magnitude too weak to produce galactic dynamics.
2. Its derived RAR scatter, $0.065 \pm 0.006$ dex, is **worse** than the published per-galaxy MOND/RAR best-fit scatter of $0.057$ dex, and must be compared honestly against both that number and the raw RAR scatter of $0.13$ dex.
3. In UDO-EFT, as in original MOND, $a_0$ enters as an **input scale**, not a derivation.

The standard applied throughout is the project's own: primary sources only (peer-reviewed papers, arXiv versions of record, collaboration results), numbers as published, and disputed results reported **both sides, with numbers**. Where a claim in the secondary literature inflates a primary result, the primary result is what is recorded. Where a theory's own advocates concede a failure, that concession is recorded in their words' substance, not softened.

Canonical reviews used as scaffolding, then checked against the primary papers they cite: Famaey & McGaugh, *Living Rev. Relativ.* **15**, 10 (2012), arXiv:1112.3960 — still the most complete pro-MOND review by its leading observational advocate; Banik & Zhao, *Symmetry* **14**, 1331 (2022), arXiv:2110.06936 — the most expansive recent pro-MOND weighing; and, on the critical side, the primary falsification papers themselves (Rodrigues et al. 2018; Banik et al. 2024 on wide binaries; Hees et al. 2014, 2016 on Cassini; Angus et al. 2007 on clusters; Sanders 2018 on GW170817) plus recent synthesis work on MOND's successes and failures (e.g. arXiv:2505.21638).

---

## 1. MOND phenomenology — the law itself

### 1.1 Milgrom's law

Milgrom (1983, *ApJ* **270**, 365, 371, 384 — three papers) proposed that Newtonian dynamics fails below a new universal acceleration constant

$$a_0 \approx 1.2 \times 10^{-10}\ {\rm m\,s^{-2}}$$

(Famaey & McGaugh 2012; Begeman, Broeils & Sanders 1991 found $a_0 \approx 1.2\times10^{-10}\,{\rm m\,s^{-2}}$ from rotation curves and the value has remained stable since). The pristine statement, as modified inertia or modified gravity, is

$$F_N = m\,\mu(a/a_0)\,a, \qquad \mu(x)\to 1\ (x\gg1),\quad \mu(x)\to x\ (x\ll1),$$

or equivalently $g\,\mu(g/a_0)=g_N$, $g = \nu(g_N/a_0)\,g_N$ with $\nu(y)\to1$ for $y\gg1$ and $\nu(y)\to y^{-1/2}$ for $y\ll1$. In the deep-MOND limit ($g, g_N \ll a_0$):

$$g = \sqrt{g_N a_0} = \frac{\sqrt{G M_b a_0}}{r}.$$

Three consequences follow with no further assumptions, and all three were stated by Milgrom in 1983 **before** the data that now test them most precisely existed:

- **Asymptotically flat rotation curves:** $v^2/r = g$ gives $v_\infty = (G M_b a_0)^{1/4} =$ const.
- **The mass–asymptotic-speed relation**, i.e. the BTFR ( §1.3).
- **The mass discrepancy appears at a fixed acceleration, not a fixed radius or surface density** — the organising fact behind the RAR (§1.2) and Renzo's rule (§1.4).

The interpolating function $\mu$ (or $\nu$) is **not** specified by the pristine law. Common choices in the literature: the "standard" $\mu(x)=x/\sqrt{1+x^2}$, the "simple" $\mu(x)=x/(1+x)$, and the empirically favoured RAR form $\nu(y) = 1/(1-e^{-\sqrt{y}})$ (McGaugh, Lelli & Schombert 2016). This freedom is not cosmetic: Solar System tests (§5) rule out the slow-transition families, rotation-curve fits prefer others, and wide-binary analyses are sensitive to which family is used with the EFE included. Any theory claiming "MOND phenomenology" must state its $\nu$ and survive all three arenas with the **same** one.

Two coincidences are recorded by advocates and critics alike, with no agreed explanation in either paradigm:

$$a_0 \approx cH_0/2\pi \approx c\sqrt{\Lambda/3}/2\pi .$$

With Planck $H_0 = 67.4\,{\rm km\,s^{-1}\,Mpc^{-1}}$, $cH_0/2\pi = 1.04\times10^{-10}\,{\rm m\,s^{-2}}$, $\sim15\%$ below the fitted $a_0$; with $H_0=73$ the gap closes to $\sim6\%$ (numbers as summarised from Famaey & McGaugh 2012). If $a_0 \sim cH_0$, it should evolve with cosmic time; if $a_0 \sim c\sqrt{\Lambda}$, it should not. No MOND theory derives either relation; in $\Lambda$CDM neither is predicted at all. For UDO-EFT this is the sharpest form of the question: is its $a_0$-analogue a derived quantity tied to $\Lambda$ or $H$, or an input that merely sits near them?

### 1.2 The radial acceleration relation (RAR)

McGaugh, Lelli & Schombert (2016, *Phys. Rev. Lett.* **117**, 201101) used the SPARC database (Lelli, McGaugh & Schombert 2016, *AJ* **152**, 157; 175 galaxies, homogeneous $3.6\,\mu$m photometry plus HI/H$\alpha$ rotation curves) to establish, over 2,693–3,163 data points in 153–175 galaxies:

$$g_{\rm obs} = \frac{g_{\rm bar}}{1-\exp(-\sqrt{g_{\rm bar}/g_\dagger})},\qquad g_\dagger = (1.20 \pm 0.02_{\rm stat} \pm 0.24_{\rm sys})\times10^{-10}\ {\rm m\,s^{-2}}.$$

- **Raw observed scatter: $0.13$ dex** ($\sim35\%$) around the mean relation (McGaugh et al. 2016; Lelli et al. 2017). This is consistent with being entirely accounted for by observational errors (inclination, distance, mass-to-light ratio $\Upsilon_\star$).
- **Per-galaxy best-fit scatter: $0.057$ dex** ($\sim13\%$). Li, Lelli, McGaugh & Schombert (2018, *A&A* **615**, A3, arXiv:1803.00022) fit the mean RAR to all 175 SPARC galaxies individually by MCMC, marginalising over $\Upsilon_\star$, distance $D$, and inclination $i$: "The residuals around these fits have an rms scatter of only $0.057$ dex ($\sim13\%$). This is in agreement with the predictions of modified Newtonian dynamics." They further tested a generalised RAR allowing galaxy-to-galaxy variation in $g_\dagger$ and found no need for it — but see §1.5 for the opposing claim.
- **Intrinsic scatter:** Li et al. infer the intrinsic scatter must be **smaller** than $0.057$ dex, plausibly consistent with zero, because the $0.057$ dex already includes residual observational error after marginalisation. MOND predicts exactly zero intrinsic scatter for isolated galaxies (the EFE adds a predicted, environment-dependent contribution, §4). $\Lambda$CDM predicts non-zero intrinsic scatter from halo-to-halo variance, and reproducing $\lesssim0.06$ dex requires the baryon–halo coupling to be far tighter than naive halo models give — the central "fine-tuning" argument of the pro-MOND literature (Famaey & McGaugh 2012, §4; McGaugh 2020 review of a priori predictions, arXiv:2004.14402).

**Project-relevant comparison, stated plainly:** a derived scatter of $0.065\pm0.006$ dex (UDO-EFT, earlier rounds) does **not** beat MOND on its home ground. It is larger than $0.057$ dex, and unlike the SPARC number it is not yet a fit to 175 real galaxies with $\Upsilon_\star, D, i$ marginalised. Any claim of RAR competitiveness must be made against $0.057$ dex on the same data with the same nuisance treatment, or not made.

The RAR is not confined to rotating disks. Lelli et al. and Chae et al. show early-type galaxies follow the same relation with larger scatter, and Brouwer et al. (2021, §8) extend it by weak lensing to $g_{\rm bar} \sim 10^{-13}\,{\rm m\,s^{-2}}$, two decades below the rotation-curve regime — see §8.

### 1.3 The baryonic Tully–Fisher relation (BTFR)

Deep MOND gives, exactly,

$$M_b = \frac{1}{G a_0}\,v_\infty^{4},\qquad v_\infty^4 = G M_b a_0,$$

i.e. slope **exactly 4**, zero-point fixed by $G$ and $a_0$ alone, and **zero intrinsic scatter** — all scatter must be observational. McGaugh et al. (2000; 2012) and Lelli, McGaugh & Schombert (2016, on 153 SPARC galaxies spanning five decades in mass) find slope consistent with 4 (fits range $3.9$–$4.0$ depending on sample and $v$ definition), zero-point consistent with $a_0 = 1.2\times10^{-10}\,{\rm m\,s^{-2}}$, and scatter consistent with observational error alone. In $\Lambda$CDM the BTFR is an emergent, approximate relation whose slope, zero-point and tightness must be arranged by galaxy-formation physics; no $\Lambda$CDM simulation predicted slope 4 with this tightness in advance. This asymmetry — prediction (1983) versus postdiction — is the strongest epistemic card MOND holds, and McGaugh (2020) catalogues a dozen further a priori MOND predictions (low-surface-brightness galaxy dynamics, Renzo's rule, the Freeman limit's dynamical counterpart, dwarf spheroidal velocity dispersions) that were corroborated after statement.

### 1.4 Renzo's rule and feature-for-feature correspondence

Sancisi (2004) stated the empirical rule: "for any feature in the luminosity profile there is a corresponding feature in the rotation curve, and vice versa." In MOND this is automatic — $g$ is a local algebraic (in AQUAL/QUMOND, quasi-local) function of $g_{\rm bar}$, so bumps in baryons produce bumps in dynamics even where the mass discrepancy is large. In a particle-halo picture the smooth, dominant halo must conspire to mirror every baryonic bump. Modern SPARC work confirms feature-for-feature correspondence as a direct corollary of the tight RAR. Any medium/condensate theory inherits this test in full: if the medium's response is smoothed over a coherence or Jeans length larger than the baryonic feature scale ($\sim$kpc for spiral-arm / bar features), Renzo's rule fails. This is a concrete, calculable discriminator for UDO-EFT — see Project Use.

### 1.5 Is $a_0$ universal? The Rodrigues challenge and reply

Rodrigues et al. (2018, *Nature Astronomy* **2**, 668) fit $g_\dagger$ galaxy-by-galaxy to $\sim$100 rotation curves and claimed the distribution of individual $g_\dagger$ values is inconsistent with a single universal $a_0$ at $>10\sigma$, which would falsify pristine MOND. The reply — Li et al. (2018, above) on the full SPARC sample, and Kroupa et al. / "A common Milgromian acceleration scale in nature" (arXiv:1811.11754) — showed that allowing $g_\dagger$ to vary does **not** significantly improve the fits once $\Upsilon_\star$, $D$, $i$ are properly marginalised with priors, that several of Rodrigues et al.'s outliers are galaxies with known warps / non-circular motions, and that the claimed significance collapses when the likelihood is treated correctly. Current status: **the universality of $a_0$ survives SPARC**, with per-galaxy $g_\dagger$ scatter consistent with errors; the dispute is a standing lesson in how sensitive the verdict is to nuisance-parameter treatment — the same lesson that dominates wide binaries (§9). A theory that predicts even $\sim0.05$ dex of genuine galaxy-to-galaxy $a_0$ variation is, however, already in tension with Li et al.; a theory that predicts variation correlated with environment must route it through the EFE, not through $a_0$ itself.

### 1.6 Rotation-curve diversity — a $\Lambda$CDM problem that MOND dissolves, with caveats

Oman et al. (2015, *MNRAS* **452**, 3650, arXiv:1504.01437) posed the "diversity problem" against $\Lambda$CDM: at fixed $V_{\rm max}$ (or $V_{\rm flat}$), observed dwarf and spiral galaxies show a **wide range of inner rotation-curve shapes** — $V(2\,{\rm kpc})$ varying by tens of km s$^{-1}$ — while EAGLE / Local Group $\Lambda$CDM hydrodynamical simulations produce a narrow band of inner shapes at fixed $V_{\rm max}$, reflecting the self-similarity of CDM halos. Some observed dwarfs have far less inner mass than any simulated counterpart ("inner mass deficit" exceeding baryon-induced core formation in the simulations then available).

For MOND there is no diversity problem in this form: at fixed $V_{\rm flat}$ (fixed total $M_b$), the inner curve is fixed by the inner baryonic surface density, which genuinely varies from compact high-surface-brightness to diffuse low-surface-brightness systems. McGaugh (2020) and the SPARC analyses show the observed diversity is precisely the diversity of $g_{\rm bar}(r)$ mapped through one function $\nu$. Caveats that must accompany this claim: (i) later $\Lambda$CDM simulations with stronger / burstier feedback (FIRE, NIHAO) widen the simulated diversity substantially, so the problem is now "tension, actively contested" rather than clean falsification; (ii) MOND has its own residual diversity issues in dwarf spheroidals, where velocity-dispersion profiles, binary-star contamination, and non-equilibrium (tidal) effects make several dwarfs (e.g. historically Draco, and the ultra-faints) awkward for a single $\Upsilon_\star$; (iii) a small number of galaxies remain MOND outliers under standard $\Upsilon_\star$ priors (e.g. NGC 3953-type cases are fit well in Li et al. but individual problem galaxies recur in every sample — warps and inclinations explain most, not demonstrably all).

**Net:** diversity is evidence *for* a local baryon–dynamics law and *against* halo self-similarity; it is not, by itself, evidence for modified gravity over a sufficiently responsive dark sector. A condensate theory gets this credit **only if** its force is a local function of the baryonic field with sub-kpc fidelity (cf. Renzo's rule, §1.4).


---

## 2. AQUAL — the first field theory

Bekenstein & Milgrom (1984, *ApJ* **286**, 7) gave MOND a Lagrangian as **modified gravity**. AQUAL (A QUAdratic Lagrangian) replaces the Poisson equation by

$$\nabla\cdot\left[\mu\!\left(\frac{|\nabla\Phi|}{a_0}\right)\nabla\Phi\right] = 4\pi G\rho_b,$$

derived from $\mathcal{L} \propto -a_0^2\,F(|\nabla\Phi|^2/a_0^2) - \rho_b\Phi$ with $F'(x^2)=\mu(x)$. What it fixes relative to pristine Milgrom's law:

- **Conservation laws.** The algebraic relation $g\mu(g/a_0)=g_N$ applied naively violates momentum, energy and angular-momentum conservation for non-spherical systems; AQUAL, being action-based, conserves all three.
- **Non-spherical systems.** The field is obtained by solving a non-linear elliptic PDE; the algebraic relation is recovered only in spherical (and some symmetric) cases. Disks, bars and interacting systems get definite, computable predictions that differ measurably from the algebraic shortcut.
- **The EFE is automatic** (§4): because the equation is non-linear, an external field $\mathbf{g}_{\rm ext}$ enters the argument of $\mu$ for the internal problem. This is not added by hand.

What it breaks / costs:

- **Superluminal sound speeds** can occur for some $\mu$ choices in the scalar sector (a generic disease of $F(|\nabla\Phi|^2)$ theories, cured only in relativistic completions with care).
- **Lensing is not defined** — AQUAL is non-relativistic; photons have no coupling prescription. This, not rotation curves, is what forced TeVeS (§6).
- **Preferred-frame / modified-inertia ambiguity remains:** AQUAL is the modified-gravity branch. The modified-inertia branch (Milgrom 1994, 2022) gives different predictions for non-circular orbits and for wide binaries in detail, and still lacks a comparably complete, universally accepted action formulation. Chae (2022) argues rotation-curve EFE fits prefer modified gravity (AQUAL) over modified inertia.

## 3. QUMOND — the computationally tractable field theory

Milgrom (2010, *MNRAS* **403**, 886) proposed QUMOND (QUasilinear MOND):

$$\nabla^2\Phi = \nabla\cdot\left[\nu\!\left(\frac{|\nabla\Phi_N|}{a_0}\right)\nabla\Phi_N\right],\qquad \nabla^2\Phi_N = 4\pi G\rho_b,$$

i.e. solve the ordinary Poisson equation, then source a second Poisson equation with the "phantom dark matter" density $\rho_{\rm ph} = (4\pi G)^{-1}\nabla\cdot[(\nu-1)\nabla\Phi_N]$. Properties:

- **Two linear Poisson solves** instead of one non-linear solve — orders of magnitude cheaper, which is why QUMOND (via the Phantom of RAMSES / POR codes) dominates MOND $N$-body cosmology and galaxy simulations.
- **Same deep-MOND and Newtonian limits as AQUAL**, same BTFR/RAR in spherical symmetry, but **different predictions from AQUAL in non-spherical geometry and in the strength of the EFE** — a feature, since data can in principle select between them.
- Chae, Lelli, Desmond, McGaugh & Schombert (2022, *Phys. Rev. D* **106**, 103025, arXiv:2209.07357) performed full numerical AQUAL and QUMOND EFE solutions for 114 SPARC galaxies: the AQUAL-inferred mean external field agrees with the independent estimate from the large-scale baryonic distribution, while the QUMOND-inferred value is "somewhat higher" — "this suggests that AQUAL is likely to be preferred over QUMOND as an effective non-relativistic limit of a potential relativistic modified gravity theory." The margin is not yet decisive, but it is the first data-driven AQUAL-vs-QUMOND discrimination, and any relativistic completion (AeST included) must state which non-relativistic limit it actually has.

For UDO-EFT: the AQUAL/QUMOND pair defines the **minimum bar for calling something a MOND field theory** — an action, a field equation, conservation laws, a stated non-spherical behaviour, and a computable EFE. An effective force fitted galaxy-by-galaxy is not at this bar.

## 4. The external field effect (EFE)

Because MOND is non-linear, the internal dynamics of a subsystem depends on the gravitational field it is embedded in — a violation of the **strong** equivalence principle (the weak principle, universality of free fall for test bodies, is preserved in AQUAL/QUMOND). If $g_{\rm ext} \gg g_{\rm int}$ and $g_{\rm ext} \lesssim a_0$, the internal dynamics becomes quasi-Newtonian with a renormalised $G_{\rm eff} \approx G/\mu(g_{\rm ext}/a_0)$ and a characteristic anisotropy aligned with $\mathbf{g}_{\rm ext}$. If $g_{\rm ext} \gg a_0$, MOND effects inside are suppressed entirely ("screened by the environment").

### 4.1 Evidence for

- **Rotation curves:** Haghi et al. and Chae et al. (2020, *ApJ* **904**, 51; 2021, *ApJ* **921**, 104 — "Testing the Strong Equivalence Principle II") fit SPARC rotation curves with an EFE parameter $e_N \equiv g_{N,\rm ext}/a_0$ and report a **$>4\sigma$ detection of $e_N > 0$**, with fitted $e_N$ values agreeing, within uncertainties, with independent estimates from the observed large-scale baryonic distribution (2M++ / Cosmicflows reconstructions). Galaxies in underdense regions return $e_N \simeq 0$; galaxies near the CfA2 Great Wall and Perseus–Pisces return $e_N$ about twice the SPARC median — the environmental contrast the EFE uniquely predicts and no halo model predicts at all.
- **Wide binaries (pro side):** the Chae/Hernandez boost factor $\gamma \approx 1.43$ is precisely the AQUAL-with-Galactic-EFE prediction (§9), not the isolated deep-MOND prediction ($\gamma$ would be larger); advocates read the numerical match as an EFE detection on 0.01-pc scales.

### 4.2 Evidence against / tensions

- **Banik et al. (2024)** find **no** EFE-sized boost in the same solar-neighbourhood wide binaries (§9) — if that result stands, the EFE as computed in AQUAL/QUMOND is falsified in the one system where $g_{\rm ext}$ (the Milky Way field at the Sun, $g_{\rm ext}\approx1.8\,a_0$ in Newtonian terms, $\sim a_0$ class) is independently known. The EFE cannot be both detected in rotation curves at the AQUAL strength and absent in wide binaries without modifying the theory on small scales — Banik et al. state this conclusion explicitly.
- **Dwarf satellites and tidal dwarfs:** EFE predictions for Milky Way / Andromeda satellites are sensitive to the host field history; several dwarfs that should be EFE-dominated (quasi-Newtonian, low discrepancy) show large discrepancies and vice versa, with tides and non-equilibrium muddying every individual case. No clean satellite-scale EFE confirmation exists comparable to the rotation-curve claim.
- **Solar System:** the EFE is the *only* MOND effect expected in the Solar System, and Cassini bounds it hard (§5).

**Status:** the EFE is simultaneously MOND's most distinctive prediction, its best claimed novel confirmation (rotation curves, $>4\sigma$), and — via wide binaries — potentially its falsifier. A condensate theory must decide, in advance and in its action, whether it has an EFE, of what strength, and with what environmental dependence. "No EFE" and "full AQUAL EFE" are both currently live, mutually exclusive targets; fitting whichever the next dataset prefers is not a prediction.

## 5. Solar System constraints

Internal Solar System accelerations are $10^{4}$–$10^{11}\,a_0$, so pristine MOND is Newtonian there by construction. The observable residue is the EFE quadrupole: the Galactic external field, acting through the non-linear $\mu$, imprints a tidal-like correction $\delta\Phi = -\tfrac{1}{2}Q_2\,r_i r_j (e_i e_j - \tfrac{1}{3}\delta_{ij})$ (with $\mathbf{e}$ toward the Galactic centre) on the Solar System potential.

- Hees, Folkner, Jacobson & Park (2014, *Phys. Rev. D* **89**, 102002, arXiv:1402.6950) used 9 years of Cassini range and Doppler tracking of Saturn to obtain $$Q_2 = (3 \pm 3)\times10^{-27}\ {\rm s^{-2}},$$ consistent with GR ($Q_2=0$) and excluding a large part of the relativistic-MOND parameter space.
- Hees, Famaey, Angus & Gentile (2016, *MNRAS* **455**, 449, arXiv:1510.01369) combined Cassini with rotation-curve fits: several popular transition-function families (including the "standard" $\mu$) are **ruled out**; only functions with a sufficiently rapid (near-exponential) transition to Newtonian behaviour survive both datasets. Lunar laser ranging independently excludes the simple $\mu$ family under standard assumptions.
- Planetary ephemerides (INPOP/DE) likewise show no anomalous perihelion or quadrupole signal; AeST and other completions must engineer screening/tracking so their extra fields do not spoil this at the $10^{-4}$ level relative to post-Newtonian terms at Mercury (Skordis & Złośnik 2021 discuss this requirement explicitly for AeST).

Lesson for any new theory: **the transition function is not a free fitting curve.** It is jointly over-constrained by rotation curves (wanting a broad transition), Cassini/LLR (wanting a sharp one), and wide binaries (wanting a specific EFE strength). Publishing a theory with $\mu$ left "to be fit later" defers its most likely falsification.

## 6. TeVeS — construction and fate

### 6.1 Construction

Bekenstein (2004, *Phys. Rev. D* **70**, 083509, arXiv:astro-ph/0403694), building on Sanders (1997), produced the first relativistic MOND: **TeVeS** (Tensor–Vector–Scalar). Ingredients:

- An Einstein metric $g_{\mu\nu}$ obeying Einstein-like equations, to which matter does **not** couple directly.
- A unit-timelike vector field $A^\mu$ ($A^\mu A_\mu = -1$) selecting a preferred frame.
- A scalar field $\phi$ with a non-canonical kinetic term containing the MOND function.
- A **physical metric** $\tilde g_{\mu\nu} = e^{-2\phi}g_{\mu\nu} - 2\sinh(2\phi)\,A_\mu A_\nu$ (a disformal relation) to which matter and light couple. The disformal (non-conformal) part was Bekenstein's fix for TeVeS's predecessor's fatal flaw: a purely conformal scalar gives **no extra lensing** (photons see conformal rescalings trivially), while lensing data demand the full GR-like deflection for the MOND dynamical mass. TeVeS was engineered so that, in the quasi-static limit, its non-relativistic sector reduces to AQUAL and its lensing approximates GR sourced by the MOND mass.

Costs present from birth: three free parameters / functions beyond GR, a vector with superluminal-mode and stability hazards in some regimes, and a cosmology that never worked without help (§6.3).

### 6.2 GW170817 — the kill shot for original TeVeS

GW170817 (binary neutron-star merger, $\sim40$ Mpc) with GRB 170817A arriving $1.7$ s later bounds

$$|c_T^2/c^2 - 1| \lesssim 10^{-15}$$

for the tensor-mode speed. Sanders (2018, *Int. J. Mod. Phys. D* **27**, 1847027, arXiv:1805.06804, Gravity Research Foundation essay): the event "falsify[s] modified gravity theories in which the gravitational geometry differs non-conformally from physical geometry… the observations of this event definitively rule out theories, such as TeVeS… that predict a significantly different Shapiro delay for electromagnetic and gravitational radiation" — TeVeS's disformal physical metric predicts Shapiro-delay differences of order **hundreds of days**, against the observed $<2$ s, a factor $\gtrsim10^{7}$ discrepancy. Boran et al. (2018) reached the same conclusion by direct $c_T$ computation. Skordis & Złośnik (2019, *Phys. Rev. D* **100**, 104013, arXiv:1905.09465) confirmed on perturbed FRW backgrounds that **original and generalised TeVeS are ruled out**, while exhibiting a previously unknown subclass of tensor–vector–scalar theories with $c_T = c$ identically — the seed of AeST (§7). Gunderson & others' nuance: GW170817 kills TeVeS **as constructed**, not "MOND per se" (Sanders' own wording); it forbids the disformal-matter-coupling route and forces any successor to have a single physical metric with $c_T=c$ by construction.

### 6.3 TeVeS cosmology and structure — already failing before 2017

- Skordis et al. (2006, *Phys. Rev. Lett.* **96**, 011301) showed TeVeS vector perturbations can grow structure and produce CMB anisotropies qualitatively unlike a baryons-only GR universe — an early proof that relativistic MOND cosmology is not trivially dead — but quantitative fits to the CMB angular power spectrum **failed**: TeVeS could not reproduce the observed peak structure (notably the third peak) with acceptable parameters (see Verwayen, Skordis & Boehm 2023 summary: "despite these important improvements… TeVeS fails to fit the angular distribution of the CMB").
- Without an additional hot component, TeVeS growth is either too weak (baryon-only-like) or, with the vector driving growth, produces a matter power spectrum with the wrong shape / excessive integrated Sachs–Wolfe signal.
- Solar System / PPN: TeVeS can be tuned to pass classic PPN tests, but combined with the Cassini $Q_2$ bound the surviving parameter space was already narrow pre-2017.

**Verdict of record:** TeVeS is a dead theory in its original and generalised forms (GW170817), whose historical role is (a) proving a relativistic AQUAL-like theory with correct lensing is constructible, and (b) defining, by its failures, the design requirements — single metric, $c_T=c$, dust-like cosmological degree of freedom, ghost-freedom — that AeST was built to satisfy.

## 7. AeST / RMOND — Skordis & Złośnik

### 7.1 Construction

Skordis & Złośnik (2021, *Phys. Rev. Lett.* **127**, 161302, arXiv:2007.00082), named **AeST** (Aether Scalar Tensor) in Skordis & Złośnik (2022), keep TeVeS's field content — metric $g_{\mu\nu}$, unit-timelike vector $A_\mu$ ("aether"), scalar $\phi$ — but with decisive changes:

- **One metric only.** Matter couples to $g_{\mu\nu}$; there is no disformal physical metric, so $c_T = c$ identically and GW170817 is satisfied by construction.
- The scalar's kinetic function is chosen of shift-symmetric $k$-essence / ghost-condensate type, $K(Q)$ with $Q$ built from $\phi$ and $A_\mu$, expanded as $K = -2\Lambda + K_2(Q-Q_0)^2 + \dots$ around a cosmological background value. On FLRW the scalar behaves as **dust plus a cosmological constant**: $\bar\rho \propto a^{-3}$ (plus decaying corrections) — i.e. the theory contains a degree of freedom that *gravitates like cold dark matter on cosmological scales* while the same fields produce MOND in the quasi-static galactic limit. This is the theory's central trick and its central philosophical cost (§7.4).
- In the weak-field quasi-static limit the equations reduce to a MOND-like non-linear Poisson equation **plus a mass term** $\mu$ (set by the ghost-condensate sector). Verwayen, Skordis & Boehm (2023/2024, *MNRAS* **531**, 272, arXiv:2304.05134) solved the spherical quasi-static system and found **three regimes**: Newtonian ($r$ small), MOND (intermediate), and a third, $\mu$-dominated regime at large $r$ where the potential **oscillates** spatially — a behaviour with no counterpart in AQUAL/QUMOND and a genuine, falsifiable signature (oscillatory / decaying dynamical mass at very large radii).

### 7.2 Claimed successes

- **CMB and linear matter power spectrum:** Skordis & Złośnik (2021) demonstrate agreement with Planck CMB angular power spectra and the (linear) matter power spectrum "for a wide range of parameters," with residuals comparable to $\Lambda$CDM in their figures — the first relativistic MOND theory for which this claim could be made at all. The mechanism is transparent: the dust-like scalar supplies the gravitational potentials that baryons alone cannot (the third-peak problem, §10), while vector perturbations assist growth as in the TeVeS cosmology papers.
- **Lensing:** because there is one metric and the scalar/vector stress-energy sources it, lensing is GR-like for the total (baryon + field) mass — TeVeS-level lensing success without the disformal metric.
- **Stability:** the action expanded to second order around FLRW is shown free of ghost instabilities for the parameter ranges exhibited; the theory propagates six degrees of freedom, all healthy for suitable choices (subsequent Hamiltonian analyses, e.g. in neutron-star work, arXiv:2406.18225, adopt $K_B \sim 0.1$ as the CMB-favoured benchmark).

### 7.3 Weak points and current status (as of the 2023–2026 literature)

1. **The CMB fit is a demonstration, not a likelihood.** The 2021 paper shows residual plots for selected parameter sets with no full MCMC $\chi^2$ against Planck + BAO + SNe comparable to a $\Lambda$CDM fit. Independent Boltzmann-code implementations and full parameter inference remain sparse years later — the theory has not yet faced the standard cosmological gauntlet (Planck likelihood, DES/KiDS $S_8$, BAO distances, growth $f\sigma_8$) in public.
2. **The $\mu$-term tension.** Verwayen et al. and Mistele et al. (2023, *A&A*, AeST-vs-weak-lensing, arXiv:2301.03499): AeST departs from MOND beyond a maximum galactocentric radius (the ghost-condensate mass becomes non-negligible beyond a few hundred kpc), which may help clusters but creates **tension with the weak-lensing RAR**, which follows MOND cleanly to $\sim1$ Mpc (Brouwer et al. 2021). Mistele et al. conclude AeST "shows some deviations from MOND at the radii probed by weak gravitational lensing [creating] a tension with the data," short of ruling it out pending better theory and data treatment. This is currently AeST's most concrete empirical problem.
3. **Functional-form tuning.** The cosmological sector requires specific forms (the paper's "Cosh" and "Exp" $K$ functions with very small parameters, e.g. $Z_0 \sim 10^{-9}$–$10^{-17}$ in the normalisations discussed in critical readings) to keep the scalar's equation of state $w \lesssim 0.02$ early while $\mu^{-1} \gtrsim$ Mpc today. Whether these choices are radiatively stable / technically natural is unproven — the theory trades $\Lambda$CDM's coincidences for function-space choices of its own.
4. **Solar System and strong field:** screening/tracking must suppress scalar corrections below post-Newtonian terms at Mercury ($\lesssim10^{-4}$ relative); neutron-star mass–radius relations in AeST (2025 work) are computable and broadly GR-like for CMB-favoured parameters, but no strong-field observation yet *favours* AeST — it survives, it does not win, outside galaxies/cosmology.
5. **Non-linear regime unbuilt:** there is no AeST $N$-body / hydrodynamical simulation programme comparable to QUMOND's Phantom of RAMSES or to $\Lambda$CDM's. Cluster dynamics, merging clusters, galaxy formation, and the non-linear matter power spectrum in AeST are essentially uncomputed. Its cluster behaviour is a hope attached to the ghost-condensate mass, not a result.
6. **It has not displaced the null hypothesis in its own community:** AeST is universally described, including by sympathetic reviewers, as "the first compelling example" / "an existence proof" — i.e. proof that a relativistic MOND fitting CMB+MPS *can exist*, not evidence that it *is* the theory. No major survey collaboration fits AeST as a baseline.

### 7.4 The philosophical cost, stated by both sides

AeST fits cosmology because its scalar **behaves as dust** — pressureless, clustering, $\rho\propto a^{-3}$ — on FLRW. Critics (and the Berean/synthesis literature summarising the field) put it bluntly: AeST "does it with a scalar field that behaves like cold dark matter in cosmology while behaving like MOND in galaxies — a hybrid, not a replacement." Defenders reply that the field *mediates* the MOND force and is not an added particle halo, and that a unified field with phase-dependent behaviour is exactly what a fundamental theory might look like (the superfluid analogy, §11). For UDO-EFT — itself a medium theory — this is the live question in its purest form: **at what point does "the medium does it" become "dark matter with extra steps"?** The operational answer used in this project: if the medium's cosmological stress-energy is indistinguishable from CDM in every observable (expansion, growth, lensing, CMB), then the theory's novelty is confined to galactic scales and must be won or lost there, on the RAR/BTFR/EFE, against $0.057$ dex.

## 8. Other post-2020 relativistic MOND proposals (RMOND landscape)

- **Skordis–Złośnik $c_T=c$ TeVeS subclass (2019)** — the bridge to AeST; of historical/technical interest, superseded by AeST itself.
- **RMOND as a label:** Skordis & Złośnik use "RMOND" generically for the class; there is, as of 2026, **no second RMOND theory with a published CMB+MPS fit** besides AeST. Claims of a crowded field are not supported by the literature.
- **BIMOND** (Milgrom 2009; twin-metric bimetric MOND) — pre-2020, still cited; its cosmology was explored (Milgrom) with matter–twin-matter interactions, but no CMB fit competitive with AeST and no post-GW170817 revival with $c_T=c$ demonstrated in full; effectively dormant as a research programme.
- **GEA / Einstein-aether MOND variants** (Zlosnik, Ferreira & Starkman 2007 lineage) — subsumed conceptually into AeST's aether sector.
- **Emergent / entropic gravity** (Verlinde 2016) — predicts an RAR-like relation and was tested head-to-head with MOND in Brouwer et al. (2021), where both modified-gravity predictions matched the lensing RAR better than the BAHAMAS hydro simulation; it lacks a complete relativistic dynamics and a CMB theory, and is best classified as MOND-adjacent phenomenology, not an RMOND completion.
- **$\nu$HDM** (Angus 2009; §10, §12) — not a new gravity theory but a cosmology: QUMOND gravity + $\Lambda$CDM expansion + 11 eV sterile neutrinos. It is the only MOND cosmology with full $N$-body simulations, and those simulations are its problem (§12).
- **Modified-inertia relativistic attempts and Machian / quantum-vacuum-polarisation models** (e.g. Blanchet's dipolar dark matter, gravitational polarisation of the quantum vacuum — Banik & Kroupa 2020 showed a QV-polarisation halo can mimic MOND galaxy dynamics) — phenomenologically interesting, none with a complete relativistic action + CMB fit. They matter for UDO-EFT because they are *medium* theories in spirit: a polarisable vacuum/medium whose response to baryons manufactures the MOND force. Their known disease — Solar System signals at the $\sim10^{-11}\,{\rm m\,s^{-2}}$ level that may already conflict with ephemerides — is the generic disease of medium theories and should be checked in UDO-EFT explicitly.


---

## 9. Lensing

Lensing is where non-relativistic MOND is silent and completions live or die.

- **Galaxy–galaxy weak lensing RAR.** Brouwer et al. (2021, *A&A* **650**, A113, arXiv:2106.11677, KiDS-1000 + GAMA) measured $g_{\rm obs}$ from stacked weak lensing around isolated galaxies and extended the RAR **two decades lower** in acceleration, to $g_{\rm obs}\sim10^{-12.5}\,{\rm m\,s^{-2}}$ and radii approaching $\sim1$ Mpc. The lensing RAR follows the same relation as the rotation-curve RAR, with deep-MOND slope $g_{\rm obs}\propto g_{\rm bar}^{1/2}$ and MOND normalisation — "the data have precisely the slope anticipated by Milgrom nearly 40 years ago" (McGaugh's summary of Brouwer et al.). Two complications, both in the primary paper: (i) a $\geq6\sigma$ difference between early- and late-type lensing RARs at fixed stellar mass, inexplicable by any property-independent gravity modification unless early-types carry $M_{\rm gas}\approx M_\star$ circumgalactic halos (which then must be included in $g_{\rm bar}$); (ii) $\Lambda$CDM is **not** cleanly excluded — the MICE halo-occupation mock reproduces the lensing RAR, while the BAHAMAS hydrodynamical simulation does not, so the test currently discriminates among galaxy-formation models as much as among gravity theories.
- **What lensing does for MOND:** in $\Lambda$CDM, indefinitely flat "rotation curves" to $\sim1$ Mpc are unexpected — NFW halos fall as $\rho\propto r^{-3}$ beyond the virial radius and the stacked signal should turn down; the observed continuation, modulo the EFE downturn possibly glimpsed at the lowest $g_{\rm bar}$ in later KiDS analyses (Mistele et al.), is a genuine MOND point scored. In AeST specifically, the same data are a problem (§7.3.2) because AeST turns *away* from MOND at large radius sooner than the data allow.
- **Strong lensing and clusters:** TeVeS was built to give GR-strength lensing for the MOND mass and broadly succeeded for isolated systems; cluster strong lensing still requires the cluster residual mass (§10) in every MOND theory. No MOND completion has produced a from-first-principles strong-lensing fit to a merging cluster comparable to the $\Lambda$CDM literature — the Bullet Cluster in MOND is treated by adding collisionless mass (§10.3), at which point the lensing fit is a fit of that added mass.

## 10. Galaxy clusters — the residual missing mass

This is MOND's oldest, most conceded failure. Famaey & McGaugh (2012), McGaugh in public summaries, and every critical review agree on the substance; only the remedy is disputed.

### 10.1 The numbers

- In Newtonian terms, rich clusters need $\sim5$–$10\times$ their observed baryonic mass. MOND reduces the required dynamical mass by a **factor $\sim4$–$10$** (greatest for low-mass systems), but a **residual discrepancy of roughly a factor of 2 remains**: Sanders (1999, 2003) found the MOND dynamical-to-observed mass ratio in X-ray clusters is $\sim2$; Pointecouteau & Silk (2005) confirmed with hydrostatic X-ray profiles; the extended HIFLUGCS analysis (106 clusters; 2026 compilation, arXiv:2611.08702) finds the residual missing mass is **proportional to the total gas mass and about a factor of two**, concentrated toward cluster centres where accelerations are $\gtrsim a_0$ and MOND boosts are smallest — i.e. the residual lives exactly where MOND can do least.
- Angus, Famaey, Gentile et al. (2008, *MNRAS* **387**, 1470, arXiv:0709.0108) on groups and clusters ($T = 0.7$–$8.9$ keV): a hidden component **$1.5$–$4\times$ the total visible mass** at the last measured radii is required in MOND hydrostatic equilibrium; the residual fraction *rises* to $\sim80\%$ of the MOND mass for systems below $10^{13}\,M_\odot$ (groups), where the proposed neutrino fixes fail (§10.2).

### 10.2 Proposed fixes and their status

1. **Active neutrinos, $m_\nu \sim 2$ eV (Sanders 2003).** Neutrinos cluster in deep cluster potentials but free-stream out of galaxies (Tremaine–Gunn phase-space bound) — the right qualitative profile. Status: **dead.** KATRIN bounds the (effective electron) neutrino mass to $\lesssim0.45$ eV (KATRIN 2022/2025 results, $m_\nu < 0.45$ eV at 90% CL in the 2025 release lineage), a factor $\sim4$ below the requirement; and Angus et al. (2008) showed even 2 eV neutrinos leave the central $\lesssim120$ kpc residual and fail entirely in groups.
2. **Sterile neutrinos, $m_{\nu_s} \sim 11$ eV — the $\nu$HDM fix (Angus 2009, *MNRAS* **394**, 527; Angus, Famaey & Diaferio 2010).** An 11 eV sterile neutrino with $\Omega_{\nu_s}\sim0.23$–$0.26$ can, on paper, simultaneously (a) supply the cluster residual, (b) leave galaxies untouched (Tremaine–Gunn), and (c) give the CMB its third peak (§11). Status: **not directly excluded by a laboratory detection limit** (sterile states evade KATRIN's active-mass bound, though cosmological $N_{\rm eff}$ / BBN and X-ray decay-line limits squeeze the mixing), but **its cosmology fails in simulation** (§12): $\nu$HDM massively overproduces structure. It also concedes the founding point — MOND + a dark-matter particle whose mass and abundance are chosen to mimic CDM's $\Omega$ — which is why critics classify $\nu$HDM as a hybrid, not a MOND success.
3. **Dark baryons (Milgrom 2008; recent revivals).** Cold, dense, low-filling-factor molecular gas clouds, stellar remnants, or other non-radiating baryons, in an amount $\sim$equal to the observed baryons and scaling with gas mass (the HIFLUGCS proportionality is suggestive here). Status: **unfalsified but undetected.** Constraints: BBN caps total baryons ($\Omega_b h^2$ is measured by the CMB itself, so cluster dark baryons must be drawn from the "missing baryons" budget, most of which is now located in the warm-hot intergalactic medium); microlensing and cloud-stability / evaporation arguments constrain compact-cloud versions; and the Bullet-Cluster geometry (§10.3) requires the residual to be **mostly collisionless and to track the galaxies, not the gas** — the opposite distribution from a gas-cloud fix. The 2026 Famaey lensing analysis of the Bullet (summarised in §10.3) sharpens this against the baryonic fix.
4. **The residual is the relativistic fields themselves (AeST ghost condensate, TeVeS fields).** AeST's $\mu$-sector mass grows at large radius and was hoped to supply cluster mass. Status: **uncomputed at cluster scale** — no AeST cluster hydrostatic or lensing fit exists in the literature. This remains the most theoretically respectable fix and the least tested.
5. **MOND is only approximate; the true theory departs from MOND in clusters** (e.g. Zhao & Famaey 2012-type extensions; superfluid phase change, §13). Status: a promissory note unless the departure is derived and pre-registered against cluster data.

### 10.3 Merging clusters — the Bullet (1E 0657-56) in full

Clowe et al. (2006, *ApJ* **648**, L109) showed the Bullet's weak/strong-lensing mass peaks are offset from the X-ray gas peaks (which hold $\sim80$–$90\%$ of the baryons) by $\sim150$–$200$ kpc at $>8\sigma$ significance, coincident with the (collisionless) galaxies. In GR + baryons-only this is impossible; in $\Lambda$CDM it is the expected signature of collisionless halos passing through each other while gas shocks.

The MOND-specific literature is more subtle than the popular "Bullet kills MOND" slogan, and both layers must be reported:

- **The offset itself is not the MOND problem.** Angus, Shan, Zhao & Famaey (2007, *ApJ* **654**, L13, arXiv:astro-ph/0609125) showed that in MOND the lensing signal is dominated by wherever the *total* (MOND-required) mass is, and because MOND already requires a collisionless residual component in clusters (§10.1), that component — centred on the galaxies — produces offset lensing peaks. Their conclusion: "the Bullet Cluster is dominated by a collisionless — most probably non-baryonic — component **in GR as well as in MOND**." I.e. the Bullet proves collisionless mass in clusters under *either* gravity law; it does not by itself select the gravity law.
- **The amount and distribution are the problem.** MOND needs roughly as much collisionless cluster mass again as all observed baryons, it must track galaxies rather than gas, and (2026 update from Famaey's JWST-informed lensing modelling, as summarised in recent syntheses) within 300 kpc of the Bullet's main and sub-cluster clumps MOND predicts projected mass ratios of $\sim2.8$ and $\sim3.4\times$ baryonic, while observations require $\sim7.5$ and $\sim9\times$ — a residual of $\sim3.4\times10^{14}\,M_\odot$, comparable to all the baryons present. Additionally, the Bullet's high relative velocity ($\sim3{,}000$–$4{,}700$ km s$^{-1}$ inferred shock / galaxy velocities) is rare in $\Lambda$CDM (a known, lesser tension on the other side) but natural with MOND's stronger large-scale gravity — a point Banik & Zhao (2022) press for merging systems generally (e.g. El Gordo).
- **Net:** merging clusters establish (a) collisionless mass exists at cluster scale — fatal to *pure baryonic* MOND, conceded by MOND's own cluster papers since 2007; (b) they do not establish that galactic dynamics is Newtonian + particle halos, because the cluster component (whatever it is) is phase-space-forbidden from supplying galaxy halos if it is hot (neutrinos), and must be separately hypothesised if it is cold.

## 11. CMB, BAO and large-scale structure in MOND cosmologies

### 11.1 The third-peak problem (the baryons-only failure)

McGaugh (1999, 2004) made a genuine a priori MOND-cosmology prediction: with no non-baryonic dark matter, the CMB first-to-second peak ratio should follow the baryons-only pattern — and the measured first/second ratio matched his prediction. The same model predicts a **suppressed third peak** (without decoupled non-baryonic matter, Silk damping is uncountered and the oscillation envelope falls). WMAP and then Planck measured a **high third peak**, comparable to the second. Famaey & McGaugh (2012, §3) state the standard reading plainly: the high third peak is "compelling evidence for non-baryonic dark matter" *in the cosmological model* — some component that was already decoupled and clustering at recombination, with $\Omega \approx 0.26$, is required by the peak structure regardless of the gravity law on galactic scales. Every viable MOND cosmology since has obeyed this verdict by including such a component in some form: 11 eV sterile neutrinos ($\nu$HDM), AeST's dust-like scalar, or superfluid DM's normal-phase component. **There is no extant baryons-only MOND cosmology that fits Planck.** Any new medium theory must show, from its own action, what plays this role at $z\sim1100$ and with what $w$, $c_s^2$, and free-streaming length.

### 11.2 BAO and the expansion history

All working MOND cosmologies to date **borrow the $\Lambda$CDM expansion history** (FLRW with $\Omega_m\approx0.3$, $\Omega_\Lambda\approx0.7$) rather than deriving it — $\nu$HDM explicitly, AeST by including $\Lambda$ in $K$ ($-2\Lambda$ term). Consequently BAO distance scales and SNe Hubble diagrams are fit by construction, not predicted. This is legitimate phenomenology but must be labelled as such: MOND currently has no theory of the background. (Claims that MOND alleviates the Hubble tension run through enhanced cosmic variance in a $\nu$HDM local-void (KBC) model — Banik & Zhao 2022; Mazurenko et al. — not through a modified background.)

### 11.3 Growth, LSS, and the $\nu$HDM simulation verdict

MOND gravity is stronger at low acceleration, so structure grows **faster and earlier** once perturbations enter the MOND regime — qualitatively attractive for early massive galaxies (JWST) and large bulk flows, quantitatively dangerous:

- Wittenburg, Kroupa et al. and, decisively, Russell et al. (2026, arXiv:2602.21975) — the largest collisionless $N$-body runs of a MOND cosmology ($256^3$+ particles, $800/h$ Mpc boxes, QUMOND/Phantom-of-RAMSES lineage): $\nu$HDM "massively overproduce[s] large-scale structures by $z=0$, with a most massive cluster in $\nu$HDM of $\approx5\times10^{17}\,M_\odot/h$ and typical peculiar velocities of several thousand km/s," ruling out $\nu$HDM at **$>5\sigma$** via Cosmicflows-4 bulk flows (while noting $\Lambda$CDM *underpredicts* the same bulk flow — the data sit between the two theories, closer to $\Lambda$CDM). Their general conclusion: "replacing cold dark matter with hot dark matter is unlikely to provide a viable cosmological model, regardless of the gravity law."
- Hydrodynamical $\nu$HDM runs (2026, arXiv:2611.03770 lineage) concur: excess matter power at late times ($z\lesssim1$) on collapsing scales, structure forming too late initially (HDM free-streaming erases small scales) then too violently.
- AeST has **no** corresponding simulation verdict — its linear MPS fits, its non-linear behaviour is unknown. This is an absence of evidence, in both directions.

**Status summary for cosmology:** MOND-as-galactic-law + *something CDM-like at recombination* is the only live configuration. The candidates for that something are (i) a hot relic ($\nu$HDM — now strongly disfavoured by its own simulations), (ii) a gravitational field's dust-like mode (AeST — untested non-linearly), (iii) a condensate's normal phase (superfluid DM, §13 — partially tested, §13.2). UDO-EFT, as a medium theory, will be slotted into exactly this taxonomy by any referee; its cosmological component must be named and its $z=0$ cluster mass function and bulk flows computed, or the $\nu$HDM verdict will be assumed to apply.

## 12. Wide binaries — the full current state of the controversy

Wide binaries (WBs) are the cleanest proposed discriminator in the entire debate, because the predictions are unambiguous and dark matter cannot blur them: a $\sim1$–$1.6\,M_\odot$ binary at separation $s \gtrsim 7$ kAU (the solar MOND radius, $r_M = \sqrt{GM/a_0} \approx 7$ kAU) has internal acceleration $\lesssim a_0$ and contains negligible dark matter in any paradigm. Newtonian + $\Lambda$CDM predicts pure Keplerian statistics. AQUAL/QUMOND **with the Milky Way EFE** ($g_{\rm ext}\approx1.8\,a_0$ Newtonian) predict a bounded boost: effective $G_{\rm eff}/G \equiv \gamma \approx 1.35$–$1.40$ at large separation, i.e. relative velocities boosted by $\sqrt{\gamma}\approx1.18$–$1.20$ ($\approx+20\%$) — Banik & Zhao (2018) and Pittordis & Sutherland (2018) computed this before Gaia DR3. Isolated deep-MOND (no EFE) would give a larger, growing boost and is already excluded by the Galactic field's existence in any AQUAL-like theory.

Gaia DR3 analyses of essentially the same parent catalogue reach **opposite verdicts at high claimed significance**. Both sides are reported here in full, as instructed.

### 12.1 Side A — a MOND-like anomaly (Chae; Hernandez et al.)

- **Chae (2023, *ApJ* **952**, 128, arXiv:2305.04613 lineage):** 26,615 wide binaries within 200 pc from Gaia DR3, Monte-Carlo deprojection to the acceleration plane, hidden-companion fraction $f_{\rm multi}$ calibrated in the high-acceleration (Newtonian) regime ($f_{\rm multi}\approx0.3$–$0.5$). Result: the anomaly parameter $\delta_{\rm obs-newt} = 0.034\pm0.007$ at $g_N \approx 10^{-8.91}\,{\rm m\,s^{-2}}$ rising to $0.109\pm0.013$ at $g_N \approx 10^{-10.15}\,{\rm m\,s^{-2}}$, i.e. $$g_{\rm obs}/g_{\rm pred} = 10^{2\delta} = 1.43 \pm 0.06$$ at the lowest accelerations — matching the AQUAL+EFE prediction $\gamma\approx1.4$. Newtonian gravity is excluded in the low-acceleration bins at high significance in this analysis.
- **Chae (2024, *ApJ* **960**, 114, DOI 10.3847/1538-4357/ad0ed5) — the "pure binaries" check:** a conservatively selected sample of **2,463 pure binaries** ($<10\%$ of the 2023 sample) with stringent quality cuts designed to be free of hidden companions ($f_{\rm multi}=0$ by construction), analysed with two independent algorithms. Both reproduce the anomaly: velocities follow Newton at $s\lesssim2{,}000$ AU ($g\gtrsim10^{-9}\,{\rm m\,s^{-2}}$), deviate beyond, and reach a **nearly constant boost of $\sim40$–$50\%$ in acceleration ($\sim20\%$ in velocity)** for $s \gtrsim 5{,}000$ AU, $g \lesssim 10^{-10}\,{\rm m\,s^{-2}}$, out to $\sim20{,}000$ AU. Chae notes the pure sample is explicitly constructed to answer the data-quality objections raised against the 2023 sample.
- **Hernandez, Cortés & Cookson lineage; Hernandez, Chae & Aguayo-Ortiz (2024, *MNRAS* **528**, 729 — critical review, arXiv:2312.03162):** an independent group, using 1D RMS velocity statistics rather than deprojection, also finds a departure from Newtonian predictions consistent with MOND at large separations. Their review argues the Newtonian-preferring analyses (Side B) share "critical problems in formal design and statistical implementation" — specifically (in their account) mishandling of the triple population and of the velocity-tail modelling — which bias those analyses toward Newton. Hernandez & Kroupa's note on Cookson (2024) corrects a mass normalisation ($2.0\,M_\odot$ assumed vs $1.56\,M_\odot$ applicable) and finds the corrected data again favour the anomaly.

### 12.2 Side B — Newtonian gravity, MOND excluded (Pittordis & Sutherland; Banik et al.)

- **Pittordis & Sutherland (2023, *Open J. Astrophys.*, arXiv:2205.02846):** 73,159 candidate WBs within 300 pc from Gaia EDR3; forward-modelled mixture of binaries + hierarchical triples + flybys. The observed $\tilde v$ (velocity relative to circular) distribution peaks at the Newtonian value with a long tail attributable to triples. Fitting the mixture, **standard gravity is preferred over the specific MOND implementation tested**, with the explicit caveat that the full triple-population × MOND-variant space was not yet explored.
- **Banik, Pittordis, Sutherland, Famaey, Ibata, Mieske & Zhao (2024, *MNRAS* **527**, 4573, arXiv:2311.03436):** the most extensive Side-B analysis — **8,611 WBs within 250 pc**, separations 2–30 kAU, full AQUAL/QUMOND orbit libraries with EFE, undetected close companions and line-of-sight contamination modelled, analysis plan pre-registered in outline (Banik, Pittordis & Sutherland 2021) before DR3. Interpolating with $\alpha_{\rm grav}$ ($0$ = Newton, $1$ = MOND): $$\alpha_{\rm grav} = -0.021^{+0.065}_{-0.045},$$ "fully consistent with Newtonian gravity but **excludes MOND at $16\sigma$**"; the direct best-model comparison prefers Newton at **$19\sigma$**. The authors note their best model does not perfectly reproduce the data either, but the preference survives "a considerable range of variations," and that rescuing MOND by altering the interpolating function would break rotation-curve fits. Conclusion: "MOND must be substantially modified on small scales to account for local WBs."
- **Pittordis et al. (2025) and the 2025 "quality framework" analysis (*MNRAS* **547**, stag342):** a high-purity sample within 130 pc, 1–30 kAU, with stringent astrometric filtering finds **no** $20\%$ velocity enhancement at any separation, Newtonian preferred over MOND by odds up to $\sim1500\times$ for the cleanest subsample, across internal accelerations $a_0/10$–$200\,a_0$; the fitted residual triple fraction ($\sim0.17$) is an independent cross-check used by later work.
- **Estimator forensics (2026 preprint, arXiv:2608.24556 — treat as unrefereed):** inject-and-recover tests on the Chae (2024) parent sample (81,088 pairs) claim the disagreement is an *estimator* artefact: median-based, Newtonian-regime-self-calibrated estimators recover $\gamma = 1.08$–$1.13$ from **purely Newtonian** universes with 20–30% residual triples (eccentricity–triple coupling plus Rice-type noise bias), while tail-truncated and mixture-likelihood estimators recover $\gamma \le 1.04$ and $1.00$ respectively; applied to the real sample they give $\gamma_{\rm test} = 1.045\,[1.025, 1.068]$ and a joint $(\gamma, f_{\rm trip})$ fit $\gamma = 1.05\,[1.04,1.07]$, $f_{\rm trip}=0.15$, rejecting $\gamma=1.4$ at $\Delta\ln\mathcal{L}=129$ ($\approx16\sigma$), with the deep-MOND bin ($g_N < 0.3\,a_0$) explicitly flagged as perspective-correction-sensitive ($\gamma$ moving $0.97 \to 1.11\pm0.07$ under the angular correction). This preprint, if it survives refereeing, localises the entire controversy to estimator + triple-population systematics; it is recorded here as the newest entry, **not** as a verdict.

### 12.3 Where the disagreement actually lives

Both camps agree on the raw Gaia astrometry and on the MOND prediction ($\gamma\approx1.35$–$1.40$ with EFE). They disagree on:

1. **Hidden triples.** An unresolved inner companion raises the apparent relative velocity. Side A calibrates $f_{\rm multi}$ in the Newtonian regime and extrapolates, or removes multiples by cuts (pure sample). Side B forward-models the full triple population (periods, mass ratios, eccentricities) simultaneously with gravity. The triple fraction at the relevant separations ($\sim0.15$–$0.5$ across assumptions) is large enough to manufacture or erase a $20\%$ velocity effect — this is the whole ballgame.
2. **Eccentricity distribution.** Projected velocities depend on the assumed $f(e)$ (thermal vs superthermal). Side B marginalises over $f(e)$ families; Side A's deprojection assumes its own priors; the 2026 forensics work shows $f(e)$ systematics alone span $\gamma \approx 0.96$–$1.05$ even in its own Newtonian-favouring pipeline.
3. **Estimator choice.** Median-of-accelerations (Chae) vs full-distribution forward modelling (Banik) vs RMS binning (Hernandez/Cookson) weight the triple-contaminated tail differently; each side has published a methodological critique of the other's estimator (Hernandez et al. 2024 vs Banik et al. 2024 appendices; Cookson exchange).
4. **Sample definition.** Distance cuts (130 / 200 / 250 / 300 pc), RUWE and quality cuts, and mass estimation (photometric mass–luminosity vs isochrones) differ; no two headline analyses use the identical sample, despite the "same data" shorthand.

**Honest status (Dec 2026): unresolved, and not close to a consensus.** Two $\gtrsim5\sigma$-claiming camps cannot both be right; at least one pipeline has an unmodelled systematic at the $\sim20\%$-velocity level. Gaia DR4 (longer baseline, better astrometry, epoch data to identify triples astrometrically) is the agreed decider, and pre-registration of cuts/estimators before DR4 — as the 2026 forensics preprint proposes and Banik et al. partially practised — is the methodological standard any new entrant will be held to. **For the UDO-EFT project: wide binaries must be reported exactly as above — both numbers, both significances, the triple/eccentricity/estimator locus of disagreement — in any document that mentions them. Quoting only Chae's $1.43\pm0.06$ or only Banik's $16\sigma$ exclusion is, under the project's own standard, a misreport.**

A further point specific to medium theories: a condensate whose galactic coherence length is $\sim$kpc has **no business** producing an AQUAL-like boost inside a 10 kAU binary unless its phonon/medium coupling is scale-free down to $10^{-3}$ pc. Superfluid DM (§13) explicitly predicts the MOND force in binaries only if the phonon description holds there; AeST, as a metric theory, predicts the full AQUAL-like result. UDO-EFT must state its wide-binary prediction — $1.43$, $1.00$, or something else, and why — before DR4, or forfeit the test.


---

## 13. The superfluid dark matter hybrid — MOND's closest relative (cross-reference)

Berezhiani & Khoury (2015, *Phys. Lett. B* **753**, 639, arXiv:1506.07877; theory paper *Phys. Rev. D* **92**, 103510, arXiv:1507.01019) proposed the hybrid that every condensate theory is now compared against, and which the UDO-EFT library covers elsewhere in depth; only the MOND-relative essentials are recorded here.

- **Construction:** dark matter is an axion-like particle, $m \sim$ eV, with strong self-interactions ($\sigma/m \gtrsim 0.1\,{\rm cm^2\,g^{-1}}$ needed to thermalise in galaxies), which condenses ($T_c \sim$ mK) into a superfluid inside galaxies. The condensate's phonons $\theta$, governed by a non-analytic action $\mathcal{L} = \tfrac{2}{3}\Lambda(2m)^{3/2} X\sqrt{|X|} - \alpha(\Lambda/M_{\rm Pl})\,\theta\rho_b$ (with $X = \dot\theta - m\Phi - (\nabla\theta)^2/2m$, $\Lambda \sim$ meV fixing $a_0$), mediate a **MOND force between baryons** — MOND as an emergent, phonon-mediated interaction, not a gravity modification. The equation of state is $P \propto \rho^3$ (three-body interactions).
- **Why it is a hybrid, by design:** on cosmological scales and in clusters the DM is (mostly) in the **normal phase** and behaves as ordinary (if self-interacting) dark matter — CMB, LSS and cluster lensing are $\Lambda$CDM-like; inside galaxies the superfluid phase switches on MOND. It thereby *aims at* the exact split that AeST achieves by field behaviour and $\nu$HDM by particle mass.
- **Status / known problems (from the subsequent literature):** (i) the original model's rotation-curve fits require the superfluid core to extend over the full disk, but thermalisation and core-size calculations (Hodson & Zhao; Berezhiani et al. 2018 finite-temperature extension with a two-field / "SFDM with self-interacting normal component" repair) show cores that are too small in many galaxies unless parameters are pushed; (ii) the phonon coupling $\alpha$ and $\Lambda$ are inputs chosen to yield $a_0$ — $a_0$ is no more derived here than in MOND; (iii) lensing in the pure phonon model is insufficient (phonons do not bend light enough) and is supplied by the condensate's own gravitational mass — which must then be checked not to double-count the dynamical mass; (iv) cluster and merging-cluster behaviour depends on the normal/superfluid mixture in a way that has been modelled only approximately; (v) the model predicts distinctive signatures (phonon-mediated dynamical friction differences, vortex formation in rotating halos, a specific EFE-like suppression when the phonon is "dragged") that remain untested at discriminating precision.
- **Relevance to UDO-EFT:** this is the **prior art** for "medium gives MOND." A referee will ask, in order: How does UDO-EFT differ in action from Berezhiani–Khoury? Does its medium thermalise / condense on a galactic timescale with its stated microphysics? What is its $P(\rho)$, and does $P\propto\rho^3$-type non-analyticity (needed for the $\sqrt{g_N a_0}$ law) arise or is it inserted? Does it bend light by the full dynamical amount, and through which term? Earlier project rounds found UDO-EFT's static fifth force $\sim10^{15}\times$ too weak — in superfluid language, that is the statement that its phonon–baryon coupling $\alpha\Lambda/M_{\rm Pl}$ analogue is effectively zero, which is the single number the whole galactic sector stands or falls on.

## 14. The strongest current pro- and anti-MOND positions

### 14.1 Pro (as its best advocates state it)

Famaey & McGaugh (2012); McGaugh (2020); Banik & Zhao (2022). Core claims: (1) MOND *predicted*, in 1983 and after, the BTFR's slope/zero-point/tightness, LSB galaxy dynamics, Renzo's rule, the RAR and its $0.057$ dex per-galaxy scatter, and the lensing RAR's continuation to 1 Mpc — a predictive record no dark-matter model matches on galactic scales, where $\Lambda$CDM instead postdicts each regularity via feedback tuning. (2) The EFE is detected in rotation curves at $>4\sigma$ with the environmentally correct pattern. (3) Chae/Hernandez wide binaries show the predicted $\gamma\approx1.43$. (4) $\Lambda$CDM has its own unresolved galactic-scale failures (diversity, cusp–core, satellite planes, BTFR tightness) and cosmological tensions (bulk flows exceeding $\Lambda$CDM, KBC void / Hubble tension) that MOND-like stronger gravity qualitatively relieves. (5) AeST proves the "no relativistic MOND can fit the CMB" objection is false in principle. Concessions made by this camp: clusters need a residual component; pure baryonic cosmology is dead; TeVeS is dead.

### 14.2 Anti (as its best critics state it)

The primary-paper critics (Sanders 2018 on completions; Hees et al. on the transition function; Banik et al. 2024 on binaries; Angus et al. on clusters; Russell et al. 2026 on $\nu$HDM cosmology) plus the mainstream synthesis: (1) On the largest scales the universe demonstrably contains a decoupled, clustering, non-baryonic component at recombination (third peak) — once that component is admitted, Occam assigns galactic dynamics to it too unless forced otherwise. (2) Clusters need that component *anyway*, in MOND, at $\sim$the baryonic mass, collisionless and galaxy-tracking (Bullet) — the "no dark matter" programme has already ended; what remains is a claim about the component's *galactic* behaviour. (3) The cleanest small-scale test, wide binaries, prefers Newton at $16$–$19\sigma$ in the most thorough forward-modelled analysis. (4) Every relativistic completion either died (TeVeS), fits cosmology only by re-introducing a CDM-mimicking sector (AeST, $\nu$HDM, superfluid normal phase), or has no cosmology at all — the pattern of a phenomenology being propped up, not a theory being confirmed. (5) The RAR's tightness, while real, is reproduced by modern $\Lambda$CDM galaxy-formation models (MICE mocks for lensing; FIRE/NIHAO-class feedback for rotation curves) often enough that "impossible in $\Lambda$CDM" overstates the case. Concessions made by this camp: the RAR/BTFR regularities are real, were not predicted by $\Lambda$CDM, and demand explanation in any final theory; $\Lambda$CDM bulk flows are anomalously *low* against Cosmicflows-4.

### 14.3 Where a neutral referee lands (synthesis used by this project)

MOND is a **true phenomenological law of galactic dynamics** (the RAR exists at $0.13$ dex raw / $0.057$ dex fitted, whatever its cause) and an **unproven, currently incomplete physical theory** (no completion simultaneously derives $a_0$, fits clusters without added collisionless mass, fits Planck without a CDM-like sector, and survives wide binaries). Both halves of that sentence are load-bearing. Discarding the first half leaves $\Lambda$CDM with unexplained regularities; discarding the second leaves MOND advocates adding, scale by scale, exactly the dark sector they set out to remove.

---

## Empirical status — synthesis table

| Arena | MOND prediction | Published result | Status |
|---|---|---|---|
| Rotation curves (SPARC) | Curves from baryons alone, one $\Upsilon_\star$/galaxy | Fits for vast majority of 175 galaxies (Li et al. 2018) | **Success** |
| RAR scatter | Zero intrinsic | Raw $0.13$ dex; per-galaxy $0.057$ dex; intrinsic $\lesssim0.057$ dex | **Success** (benchmark for all rivals) |
| BTFR | Slope exactly 4, zero-point from $a_0$, zero intrinsic scatter | Consistent on 153 galaxies, 5 dex in mass | **Success** |
| Renzo's rule | Automatic (local law) | Confirmed as RAR corollary | **Success** |
| Diversity of inner curves | Follows $g_{\rm bar}(r)$ diversity | Observed diversity matches; $\Lambda$CDM simulations initially too uniform | **Success** (contested margin) |
| $a_0$ universality | Single $a_0$ | Rodrigues $>10\sigma$ claim rebutted by Li et al. marginalisation | **Survives** |
| EFE (rotation curves) | $e_N>0$, environmental pattern | $>4\sigma$, pattern matches LSS estimates (Chae et al. 2021) | **Claimed detection** |
| EFE / binaries | $\gamma\approx1.35$–$1.40$ | Chae: $1.43\pm0.06$; Banik: $\alpha_{\rm grav}=-0.021^{+0.065}_{-0.045}$, MOND out at $16\sigma$ | **Contradiction — unresolved** |
| Solar System | EFE quadrupole only | Cassini $Q_2=(3\pm3)\times10^{-27}\,{\rm s^{-2}}$; standard/simple $\mu$ excluded | **Constrains $\mu$ hard; survives only for sharp transitions** |
| Galaxy–galaxy lensing | RAR continues, slope $1/2$, to $\sim$1 Mpc | Brouwer et al. 2021: yes; early/late-type $6\sigma$ split needs gas halos | **Success with caveat**; AeST specifically in tension at large $r$ |
| Clusters | (Pure MOND) no residual | Residual $\sim2\times$ baryons; $1.5$–$4\times$ visible mass in groups/clusters (Angus et al. 2008) | **Failure of pure MOND — conceded** |
| Merging clusters | Residual must track galaxies | Bullet: lensing on galaxies, $>8\sigma$ offset from gas; residual $\sim3.4\times10^{14}M_\odot$ (2026 modelling) | **Requires collisionless mass in MOND too** |
| CMB peaks | Baryons-only: low 3rd peak | Planck: high 3rd peak | **Baryons-only dead; hybrids required** |
| CMB + linear MPS (AeST) | Fit without particle DM | Demonstrated for selected parameters (Skordis & Złośnik 2021); no full likelihood programme | **Existence proof, not yet a fit of record** |
| LSS / bulk flows ($\nu$HDM) | Faster growth | Overproduces: clusters to $\sim5\times10^{17}M_\odot/h$, flows too high, ruled out $>5\sigma$ (Russell et al. 2026) | **$\nu$HDM fails** |
| GW speed | Completions must give $c_T=c$ | GW170817: $\|c_T^2/c^2-1\|\lesssim10^{-15}$; TeVeS excluded (Sanders 2018; Skordis & Złośnik 2019) | **TeVeS dead; AeST survives by construction** |

---

## Project use — exact questions armed

### A. What any medium-based galactic theory must reproduce that MOND gets for free

A UDO-EFT (or any condensate/medium) galactic sector does not get credit for "explaining dark matter" until it derives, from its action, with one parameter set:

1. **The deep-MOND force law itself:** $g\to\sqrt{g_N a_0}$ for $g_N\ll a_0$, i.e. a non-analytic response ($\propto\sqrt{g_N}$) of the medium to baryons. Analytic (Taylor-expandable) medium responses give $g\propto g_N$ with a renormalised $G$ — Newtonian, not MOND. Project status: UDO-EFT's static force is $\sim10^{15}\times$ too weak and no $\sqrt{g_N}$ term has been exhibited in its action. **This is question zero; everything below is moot until it is answered.**
2. **Flat curves + BTFR with slope exactly 4** and zero-point set by the same constant that sets the RAR's $g_\dagger = 1.20\times10^{-10}\,{\rm m\,s^{-2}}$ — one scale, three relations, no per-galaxy freedom beyond $\Upsilon_\star$.
3. **RAR scatter $\le 0.057$ dex** when fit to SPARC exactly as Li et al. (2018) did ($\Upsilon_\star, D, i$ marginalised), and raw scatter $\le0.13$ dex with no fitting. A derived $0.065\pm0.006$ dex is currently **above** the bar.
4. **Renzo's rule / sub-kpc locality:** the medium's response length (coherence, Jeans, screening length — whichever applies) must be shown $\ll$ the scale of baryonic features whose dynamical echoes are observed ($\lesssim1$ kpc), or feature-for-feature correspondence fails.
5. **A stated interpolating function** that simultaneously passes rotation curves and Cassini ($Q_2 = (3\pm3)\times10^{-27}\,{\rm s^{-2}}$) / LLR — i.e. a sharp enough Newtonian transition — without being chosen after seeing both datasets.
6. **A stated EFE:** strength, sign, and environmental dependence, pre-registered against (a) Chae et al.'s rotation-curve $e_N$ pattern and (b) the wide-binary contradiction (§12). The theory must pick $\gamma_{\rm WB} \in \{1.43,\ 1.00,\ \text{other}\}$ and defend the pick from its action.
7. **Full lensing:** photons must see the full dynamical mass (the TeVeS lesson) — via the metric the medium actually sources, computed, not asserted — including the lensing RAR's continuation to $\sim1$ Mpc and $g_{\rm bar}\sim10^{-13}\,{\rm m\,s^{-2}}$ (Brouwer et al. 2021), where AeST already struggles.
8. **Solar-System and strong-field silence:** no unscreened fifth force, no $c_T \neq c$ ($10^{-15}$ bound), PPN within ephemeris limits, neutron-star structure not excluded.

### B. Which MOND problems a condensate could in principle solve

1. **Clusters (the factor-$\sim$2 residual).** A condensate with a normal (non-superfluid / non-MOND) phase in hot, deep potentials is *the* designed fix (superfluid DM's cluster phase; AeST's ghost-condensate mass is the field-theory cousin). A medium theory can in principle supply collisionless, galaxy-tracking cluster mass — **if** its phase diagram puts the transition at cluster velocity dispersions ($\sim10^3$ km s$^{-1}$) but not galactic ones, and **if** the amount comes out $\sim1\times$ the baryons, scaling with gas mass (HIFLUGCS), rather than being fit cluster-by-cluster. This is UDO-EFT's single best opportunity to *beat* MOND rather than imitate it.
2. **The CMB third peak.** A medium whose cosmological stress-energy is dust-like at $z\sim1100$ solves the peak problem the same way AeST's scalar does. A condensate is a natural dust candidate — but then its abundance ($\Omega\approx0.26$) and perturbations ($c_s^2$, free-streaming) must be computed and fit to Planck, not invoked.
3. **The $a_0$ coincidence.** If the medium's properties are set by cosmology (density, $\Lambda$, horizon scale), $a_0 \approx cH_0/2\pi \approx c\sqrt{\Lambda/3}/2\pi$ could become a derivation rather than a coincidence — the one place a medium theory could out-explain both MOND (input) and $\Lambda$CDM (no relation). Conversely, if UDO-EFT's $a_0$ is an input sitting near $cH_0/2\pi$ by hand, it inherits MOND's coincidence in full and adds nothing here.
4. **Wide binaries, potentially.** A medium with a finite coherence scale could naturally give MOND in galaxies but Newtonian (or intermediate-$\gamma$) dynamics in 10-kAU binaries — i.e. it could *predict* the Banik et al. result while keeping the RAR, something AQUAL cannot do. This requires the coherence/coupling scale to fall between $10^{-3}$ pc and $10^{3}$ pc and to be derived, not placed there after DR3.

### C. Which MOND problems a condensate inherits automatically

1. **The transition-function over-constraint** (rotation curves vs Cassini vs binaries) — any medium with a MOND limit has an effective $\nu$ and faces the same joint fit.
2. **The "CDM in disguise" audit.** If the medium is dust at recombination, collisionless in clusters, and MOND-mediating in galaxies, a referee will (fairly) ask what observable distinguishes it from CDM + a galactic coupling. The answer must be a *named, pre-registered* observable (AeST's potential oscillations; superfluid dynamical friction; a specific $\gamma_{\rm WB}$; a cluster phase-transition signature) — "it is a field, not a particle" is not an observable.
3. **Non-linear cosmology.** $\nu$HDM died in $N$-body, not on paper. Any medium cosmology that has not run (or analytically bounded) its $z=0$ cluster mass function and bulk flows carries an unpriced liability of exactly the size that killed $\nu$HDM ($>5\sigma$, clusters $\sim30\times$ too massive at the top end).
4. **Early/late-type lensing split** ($\geq6\sigma$, Brouwer et al.) — property-independent medium responses face the same problem as property-independent gravity modifications; the fix (circumgalactic gas in $g_{\rm bar}$) must be adopted or rebutted explicitly.
5. **Dwarf-spheroidal scatter** — medium theories with environmental phase dependence will be tested against the same messy dwarf data that trouble MOND, with tides as a confounder in both directions.

### D. Falsification-ready statements UDO-EFT should be forced to make

- Its $g_{\rm obs}(g_{\rm bar})$ curve, plotted over the SPARC points, with its scatter computed by Li et al.'s method.
- Its $\gamma$ for solar-neighbourhood wide binaries, and its $Q_2$ for Saturn, from the same parameter set.
- Its cluster residual: predicted $M_{\rm dyn,medium}/M_{\rm bar}$ vs radius for a Coma-like cluster, against the HIFLUGCS factor-$\sim$2 profile.
- Its CMB: which term is dust-like at recombination, its $\Omega$, $w(z)$, $c_s^2$, and the resulting third-peak height relative to Planck.
- Its lensing: $\Phi+\Psi$ for a point baryonic mass vs the lensing RAR to 1 Mpc.

---

## Frontier gaps

1. **Wide binaries are undecided and estimator-dominated.** The field's most decisive near-term test currently returns $1.43\pm0.06$ and $16\sigma$-for-Newton from the same sky. Until Gaia DR4 epoch astrometry identifies triples directly and analyses are pre-registered end-to-end, *no* galactic theory — MOND, AeST, superfluid, or UDO-EFT — can claim this arena. **This is the top frontier gap for the project:** UDO-EFT has not yet stated a wide-binary prediction at all, and DR4 will grade every theory that has one on file.
2. **No relativistic MOND has faced a full cosmological likelihood.** AeST's CMB/MPS agreement rests on selected parameter sets (2021); there is no public Planck+BAO+$f\sigma_8$+$S_8$ MCMC, no Boltzmann-code standard implementation, and no non-linear simulation. The gap between "existence proof" and "cosmology" is where TeVeS also lived for a decade.
3. **Clusters have no first-principles MOND/AeST/medium fit.** The factor-$\sim$2 residual is characterised phenomenologically (HIFLUGCS, Angus et al.), but no completion has published a hydrostatic + lensing fit to a cluster sample from its own fields. Whoever does this first — with the residual *predicted*, not added — changes the field.
4. **The AQUAL-vs-QUMOND-vs-AeST non-relativistic limit is barely discriminated.** Chae et al. (2022) EFE fits mildly prefer AQUAL; AeST's actual quasi-static limit (with its $\mu$-term and oscillations) has been solved only spherically. Disk + EFE + lensing solutions in AeST do not exist in the literature.
5. **$a_0$: constant, $\Lambda$-tracking, or $H(z)$-tracking?** High-redshift RAR/BTFR measurements (JWST-era rotation curves at $z\sim1$–$3$) can in principle separate these; current data are too noisy, and most theories have not stated which they predict. A derived $a_0(z)$ is an open, winnable prediction for a cosmological medium theory.
6. **The early/late-type lensing-RAR split** ($\geq6\sigma$) is unexplained by every property-blind theory on the table and under-discussed relative to its significance; circumgalactic gas censuses (FRB dispersion, SZ, X-ray stacking) will decide whether it is baryonic bookkeeping or new physics.
7. **Dwarf spheroidals and ultra-faints** remain a low-statistics, systematics-dominated arena where MOND, CDM and medium theories all have individual failures and no clean ensemble test exists (proper motions from Gaia/HST are slowly changing this).
8. **No medium theory has derived $P\propto\rho^3$-type non-analyticity (or its equivalent) from microphysics.** Superfluid DM postulates the phonon action that gives MOND; AeST postulates $K(Q)$; UDO-EFT, per earlier rounds, has not yet produced the $\sqrt{g_N}$ response at all. Deriving the non-analytic term — rather than inserting it — is the theoretical frontier underneath all the observational ones.

---

## Primary sources cited (selection)

Milgrom 1983, ApJ 270, 365/371/384 · Bekenstein & Milgrom 1984, ApJ 286, 7 (AQUAL) · Milgrom 2010, MNRAS 403, 886 (QUMOND) · Bekenstein 2004, PRD 70, 083509 (TeVeS) · Sanders 2018, IJMPD 27, 1847027, arXiv:1805.06804 (GW170817) · Skordis & Złośnik 2019, PRD 100, 104013, arXiv:1905.09465; 2021, PRL 127, 161302, arXiv:2007.00082 (AeST) · Verwayen, Skordis & Boehm 2024, MNRAS 531, 272, arXiv:2304.05134 (AeST spherical solutions) · Mistele et al. 2023, arXiv:2301.03499 (AeST vs lensing) · Famaey & McGaugh 2012, Living Rev. Relativ. 15, 10, arXiv:1112.3960 · Banik & Zhao 2022, Symmetry 14, 1331, arXiv:2110.06936 · McGaugh, Lelli & Schombert 2016, PRL 117, 201101 (RAR) · Li, Lelli, McGaugh & Schombert 2018, A&A 615, A3, arXiv:1803.00022 (0.057 dex) · Rodrigues et al. 2018, Nat. Astron. 2, 668; Kroupa et al., arXiv:1811.11754 (reply) · Oman et al. 2015, MNRAS 452, 3650, arXiv:1504.01437 (diversity) · Chae et al. 2020, ApJ 904, 51; 2021, ApJ 921, 104 (EFE); Chae, Lelli et al. 2022, PRD 106, 103025, arXiv:2209.07357 (AQUAL vs QUMOND) · Hees et al. 2014, PRD 89, 102002, arXiv:1402.6950 (Cassini $Q_2$); Hees, Famaey, Angus & Gentile 2016, MNRAS 455, 449, arXiv:1510.01369 · Brouwer et al. 2021, A&A 650, A113, arXiv:2106.11677 (lensing RAR) · Sanders 1999/2003 (cluster residual) · Pointecouteau & Silk 2005, ApJ 624, L37 · Angus, Famaey et al. 2008, MNRAS 387, 1470, arXiv:0709.0108 (groups/clusters) · Angus, Shan, Zhao & Famaey 2007, ApJ 654, L13, arXiv:astro-ph/0609125 (Bullet) · Clowe et al. 2006, ApJ 648, L109 (Bullet lensing) · Angus 2009, MNRAS 394, 527 (11 eV sterile $\nu$HDM) · Russell et al. 2026, arXiv:2602.21975 ($\nu$HDM $N$-body verdict) · Chae 2023, ApJ 952, 128; 2024, ApJ 960, 114 (wide binaries, anomaly) · Hernandez, Chae & Aguayo-Ortiz 2024, MNRAS 528, 729, arXiv:2312.03162 (critical review) · Pittordis & Sutherland 2023, Open J. Astrophys., arXiv:2205.02846 · Banik et al. 2024, MNRAS 527, 4573, arXiv:2311.03436 (wide binaries, Newtonian) · Berezhiani & Khoury 2016, Phys. Lett. B 753, 639, arXiv:1506.07877; 2015, PRD 92, 103510, arXiv:1507.01019 (superfluid DM) · McGaugh 2020, arXiv:2004.14402 (a priori predictions review).

*End of Academy 05.*
