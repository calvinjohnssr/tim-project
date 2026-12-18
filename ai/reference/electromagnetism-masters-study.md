# Electromagnetism — A Master's-Level Graduate Reference
## For evaluating and constructing unification claims involving electromagnetism and optical / medium substrates

**Conventions used throughout.** SI for classical/macroscopic work, except where stated; $c$ explicit.
For covariant work signature $(-,+,+,+)$, $\eta_{\mu\nu}=\mathrm{diag}(-1,1,1,1)$,
$F^{0i}=-E^i/c$, $F^{ij}=-\epsilon^{ijk}B_k$.
For QED $\hbar=c=1$, Heaviside–Lorentz units, $\alpha=e^2/4\pi\simeq1/137.036$.
Jackson 3rd ed. uses SI in Chs. 1–10 and Gaussian units thereafter — *every formula
quoted from Jackson Chs. 11–16 must be unit-converted before comparison with SI work;
most amateur errors in this area are unit-system errors.* Landau & Lifshitz (LL)
*The Classical Theory of Fields* (CTF) and *Electrodynamics of Continuous Media*
(ECM, with Pitaevskii) use Gaussian units throughout.

**How to use this reference.** Each section states (i) hypotheses, (ii) the derivation
in outline at the level a master's candidate must be able to reproduce on a closed-book
paper, (iii) the domain of validity and the failure modes. §6 is the examination standard
and the trap list — a unification claim that fails any item in §6.2 has failed at
master's level, irrespective of its other merits.

---

## Summary

1. Vacuum electromagnetism is the unique (up to the $\theta$-term) local, Lorentz-invariant,
gauge-invariant theory of a massless spin-1 field coupled to a conserved current at
two-derivative order. Its content is fixed by the action in §1.1; everything else —
Poynting's theorem, stress, angular momentum, radiation — is a Noether / Green-function
consequence, not an independent postulate.
2. Macroscopic electromagnetism is *derived*, by spatial averaging of the microscopic
equations, only in the regime $\lambda \gg a$ (wavelength $\gg$ interatomic spacing) and
with constitutive relations that are in general non-local in space and time,
$\mathbf D(\omega,\mathbf k)$, $\mathbf B(\omega,\mathbf k)$. A constant, real, scalar
$n$ is a triple idealisation: no dispersion, no absorption, no anisotropy. Kramers–Kronig
forbids the first two being dropped independently.
3. The Gordon optical metric (§2.5) is exact only as a statement about *rays* in the
geometric-optics, dispersionless, isotropic, impedance-matched limit. It is a ray
(Fresnel) metric, not a spacetime metric: it is frequency-dependent in any real medium,
different excitations do not share it, it has no Einstein equations, no back-reaction,
and no equivalence-principle status. Treating it as gravity is the single most common
category error in optical-substrate unification claims.
4. A conformal metric change $\tilde g_{\mu\nu}=A\,g_{\mu\nu}$ does **nothing** to light
cones and nothing to 4D Maxwell theory (conformal invariance, §3.4). A disformal term
$B\,\partial_\mu\phi\,\partial_\nu\phi$ tilts/stretches the cone *relative to the cone of
matter coupled to $g$*, changes the measured speed of light direction-dependently,
but — for a pure metric coupling — gives *both polarisations the same cone, hence no
birefringence*. Birefringence requires two distinct Fresnel surfaces (anisotropy,
Heisenberg–Euler $F^4$ terms, or non-metric couplings). See §3.5.
5. At the quantum level any replacement theory must reproduce: a massless photon
(gauge invariance $\Rightarrow$ Ward identities $\Rightarrow Z_1=Z_2$, charge universality),
the positive one-loop $\beta$-function and screening, $\alpha(M_Z)\simeq1/128$,
the Uehling correction to Coulomb's law, Heisenberg–Euler light-by-light scattering
(now observed), and anomaly cancellation / the ABJ anomaly that fixes
$\Gamma(\pi^0\to\gamma\gamma)$. A classical-field derivation alone reproduces none of these
numbers. See §5.6 for the checklist.

---

## 1. Classical Electrodynamics at Graduate Level

*Canon: Jackson Chs. 6, 7, 9–12, 14, 16; LL-CTF §§17–29, 62–90; Zangwill Chs. 15–23;
Heald & Marion Chs. 8–12 for a first pass.*

### 1.1 Maxwell's equations as a relativistic field theory — action and derivation

**Hypotheses.** Flat (or given curved) spacetime; a 1-form potential $A_\mu$; matter
described by a conserved current $J^\mu$, $\partial_\mu J^\mu=0$; locality; at most first
derivatives of $A$ in the kinetic term; Lorentz invariance.

$$S[A,J]= \int d^4x\left[-\frac{1}{4\mu_0c}F_{\mu\nu}F^{\mu\nu}-J^\mu A_\mu\right],
\qquad F_{\mu\nu}\equiv\partial_\mu A_\nu-\partial_\nu A_\mu .$$

(In natural units the kinetic term is $-F^2/4$.)

**Derivation a candidate must reproduce.**
(a) Vary $A_\nu$: $\delta S=0$ gives the *inhomogeneous* equations
$\partial_\mu F^{\mu\nu}=\mu_0 c\,J^\nu$ (i.e. $\nabla\!\cdot\!\mathbf E=\rho/\varepsilon_0$,
$\nabla\times\mathbf B=\mu_0\mathbf J+\mu_0\varepsilon_0\partial_t\mathbf E$).
(b) The *homogeneous* equations are not equations of motion: they are the Bianchi identity
$\partial_{[\lambda}F_{\mu\nu]}=0$, automatic *because* $F=dA$
($\nabla\!\cdot\!\mathbf B=0$, $\nabla\times\mathbf E=-\partial_t\mathbf B$). Hence:
no magnetic sources $\Longleftrightarrow$ a globally defined $A$ exists (on a topologically
trivial region). Introducing magnetic charge $J_m$ breaks $F=dA$ globally — §3.2.
(c) Consistency: taking $\partial_\nu$ of the inhomogeneous equation, the LHS vanishes
identically by antisymmetry of $F$, so $\partial_\nu J^\nu=0$ is *forced*. Charge
conservation is not an extra assumption; a non-conserved source has no solution.
(d) Gauge invariance: $A_\mu\to A_\mu+\partial_\mu\chi$ leaves $F$ invariant and changes
$S$ by $-\int J^\mu\partial_\mu\chi = +\int\chi\,\partial_\mu J^\mu$ (boundary term dropped),
which vanishes iff the current is conserved. Gauge invariance and charge conservation
are the same statement (Noether's second / first theorems respectively).

**Uniqueness remark.** Adding $\mathcal L_\theta\propto\theta\,F_{\mu\nu}\tilde F^{\mu\nu}$
is a total derivative for constant $\theta$ (no classical effect; it matters for
topology, axions, and $\theta$-vacua). Adding $F^4$ terms is Born–Infeld / Heisenberg–Euler
territory (§5.5): they break superposition and generically introduce birefringence.
Adding $\tfrac12 m^2A_\mu A^\mu$ is Proca — §5.1.

### 1.2 Stress–energy tensor and conservation laws — derived

Canonical Noether tensor from translation invariance is neither symmetric nor
gauge-invariant. The correct object is the Hilbert / Belinfante–Rosenfeld tensor,
$T^{\mu\nu}=-\frac{2}{\sqrt{-g}}\delta S_{\rm EM}/\delta g_{\mu\nu}$:

$$T^{\mu\nu}=\frac1{\mu_0}\left[F^{\mu\alpha}F^\nu{}_{\alpha}
-\tfrac14\eta^{\mu\nu}F_{\alpha\beta}F^{\alpha\beta}\right],\qquad
T^\mu{}_\mu=0\ \text{(4D, see §3.4)}.$$

Components: $T^{00}=u=\tfrac{\varepsilon_0}{2}E^2+\tfrac{1}{2\mu_0}B^2$;
$cT^{0i}=S^i$, $\mathbf S=\mathbf E\times\mathbf B/\mu_0$ (Poynting vector);
$T^{ij}=-\sigma^{ij}$, $\sigma^{ij}=\varepsilon_0(E^iE^j-\tfrac12\delta^{ij}E^2)
+\mu_0^{-1}(B^iB^j-\tfrac12\delta^{ij}B^2)$ (Maxwell stress).

**Poynting's theorem (derive, don't quote).** Dot $\mathbf E$ into Ampère–Maxwell,
$\mathbf B$ into Faraday, subtract, use $\nabla\!\cdot\!(\mathbf E\times\mathbf B)$
identity:
$$\frac{\partial u}{\partial t}+\nabla\!\cdot\!\mathbf S=-\mathbf J\!\cdot\!\mathbf E.$$
The RHS is the work done *by the field on matter*; the theorem is energy bookkeeping
for field + matter, not field alone. Likewise $\partial_\mu T^{\mu\nu}_{\rm EM}
=-F^{\nu\alpha}J_\alpha/c$ : field momentum alone is not conserved; field + particles is.
Angular momentum: $\mathbf L_{\rm EM}=\varepsilon_0\int\mathbf r\times(\mathbf E\times\mathbf B)\,d^3x$,
with a gauge-invariant split into spin and orbital parts only in the transverse
(Coulomb-gauge / helicity) decomposition — §3.3. *Trap:* $\mathbf E\times\mathbf A$-type
"field angular momentum" densities that are gauge-dependent are not observables.

### 1.3 Potentials and gauge fixing — what is physical in each gauge

$A_\mu\to A_\mu+\partial_\mu\chi$; $\phi\to\phi-\partial_t\chi$,
$\mathbf A\to\mathbf A+\nabla\chi$. Physical: $\mathbf E,\mathbf B$, and (quantum-mechanically)
holonomies $\exp(ie\oint A/\hbar)$ — Aharonov–Bohm. Not physical: $\phi,\mathbf A$ at a point.

| | Lorenz $\partial_\mu A^\mu=0$ | Coulomb $\nabla\!\cdot\!\mathbf A=0$ |
|---|---|---|
| Equations | $\Box A^\mu=-\mu_0cJ^\mu$, all four components wave equations, manifest covariance | $\nabla^2\phi=-\rho/\varepsilon_0$ (instantaneous), $\Box\mathbf A_T=\dots$ with transverse source only |
| Residual freedom | $\chi$ with $\Box\chi=0$ | time-independent $\chi(\mathbf x)$ (fixed by boundary conditions) |
| Physical degrees | 2 transverse photons after residual gauge + constraint remove 2 of 4 | $\mathbf A_T$ *is* the 2 physical degrees; $\phi$ is a non-propagating constraint (Coulomb energy) |
| Use / danger | Retarded Green functions, covariance, QED quantisation | Radiation, bound states, spin/orbital split. Danger: the instantaneous $\phi$ does **not** signal acausality — the longitudinal part of $\mathbf E$ from $\mathbf A_T$ cancels it exactly in $\mathbf E$ |

Retarded Green function (Lorenz gauge): $G_{\rm ret}(x)= \frac{1}{2\pi}\theta(t)\delta(x^2)$ in 4D,
giving $A^\mu(\mathbf x,t)=\frac{\mu_0}{4\pi}\int [J^\mu]/R\,d^3x'$ with $[\ ]$ at
$t_{\rm ret}=t-R/c$. Jefimenko's equations are the same statement for $\mathbf E,\mathbf B$
directly (Jackson §6.5).

**Boundary conditions** (interface, no free surface current/charge unless stated):
$\hat n\!\cdot\!(\mathbf D_2-\mathbf D_1)=\sigma_f$,
$\hat n\!\cdot\!(\mathbf B_2-\mathbf B_1)=0$,
$\hat n\times(\mathbf E_2-\mathbf E_1)=0$,
$\hat n\times(\mathbf H_2-\mathbf H_1)=\mathbf K_f$. Radiation condition at infinity:
Sommerfeld, $\lim_{r\to\infty}r(\partial_r-ik)E=0$ (outgoing only) — without it the
retarded solution is not unique.

### 1.4 Multipole expansions

Hypotheses: source confined to $r'\le d$; field point $r\gg d$; harmonic time dependence
$e^{-i\omega t}$ with size parameter $kd$ the controlling small parameter for radiation.

- Static: $\phi=\frac1{4\pi\varepsilon_0}\sum_l r^{-(l+1)}\int r'^l P_l(\cos\gamma)\rho\,d^3x'$;
monopole = total charge (exact, conserved), dipole $\mathbf p=\int\mathbf r'\rho\,d^3x'$, etc.
- Radiating (Jackson Ch. 9; Zangwill Ch. 20): expand the retarded potential in $kd$;
electric dipole (E1) $\sim kd$, magnetic dipole (M1) and electric quadrupole (E2)
$\sim(kd)^2$ in power. Radiated power E1:
$P=\frac{|\ddot{\mathbf p}|^2}{6\pi\varepsilon_0c^3}$ (time-averaged
$\frac{\omega^4|\mathbf p|^2}{12\pi\varepsilon_0c^3}$).
Vector spherical harmonics give the exact (all-$l$) version; truncation is justified
only for $kd\ll1$. *Trap:* a "dipole approximation" used at $kd\sim1$ (e.g. optical
frequencies for a $\sim$100 nm structure) is uncontrolled.

### 1.5 Radiation theory

**Liénard–Wiechert (derive in outline).** Point charge on worldline $\mathbf r_p(t')$;
solve $\Box A^\mu=-\mu_0cJ^\mu$ with the retarded Green function; the $\delta$-function
$\delta(t'-t+R(t')/c)$ contributes the Jacobian $\kappa\equiv1-\hat{\mathbf n}\!\cdot\!\boldsymbol\beta$,
$\boldsymbol\beta=\mathbf v/c$:
$$\phi=\frac{q}{4\pi\varepsilon_0}\Big[\frac1{\kappa R}\Big]_{\rm ret},\qquad
\mathbf A=\frac{\boldsymbol\beta}{c}\phi\Big|_{\rm ret}.$$
Differentiating (keeping $t_{\rm ret}(\mathbf x,t)$ implicit — this is where the
$\kappa^{-3}$ comes from) splits $\mathbf E$ into a *velocity field* $\propto R^{-2}$,
generalised Coulomb, $\propto(1-\beta^2)$, and an *acceleration (radiation) field*
$\propto R^{-1}$:
$$\mathbf E_{\rm rad}=\frac{q}{4\pi\varepsilon_0c}
\left[\frac{\hat{\mathbf n}\times\{(\hat{\mathbf n}-\boldsymbol\beta)\times\dot{\boldsymbol\beta}\}}
{\kappa^{3}R}\right]_{\rm ret},\qquad \mathbf B_{\rm rad}=\hat{\mathbf n}\times\mathbf E_{\rm rad}/c .$$

**Larmor and its relativistic generalisation.** Instantaneous power through a large sphere,
from $\mathbf S$ of the radiation field, non-relativistic:
$P=\frac{q^2a^2}{6\pi\varepsilon_0c^3}$. Lorentz-invariant generalisation (Liénard):
$$P=\frac{q^2\gamma^6}{6\pi\varepsilon_0c^3}\Big[a^2-|\boldsymbol\beta\times\mathbf a|^2\Big]
=\frac{q^2\gamma^4}{6\pi\varepsilon_0c^3}\Big[a_\perp^2+\gamma^2a_\parallel^2\Big]\ \text{(decomposed w.r.t. }\mathbf v).$$
Consequences to state: $a_\parallel$ radiation is enhanced by $\gamma^2$ relative to
$a_\perp$ at fixed acceleration — hence linear accelerators radiate negligibly compared
with rings; for circular motion $P\propto\gamma^4/\rho^2$ ($\rho$ = bending radius).

**Cyclotron / synchrotron (outline; full spectrum in §4.3).** Non-relativistic circular
motion: radiation at the single frequency $\omega_0=eB/m$ (cyclotron), dipole pattern
$\propto\sin^2\theta$. Relativistic: beaming into a cone of half-angle $\sim1/\gamma$
about $\mathbf v$; an observer receives pulses of duration
$\Delta t\sim \rho/(\gamma^3c)$, hence a continuum up to
$\omega_c=\tfrac32\gamma^3c/\rho=\tfrac32\gamma^2 eB\sin\alpha/(mc)$ ($\alpha$ = pitch angle).
The $\gamma^3$ is: one $\gamma$ from beaming geometry, $\gamma^2$ from
$(1-\beta)\simeq1/2\gamma^2$ arrival-time compression. Schott–Schwinger spectrum:
$\frac{dP}{d\omega}\propto F(\omega/\omega_c)$,
$F(x)=x\int_x^\infty K_{5/3}(\xi)d\xi$; $F\sim x^{1/3}$ ($x\ll1$), $\sim\sqrt{x}\,e^{-x}$ ($x\gg1$),
peak at $0.29\,\omega_c$.

**Radiation reaction (state honestly).** Abraham–Lorentz–Dirac,
$m\dot v^\mu = F^\mu_{\rm ext}+\frac{q^2}{6\pi\varepsilon_0c^3}(\ddot v^\mu-\dots)$,
has runaway and pre-acceleration pathologies; the Landau–Lifshitz reduction of order
(substitute the external-force acceleration into the correction) is the usable classical
equation. Jackson Ch. 16. No classical point-charge self-energy problem is "solved" —
it is renormalised away already classically by mass renormalisation, a precursor of §5.

### 1.6 Scattering and diffraction essentials

- Thomson: free electron, $\omega\ll mc^2/\hbar$, dipole radiation of the driven charge,
$\frac{d\sigma}{d\Omega}=r_e^2\frac{1+\cos^2\theta}{2}$ (unpolarised),
$\sigma_T=\frac{8\pi}{3}r_e^2$, $r_e=e^2/4\pi\varepsilon_0mc^2$. Frequency-independent.
- Rayleigh: bound charge, $\omega\ll\omega_0$: $\sigma\propto\omega^4$ — the same
$\omega^4|\mathbf p|^2$ as §1.4.
- Mie: $kd\sim1$, exact multipole series — no shortcut.
- Born approximation and optical theorem: $\sigma_{\rm tot}=\frac{4\pi}{k}\mathrm{Im}\,f(0)$,
from unitarity / energy conservation; a claimed cross-section violating it is wrong.
- Diffraction: Kirchhoff / Huygens–Fresnel as the scalar, paraxial, large-aperture
approximation to the vector boundary-value problem; Babinet's principle; the exact
theory is Jackson Ch. 10 (boundary conditions on screens, vector Kirchhoff).
Fraunhofer = far-field Fourier transform of the aperture — state $k a^2/z\ll1$.

---

## 2. EM in Media — The Project-Critical Part

*Canon: LL-ECM §§1–7 (averaging, constitutive), §§58–84 (dispersion, moving media,
magneto-optics in the standard ordering); Jackson §§4, 6.6, 7.5–7.11; Zangwill Chs. 17–19.*

### 2.1 Macroscopic equations from microscopic averaging

Microscopic equations are Maxwell's with *all* charges (LL notation $e,\mathbf h$).
Define macroscopic fields by spatial averaging over a "physically infinitesimal" volume:
$a^3\ll V\ll\lambda^3$ — *this scale separation is the hypothesis*; it fails for
metamaterials with $a\sim\lambda$, for spatially dispersive media, and near interfaces
at atomic scale.
$$\mathbf E=\langle\mathbf e\rangle,\quad \mathbf B=\langle\mathbf h\rangle,\quad
\rho_{\rm bound}=-\nabla\!\cdot\!\mathbf P,\quad
\mathbf J_{\rm bound}=\partial_t\mathbf P+c\,\nabla\times\mathbf M\ (\text{Gaussian form}),$$
$$\mathbf D\equiv\varepsilon_0\mathbf E+\mathbf P,\qquad
\mathbf H\equiv\mathbf B/\mu_0-\mathbf M.$$
Averaging then *derives* (Jackson §6.6, LL-ECM §1):
$\nabla\!\cdot\!\mathbf D=\rho_f$, $\nabla\times\mathbf H=\mathbf J_f+\partial_t\mathbf D$,
with $\nabla\!\cdot\!\mathbf B=0$, $\nabla\times\mathbf E=-\partial_t\mathbf B$ unchanged
in form. $\mathbf D,\mathbf H$ are *defined bookkeeping fields* containing the averaged
bound sources; $\mathbf E,\mathbf B$ are the averaged microscopic fields and are what
enter the Lorentz force on a test charge. **This is Trap No. 1 (§6.2):** $\mathbf D$ is
not "the electric field in the medium" and $\mathbf H$ is not "the magnetic field";
energy density, force, and photon momentum questions answered with the wrong pair are
wrong. (Minkowski vs Abraham momentum, $\mathbf D\times\mathbf B$ vs
$\mathbf E\times\mathbf H/c^2$, is precisely this distinction; both are correct as
different field+matter splits of a conserved total.)

The averaging does **not** derive the constitutive relations — it derives the *form*
of the equations. $\mathbf P,\mathbf M$ as functionals of $\mathbf E,\mathbf B$ is
material physics (quantum mechanics of the medium) and must be supplied.

### 2.2 Constitutive relations — the general form

Linear, causal, in general non-local:
$$D_i(\mathbf r,t)=\varepsilon_0E_i+\int_0^\infty\!\!\int \varepsilon_{ij}(\tau,\mathbf r-\mathbf r')\,
E_j(\mathbf r',t-\tau)\,d^3r'd\tau\ \xrightarrow{\text{Fourier}}\ 
D_i(\omega,\mathbf k)=\varepsilon_{ij}(\omega,\mathbf k)E_j(\omega,\mathbf k).$$
Reductions, each an *assumption to be named*:
(i) local / no spatial dispersion: $\varepsilon_{ij}(\omega,\mathbf k)\to\varepsilon_{ij}(\omega)$
— requires $ka\ll1$; fails near excitons, in plasmas ($\varepsilon(\omega,k)$ essential,
§4), and for natural optical activity, which *is* first-order spatial dispersion;
(ii) isotropic: $\varepsilon_{ij}=\varepsilon\,\delta_{ij}$, $\mu_{ij}=\mu\,\delta_{ij}$;
(iii) lossless: $\varepsilon,\mu$ real (then Kramers–Kronig forces them constant — §2.3);
(iv) static: $\omega\to0$.
Energy density in a dispersive lossless medium is **not** $\tfrac12(\mathbf E\!\cdot\!\mathbf D+\mathbf B\!\cdot\!\mathbf H)$;
it is Brillouin's
$u=\tfrac14\big[\frac{d(\omega\varepsilon)}{d\omega}|E_\omega|^2+
\frac{d(\omega\mu)}{d\omega}|H_\omega|^2\big]$ (LL-ECM §80 in Gaussian form).
Using the non-dispersive formula in a dispersive medium can give negative energies —
a standard amateur tell.

**General bianisotropic form** (Tellegen representation):
$$\mathbf D=\bar{\bar\varepsilon}\,\mathbf E+\bar{\bar\xi}\,\mathbf H,\qquad
\mathbf B=\bar{\bar\zeta}\,\mathbf E+\bar{\bar\mu}\,\mathbf H,$$
four $3\times3$ tensors $=$ 36 complex parameters per frequency. (Boys–Post representation
uses $(\mathbf E,\mathbf B)\to(\mathbf D,\mathbf H)$ and carries the Post constraint
$\mathrm{Tr}(\bar{\bar\alpha}-\bar{\bar\beta})=0$; a claimed constitutive set violating
it in that representation is inconsistent.)
Reductions by symmetry — the table a candidate must be able to fill in:

| Symmetry imposed | Consequence |
|---|---|
| Lossless (Hermiticity of the $6\times6$ constitutive matrix) | $\bar{\bar\varepsilon}=\bar{\bar\varepsilon}^\dagger$, $\bar{\bar\mu}=\bar{\bar\mu}^\dagger$, $\bar{\bar\xi}=\bar{\bar\zeta}^\dagger$ |
| Reciprocity (Lorentz / Onsager, no external $\mathbf B_0$, no motion) | $\bar{\bar\varepsilon}=\bar{\bar\varepsilon}^{T}$, $\bar{\bar\mu}=\bar{\bar\mu}^{T}$, $\bar{\bar\xi}=-\bar{\bar\zeta}^{T}$ |
| Isotropy + reciprocity | $\bar{\bar\xi}=-\bar{\bar\zeta}=i\kappa\,\mathbf 1/c$-type chiral (Pasteur) term only; the symmetric Tellegen parameter $\chi$ is forced to zero for a truly reciprocal isotropic medium (Post constraint debate — a non-zero isotropic Tellegen medium would be non-reciprocal) |
| Cubic / uniaxial crystal symmetry | $\varepsilon=\mathrm{diag}(\varepsilon_\perp,\varepsilon_\perp,\varepsilon_\parallel)$ etc. |
| External $\mathbf B_0$ (magneto-optic, §2.6) | antisymmetric off-diagonal $\varepsilon_{xy}=-\varepsilon_{yx}\propto B_0$ allowed *because* $\mathbf B_0$ breaks time-reversal; reciprocity becomes $\varepsilon_{ij}(\mathbf B_0)=\varepsilon_{ji}(-\mathbf B_0)$ (Onsager–Casimir) |

Covariantly all of this is one object: the constitutive tensor
$\chi^{\mu\nu\rho\sigma}$ ($H^{\mu\nu}=\tfrac12\chi^{\mu\nu\rho\sigma}F_{\rho\sigma}$),
antisymmetric in each pair, symmetric under pair exchange (lossless), 36 $\to$ 21
independent components (20 + 1 axion / totally antisymmetric piece
$\chi^{[\mu\nu\rho\sigma]}\propto\theta\,\epsilon^{\mu\nu\rho\sigma}$, which is the
$\theta$-term of §1.1). Vacuum: $\chi$ built from $\eta$ alone. *Any proposed
"medium" or "substrate" model must be translatable into a $\chi^{\mu\nu\rho\sigma}$
(or its non-linear generalisation) — if it cannot be, it has not yet specified
how light propagates in it.*

### 2.3 Dispersion and absorption — Kramers–Kronig

**Derivation.** Linear response $P(t)=\varepsilon_0\int_0^\infty\chi(\tau)E(t-\tau)d\tau$
with $\chi(\tau)=0$ for $\tau<0$ (*causality, the only input* besides linearity,
passivity and $\chi(\omega)\to0$ as $|\omega|\to\infty$). Hence $\varepsilon(\omega)$
is analytic in the upper half $\omega$-plane; closing the Cauchy contour there gives,
for $\varepsilon(\omega)-\varepsilon_0$:
$$\mathrm{Re}\,\varepsilon(\omega)-\varepsilon_0=
\frac{2}{\pi}\,\mathcal P\!\!\int_0^\infty\frac{\omega'\,\mathrm{Im}\,\varepsilon(\omega')}
{\omega'^2-\omega^2}\,d\omega',\qquad
\mathrm{Im}\,\varepsilon(\omega)=
-\frac{2\omega}{\pi}\,\mathcal P\!\!\int_0^\infty
\frac{\mathrm{Re}\,\varepsilon(\omega')-\varepsilon_0}{\omega'^2-\omega^2}\,d\omega'.$$
**Consequences.** (1) Dispersion and absorption are not independent: a model with
$n(\omega)\ne$ const and zero absorption over any band is acausal/unphysical.
(2) $\mathrm{Im}\,\varepsilon>0$ for a passive medium at $\omega>0$ (sign fixed by
$e^{-i\omega t}$ convention — state yours). (3) Sum rules:
$\int_0^\infty\omega\,\mathrm{Im}\,\varepsilon\,d\omega=\frac{\pi}{2}\omega_p^2$
($f$-sum rule, $\omega_p^2=Ne^2/\varepsilon_0m$), and $\varepsilon(\omega\to\infty)\to
\varepsilon_0(1-\omega_p^2/\omega^2)$: *every* medium becomes transparent, $n\to1$,
at sufficiently high frequency. A substrate with $n\ne1$ at arbitrarily high $\omega$
violates the sum rule. (4) Group velocity $v_g=d\omega/dk$ can exceed $c$ or be
negative near an absorption line (anomalous dispersion) without violating causality;
the *front* (signal) velocity is $\le c$ always (Sommerfeld–Brillouin precursors).
Canonical microscopic model: Lorentz oscillator
$\varepsilon(\omega)=\varepsilon_0\big[1+\frac{\omega_p^2}{\omega_0^2-\omega^2-i\gamma\omega}\big]$;
Drude = $\omega_0=0$ case (metals, plasmas §4).

### 2.4 Anisotropy

Uniaxial/biaxial: Fresnel equation for the wave-normal surface is *quartic* — in
general **two** sheets, i.e. two rays (ordinary/extraordinary in the uniaxial case)
with different speeds and polarisations for one $\mathbf k$ direction. This — two
Fresnel surfaces — is the precise meaning of birefringence. A single quadratic cone
(one metric) can never be birefringent; see §3.5. Energy flow (ray direction,
$\mathbf S$) $\ne$ wave-normal direction in anisotropic media (walk-off).

### 2.5 Moving media, Fresnel–Fizeau drag, and the Gordon metric — full treatment

**Fresnel drag, derivation 1 (velocity addition).** Medium rest frame $S'$: light speed
$c/n$ (dispersionless for now). Lab frame $S$: medium moves at $v\parallel$ propagation.
Relativistic velocity addition, $u=\frac{u'+v}{1+u'v/c^2}$ with $u'=c/n$:
$$u=\frac{c}{n}+v\Big(1-\frac1{n^2}\Big)+O(v^2/c).$$
The coefficient $f=1-1/n^2$ is Fresnel's drag coefficient (1818), measured by Fizeau
(1851, flowing water). No ether is dragged wholly or not at all; the formula is pure
special relativity + $c/n$ in the rest frame.

**With dispersion (Laue).** Transform the dispersion relation $\omega'=ck'/n(\omega')$
instead of a single speed; to first order in $v$:
$$f=1-\frac1{n^2}+\frac{\omega}{n}\frac{dn}{d\omega}\qquad
\text{(phase drag; an analogous formula with }n_g\text{ holds for group drag).}$$
A derivation that omits the $dn/d\omega$ term is the dispersionless special case only.

**Derivation 2 (constitutive tensor / Minkowski).** In the rest frame
$\mathbf D=\varepsilon\mathbf E$, $\mathbf B=\mu\mathbf H$. Boosting the *fields*
($\mathbf E_\parallel,\mathbf B_\parallel$ invariant; $\mathbf E_\perp,\mathbf B_\perp$
mix) gives, in the lab, magnetoelectric cross-terms: a moving dielectric is
*bianisotropic* in the lab frame even if isotropic at rest (Minkowski constitutive
relations, 1908). E.g. to $O(v)$: $\mathbf D+\mathbf v\times\mathbf H/c^2$-type and
$\mathbf B-\mathbf v\times\mathbf E/c^2$-type combinations satisfy the rest-frame
relations. Fresnel drag follows from the plane-wave dispersion of these relations.
*This is the derivation that generalises to the Gordon metric; the velocity-addition
derivation does not.*

**Gordon metric — derivation.** Hypotheses, all essential: (H1) geometric optics,
$\lambda\ll$ scale of variation of $\varepsilon,\mu,u^\mu$; (H2) isotropic in rest frame;
(H3) dispersionless, $n=$ const over the wave packet; (H4) (for the single-metric form
in its cleanest version) impedance matching / the constitutive tensor taken in the
form $H^{\mu\nu}=\frac12\chi^{\mu\nu\rho\sigma}F_{\rho\sigma}$ with $\chi$ built from
$g_{\mu\nu},u_\mu,\varepsilon,\mu$.
Insert the eikonal ansatz $A_\mu=a_\mu e^{iS/\epsilon}$, $k_\mu=\partial_\mu S$, into
Maxwell's equations with the constitutive tensor; at leading order in $\epsilon$ the
polarisation condition $\det[\dots]=0$ factorises and gives a single dispersion surface
$$\hat g^{\mu\nu}k_\mu k_\nu=0,\qquad
\boxed{\ \hat g^{\mu\nu}=g^{\mu\nu}+(1-n^2)\,u^\mu u^\nu,\qquad
\hat g_{\mu\nu}=g_{\mu\nu}+\Big(1-\frac1{n^2}\Big)u_\mu u_\nu\ }$$
(Gordon 1923, *Ann. Phys.* **72**, 421; $n^2=\varepsilon\mu$ in units $\varepsilon_0=\mu_0=1$;
signs flip with the opposite metric signature — check before comparing sources).
Rays $dx^\mu/d\lambda=\hat g^{\mu\nu}k_\nu$, $\dot k_\mu=-\tfrac12\partial_\mu\hat g^{\alpha\beta}k_\alpha k_\beta$
are null geodesics of $\hat g$. Expanding $\hat g$ for $u^\mu\simeq(1,\mathbf v/c)$
the off-diagonal $\hat g_{0i}\propto(1-1/n^2)v_i/c$ term *is* the Fresnel drag.

**Exact domain and why it is not a spacetime metric** — the project-critical list:
1. *Rays only.* $\hat g$ encodes the eikonal (ray) limit. It says nothing about
amplitudes, polarisation transport beyond leading order, diffraction, or tunnelling.
At next order in $\epsilon$ polarisation couples to ray curvature (spin-Hall / Rytov effects).
2. *Dispersion destroys uniqueness.* Real $n=n(\omega)$: there is one $\hat g(\omega)$
per frequency, i.e. no single metric at all. A broadband pulse does not follow geodesics
of any one $\hat g$.
3. *Anisotropy destroys uniqueness differently:* two Fresnel sheets $\Rightarrow$ two
optical metrics (bimetric ray structure), not one.
4. *Absorption* makes $n$, hence $\hat g$, complex — no Lorentzian geometry.
5. *Not dynamical.* $\hat g$ does not satisfy Einstein's equations, has no
$T_{\mu\nu}$ source law, no Bianchi-identity dynamics, no back-reaction: the medium's
$u^\mu,\varepsilon,\mu$ are prescribed background data living in the true spacetime
$g_{\mu\nu}$, which remains the metric that (a) all non-optical matter couples to,
(b) defines causality for everything except these rays, (c) is what clocks and rods measure.
6. *Non-universality.* Electrons, sound, and light of another frequency in the same
medium each see a *different* effective metric (or none). The equivalence principle —
universality of the metric — is exactly what fails. Barceló–Liberati–Visser's standard
verdict: analogue/effective metrics mimic *kinematics* (cones, horizons, geodesics),
not *dynamics* (Einstein equations).
7. *Conformal redundancy:* $\hat g$ and $\Omega^2\hat g$ have the same null geodesics
(unparametrised), so even the ray data fix $\hat g$ only up to a conformal factor.

Hence: "light in a medium follows geodesics of an effective metric" is a true,
useful, 100-year-old theorem about *optics*. It licenses no conclusion that the
medium *is* spacetime, that gravity is optical, or that $g_{\mu\nu}$ can be replaced
by $\hat g_{\mu\nu}$ in any other equation.

### 2.6 Magneto-optics

External $\mathbf B_0\parallel\hat z$: $\varepsilon_{xy}=-\varepsilon_{yx}=i g$ ($g\propto B_0$
to first order) in the dielectric tensor. Eigenmodes for $\mathbf k\parallel\mathbf B_0$
are circularly polarised with $n_{R}\ne n_{L}$: **Faraday rotation**
$\theta=V B_0 L$, $V$ = Verdet constant; *non-reciprocal* (rotation doubles on a
reflected return pass — the test that distinguishes it from reciprocal optical activity,
which cancels). $\mathbf k\perp\mathbf B_0$: linear birefringence, Cotton–Mouton
($\Delta n\propto B_0^2$). Kerr magneto-optic effect = reflected-light version.
Microscopically: $\mathbf B_0$ splits the Lorentz-oscillator resonance for the two
circular polarisations ($\omega_0\to\omega_0\pm\omega_L$, Larmor frequency) — a
derivation every candidate should do once. The QED vacuum itself is a magneto-optic
medium at $O(\alpha^2)$ via Heisenberg–Euler: $\Delta n\sim\frac{\alpha}{30\pi}(B/B_c)^2$,
$B_c=m^2c^2/e\hbar\simeq4.4\times10^9$ T ($4.4\times10^{13}$ G) — §5.5.

---

## 3. Relativistic and Covariant Structure

*Canon: LL-CTF §§17–27; Jackson Chs. 11–12; Zangwill Chs. 21–22.*

### 3.1 Field tensor and invariants

$F^{\mu\nu}$ as above; dual $\tilde F^{\mu\nu}=\tfrac12\epsilon^{\mu\nu\rho\sigma}F_{\rho\sigma}$
($\mathbf E\to c\mathbf B$, $\mathbf B\to-\mathbf E/c$ under duality). Exactly two
independent algebraic invariants:
$$I_1=\tfrac12F_{\mu\nu}F^{\mu\nu}=B^2-E^2/c^2,\qquad
I_2=\tfrac12F_{\mu\nu}\tilde F^{\mu\nu}=-2\,\mathbf E\!\cdot\!\mathbf B/c\ 
\text{(up to convention-dependent factors — state yours).}$$
Classification: $I_1>0$ magnetic-like (a frame exists with $\mathbf E=0$),
$I_1<0$ electric-like, $I_1=I_2=0$ null (plane wave; $\mathbf E\perp\mathbf B$,
$|\mathbf E|=c|\mathbf B|$ in every frame). Any Lorentz-invariant local Lagrangian
for a single field strength is a function $\mathcal L(I_1,I_2)$ — this is why
Heisenberg–Euler and Born–Infeld have the forms they do.

### 3.2 Duality and its breaking

Source-free equations are invariant under $SO(2)$ duality rotations
$(\mathbf E+i c\mathbf B)\to e^{i\theta}(\mathbf E+ic\mathbf B)$. Electric sources
break it: $\partial_\mu F^{\mu\nu}=J_e^\nu$, $\partial_\mu\tilde F^{\mu\nu}=0$.
Restoring it requires magnetic sources $J_m$ in the second equation, which forces
$F\ne dA$ globally and, quantum-mechanically, the **Dirac quantisation condition**:
single-valuedness of a charge-$q$ wavefunction patched around the monopole (or
invisibility of the Dirac string) requires, in rationalised natural units,
$$q\,g=2\pi n,\quad n\in\mathbb Z\qquad(\text{equivalently }eg=n\hbar/2\text{ in Gaussian units}).$$
Logical status, stated precisely: *if* one monopole of charge $g$ exists anywhere,
*then* all electric charges are multiples of $2\pi/g$. It is a conditional theorem,
not a mechanism and not evidence that monopoles exist; and compact $U(1)$ / grand
unification supplies an independent mechanism (charge lattice from a simple group).
**Trap:** "charge is quantised, therefore monopoles / therefore my substrate" is a
non-sequitur — see §6.2. Note also Noether: duality invariance of the *source-free*
theory gives helicity conservation (below), and it is broken by sources and by
generic $\mathcal L(I_1,I_2)$ except the special cases Maxwell and ModMax.

### 3.3 Helicity

For free fields, helicity $\Lambda=\int \mathbf A_T\!\cdot\!\mathbf B\,d^3x$ (transverse
potential; gauge-invariant for the free field with suitable boundary conditions) is
conserved and equals (photon number of helicity $+1$) $-$ (helicity $-1$), in units of
$\hbar$. Optical helicity / chirality density in media generalisations require the
same care with $\mathbf D,\mathbf H$ vs $\mathbf E,\mathbf B$ as §2.1. In a dispersive
or absorbing medium helicity of the field alone is not conserved — field + matter is.

### 3.4 Conformal invariance in 4D and its consequences

Under $g_{\mu\nu}\to\Omega^2 g_{\mu\nu}$, $A_\mu\to A_\mu$ (weight 0):
$\sqrt{-g}\,g^{\mu\alpha}g^{\nu\beta}F_{\mu\nu}F_{\alpha\beta}$ is invariant *iff*
$d=4$ ($\sqrt{-g}\to\Omega^4$, each inverse metric $\Omega^{-2}$). Hence in 4D:
$T^\mu{}_\mu=0$ on shell; Maxwell theory has no intrinsic length scale; plane-wave
propagation is conformally invariant; and **a conformal metric deformation cannot
change light cones, cannot change $c$, cannot produce birefringence, and cannot be
detected by any purely electromagnetic experiment** (it can be detected through
massive matter, whose action is not conformally invariant — that is how conformal
scalar couplings are in fact constrained, by fifth-force / equivalence-principle tests).
Corollary for model-building: a proposed coupling of the form "EM sees
$A(\phi)g_{\mu\nu}$" is, for the EM sector alone, *empty*. It must either be
non-universal (different $A$ for different species — then it is an equivalence-principle
violation and is bounded as such) or it does nothing to light.

### 3.5 Disformal couplings — what they do to EM propagation, exactly

Bekenstein (1993): the most general metric constructible from $g_{\mu\nu}$, a scalar
$\phi$ and its first derivatives, respecting causality and the weak equivalence
principle (universal coupling), is
$$\tilde g_{\mu\nu}=A(\phi,X)\,g_{\mu\nu}+B(\phi,X)\,\partial_\mu\phi\,\partial_\nu\phi,
\qquad X=-\tfrac12 g^{\alpha\beta}\partial_\alpha\phi\,\partial_\beta\phi .$$
Suppose EM is coupled to $\tilde g$ (matter action $S_m[\tilde g,\Psi]$) while
gravitation is governed by $g$. (If *everything*, gravity included, is rewritten in
$\tilde g$, the disformal form is a field redefinition with no invariant content
until a second sector coupled to $g$ is specified — always ask *relative to what*.)

**Null cones.** $k$ null w.r.t. $\tilde g$ iff
$$0=\tilde g^{\mu\nu}k_\mu k_\nu\ \Longleftrightarrow\ 
A^{-1}\Big[g^{\mu\nu}k_\mu k_\nu-\frac{B}{A+B(\partial\phi)^2}
\big(g^{\mu\nu}k_\mu\partial_\nu\phi\big)^2\Big]=0
\ \text{(schematic inverse; derive via Sherman–Morrison).}$$
- $B=0$: $\tilde g^{\mu\nu}k_\mu k_\nu=A^{-1}g^{\mu\nu}k_\mu k_\nu$: cone unchanged (§3.4).
- $B\ne0$, timelike $\partial\phi$ (cosmological $\phi(t)$): in the $\phi$ rest frame
the cone is rescaled in time only: light speed relative to $g$-matter becomes
$c_{\rm EM}^2/c^2 = A/(A-2BX)$-type (exact factor convention-dependent; the invariant
statement is $c_{\rm EM}\ne c$ by an amount $\sim BX/A$). Isotropic, direction-independent.
- $B\ne0$, general $\partial\phi$: the cone is *tilted and stretched along
$\partial\phi$*: $c_{\rm EM}$ depends on the angle between $\mathbf k$ and
$\nabla\phi$. This is cone *anisotropy*, still a single cone.
- **Birefringence: no, not from a metric coupling alone.** Both polarisations obey
the same $\tilde g^{\mu\nu}k_\mu k_\nu=0$ at geometric-optics leading order, because
there is one metric. Claims of "disformal birefringence" in the literature refer to
(i) non-metric disformal-type operators coupling $\partial\phi$ directly to $F$
(e.g. $\partial_\mu\phi\,\partial_\nu\phi\,F^{\mu\alpha}F^\nu{}_\alpha$ with
coefficients not assembled into a single $\tilde g$ for both polarisations in a
background field), (ii) disformal coupling in a background electromagnetic field,
where the two polarisation eigenmodes of the *combined* system split, or
(iii) $F^4$ / Heisenberg–Euler-type terms generated alongside. A candidate must
identify which of (i)–(iii) is meant; "disformal $\Rightarrow$ birefringent" without
that identification is not a derivation.
- **Observational bounds.** (a) Speed: GW170817/GRB 170817A — if gravitons follow
$g$ and photons $\tilde g$ (or vice versa),
$-3\times10^{-15}<(c_g-c_\gamma)/c<+7\times10^{-16}$ (1.74 s delay over $\sim$40 Mpc),
which kills $O(1)$ cosmological disformal speed shifts at the present epoch unless
screened / tuned; note the published Galileon-disformal analyses find the *specific*
models they study too weakly coupled to be constrained even by this — bounds are
model-by-model, not a blanket number. (b) Laboratory photons in magnetic fields
(light-shining-through-walls, polarisation rotation/ellipticity — PVLAS/BMV class
experiments) constrain disformal photon couplings that fifth-force experiments
cannot see, because disformal terms vanish for static non-relativistic sources
(Brax–Burrage–Davis). (c) CMB blackbody / spectral-distortion and varying-$\alpha$
bounds constrain cosmological time variation induced by $A(\phi),B(\phi)$.
(d) Vacuum-birefringence polarimetry bounds the (i)–(iii) birefringent operators
directly: QED predicts $\Delta n\approx4\times10^{-24}$ at $B=1$ T (from §5.5);
no non-QED birefringence has been observed.

---

## 4. Plasma and Astrophysical EM

*Canon: Rybicki & Lightman, Radiative Processes in Astrophysics, Chs. 1–8;
LL-ECM §§58–66 for plasma dielectric theory; a plasma text (e.g. Chen; Bellan) for MHD.*

### 4.1 Graduate plasma basics

Test charge in a plasma: linearised Poisson–Boltzmann gives the screened potential
$\phi=\frac{q}{4\pi\varepsilon_0 r}e^{-r/\lambda_D}$,
$$\lambda_D=\sqrt{\frac{\varepsilon_0 k_BT_e}{n_ee^2}}\quad
\text{(electrons; add species as } \lambda_D^{-2}=\sum_s\lambda_{Ds}^{-2}\text{)},\qquad
\omega_{pe}=\sqrt{\frac{n_ee^2}{\varepsilon_0m_e}},\qquad \lambda_D=v_{th,e}/\omega_{pe}.$$
Plasma criteria: $\lambda_D\ll L$ (quasineutrality on scale $L$),
$N_D=\tfrac43\pi n\lambda_D^3\gg1$ (collective, not discrete-particle, behaviour),
$\omega_{pe}\tau_{\rm coll}\gg1$. Dielectric function (longitudinal, unmagnetised,
fluid/cold limit): $\varepsilon(\omega)=1-\omega_{pe}^2/\omega^2$; transverse waves
$\omega^2=\omega_{pe}^2+k^2c^2$ — a plasma is a medium with a *cutoff*, and below
$\omega_{pe}$ waves are evanescent. This is the cleanest physical example of §2.2:
$\varepsilon(\omega,k)$ with essential spatial dispersion (warm plasma: Landau damping,
a collisionless damping from resonant particles, invisible to any fluid model).

### 4.2 MHD — limits and where they fail

Ideal MHD: single-fluid equations + $\mathbf E+\mathbf v\times\mathbf B=0$
(infinite conductivity), induction $\partial_t\mathbf B=\nabla\times(\mathbf v\times\mathbf B)$,
frozen-in flux (Alfvén's theorem), Alfvén speed $v_A=B/\sqrt{\mu_0\rho}$,
Lundquist number $S=\mu_0Lv_A/\eta$.
*Validity:* scales $\gg$ ion inertial length $d_i=c/\omega_{pi}$ and ion gyroradius
$\rho_i$; frequencies $\ll\omega_{ci}$; collisional or effectively collisional closure.
*Failures (each is a research field):* (i) current sheets thinning to $d_i,\rho_i$
$\to$ Hall term $\mathbf J\times\mathbf B/ne$ in Ohm's law, electron pressure /
inertia — collisionless reconnection; (ii) pressure anisotropy, Landau damping,
kinetic instabilities (mirror, firehose) — no scalar-pressure closure;
(iii) shocks: a collisionless shock's width is set by kinetic scales
($\rho_i$, $d_i$) and particle reflection, not by viscosity/resistivity; MHD jump
conditions (Rankine–Hugoniot) still hold for the *asymptotic* states because they
are just conservation laws — state this distinction.
**Reconnection (statement + scaling).** Sweet–Parker: steady resistive layer,
mass conservation + Ohm's law across a layer of length $L$, thickness $\delta$:
$v_{\rm in}/v_A\sim\delta/L\sim S^{-1/2}$ — far too slow ($S\sim10^{12}$ in the corona
$\Rightarrow10^{-6}$) for flares. Petschek: shortened diffusion region + standing slow
shocks, $v_{\rm in}/v_A\sim\pi/(8\ln S)$ — fast, but collapses to Sweet–Parker in
uniform-resistivity MHD simulations. Modern resolution: plasmoid instability of
Sweet–Parker sheets for $S\gtrsim S_c\sim10^4$ (rate $\sim0.01$, weakly $S$-dependent)
and Hall/collisionless reconnection with rate $\sim0.1\,v_A$. Any of these quoted
without its regime is incomplete.

### 4.3 Synchrotron theory as the workhorse diagnostic

Single electron: §1.5, $\omega_c=\tfrac32\gamma^2\omega_B\sin\alpha$,
$\omega_B=eB/m$; total power $P=\tfrac43\sigma_Tc\,\gamma^2\beta^2U_B$,
$U_B=B^2/2\mu_0$ — note the Thomson-cross-section form: synchrotron and inverse-Compton
($U_B\to U_{\rm rad}$) are the same formula, so $L_{\rm IC}/L_{\rm syn}=U_{\rm rad}/U_B$
is a magnetometer.
**Ensemble (the canonical computation, §6.1).** $N(\gamma)d\gamma=K\gamma^{-p}d\gamma$,
use the $\delta$-approximation $P(\omega,\gamma)\approx P_{\rm tot}\,
\delta(\omega-\omega_c(\gamma))$ (or integrate $F$ exactly — same index):
$$j_\nu\propto\int K\gamma^{-p}P_{\rm tot}(\gamma)\,
\delta\!\big(\nu-\tfrac32\gamma^2\nu_B\sin\alpha\big)d\gamma
\ \propto\ B^{(p+1)/2}\,\nu^{-(p-1)/2}.$$
So $I_\nu\propto\nu^{-\alpha_s}$ with $\boxed{\alpha_s=(p-1)/2}$, $p=1+2\alpha_s$ read
straight off the radio spectrum. Diagnostics: maximum linear polarisation
$\Pi_{\max}=(p+1)/(p+7/3)$ ($\approx70$–$75\%$) for a uniform field, ordered-field
polarisation maps $\mathbf B_\perp$; synchrotron self-absorption at low $\nu$:
$I_\nu\propto\nu^{5/2}$ (independent of $p$ — a brightness-temperature statement);
radiative cooling break: electrons above $\gamma_b$ (cooling time $=$ age) steepen
$N$ by one power, so $\alpha_s$ steepens by exactly $\Delta\alpha_s=1/2$ above $\nu_b$.
Equipartition / minimum-energy $B$ estimates assume (and must state) the proton-to-electron
energy ratio and the filling factor.

### 4.4 Radiative transfer essentials

Specific intensity $I_\nu$, transfer equation along a ray
$\frac{dI_\nu}{ds}=-\alpha_\nu I_\nu+j_\nu$; source function $S_\nu=j_\nu/\alpha_\nu$;
optical depth $\tau_\nu=\int\alpha_\nu ds$; $I_\nu\to S_\nu$ for $\tau\gg1$,
$I_\nu\simeq j_\nu L$ for $\tau\ll1$; Kirchhoff $S_\nu=B_\nu(T)$ in LTE.
- *Bremsstrahlung (free–free):* $j_\nu\propto n_en_iT^{-1/2}e^{-h\nu/kT}\bar g_{ff}$,
roughly flat in $\nu$ below $kT/h$, exponential above; free–free absorption
$\alpha_\nu\propto n_en_iT^{-3/2}\nu^{-2}\bar g_{ff}$.
- *Thomson / Compton:* Thomson limit $h\nu\ll mc^2$ in the electron rest frame:
elastic, $\sigma_T$ (§1.6). Compton: Klein–Nishina fall-off at high energy;
inverse-Compton power $P=\tfrac43\sigma_Tc\gamma^2U_{\rm rad}$; Compton $y$-parameter
and Sunyaev–Zel'dovich effect as the integrated version.
- *Polarisation transport:* Stokes vector $(I,Q,U,V)$ along the ray,
$d\mathbf S/ds=-\bar{\bar\alpha}\,\mathbf S+\mathbf j$ with a $4\times4$ absorption/
conversion matrix: Faraday rotation ($\propto\lambda^2$, $V$-mixing of $Q,U$;
rotation measure $RM\propto\int n_eB_\parallel ds$) and Faraday conversion
(linear$\leftrightarrow$circular, in relativistic / anisotropic plasmas), plus
the plasma–vacuum resonance mode conversion in magnetar magnetospheres where
plasma and Heisenberg–Euler vacuum birefringence (§§2.6, 5.5) compete — the one
astrophysical setting where vacuum birefringence is an $O(1)$ transport effect.

---

## 5. Quantum Electrodynamics Foundations

*Canon: Peskin & Schroeder (P&S) Chs. 2–7, 12, 16, 19; Schwartz Chs. 8, 13–19, 24.
Photon sector only, per the mission.*

### 5.1 The photon as the $U(1)$ gauge boson — masslessness and charge conservation

Quantise $A_\mu$ with $\mathcal L=-\tfrac14F^2+\bar\psi(i\!\not\!D-m)\psi$,
$D_\mu=\partial_\mu+ieA_\mu$. A mass term $\tfrac12m_\gamma^2A_\mu A^\mu$ is *not*
invariant under $A\to A+d\chi$: it breaks gauge invariance explicitly. Consequences
of breaking it (Proca theory): 3 polarisations instead of 2 (a longitudinal mode);
Yukawa instead of Coulomb, $\phi=\frac{q}{4\pi\varepsilon_0r}e^{-m_\gamma r}$ (in
$\hbar=c=1$ units for the exponent); frequency-dependent light speed
$\omega^2=k^2+m_\gamma^2$; charge conservation survives in Proca only because the
coupling is still to a conserved current (take $\partial_\mu$ of the Proca equation:
$m_\gamma^2\partial\!\cdot\!A=-\partial\!\cdot\!J=0$ forces the Lorenz condition as an
*equation of motion*, not a gauge choice). Gauge invariance $\Rightarrow$ masslessness
is the statement in reverse: an *exact, unbroken* $U(1)$ gauge symmetry forbids the
mass term; a massive photon requires either explicit breaking (Proca) or spontaneous
breaking (Higgs / Stückelberg — in which case there is extra scalar physics, and
several astrophysical photon-mass bounds are evaded: Adelberger–Dvali–Gruzinov).
**PDG bound (adopted):** $m_\gamma<1\times10^{-18}$ eV (Ryutov, solar-wind MHD),
i.e. a Coulomb range $\gtrsim1$ AU. More aggressive galactic-field numbers
($\sim10^{-26}$–$10^{-27}$ eV) are listed by the PDG but *not adopted*, precisely
because of the mechanism-dependence above — quote the adopted bound and say why.
*Why gauge invariance also gives charge universality:* the coupling $e$ is the same
for every species because there is one $A_\mu$ and the Ward identity (below) ties
each species' coupling renormalisation to its own field renormalisation, leaving
only the universal photon renormalisation.

### 5.2 Ward identities

From gauge invariance of the generating functional (or: from $\partial_\mu J^\mu=0$
inside correlators):
$$q_\mu\Gamma^\mu(p+q,p)=S^{-1}(p+q)-S^{-1}(p)\quad\text{(Ward–Takahashi)},\qquad
q_\mu\Pi^{\mu\nu}(q)=0\quad\text{(photon self-energy transversality)},$$
$$\Gamma^\mu(p,p)=\frac{\partial S^{-1}}{\partial p_\mu}\ \Rightarrow\ Z_1=Z_2 .$$
Consequences a candidate must derive the chain for: (i) $\Pi^{\mu\nu}$ has the form
$(q^2g^{\mu\nu}-q^\mu q^\nu)\Pi(q^2)$ — no photon mass is *generated* by loops
($\Pi(0)$ mass-like terms are forbidden; a regulator that produces one, e.g. a naive
momentum cutoff, is gauge-violating and must be repaired — dimensional regularisation
or Pauli–Villars preserves the identity); (ii) charge renormalisation is purely
photon-field renormalisation, $e_0=Z_3^{-1/2}e$ (with $Z_1=Z_2$), hence universal (§5.1);
(iii) longitudinal photons decouple from physical $S$-matrix elements.

### 5.3 Running of $\alpha$ and charge screening — sign and one-loop result

One-loop vacuum polarisation (fermion loop, P&S §7.5 / Ch. 12):
$i\Pi^{\mu\nu}=$ loop integral; impose transversality (§5.2), renormalise at
$\hat\Pi(0)=0$ (on-shell: $\alpha$ is defined by low-energy Coulomb scattering):
$$\hat\Pi(q^2)\equiv\Pi(q^2)-\Pi(0)=
-\frac{2\alpha}{\pi}\int_0^1\!dx\,x(1-x)\,
\ln\!\frac{m^2-x(1-x)q^2}{m^2}\ \xrightarrow{|q^2|\gg m^2}\
-\frac{\alpha}{3\pi}\ln\frac{-q^2}{m^2}.$$
Resumming the 1PI chain (geometric series in the propagator):
$$\alpha_{\rm eff}(Q^2)=\frac{\alpha}{1-\hat\Pi(-Q^2)}
=\frac{\alpha}{1-\frac{\alpha}{3\pi}\ln\frac{Q^2}{m^2}},\qquad
\beta(\alpha)\equiv\mu\frac{d\alpha}{d\mu}=\frac{2\alpha^2}{3\pi}+O(\alpha^3)
\quad\text{per Dirac fermion of unit charge},$$
in general $\beta(\alpha)=\frac{2\alpha^2}{3\pi}\sum_fN_c^fQ_f^2$.
**Sign, physically:** virtual $e^+e^-$ pairs orient around a test charge and *screen*
it (like a dielectric, $\varepsilon>1$): the effective charge is *smaller* at large
distance / small $Q^2$ and *grows* at short distance — $\beta>0$, QED is not
asymptotically free, opposite to QCD where gluon self-coupling anti-screens.
Numbers: $\alpha(0)^{-1}=137.036$, $\alpha(M_Z)^{-1}\simeq127.9$–$128$ (all charged
species, with thresholds — a one-species extrapolation does not give this number).
Formal Landau pole at $Q\sim m_e e^{3\pi/2\alpha}\sim10^{286}$ GeV: outside any
domain where QED alone is trusted; it is a statement about the theory's UV
incompleteness, not a prediction.

### 5.4 Vacuum polarisation in position space — the Uehling potential

Fourier-transforming the $\hat\Pi$-corrected photon propagator for a static charge
(P&S §5.1 / Schwartz): for $r\gg\lambda_C=\hbar/mc$,
$$V(r)=-\frac{e^2}{4\pi r}\left[1+\frac{\alpha}{4\sqrt\pi}\,
\frac{e^{-2r/\lambda_C}}{(r/\lambda_C)^{3/2}}+\dots\right]
\qquad\text{(attractive for opposite charges; sign per stated convention),}$$
and a spectral (Källén–Lehmann) integral form valid at all $r$, with the correction
$\sim\frac{2\alpha}{3\pi}\ln(\lambda_C/r)$ at $r\ll\lambda_C$. Physics: the screening
cloud of §5.3 has size $\sim\lambda_C$; probing inside it sees more of the bare charge.
Measurable: it is a (small, precisely computed) contribution to the Lamb shift and
the dominant QED correction in muonic atoms. A replacement theory of EM that gets
Coulomb's law right classically but has no vacuum polarisation gets muonic-atom
spectroscopy wrong.

### 5.5 Heisenberg–Euler effective action — derivation outline

Integrate out the electron in a *constant* background $F$ (fields varying slowly on
$\lambda_C$, $\omega\ll mc^2/\hbar$): $\Gamma^{(1)}[F]=-i\,\mathrm{Tr}\ln(i\!\not\!D-m)$.
Schwinger's proper-time representation gives the closed form
$\mathcal L^{(1)}\propto\int_0^\infty\frac{ds}{s^3}e^{-m^2s}
\big[(es)^2ab\coth(eas)\cot(ebs)-1-\tfrac{(es)^2}{3}(a^2-b^2)\big]$,
$a,b$ built from $I_1,I_2$ (§3.1). Weak-field expansion ($F\ll F_c$):
$$\mathcal L=\frac{\varepsilon_0}{2}(E^2-c^2B^2)+
\frac{2\alpha^2\hbar^3\varepsilon_0^2}{45m^4c}\Big[(E^2-c^2B^2)^2
+7c^2(\mathbf E\!\cdot\!\mathbf B)^2\Big]+\dots$$
(Heisenberg–Euler 1936; Euler–Kockel form.) Consequences: vacuum becomes a non-linear,
*bianisotropic-like* medium with $\mathbf D=\partial\mathcal L/\partial\mathbf E$,
$\mathbf H=-\partial\mathcal L/\partial\mathbf B$ non-linear in the fields;
light-by-light scattering ($\sigma\propto\alpha^4\omega^6/m^8$ at low $\omega$);
vacuum birefringence in a background $\mathbf B$ (two different indices for the two
polarisations — note: two Fresnel surfaces from an $F^4$ Lagrangian, exactly the
§3.5 mechanism (iii)); Schwinger pair production, rate $\propto
\exp(-\pi E_c/E)$, $E_c=m^2c^3/e\hbar\simeq1.3\times10^{18}$ V/m, from the imaginary
part of $\mathcal L^{(1)}$ for electric-like fields. **Status:** light-by-light
scattering is observed (ATLAS, ultra-peripheral Pb–Pb, $8.2\sigma$,
$\sigma_{\gamma\gamma\to\gamma\gamma}=78\pm15$ nb, consistent with QED);
direct laboratory vacuum birefringence (PVLAS/BMV class) has not yet reached the
QED prediction $\Delta n\sim4\times10^{-24}$/T²-scaled value. Both statements, with
that asymmetry, are the correct summary — do not upgrade the second.

### 5.6 Anomalies — $\pi^0$ decay and consistency conditions

Classically (massless fermions) the axial current $j_5^\mu=\bar\psi\gamma^\mu\gamma_5\psi$
is conserved. The triangle diagram $\langle j_5 j j\rangle$ cannot be regularised
preserving both vector (gauge) and axial Ward identities; preserving the vector one
(required — it is gauge invariance) forces the **ABJ anomaly** (Adler; Bell–Jackiw 1969;
P&S Ch. 19):
$$\partial_\mu j_5^\mu=\frac{e^2}{16\pi^2}\,
\epsilon^{\mu\nu\rho\sigma}F_{\mu\nu}F_{\rho\sigma}
\quad\text{(per unit-charge Dirac fermion; colour/charge factors for quarks).}$$
The coefficient is exact at one loop (Adler–Bardeen: no higher-order corrections).
Applied via PCAC it *fixes* $\Gamma(\pi^0\to\gamma\gamma)$ — including the factor
$N_c=3$ from the quark loop, historically evidence for colour — where naive current
algebra (Sutherland–Veltman) gave $\approx0$. **Lessons for consistency:** (1) a
classical symmetry need not survive quantisation; a model built on a classical
symmetry argument must check anomalies. (2) If the anomalous current is *gauged*,
the theory is inconsistent (loss of unitarity/renormalisability) — hence anomaly
cancellation $\sum Q^3=0$-type conditions constrain the fermion content of any gauge
theory, and are satisfied generation-by-generation in the Standard Model.
(3) 't Hooft anomaly matching constrains the low-energy spectrum of any UV completion.

### 5.7 What a derivation of EM "from something else" must reproduce at the quantum level

Not a classical field configuration — all of the following, quantitatively:
1. A massless spin-1 quantum with exactly 2 polarisations and no longitudinal mode
in the physical spectrum (or a Proca/Higgs sector inside the §5.1 bounds).
2. Exact $U(1)$ gauge invariance in the quantum theory: Ward identities, $Z_1=Z_2$,
charge universality across $e,\mu,$ quarks (tested to extraordinary precision),
and no generated photon mass.
3. The one-loop $\beta$-function with the *positive* sign and the measured running
$\alpha:1/137.036\to\approx1/128$ at $M_Z$, with correct thresholds for every charged species.
4. Vacuum polarisation as a function of distance: Uehling potential, Lamb shift,
muonic-atom shifts, and the electron anomalous magnetic moment
$a_e=\alpha/2\pi+\dots$ (theory–experiment agreement at $10^{-12}$ level — the
single most precise test any EM replacement must survive).
5. Heisenberg–Euler non-linearity with the coefficients $(1,7)$ of §5.5:
light-by-light cross-section, and (prospectively) vacuum birefringence at the QED value.
6. Anomaly structure: ABJ coefficient, $\pi^0\to\gamma\gamma$ rate, and anomaly
cancellation if any chiral fermions are gauged.
7. Charge quantisation *with a mechanism* (compact $U(1)$, monopole, or embedding
in a simple group) or an honest statement that charges are input parameters.
8. Locality, unitarity, Lorentz invariance and causality at the level already tested
(e.g. §3.5 speed bounds; photon-mass and Lorentz-violation limits in the PDG /
SME data tables). A substrate with a preferred frame must confront the
Lorentz-violation bounds, which reach $10^{-20}$-type levels in the photon sector.

---

## 6. The Examination Standard

### 6.1 Canonical problems a master's graduate must be able to solve

Closed-book, derivation-level. (Textbook anchors in brackets.)

1. **Action to equations to conservation.** From $S=-\int F^2/4-\int J\!\cdot\!A$ derive
both pairs of Maxwell equations, show $\partial\!\cdot\!J=0$ is forced, derive
Poynting's theorem and $T^{\mu\nu}$, and show $T^\mu{}_\mu=0$. [Jackson §6; LL-CTF §29]
2. **Gauges.** Solve for the retarded potentials of a given source in Lorenz gauge;
transform to Coulomb gauge; explain why the instantaneous Coulomb potential is not
acausal. [Jackson §6.3–6.5]
3. **Fresnel drag, two ways.** (a) From relativistic velocity addition, including the
Laue dispersion correction $f=1-1/n^2+\frac{\omega}{n}dn/d\omega$.
(b) From boosting the rest-frame constitutive relations (Minkowski) and solving the
lab-frame dispersion relation. Show the two agree at $O(v/c)$. [LL-ECM §§77–78-type
treatment; LL-CTF §90-type]
4. **Gordon metric.** Starting from $H^{\mu\nu}=\tfrac12\chi^{\mu\nu\rho\sigma}F_{\rho\sigma}$
for an isotropic medium with 4-velocity $u^\mu$, insert the eikonal ansatz, obtain
$\hat g^{\mu\nu}k_\mu k_\nu=0$ with $\hat g^{\mu\nu}=g^{\mu\nu}+(1-n^2)u^\mu u^\nu$,
list every hypothesis used, and give one explicit physical situation violating each.
5. **Kramers–Kronig.** Derive the relations from causality + analyticity; use them to
show a medium cannot have frequency-dependent $n$ with zero absorption everywhere,
and verify them for the Lorentz oscillator.
6. **Liénard–Wiechert to Larmor.** Derive the velocity/acceleration field split and
$P=\frac{q^2\gamma^6}{6\pi\varepsilon_0c^3}[a^2-|\boldsymbol\beta\times\mathbf a|^2]$;
specialise to circular motion.
7. **Synchrotron spectrum of a power law.** Given $N(\gamma)=K\gamma^{-p}$,
$\gamma_{\min}<\gamma<\gamma_{\max}$, compute $j_\nu$, $\alpha_\nu$ (absorption),
$I_\nu$ in the optically thin and self-absorbed regimes, $\Pi_{\max}$, and the cooling
break; invert an observed $\alpha_s$ to $p$. [Rybicki & Lightman Chs. 6, 8]
8. **Plasma sheet.** Derive $\lambda_D$, $\omega_{pe}$, $\varepsilon(\omega)=1-\omega_{pe}^2/\omega^2$;
state the ideal-MHD validity conditions and derive the Sweet–Parker rate $S^{-1/2}$.
9. **Photon mass / Proca.** Show $\tfrac12m^2A^2$ breaks gauge invariance; derive the
Proca equation, the Lorenz condition as an equation of motion, the Yukawa potential
and $\omega^2=k^2c^2+m^2c^4/\hbar^2$; convert the PDG bound $m_\gamma<10^{-18}$ eV
into a minimum Coulomb range ($\sim$1 AU) and state why the stronger galactic bounds
are not PDG-adopted.
10. **One-loop $\alpha$ running.** Compute (or reproduce the computation of)
$\Pi^{\mu\nu}$ at one loop, enforce $q_\mu\Pi^{\mu\nu}=0$, extract $\hat\Pi(q^2)$,
obtain $\alpha(Q^2)$ and $\beta(\alpha)=2\alpha^2/3\pi$, explain the sign by screening,
and estimate $\alpha^{-1}$ at $Q=10$ GeV for one species vs the full Standard Model value.
[P&S §7.5, Problem 7.2-type]
11. **Ward identity.** Prove $Z_1=Z_2$ from the Ward–Takahashi identity and explain
why charge renormalisation is therefore universal.
12. **Anomaly.** Explain why the triangle diagram cannot satisfy both Ward identities,
write the ABJ equation, and show how it determines $\Gamma(\pi^0\to\gamma\gamma)\propto N_c$.
[P&S Ch. 19]
13. **Conformal vs disformal.** Show 4D Maxwell theory is invariant under
$g\to\Omega^2g$; then for $\tilde g=Ag+B\,d\phi\,d\phi$ compute the photon cone
relative to $g$, for timelike and spacelike $\partial\phi$, and state precisely when
birefringence does and does not occur (§3.5).
14. **Heisenberg–Euler.** From the weak-field Lagrangian of §5.5 derive
$\mathbf D(\mathbf E,\mathbf B)$, $\mathbf H(\mathbf E,\mathbf B)$, the two refractive
indices in a background $\mathbf B$, and the scaling $\sigma_{\gamma\gamma}\propto\omega^6$.

### 6.2 Standard traps in amateur treatments — checklist

| # | Trap | Correct statement |
|---|---|---|
| 1 | Treating $\mathbf D,\mathbf H$ as "the real fields in the medium" | $\mathbf E,\mathbf B$ are the averaged microscopic fields and give the Lorentz force; $\mathbf D,\mathbf H$ are defined combinations absorbing bound sources (§2.1) |
| 2 | Treating the Gordon/optical metric as a gravitational metric | Ray metric only; per-frequency, non-universal, no Einstein equations, no back-reaction (§2.5) |
| 3 | Ignoring dispersion while using $n\ne1$ | Kramers–Kronig: dispersion $\Leftrightarrow$ absorption somewhere; $n(\omega)\to1$ as $\omega\to\infty$; drag and Gordon metric both change (§§2.3, 2.5) |
| 4 | Assuming charge quantisation without a mechanism | Dirac's result is conditional on a monopole; otherwise quantisation needs compact $U(1)$ / unification, or is an input (§§3.2, 5.7) |
| 5 | Conformal coupling claimed to change light propagation | In 4D it cannot: cones, $c$, and Maxwell dynamics are conformally invariant (§3.4) |
| 6 | "Disformal $\Rightarrow$ birefringence" (or $\Rightarrow$ nothing) | Disformal shifts/tilts the single cone; birefringence needs two Fresnel surfaces — identify the mechanism (§3.5) |
| 7 | Using $u=\tfrac12(\mathbf E\!\cdot\!\mathbf D+\mathbf B\!\cdot\!\mathbf H)$ in dispersive media | Use Brillouin's $d(\omega\varepsilon)/d\omega$ form (§2.2) |
| 8 | Group velocity $>c$ claimed as superluminal signalling | Front velocity $\le c$; $v_g$ is not a signal velocity in anomalous dispersion (§2.3) |
| 9 | Dipole approximation / single-$n$ / MHD used outside its scale regime | State $kd$, $ka$, $L/\lambda_D$, $L/d_i$ every time (§§1.4, 2.1, 4.2) |
| 10 | Photon mass inserted while keeping gauge invariance / 2 polarisations | Proca has 3 polarisations, Yukawa law, dispersive $c$; bounds are mechanism-dependent (§5.1) |
| 11 | A regulator / loop result that generates a photon mass or violates $q_\mu\Pi^{\mu\nu}=0$ presented as physics | It is a gauge-violating artefact; fix the regulator (§5.2) |
| 12 | Classical symmetry assumed to survive quantisation | Check anomalies; ABJ is the standing counterexample (§5.6) |
| 13 | Mixing SI and Gaussian formulas (Jackson Chs. 1–10 vs 11–16; LL is Gaussian) | Convert explicitly; check every $4\pi$ and $c$ |
| 14 | Abraham vs Minkowski momentum presented as an experimental contradiction | Both are consistent field/matter splits of one conserved total (§2.1) |
| 15 | Preferred-frame substrate with no Lorentz-violation analysis | Photon-sector Lorentz bounds are extremely tight; they must be confronted, not omitted (§5.7) |

### 6.3 A one-paragraph verdict template for unification claims

A claim that EM (or gravity) emerges from an optical/medium substrate is at master's
standard only if it: writes its substrate as a constitutive tensor
$\chi^{\mu\nu\rho\sigma}$ (or non-linear generalisation) [§2.2]; states whether its
$n$ is dispersive and Kramers–Kronig-consistent [§2.3]; uses the Gordon metric only
for rays, in its domain, and does not source Einstein equations with it [§2.5];
has a non-conformal (or explicitly non-universal) coupling if it claims to change
light cones, and computes the cone and the polarisation structure [§§3.4–3.5];
and reproduces the quantum checklist of §5.7 — in particular $\beta(\alpha)>0$ with
the measured running, $a_e$, light-by-light scattering, and the anomaly coefficient.
Failure on any one is failure of the claim as stated, however suggestive the
classical analogy.

---

## Could not verify / open questions

- Exact section numbering inside LL-ECM for dispersion / moving media varies between
the 1960 and 1984 (Pitaevskii) editions; chapter-level anchors are given instead of
section numbers where editions differ. Verify against the edition in hand before citing
a section number in print.
- Disformal-birefringence bounds are model-dependent (§3.5): no single number exists;
the Brax–Burrage–Davis laboratory bounds and the GW170817 speed bound apply to
different operator structures and were not collapsed into one figure, deliberately.
- ATLAS light-by-light figures ($8.2\sigma$, $78\pm15$ nb) were taken from a secondary
source citing ATLAS 2017/2019 (index search, 2026-12-15); check the primary ATLAS
paper before quoting in a publication.
- The PDG photon-mass listing consulted is the current online listing (Ryutov
$<10^{-18}$ eV adopted); PDG editions are revised biennially.

## Sources

**Textbooks (canon — cite by chapter, editions as noted)**
- J. D. Jackson, *Classical Electrodynamics*, 3rd ed., Wiley (1999). Contents verified:
https://en.wikipedia.org/wiki/Classical_Electrodynamics_(book) and publisher companion
https://bcs.wiley.com/he-bcs/Books?action=contents&itemId=047130932X&bcsId=3728
- L. D. Landau & E. M. Lifshitz, *The Classical Theory of Fields* (Course of Theoretical
Physics Vol. 2); Landau, Lifshitz & Pitaevskii, *Electrodynamics of Continuous Media* (Vol. 8).
- A. Zangwill, *Modern Electrodynamics*, Cambridge (2012) — Ch. 20 radiation, Ch. 22 covariant
ED, Ch. 23 Liénard–Wiechert & §23.5 synchrotron:
https://archive.org/download/zangwill-modern-electrodynamics-andrew-zangwill/%5BZangwill%5D%20Modern%20Electrodynamics%20-%20Andrew%20Zangwill.pdf
- M. A. Heald & J. B. Marion, *Classical Electromagnetic Radiation*, 3rd ed.
- G. B. Rybicki & A. P. Lightman, *Radiative Processes in Astrophysics*, Wiley (1979) — Ch. 6
synchrotron, Ch. 8 power-law ensembles; synchrotron index relations also summarised at
https://beta.fermi.ai/wiki/aq-astro-synchrotron-radiation
- M. E. Peskin & D. V. Schroeder, *An Introduction to Quantum Field Theory*, Westview (1995) —
Ch. 7 renormalisation/running, Ch. 19 anomalies (pp. 667–676 for the chiral anomaly);
running-coupling results cross-checked at https://courseshub.world/qft/part4/radiative-corrections/page2
- M. D. Schwartz, *Quantum Field Theory and the Standard Model*, Cambridge (2014).

**Primary papers and reviews (URLs as returned by search, read 2026-12-15, index)**
- W. Gordon, *Ann. Phys. (Leipzig)* **72**, 421 (1923) — optical metric; formula and
geometric-optics domain as reviewed in https://arxiv.org/pdf/1201.2806 and
https://ar5iv.labs.arxiv.org/html/physics/0001064 (Leonhardt & Piwnicki programme)
- C. Barceló, S. Liberati & M. Visser, analogue gravity reviews — effective metrics mimic
kinematics, not dynamics: https://arxiv.org/pdf/gr-qc/0104001 ; updated Living Reviews version
https://inspirehep.net/files/c3cb374cda3ba25443966da143f0f439
- J. D. Bekenstein, *Phys. Rev. D* **48**, 3641 (1993) — disformal metric; P. Brax, C. Burrage &
A.-C. Davis, disformal photon constraints, https://arxiv.org/pdf/1206.1809 ;
disformal Galileon EM analysis, https://arxiv.org/pdf/2007.16052
- W. Heisenberg & H. Euler, *Z. Phys.* **98**, 714 (1936); G. V. Dunne, review,
https://ar5iv.labs.arxiv.org/html/1202.1557
- S. L. Adler, *Phys. Rev.* **177**, 2426 (1969); J. S. Bell & R. Jackiw, *Nuovo Cimento* **60A**,
47 (1969) — ABJ anomaly and $\pi^0\to\gamma\gamma$: https://en.wikipedia.org/wiki/Chiral_anomaly
- P. A. M. Dirac, *Proc. R. Soc. A* **133**, 60 (1931) — quantisation condition, conditional form
discussed at https://ar5iv.labs.arxiv.org/html/hep-th/0304042
- Particle Data Group, photon mass listing, $m_\gamma<10^{-18}$ eV adopted:
https://pdgprod.lbl.gov/pdgprod/pdgLive/DataBlock.action?node=S000M and
https://pdgweb.lbl.gov/2026/listings/rpp2026-list-photon.pdf ;
mechanism-dependence caveat: Adelberger, Dvali & Gruzinov, https://arxiv.org/pdf/hep-ph/0306245
- LIGO/Virgo et al., GW170817/GRB 170817A speed bound
$-3\times10^{-15}<(c_g-c)/c<7\times10^{-16}$: https://arxiv.org/abs/1710.05834v1
- Bianisotropic constitutive forms, Boys–Post vs Tellegen, Post constraint:
https://arxiv.org/pdf/physics/0307130.pdf
- Kramers–Kronig from causality/analyticity: https://beta.fermi.ai/wiki/aq-sm-kramers-kronig-relations
- Magnetic reconnection scalings (Sweet–Parker $S^{-1/2}$, Petschek, plasmoid $S_c\sim10^4$):
https://en.wikipedia.org/wiki/Magnetic_reconnection and https://hydromag.eu/kb/magnetic-reconnection/
