# Academy 01 — Condensed Matter of Media: Superfluidity, Bose–Einstein Condensation, and the Superfluid / Fuzzy Dark-Matter Literature in Full

**Project:** Tim Reynolds UDO-EFT audit and constructive build (v4)
**Cluster:** (1) Condensed Matter of Media
**Date of study:** 2026-12-16
**Standard:** Primary sources only where a number is load-bearing. Collaboration papers, PDG-style reviews, and original papers are cited with authors, year, and arXiv id or DOI where obtainable. Disputed results are reported on both sides with numbers as published. No secondary summary is treated as a measurement.

---

## Scope note

UDO-EFT, as posed by Tim Reynolds, replaces particle dark matter with a medium: a complex scalar $\Phi$ that is CDM-like dust in the early universe and in hot clusters, and that condenses into a superfluid pressure core in cool spirals; dark energy is a separate thawing scalar, $\Lambda = 0$, no particle DM. The founding intuition — vacuum as an invisible pressure system / fluid, particles as bubbles / defects in the fluid, electromagnetism as the medium in motion — is an analogue-gravity / superfluid-vacuum intuition, not a standard QFT postulate. This study does **not** re-litigate that intuition in general (that belongs to the analogue-gravity cluster). It does the narrower, harder job:

1. State, at derivation level, what superfluidity and BEC actually are in condensed-matter and field theory: Gross–Pitaevskii (GP) theory, Bogoliubov spectrum, Landau criterion, two-fluid hydrodynamics, the $P(X)$ Goldstone EFT and its relativistic completions, vortices and topological defects.
2. State the finite-temperature machinery any $\Phi$ that changes phase must supply: finite-$T$ effective potential, thermal mass, symmetry restoration / non-restoration, critical-temperature estimates, order of the transition, Kibble–Zurek defect formation, and — for a quasi-2D disk — why the Berezinskii–Kosterlitz–Thouless (BKT) transition is and is not relevant.
3. Give the superfluid dark matter (SFDM) literature **in full**: the Berezhiani–Khoury construction, its finite-$T$ equation of state, its rotation-curve work, and then its problems — clusters, lensing, merging clusters, the need in relativistic completions for a separate CDM-like component, wide binaries, CMB/BBN — with the critiques and the replies both on the record.
4. Give the neighbouring fuzzy / BEC dark matter (FDM/BECDM) literature: Schrödinger–Poisson system, soliton cores, core–halo relation, and the mass bounds that have essentially closed the canonical $10^{-22}\,\mathrm{eV}$ window for a *single-component, gravity-only* model — because any $\Phi$ with an ultralight mass inherits a version of those bounds unless its interactions or its fraction change the transfer function.
5. End with what this arms for the project, and what the literature does **not** settle.

A warning that runs through everything below: **condensation $\ne$ superfluidity, and superfluidity $\ne$ MOND.** An ideal Bose gas condenses and has Landau critical velocity $v_c=0$. A superfluid needs a gapless spectrum with $\min_p \epsilon(p)/p > 0$. A MOND-like force needs, in addition, a very specific non-analytic phonon Lagrangian *and* a direct phonon–baryon coupling that is not derived from the condensate's own interactions in the original papers — it is postulated. Keeping those three steps separate is the single most useful discipline this cluster gives the audit.

---

## 1. The condensate: Gross–Pitaevskii theory

### 1.1 Order parameter and off-diagonal long-range order

A Bose condensate is defined not by "many particles in the ground state" as a slogan but by off-diagonal long-range order (ODLRO, Penrose & Onsager 1956; Yang 1962): the one-body density matrix

$$\rho_1(\mathbf{x},\mathbf{x}') = \langle \hat\Psi^\dagger(\mathbf{x}')\hat\Psi(\mathbf{x})\rangle \;\xrightarrow{|\mathbf{x}-\mathbf{x}'|\to\infty}\; \Psi^*(\mathbf{x}')\Psi(\mathbf{x}) \ne 0,$$

with $\Psi(\mathbf{x},t)=\sqrt{n_0}\,e^{i\theta}$ the order parameter, $n_0$ the condensate density, $\theta$ the phase. Spontaneous breaking of the global $U(1)$ particle-number symmetry, $\Psi\to e^{i\alpha}\Psi$, is the field-theory statement of the same fact. The phase gradient is the superfluid velocity,

$$\mathbf{v}_s = \frac{\hbar}{m}\nabla\theta,$$

which is irrotational, $\nabla\times\mathbf{v}_s=0$, everywhere $\Psi\ne 0$. All of superfluid hydrodynamics, vortex quantization, and the phonon Goldstone mode follow from those two sentences plus an equation of state. Any $\Phi$ in UDO-EFT that is called a "condensate" must specify: what $U(1)$ (or other) symmetry, what charge density sustains the finite-density state, and whether ODLRO is claimed in 3D, in a disk, or only locally. Without that, "condensate" is a metaphor, not a phase.

### 1.2 The Gross–Pitaevskii equation

For a dilute, weakly interacting Bose gas at $T\simeq 0$, mean-field (Hartree) theory with a contact pseudopotential $g\,\delta(\mathbf{x}-\mathbf{x}')$, $g=4\pi\hbar^2 a_s/m$, $a_s$ the $s$-wave scattering length, gives the time-dependent GP equation (Gross 1961, *Nuovo Cimento* 20, 454; Pitaevskii 1961, *Sov. Phys. JETP* 13, 451):

$$i\hbar\,\partial_t\Psi = \left[-\frac{\hbar^2\nabla^2}{2m} + V_{\rm ext}(\mathbf{x}) + g|\Psi|^2\right]\Psi, \qquad \int |\Psi|^2 d^3x = N.$$

Stationary states $\Psi=\psi\,e^{-i\mu t/\hbar}$ obey $\mu\psi=[-\hbar^2\nabla^2/2m + V_{\rm ext}+g|\psi|^2]\psi$, with $\mu$ the chemical potential, $\mu = gn$ for a uniform system. GP is a *classical field equation for the order parameter*, valid when $n a_s^3 \ll 1$ (dilute) and occupation of the condensate mode is macroscopic. It is not a fundamental relativistic equation, and it knows nothing about gravity except through $V_{\rm ext}$ — in astrophysics $V_{\rm ext}\to m\Phi_N$, the Newtonian potential, giving the Gross–Pitaevskii–Poisson system (see §8 for the fuzzy-DM form).

Two length/energy scales are already fixed by GP:

- **Healing length** $\xi = \hbar/\sqrt{2mng} = 1/\sqrt{8\pi n a_s}$: the distance over which $|\Psi|$ heals from 0 (at a wall or vortex core) to its bulk value, from balancing quantum pressure $\hbar^2/2m\xi^2$ against interaction energy $gn$. Near a hard wall $n(x)=n\tanh^2(x/\sqrt2\,\xi)$. $\xi$ sets the vortex core radius.
- **Sound speed** $c_s = \sqrt{gn/m} = \sqrt{(\partial P/\partial\rho)}$ for the GP equation of state $P = \tfrac12 g n^2$ (in energy-density units $P\propto \rho^2$). Note the exponent: **ordinary two-body contact interactions give $P\sim\rho^2$, i.e. polytropic index $n_{\rm pol}=1$.** This matters enormously in §6, because MOND phenomenology in SFDM requires $P\sim\rho^3$.

Corrections beyond GP: Lee–Huang–Yang (1957) quantum-fluctuation correction $\propto (na_s^3)^{1/2}$ to the energy; at finite $T$, Hartree–Fock–Bogoliubov / Popov approximations, with the Hohenberg–Martin dilemma (a conserving approximation is not gapless, a gapless one is not conserving) resolved in the Yukalov–Yukalova scheme used by Sharma, Khoury & Lubensky (2019) for SFDM — see §6.4.

Madelung form: writing $\Psi=\sqrt{n}\,e^{i\theta}$, GP splits into continuity, $\partial_t n + \nabla\cdot(n\mathbf{v}_s)=0$, and an Euler equation with an extra **quantum pressure** (Bohm) term $-\frac{\hbar^2}{2m}\frac{\nabla^2\sqrt n}{\sqrt n}$. That term — absent in classical hydrodynamics, dominant on the scale $\xi$ — is what supports FDM solitons and what Tim's "pressure system" language must reproduce if $\Phi$ is to behave as a GP condensate rather than as a classical perfect fluid. A classical fluid with a polytropic $P(\rho)$ and no quantum-pressure / gradient term is a different theory with different small-scale structure.

### 1.3 Bogoliubov spectrum: where phonons come from

Linearising GP about a uniform condensate, $\Psi = (\sqrt{n_0}+\delta\hat\Psi)e^{-i\mu t/\hbar}$, and diagonalising by the Bogoliubov transformation (Bogoliubov 1947, *J. Phys. USSR* 11, 23) gives quasiparticles ("bogolons") with

$$\epsilon(p) = \sqrt{\frac{p^2}{2m}\left(\frac{p^2}{2m}+2gn\right)}, \qquad\text{i.e.}\qquad \hbar\omega_k = \sqrt{\varepsilon_k(\varepsilon_k+2gn)},\;\; \varepsilon_k=\hbar^2k^2/2m.$$

Limits:

- $k\xi \ll 1$ (phonon regime): $\epsilon \simeq c_s p$, gapless, linear — the Goldstone mode of the broken $U(1)$.
- $k\xi \gg 1$ (free-particle regime): $\epsilon \simeq p^2/2m + gn$.

The crossover is at $k\sim \xi^{-1}$. This single formula is the template for every phonon claim in the project: **a claimed phonon dispersion must state its low-$k$ slope ($c_s$), its high-$k$ behaviour, and the crossover scale, and must be gapless if it is a Goldstone of a broken continuous symmetry in 3D at $T=0$.** A gapped "phonon", or a dispersion postulated only in a narrow $k$-window with no UV completion, is a red flag the audit should name as such.

For strongly interacting $^4$He the spectrum is not Bogoliubov's: it has the phonon branch at low $p$, a maxon maximum, and a **roton minimum** at $p_0/\hbar \approx 1.9\,\text{\AA}^{-1}$ with gap $\Delta/k_B \approx 8.6\,\mathrm{K}$ (neutron scattering; Landau 1941/1947 phenomenology, Feynman–Cohen theory). The roton, not the phonon, sets helium's Landau critical velocity (§2). Lesson for UDO-EFT: the *full* $\epsilon(p)$, not just its phonon slope, decides dissipation, normal density, and critical velocity. A $\Phi$ model that specifies only $c_s$ has not specified its superfluidity.

---

## 2. Superfluidity proper: Landau criterion and the two-fluid model

### 2.1 Landau criterion

Landau (1941, *J. Phys. USSR* 5, 71) asked when a body moving through the fluid at velocity $\mathbf{v}$ can create an excitation of energy $\epsilon(p)$ and momentum $\mathbf{p}$. Energy–momentum conservation in the $M\to\infty$ limit gives creation possible only if $v\cos\theta = \epsilon(p)/p$ for some $p$, hence dissipationless flow iff

$$v < v_c = \min_p \frac{\epsilon(p)}{p}.$$

Consequences, each a usable audit test:

- Free particles, $\epsilon=p^2/2m$: $v_c=0$ — **an ideal (non-interacting) condensate is not a superfluid.**
- Bogoliubov spectrum: $v_c = c_s$.
- $^4$He phonon–roton spectrum: $v_c \approx 58$–$60\,\mathrm{m\,s^{-1}}$, set by the roton minimum — far below the phonon slope, and in practice vortex nucleation lowers the *observed* critical velocity in channels by orders of magnitude. Landau's $v_c$ is an upper bound, not a prediction of the dissipative onset in a real geometry.

For SFDM / UDO-EFT the analogue is merger and infall dynamics: Berezhiani & Khoury themselves list, as a signature, "merger dynamics that depend on the infall velocity vs phonon sound speed" — subsonic (w.r.t. $c_s$) mergers should show interference / frictionless passage, supersonic mergers should shock and dissipate. Any $\Phi$ core model must therefore publish its $c_s(\rho,T)$ profile, not just a core radius, before a merger claim can be scored.

### 2.2 Two-fluid hydrodynamics (Tisza–Landau)

Below $T_\lambda = 2.17\,\mathrm{K}$ ($^4$He at saturated vapour pressure), the fluid is phenomenologically two interpenetrating fluids (Tisza 1938; Landau 1941):

$$\rho = \rho_s(T) + \rho_n(T), \qquad \mathbf{j} = \rho_s\mathbf{v}_s + \rho_n\mathbf{v}_n,$$

- superfluid component: $\eta=0$, entropy $s=0$, irrotational flow $\mathbf{v}_s=(\hbar/m)\nabla\theta$;
- normal component: viscous, carries *all* the entropy, made microscopically of the thermal quasiparticles (phonons + rotons in He-II).

$\rho_s(T)$ is measured (Andronikashvili torsional oscillator, 1946): $\rho_s\to\rho$ as $T\to0$, $\rho_s\to0$ at $T_\lambda$, with the 3D-XY critical behaviour $\rho_s\propto (T_\lambda-T)^{\zeta}$, $\zeta\approx 0.67$, near the transition. Crucially, **superfluid density $\ne$ condensate fraction**: in $^4$He at $T=0$, $\rho_s/\rho = 1$ while the condensate fraction $n_0/n \approx 0.07$–$0.10$ (path-integral Monte Carlo; neutron scattering). Conflating the two is a textbook error the audit should catch on sight in any draft.

The two-fluid equations predict **second sound**: an out-of-phase oscillation of $\rho_s,\rho_n$ at essentially constant total density — a temperature/entropy wave with (low-$T$, phonon-dominated) speed $c_2^2 \approx \frac{\rho_s}{\rho_n}\frac{s^2 T}{c_V} \to c_s^2/3$ in the pure phonon regime (Peshkov 1944, first observation). First sound is the usual in-phase density wave, $c_1^2=\partial P/\partial\rho$. A finite-$T$ superfluid *must* have two sound modes; a one-mode finite-$T$ model is incomplete (this is exactly what the relativistic EFT of §3.2 systematises).

For a non-interacting Bose gas the textbook fractions are $N_0/N = 1-(T/T_c)^{3/2}$ and (for the phonon-only normal density) $\rho_n\propto T^4/c_s^5$ at low $T$ — scalings SFDM borrows, with the caveat in §6.4 that interactions and the $P\sim\rho^3$ equation of state change the exponents and prefactors, and Sharma–Khoury–Lubensky had to do the calculation rather than quote the ideal gas.

---

## 3. The Goldstone EFT of superfluids: $P(X)$ and its relativistic completions

### 3.1 Zero temperature: $\mathcal{L}=P(X)$

At $T=0$ the only low-energy degree of freedom of a superfluid is the Goldstone phase. Son (2002, arXiv:hep-ph/0204199, and Son & Wingate 2006, *Annals Phys.* 321, 197) showed the EFT is fixed by symmetry alone. Non-relativistically, with $\theta$ the phase (background $\theta = \mu t$ at finite chemical potential $\mu$),

$$\mathcal{L} = P(X), \qquad X = \dot\theta - m\Phi_N - \frac{(\nabla\theta)^2}{2m},$$

where $P$ *is* the pressure as a function of chemical potential: $P=P(\mu)$ at the background, $n = P'(\mu)$, $\rho = m n$, and $c_s^2 = n/(m P''(\mu))$ in the appropriate units. Relativistically, $X = g^{\mu\nu}\partial_\mu\psi\,\partial_\nu\psi$ (with conventions varying by sign), $\mathcal{L}=P(X)$, $J^\mu = 2P'(X)\partial^\mu\psi$, $n=\sqrt{X}\,P'(X)$-type relations, and $c_s^2 = P'(X)/[P'(X)+2XP''(X)]$.

This is the most important structural fact in the cluster:

> **Choosing a superfluid = choosing one function $P(X)$. The equation of state, sound speed, phonon interactions, and hydrostatic profiles are then all derived, not independently adjustable.**

- GP / two-body contact: $P\propto X^2$ sector gives $P(\rho)\propto\rho^2$.
- Unitary Fermi gas: $P\propto X^{5/2}$-type scaling from dimensional analysis — Berezhiani & Khoury note the formal similarity of their MOND choice to this case.
- SFDM MOND choice: $P(X)\propto X\sqrt{|X|}$ — non-analytic at $X=0$, see §6.2.

Higher-derivative corrections are suppressed by powers of $(\partial/\Lambda)$ with $\Lambda$ set by $\xi^{-1}$ / the roton scale; the EFT is trustworthy only for phonon momenta $k\xi\ll1$ and, for the non-analytic SFDM choice, only away from $X=0$ — the authors state this explicitly. An audit question that follows immediately for UDO-EFT: if $\Phi$'s phonon Lagrangian is written down, what is its $P(X)$, over what range of $X$ is it claimed valid, and what completes it at $X\to0$ and at large gradients (e.g. near a vortex core or a merger shock)?

### 3.2 Finite temperature, relativistic: $F(X,B,Y)$ / $P(T,\mu,Y)$

At $T>0$ one field is not enough: the normal component has its own flow. The systematic EFT (Nicolis 2011, arXiv:1108.2513, *Low-energy effective field theory for finite-temperature relativistic superfluids*; building on Son's finite-$T$ work; coset systematisation in Nicolis, Penco & Rosen 2013, arXiv:1307.0517) uses:

- the superfluid phase $\psi$;
- three comoving Lagrangian coordinates $\phi^I(x)$, $I=1,2,3$, labelling normal-fluid volume elements (a perfect fluid is exactly such a triplet, with volume-preserving diffeomorphism invariance $\phi^I\to\xi^I(\phi)$, $\det(\partial\xi/\partial\phi)=1$).

The action is the most general scalar built from them at lowest derivative order, a function of three invariants, in Berezhiani–Famaey–Khoury's notation

$$\mathcal{L}_{T\ne0} = F(X,B,Y), \qquad B \equiv \det(\partial_\mu\phi^I\partial^\mu\phi^J), \qquad Y \equiv u^\mu\partial_\mu\psi - m\ \text{(relative-flow scalar)},$$

equivalently Son's $P(T,\mu,Y)$ form with $dP = s\,dT + n_n\,d\mu + \tfrac{f^2}{2}dY$. $B$ measures normal-fluid density ($\sqrt B = n_n$ in the fluid rest frame), $Y$ measures the relative velocity between components. Expanding to quadratic order in perturbations gives **two** sound modes (first and second sound) automatically. Dissipation (viscosity, thermal conductivity, mutual friction) is *not* in this action — it requires the Schwinger–Keldysh / dissipative EFT extension; an action-based model is non-dissipative by construction (Nicolis 2011, explicit).

Project translation: a UDO-EFT $\Phi$ that is "CDM-like dust in hot clusters, superfluid core in cool spirals" is, in EFT language, a claim that a single $F(X,B,Y)$ (plus gravity) interpolates between $\rho_s/\rho\to0$ and $\rho_s/\rho\to1$ as a function of local $T,\mu$. That function, or an equivalent two-fluid closure, has to be *written down and solved*, halo by halo. The original SFDM papers largely did not solve the full $F(X,B,Y)$ system for galaxies; they solved the $T=0$ core matched by hand to an NFW envelope (see §6.5). That gap — not the idea — is where most later criticism lands.

### 3.3 What a relativistic completion must also survive

A relativistic superfluid coupled to gravity must additionally: (i) give $c_{GW}=c$ to the GW170817/GRB 170817A bound, $|c_{GW}/c-1|\lesssim 10^{-15}$ (Abbott et al. 2017, *ApJ* 848, L13; arXiv:1710.05834) — automatic if phonons couple to baryons but not to photons and gravity is GR, fatal to many modified-gravity completions where the same field bends light; (ii) be ghost- and gradient-stable, $P'(X)>0$, $c_s^2\in(0,1]$ in the claimed regime; (iii) have a cosmology: a homogeneous $P(X)$ field is a k-essence-type fluid whose background $w$ and perturbation sound speed are fixed by the same $P$, so "dust in the early universe" is a *derived* requirement ($w\simeq0$, $c_s^2\simeq0$ on CMB scales at $z\sim1100$), not a label. SFDM's relativistic cosmology was never completed in the original papers — a point developed in §6.6.

---

## 4. Finite-temperature phase-transition machinery a $\Phi$ sector actually needs

This is the section the task brief singles out, and rightly: UDO-EFT's central claim is a *phase* claim (dust $\leftrightarrow$ superfluid), so the audit standard is the standard of finite-$T$ field theory, not of halo fitting.

### 4.1 The finite-$T$ effective potential

For a scalar with tree potential $V_0(\phi)$, the one-loop finite-$T$ effective potential (Dolan & Jackiw 1974, *Phys. Rev. D* 9, 3320; Weinberg 1974, *Phys. Rev. D* 9, 3357; Kirzhnits & Linde 1972, *Phys. Lett. B* 42, 471) is

$$V_{\rm eff}(\phi,T) = V_0(\phi) + V_1^{T=0}(\phi) + \frac{T^4}{2\pi^2}\sum_i n_i\, J_{B/F}\!\left(\frac{m_i^2(\phi)}{T^2}\right),$$

with $J_B(y)=\int_0^\infty dx\,x^2\ln(1-e^{-\sqrt{x^2+y}})$ for bosons (and the fermionic analogue). High-$T$ expansion for a boson of field-dependent mass $M(\phi)$:

$$\bar V_1^T \simeq -\frac{\pi^2}{90}T^4 + \frac{M^2 T^2}{24} - \frac{M^3 T}{12\pi} - \frac{M^4}{64\pi^2}\ln\frac{M^2}{T^2} + \cdots$$

Three structural lessons, each directly applicable to $\Phi$:

1. **Thermal mass / symmetry restoration (generic).** The $+M^2T^2/24$ term contributes a positive mass-squared $\sim \lambda T^2$ (for $V\supset \lambda\phi^4/4$, $\Delta m^2 = \lambda T^2/4$ in common conventions; for the textbook $\lambda\phi^4$ sombrero, $m^2(T)=m_0^2(1-T^2/T_c^2)$ with $T_c^2 = 24 m_0^2/\lambda$-type relations, normalisation-dependent). Generically, a symmetry broken at $T=0$ is **restored** above $T_c\sim$ (breaking scale). For a superfluid the "symmetry" language is the finite-density version: the condensate exists below a critical temperature set by density and mass (§4.2), and the normal phase is the restored / uncondensed phase. A model cannot have the condensate *appear* on heating without extra structure.
2. **Symmetry non-restoration is possible but is a model-building cost.** With multiple scalars and negative cross-quartic couplings, an eigenvalue of the thermal-mass matrix $c_{ab}T^2\phi_a\phi_b$ can be negative while $V_0$ stays bounded below, giving inverse symmetry breaking / non-restoration (Weinberg 1974 already; Dvali, Melfo & Senjanović 1995, *Phys. Rev. Lett.* 75, 4559, arXiv:hep-ph/9507230, for the SU(5) monopole application). If UDO-EFT ever needs $\Phi$ condensed in a *hot* environment (e.g. a cluster core), this is the only respectable route — and it must be exhibited in the potential, not asserted.
3. **The $-M^3T$ term and the order of the transition.** The cubic term, present for bosons, can generate a barrier and make a transition first-order; gauge bosons famously do this for the electroweak transition. Whether the $\Phi$ transition is first-order (bubble nucleation, latent heat, gravitational-wave and defect signatures, supercooling) or second-order / crossover (critical exponents, Kibble–Zurek scaling, no latent heat) is *decided by $V_{\rm eff}(\Phi,T)$*, including what $\Phi$ couples to. A superfluid $\lambda$-transition in $^4$He and in a dilute Bose gas is continuous (3D-XY universality). If UDO-EFT's halo transition is claimed continuous, the 3D-XY exponents and the two-fluid critical behaviour of §2.2 apply; if first-order, nucleation theory applies and the "core" would form by bubble growth with a very different profile and timescale. The project must pick, from a potential, and accept the consequences.

Technical caveats the audit should enforce: the one-loop $V_{\rm eff}$ is gauge-dependent off-shell and has imaginary parts where $M^2(\phi)<0$ (spinodal region — interpret via the convex Maxwell construction, not literally); near a second-order point, perturbation theory breaks down (IR divergences, need for resummation / RG / lattice); and in an expanding, self-gravitating halo the relevant "temperature" is usually not a bath temperature at all but a virial / velocity-dispersion proxy — see §4.2. None of these caveats licenses skipping the potential; they define how carefully it must be handled.

### 4.2 Critical temperature: three different $T_c$'s that must not be conflated

(a) **Ideal Bose gas (fixed density).** $k_B T_c = \frac{2\pi\hbar^2}{m}\left(\frac{n}{\zeta(3/2)}\right)^{2/3}$, $\zeta(3/2)\approx2.612$. Interactions shift $T_c$ by $\Delta T_c/T_c \approx 1.3\, a_s n^{1/3}$ at leading order (established by QMC and by the Baym et al. / Holzmann et al. analyses) — small for dilute gases, uncontrolled for a strongly interacting galactic medium.

(b) **Field-theory symmetry restoration.** $T_c \sim v/\sqrt{\lambda}$-type, §4.1 — relevant if $\Phi$'s condensation is modelled as vacuum symmetry breaking rather than finite-density BEC. The two pictures give different $T_c$ scalings with density, and a real finite-density relativistic scalar interpolates between them (the relativistic BEC transition at fixed charge has $T_c$ set by the charge density, $T_c^2 \sim 3n/\mu$-type relations). UDO-EFT must say which regime $\Phi$ is in.

(c) **SFDM's virial estimate.** Berezhiani & Khoury (2016, arXiv:1507.01019) do not use (a) with a halo density directly; they estimate the halo "temperature" from equipartition with the virial velocity, $k_B T \sim \tfrac13 m v_{\rm vir}^2$, and the condensation condition from de Broglie overlap / thermalisation, obtaining

$$T_c = 6.5\left(\frac{\mathrm{eV}}{m}\right)^{5/3}(1+z_{\rm vir})^2\ \mathrm{mK},$$

with $T/T_c$ scaling with halo mass such that for $m\sim\mathrm{eV}$, galaxies are almost fully condensed while clusters are mixed or normal. The $\sim$mK number is evocative (cold-atom BECs are nK–mK) but it is **not** a bath temperature: nothing in a halo is a mK blackbody. It is a restatement, in temperature language, of the condition that the phase-space density / degeneracy parameter $n\lambda_{\rm dB}^3 \gtrsim \zeta(3/2)$, $\lambda_{\rm dB}=h/(mv)$. The audit should always translate "$T$" claims back to degeneracy and to the interaction rate $\Gamma$ that is supposed to thermalise the halo within a Hubble time — in SFDM, $\Gamma$ large enough to thermalise requires $\sigma/m \gtrsim 0.1$–$1\,\mathrm{cm^2\,g^{-1}}$-scale self-interactions, which is precisely what merging clusters bound (§6.6). Thermalisation, not $T_c$ arithmetic, is the load-bearing assumption.

### 4.3 BKT in 2D: relevance and irrelevance to galactic disks

In strictly 2D, the Mermin–Wagner–Hohenberg theorem forbids true ODLRO / spontaneous breaking of a continuous symmetry at any $T>0$. What exists instead is the Berezinskii–Kosterlitz–Thouless transition (Berezinskii 1971, *Sov. Phys. JETP* 32, 493; Kosterlitz & Thouless 1973, *J. Phys. C* 6, 1181; Nobel Prize 2016):

- Below $T_{\rm BKT}$: vortex–antivortex pairs bound; correlations decay algebraically, $g(r)\sim r^{-\eta(T)}$, $\eta(T)=k_BT/2\pi J$ with $J$ the phase stiffness; quasi-long-range order; superfluidity survives.
- A single free vortex costs $E=\pi J\ln(L/a)$ and gains entropy $S=2k_B\ln(L/a)$, so $F=(\pi J-2k_BT)\ln(L/a)$ changes sign at $k_B T_{\rm BKT}=\pi J/2$.
- At $T_{\rm BKT}$ the superfluid density makes the **Nelson–Kosterlitz universal jump** (Nelson & Kosterlitz 1977, *Phys. Rev. Lett.* 39, 1201): $\rho_s(T_{\rm BKT}^-)/T_{\rm BKT} = 2m^2k_B/(\pi\hbar^2)$ in mass units, i.e. stiffness $K\to 2/\pi$, then $\rho_s=0$ above; correlation length diverges with an essential singularity, $\xi\sim\exp(b/\sqrt{T-T_{\rm BKT}})$; the transition is infinite-order (no latent heat, smooth specific heat).

**Relevance to UDO-EFT:** only if a $\Phi$ condensate is claimed to live *in* a galactic disk as an effectively 2D film (thickness $\ll$ coherence / healing scales, phase fluctuations dominated by in-plane modes). Then there is no true disk condensate at $T>0$, only BKT quasi-order, the transition is vortex-unbinding (so the "core boundary" would be a vortex-plasma boundary, with free vortices destroying superflow above $T_{\rm BKT}$), and the universal jump is a sharp, falsifiable prediction for $\rho_s$ at the boundary.

**Irrelevance (the default):** galactic halos are 3D, thick, and self-gravitating; the SFDM core in the literature is a 3D condensate with a 3D-XY-type / mean-field treatment, not a BKT film. Invoking BKT language for a 3D halo, or invoking 3D ODLRO for a razor-thin disk condensate, are both category errors. The project question is dimensional: *what is the effective dimensionality of the $\Phi$ condensed region, set by comparing disk scale height / core size to $\xi$ and to the phase-correlation length?* Until that comparison is done, neither BKT nor textbook 3D BEC formulae may be applied to the disk.

### 4.4 Kibble–Zurek: what a finite-rate transition leaves behind

If $\Phi$ condenses as a halo cools / collapses through $T_c$ at finite rate, equilibrium critical behaviour fails near the transition (Kibble 1976, *J. Phys. A* 9, 1387, cosmology; Zurek 1985, *Nature* 317, 505, condensed matter). With reduced distance to the transition $\varepsilon=(T-T_c)/T_c$ (or its quench analogue), correlation length and relaxation time diverge as $\xi\sim|\varepsilon|^{-\nu}$, $\tau\sim|\varepsilon|^{-z\nu}$. The system falls out of equilibrium ("freeze-out") at $\hat t$ where $\tau(\hat\varepsilon)\sim|\varepsilon/\dot\varepsilon|$, leaving domains of size

$$\hat\xi \sim \tau_Q^{\,\nu/(1+z\nu)}, \qquad n_{\rm defect}\sim \hat\xi^{-d},$$

for a linear quench with time constant $\tau_Q$. For mean-field / model-A-type dynamics often used illustratively, $\nu=1/2$, $z\approx2$ gives $\hat\xi\sim\tau_Q^{1/4}$; for the 3D-XY / model-F dynamics appropriate to a superfluid $\lambda$-transition the exponents differ ($\nu\approx0.67$) and must be used if a number is claimed. Verified experimentally in $^4$He quenches (with a contested history), cold atoms, ion chains, and colloidal monolayers (e.g. Deutschländer et al. 2015, *PNAS* 112, 6925, KTHNY case).

Project use: Kibble–Zurek is the *only* principled way to estimate the initial vortex / defect density of a newly condensed $\Phi$ core from a formation history, and hence the core's initial angular-momentum transport and dissipation. Conversely, a $\Phi$ core claimed to form *adiabatically* (slowly compared with $\tau$ everywhere) must show $\tau_Q\to\infty$ in the relevant units — implausible during halo collapse, which is dynamical. Expect defects; estimate them; evolve them. A pristine, vortex-free rotating core is the unlikely case, not the default.

---

## 5. Vortices and topological defects in condensates

### 5.1 Quantised circulation

Single-valuedness of $\Psi$ around a closed loop, with $\mathbf{v}_s=(\hbar/m)\nabla\theta$, quantises circulation (Onsager 1949, remark; Feynman 1955, *Progress in Low Temperature Physics* 1, 17):

$$\oint \mathbf{v}_s\cdot d\mathbf{l} = n\kappa, \qquad \kappa = \frac{h}{m},\quad n\in\mathbb{Z},$$

$\kappa = 9.97\times10^{-8}\,\mathrm{m^2\,s^{-1}}$ for $^4$He (measured directly by Vinen's vibrating-wire experiment, 1961). A singly quantised vortex has $v_s=\kappa/2\pi r$, density vanishing at the core over $\sim\xi$, and energy per unit length $\sim (\rho_s\kappa^2/4\pi)\ln(R/\xi)$. Multiply quantised ($|n|\ge2$) vortices are energetically unstable to splitting in a simple GP condensate.

### 5.2 Rotation: Feynman rule, Abrikosov lattice, Tkachenko modes

A rotating superfluid cannot rotate rigidly ($\nabla\times\mathbf{v}_s=0$); it threads itself with a lattice of rectilinear vortices whose areal density mimics solid-body rotation on average (Feynman rule):

$$n_v = \frac{2\Omega}{\kappa}, \qquad \delta \sim n_v^{-1/2} = \sqrt{\frac{\kappa}{2\Omega}},$$

triangular (Abrikosov) lattice in equilibrium, directly visualised in rotating $^4$He (e.g. 2023 *Sci. Adv.* 9, eadh2899, quantitative verification of Feynman's rule with solid-hydrogen tracers) and in BECs (Madison et al. 2000; Abo-Shaeer et al. 2001). The lattice supports Tkachenko elastic waves ($\omega\sim k^2$ at low $k$ in the incompressible limit — a rare quadratic Goldstone-like dispersion, worth remembering when a quadratic dispersion is claimed elsewhere). Mutual friction (Hall–Vinen–Bekarevich–Khalatnikov) arises when the normal component scatters off vortex cores — the mechanism by which a finite-$T$ superfluid *does* dissipate and by which neutron-star glitches and He-II counterflow turbulence are modelled.

For SFDM, Berezhiani & Khoury predict "an array of low-density vortices in galaxies" as a signature. Quantitatively: for an eV-mass particle, $\kappa = h/m$ is enormous by laboratory standards, so $n_v=2\Omega/\kappa$ for a galactic $\Omega$ gives an intervortex spacing of astrophysical size — the prediction is a *sparse* lattice, potentially a single central vortex or none, depending on $\Omega$, core size, and the critical angular velocity for first vortex entry, $\Omega_{c1}\sim (\hbar/mR^2)\ln(R/\xi)$. Whether a given galaxy should host 0, 1, or many $\Phi$ vortices is a calculable function of $(m,\xi,R,\Omega)$ — and a rotating condensate that *must* host vortices but is modelled as a smooth Lane–Emden sphere is internally incomplete. The same applies, mutatis mutandis, to UDO-EFT: rotation + superfluidity $\Rightarrow$ vortices, with numbers.

### 5.3 Defects from symmetry breaking: classification

Defect type is fixed by the homotopy of the vacuum manifold $\mathcal{M}$: domain walls ($\pi_0$), strings/vortices ($\pi_1$), monopoles ($\pi_2$), textures ($\pi_3$) (Kibble 1976; Vilenkin & Shellard, *Cosmic Strings and Other Topological Defects*, 1994). A complex scalar breaking $U(1)\to$ nothing has $\mathcal{M}=S^1$, $\pi_1=\mathbb{Z}$: vortices / cosmic strings, no walls, no monopoles. If $\Phi$ is gauged rather than global, vortices become flux tubes with finite tension set by the gauge coupling (Abrikosov–Nielsen–Olesen), and the cosmology changes completely (string network scaling, CMB bounds on $G\mu$ at the $10^{-7}$ level from Planck). The project must state global vs gauged for $\Phi$; "complex scalar" alone does not decide it, and the defect cosmology — a potential killer — hangs on the answer. Global strings additionally radiate Goldstones and have logarithmically divergent tension $\mu\sim \eta^2\ln(R/\xi)$, a different bound again.

---

## 6. Superfluid dark matter in full

### 6.1 The construction

Core papers:

- Berezhiani & Khoury, "Dark Matter Superfluidity and Galactic Dynamics," *Phys. Lett. B* 753, 639–643 (2016), arXiv:1506.07877.
- Berezhiani & Khoury, "Theory of Dark Matter Superfluidity," *Phys. Rev. D* 92, 103510 (2015), arXiv:1507.01019.
- Berezhiani, Famaey & Khoury, "Phenomenological consequences of superfluid dark matter with baryon-phonon coupling," *JCAP* 09 (2018) 021, arXiv:1711.05748. DOI:10.1088/1475-7516/2018/09/021.
- Sharma, Khoury & Lubensky, "The Equation of State of Dark Matter Superfluids," *JCAP* 05 (2019) 054, arXiv:1809.08286 (finite-$T$ EoS).
- Khoury, lecture / review form, arXiv:1507.03013 ("A Dark Matter Superfluid").

Ansatz: DM is an axion-*like* particle (not the QCD axion) with

$$m \sim \mathrm{eV}\ (\text{fiducial } 0.6\text{–}1\,\mathrm{eV}),$$

strong enough self-interactions to thermalise in galaxies, de Broglie wavelength overlapping at galactic densities so that the inner halo condenses. Two logically distinct ideas are then joined:

1. **Condensate idea:** the inner halo is a superfluid core, hydrostatic, supported by interaction pressure, with an NFW-like normal envelope outside.
2. **Phonon-force idea:** phonons couple directly to baryons and mediate a MOND-like force. This second idea does all the MOND work and is not a consequence of the first.

### 6.2 The non-analytic phonon Lagrangian — the heart of the model

The $T=0$ phonon EFT $\mathcal{L}=P(X)$ (§3.1) is specialised, by *conjecture* (the papers' word), to

$$\mathcal{L} = \frac{2}{3}\Lambda(2m)^{3/2} X\sqrt{|X|} \;-\; \alpha\frac{\Lambda}{M_{\rm Pl}}\,\theta\,\rho_b, \qquad \Lambda \sim \mathrm{meV},$$

with $\alpha$ an $\mathcal{O}(1$–$10)$ dimensionless coupling (fiducial sets in later fits: $m=1\,\mathrm{eV}$, $\Lambda=0.05\,\mathrm{meV}$ in one normalisation, $\alpha\approx5.7$, and a finite-$T$ stability parameter $\beta\approx2$ — normalisations differ between papers, itself an audit hazard). Then:

- Pressure: $P(\mu) = \frac23\Lambda(2m\mu)^{3/2}$ at background $X=\mu$, giving, with $\rho = m\,dP/d\mu$-type relations, the polytropic equation of state

$$P \propto \rho^3 \qquad (n_{\rm pol}=1/2).$$

- A $P\sim\rho^3$ EoS "suggests three-body interactions" (the papers' inference): a two-body GP term gives $\rho^2$; getting $\rho^3$ from a microscopic Lagrangian needs e.g. a $(\Psi^*\Psi)^3$ / six-point interaction, or an effective description in which the coefficient runs to that form. Sharma–Khoury–Lubensky (2019) treat both 2-body ($P\sim n^2$ at $T=0$ mean field) and 3-body ($P\sim n^3$) cases explicitly. **This is a structural cost, not a detail:** three-body-dominated dynamics for an eV particle, with two-body terms subdominant, requires a UV reason (a symmetry or a tuning), and the finite-$T$ EoS, scattering rates, and Bullet-Cluster cross-section all depend on which interaction dominates.
- Phonon equation in a baryon background: linearising $\theta = \mu t + \varphi$, the quadratic phonon action is non-standard because $P''(X)$ for $P\propto X^{3/2}$ gives a phonon kinetic term whose coefficient depends on $\nabla\theta$ itself. In the quasi-static, spherically symmetric regime the phonon equation reduces (Berezhiani–Famaey–Khoury 2018, eqs. for the "MOND limit", controlled by a dimensionless combination often written $\epsilon \sim (2m\mu)/(\nabla\theta)^2 \ll 1$ in the deep-MOND branch) to a MOND-like relation between the phonon-mediated acceleration $a_\theta$ and the baryonic Newtonian acceleration $a_b$: $a_\theta \simeq \sqrt{a_0 a_b}$ with

$$a_0 \sim \frac{\alpha^3\Lambda^3}{M_{\rm Pl}}\ \text{(up to $\mathcal{O}(1)$ factors and $m$-dependent normalisation)}, \qquad a_0^{\rm obs} \simeq 1.2\times10^{-10}\,\mathrm{m\,s^{-2}} = 1.2\times10^{-8}\,\mathrm{cm\,s^{-2}}.$$

Total acceleration on a baryon in the core: $a_{\rm tot} = a_N^{\rm (baryons+DM\ gravity)} + a_\theta$. The baryonic Tully–Fisher relation $M_b \propto v_c^4$ with $v_c^4 = G M_b a_0$ then follows in the phonon-dominated limit, as in MOND — *by construction of $P(X)$*, since $X^{3/2}$ was chosen to reproduce it. The superfluid reading is offered as making "the non-analytic nature of the MOND scalar action more palatable": $X\sqrt{|X|}$ is non-analytic at $X=0$, which would be pathological for a fundamental scalar but is claimed acceptable for a phonon EFT valid only away from $X=0$. The audit should note both halves: yes, EFTs can be non-analytic in $X$ (the unitary Fermi gas is an example of unusual $P(X)$ from dimensional analysis); and no, that does not by itself supply the $X\to0$ completion, the stability analysis, or the baryon coupling.

- **The baryon coupling** $\mathcal{L}_{\rm int}\propto \theta\rho_b$ is the most consequential postulate. It is a direct, non-gravitational coupling of the Goldstone to baryon density. It (i) breaks the weak equivalence principle in the superfluid phase (baryons feel $a_\theta$, photons do not — see lensing, §6.6); (ii) must be screened / absent in the normal phase and in the Solar System, or local tests apply; (iii) needs a microscopic origin (what operator in the $\Phi$ theory generates $\theta\rho_b$ with coefficient $\alpha\Lambda/M_{\rm Pl}$, and what else does that operator generate — fifth-force, composition-dependence, and stellar-cooling signatures?). Later variants (Khoury's "two-field" / superfluid models with a second scalar, and the Berezhiani–Cintia–Khoury revisits, §6.7) modify precisely this sector. Any UDO-EFT analogue — e.g. "electromagnetism is the medium in motion", or a $\Phi$–baryon / $\Phi$–photon coupling — inherits the same burden in stronger form: a coupling to *photons* is far more constrained than a coupling to baryon density.

### 6.3 Hydrostatic core: Lane–Emden

With $P=K\rho^{1+1/n_{\rm pol}}$, $n_{\rm pol}=1/2$, hydrostatic equilibrium $dP/dr = -\rho\, d\Phi_N/dr$ plus Poisson gives the Lane–Emden equation; the $n_{\rm pol}=1/2$ core has a finite radius for a given central density, scaling (SFDM papers) as $R_{\rm core}\sim$ tens of kpc for Milky-Way-mass halos at fiducial parameters, with an approximately (not exactly) constant-density inner region in the finite-$T$ treatment (§6.4). Outside the core the model *matches by hand* to an NFW envelope at a radius $r_{\rm NFW}$ (also called the thermal / transition radius $R_T$ in Hossenfelder & Mistele's Milky Way treatment). There is no derived, continuous $F(X,B,Y)$ solution through the transition in the original work — the matching is a boundary condition, and later SPARC fits (§6.5) show sensitivity to exactly that freedom.

### 6.4 Finite temperature done properly: Sharma–Khoury–Lubensky

Sharma, Khoury & Lubensky (2019, arXiv:1809.08286) derive $P(n,T)$ for 2-body and 3-body contact interactions in self-consistent Hartree–Fock–Bogoliubov with the Yukalov–Yukalova representative-ensemble fix (gapless spectrum *and* condensate equation of motion simultaneously). Results used by everyone since:

- Density profile at uniform $T$ (spherical): a nearly homogeneous superfluid core, surrounded by an isothermal "atmosphere" of normal particles, with a (small) density drop at the transition radius $R_{\rm sf}$ where the local density crosses the critical density for condensation at that $T$ (their fiducial plot: $R_{\rm sf}\simeq 10\,\mathrm{kpc}$).
- The same fiducial parameters "blatantly violate" (their words, in context) the merging-cluster bound on the *bare* scattering cross-section, $\sigma_{\rm scat}/m \gtrsim 0.5\,\mathrm{cm^2\,g^{-1}}$ being required for thermalisation vs the bound — the tension quantified in §6.6. In terms of scattering length, $\sigma_{\rm scat}=4\pi a^2$; the dilute-gas condition $a^3 n \ll 1$ is separately satisfied at their central density, so the problem is not diluteness, it is the *rate*.

This paper is the model of what "finite-$T$ machinery" means in practice for the project: an EoS $P(n,T)$, a condensate fraction, and profiles — computed, with approximations named — not a $T_c$ slogan.

### 6.5 Rotation curves: what was shown, what the full-sample fits found

- Berezhiani, Famaey & Khoury (2018): with an extended baryon distribution, rotation curves of high- and low-surface-brightness galaxies *can* be reproduced; predicted deviations from pure Milgrom: slightly rising curves at large radii in massive high-surface-brightness galaxies; environment-dependent behaviour for dwarf spheroidals, tidal dwarfs, and globular clusters (MOND-like inside the host's superfluid core, Newtonian outside — a genuinely distinguishing, in-principle-testable prediction); ultra-diffuse galaxies in clusters slightly above the BTFR; galaxy–galaxy lensing closer to $\Lambda$CDM than to MOND (because photons don't feel $a_\theta$).
- Hossenfelder & Mistele (2020, arXiv:2003.07324, *MNRAS* 498, 3484): Milky Way, $R<25$ kpc — fit succeeds with reasonable parameters; SFDM needs $\approx 20\%$ less total baryonic mass than MOND ($M_{\rm bar}\approx5.96\times10^{10}M_\odot$ in their fit: bulge $1.03$, stellar disk $3.95$, gas $0.98$, in units of $10^{10}M_\odot$); for virial masses $0.5$–$3.0\times10^{12}M_\odot$, $R_{\rm NFW}\approx65$–$73$ kpc, $R_T\approx67$–$105$ kpc. First non-spherical treatment.
- Mistele, McGaugh & Hossenfelder (2022, arXiv:2112.??; *A&A* 664, A164, "Galactic mass-to-light ratios with superfluid dark matter"): **full SPARC fit, 169 galaxies.** Findings, as published: stellar mass-to-light ratios are "generally acceptable" as stellar populations, **but** (i) best-fit $M/L$ has an "unnatural dependence on the size of the galaxy" — giants systematically lower $M/L$ than dwarfs; (ii) "the superfluid often fits the rotation curves best in the regime where the superfluid's force cannot resemble MOND without adjusting a boundary condition separately for each galaxy." Conclusion: "even the best fits with superfluid dark matter are still unsatisfactory" for those two reasons. This is a proponent-side critique (Hossenfelder is an SFDM advocate) and therefore carries more, not less, weight in an audit.

Net: SFDM can fit rotation curves galaxy-by-galaxy; it has not demonstrated the *parameter-free tightness* that is MOND's actual claim to fame (the radial acceleration relation, McGaugh, Lelli & Schombert 2016, *Phys. Rev. Lett.* 117, 201101: 2,693 points, 153 galaxies, scatter consistent with observational error). Fitting with a per-galaxy boundary condition is $\Lambda$CDM-like flexibility, not MOND-like prediction. UDO-EFT should be held to the same distinction.

### 6.6 The problems

**(a) Clusters.** MOND underpredicts cluster accelerations by a residual factor $\sim2$ (Sanders 1999/2003; Pointecouteau & Silk 2005) — the original motivation for SFDM's normal phase in clusters. But a normal phase of eV particles is a *hot*, high-velocity-dispersion component: it must still supply the full cluster lensing mass, including in merging systems where lensing peaks are offset from the gas (below). Berezhiani & Khoury propose mixed-phase clusters could show *multiple* mass peaks (superfluid peaks with galaxies, normal peaks with gas — "train-wreck" clusters). No such clean multi-peak signature has been established as an SFDM detection, and the cluster temperature/velocity-dispersion profile predicted in the early papers was already noted to conflict with observations in detail (a point flagged inside the 2016 Letter's own discussion of cluster data). In practice, relativistic MOND completions that fit clusters and cosmology — notably AeST (Skordis & Złośnik 2021, *Phys. Rev. Lett.* 127, 161302, arXiv:2007.00082) — do so by adding a field that behaves as **CDM on cosmological scales**, i.e. by reintroducing a CDM-like component in field form. Hossenfelder's own later SFDM variants similarly move toward two-component structures. Audit rule: *if the fix for clusters/cosmology is a second component that does the CDM job, the model is a two-component model and must be scored as one* — the "single substance, two phases" claim is then false as stated.

**(b) Weak lensing at large radius — currently the sharpest published tension.** Mistele, McGaugh & Hossenfelder (2023, *JCAP* 09, 004; arXiv:2303.08560, DOI:10.1088/1475-7516/2023/09/004): KiDS weak-lensing radial-acceleration analysis (Brouwer et al. 2021, *A&A* 650, A113) finds lensing accelerations close to the MOND prediction out to $\sim1$ Mpc around galaxies. SFDM predicts lensing should fall *below* MOND for two independent reasons: (1) the condensate, hence the phonon force's source structure, ends at $r_{\rm NFW}\ll1$ Mpc; (2) even inside the condensate, $a_\theta$ does not act on photons (it must not, given GW170817), so lensing sees only the GR gravity of baryons + superfluid mass. Solving the model's equations, they find SFDM "incompatible with the weak-lensing observations, at least in its current form." Counter-considerations to record fairly: the KiDS lensing RAR at the largest radii has debated systematics (isolation criteria, two-halo term, baryonic mass estimates), and MOND itself fitting lensing to 1 Mpc is non-trivial in relativistic MOND. But the *direction* is structural, not parametric: a phonon force that doesn't bend light cannot reproduce a lensing signal that looks like the kinematic MOND force, unless the superfluid's own *mass* profile is arranged to mimic it — which is again fitting mass, not predicting force. Any UDO-EFT variant in which the medium's extra force acts on matter but not light inherits this exact problem; a variant in which it *does* act on light inherits GW170817 / Shapiro-delay / lensing-vs-dynamics consistency problems instead. There is no third option; the project must choose a horn and quantify it.

**(c) Merging clusters and the self-interaction bound.** The Bullet Cluster 1E 0657-56 (Clowe et al. 2006, *ApJ* 648, L109): lensing peaks coincide with the galaxies, offset at $\sim8\sigma$ from the X-ray gas that contains most baryons. For self-interacting DM the standard bound is that the mean number of scatters per particle crossing the cluster be $\langle n_{\rm sc}\rangle \lesssim 1$, giving $\sigma/m \lesssim 1\,\mathrm{cm^2\,g^{-1}}$ (Randall et al. 2008, *ApJ* 679, 1173, quote $\sigma/m < 1.25\,\mathrm{cm^2\,g^{-1}}$ from the Bullet; the MACS J0025 analysis quotes an order-of-magnitude $\sigma/m < 4\,\mathrm{cm^2\,g^{-1}}$). SFDM needs $\sigma/m$ *large* in galaxies (thermalisation within a Hubble time, §4.2) and *small* in clusters (collisionless passage). Velocity-dependence can in principle reconcile SIDM bounds (cross-sections falling with $v$: galaxies $v\sim100\,\mathrm{km\,s^{-1}}$, clusters $v\sim1000$–$4500\,\mathrm{km\,s^{-1}}$ for the Bullet infall), but for a *condensate* the story is worse, not better: Berezhiani, Cintia & Khoury (2022, arXiv:2212.10577) show the interesting parameter space is *fully thermalised* halos, which then fragment (§6.7), and Berezhiani, Cintia & Warkentin (2021, arXiv:2101.08117) show phase-space degeneracy *enhances* the effective interaction rate by a Bose-enhancement (degeneracy) factor $\mathcal{N}$, tightening the Bullet bound to an effective $\sigma/m \times \mathcal{N}$ — in their normalisation, kpc-scale superfluid solitons consistent with the revised bound require the particle to be **ultralight**, i.e. far below the original eV fiducial mass. In other words, the collaboration's own later work moves the viable mass down by orders of magnitude and changes the phenomenology (fragmentation, streams) qualitatively. An audit that quotes only the 2015/16 eV picture is five-plus years out of date.

**(d) Wide binaries.** Gaia DR3 wide binaries probe $a\lesssim a_0$ at kAU separations, where a MOND-like force predicts a $\sim20\%$ velocity boost (with the Galactic external-field effect included) and a smooth DM halo predicts none — so they test the *force* idea, and SFDM's phonon force specifically should be essentially absent in the Solar neighbourhood (no local condensate core on kAU scales in the standard picture), making SFDM's prediction effectively Newtonian here, unlike pure MOND. The observational literature is genuinely split and must be reported both ways: Chae (2023, *ApJ* 952, 128; 2024) finds a MOND-like anomaly at high claimed significance; Banik et al. (2024, *MNRAS* 527, 4573, arXiv:2311.03436) find Newtonian gravity preferred over MOND at $19\sigma$ ($16\sigma$ in their MCMC, $\alpha_{\rm grav}=-0.021^{+0.065}_{-0.045}$) on 8,611 binaries within 250 pc; a 2025/26 quality-framework reanalysis (Cookson, *MNRAS* 547, stag342) likewise finds no MOND signal in a high-purity sample and Newtonian preferred by up to $\sim1500\times$ in likelihood for the cleanest subset. The dispute is dominated by modelling of undetected close companions / hierarchical triples and sample purity, not by the orbital data themselves. Project relevance: wide binaries do **not** currently kill SFDM (its local prediction is near-Newtonian), but they threaten the *MOND phenomenology SFDM was built to reproduce* if the Newtonian result stands, and they threaten any UDO-EFT variant that predicts a local, unscreened extra force. Conversely if Chae's anomaly stands, a purely Newtonian local prediction is in trouble. Either way it is a live, unresolved test — do not cite it as settled in either direction.

**(e) CMB, BBN, and the relativistic phase.** An eV-mass boson that was ever in thermal equilibrium, or that is relativistic at BBN / recombination, contributes to $N_{\rm eff}$ and to the radiation density; BBN + Planck bound $\Delta N_{\rm eff}\lesssim 0.3$ (Planck 2018, *A&A* 641, A6 (2020): $N_{\rm eff}=2.99\pm0.17$). SFDM's genesis (Berezhiani & Khoury 2015, § on cosmology) invokes production by vacuum misalignment with the DM initially very cold and self-thermalising but decoupled from the SM — which evades $N_{\rm eff}$ only if the $\Phi$ sector never thermalises with photons/baryons despite having a $\theta\rho_b$ coupling strong enough to mediate galactic forces; the consistency of that pair of claims (strong baryon coupling for dynamics, negligible baryon coupling for cosmology/cooling) is an open audit item, not an established result. Further: a homogeneous eV condensate in the early universe is not automatically dust — its $w(a)$ and sound speed follow from the relativistic $P(X)$ (§3.3), and no full Boltzmann-code (CAMB/CLASS) SFDM cosmology fitting Planck + BAO + matter power spectrum exists in the literature as a completed, public result comparable to AeST's. That absence is itself a finding: **SFDM is a galactic-scale EFT with a cosmological promissory note.** UDO-EFT, which makes early-universe claims (CDM-like dust, thawing dark energy, $\Lambda=0$), will be held to the completed-cosmology standard, and this study flags that the SFDM precedent does not meet it.

**(f) Stability and the finite-$T$ phonon sector.** The $X^{3/2}$ phonon theory has a known pathology window: where the phonon kinetic coefficient passes through zero / the effective metric for $\varphi$ changes character, the MOND branch connects to a "non-MOND" branch, and finite-$T$ corrections (the $\beta$ term, a $(\nabla\theta)^4$-type / higher-gradient stabiliser in Berezhiani–Famaey–Khoury) are invoked to keep galaxies on the MOND branch. Mistele–McGaugh–Hossenfelder's SPARC finding (ii) in §6.5 is the observational face of this: fits prefer the non-MOND branch unless a per-galaxy boundary condition forces otherwise. A theory whose desired branch is not the attractor of its own equations has a naturalness problem that no single-galaxy fit can cure.

### 6.7 The 2021–2022 revision: thermalisation, fragmentation, tidal disruption

Berezhiani, Cintia & Khoury, "Thermalization, Fragmentation and Tidal Disruption: The Complex Galactic Dynamics of Dark Matter Superfluidity" (2022, arXiv:2212.10577), and Berezhiani, Cintia & Warkentin, "Core Fragmentation in Simplest Superfluid Dark Matter Scenario" (2021, arXiv:2101.08117), substantially revise the original picture for the simplest (quartic, $P\sim\rho^2$) model, with lessons that carry over:

- If interactions are strong enough to thermalise, the *whole halo* is highly degenerate and condenses, not just a tidy core; to keep CDM-like outskirts, the Jeans wavelength must be a few times shorter than the virial radius.
- A condensed halo is Jeans-unstable on the Jeans scale and **fragments into superfluid clumps / droplets** (solitons). Most clumps are tidally disrupted into "virialised weakly interacting streams"; only the central soliton robustly survives, and it can be as large as a few $\times 10$ kpc without contradicting bounds in their analysis.
- The resulting DM distribution becomes strongly sensitive to the baryonic profile (because the central soliton's fate is tied to the total potential) — a possible virtue (RAR-like correlations) and a definite loss of the original clean two-phase simplicity.
- Earlier claims (in the literature they cite) that the *original* eV scenario was already ruled out by rotation curves + Bullet Cluster are discussed and partly conceded for the simplest parameter choices; the surviving space is at much lighter mass / different interaction structure.

For the project, the takeaway is methodological: **the SFDM literature's centre of mass has moved from "eV particle, $P\sim\rho^3$, MOND phonons" toward "thermalised condensate dynamics is fragmentation-dominated and the mass scale is pushed down."** UDO-EFT v4 should be benchmarked against the 2021–22 papers, not only against the 2015 founding papers.

---

## 7. Vortices, mergers, and other SFDM signatures — status

For completeness, the distinctive signatures proposed in Berezhiani & Khoury (2015/16) and their current status:

| Signature | Prediction | Status |
|---|---|---|
| Sparse vortex array in galactic cores | $n_v=2\Omega/\kappa$, $\kappa=h/m$, $m\sim$eV $\Rightarrow$ astrophysical spacing | No observation; not yet a constraint, but a consistency requirement on rotating-core models (§5.2) |
| Merger dynamics vs $c_s$ | Subsonic infall: interference, little dissipation; supersonic: shocks | Qualitative only; no SFDM merger simulation suite comparable to SIDM/CDM exists |
| Bullet-like multi-peak clusters | Separate superfluid (galaxy) and normal (gas) lensing peaks | Not established; standard Bullet reading remains $\sigma/m\lesssim1\,\mathrm{cm^2\,g^{-1}}$ collisionless (§6.6c) |
| Interference patterns in supercritical mergers | Wave-like fringes on $\lambda_{\rm dB}$ scale | Borrowed from FDM phenomenology; for $m\sim$eV, $\lambda_{\rm dB}$ is tiny, so no observable fringes — fringes are an *ultralight*-mass signature (§8), and conflating the two mass regimes is an error |
| Environment-dependent dwarf / globular dynamics | MOND-like inside host core, Newtonian outside | In principle sharp; in practice entangled with tidal effects and the external-field effect; no decisive test published |

---

## 8. The neighbouring literature: fuzzy / BEC dark matter (ultralight scalars)

### 8.1 Theory: Schrödinger–Poisson and the soliton

For a non-relativistic ultralight scalar, $m\sim10^{-22}\,\mathrm{eV}$, negligible self-interaction, the Einstein–Klein–Gordon system reduces to Schrödinger–Poisson:

$$i\hbar\,\partial_t\psi = \left[-\frac{\hbar^2\nabla^2}{2m} + m\Phi_N\right]\psi, \qquad \nabla^2\Phi_N = 4\pi G m|\psi|^2,$$

i.e. GP–Poisson with $g\to0$ and gravity as the only interaction (Hu, Barkana & Gruzinov 2000, *Phys. Rev. Lett.* 84, 3758, "Fuzzy Cold Dark Matter"; Peebles 2000; foundational BECDM: Sin 1994; Ji & Sin 1994; Matos & Ureña-López). The de Broglie wavelength at virial velocities,

$$\lambda_{\rm dB} \sim \frac{h}{mv} \approx 1.9\,\mathrm{kpc}\left(\frac{10^{-22}\,\mathrm{eV}}{m}\right)\left(\frac{10\,\mathrm{km\,s^{-1}}}{v}\right)\times\mathcal{O}(1),$$

is astrophysical — hence "fuzzy". Halos in simulations (Schive, Chiueh & Broadhurst 2014, *Nature Phys.* 10, 496, arXiv:1406.6586; Schive et al. 2014, *Phys. Rev. Lett.* 113, 261302; Mocz et al. 2017, *MNRAS* 471, 4559) universally form:

- a central **soliton**: the ground state of Schrödinger–Poisson, supported by quantum pressure, density profile fit by $\rho_c(r)\approx \rho_0[1+0.091(r/r_c)^2]^{-8}$ (Schive et al.), with core radius $r_c\propto m^{-1}M_h^{-1/3}$-type scaling;
- an outer NFW-like envelope of incoherent, granulated waves (interference granules of size $\sim\lambda_{\rm dB}$, order-unity density fluctuations, dynamical heating of stars — a real, simulated effect).

Core–halo relation: $M_c \simeq 2.6\,\Xi^{1/3}$-type / $M_c\propto M_h^{1/3}$ at fixed $m$ (Mocz et al. 2017, from the invariant $\Xi\equiv |E|/M^3/(Gm/\hbar)^2$), with significant scatter and redshift dependence in later work — quoting a single core–halo power law without scatter is not acceptable in an audit. With repulsive self-interaction ($g>0$, BECDM/SIFDM), cores are supported by interaction pressure as well, the soliton becomes a polytrope, and fits to SPARC-type data have been reported e.g. at $m\simeq2.2\times10^{-22}\,\mathrm{eV}$, $a_s\simeq7.8\times10^{-77}\,\mathrm{m}$ for a self-interacting droplet model (2023, *MNRAS* 518, 4064) — note how far such numbers are from SFDM's eV scale: **"BEC dark matter" spans $10^{-22}$ eV to eV depending on interactions, and results do not transfer between those regimes.**

Reviews used for orientation (numbers below are from the primary papers, not the reviews): Hui, Ostriker, Tremaine & Witten 2017, *Phys. Rev. D* 95, 043541, arXiv:1610.08297 ("Ultralight scalars as cosmological dark matter"); Marsh 2016, *Phys. Rept.* 643, 1, arXiv:1510.07633; Ferreira 2021, *A&ARv* 29, 7, arXiv:2005.03254.

### 8.2 Bounds: the canonical window is closed for single-component gravity-only FDM

Report numbers exactly as published, with their assumptions:

- **Lyman-$\alpha$ forest (the strongest linear-scale bound).** Iršič, Viel, Haehnelt, Bolton & Becker 2017, *Phys. Rev. Lett.* 119, 031302, arXiv:1703.04683: combined XQ-100 + HIRES/MIKE, $m > 20\times10^{-22}\,\mathrm{eV}$ at $2\sigma$ with conservative (jumpy) IGM thermal history; $m > 37.5\times10^{-22}\,\mathrm{eV}$ with a smooth power-law thermal history. Rogers & Peiris 2021, *Phys. Rev. Lett.* 126, 071302, arXiv:2007.12705, DOI:10.1103/PhysRevLett.126.071302: $m_a > 2\times10^{-20}\,\mathrm{eV}$ at 95%, "strongly disfavouring ($>99.7\%$ credibility) the canonical $10^{-22}$–$10^{-21}$ eV" range, an order-of-magnitude strengthening — driven by their IGM modelling / data treatment, and debated on exactly those grounds (thermal-history and feedback priors) by the FDM community. Both numbers stand in the literature; the honest statement is $m\gtrsim(2$–$20)\times10^{-21}$ eV depending on IGM assumptions, with the strongest published bound at $2\times10^{-20}$ eV.
- **Dwarf galaxies / soliton fits pull the other way.** Explaining dwarf-spheroidal kinematics with a *pure* soliton wants $m\sim10^{-22}$ eV (e.g. González-Morales et al. 2017 upper limit $m<0.4\times10^{-22}$ eV at 97.5% from velocity dispersions, under stated symmetry/baryon assumptions) — in direct tension with Lyman-$\alpha$. Ultra-faint-dwarf dynamics (Safarzadeh & Spergel; Hayashi et al.; Pozo et al. series) and the Segue 1 analysis (arXiv:2102.05300) find $m_\psi \sim 1.1^{+8.3}_{-0.7}\times10^{-19}$ eV, the first dwarf constraint *compatible* with the Lyman-$\alpha$ bound — at the price of cores far smaller than the original cusp-core motivation.
- **Other independent pressures** (each with its own systematics): suppression of the halo mass function below $M\sim10^{10}(m/10^{-22}\mathrm{eV})^{-4/3}M_\odot$-type scales vs UV luminosity functions / reionisation optical depth (Bozek et al. 2015); Milky Way subhalo counts and stellar-stream gaps; dynamical heating of the Eridanus II star cluster and of disk stars by granules (Church, Ostriker & Mocz 2019; Dalal & Kravtsov 2022 — the latter excluding a wide range around $10^{-22}$–$10^{-21}$ eV as *all* the DM under stated assumptions); black-hole superradiance excluding bands in $10^{-13}$–$10^{-11}$ eV and (more model-dependently) lower masses for spinning BHs; CMB (Hložek, Marsh & Grin) requiring $m\gtrsim10^{-24}$ eV for the field to be DM-like at recombination at all. A 2025-era consensus statement, fairly summarised: **vanilla FDM with $m\sim10^{-22}$ eV as 100% of DM is ruled out by multiple independent observations; surviving options are $m\gtrsim10^{-20}$ eV (phenomenology approaching CDM, cores small), a subdominant FDM fraction ($\lesssim\mathcal{O}(10\%)$ at $10^{-22}$–$10^{-21}$ eV, Kobayashi et al. 2017, *Phys. Rev. D* 96, 123514), or added interactions / multiple fields that change the transfer function and the core physics.**

Why this matters for UDO-EFT even though Tim's $\Phi$ is (in the SFDM-like reading) much heavier: the bounds are on the *combination* (mass, fraction, interaction, production history). If any UDO-EFT variant lightens $\Phi$, splits it into components, or gives it a subdominant condensed fraction, it walks into this literature and must be re-scored there. Conversely, an eV $\Phi$ evades Lyman-$\alpha$ trivially (its Jeans scale is microscopic) — and therefore also gets **no** FDM credit: no kpc quantum-pressure cores, no granules, no soliton phenomenology. Core support at eV masses must come from *interactions* (the $P\sim\rho^3$ sector), with the interaction bounds of §6.6(c) attached.

### 8.3 Self-interacting and multi-field neighbours (brief, for the map)

- **SIDM proper** (Spergel & Steinhardt 2000): $\sigma/m\sim0.1$–$10\,\mathrm{cm^2\,g^{-1}}$ at dwarf velocities, falling to $\lesssim0.1$–$1$ at cluster velocities; gravothermal core collapse (Balberg, Shapiro & Inagaki 2002) can *steepen* inner profiles — recently invoked for the cluster galaxy–galaxy strong-lensing excess, where observed subhalo GGSL exceeds CDM by $\sim$ an order of magnitude and inner slopes $\gamma\gtrsim2.5$ are inferred (Meneghetti et al. 2020, *Science* 369, 1347; Dutra, Natarajan & Gilman 2025, *ApJ* 978, 38). A superfluid core model predicts *cored, shallow* centres — the opposite direction from core-collapsed SIDM in cluster subhalos. That contrast is a usable discriminator the project has not yet exploited.
- **Two-component / mixed models** (CDM + a condensed or fuzzy fraction): increasingly the default refuge of both SFDM and FDM under pressure. Scoring rule as in §6.6(a): name the fractions, fit them, and do not claim single-substance elegance.

---

## 9. Empirical status — synthesis

**Established (laboratory / mathematical, not in dispute):**
GP mean field for dilute gases; Bogoliubov spectrum; Landau criterion as an upper bound on dissipationless flow; two-fluid hydrodynamics with $\rho_s\ne$ condensate fraction; $P(X)$ EFT at $T=0$ and $F(X,B,Y)$ at finite $T$ (non-dissipative sector); quantised vortices, Feynman rule, Abrikosov lattices; BKT transition and universal jump in genuine 2D; Dolan–Jackiw / Weinberg finite-$T$ potential and generic symmetry restoration; Kibble–Zurek scaling in laboratory quenches. $^4$He numbers: $T_\lambda=2.17$ K, roton gap $\Delta/k_B\approx8.6$ K, Landau $v_c\approx58$ m/s, $\kappa=9.97\times10^{-8}\,\mathrm{m^2\,s^{-1}}$, $T=0$ condensate fraction $\approx7$–$10\%$ at full $\rho_s$.

**Established observationally (astrophysics):**
$a_0\simeq1.2\times10^{-10}\,\mathrm{m\,s^{-2}}$ and the tight kinematic RAR/BTFR in galaxies; MOND's residual $\sim\times2$ shortfall in clusters; Bullet-type lensing/gas offsets and $\sigma/m\lesssim1\,\mathrm{cm^2\,g^{-1}}$ (Randall et al. normalisation); Planck $N_{\rm eff}=2.99\pm0.17$; GW170817 $|c_{GW}/c-1|\lesssim10^{-15}$; KiDS lensing accelerations tracking the MOND-like relation to $\sim1$ Mpc (Brouwer et al. 2021) — the datum behind the SFDM lensing tension; Lyman-$\alpha$ lower bounds on ultralight masses as published in §8.2.

**Contested / model-dependent (both sides on record):**
Wide binaries (Chae anomaly vs Banik et al. $19\sigma$ Newtonian vs Cookson no-signal — systematics-dominated, unresolved); the strongest Lyman-$\alpha$ bound ($2\times10^{-20}$ eV, Rogers & Peiris) vs more conservative IGM treatments ($\sim2\times10^{-21}$ eV); SFDM SPARC acceptability (proponent Milky Way success vs proponent-led full-sample "unsatisfactory" verdict); whether AeST-style CDM-like fields count as "MOND" or as CDM by another name.

**Failed / abandoned in original form:**
SFDM as originally parametrised (single eV substance, $P\sim\rho^3$, thermalisation with bare $\sigma/m$ satisfying cluster bounds, clean core+NFW matching, MOND branch as the natural solution) — undermined jointly by Sharma–Khoury–Lubensky's own EoS/rate accounting, the 2021–22 fragmentation revision and degeneracy-tightened Bullet bound pushing to ultralight masses, the SPARC boundary-condition finding, and the 2023 weak-lensing incompatibility. No one of these alone is a formal no-go theorem for *every* superfluid variant; together they mean the 2015 model, as written, is not a viable complete theory, and its descendants are different theories that must be re-derived and re-fit. Vanilla $10^{-22}$ eV FDM as all of DM: ruled out as summarised in §8.2.

**Never yet supplied (by SFDM or, so far, by UDO-EFT):**
a completed relativistic cosmology (Boltzmann-level CMB/BAO/$P(k)$ fit) for a superfluid-DM substance; a microscopic derivation of a phonon–baryon coupling; a solved (not matched) finite-$T$ two-fluid halo; a merger simulation suite.

---

## 10. Project use — the exact questions this study arms

1. **Write $P(X)$ or withdraw "superfluid".** What is $\Phi$'s zero-$T$ phonon Lagrangian? If $P\propto X^{3/2}$ (or any non-analytic form), state: validity range in $X$, $X\to0$ completion, $c_s^2(X)$ and its sign, and the microscopic interaction (2-body vs 3-body vs running coupling) that produces the exponent. §3.1, §6.2.
2. **Finite-$T$ machinery checklist for the $\Phi$ transition.** Before any phase claim is scored, require: (i) $V_{\rm eff}(\Phi,T)$ or the finite-density equivalent, with thermal-mass term exhibited; (ii) which $T_c$ — ideal-gas (a), symmetry-restoration (b), or virial proxy (c) — and the translation of "$T$" into degeneracy $n\lambda_{\rm dB}^3$ and thermalisation rate $\Gamma t_H$; (iii) order of the transition and the theory that follows from it (3D-XY critical behaviour vs nucleation); (iv) the two-fluid closure $F(X,B,Y)$ or equivalent, with $\rho_s(T,\mu)/\rho$ as an output, not an input; (v) symmetry restoration vs non-restoration — if $\Phi$ condenses anywhere hot, show the negative thermal-mass eigenvalue and the bounded-below potential that permits it. §4.1–4.2, §3.2.
3. **What kills or saves a superfluid core in clusters — the decision list.** Saves: velocity-dependent effective $\sigma/m$ falling from $\gtrsim0.5\,\mathrm{cm^2\,g^{-1}}$ (galaxies, thermalisation) to $\lesssim1\,\mathrm{cm^2\,g^{-1}}$ *including the Bose-degeneracy enhancement* (clusters, Bullet); a normal-phase EoS that still supplies full cluster lensing mass with correct profiles; a demonstrated (simulated) subsonic/supersonic merger dichotomy matching Bullet/MACS J0025 offsets. Kills: degeneracy-enhanced rate $\mathcal{N}\sigma/m$ above the Randall bound at cluster velocities; a core that requires a per-cluster boundary condition; lensing mass shortfall in the normal phase. §6.6(a,c), §6.4, §6.7.
4. **The lensing fork (choose a horn, quantify it).** Does the $\Phi$-mediated extra force act on photons? No $\Rightarrow$ Mistele–McGaugh–Hossenfelder test applies: predict lensing accelerations to 1 Mpc and compare with KiDS RAR — SFDM failed this in current form. Yes $\Rightarrow$ supply the relativistic completion and pass GW170817, Shapiro, and lensing=dynamics consistency. §6.6(b).
5. **Branch and boundary-condition discipline in fits.** For every galaxy fit: is the solution on the claimed (MOND-like) branch of the phonon equations without a per-galaxy tuned boundary condition? Report $M/L$ vs galaxy size across a sample (SPARC-scale, $\gtrsim100$ galaxies), not single-galaxy successes. The Mistele et al. 2022 criteria are the template. §6.5, §6.6(f).
6. **Rotation $\Rightarrow$ vortices, with numbers.** For each modelled rotating core, compute $\Omega_{c1}$, $\kappa=h/m_\Phi$, $n_v=2\Omega/\kappa$, intervortex spacing vs core radius and vs $\xi$; state whether the model predicts 0 / 1 / many vortices and what they do to angular-momentum transport and to the assumed smooth profile. §5.1–5.2.
7. **Formation $\Rightarrow$ Kibble–Zurek defects.** Estimate $\hat\xi$ and initial defect density from the halo's actual quench (collapse) timescale and the correct universality class (3D-XY / model F for a $\lambda$-type transition); do not assume a pristine core. §4.4.
8. **Dimensionality check before using BKT or 3D BEC formulae.** Compare condensed-region thickness to $\xi$ and to the phase-correlation length. Disk film $\Rightarrow$ BKT, quasi-order only, universal-jump prediction for $\rho_s$ at the boundary. 3D halo $\Rightarrow$ BKT language withdrawn. §4.3.
9. **Global vs gauged $\Phi$.** State it. Global $\Rightarrow$ Goldstone cosmology + global-string bounds; gauged $\Rightarrow$ flux-tube tension and Planck $G\mu$ bounds; neither $\Rightarrow$ the "complex scalar condensate" claim is incomplete. §5.3.
10. **Mass-regime honesty (SFDM vs FDM credit/blame transfer).** At eV masses: no Lyman-$\alpha$ problem and no quantum-pressure cores — cores live or die by interaction EoS and its rate bounds. At $10^{-22}$–$10^{-20}$ eV masses: full FDM bound stack of §8.2 applies, including fraction limits. A draft may not import FDM soliton phenomenology into an eV model, nor SFDM phonon phenomenology into a gravity-only ultralight model.
11. **Cosmology as a deliverable, not a label.** "CDM-like dust early" must become: $w_\Phi(a)$, $c_{s,\Phi}^2(k,a)$ from the relativistic $P(X)$, $\Delta N_{\rm eff}$ at BBN/CMB from the $\Phi$ sector's thermal history (including consistency with the strength of any $\Phi$–baryon coupling), and a Boltzmann-code fit or an explicit statement that none exists. §3.3, §6.6(e).
12. **Discriminator not yet used by the project:** cluster subhalo inner slopes. GGSL data want steep ($\gamma\gtrsim2.5$) subhalo centres (core-collapsed SIDM direction); a superfluid-core $\Phi$ wants shallow/cored centres. A UDO-EFT prediction here is sharp and cheap to state. §8.3.

## 11. Frontier gaps — what the literature does not settle, that the project needs

1. **No completed superfluid-DM cosmology exists.** There is no public, Boltzmann-level SFDM fit to Planck + BAO + $P(k)$ comparable to what $\Lambda$CDM and AeST provide. Whether *any* single-substance superfluid can be dust at $z\sim1100$, MOND in galaxies at $z\sim0$, and normal in clusters — with one $F(X,B,Y)$ — is an open calculation, not a known result. This is the largest gap and the one UDO-EFT most directly inherits.
2. **No microscopic origin for a phonon–baryon coupling.** $\theta\rho_b$ (and by extension any medium–matter coupling of the strength UDO-EFT's "medium in motion" electromagnetism would need, which is far stronger and photon-coupled) has no derived UV completion, and its collateral signatures (equivalence-principle tests, stellar physics, early-universe thermalisation) have never been fully computed for the SFDM coupling, let alone for a photon coupling.
3. **The lensing RAR at $\sim$1 Mpc is not yet systematics-proof.** The KiDS result that drives the sharpest SFDM tension needs independent replication (Euclid / LSST-era lensing, different isolation and two-halo treatments). If it softens, SFDM's lensing problem softens with it; if it hardens, every matter-only extra-force model is in difficulty. The project should track this as a live external input, not a fixed premise.
4. **Thermalisation of a self-gravitating condensate halo has never been simulated end-to-end.** Fragmentation, tidal disruption of clumps, mutual friction, vortex tangles, and baryon back-reaction are each modelled piecemeal (2021–22 papers and FDM simulations cover parts). The true steady state of a thermalised superfluid halo — the thing both SFDM and UDO-EFT actually predict galaxies to be — is unknown.
5. **Wide binaries remain unresolved** (companion-modelling systematics), leaving the local low-acceleration force law — the cleanest in-principle discriminator between force and mass explanations — undecided as of the 2024–2026 literature.
6. **Finite-$T$ EoS beyond contact interactions.** Sharma–Khoury–Lubensky is mean-field/HFB for contact 2- and 3-body terms. Long-range, velocity-dependent, or resonantly enhanced interactions (the kinds that could reconcile galaxy thermalisation with cluster bounds) have no comparably complete $P(n,T)$, $\rho_s(T)$ treatment in the DM context.
7. **BKT / dimensional crossover in real galactic disks** has, to this author's knowledge, never been worked out for any DM condensate: no published calculation decides whether a disk-hosted condensate is 2D-BKT, 3D, or in the crossover, for SFDM, FDM, or any variant. UDO-EFT would be first — which means the project cannot cite its way past §4.3; it has to do the estimate.
8. **Defect fate in condensate halos.** Kibble–Zurek initial densities, vortex-lattice vs tangle evolution under self-gravity, and the observational signature (if any) of a galactic vortex array are all uncomputed at the level needed to score a model. The 2015 prediction of galactic vortices remains a prediction without a dedicated search.

---

## References (primary and load-bearing)

- Abo-Shaeer, J. R. et al. 2001, *Science* 292, 476 (BEC vortex lattices).
- Abbott, B. P. et al. (LIGO/Virgo) 2017, *ApJ* 848, L13, arXiv:1710.05834 (GW170817 / GRB 170817A, $c_{GW}$).
- Andronikashvili, E. L. 1946, *J. Phys. USSR* 10, 201 ($\rho_s$ measurement).
- Balberg, S., Shapiro, S. L. & Inagaki, S. 2002, *ApJ* 568, 475 (gravothermal collapse).
- Banik, I. et al. 2024, *MNRAS* 527, 4573, arXiv:2311.03436 (Gaia wide binaries, Newtonian preferred).
- Berezhiani, L. & Khoury, J. 2015, *Phys. Rev. D* 92, 103510, arXiv:1507.01019; 2016, *Phys. Lett. B* 753, 639, arXiv:1506.07877.
- Berezhiani, L., Famaey, B. & Khoury, J. 2018, *JCAP* 09, 021, arXiv:1711.05748.
- Berezhiani, L., Cintia, G. & Warkentin, M. 2021, arXiv:2101.08117 (core fragmentation).
- Berezhiani, L., Cintia, G. & Khoury, J. 2022, arXiv:2212.10577 (thermalisation, fragmentation, tidal disruption).
- Berezinskii, V. L. 1971, *Sov. Phys. JETP* 32, 493.
- Bogoliubov, N. N. 1947, *J. Phys. USSR* 11, 23.
- Brouwer, M. M. et al. 2021, *A&A* 650, A113 (KiDS lensing RAR).
- Chae, K.-H. 2023, *ApJ* 952, 128 (wide-binary anomaly).
- Clowe, D. et al. 2006, *ApJ* 648, L109 (Bullet Cluster lensing).
- Dolan, L. & Jackiw, R. 1974, *Phys. Rev. D* 9, 3320.
- Dutra, I., Natarajan, P. & Gilman, D. 2025, *ApJ* 978, 38 (GGSL, core collapse).
- Dvali, G., Melfo, A. & Senjanović, G. 1995, *Phys. Rev. Lett.* 75, 4559, arXiv:hep-ph/9507230 (symmetry non-restoration).
- Feynman, R. P. 1955, in *Progress in Low Temperature Physics* 1, 17.
- Gross, E. P. 1961, *Nuovo Cimento* 20, 454; Pitaevskii, L. P. 1961, *Sov. Phys. JETP* 13, 451.
- Hossenfelder, S. & Mistele, T. 2020, *MNRAS* 498, 3484, arXiv:2003.07324 (Milky Way SFDM).
- Hu, W., Barkana, R. & Gruzinov, A. 2000, *Phys. Rev. Lett.* 84, 3758 (fuzzy CDM).
- Hui, L., Ostriker, J. P., Tremaine, S. & Witten, E. 2017, *Phys. Rev. D* 95, 043541, arXiv:1610.08297.
- Iršič, V. et al. 2017, *Phys. Rev. Lett.* 119, 031302, arXiv:1703.04683 (Lyman-$\alpha$ FDM).
- Kibble, T. W. B. 1976, *J. Phys. A* 9, 1387; Zurek, W. H. 1985, *Nature* 317, 505.
- Kirzhnits, D. A. & Linde, A. D. 1972, *Phys. Lett. B* 42, 471.
- Kobayashi, T. et al. 2017, *Phys. Rev. D* 96, 123514 (Lyman-$\alpha$, ULA fractions).
- Kosterlitz, J. M. & Thouless, D. J. 1973, *J. Phys. C* 6, 1181; Nelson, D. R. & Kosterlitz, J. M. 1977, *Phys. Rev. Lett.* 39, 1201.
- Landau, L. D. 1941, *J. Phys. USSR* 5, 71 (two-fluid / criterion); Tisza, L. 1938, *Nature* 141, 913.
- Lee, T. D., Huang, K. & Yang, C. N. 1957, *Phys. Rev.* 106, 1135.
- Madison, K. W. et al. 2000, *Phys. Rev. Lett.* 84, 806 (BEC vortices).
- McGaugh, S. S., Lelli, F. & Schombert, J. M. 2016, *Phys. Rev. Lett.* 117, 201101 (radial acceleration relation).
- Meneghetti, M. et al. 2020, *Science* 369, 1347 (cluster GGSL excess).
- Mistele, T., McGaugh, S. S. & Hossenfelder, S. 2022, *A&A* 664, A164 (SPARC SFDM fits); 2023, *JCAP* 09, 004, arXiv:2303.08560 (weak-lensing tension).
- Mocz, P. et al. 2017, *MNRAS* 471, 4559 (BECDM halo relaxation, core–halo relation).
- Nicolis, A. 2011, arXiv:1108.2513 (finite-$T$ relativistic superfluid EFT); Nicolis, A., Penco, R. & Rosen, R. A. 2013, arXiv:1307.0517 (coset construction).
- Planck Collaboration 2020, *A&A* 641, A6, arXiv:1807.06209 ($N_{\rm eff}=2.99\pm0.17$).
- Randall, S. W. et al. 2008, *ApJ* 679, 1173 (Bullet $\sigma/m$ bound).
- Rogers, K. K. & Peiris, H. V. 2021, *Phys. Rev. Lett.* 126, 071302, arXiv:2007.12705.
- Schive, H.-Y., Chiueh, T. & Broadhurst, T. 2014, *Nature Phys.* 10, 496, arXiv:1406.6586 (soliton cores).
- Sharma, A., Khoury, J. & Lubensky, T. C. 2019, *JCAP* 05, 054, arXiv:1809.08286 (finite-$T$ EoS).
- Skordis, C. & Złośnik, T. 2021, *Phys. Rev. Lett.* 127, 161302, arXiv:2007.00082 (AeST).
- Son, D. T. 2002, arXiv:hep-ph/0204199; Son, D. T. & Wingate, M. 2006, *Annals Phys.* 321, 197 ($P(X)$ EFT).
- Vilenkin, A. & Shellard, E. P. S. 1994, *Cosmic Strings and Other Topological Defects* (Cambridge UP).
- Weinberg, S. 1974, *Phys. Rev. D* 9, 3357.

*End of Academy 01.*
