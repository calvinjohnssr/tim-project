# Academy 02 — Fluid Dynamics & Plasmas: Turbulence, MHD, Magnetic Phenomenology, and Plasma Pressure in the Cosmos

**Project:** Tim Reynolds UDO-EFT audit and constructive programme
**Cluster:** (2) Fluid Dynamics & Plasmas — research-frontier tier
**Compiled:** December 16, 2026 (America/Chicago)
**Evidentiary standard:** Primary sources only — collaboration papers, original papers, and review articles by the originators. Numbers are given as published; where the literature is genuinely split, both sides are stated with their numbers. Dimensional/pressure-ladder arguments are *not* used as derivations anywhere in this file (Project Rule 29): every quantitative claim below runs from a governing equation, a measured quantity, or a published bound.

---

## Scope

The UDO-EFT core philosophy pictures the vacuum as an invisible pressure system / fluid, electromagnetism as that medium in motion, dark matter as a condensate medium, and dark energy as a thawing scalar. Any such picture, whatever its merits at the level of the gravitational action, must survive contact with the one arena where "medium" physics is *measured* rather than postulated: real astrophysical fluids and plasmas. The intracluster medium (ICM), the interstellar medium (ISM), the intergalactic medium (IGM), accretion disks, and the solar wind are fluids and plasmas whose pressures, magnetic fields, turbulence spectra, instabilities, and transport coefficients are constrained by direct observation. This file assembles that record at research depth:

1. Classical turbulence — Kolmogorov phenomenology, its one exact result, and its documented failures (intermittency).
2. MHD turbulence — Iroshnikov–Kraichnan, Goldreich–Sridhar critical balance, Boldyrev dynamic alignment, and the unresolved −5/3 vs −3/2 contest.
3. Dynamo theory — Kazantsev small-scale (fluctuation) dynamo, large-scale αΩ dynamos, saturation, and magnetic helicity constraints.
4. Plasma instabilities that govern weakly collisional media — Weibel, firehose, mirror, ion-cyclotron, Kelvin–Helmholtz, tearing/plasmoid reconnection, and the magnetorotational instability (MRI) — with thresholds as published.
5. The *measured* magnetic phenomenology of galaxies and clusters: field strengths, coherence lengths, plasma β, and the full pressure ledger (thermal, turbulent, magnetic, cosmic-ray, ram).
6. A verification and contextualisation of the project's standing Bullet Cluster computation, $p_B/p_{\rm ram}\sim10^{-4}$.
7. AGN feedback energetics — the one place where a plasma process demonstrably does gravitational-scale work.
8. Magnetic fields and structure formation: Biermann battery seeding, primordial magnetic fields (PMFs) and their CMB/BBN bounds, blazar lower bounds on void fields, magnetic pressure support.
9. Cosmic-ray transport as a pressure component: self-confinement, streaming, diffusion, and the Fermi limits on $P_{\rm CR}/P_{\rm th}$ in clusters.
10. The hurricane ↔ spiral-galaxy analogy assessed as physics.

A closing "Empirical status" synthesis, a "Project use" section that states exactly which project questions this literature arms — with the magnetic-pressure question quantified — and "Frontier gaps" complete the file.

**Notation.** $p_B = B^2/8\pi$ (cgs throughout, as in the source literature); plasma beta $\beta \equiv p_{\rm th}/p_B$; Alfvén speed $v_A = B/\sqrt{4\pi\rho}$; Lundquist number $S = Lv_A/\eta$; magnetic Reynolds number $Rm = VL/\eta$; magnetic Prandtl number $Pm = \nu/\eta = Rm/Re$.

---

## 1. Classical turbulence: what Kolmogorov proved, phenomenologised, and got wrong

### 1.1 The K41 phenomenology

Kolmogorov (1941a,b,c) postulated that at Reynolds number $Re \to \infty$, small-scale turbulence statistics are universal and determined solely by the mean energy dissipation rate $\varepsilon$ [erg g$^{-1}$ s$^{-1}$] and viscosity $\nu$. Dimensional analysis then fixes the inertial-range energy spectrum

$$E(k) = C_K\,\varepsilon^{2/3} k^{-5/3},$$

the second-order longitudinal structure function $S_2(r) = \langle(\delta u_\parallel)^2\rangle = C_2 (\varepsilon r)^{2/3}$, the Kolmogorov microscale $\eta_K = (\nu^3/\varepsilon)^{1/4}$, and the velocity scale $u_\eta = (\nu\varepsilon)^{1/4}$. The constant $C_K \approx 1.5$–$2.0$ remains, remarkably, not known to better than ~10–20% after eighty years (Sreenivasan 1995 compiled $C_K = 1.62 \pm 0.17$ from heterogeneous experiments); its precise value and even its universality across flow types are still debated in the current literature.

### 1.2 The one exact result: the 4/5 law

The single exact, assumption-light result of turbulence theory is Kolmogorov's 4/5 law, derived from the Kármán–Howarth equation under homogeneity, isotropy, stationarity, and $Re\to\infty$:

$$S_3(r) \equiv \langle (\delta u_\parallel)^3 \rangle = -\tfrac{4}{5}\,\varepsilon r \qquad (\eta_K \ll r \ll L).$$

It is exact in the same sense the project's standards demand: no closure, no modelling. It fixes $\zeta_3 = 1$ for the structure-function exponents $S_p(r) \propto r^{\zeta_p}$ and anchors every intermittency model. Any proposed "fluid" fundamental theory that produces turbulent cascades must reproduce $S_3 = -\tfrac45\varepsilon r$; it is a theorem-level checkpoint, not a fit.

### 1.3 Intermittency: the documented failure

Landau's objection (in Landau & Lifshitz, *Fluid Mechanics*) was immediate: $\varepsilon$ is itself a strongly fluctuating field, so statistics conditioned on a *mean* $\varepsilon$ cannot be universal — dissipation in real turbulence is concentrated in sparse, intense structures (vortex filaments, sheets). Experiment confirms anomalous scaling: $\zeta_p \ne p/3$ for $p \ne 3$. Representative measured values (compilation of Anselmet et al. 1984 and subsequent DNS): $\zeta_2 \approx 0.70$ (vs 2/3), $\zeta_6 \approx 1.78$ (vs 2), $\zeta_{10} \approx 2.6$ (vs 3.33). The deviations grow with $p$: high-order statistics are dominated by rarer, more violent events — the definition of intermittency.

Kolmogorov's own 1962 repair (K62, with Obukhov) introduced a locally averaged dissipation $\varepsilon_r$ assumed log-normal, giving $\zeta_p = p/3 - \tfrac{\mu}{18}p(p-3)$ with intermittency exponent $\mu \approx 0.2$–$0.25$. K62 is now understood to be *internally flawed as stated* (the log-normal assumption conflicts with the requirement that moments remain finite and with the observed behaviour at large $p$) yet numerically serviceable at low $p$. Successor frameworks:

- **β-model** (Frisch, Sulem & Nelkin 1978): fractal active volume, codimension parameter; gives linear-in-$p$ corrections, too rigid.
- **Multifractal formalism** (Parisi & Frisch 1985): spectrum of local Hölder exponents $h$, singularity spectrum $D(h)$; $\zeta_p = \min_h [ph + 3 - D(h)]$. Descriptive, not predictive — $D(h)$ is measured, not derived.
- **She–Lévêque model** (1994): log-Poisson cascade tied to filament structures, $\zeta_p = p/9 + 2[1-(2/3)^{p/3}]$; fits data to $p \sim 10$–$12$ strikingly well and is the working phenomenology, but it is a model of the cascade's geometry, not a derivation from Navier–Stokes.
- **Barenblatt–Chorin incomplete-similarity critique**: $\zeta_p$ may retain explicit $Re$-dependence ($\Phi_p(r/L, Re)$), in which case "universal" exponents are an asymptotic fiction at any accessible $Re$; Arenas & Chorin (PNAS 103, 4352, 2006) further showed that model fields matching the spectrum and skewness can yield *zero* intermittency correction to $\zeta_2$ while higher-order structure functions fail to converge at all — a warning that some "measured" exponents are statistics-limited artefacts.

**Status:** There is still no derivation of $\zeta_p$ from the Navier–Stokes equations. Turbulence remains, in the precise sense, an unsolved problem of classical physics: the cascade picture and the 4/5 law are secure; the fluctuation statistics are phenomenology fitted to experiment. Any medium-based fundamental proposal that leans on "turbulence does X" inherits this: the *mean-flux* statements are reliable, the *distribution* statements are not derivable.

### 1.4 Two-dimensional and rotating turbulence — why dimension matters

In 2D, enstrophy conservation forces an *inverse* energy cascade ($E(k)\propto k^{-5/3}$ to large scales) and a forward enstrophy cascade ($E(k)\propto k^{-3}$, Kraichnan 1967). Rotation adds inertial waves and a tendency to columnar (Taylor–Proudman) structures; rapid rotation can suppress the forward cascade. These are not curiosities: they are the reason the hurricane (§10) and the galactic disk (§10) — both quasi-2D rotating systems — cannot be reasoned about with 3D isotropic intuition.

---

## 2. MHD turbulence: anisotropy is the whole story

### 2.1 The equations and the Elsässer formulation

Incompressible MHD,

$$\partial_t \mathbf{u} + (\mathbf{u}\cdot\nabla)\mathbf{u} = -\nabla p/\rho + (\mathbf{B}\cdot\nabla)\mathbf{B}/4\pi\rho + \nu\nabla^2\mathbf{u}, \qquad \partial_t \mathbf{B} = \nabla\times(\mathbf{u}\times\mathbf{B}) + \eta\nabla^2\mathbf{B},$$

is usefully rewritten in Elsässer variables $\mathbf{z}^\pm = \mathbf{u} \pm \mathbf{B}/\sqrt{4\pi\rho}$, for which the nonlinearity is $(\mathbf{z}^\mp\cdot\nabla)\mathbf{z}^\pm$: *only counter-propagating Alfvén wave packets interact*. This single fact generates the entire phenomenology — a unidirectional Alfvén wave is an exact nonlinear solution and does not cascade at all.

### 2.2 Iroshnikov–Kraichnan (IK)

Iroshnikov (1963) and Kraichnan (1965), assuming *isotropy* and weak interactions between wave packets colliding for a time $l/v_A$, obtained a transfer time $\tau_{\rm tr} \sim \tau_{\rm nl}^2/\tau_A$ and

$$E(k) \propto (\varepsilon v_A)^{1/2} k^{-3/2}.$$

IK is internally a *weak*-turbulence theory applied as if strong; its isotropy assumption is its fatal flaw in a magnetised plasma, because a mean field $\mathbf{B}_0$ defines a direction and the cascade demonstrably proceeds almost entirely perpendicular to the *local* field.

### 2.3 Goldreich–Sridhar critical balance (GS95)

Goldreich & Sridhar (ApJ 438, 763, 1995; ApJ 485, 680, 1997) proposed that strong Alfvénic turbulence self-organises to **critical balance**: at every scale the linear Alfvén frequency equals the nonlinear turnover rate,

$$k_\parallel v_A \sim k_\perp u_\lambda \qquad (\chi \sim 1).$$

Combined with a Kolmogorov-like perpendicular cascade this yields

$$E(k_\perp) \propto k_\perp^{-5/3}, \qquad k_\parallel \propto k_\perp^{2/3} L^{-1/3}, \qquad E(k_\parallel)\propto k_\parallel^{-2},$$

i.e. eddies become ever more elongated along the field at small scales ($\ell_\parallel \gg \ell_\perp$), and the cascade is strong at all scales. Critical balance is a *conjecture* — extraordinarily successful as an organising principle (solar-wind anisotropy measurements, e.g. Horbury et al. 2008, follow $k_\parallel \propto k_\perp^{2/3}$), but not a theorem; it assumes the cascade cannot sustain $\chi \gg 1$ (eddies destroyed before a wave crosses them) and is driven back from $\chi \ll 1$ (weak cascade steepens $k_\parallel$ until balance is reached).

### 2.4 Boldyrev dynamic alignment and the −5/3 vs −3/2 contest

Boldyrev (ApJ 626, L37, 2005; ApJ 640, 1123, 2006) noted that high-resolution DNS and solar-wind spectra often sit closer to $k_\perp^{-3/2}$. His mechanism: $\delta\mathbf{u}_\lambda$ and $\delta\mathbf{b}_\lambda$ progressively *align* within the perpendicular plane, with alignment angle $\theta_\lambda \propto \lambda_\perp^{1/4}$, weakening the nonlinearity by the factor $\theta_\lambda$. The cascade then gives

$$E(k_\perp) \propto k_\perp^{-3/2}, \qquad k_\parallel \propto k_\perp^{1/2},$$

with eddies that are three-scale *sheets* ($\ell_\parallel \gg \xi_\perp \gg \lambda_\perp$). **Both sides, as published:** GS95 $-5/3$ is supported by some DNS with strong guide fields and by theoretical arguments that alignment is disrupted by reconnection at sheet thicknesses (the "reconnection-mediated" regime of Loureiro & Boldyrev 2017; Mallet et al. 2017, in which the cascade transitions at a scale where current sheets tear); Boldyrev $-3/2$ is supported by other DNS and by the tendency of measured solar-wind spectral indices to cluster between $-1.6$ and $-1.5$ at 1 AU. The honest summary for project use: the perpendicular spectral index of strong MHD turbulence is $-1.5$ to $-1.67$, *not settled at the level the project demands for a load-bearing exponent*, and the transition to a reconnection-mediated range at small scales is an active research frontier, not established theory.

### 2.5 Imbalance, helicity, and dissipation

Real astrophysical turbulence is usually *imbalanced* (unequal $\mathbf{z}^+$ and $\mathbf{z}^-$ fluxes; the solar wind near the Sun is strongly imbalanced). Imbalanced cascades pin the minority component and modify both spectra and dissipation (Lithwick, Goldreich & Sridhar 2007; Chandran 2008). Magnetic helicity $H = \int \mathbf{A}\cdot\mathbf{B}\,d^3x$ is conserved in ideal MHD up to resistive terms $\propto \eta$ — far better conserved than energy at high $Rm$ — and this conservation law, not energetics, is what throttles large-scale dynamos (§3.3). Dissipation in collisionless plasmas does not occur at a viscous scale in the fluid sense at all: the cascade continues through the ion gyroscale into a kinetic-Alfvén-wave / whistler range with spectra near $k_\perp^{-2.8}$ (solar wind, Alexandrova et al. 2009) and is absorbed by Landau damping, cyclotron resonance, and stochastic heating. **Project-relevant moral:** in the media the philosophy cares about, "the fluid" ceases to be a fluid exactly where dissipation happens. Fluid language is an inertial-range approximation with a kinetic floor.

---

## 3. Dynamo theory: how real fields are actually made

### 3.1 Anti-dynamo constraints

Cowling's theorem (1933): an axisymmetric magnetic field cannot be maintained by axisymmetric motions. Zeldovich's theorem excludes planar (2D) flows. Any working dynamo is irreducibly three-dimensional and non-axisymmetric at the field-generation scale. This matters philosophically: a spherically symmetric "medium in motion" cannot, by itself, sustain a magnetic field — symmetry-breaking structure is mandatory, not decorative.

### 3.2 The small-scale (fluctuation / Kazantsev) dynamo

Kazantsev (1968) modelled the velocity as Gaussian, homogeneous, isotropic, and δ-correlated in time. The two-point magnetic correlator $M_L(r,t)$ then obeys a closed linear PDE which maps onto a Schrödinger eigenvalue problem; growing modes exist above a critical $Rm_{\rm crit} \sim 30$–$500$ (the upper end for $Pm \ll 1$; Bhat & Subramanian and subsequent DNS), with growth rate of order the *smallest-eddy* turnover rate in the kinematic stage and magnetic spectrum

$$E_M(k) \propto k^{3/2}\,K_0(k/k_\eta), \qquad k_f \ll k \ll k_\eta,$$

peaking at the resistive scale $k_\eta$. Properties established by theory and DNS (Schekochihin et al. 2004; Haugen et al. 2004; Brandenburg & Subramanian, Phys. Rep. 417, 1, 2005):

- Growth is *fast* — e-folding on eddy times, not rotation times — and needs no rotation, no stratification, no helicity. It is the default magnetiser of turbulent plasmas.
- The kinematic field is *folded*: direction reverses on the resistive scale while field strength varies on the viscous scale; the field is strongly intermittent (a small volume fraction carries most of the energy).
- Saturation occurs when Lorentz forces back-react at the viscous scale first ("fold-by-fold" saturation, Schekochihin et al.), then the magnetic peak migrates to larger scales over many large-eddy times, ending near equipartition with the turbulence, $B^2/8\pi \sim \tfrac12\rho u^2$ at the outer scale, in the $Pm \gtrsim 1$ regime.
- At $Pm \ll 1$ (liquid-metal and some plasma regimes) $Rm_{\rm crit}$ rises steeply and saturation levels fall — the ICM has formally $Pm \gg 1$ under Spitzer transport, but Braginskii/kinetic effects complicate the mapping (§4.4).

Brandenburg & Zhou (2022) clarified the spectral taxonomy: Batchelor $k^4$ on super-forcing scales in the kinematic stage, Kazantsev $k^{3/2}$ within/below the inertial range, and a Saffman $k^2$ spectrum developing on large scales in saturation — evidence of long-range correlations being *built* by the saturated dynamo, a point relevant to claims that cluster fields are coherent: coherence is an outcome of saturation dynamics over Gyr, not an initial condition.

### 3.3 The large-scale (mean-field) dynamo and the helicity catastrophe

Mean-field electrodynamics (Steenbeck, Krause & Rädler 1966; Moffatt 1978) splits $\mathbf{B} = \bar{\mathbf{B}} + \mathbf{b}$ and obtains

$$\partial_t \bar{\mathbf{B}} = \nabla\times(\bar{\mathbf{U}}\times\bar{\mathbf{B}} + \alpha\bar{\mathbf{B}} - \eta_t \nabla\times\bar{\mathbf{B}}),$$

with $\alpha \approx -\tfrac{\tau}{3}\langle \mathbf{u}\cdot\nabla\times\mathbf{u}\rangle$ (kinetic helicity) and $\eta_t \approx \tfrac{\tau}{3}\langle u^2\rangle$. Differential rotation (the Ω effect) shears poloidal into toroidal field; helical turbulence (α effect) regenerates poloidal from toroidal: the αΩ dynamo of galactic disks, with growth times ~$10^8$–$10^9$ yr and predicted large-scale pitch angles and parity that match observed galactic fields qualitatively (Beck et al. 1996).

The catastrophe: in a closed or periodic system, magnetic helicity conservation forces the α effect to be quenched catastrophically, $\alpha \propto 1/(1 + Rm\,\bar{B}^2/B_{\rm eq}^2)$ (Gruzinov & Diamond 1994; Cattaneo & Vainshtein 1992), because small-scale helicity of the opposite sign accumulates. The accepted escape is *helicity flux* through open boundaries (galactic winds/fountains; Vishniac & Cho 2001; Kleeorin et al. 2002; Brandenburg & Subramanian 2005). **Status:** large-scale galactic dynamos are the standard interpretation of ordered galactic fields, but the saturation mechanism in a given galaxy is not observationally settled; the fluctuation dynamo alone, plus compression and shear ordering, remains a live competitor for parts of the phenomenology (see the "both sides" note in §6.2).

### 3.4 What dynamo theory forbids

Three hard constraints any medium picture must respect:

1. **No free field from symmetry.** Cowling/Zeldovich: ordered large-scale fields require broken symmetries and (for mean-field action) net helicity fluxes.
2. **Saturation is at most equipartition with the driving motions**, $p_B \lesssim \tfrac12\rho u^2$, and usually well below it on large scales. A dynamo cannot make magnetic pressure exceed the kinetic energy density of the flow that drives it. This is an energy-conservation ceiling, and it will be used quantitatively in §7 and §12.
3. **Timescales.** Fluctuation dynamo: fast (eddy times). Large-scale ordering: many rotation periods — for clusters, Gyr. A young or rapidly assembled system cannot be assumed to host ordered μG fields "because medium."

---

## 4. Plasma instabilities of the weakly collisional media

The ICM and IGM are *weakly collisional*: Coulomb mean free paths $\lambda_{\rm mfp} \sim 1$–$20$ kpc in cluster cores (for $n_e \sim 10^{-2}$ cm$^{-3}$, $T\sim5$ keV: $\lambda_{\rm mfp}\approx 10$ kpc order) — comparable to the scales of interest, while particle gyroradii are $\rho_i \sim 10^{9}$ cm (ions, μG fields) — *thirteen orders of magnitude smaller*. The plasma is therefore magnetised (gyrotropic) but barely collisional: pressure becomes a tensor, $p_\perp \ne p_\parallel$ with respect to the local $\mathbf{B}$, and the correct fluid closure is Braginskii (1965) MHD, regulated by kinetic microinstabilities. This regime — not ideal MHD and not hydrodynamics — is the actual physics of the project's favourite systems.

### 4.1 Pressure-anisotropy instabilities: firehose and mirror

Conservation of the first adiabatic invariant $\mu = mv_\perp^2/2B$ under slow field changes drives anisotropy: stretching/strengthening $\mathbf{B}$ raises $p_\perp/p_\parallel$; bending/weakening does the reverse (Chew–Goldberger–Low double-adiabatic theory, 1956). The anisotropy is bounded by instabilities (Gary 1993; Hellinger 2007; Kunz et al.):

- **Firehose** ($p_\parallel > p_\perp$): the effective tension of a bent field line, $B^2/4\pi - (p_\parallel - p_\perp)$, goes negative when

$$p_\parallel - p_\perp > \frac{B^2}{4\pi} \qquad \Longleftrightarrow \qquad \Delta \equiv \frac{p_\perp}{p_\parallel} - 1 \;\lesssim\; -\frac{2}{\beta_\parallel}.$$

Alfvén waves become pure-growing kink-like modes that scatter particles and restore tension.
- **Mirror** ($p_\perp > p_\parallel$):

$$\frac{p_\perp}{p_\parallel} - 1 \;>\; \frac{1}{\beta_\perp} \qquad \Longleftrightarrow \qquad \Delta \gtrsim \frac{1}{\beta},$$

producing non-propagating mirror structures (magnetic bottles) that trap particles; at higher $\beta_\perp$ and moderate anisotropy the ion-cyclotron instability competes and typically sets the tighter bound in the solar wind (observed distributions in the solar wind sit inside the mirror/firehose/ion-cyclotron threshold triangle — direct in-situ confirmation, Bale et al. 2009).

**Consequence (Kunz, Schekochihin & Stone 2014; Kunz et al. 2020):** in a high-β plasma the anisotropy is pinned to $|\Delta p|/p \sim 1/\beta$, so the *effective* (Braginskii) viscosity and conductivity are self-organised: microinstabilities scatter particles at whatever rate keeps the plasma marginally stable. The ICM's transport coefficients are therefore not Spitzer values and not free parameters — they are set by kinetic physics at the gyroscale. Recent Braginskii-MHD simulations of sloshing cluster cores with instability limiters find effective viscosities well below Spitzer over much of the core volume, with consequences for cold-front survival (§4.3).

### 4.2 Weibel instability: field from nothing

Weibel (1959): an unmagnetised plasma with temperature anisotropy $T_\perp > T_\parallel$ (or counter-streaming beams) is unstable to purely growing, filamentary transverse modes with wavenumber $k \sim \omega_{p}/c$ times anisotropy factors; currents filament, and magnetic field grows on the *plasma skin-depth scale* $c/\omega_{pi}$ until particle trapping saturates it at a fraction of equipartition with the anisotropic thermal energy. Fully kinetic simulations (e.g. Zhou et al. 2023, ApJ — "Magnetogenesis in a collisionless plasma: from Weibel instability to turbulent dynamo," arXiv:2308.01924) demonstrate the complete chain in silico: driven motions → phase-mixing → anisotropy → Weibel seed fields → magnetisation → stretching/folding dynamo, with firehose/mirror regulation thereafter. Weibel is also the leading field generator at collisionless shocks (relativistic shocks in GRBs; non-relativistic structure-formation shocks, Medvedev & Loeb 1999). **Its scale is the catch:** Weibel makes field at $c/\omega_{pi} \sim 10^{7}$–$10^{8}$ cm in the ICM — dynamically irrelevant until a dynamo has processed it across ~15 decades of scale. It solves the *seed existence* problem, not the *strength/coherence* problem.

### 4.3 Kelvin–Helmholtz at cold fronts: a measured transport probe

Cold fronts — contact discontinuities with density/temperature jumps over widths *smaller than the Coulomb mean free path* (Markevitch & Vikhlinin 2007) — should be shredded by Kelvin–Helmholtz instability (KHI) given the shear across them. The dispersion relation for a magnetised shear layer,

$$\gamma^2 = \frac{\rho_1\rho_2}{(\rho_1+\rho_2)^2}(\mathbf{k}\cdot\Delta\mathbf{U})^2 - \frac{(\mathbf{k}\cdot\mathbf{B}_1)^2 + (\mathbf{k}\cdot\mathbf{B}_2)^2}{2\pi(\rho_1+\rho_2)},$$

shows magnetic tension stabilises modes with $\mathbf{k}\parallel\mathbf{B}$; viscosity stabilises small scales. Observations split both ways and thereby *measure* the microphysics:

- Many sloshing fronts (e.g. A3667, Perseus outer fronts) are smooth over tens of kpc → suppression by viscosity and/or a draped, amplified field layer along the front (magnetic draping, Lyutikov 2006; Asai et al. 2007 — field swept up and stretched over a moving body until $p_B$ locally approaches the ram/thermal pressure *in a thin layer*, the one systematic exception to volume-averaged β ≫ 1, and a purely local one).
- NGC 1404's leading edge in Fornax shows sub-kpc KHI eddies, bounding the isotropic viscosity to $<5\%$ of Spitzer and the ordered field there to $<5\,\mu$G (Su et al. 2017, arXiv:1612.00535).
- Perseus shows a ~50 kpc "bay" interpreted as a giant KHI roll (Walker et al. 2017, arXiv:1705.00011).
- Braginskii-MHD simulations with microinstability limiters (ZuHone et al.; 2024–2026 sloshing studies) reproduce the mixed phenomenology only when viscosity is anisotropic and instability-limited — isotropic Spitzer viscosity over-suppresses KHI everywhere, inviscid models over-produce it.

### 4.4 Reconnection: Sweet–Parker fails, plasmoids and turbulence fix it

Resistive reconnection at the Sweet–Parker rate $v_{\rm in}/v_A = S^{-1/2}$ is catastrophically slow at astrophysical $S \sim 10^{12}$–$10^{20}$ ($10^{-6}$–$10^{-10}$). The established fast channels:

- **Petschek (1964):** compact diffusion region + standing slow shocks, rate $\sim \pi/(8\ln S) \sim 0.01$–$0.1$ — but requires localised (anomalous) resistivity; uniform-resistivity MHD collapses back to Sweet–Parker (Biskamp 1996).
- **Plasmoid instability** (Loureiro, Schekochihin & Cowley 2007; Bhattacharjee et al. 2009): any sheet with $S \gtrsim S_c \sim 10^4$ tears into a plasmoid chain; the statistical steady state reconnects at $\sim 0.01\,v_A$, nearly $S$-independent. This is now the default resistive-MHD answer.
- **Collisionless/Hall:** at ion scales the Hall term decouples ion and electron flows; kinetic simulations and MMS observations converge on $\sim 0.1\,v_A$.
- **Turbulent reconnection** (Lazarian & Vishniac 1999): stochastic field-line wandering broadens the outflow; rate set by turbulence, independent of $\eta$ — likely the relevant regime in the turbulent ICM/ISM, and the mechanism that lets the fluctuation dynamo escape its own folded-field topology and lets GS95/Boldyrev cascades dissipate through tearing sheets.

**Project moral:** magnetic topology in a real plasma is *not* frozen on interesting timescales; fields reconnect at 1–10% of $v_A$ regardless of how large $S$ is. A medium picture that needs permanent, un-reconnecting field/flux structures over cosmic time is contradicted by plasma physics; one that uses reconnection as its dissipation valve is aligned with it.

### 4.5 The magnetorotational instability — the strongest "weak field" in physics

Balbus & Hawley (1991, ApJ 376, 214; Rev. 1998), rediscovering Velikhov (1959) / Chandrasekhar (1960): a *weak* field destabilises any differentially rotating flow with $d\Omega^2/dR < 0$ — precisely the Rayleigh-stable case. Local dispersion gives maximum growth

$$\gamma_{\max} = \tfrac12\left|\frac{d\Omega^2}{d\ln R}\right|^{1/2}\cdot 2 = \tfrac34\Omega \quad \text{(Keplerian)},$$

at wavelength $\lambda_{\max} \approx 2\pi v_A/\Omega$, *independent of field strength* provided $\lambda_{\max}$ fits in the disk ($v_A \lesssim c_s$) and $Rm$ is adequate. Saturation is MHD turbulence whose Maxwell stress $-\langle B_R B_\phi\rangle/4\pi$ dominates the Reynolds stress ~3–4:1 and transports angular momentum outward with Shakura–Sunyaev $\alpha \sim 0.01$–$0.1$ (zero-net-flux) to ~0.1–0.3 (net vertical flux). The MRI is the single best example in astrophysics of a dynamically negligible-pressure field ($p_B/p_{\rm th} \sim 10^{-2}$–$10^{-4}$ in disks) controlling the entire evolution — *through tension and instability, not pressure*. This distinction is load-bearing for §12.

---

## 5. The measured magnetic phenomenology: clusters

### 5.1 Methods and their assumptions — read this before quoting any field strength

Three observables, three different model dependencies:

1. **Faraday rotation measures (RM).** $\mathrm{RM} = 0.812 \int n_e\,[\mathrm{cm^{-3}}]\; B_\parallel\,[\mu\mathrm{G}]\; dl\,[\mathrm{kpc}]$ rad m$^{-2}$. RM measures the *density-weighted, line-of-sight, signed* field. Converting RM scatter to $|B|$ requires an assumed field power spectrum / cell size — the dominant systematic in the whole subject.
2. **Synchrotron emission** (radio halos, relics, galactic disks). Surface brightness $\propto n_{\rm CRe} B_\perp^{1+\alpha}$; extracting $B$ requires the cosmic-ray electron density, conventionally via *equipartition/minimum-energy* assumptions — an assumption, not a measurement, good to a factor ~2–3.
3. **Inverse-Compton hard X-rays / γ-rays** and **cold-front / shock geometry** give cross-checks (and mostly lower limits or consistency ranges).

### 5.2 Clusters: the numbers as published

- **Carilli & Taylor (ARA&A 40, 319, 2002)** — the canonical review: cluster fields of order a few μG, with RM gradients on 10–30 kpc scales in sources like Cygnus A (RM from −3400 to +4300 rad m$^{-2}$) proving an intracluster Faraday screen.
- **Clarke, Kronberg & Böhringer (2001)**, statistical RM study of 16 clusters: tangled fields of $(5\text{–}10)\,(l/10\,\mathrm{kpc})^{-1/2}\,\mu$G permeating the inner ~500 kpc, covering factor ~unity — note the explicit degeneracy: halve the assumed cell size $l$ and the inferred field rises by $\sqrt2$.
- **Govoni & Feretti (Int. J. Mod. Phys. D 13, 1549, 2004)** and **Feretti et al. (Space Sci. Rev. 166, 2012)**: typical volume-averaged fields ~1–5 μG in merging clusters; cool cores reach central values of ~10–40 μG (e.g. Hydra A, A2199-class systems) where compression and cooling concentrate flux.
- **Subramanian, Shukurov & Haugen (MNRAS 366, 1437, 2006)**: fluctuation-dynamo models reproduce RM ~100–200 rad m$^{-2}$ with rms field ~2 μG intermittent on 20–30 kpc — i.e. the observed RM statistics do *not* require ordered cluster-wide fields; a saturated fluctuation dynamo suffices.
- **Radio halos** (synchrotron, equipartition): ~0.5–2 μG averaged over ~Mpc volumes; **relics** at merger shocks: ~1–5 μG post-shock (compression of upstream ~0.1–1 μG).
- **Coherence lengths:** RM structure functions and halo modelling give tangling scales ~5–20 kpc for the dominant component in cluster cores, with field power spectra in Coma fitted by Kolmogorov-like slopes over ~2–35 kpc (Bonafede et al. 2010). There is no observation requiring — or showing — a cluster-scale *uniform* field.

### 5.3 Plasma β in the ICM

With $n_e \sim 10^{-2}$ cm$^{-3}$, $kT \sim 5$ keV in cores, $p_{\rm th} = (n_e+n_i)kT \approx 1.6\times10^{-10}$ erg cm$^{-3}$; with $B = 3\,\mu$G, $p_B = 3.6\times10^{-13}$ erg cm$^{-3}$:

$$\beta = p_{\rm th}/p_B \sim 100\text{–}400 \ \text{(cores)}, \qquad \beta \sim 50\text{–}200 \ \text{(typical quoted range)},$$

rising to $10^3$–$10^4$ in outskirts (lower $B$, and $B$ falling slower/faster than $\sqrt{p_{\rm th}}$ depending on the system). The standard one-line summary in the cold-front literature (ZuHone & Roediger 2016): $B \sim 0.1$–$10\,\mu$G "corresponding to a magnetic pressure which is roughly a few percent of the thermal pressure" — a few percent is the *generous* (low-β, core, high-B) end; the volume-typical figure is ~1%. Magnetic pressure is, however, comparable to the *turbulent* pressure (§7), which is why fields matter for transport and stability while being negligible for hydrostatic support.

### 5.4 Galaxies: the contrasting case

In galactic disks the field is dynamically *significant* — the one environment where $p_B$ genuinely competes:

- Milky Way total field from synchrotron (equipartition): $6 \pm 2\,\mu$G locally, ~$10 \pm 3\,\mu$G at $R=3$ kpc; regular component ~$4\,\mu$G from polarisation, ~$1.5\,\mu$G from pulsar RMs (the factor ~2–3 spread *is* the systematic; Beck 2001, Space Sci. Rev. 99, 243; Beck 2009).
- Spiral arms of external galaxies: total fields 10–30 μG, up to ~35 μG; regular fields strongest in *interarm* "magnetic arms" up to ~15 μG; starburst nuclei 50–100+ μG.
- In the ISM, $p_B \sim p_{\rm CR} \sim p_{\rm turb} \sim$ (a few)$\times10^{-12}$ erg cm$^{-3}$ — near-equipartition among the non-thermal components and comparable to thermal pressure in the diffuse ISM. This three-way equipartition is measured (Boulares & Cox 1990 and successors), and it is *local to disks*: it does not export to clusters, filaments, or voids, where β rises by 2–7 orders of magnitude.

---

## 6. The pressure ledger of the ICM, and the Bullet Cluster computation

### 6.1 The full ledger (cool-core / typical cluster values)

| Component | Pressure (erg cm$^{-3}$) | Fraction of thermal | Primary evidence |
|---|---|---|---|
| Thermal gas ($n_e\!=\!10^{-2}$, $kT\!=\!5$ keV) | $\sim1.6\times10^{-10}$ | 1 | X-ray bremsstrahlung + SZ |
| Turbulent (Perseus core, Hitomi) | $\lesssim 6\times10^{-12}$ | **4%**, <8% incl. shear | Hitomi Collab., Nature 535, 117 (2016): $\sigma_{\rm los}=164\pm10$ km s$^{-1}$ at 30–60 kpc |
| Turbulent (merging clusters, simulations + surface-brightness fluctuations) | — | ~5–20% at $R_{500}$, rising outward | Gaspari, Churazov, and successors |
| Magnetic ($B=1$–$10\,\mu$G) | $4\times10^{-14}$–$4\times10^{-12}$ | **0.03%–3%** (β ~ 50–400) | RM, halos (§5) |
| Cosmic-ray protons | — | **<1.25–1.4%** (50-cluster Fermi stack); <1.7% Coma; <3% Coma/Norma in hadronic models | Fermi-LAT Collab., ApJ 787, 18 (2014); Arlen et al. 2012; Pinzke & Pfrommer |
| Ram pressure (merger, $v\sim3000$–$4500$ km s$^{-1}$) | $\sim10^{-9}$–$10^{-8}$ in the shock region | 10–100× thermal locally | Rankine–Hugoniot from X-ray jumps |

Two ledger entries deserve emphasis because they are *direct*:

- **Hitomi (2016)** measured ICM gas motions spectroscopically for the first time: line-of-sight dispersion $164 \pm 10$ km s$^{-1}$ in the Perseus core, turbulent pressure support **4% or less** of thermodynamic pressure (at most ~8% including the resolved shear gradient). Hydrostatic masses in cores need only small non-thermal corrections *there*; XRISM is now extending this to more systems, with early results consistent with ~few–10% levels.
- **Fermi-LAT non-detections** of π⁰-decay γ-rays cap the cosmic-ray proton pressure at the percent level in clusters (§9). The ICM is, to within a few percent in every non-thermal channel measured, a *thermal-pressure-dominated* plasma.

### 6.2 Verification: $p_B/p_{\rm ram}$ in the Bullet Cluster (1E 0657−56)

**Standing project computation:** $p_B/p_{\rm ram} \sim 10^{-4}$. **Verdict: correct as an order of magnitude for canonical core parameters; the defensible published-parameter range is $10^{-5}$–$10^{-2}$, and no defensible parameter choice brings it near unity.** Working:

Published inputs. Shock speed from the Mach $\mathcal{M} = 3.0 \pm 0.4$ bow shock and pre-shock sound speed: $v_{\rm sh} \approx 4700$ km s$^{-1}$ (Markevitch et al. 2006). The subcluster *galaxy/gas-core* infall speed is lower and disputed: ~2700 km s$^{-1}$ from the shock jump conditions applied self-consistently (Springel & Farrar 2007 argue the shock speed overstates the bullet's own velocity; the timing/lensing analyses span ~2700–4500 km s$^{-1}$). Pre-/post-shock electron densities in the bullet region: $n_e \sim 10^{-3}$–$10^{-2}$ cm$^{-3}$. Field: no direct RM measurement exists *in the Bullet's shock region specifically* — a genuine gap (§13); cluster-typical values $B \sim 1$–$10\,\mu$G must be imported, with shock compression able to raise the post-shock tangential component by up to the compression ratio (~3).

Computation. $p_B = B^2/8\pi$: $4.0\times10^{-14}$ (1 μG), $3.6\times10^{-13}$ (3 μG), $4.0\times10^{-12}$ (10 μG) erg cm$^{-3}$.
$p_{\rm ram} = \rho v^2$ with $\rho \approx 1.9\,n_e m_p$ (fully ionised, cosmic abundances):

| $n_e$ (cm$^{-3}$) | $v$ (km s$^{-1}$) | $p_{\rm ram}$ (erg cm$^{-3}$) | $p_B/p_{\rm ram}$, $B$=3 μG | $p_B/p_{\rm ram}$, $B$=10 μG |
|---|---|---|---|---|
| $10^{-3}$ | 4500 | $6.4\times10^{-10}$ | $5.6\times10^{-4}$ | $6.2\times10^{-3}$ |
| $3\times10^{-3}$ | 4500 | $1.9\times10^{-9}$ | $1.9\times10^{-4}$ | $2.1\times10^{-3}$ |
| $10^{-2}$ | 4500 | $6.4\times10^{-9}$ | $5.6\times10^{-5}$ | $6.2\times10^{-4}$ |
| $10^{-2}$ | 2700 | $2.3\times10^{-9}$ | $1.6\times10^{-4}$ | $1.7\times10^{-3}$ |

So the standing $10^{-4}$ sits mid-range (dense gas, few-μG field). Even the most field-friendly corner (diffuse gas, 10 μG, slow infall) reaches only ~$10^{-2}$, and shock compression (×3 in $B$, ×9 in $p_B$, in a thin post-shock layer) moves a *local* ratio to at most ~$10^{-1}$ transiently. **Contextualisation:** this is exactly what the Bullet's morphology already says — the gas was ram-pressure stripped and shocked into a Mach-3 bow shock while the lensing mass passed through; if magnetic pressure were within even one order of magnitude of ram pressure, the field would have mediated the collision (cushioning, draping-dominated morphology, suppressed shock) in ways the X-ray image excludes. The Bullet is simultaneously (i) the cleanest demonstration that the dominant gravitating component is collisionless and (ii) a direct empirical demonstration that magnetic pressure is a ~$10^{-4}$ perturbation on the dynamics of the largest collisions in the universe. Any model in which "the medium's magnetic pressure" does the work of separating or supporting cluster-scale mass distributions fails this number by ~4 orders of magnitude.

### 6.3 Where magnetic pressure *does* reach parity — exhaustively

For completeness, the known exceptions, all local or disk-confined: (a) ISM equipartition (§5.4); (b) magnetic draping layers at cold fronts and around moving galaxies, where $p_B \to p_{\rm ram}$ *in a layer thinner than the draping scale* — by construction a surface effect that cannot supply volume support; (c) radio lobes/cavities, where the *relativistic plasma* (field + cosmic rays together) is near pressure balance with the ICM — that is AGN-inflated bubble physics (§7), with total cavity enthalpy $4pV$ dominated by the particle component under most compositions; (d) solar-wind and magnetospheric plasmas (β ~ 0.1–10) — small-scale systems with no cluster analogue. There is no measured astrophysical system in which volume-filling magnetic pressure supports a self-gravitating structure against gravity or ram pressure at the order-unity level.

---

## 7. AGN feedback energetics: plasma doing gravitational-scale work — mechanically, not by pressure support

The cooling-flow problem: ICM cores with cooling times $\ll$ Hubble time should deposit $10^2$–$10^3\,M_\odot$ yr$^{-1}$ of cold gas; XMM-Newton RGS spectroscopy finds almost no gas cooling below ~$T_{\rm vir}/3$ (Peterson et al. 2001, 2003). The resolution is mechanical AGN feedback (McNamara & Nulsen, ARA&A 45, 117, 2007; Fabian 2012):

- Jets inflate cavities (bubbles) of relativistic plasma. Cavity enthalpy for a relativistic fluid: $E_{\rm cav} = \frac{\gamma}{\gamma-1}pV = 4pV$. Dividing by the buoyant rise time gives cavity powers $P_{\rm cav} \sim 10^{42}$–$10^{46}$ erg s$^{-1}$ across groups and clusters.
- **The balance:** in the Bîrzan et al. (2004) / Rafferty et al. (2006) samples, $P_{\rm cav}$ (at $4pV$) tracks the X-ray cooling luminosity $L_{\rm cool}$ within scatter of ~an order of magnitude across three decades — heating ≈ cooling, self-regulated: cooling feeds accretion, accretion powers jets, jets reheat. Perseus: jet power $\sim 10^{44}$–$10^{45}$ erg s$^{-1}$ (weak-shock estimate $\sim 10^{45}$ erg s$^{-1}$, Fabian et al. 2006, 2011); MS 0735.6+7421 is the extreme: $\sim 10^{62}$ erg total, $\sim 10^{46}$ erg s$^{-1}$.
- Energy reaches the ICM via weak shocks ($\mathcal{M}\sim1.2$–$1.5$), sound waves/ripples (Perseus: Fabian et al. 2003, 2017 — viscous dissipation of sound is a candidate distributed heating channel), turbulent mixing, and bubble uplift of low-entropy gas and metals (the Fe-radius/jet-power correlation).

**Project relevance, stated precisely:** AGN feedback is the existence proof that *plasma processes can do work at the scale of the deepest potential wells in the universe* — but the work is done by **mechanical energy injection from a central engine at a rate matched to cooling**, transported by shocks, sound, and turbulence, and *thermalised*. It is not done by a static magnetic or medium pressure supporting the atmosphere: the atmosphere remains thermal-pressure-supported (Hitomi: non-thermal ≤ ~8%) while being *heated* by the plasma process. A medium-based model that wants plasma to matter gravitationally should copy this architecture — energy throughput, not pressure support — because that is the only architecture the data show working.

---

## 8. Seeding and primordial fields: the allowed window is ~15 orders wide and ~3 orders constrained

### 8.1 Biermann battery: the guaranteed floor

Generalised Ohm's law contains the Biermann term: where electron pressure and density gradients are misaligned, $\nabla p_e \times \nabla n_e \ne 0$, an electric field arises that cannot be balanced electrostatically, driving currents and hence field *from exactly zero*:

$$\frac{\partial \mathbf{B}}{\partial t}\bigg|_{\rm Biermann} = -\frac{c\,k_B}{e}\,\frac{\nabla T_e \times \nabla n_e}{n_e} \qquad (\text{plus the usual induction terms}).$$

Kulsrud et al. (ApJ 480, 481, 1997) showed structure-formation shocks generate $\sim 10^{-21}$ G by $z\sim3$ in protogalactic regions (up to $\sim10^{-19}$ G in some geometries, Govoni & Feretti review); laser-plasma experiments have produced scaled Biermann seed fields in the laboratory (Gregori et al., Nature 481, 480, 2012). The battery is *inevitable* physics — no exotic input — but its output is 15 orders of magnitude below observed galactic fields; everything between $10^{-21}$ G and μG is dynamo amplification (§3), which requires the turbulence, the time, and (for ordering) the helicity fluxes. Note for the philosophy: the battery term is a *pressure-gradient* effect — the one place in plasma physics where "pressure of the medium" literally creates electromagnetism — and its quantitative output is $10^{-21}$ G. Pressure gradients create fields; they create *tiny* fields.

### 8.2 Primordial magnetic fields: bounds as published

For a stochastic PMF with comoving amplitude $B_{1\,\mathrm{Mpc}}$ (smoothed on 1 Mpc) and spectral index $n_B$ ($n_B \approx -3$: near scale-invariant; $n_B = 2$: causal/Batchelor, phase-transition fields):

- **BBN (Grasso & Rubinstein, Astropart. Phys. 3, 95, 1995; Kahniashvili et al.):** magnetic energy density must satisfy $\rho_B \lesssim 0.1\,\rho_{\rm rad}$ at nucleosynthesis → effective field $B_{\rm eff} \lesssim 8.4\times10^{-7}$ G (present-day comoving equivalent); equivalently $B \lesssim 10^{11}$–$10^{12}$ G at $T\sim10^9$ K. This is a bound on the *total* magnetic energy, robust and generation-mechanism-independent.
- **Planck 2015 XIX (A&A 594, A19, 2016; arXiv:1502.01594):** from CMB power spectra, $B_{1\,\mathrm{Mpc}} < 4.4$ nG (95% CL, non-helical), $< 5.6$ nG (maximally helical); near scale-invariant: $< 2.0$ nG, tightening to $< 0.9$ nG when PMF effects on the ionisation history are included; non-Gaussianity channels all give $< 5$ nG; passive-tensor bispectrum $< 2.8$ nG. Planck 2018-era updates and **Planck + SPT B-modes (Paoletti & Finelli lineage; Zucca et al. 2019)**: marginalised $B_{1\,\mathrm{Mpc}} < 3.3$ nG (Planck) → $< 1.5$ nG (Planck+SPT); scale-invariant $< 1.2$ nG (non-helical) / $< 1.1$ nG (helical); for $n_B = 2$, $B_{1\,\mathrm{Mpc}} < 0.002$ nG — but that is a statement about the 1-Mpc smoothed amplitude of a blue spectrum, corresponding to $B_{\rm eff} < 100$ nG, consistent with the BBN ceiling. Quoting the 0.002 nG figure without the spectral-index context is the standard error in this literature; the project will not make it.
- **Faraday rotation of extragalactic sources:** homogeneous-component bounds ~$10^{-9}$–$10^{-10}$ G on Gpc coherence (older, model-dependent); modern RM-grid work (SKA precursors) is pushing stochastic-field limits toward the Planck range.
- **Blazar lower bounds (the other side of the window):** Neronov & Vovk (Science 328, 73, 2010): non-observation of GeV cascade emission from TeV blazars (Fermi + H.E.S.S.) implies void fields $B \gtrsim 3\times10^{-16}$ G for coherence length $\lambda_B \gtrsim 1$ Mpc, strengthening as $\lambda_B^{-1/2}$ for smaller $\lambda_B$. **Both sides:** Dermer et al. (2011) and Taylor et al. (2011) relax this to $\gtrsim 10^{-18}$ G when finite blazar activity times are imposed; Broderick, Chang & Pfrommer (2012) argued beam-plasma instabilities could drain the cascade and void the bound entirely; subsequent kinetic work (e.g. Shalaby et al.; Alves Batista & Saveliev reviews) finds the instability saturates too weakly to fully suppress the cascade in realistic void conditions, and the Fermi-LAT collaboration's dedicated IGMF analysis (ApJS 2023-era) reports lower bounds in the $10^{-16}$–$10^{-15}$ G range for Mpc coherence under stated duty-cycle assumptions. **Status: a void field of order $10^{-16}$ G is favoured but not proven; $10^{-18}$ G is the conservative floor.** Either way: the IGMF in voids, if primordial, sits ~10 orders below cluster fields — voids were never dynamo-processed, which is precisely why they are diagnostic.
- **Inflationary magnetogenesis caveat (theorem-level):** generating $n_B \approx -3$ fields during inflation requires breaking conformal invariance of electromagnetism (Turner & Widrow 1988; Ratra 1992, $f^2(\phi)F_{\mu\nu}F^{\mu\nu}$), and the viable parameter space is squeezed by backreaction and strong-coupling problems (Demozzi, Mukhanov & Rubinstein 2009). A "medium" model that sources primordial fields must name its conformal-invariance-breaking mechanism and survive these two named obstructions.

### 8.3 Magnetic fields and structure formation

- **Pressure support:** a PMF at the Planck ceiling ($B_{1\,\mathrm{Mpc}} \sim$ few nG, i.e. $p_B \sim 10^{-19}$ erg cm$^{-3}$ comoving) contributes $\sim 10^{-7}$ of the thermal pressure of the photoionised IGM and $\sim 10^{-10}$ of cluster thermal pressure. It cannot support, delay, or meaningfully perturb structure formation by pressure. Its real effects are subtler: Lorentz-force-driven (ambipolar / MHD-wave) heating of the IGM, suppression of small-scale power via magnetic Jeans length ($\lambda_{B,J} \sim v_A\sqrt{\pi/G\rho}$ — sub-kpc for nG fields), and altered recombination (clumping) — all percent-level-or-below corrections at allowed amplitudes, actively searched for in 21-cm and Lyman-α data, none detected.
- **What fields actually do to structure:** they are *passengers amplified by it* — adiabatic compression ($B \propto \rho^{2/3}$ for isotropic collapse) takes nG seeds to ~0.1 μG in cluster cores; shocks, turbulence, and the fluctuation dynamo do the rest (simulations: Ryu et al. 2008; Vazza et al. 2014–2018 find final cluster fields depend weakly on seed amplitude above $\sim10^{-12}$ G comoving — the dynamo erases seed memory, cf. §3.2).

---

## 9. Cosmic rays as a pressure component, and their transport

### 9.1 The transport problem

Cosmic rays (CRs) are a relativistic, nearly collisionless population coupled to the plasma only through magnetic fluctuations at their gyroradius $r_g = E/(eB) \sim 10^{12}$ cm for GeV protons in μG fields. Two transport paradigms (Zweibel 2017, Phys. Plasmas 24, 055402; Ruszkowski & Pfrommer 2023):

- **Extrinsic turbulence:** CRs scatter on the pre-existing MHD cascade; transport is field-aligned diffusion with $\kappa_\parallel$ set by the turbulence level at $r_g$ — complicated by the GS95 anisotropy, which suppresses resonant scattering and is a genuine unsolved problem (Chandran 2000 proposed fast-mode scattering as the remedy).
- **Self-confinement / streaming:** for $E \lesssim 300$ GeV (where most CR energy sits), CRs drifting faster than $v_A$ excite resonant Alfvén waves (gyroresonant streaming instability, Wentzel 1968; Kulsrud & Pearce 1969), scatter on their own waves, and end up *streaming* down their pressure gradient at $\sim v_A$, with flux $F_{\rm CR} \propto v_A P_{\rm CR}$. Wave damping (ion-neutral, nonlinear Landau, turbulent) then (i) sets the effective diffusivity above $v_A$-streaming and (ii) transfers CR energy to gas heat at rate $H = \mathbf{v}_A\cdot\nabla P_{\rm CR}$ — collisionless heating with no analogue in a single-fluid picture. Non-resonant (Bell 2004) current-driven instability dominates near strong shocks and amplifies fields upstream of supernova remnants to ~100 μG — measured via X-ray rim widths, and the reason young SNRs are the exception to "fields are weak."

CR fluid closure: $\gamma_{\rm CR} = 4/3$, $P_{\rm CR} = e_{\rm CR}/3$; in the ISM $P_{\rm CR} \approx p_B \approx p_{\rm turb}$ (§5.4), and CR pressure gradients drive galactic winds (Breitschwerdt et al.; Uhlig et al. 2012; Salem & Bryan 2014) — CRs do real dynamical work *in disks*, where their pressure is order-unity of the total. Transport coefficients remain the weak link: Galactic $\kappa \sim 10^{28}$–$10^{29}$ cm² s$^{-1}$ at GeV (from B/C ratios) is measured only for the Milky Way's environment.

### 9.2 Clusters: the Fermi verdict

Hadronic CR protons in clusters are confined for a Hubble time and must produce π⁰-decay γ-rays. They are not seen. Published caps on the volume-averaged ratio within $R_{200}$:

- Fermi-LAT 50-cluster joint analysis (Ackermann et al., ApJ 787, 18, 2014): $\langle P_{\rm CR}/P_{\rm th}\rangle < 1.25\%$–$1.4\%$ (morphology-dependent), excluding hadronic injection efficiencies >21% in the Pinzke–Pfrommer universal model.
- Coma specifically: <1.7% (Fermi; Arlen et al. 2012, ApJ 757, 123), <3% in the Pinzke et al. sample analysis; stacking of 78 clusters (Huber et al. lineage): $P_{\rm CR}/P_{\rm th} \lesssim 4\%$.
- Radio halos require CR *electrons* (or re-accelerated secondaries) but at energy densities $\sim10^{-3}$–$10^{-2}$ of thermal.

So in clusters, the complete non-thermal pressure budget — magnetic (~1%) + CR protons (<~1.4%) + turbulent (~4% core; up to ~10–20% outskirts in mergers) — sums to ≲10% typically, consistent with hydrostatic-vs-lensing mass biases of ~10–20% at $R_{500}$–$R_{200}$ and *inconsistent* with any non-thermal component replacing a major fraction of the gravitating mass's required support. (Caveat honestly noted: hydrostatic bias also absorbs calibration and geometry systematics; the bound is a budget, not a single clean measurement.)

---

## 10. The hurricane ↔ spiral-galaxy analogy, assessed as physics

The analogy is visually irresistible — both are spirals in rotating frames — and it appears in the project's source material. Assessed mechanism by mechanism:

### 10.1 What a hurricane actually is

A tropical cyclone is a **thermodynamic heat engine** (Emanuel 1986, 1991): air spirals inward at near-constant $T_s$ absorbing ocean enthalpy (WISHE — wind-induced surface heat exchange feedback), ascends moist-adiabatically in the eyewall, radiates to space at $T_o \approx 200$ K, and descends outside. Maximum potential intensity:

$$V_{\max}^2 = \frac{C_k}{C_D}\,\frac{T_s - T_o}{T_o}\,(k_0^* - k_a),$$

with $C_k/C_D \sim 0.5$–$1$, efficiency factor $(T_s-T_o)/T_o \sim 0.5$, and enthalpy disequilibrium $k_0^*-k_a \sim 10$–$20$ kJ kg$^{-1}$. Absolute angular momentum $M = rv + \tfrac12 f r^2$ is approximately conserved above the boundary layer; the secondary circulation (in–up–out) is frictionally driven Ekman pumping plus convective heating. Essentials: **compressible, moist-thermodynamic, dissipative, driven by an external heat reservoir, finite-lived (days), maintained against friction by continuous enthalpy input, with an eye (a vorticity/pressure minimum structure) and no self-gravity.** Remove the ocean (landfall) and it dies in ~a day. Its spiral bands are convective rainbands organised by the vortex — material features advected by the flow.

### 10.2 What a spiral galaxy actually is

A galactic disk is a **self-gravitating, collisionless-plus-gas, differentially rotating system with no external reservoir and no significant dissipation for the stellar component**. The winding problem: with a flat rotation curve $\Omega \propto R^{-1}$, any *material* arm winds to pitch angle $<1°$ within a few Gyr — arms cannot be material. The Lin–Shu (1964) resolution: arms are **density waves** — a pattern rotating at a single pattern speed $\Omega_p$ while stars and gas stream *through* it — governed by the WKB dispersion relation

$$(\omega - m\Omega)^2 = \kappa^2 - 2\pi G\Sigma_0 |k| + k^2 c_s^2,$$

with epicyclic frequency $\kappa$ ($\kappa = \sqrt2\,\Omega$ for a flat curve), corotation at $\Omega = \Omega_p$, and Lindblad resonances at $\Omega_p = \Omega \mp \kappa/m$ bounding the wave zone; Toomre $Q = \kappa c_s/(\pi G\Sigma_0) \sim 1$–$2$ in real disks. **Both sides, as the literature stands:** quasi-stationary density waves are the standard account for grand-design spirals (especially tidally driven, e.g. M51), but swing amplification (Goldreich & Lynden-Bell 1965; Julian & Toomre 1966 — transient amplification factors 10–100 in cool disks) plus recurrent transient spirals (Sellwood & Carlberg 1984; Sellwood 2011) fit much of the simulation and Gaia-era phenomenology, and measured $\Omega_p$ in several galaxies varies with radius, contradicting a single rigid pattern. The honest status: spiral structure is some superposition of wave modes and transient swing-amplified features; "one eternal density wave" is not established.

Angular-momentum transport in disks is by (i) gravitational torques from spirals/bars (the dominant channel for the gas and for disk evolution — Lynden-Bell & Kalnajs 1972: waves transport angular momentum outward at resonances, carrying *negative* angular momentum density inside corotation), and (ii) MRI turbulence in the ionised gas component (§4.5) with $\alpha \sim 0.01$–$0.1$ locally. There is no Ekman layer, no surface drag against a reservoir, and no Carnot cycle: nothing is being "powered."

### 10.3 Verdict on the analogy

| Feature | Hurricane | Spiral galaxy | Shared physics? |
|---|---|---|---|
| Spiral morphology | Convective bands in a vortex | Density-wave / swing-amplified pattern | Morphology only |
| Rotation | Near-solid-body core, $v\propto r$ inside RMW; $v \sim r^{-1/2}$…$r^{-1}$ outside | Differential, $\Omega \propto R^{-1}$ (flat curve) | Opposite shear sign in the core region |
| Pattern vs material | Bands are material/convective | Arms are (mostly) pattern, matter streams through | **No — inverted** |
| Energy source | Ocean enthalpy flux (external) | None (stars collisionless; gas cools radiatively) | No |
| Sustaining balance | Carnot work vs surface friction | Self-gravity vs rotation/pressure (Jeans/Toomre) | No |
| Angular momentum | Conserved per parcel (above BL); imported from $f$-plane reservoir | Transported outward by wave torques/MRI; total conserved internally | Different bookkeeping |
| Lifetime | Days; dies without reservoir | Gyr; patterns recurrent | No |
| Eye / centre | Pressure minimum, calm eye | Central mass concentration / bar; no eye analogue | No |
| Governing instability | Conditional/WISHE convective feedback | Jeans/Toomre, swing, MRI, bar instabilities | No |

**What survives:** both are rotating fluids in which spiral patterns are the natural morphology of shear + a pattern-forming instability, and both are usefully described in a rotating frame with an angular-momentum budget. That is a *kinematic rhyme*, not a dynamical analogy. Using hurricane energetics (heat-engine efficiency, enthalpy disequilibrium, surface exchange coefficients) as a template for galactic dynamics imports three things galaxies do not have — an external heat reservoir, a frictional surface, and moist thermodynamics — and misses the three things that actually run galaxies: self-gravity, collisionless dynamics, and wave–particle (resonant) angular-momentum exchange. **As physics, the analogy fails; as a picture of "spirals happen in rotating systems," it is true and empty.** Any project argument that needs the analogy to carry quantitative weight (efficiencies, pressure deficits, inflow rates) should be flagged and rebuilt on the Lin–Shu / Lynden-Bell–Kalnajs machinery instead.

---

## 11. Empirical status — synthesis

**Established (multiple independent methods / direct measurement):**
- The ICM is a high-β (β ~ 50–400), weakly collisional, Braginskii-regime plasma; thermal pressure dominates every measured non-thermal component by ~2 orders of magnitude in clusters.
- Cluster fields: tangled, ~1–5 μG typical (cores to tens of μG in cool cores), coherence ~5–20 kpc. Galactic disk fields: ~5–15 μG, dynamically significant *in disks only*.
- Turbulent pressure in a relaxed core: 4% (Hitomi, direct spectroscopy).
- CR proton pressure in clusters: <~1.4% (Fermi, stacking).
- $p_B/p_{\rm ram} \sim 10^{-4}$ in the Bullet (verified §6.2, range $10^{-5}$–$10^{-2}$).
- AGN cavity power ≈ cooling luminosity over 3 decades — mechanical feedback is real and self-regulated.
- Biermann battery operates and yields ~$10^{-21}$ G seeds; fluctuation dynamo amplifies seeds to near-equipartition with turbulence on eddy times; helicity conservation throttles mean-field dynamos absent fluxes.
- PMF window: $B_{\rm eff} \lesssim 8.4\times10^{-7}$ G (BBN, total energy), $B_{1\,\mathrm{Mpc}} \lesssim$ few nG (Planck), void fields $\gtrsim 10^{-18}$–$10^{-16}$ G (blazars, disputed at the factor-100 level).
- Firehose/mirror thresholds pin pressure anisotropy at $|\Delta p|/p \sim 1/\beta$ in high-β plasmas (solar-wind in-situ confirmation; ICM consistency via cold fronts).
- Fast reconnection (~0.01–0.1 $v_A$) is universal in practice via plasmoids/Hall/turbulence; Sweet–Parker is never the operative rate in nature.

**Phenomenology, not derivation (use, but do not load-bear):**
- All intermittency corrections to K41 ($\zeta_p$ from models, not Navier–Stokes).
- Critical balance (a conjecture with excellent but not universal empirical support).
- Equipartition field estimates (factor ~2–3 systematics wherever used).

**Genuinely unsettled (both sides live):**
- MHD spectral index $-5/3$ (GS95) vs $-3/2$ (Boldyrev dynamic alignment), and the reconnection-mediated transition.
- Blazar IGMF lower bound: $10^{-16}$ G (Neronov–Vovk) vs $10^{-18}$ G (duty-cycle-corrected) vs voided-by-instabilities (Broderick et al., largely but not unanimously rebutted).
- Spiral structure: quasi-stationary density waves vs transient recurrent swing-amplified modes (probably a mix, galaxy-dependent).
- ICM effective viscosity/conduction: Braginskii-with-limiters is the leading framework; the suppression factors below Spitzer are system-dependent and only now being measured (NGC 1404: <5% Spitzer isotropic-equivalent).
- Large-scale dynamo saturation in real galaxies (helicity-flux models) vs fluctuation-dynamo-plus-ordering accounts of galactic fields.
- Bullet subcluster velocity (2700 vs ~4500 km s$^{-1}$) — propagates a factor ~3 into $p_{\rm ram}$ and does not touch any conclusion in §6.2.

---

## 12. Project use — exact questions this cluster arms

**Q1. Can magnetic pressure do any of the work the philosophy assigns to the medium — supporting, separating, or holding up cluster/galaxy-scale structures?**
Quantified answer: **No, short by 2–4 orders of magnitude in every system where the philosophy needs it, with three named local exceptions.**
- Hydrostatic support in clusters: $p_B/p_{\rm th} \sim 1/\beta \sim 0.3$–$3\%$ (β ~ 50–400). To replace thermal support, fields of 30–100 μG *volume-filling* would be required; RM and halo data exclude them by an order of magnitude in $B$ (two in $p_B$).
- Merger dynamics: $p_B/p_{\rm ram} \sim 10^{-4}$ (Bullet, §6.2, verified; range $10^{-5}$–$10^{-2}$). Magnetic pressure did not measurably mediate the best-observed cluster collision in the sky.
- The dynamo ceiling (§3.4): no known amplifier can push $p_B$ above the kinetic energy density of its driving flow; in clusters that flow is itself only ~4–20% of thermal. Magnetic pressure is therefore capped at ≲ a few % of thermal *by energy conservation applied to the measured turbulence*, independent of seed assumptions.
- Exceptions, all bounded: ISM equipartition in disks ($p_B \sim p_{\rm th,diffuse}$ — real, and the *only* volume-filling case); draping layers (surface, not volume); AGN cavities (particle+field relativistic plasma inflated by a central engine — an energy-throughput phenomenon, §7).
- **Where fields genuinely rule is not pressure but tension, topology, and transport:** MRI (a $10^{-2}$–$10^{-4}$ pressure-ratio field controls accretion entirely, §4.5), anisotropic conduction/viscosity (a μG field makes transport tensorial at β ~ 100 because gyroradii are 13 orders below mean free paths), reconnection (topology change at 0.01–0.1 $v_A$), and CR confinement. If the project's medium is to have magnetic-like agency, the defensible template is *tension/transport agency at negligible pressure* — the MRI template — not pressure support.

**Q2. What must the medium picture respect from plasma physics? (Hard constraints checklist)**
1. **β bookkeeping:** any component assigned pressure $p_X$ in a cluster must fit the measured budget: thermal ~94–99%, everything else ≲ few % each (Hitomi + Fermi + RM). A new medium component with order-unity pressure in clusters is excluded by hydrostatic-vs-lensing consistency at the same level.
2. **Anisotropy limits:** in any magnetised weakly collisional regime, $|\Delta p|/p \lesssim 1/\beta$ (firehose/mirror). A medium whose stress is strongly anisotropic at high β is kinetically unstable and will be scattered back to marginality — this applies to condensate-medium stresses by analogy of structure (anisotropic stress in a near-collisionless medium is generically instability-bounded), and the project should expect the same regulation in any kinetic completion of UDO-EFT.
3. **Reconnection:** flux/topology is not conserved over cosmic times in a plasma; rates 0.01–0.1 $v_A$ are unavoidable once current sheets thin below the plasmoid threshold $S \sim 10^4$.
4. **Dynamo ceilings and times:** fields (or field-like order) cannot exceed equipartition with their driving motions, cannot arise from axisymmetric motion alone (Cowling), and large-scale ordering takes many dynamical times.
5. **Seed honesty:** pressure-gradient (Biermann-type) generation from zero gives $10^{-21}$ G-class outputs. "The medium's motion makes the field" is true at $10^{-21}$ G and needs ~15 orders of dynamo amplification — with the turbulence, Reynolds numbers, and Gyr timescales that amplification demonstrably requires.
6. **PMF window:** any primordial field-like component of the medium must satisfy $B_{\rm eff} \le 8.4\times10^{-7}$ G (BBN), $B_{1\,\mathrm{Mpc}} \lesssim$ few nG (Planck), and is *invited* (not required) to be $\gtrsim10^{-16}$ G in voids (blazars). A medium that predicts a homogeneous field above $10^{-7}$ G today is dead on nucleosynthesis alone.
7. **Fluid closure has a floor:** below the ion gyroscale the fluid picture fails and kinetics takes over (Landau damping, mirror/firehose, Weibel). A fundamental "fluid vacuum" must either specify its kinetic completion or accept that its fluid equations are inertial-range approximations with a dissipation mechanism it has not named — the same open wound classical turbulence carries (§1.3, §2.5), inherited, not solved.
8. **Hurricane template barred:** §10.3 — no heat-engine energetics, no surface-exchange coefficients, no enthalpy-disequilibrium numbers may be imported into galactic arguments. Galactic pattern dynamics runs on Lin–Shu dispersion, Lindblad resonances, and Lynden-Bell–Kalnajs torques.

**Q3. Where does plasma physics *help* the philosophy? (Constructive assets)**
- **AGN feedback (§7)** is the working proof that a plasma process can regulate the largest bound structures — via energy throughput matched to cooling. A constructive UDO-EFT variant that routes dark-sector influence through an *energy-exchange* channel (rather than a pressure-support channel) is shaped like the one plasma mechanism observed to work at cluster scale.
- **The MRI template (§4.5):** negligible-pressure fields with order-unity dynamical consequences through tension + instability. If the medium's influence is to be large while its pressure is small (as the β budget forces), MRI-style coupling — where the medium's *gradients* (of Ω, of entropy) are the free-energy source and the medium supplies the coupling — is the only demonstrated architecture.
- **Self-regulation at marginal stability (§4.1):** high-β plasmas pin themselves to instability thresholds; the macroscopic transport is then set by the threshold, not by microphysical rates. A medium model with a marginal-stability attractor could explain *why* its effective transport coefficients take universal values — a genuinely promising structural idea, and a falsifiable one.
- **Biermann-type generation (§8.1):** "pressure gradients of the medium generate electromagnetism" is real physics with a known coefficient ($-ck_B\nabla T_e\times\nabla n_e/(e n_e)$). It is also a calibration of how *weak* such generation is without amplification — both the asset and the warning in one equation.

**Q4. Registered checks for future paper rounds (apply mechanically)**
- Any claim of magnetic/medium pressure support in clusters: demand the implied β and compare to β ~ 50–400 (cores) — reject if the claim needs β ≲ 10 volume-filling.
- Any use of the Bullet Cluster: $p_B/p_{\rm ram}$ must come out $\sim10^{-4}$ (accept $10^{-5}$–$10^{-2}$); a derivation landing near unity has an arithmetic or input error — find it before anything else.
- Any primordial-field claim: check against BBN $8.4\times10^{-7}$ G (eff.), Planck few-nG at 1 Mpc, and state $n_B$; a bound quoted without $n_B$ is incomplete.
- Any spiral/hurricane analogy carrying numbers: flag under §10.3.
- Any "turbulence" claim: mean-flux (K41/4-5-law) statements are load-bearing; exponent/intermittency statements beyond $\zeta_3 = 1$ are phenomenology — grade accordingly.

---

## 13. Frontier gaps

1. **No direct field measurement in the Bullet Cluster's shock/draping region.** The $10^{-4}$ verification imports cluster-typical $B$; a dedicated RM grid behind 1E 0657−56 (feasible with MeerKAT/SKA-era polarimetry) would convert the project's standing computation from "canonical parameters" to "measured in situ." This is the single most project-relevant open measurement in this cluster.
2. **ICM transport coefficients are still not measured, only bounded system-by-system.** XRISM velocity maps plus cold-front statistics across a *sample* (not Perseus alone) are needed before Braginskii-with-limiters graduates from framework to fact; until then every ICM simulation's viscosity is a prescription.
3. **The MHD spectral index and the reconnection-mediated cascade.** $-5/3$ vs $-3/2$ at asymptotically high $Rm$ is unresolved after 20 years of DNS; the transition scale to tearing-mediated cascade in ICM conditions ($S \sim 10^{15+}$, $Pm \gg 1$) is extrapolated, never simulated.
4. **The void IGMF.** The $10^{-16}$ vs $10^{-18}$ G question — i.e., whether voids are magnetised at a level requiring primordial origin — awaits CTA-era cascade/halos measurements and a settled treatment of beam-plasma instability saturation. It is the cleanest future discriminator between primordial and astrophysical magnetogenesis, and hence between several medium cosmologies.
5. **CR transport coefficients outside the Milky Way.** $\kappa_\parallel$ in the ICM/CGM is inferred, not measured; the extrinsic-vs-self-confinement balance in clusters is open, and with it the true CR pressure *distribution* (the Fermi caps are volume averages under assumed spatial templates).
6. **Dynamo saturation at $Pm \ll 1$ and in Braginskii plasmas.** Kazantsev theory assumes a Newtonian viscous cutoff; the ICM's anisotropic, instability-limited viscosity changes the viscous-scale structure the fluctuation dynamo feeds on. A Kazantsev theory for Braginskii MHD does not yet exist in closed form.
7. **Spiral structure's basic ontology** (standing waves vs transient modes) remains open in the Gaia era — any project argument that needs a definite answer here is ahead of the field.
8. **Intermittency from first principles.** $\zeta_p$ for $p \ne 3$ has no derivation from Navier–Stokes after 80 years. It is the standing reminder, filed here deliberately, of the difference between a phenomenology that works and a theory that derives — the exact difference Project Rule 29/30 audits enforce on UDO-EFT itself.

---

## Key primary sources (selection)

Kolmogorov (1941) Dokl. Akad. Nauk SSSR 30, 301; 32, 16 · Landau & Lifshitz, *Fluid Mechanics* §34 · Kolmogorov (1962) J. Fluid Mech. 13, 82 · She & Lévêque (1994) Phys. Rev. Lett. 72, 336 · Arenas & Chorin (2006) PNAS 103, 4352 · Iroshnikov (1963) Astron. Zh. 40, 742 · Kraichnan (1965) Phys. Fluids 8, 1385 · Goldreich & Sridhar (1995) ApJ 438, 763; (1997) ApJ 485, 680 · Boldyrev (2005) ApJ 626, L37; (2006) ApJ 640, 1123 · Loureiro & Boldyrev (2017) ApJ 850, 182 · Kazantsev (1968) Sov. Phys. JETP 26, 1031 · Brandenburg & Subramanian (2005) Phys. Rep. 417, 1 · Steenbeck, Krause & Rädler (1966) Z. Naturforsch. 21a, 369 · Cattaneo & Vainshtein (1992) ApJ 396, L31 · Balbus & Hawley (1991) ApJ 376, 214; (1998) Rev. Mod. Phys. 70, 1 · Braginskii (1965) Rev. Plasma Phys. 1, 205 · Weibel (1959) Phys. Rev. Lett. 2, 83 · Gary (1993) *Theory of Space Plasma Microinstabilities* · Kunz, Schekochihin & Stone (2014) Phys. Rev. Lett. 112, 205003 · Zhou et al. (2023) ApJ (arXiv:2308.01924) · Loureiro, Schekochihin & Cowley (2007) Phys. Plasmas 14, 100703 · Lazarian & Vishniac (1999) ApJ 517, 700 · Carilli & Taylor (2002) ARA&A 40, 319 · Clarke, Kronberg & Böhringer (2001) ApJ 547, L111 · Govoni & Feretti (2004) Int. J. Mod. Phys. D 13, 1549 · Feretti et al. (2012) Astron. Astrophys. Rev. 20, 54 · Subramanian, Shukurov & Haugen (2006) MNRAS 366, 1437 · Bonafede et al. (2010) A&A 513, A30 · Beck (2001) Space Sci. Rev. 99, 243 · Hitomi Collaboration (2016) Nature 535, 117 · Markevitch et al. (2006) ApJ 648, L109 · Springel & Farrar (2007) MNRAS 380, 911 · Markevitch & Vikhlinin (2007) ARA&A 45, 597 · Su et al. (2017) ApJ 834, 74 (arXiv:1612.00535) · Walker et al. (2017) MNRAS 468, 2506 · McNamara & Nulsen (2007) ARA&A 45, 117 · Bîrzan et al. (2004) ApJ 607, 800 · Rafferty et al. (2006) ApJ 652, 216 · Fabian (2012) ARA&A 50, 455 · Fermi-LAT Collaboration (2014) ApJ 787, 18 · Arlen et al. (2012) ApJ 757, 123 · Kulsrud et al. (1997) ApJ 480, 481 · Gregori et al. (2012) Nature 481, 480 · Grasso & Rubinstein (1995) Astropart. Phys. 3, 95 · Planck Collaboration (2016) A&A 594, A19 (arXiv:1502.01594) · Paoletti & Finelli / Planck+SPT PMF analyses (2019–2020) · Neronov & Vovk (2010) Science 328, 73 · Dermer et al. (2011) ApJ 733, L21 · Broderick, Chang & Pfrommer (2012) ApJ 752, 22 · Ratra (1992) ApJ 391, L1 · Demozzi, Mukhanov & Rubinstein (2009) Phys. Lett. B 680, 305 · Zweibel (2017) Phys. Plasmas 24, 055402 · Kulsrud & Pearce (1969) ApJ 156, 445 · Bell (2004) MNRAS 353, 550 · Emanuel (1986) J. Atmos. Sci. 43, 585; (1991) Annu. Rev. Fluid Mech. 23, 179 · Lin & Shu (1964) ApJ 140, 646 · Goldreich & Lynden-Bell (1965) MNRAS 130, 125 · Julian & Toomre (1966) ApJ 146, 810 · Lynden-Bell & Kalnajs (1972) MNRAS 157, 1 · Sellwood & Carlberg (1984) ApJ 282, 61 · Toomre (1964) ApJ 139, 1217.

*End of Academy 02. Companion clusters cover gravity/dark-sector theory, scalar-field cosmology, and quantum foundations; this file is the standing reference for every fluid, plasma, turbulence, and magnetism claim in future UDO-EFT rounds.*
