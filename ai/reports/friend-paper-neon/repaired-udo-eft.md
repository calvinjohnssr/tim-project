# The Repaired UDO-EFT

## A constructive repair of the v21.x framework — every audited failure attacked from the action, the initial hypothesis preserved, and the price of each repair stated in the open

**Documents repaired:** *UDO-EFT v21.3 Master Handbook* and the *v21.9 Mobile Reference Abstract* (the "Neon A.I." paper), Timothy Reynolds.
**Audits worked from:** the v21.3/v21.9 reassessment, the Neon series-context and standalone-v2 checks, the v19.5 report, Model v2, and the project's NASA & CERN benchmark. Project Rules 29 (derivations from the action only), 30 (the Unification Benchmark), and 31 (the unified dark sector examined on its own equations) govern throughout.
**Instruction carried out:** Calvin, Dec 16, 2026 — *"Try and fix/solve it, but resolve the issues without breaking the initial hypothesis."*

---

## 0. The initial hypothesis, and the rules of the repair

The hypothesis being saved, stated once, exactly:

> Unimodular gravity, with the cosmological constant an integration constant rather than a coupling. A disformal **optical metric** $\tilde g_{\mu\nu}$, on which baryons (and photons) propagate. The dark sector as an **invisible relativistic optical medium**: a thawing scalar $\psi$ plus a unit-norm timelike vector condensate $A^\mu$ (Einstein-aether/khronon class). **No particle dark matter.** The Pati–Salam ultraviolet sector at $M_0 = 7.878\times10^{13}$ GeV, the disformal scale $M_{\rm dis} = 1.8226$ TeV from the instanton cascade, and the MOND acceleration $a_0$ anchored to that cascade.

A repair counts only if it is **derived from an action consistent with that hypothesis**. Three outcomes are possible per failure, and all three appear below:

- **REPAIRED** — the fix is derived, and the recomputed numbers work.
- **PARTIALLY REPAIRED** — the fix works at a stated cost: a new dial, an amended slogan, a withdrawn claim, an open deliverable still owed.
- **NOT REPAIRABLE WITHIN THE HYPOTHESIS** — the obstruction is proved or stated precisely. This is a result, not a shrug: it tells the author exactly which load-bearing piece of the framework would have to change.

Two amendments to the framework's *slogans* (not its hypothesis) were unavoidable and are flagged wherever they occur: the "pure optical medium" claim must admit one parity-odd non-metric operator (§2.3), and the static sector requires the general Bekenstein form of the optical metric, conformal factor included (§2.10). Everything else is repaired — or shown unrepairable — inside the structure as published.

All computations are scripted in `repair-computations.py` alongside this document; module-level derivations were cross-checked against the handbook's own constants.

---

## 1. The repaired framework, stated in full

The repaired action is Tim's action with **five amendments**, each marked **[R#]** and each forced by a named failure in §2. Everything not marked is his, unchanged.

$$
S \;=\; S_{\rm uni}[\tilde g] \;+\; S_{\psi}[\psi,\tilde g] \;+\; S_{A}[A,\tilde g] \;+\; S_{\rm SM}[\tilde g, \mathcal A_F, D_F] \;+\; S_{\rm PS} \;+\; \mathbf{[R3]}\;S_{\rm CS} \;+\; \mathbf{[R10]}\;\big(A(\psi)\text{ in } \tilde g\big)
$$

**Gravity.** Unimodular: the field equations are the traceless Einstein equations; $\Lambda$ enters only as an integration constant, set to zero as an initial condition — a *choice*, whose status is stated honestly in §2.5 (it is not a prediction).

**The optical metric [R10 — amended].** Bekenstein's general form, replacing the papers' purely disformal expression:

$$
\tilde g_{\mu\nu}=A(\psi)^2\,g_{\mu\nu}+\frac{1}{M_{\rm dis}^4}\Big(X\,g_{\mu\nu}+2\,\partial_\mu\psi\,\partial_\nu\psi\Big),\qquad A(\psi)=e^{\beta\psi/M_{\rm Pl}},
$$

with $X=-\tfrac12 g^{\mu\nu}\partial_\mu\psi\partial_\nu\psi$, $M_{\rm dis}=1.8226$ TeV, and $\beta$ a new, declared input dial (§2.10). The conformal factor is what gives $\psi$ a genuine linear static source; its cost — the doubly-unimodular determinant identity $\det\tilde g=-1$ no longer holds as an independent $A(\psi)$ — is registered in §2.10 and §4.

**The scalar.** Kinetic-braiding sector as in the papers and Model v2 ($G_2 = X + (\alpha_2/M_{\rm gal}^8)X^3 - V(\psi)$, $G_3=(\alpha_3/M_{\rm gal}^4)X$, $G_4=M_{\rm Pl}^2/2$, $G_5=0$), $V(\psi)=V_0 e^{-\lambda_V\psi/M_{\rm Pl}}$ with $\lambda_V=1.1$. $V_0$ is **shot** to $\Omega_{\rm DE,0}=0.68645$ — declared a fit, per §2.5. Tensor speed $c_T=c$ identically (Model v2, proven).

**The condensate [R6 — coefficients now fixed].** Unit-norm timelike $A^\mu$, $A^\mu A_\mu=-1$, Einstein-aether kinetic terms with coefficients now *stated and fixed*:

$$
c_{13}\equiv c_1+c_3 = 0 \quad(\Rightarrow c_T=c,\ \pi_A=0),\qquad \mathbf{[R6]}\quad c_2 = 0 \quad(\Rightarrow c_{s,A}^2\equiv 0),
$$

with $0<c_{14}\equiv c_1+c_4<2$ for a healthy spin-0 kinetic term. The derived sound speed (§2.6) is

$$
c_{s,A}^2=\frac{c_2\,(2-c_{14})}{c_{14}\,(2+3c_2)}\;\xrightarrow[c_2=0]{}\;0,\qquad \pi_A = 0\ \text{(output of }c_{13}=0\text{)}.
$$

The higher-derivative regulator $\mathcal L_{\rm reg}$ is retained; its printed magnitudes are corrected ($c_{s,A}^2\sim10^{-85}$ at $k=0.2\,h\,{\rm Mpc}^{-1}$, not $\sim10^{-58}$; $k_{J,\rm reg}\sim10^{19}\ {\rm Mpc}^{-1}$, not $\sim10^{29}$). The background density $\omega_{A,\rm stiff}=0.11944$ is **declared an inserted component** (§2.4): the pure aether action does not source an $a^{-3}$ density, and no repair inside the hypothesis changes that.

**Electromagnetism [R3 — one operator added].** Photons on $\tilde g$ as before, plus the unique dimension-4 parity-odd operator, built from fields the framework already has:

$$
\mathbf{[R3]}\qquad S_{\rm CS}=-\frac{g_{\theta\gamma}}{4}\int d^4x\,\sqrt{-\tilde g}\;\psi\,F_{\mu\nu}\tilde F^{\mu\nu},\qquad g_{\theta\gamma}\equiv\frac{\beta_3}{M_{\rm Pl}},\ \ \beta_3=\frac{11}{200},
$$

promoting Tim's listed-but-unused "Chern–Simons coupling" $\beta_3$ to an actual term in the action (§2.3).

**The ultraviolet sector [R1, R2 — two stated rules].** Pati–Salam $SU(4)_C\times SU(2)_L\times SU(2)_R$ at $M_0$, with:

- **[R1]** a selection rule on the heavy scalar sector only: *no scalar at or below $M_0$ carries both a diquark ($qq$) and a quark–lepton ($q\ell$) coupling* — pushing the leading baryon-violating operator to dimension $\ge7$ (§2.1). The Pati–Salam Higgs spectrum and breaking chain that this rule constrains must be published [OPEN].
- **[R2]** leptogenesis restated on a consistent branch (§2.2): either $M_1=M_0$ with an actual, texture-suppressed $\epsilon_{\rm CP}\approx4\times10^{-6}$–$2\times10^{-5}$ and $\kappa\approx3\times10^{-3}$–$2\times10^{-2}$, or a printed right-handed spectrum $M_i=f_iM_0$ with $M_1\approx10^{11}$–$4\times10^{11}$ GeV at near-maximal CP.

**Withdrawn in the repair** (each withdrawal is argued in §2): the $\tanh$ Mach switch and the $V_{\rm cluster}$ profile (§2.8); the SPARC 0.017 dex figure (§2.8); the birefringence "PASS" as printed in v21.9, replaced by the [R3] prediction (§2.3); the resonance's HL-LHC "PASS," replaced by an FCC-hh-era registration (§2.7); the papers' static-sector numbers $K_{\rm eff}=1.00133$ and $|\gamma-1|=1.95\times10^{-16}$, replaced by the screened-branch values (§2.10); the printed $\tau_p>10^{36}$ yr as a derived number, replaced by a conditional statement (§2.1); the label $\epsilon_{\rm CP}^{\max}$ on the number $3.88\times10^{-6}$ (§2.2).

---

## 2. The fix-by-fix ledger

### 2.1 Proton decay — **PARTIALLY REPAIRED** (the symmetry route is proved impossible; the mediator route works)

**The failure, recomputed.** The dimension-6 estimate at his own scale, $\tau_p\sim M_0^4/(\alpha_{\rm PS}^2 m_p^5)$, gives $\tau_p \approx 2.1\times10^{27}$ yr — a factor $1.15\times10^{7}$ (7.06 orders) below Super-Kamiokande's $\tau(p\to e^+\pi^0)>2.4\times10^{34}$ yr, and $4.8\times10^{8}$ below the handbook's printed $\tau_p>10^{36}$ yr. To pass Super-K with an order-1 operator coefficient is impossible; the coefficient would need $|C|<2.9\times10^{-4}$.

**Why no symmetry can do it — a small no-go, proved by charge arithmetic.** The dangerous operator $QQQL$ has $B-L=0$. Sphalerons — which this framework's leptogenesis *requires* to convert $L$ into $B$ — are a $\Delta B=\Delta L=3$, $B-L$-conserving process. Therefore: matter parity $(-1)^{3(B-L)}$ and every $B-L$ remnant leave $QQQL$ invariant; baryon triality $\mathbb Z_3^B$ gives $QQQL$ charge $3\equiv0$ — allowed; and a discrete $\mathbb Z_N^B$ with $N\nmid 3$, or an exact $U(1)_B$, forbids $QQQL$ **and** the $\Delta B=3$ sphaleron together. *For every $N$, a $B$-based symmetry either allows both processes or forbids both.* No selection rule built from $B$, $L$, or $B-L$ separates proton decay from leptogenesis. That route is closed, permanently, for this framework and any other that runs leptogenesis through sphalerons.

**The repair that works — mediator structure [R1].** Sphalerons need only Standard Model fields; proton decay at $M_0$ needs a heavy mediator carrying *both* a $qq$ and a $q\ell$ coupling. Pati–Salam gauge bosons couple quarks to leptons but have **no diquark vertex** (unlike $SU(5)$'s $X$ boson), so gauge exchange conserves $B$ — the audit's $2\times10^{27}$ yr estimate binds only the *scalar* sector. Imposing on the heavy scalars alone the rule *no scalar carries both couplings* pushes the leading $B$-violating operator to dimension $\ge7$, multiplying $\tau_p$ by $\sim(M_0/m_p)^2=7.0\times10^{27}$: $\tau_p\gtrsim10^{50}$ yr, above Super-K and above the printed claim. A second, independent layer exists if a mixed scalar is retained: a Yukawa-proportional amplitude $y_{qq}y_{q\ell}$ is naturally $\ll2.9\times10^{-4}$ for the first generation — but it must be shown from a stated texture, not asserted.

**The alternative is worse, computed.** Moving $M_0$ to satisfy Super-K at order-1 coefficient requires $M_0\ge4.6\times10^{15}$ GeV ($1.17\times10^{16}$ for his printed claim). That shifts $\alpha_i^{-1}(m_Z)$ by $(+2.31,-2.05,-5.17)$ — destroying the one fix v21.3 genuinely applied, the gauge-coupling match — and drives the seesaw Yukawa to $y_\nu=2.75$–$4.39$, at or past perturbativity. (The $M_{\rm dis}$ cascade is $M_0$-independent in his formulas — $S_{\rm inst}$ is a separate input — so the cascade itself survives; Eq. 4's two achievements do not.)

**Cost.** The Pati–Salam Higgs spectrum and breaking chain must be published [OPEN — no version lists one; it is the same missing spectrum behind $b_i^{\rm UV}$ and $\Delta_i^{\rm th}$]; an $SO(10)$ completion is foreclosed; one stated assumption joins the ledger. Until the spectrum is printed, $\tau_p>10^{36}$ yr is a *conditional* claim, and the repaired text says so.

### 2.2 Leptogenesis — **PARTIALLY REPAIRED** (a consistent region exists; the printed derivation does not)

**The failure, recomputed.** The Davidson–Ibarra maximum at his $M_1=M_0$, $m_3=0.05$ eV is $\epsilon_{\rm CP}^{\max}=\frac{3}{16\pi}M_1m_3/v^2=3.88\times10^{-3}$. His printed $3.88\times10^{-6}$ is that maximum evaluated at $7.88\times10^{10}$ GeV, a scale in no version. At $\epsilon^{\max}$, the required washout is $\kappa\approx1.6\times10^{-5}$ (convention $\eta_B\simeq0.01\,\epsilon\kappa$) — unattainable at his $K=\tilde m_1/m_*\approx46$, where Boltzmann solutions give $\kappa\approx3\times10^{-3}$–$2\times10^{-2}$. Worse, and worth stating because neither side had: at $\epsilon^{\max}$ and his own $K$, the framework **overproduces** $\eta_B$ by $\sim190\times$. The consistent region at $M_1=M_0$ needs $\epsilon/\epsilon^{\max}\approx1.6\times10^{-3}$–$1.6\times10^{-2}$ — an ordinary per-mille texture choice, but a choice.

**The repair [R2] — two branches, either sufficient.** **Branch A:** keep $M_1=M_0$; print $\epsilon_{\rm CP}\approx4\times10^{-6}$–$2\times10^{-5}$ as an *actual* asymmetry from a stated Casas–Ibarra texture, with $\kappa\approx3\times10^{-3}$–$2\times10^{-2}$ computed at $K\approx46$. (His printed $3.88\times10^{-6}$ sits inside this branch's $\epsilon$ range with $\kappa\approx0.016$ — the number can survive; its derivation and its "max" label cannot.) **Branch B:** $M_1\approx10^{11}$–$4\times10^{11}$ GeV with $\epsilon\approx\epsilon^{\max}(M_1)$ and the same $\kappa$ range. Mechanically allowed — right-handed neutrinos are gauge singlets, $M_1$ never enters the RGE, and $M_i=f_iM_0$ with $f_1\sim5\times10^{-3}$ is a mild hierarchy — at the cost of printing the full spectrum and retiring the single-scale seesaw headline. Resonant enhancement would need $\Delta M/M_1\lesssim\Gamma_N/M_1=y_\nu^2/8\pi\approx5\times10^{-3}$ degeneracy in a mass matrix the papers do not contain; available in principle, unnecessary on either branch, not used.

**Cost.** A stated texture (A) or spectrum (B), and a computed $\kappa$ — the actual deliverables owed. $\eta_B$ remains a *fit-family* quantity, not a prediction.

### 2.3 Birefringence — **PARTIALLY REPAIRED** (a real mechanism, with a near-prediction — at the price of the "pure optical" slogan)

**The failure is a theorem.** With photons on a single metric $\tilde g$, the eikonal equation $\tilde g^{\mu\nu}k_\mu k_\nu=0$ is identical for both polarizations: one light cone, $\beta\equiv0$, exactly. The scalar $n_{\rm dis}$ is polarization-blind; the printed $(AF)(AF)$ operator is parity-even. No repair exists *inside* the metric sector.

**The repair [R3].** Add to the action the Chern–Simons-type term of §1, $\theta\equiv\psi$. Varying the photon field gives $\tilde\nabla_\mu F^{\mu\nu}=-g_{\theta\gamma}(\partial_\mu\psi)\tilde F^{\mu\nu}$, the circular polarizations split as $\omega_\pm\simeq k\mp\frac{g_{\theta\gamma}}2(\dot\psi-\hat n\cdot\nabla\psi)$, and a linear polarization rotates by the endpoint formula $\beta=\frac{g_{\theta\gamma}}2\Delta\psi_{\rm LOS}$. Three properties make this the right operator: it is **achromatic** (the data's discriminant against Faraday rotation, excluded at $>5\sigma$ as the cause); it is **isotropic** in the timelike realization — on FLRW $\partial_\mu\psi=(\dot\psi,\mathbf 0)$, parallel to $A^\mu$ itself, so no direction is picked out (a *spacelike* coefficient would give a dipole rotation and is excluded — the repair survives only in the timelike form, which is the form the hypothesis supplies); and its anisotropic part, $\delta\beta\sim\frac{g_{\theta\gamma}M_{\rm Pl}}2\times10^{-5}\lesssim10^{-4\,\circ}$, passes the Planck anisotropic bound trivially.

**The numbers.** The hint band requires $g_{\theta\gamma}\Delta\psi=2\beta=7.5\times10^{-3}$–$1.19\times10^{-2}$. With Tim's own excursion ($\Delta\phi=0.1338\,M_{\rm Pl}$ canonical; $\psi$ is frozen at recombination, so the full excursion accumulates), $\beta=0.30^\circ$ needs $g_{\theta\gamma}=3.2\times10^{-20}\ {\rm GeV}^{-1}$ — ten orders of magnitude below every laboratory bound (CAST: $g_{a\gamma}<6.6\times10^{-11}\ {\rm GeV}^{-1}$), hence safe and lab-untestable. The constructive point: identifying $g_{\theta\gamma}\equiv\beta_3/M_{\rm Pl}$ with his own printed-but-unused $\beta_3=11/200$ gives, **with no new free number**,

$$
\beta = \frac{\beta_3\,\Delta\phi}{2M_{\rm Pl}} = 0.211^\circ\ \text{(canonical excursion)},\qquad 0.265^\circ\ \text{(Jordan excursion)},
$$

inside the observed hint band (ACT DR6 $0.215^\circ\pm0.074^\circ$; joint Planck+ACT $0.277^\circ\pm0.057^\circ$; PR4 $0.342^\circ$). This is a near-prediction *of the repaired model* — convention-sensitive (an anomaly-style $\alpha_{\rm em}/2\pi$ in the operator's normalization would shrink it by $\sim10^{-3}$), so the repaired text fixes the normalization in print and stakes the claim on it. A registered discriminator comes free: because $\psi$ thaws only at $z\lesssim1$, the repaired model predicts $\beta(z\sim0.5)$ is a substantial fraction of, but less than, $\beta_{\rm CMB}$ — where a pre-recombination origin predicts $\approx0$ at $z\sim0.5$. POSSUM's current $0.48^\circ\pm0.35^\circ$ admits both; the completed survey decides.

**Cost.** The operator is not an optical-medium effect and cannot be absorbed into $\tilde g$, $\varepsilon$, or $\mu$. The hypothesis is amended, honestly: *baryons and photons propagate on the optical metric, plus one parity-odd non-metric operator in the action.* The empirical target also remains a $2.9$–$3.6\sigma$ hint degenerate with polarization-angle miscalibration — the repaired model predicts the hint is real, and can be wrong.

### 2.4 The dark-matter elimination — **PARTIALLY REPAIRED** (a consistent CDM replacement; the "elimination" is not repairable)

**Two distinct problems, often conflated.** (i) *Perturbations:* his CLASS patch imposed $c_{s,A}^2$ by a hand-inserted ratio and $\pi_A=0$ by omission. That part is repaired in §2.6: with $c_{13}=0$ and $c_2=0$, both are **outputs** of the aether action. (ii) *Background:* pure Einstein-aether/khronon on FLRW has $\nabla_\mu A^\mu=3H$ as its only background invariant, so its background stress is $\propto c_{123}H^2$ — a renormalization of $G_{\rm cosmo}$, **not** an $a^{-3}$ density. (Indeed the $c_2=0$ choice that fixes the perturbations makes $c_{123}=0$ and removes even that.) No term in the stated action sources $\omega_{A,\rm stiff}=0.11944$. The $a^{-3}$ component in the patch is inserted, and the repair declares it inserted.

**Is CDM-equivalence forced? Yes — at linear order, as a theorem of the repaired corner.** If $w_A=0$, $c_{s,A}^2=0$, $\pi_A=0$, $\rho_A\propto a^{-3}$ exactly, the sector's linear equations are *identical* to CDM's; no CMB, $P(k)$, lensing, or ISW observable at linear order can distinguish them, by construction. Every surviving difference is a departure from that corner, and the repair inventories them honestly: a finite $c_{s,A}^2=\epsilon$ gives a Jeans cutoff ($k_J(0)\approx0.28\ {\rm Mpc}^{-1}$ at $\epsilon=10^{-6}$; $\epsilon=10^{-4}$ is excluded by large-scale structure); the regulator alone suppresses only above $k\sim10^{19}\ {\rm Mpc}^{-1}$ — unobservable; and the abstract's $Q(a)$ exchange — $\rho_A$ deviating from $a^{-3}$ by $\approx5\%$ at $z=0.48$ and $\approx7.7\%$ today, $w_A(a)\in[0,0.029]$ — is **the one real discriminator on the table**: a few-percent shift in late-time growth and distance–growth consistency at $z\sim0.5$, inside current errors, decidable by DESI/Euclid growth. It is in neither the handbook's action nor its code. The repaired framework's instruction to itself is blunt: implement $Q(a)$ in CLASS and score it, or delete it from the abstract.

**Classification.** The condensate is now a *consistent* replacement for CDM at perturbation level. The elimination claim is **not repairable as stated**: in the only parameter region that survives the data, the component is observationally identical to cold dark matter at linear order, and its density is an input. "No particle dark matter" survives as a statement about what the component *is made of* (a vector condensate, not a particle) — it does not survive as a statement about what the component *does*.

### 2.5 $\Lambda=0$ and dark-energy predictivity — **NOT REPAIRABLE** as a prediction (the $w(z)$ shape survives as a conditional, falsifiable output)

**Weinberg's no-go, applied precisely.** Of its four hypotheses — (i) Poincaré-invariant vacuum, (ii) finite vacuum field values, (iii) the full Einstein equations, (iv) no fine-tuning — unimodular gravity formally evades (iii) (traceless equations; $\rho_{\rm vac}$ never enters) and satisfies (i)–(ii). It fails **(iv) in substance, twice**. Setting the integration constant to zero is a choice of initial data: the smallness is relocated, not explained. And the observed acceleration is not carried by that constant at all — it is carried by $\psi$, whose $V_0$ the code shoots to the target density. One fitted number in, one measured number out.

**A quantitative aggravation the audits surfaced.** The claimed radiative protection of $V(\psi)$ covers only the pure volume term. The framework's own Higgs portal, $\lambda_{H\sigma}=0.67951$, transmits loop corrections of order $\delta V\sim\frac{\lambda_{H\sigma}}{16\pi^2}m_H^4\approx1.1\times10^{6}\ {\rm GeV}^4\approx4\times10^{52}\,\rho_{\rm DE}$. The decoupling claim does not survive the framework's own coupling list.

**What can honestly be claimed.** The closed form $(4\pi/\sqrt3)M_{\rm dis}^8/M_{\rm Pl}^4=2.513\times10^{-47}\ {\rm GeV}^4$ at $C_{\rm 1loop}=1$ sits $0.06\%$ from Planck's $\rho_{\rm DE}$ — a real numerical coincidence, conditional on $M_{\rm dis}$, which is conditional on the input $S_{\rm inst}/2$; the printed value needs the uncomputed $C_{\rm 1loop}=1.00438$; and the running code ignores the formula and shoots $V_0$ regardless. Status: fit-anchored coincidence, not a computation. The $w(z)$ *shape* is better: for the exponential potential the thawing trajectory ($w=-0.848,-0.917,-0.954,-0.981$ at $z=0,0.5,1,2$ on the Model v2 trajectory; the handbook's own ODE prints $w_0=-0.9083$, $w_a=-0.1553$ — one trajectory must be chosen and the other withdrawn) is a definite output *conditional on* $(\lambda_V,\psi_i,\dot\psi_i)$. Current data cannot separate it from $\Lambda$CDM ($<1\sigma$), and it cannot claim the DESI dynamical-dark-energy preference as support — its $w_a\approx-0.2$ has the wrong magnitude and a canonical scalar never crosses $w=-1$, while the CPL preference is precisely for a crossing (and is itself supernova-sample-dependent, disputed). Forecast Euclid/DESI-full errors would separate $w_0=-0.85$ from $-1$ at $\sim2$–$3\sigma$. That is the honest status: a registered future test, not a present triumph.

### 2.6 The sound-speed closure — **PARTIALLY REPAIRED** (derived at last; exact zero costs one unprotected coefficient choice)

**Derivation.** For Tim's stated aether Lagrangian with coefficients $c_1,\dots,c_4$, the flat-space mode speeds (Jacobson) are $c_T^2=1/(1-c_{13})$ and $c_{s,0}^2=\dfrac{c_{123}(2-c_{14})}{c_{14}(1-c_{13})(2+c_{13}+3c_2)}$. His own condition $c_{13}=0$ (also the GW170817 requirement, $|c_{13}|\lesssim10^{-15}$) collapses this to

$$
c_{s,A}^2=\frac{c_2\,(2-c_{14})}{c_{14}\,(2+3c_2)},\qquad \pi_A\propto c_{13}=0\ \Rightarrow\ \pi_A=0\ \text{as an output}.
$$

So: $\pi_A=0$ was right in his patch for a reason he never stated, and the repaired text states it. And $c_{s,A}^2\equiv0$ at all $k$ and all times follows from the single discrete choice $c_2=0$, with the spin-0 kinetic coefficient $\propto c_{14}(2-c_{14})$ finite and positive — $c_{123}=0$ kills the mode's *speed*, not the mode. Any nonzero $c_2$ is a tuning: CMB/Ly$\alpha$ safety needs $c_{s,A}^2\lesssim10^{-6}$–$10^{-9}$, i.e. $c_2\lesssim5\times10^{-7}$–$2\times10^{-6}$ — a $\sim10^{-6}$ measure on an order-1 coefficient, with no symmetry in the framework protecting $c_2=0$. That absence is printed, not hidden.

**Two corrections to the handbook, verified by recomputation.** Its formula $c_{s,A}^2=\frac{c_1+c_2+c_3}{c_1+c_4}(k/aM_{\rm dis})^2$ is not the aether spin-0 speed — it is the quartic dispersion of the regulator $\mathcal L_{\rm reg}$ — and its printed magnitudes are wrong: with $c_{\rm ratio}=0.25$ (itself hand-inserted in the patch) and $M_{\rm dis}=2.85\times10^{41}\ {\rm Mpc}^{-1}$, $c_{s,A}^2(k=0.2\,h\,{\rm Mpc}^{-1})=1.2\times10^{-85}$, not $\sim10^{-58}$; $k_{J,\rm reg}\sim10^{19}\ {\rm Mpc}^{-1}$, not $\sim10^{29}$. The direction is harmless; the numbers must be corrected. (The named $K(Y)=-Y+Y^2/M_{\rm dis}^4$ alternative provably has no cold-dust point: $c_s^2=(-1+2y)/(-1+6y)$ vanishes only at $y=\tfrac12$, where $w=-1$; $w=0$ only at $y=1$, where $c_s^2=\tfrac15$.)

### 2.7 Resonance testability — **NOT REPAIRABLE** within the framework (repaired by honest relabelling)

**The gap.** $\sigma_{\rm VBF}=0.041$ fb; the searchable channel gives $\sigma\times{\rm BR}(WW)=0.0205$ fb against an HL-LHC reach of $\sim0.2$–$0.9$ fb at 1.8226 TeV — a factor 10–44 short, needing a $3.1$–$6.6\times$ coupling increase at $\sigma\propto g^2$.

**The framework's own ceiling is decisive.** His unitarity sum rule, $a_\sigma^2+g_\rho^2(v_{\rm dis}/M_{\rm dis})^2=1$ with $v_{\rm dis}/M_{\rm dis}=2$, caps every production coupling. Saturating both legitimate maxima at once — $a_\sigma^2\to1$ (factor 2 over the published 0.5) *and* ${\rm BR}(WW)\to1$ (factor 2, deleting the 2:1:1 pattern that is itself a registered prediction) — gives $\sigma\times{\rm BR}(WW)\le0.082$ fb: still $2.4\times$ below the *low* end of HL-LHC reach. Every exit costs a load-bearing piece: exceeding the sum rule restores the $O(s)$ scattering growth Eq. 3 exists to cancel; Higgs mixing contradicts his printed $\mu_H=0.999997$ and is bounded by $\kappa_V$ data; lowering $v_{\rm dis}$ breaks the cascade identity $v_{\rm dis}=2M_{\rm dis}$ and inflates $\Gamma_{\rm dis}$ by 10–44×; switching on gluon fusion deletes his own $c_{gg\sigma}=0$ prediction. (Mono-X neither excludes the current point — his $g_{\rm dis}=\tfrac12$ sits in the insensitive region — nor offers a discovery route.)

**The repair is presentational, and genuine.** Relabel the resonance an **FCC-hh-era prediction**: at 20–30 ab$^{-1}$, luminosity alone yields 820–1,230 produced events at the published cross-section, before the (still uncomputed) 14→100 TeV parton-luminosity growth. Status line, replacing all previous versions: *"not excluded; below LHC reach; testable at FCC-hh."* The mass, width, hadrophobic production, and 2:1:1 pattern remain registered, falsifiable predictions — at a machine that does not yet exist.

### 2.8 SPARC and clusters — the shutoff is **NOT REPAIRABLE**; the Bullet offset is **PARTIALLY REPAIRED** by deleting the mechanism; the SPARC figure is **NOT REPAIRABLE** and is replaced by a derived prediction

**The shutoff cannot be derived — three independent obstructions.** (a) *No gas velocity exists in the $A^\mu$ equation.* Varying his action gives an equation built from $\nabla_\mu(c_i\nabla A)$, the multiplier, and $\mathcal L_{\rm int}$ derivatives; the gas four-velocity $u^\mu_{\rm gas}$ — hence any Mach number — appears nowhere. A function of $\mathcal M_{\rm ms}$ cannot emerge from equations that do not contain it. (b) *The one printed vorticity coupling is $10^{-60}$ too small:* the term $\propto\omega_{\mu\nu}\omega^{\mu\nu}$ carries the prefactor $(A\cdot\partial\psi)^2/2M_{\rm dis}^4\sim\rho_{\rm DE}/M_{\rm dis}^4\approx2.3\times10^{-60}$. (c) *The unit-norm constraint forbids a coherent fraction:* a condensate that can be destroyed needs a free amplitude; $A^\mu A_\mu=-1$ fixes it to 1 everywhere, in every flow state, and aether vorticity is not quantized — the entire superfluid vocabulary has no referent in his variables.

**The superfluid graft, worked quantitatively, fails worse.** Fed Tim's own $c_{s,A}$, the Landau critical velocity at cluster scale is $v_c\approx3.5\times10^{-33}$ m/s — every astrophysical flow, including the SPARC disks where he needs the full boost, exceeds it by 35 orders of magnitude: the switch would turn the condensate off *everywhere*. Fed Berezhiani–Khoury parameters instead, the coherence length is millimetric against kpc-wide shocks (the shock is adiabatic on the coherence scale by $\sim10^{22}$), the equilibrium superfluid fraction at cluster densities is $\approx0.997$ shocked or not — the Bullet's shock heats the *gas* to $10^8$ K and does not heat the condensate at all — and BK's actual cluster behaviour is a *normal, particle-like* phase that still gravitates. The only discriminating variable, $v_{\rm rel}$, is $\sim1000$ km/s for *all* cluster gas, shocked or relaxed — so the graft kills Coma (where he claims his largest boost) along with the Bullet. Selectivity for the shocked gas peak specifically is not obtainable from any local function of the flow.

**The repair that works — and its price.** His own CLASS patch already evolves the $A$-component as collisionless pressureless dust. Collisionless dust in a merger does exactly what the Bullet shows: it passes through with the galaxies while the gas shocks and lags. If lensing is sourced by $\rho_A$ through the Einstein equations — which the patch already implements — the 150–250 kpc offset follows with **no switch at all**, its magnitude set by the gas dynamics. The $\tanh$ switch is not merely underived; it is unnecessary, and it exists only because Eq. 1 is a baryon-tied force law that peaks where the gas is. **Delete $V_{\rm cluster}$ and its switch.** The price: the offset is then explained by the component behaving exactly as CDM behaves (§2.4), and the 5.60–5.68× core-boost figures and the "shock anti-lensing dip" prediction are withdrawn.

**Coma is not repairable in any version.** The claimed 11.07× at 1.5 Mpc depends on the Gaussian $e^{-(r/r_{\rm core})^2}=0.0223$ taming an $(r/15\,{\rm kpc})^{0.86}$ prefactor: with a generous $M_{\rm bary}(<1.5\,{\rm Mpc})=1.5\times10^{14}M_\odot$ the formula gives $\approx7.3\times$, violently sensitive to the never-published $M_{\rm bary}(r)$; *remove* the Gaussian — as any derived mechanism would, relaxed Coma having $\mathcal M\sim0$ — and the boost overshoots to $\sim40\times$. The Gaussian is the ansatz, load-bearing. Withdrawn with $V_{\rm cluster}$; Coma's lensing is then the $\rho_A$ halo's, as in §2.4.

**SPARC: the honest number, derived.** Total scatter obeys $\sigma_{\rm tot}^2=\sigma_{\rm int}^2+\sigma_{\rm err}^2$, and the error floor is not optional: velocity errors alone (5%) contribute 0.042 dex; the Li et al. (2018) / Desmond (2023) decomposition implies an irreducible $\sigma_{\rm err}\approx0.046$ dex. A claimed *total* of 0.017 dex sits below the error floor alone — for **any** MOND-class theory, not just his; it could only be produced by fitting the errors away, contradicting the "zero free parameters" framing of the same claim. His framework's own MHD term makes its prediction *larger* than pure MOND's, quantifiably: $B$-field diversity adds $\sigma_B\approx0.02$–$0.04$ dex, giving the repaired prediction

$$
\sigma_{\rm int}\approx0.045\pm0.008\ {\rm dex},\qquad \boxed{\sigma_{\rm tot}\approx0.065\pm0.006\ {\rm dex}}\quad(\text{raw RMS }\approx0.13\ {\rm dex, as observed}).
$$

Fully consistent with SPARC — and $\sim4\times$ the claimed figure. The framework cannot simultaneously claim the MHD dwarf shift as a feature and a scatter below the no-MHD floor. The MHD claims themselves: cluster "shock braking" is **not repairable** ($p_B/p_{\rm ram}\approx10^{-4}$; $\mathcal M_{\rm ms}$ differs from $\mathcal M$ by 0.1%; the force acts on the gas, the lagging component, and cannot move a lensing peak); the dwarf shift is **partially repaired** by demotion to a standard magnetic-support correction — typically −1% to −12% in velocity at fiducial parameters, honest range −0.5% to −25%, sign geometry-dependent, per-galaxy $B(r)$ and $\rho_{\rm gas}(r)$ required — i.e. not a framework prediction, and booked as scatter in every future fit.

### 2.9 Generations and masses — **NOT REPAIRABLE** (the one writable coupling must be tuned invisible; the Higgs mass remains an input)

**What can be adjoined.** The minimal honest construction is a Connes-type product triple, $D_{\rm tot}=D_M(\tilde g)\otimes1+\gamma_5\otimes D_F(\psi)$, with $\mathcal A_F=\mathbb C\oplus\mathbb H\oplus M_3(\mathbb C)$ and the finite Dirac operator made $\psi$-dependent through its Majorana block, $M_R(\psi)=M_0+y_\psi\psi$. This is well-defined as a definition, and $\psi$ then genuinely enters the bosonic action through the heat-kernel traces ${\rm Tr}\,D_F^2(\psi)$, ${\rm Tr}\,D_F^4(\psi)$ — the only coupling channel available, since the index-theoretic and division-algebra structures are metric-independent (Model v2: the substrate contributes zero there, by theorem). But two limits are exact. A continuous scalar can modulate the *entries* of $D_F$; it cannot modulate triality itself, a discrete algebraic datum — $N_{\rm gen}$ remains the multiplicity of $\mathcal H_F$, chosen when the triple is written down. And Furey–Hughes (2025) — which does construct three generations at representation level via triality triples — has **no Lagrangian**, so there is presently nothing on that side to couple $\psi$ *to*. "Furey–Hughes $+\ \psi$" is two constructions juxtaposed, not one theory. ($A^\mu$ does no work here at all: a frame-selecting vector has no covariant coupling to pointwise internal algebra data.)

**The one computable consequence is a dilemma, derived.** $M_R(\psi)$ makes the seesaw mass $\psi$-dependent: $m_\nu(\psi)=m_D^2/(M_0+y_\psi\psi)$ — a MaVaN coupling with $\beta_\nu\equiv M_{\rm Pl}\,d\ln m_\nu/d\psi=-M_{\rm Pl}y_\psi/(M_0+y_\psi\psi)$. On this model's trajectory ($\psi_0\approx0.05\,M_{\rm Pl}$, thawing range $\Delta\psi\sim0.05$–$1\,M_{\rm Pl}$) there are two regimes and no third. *Small coupling:* perturbativity needs $y_\psi\ll M_0/\psi_0\approx6.5\times10^{-4}$; the cosmologically safe MaVaN regime $|\beta_\nu|\lesssim0.1$ needs $y_\psi\lesssim3\times10^{-6}$ — and then the total late-time variation is $\delta m_\nu/m_\nu\lesssim1\%$: unobservable, explaining nothing. *Natural coupling:* $y_\psi\sim\mathcal O(1)$ gives $|\beta_\nu|\approx M_{\rm Pl}/\psi_0\approx20$ — deep inside the MaVaN instability (the coupled neutrino–scalar fluid's sound speed is driven negative, perturbations collapse into nuggets, the acceleration switches off), with a neutrino-only fifth force $\sim2\beta_\nu^2\sim800\times$ gravity, and an $\mathcal O(1)$ mass history that must thread the $\sum m_\nu$ bounds ($<0.0642$ eV $\Lambda$CDM / $<0.163$ eV $w_0w_a$CDM) and the $z=0$ oscillation value simultaneously — a coincidence condition, i.e. a fit. **The E2 route is not refuted as mathematics; it is refuted as an explanation.** It may be carried only with $y_\psi$ declared an assumed dial and $\beta_\nu$ printed wherever $m_3$ is printed.

**The Higgs mass.** The spectral action's $a_4$ coefficient fixes $\lambda(\Lambda)$ in terms of Yukawa traces, $\mathfrak b\propto{\rm Tr}[(Y^\dagger Y)^2]/[{\rm Tr}(Y^\dagger Y)]^2$ — one equation relating $m_H$ to a trace ratio built from $\gtrsim13$ free Yukawa parameters plus cutoff and $\sigma$-sector data. For *any* target $m_H$ there is a large manifold of assignments hitting it; choosing the traces to land on 125.20 GeV **is** inserting the answer in different variables (this is the same history as NCG's own $170\to125$ GeV $\sigma$-field repair). For $m_H$ to be an output, $D_F$ itself — and $v=246$ GeV, and the threshold spectrum including the 1.8226 TeV sector — would have to be computed from a principle. None exists in the hypothesis. $m_H$ remains **INPUT**, and $M_R(\psi)$ makes the count strictly worse by one dial.

### 2.10 The static source — **PARTIALLY REPAIRED** (the only mechanism in this ledger repaired in full; the framework pays for it elsewhere)

**The failure (Model v2, derived).** With matter coupled only through the purely disformal $\tilde g$, every term of $\delta S_{\rm SM}/\delta\psi$ carries a power of $\partial\psi$ or $X$: there is **no linear static source**, and the papers' $J_{\rm src}\propto\Phi_N\,M/(4\pi M_{\rm Pl}r^2)$ is the source of a conformally coupled scalar the model does not contain — its $\Phi_N$ factor derived in no version, and doing real numerical work (it is what kept the papers' solution on the linear branch).

**The repair [R10].** The conformal factor of §1, $\tilde g=A(\psi)^2g+\cdots$, gives $\delta S_{\rm SM}/\delta\psi\supset-(d\ln A/d\psi)\,T$, and the static equation integrates to $u\,G_{2,X}=J_{\rm src}(r)$ with the genuine, bare source $J_{\rm src}=\beta M/(4\pi M_{\rm Pl}r^2)$ — **no $\Phi_N$ factor**, because none exists in this class of coupling. (The alternative named in earlier rounds — $\psi$-dependent mass terms — is the same repair if universal, equivalence-principle-excluded if not, and sources nothing from the Sun if restricted to the neutrino block, whose mass is not where the Sun's mass is.) The bare source at Earth, $J\approx6.3\times10^{-17}$ GeV$^2$ at $\beta=1$, exceeds the nonlinear crossover $u_c\approx3.3\times10^{-24}$ GeV$^2$ by seven orders, so the repaired solution lives on the **screened branch**: $u(1\,{\rm AU})=9.379\times10^{-23}$ GeV$^2$, $K_{\rm eff}=6.76\times10^{5}$, strengthening inward ($K_{\rm eff}\approx3.1\times10^{6}$ at Mercury).

**Cassini, honestly.** Two estimators now exist and the repair prints both. The papers' estimator, $|\gamma-1|=2\Phi_N^2/K_{\rm eff}$, gives $\sim10^{-22}$ — but it was built for the disformal channel and is not a derivation for an orbiting source. The conformal-channel estimate, $|\gamma-1|\sim2\beta^2/K_{\rm eff}\approx3\times10^{-6}$ at $\beta=1$, is **under the Cassini bound $2.3\times10^{-5}$ by a factor of ~8, not by eleven orders of magnitude**. Which is right is decidable only by the PPN computation from the repaired action, which is now the static sector's first owed deliverable [OPEN]. New exposures come with the repair: a universal $A(\psi)$ drifts all masses with the cosmological $\psi(t)$, so clock, Oklo, quasar, lunar-laser-ranging, and BBN bounds on mass ratios become the binding constraints — Cassini no longer is.

**Cost.** One new dial ($\beta$); the doubly-unimodular determinant identity is broken by the independent $A(\psi)$; and the papers' audited numbers $K_{\rm eff}=1.00133$, $|\gamma-1|=1.95\times10^{-16}$ are **withdrawn** — they belonged to the underived source. The mechanism is repaired; $\beta_{\rm eff}$ remains an estimate until the PPN derivation exists.

### 2.11 Documentary coherence — **REPAIRED** by construction, and it was load-bearing

The handbook and its own abstract print different $n_{\rm dis}(1090)$ (1.006130 vs 1.004623), different wide-binary boosts (+6.18% vs +0.06%), and different texts of Eq. 1 and Eq. 3; the abstract's $Q(a)$ exchange exists in neither the handbook's action nor its code, whose $a^{-3}$ evolution contradicts it by up to 7.7% today. A framework cannot be repaired — or falsified — until it is one document. This repair is that document: one action (§1), one trajectory (the Model v2 $w(z)$, with the handbook ODE's differing $w_0,w_a$ flagged for withdrawal in §2.5), one set of numbers. Every future version should be a diff against §1.

### Ledger summary

| # | Failure | Classification | The cost, in one line |
|---|---|---|---|
| 1 | Proton decay at $M_0$ | **PARTIALLY REPAIRED** | Scalar-sector selection rule [R1]; spectrum must be published; $SO(10)$ foreclosed; claim conditional until then |
| 2 | Leptogenesis | **PARTIALLY REPAIRED** | A stated texture or spectrum, and a computed $\kappa$; $\eta_B$ stays fit-family |
| 3 | Birefringence | **PARTIALLY REPAIRED** | One non-metric operator [R3]; "pure optical medium" slogan amended; normalization staked in print |
| 4 | DM elimination | **PARTIALLY REPAIRED** | Closure derived (§2.6), but the density is an input and CDM-equivalence is forced at linear order |
| 5 | $\Lambda=0$ / $\rho_{\rm DE}$ | **NOT REPAIRABLE** (as prediction) | Weinberg (iv) failed twice; $V_0$ is shot; only the $w(z)$ shape survives, as a conditional future test |
| 6 | Sound-speed closure | **PARTIALLY REPAIRED** | Exact zero needs the unprotected choice $c_2=0$; otherwise a $\sim10^{-6}$ tuning |
| 7 | Resonance testability | **NOT REPAIRABLE** (within framework) | Framework ceiling 0.082 fb vs 0.2–0.9 fb reach; repaired only by relabelling: FCC-hh era |
| 8 | Cluster shutoff / SPARC | **NOT REPAIRABLE** (shutoff, Coma, 0.017 dex) / **PARTIALLY** (Bullet, scatter) | $V_{\rm cluster}$ deleted; Bullet explained by CDM-like lensing; scatter restated as $0.065\pm0.006$ dex |
| 9 | Generations / masses | **NOT REPAIRABLE** | $M_R(\psi)$ is a MaVaN dial that must be tuned invisible; $m_H$ an input in trace form; no selection principle exists |
| 10 | Static source | **PARTIALLY REPAIRED** | Conformal factor [R10]: new dial $\beta$, determinant identity broken, papers' $K_{\rm eff}$ numbers withdrawn |
| 11 | Documentary coherence | **REPAIRED** | This document is the single statement of the framework |

---

## 3. The recomputed benchmark scorecard — the repaired framework, tags re-earned

Same 24 rows, same standard as the NASA & CERN benchmark (§5 there): **PREDICTION** = computed from the framework's equations without using the datum; **FIT** = a parameter adjusted to the datum; **INPUT** = the datum (or its floor/central value) inserted; **NO STATEMENT** = not addressed. The middle column is the benchmark's verdict on v21.x as published; the right column is what the *repaired* framework of §1 earns. Repairs move a row only where §2 derived the movement.

| # | Quantity (measured) | Tim v21.x (benchmark) | Repaired framework (§1) |
|---|---|---|---|
| 1 | $100\theta^* = 1.0411 \pm 0.0003$ (Planck) | **FIT** — $n_{\rm dis}$ tuned to the central value; two documents, two coefficients | **FIT** — unchanged; one coefficient now fixed by §2.11, still tuned |
| 2 | $\Omega_m$: $0.3153 \pm 0.0073$ (Planck) | **INPUT-built** — exact sum of inserted components | **INPUT** — declared as such (§2.4); the closure is now derived, the density is still inserted |
| 3 | $H_0$ (early): $67.36 \pm 0.54$ | **INPUT** — 67.40 used as the boost base | **INPUT** — unchanged, declared |
| 4 | $H_0$ (local): $73.04 \pm 1.04$ (SH0ES) | **FIT** — $\gamma_{\rm dis}$ reverse-engineered | **FIT** — unchanged; no repair in this ledger touches it, and none is claimed |
| 5 | $S_8$: $0.832 \pm 0.013$; $0.789 \pm 0.012$ (DES Y6) | **NO STATEMENT** in effect — a range, no growth output | **NO STATEMENT** — still owed: the growth run with the derived closure (§2.6) and $Q(a)$ (§2.4) implemented. Named as the repaired framework's first computation |
| 6 | $(w_0,w_a)$: $(-0.42\pm0.21,\,-1.75\pm0.58)$ DESI+CMB | **PREDICTION** — trajectory, 2.3σ/2.8σ from centrals | **PREDICTION (conditional)** — one trajectory adopted (§2.5/§2.11); $<1\sigma$ from $\Lambda$CDM; a registered future test, not present support |
| 7 | Expansion joint score (28 pts) | v11.6 trajectory $\chi^2=35.3$; his quoted 11.76 unscored as published | **Unchanged score, honestly labelled** — the repaired trajectory is the same trajectory; DESI-CPL 29.8 still leads, project model 34.7, $\Lambda$CDM 57.0 |
| 8 | $\Sigma m_\nu$: $<0.0642$ eV ($\Lambda$CDM) / $<0.163$ ($w_0w_a$) | **FIT/INPUT** — $y_\nu=0.360$ fitted; floor inserted; wrong model's bound quoted | **FIT** — $y_\nu$ declared; the correct (dynamical-DE) bound now quoted; $M_R(\psi)$'s $y_\psi$ declared and bounded to invisibility (§2.9) |
| 9 | $\eta_B = 6.12\times10^{-10}$ | **Doesn't hold as a derivation** — $\epsilon$ 1,000× mislabelled; $\kappa$ never computed | **FIT (consistent region derived)** — Branch A/B of §2.2 with $\kappa$ ranges computed; texture/spectrum still [OPEN] |
| 10 | $\tau_p$: $>2.4\times10^{34}$ yr (Super-K) | **Contradicted by his own scale** — $\sim2\times10^{27}$ yr, no symmetry named | **CONSISTENT, conditional** — [R1] pushes the operator to dim $\ge7$, $\tau_p\gtrsim10^{50}$ yr; conditional on the unpublished scalar spectrum (§2.1) |
| 11 | $m_H = 125.20 \pm 0.11$ GeV (PDG) | **INPUT** — stated, never computed | **INPUT** — proved unrepairable as an output within the hypothesis (§2.9) |
| 12 | $\mu_H$: $1.05 \pm 0.06$ (ATLAS) | **Partly** — ratio identity; no coupling fit | **Partly** — unchanged |
| 13 | $\kappa_\lambda$: $-0.71 < \kappa_\lambda < 6.1$ | **NO STATEMENT** — $\lambda_{H\sigma}$ asserted as a fixed point | **NO STATEMENT** — and the portal is now booked as a liability: it sources $\delta V\sim10^{52}\rho_{\rm DE}$ (§2.5) |
| 14 | $\alpha_i^{-1}(m_Z) = (59.02, 29.58, 8.47)$ | **FIT, honestly presented** — two-stage RGE + published thresholds reproduce all three | **FIT** — unchanged; now additionally protected: the $M_0$-moving alternative is shown to destroy it (§2.1) |
| 15 | CKM elements (PDG global fit) | **INPUT** — PDG values printed; hierarchy needs unlisted coefficients | **INPUT** — unchanged; §2.9 states why no route inside the hypothesis computes them |
| 16 | $a_0 = (1.20 \pm 0.02 \pm 0.24)\times10^{-10}$ m/s² | **FIT-anchored** — cascade anchored on input $S_{\rm inst}$ (Rule 29) | **FIT-anchored** — unchanged; input-scale status declared (Rule 29) |
| 17 | SPARC scatter: 0.13 dex raw; 0.057 best fits | **Doesn't hold as stated** — 0.017 dex below every floor | **PREDICTION (revised claim)** — $\sigma_{\rm tot}=0.065\pm0.006$ dex, $\sigma_{\rm int}\approx0.045$ dex, derived with an error budget (§2.8); consistent with SPARC |
| 18 | Bullet Cluster: 8σ offset | **Doesn't hold as stated** — inserted $\tanh$ shutoff; Coma point suppressed 45× by his own Gaussian | **CONSISTENT — via the CDM mechanism** — switch deleted; collisionless $\rho_A$ lensing (§2.8). Coma boost claim **withdrawn**; Coma lensing = the $\rho_A$ halo's |
| 19 | JWST early galaxies | **Partly** — ratio arithmetic consistent; collapse calc not shown | **Partly** — unchanged |
| 20 | Cosmic birefringence: $\sim0.3^\circ$ hint (disputed) | **Doesn't hold as a mechanism** — one cone; operator absent | **PREDICTION (of the repaired model)** — [R3] with $g_{\theta\gamma}=\beta_3/M_{\rm Pl}$ gives $0.211^\circ$–$0.265^\circ$, no new number; plus the registered $\beta(z\sim0.5)$ discriminator (§2.3) |
| 21 | $r < 0.036$ (BK18) | **INPUT-parameterized** — $\alpha=5/3$ chosen | **INPUT-parameterized** — unchanged |
| 22 | PSR B1913+16 bound $1.6\times10^{-3}$ | **PREDICTION, consistent** — $7.59\times10^{-10}$ reproduces (orbit avg $1.16\times10^{-8}$) | **PREDICTION, consistent** — unchanged; the framework's cleanest prediction |
| 23 | Mono-jet / disformal limits | **Consistent** — $M_{\rm dis}$ above the bound; $g_{\rm dis}$ in the insensitive region | **Consistent** — unchanged (§2.7) |
| 24 | 1.8226 TeV resonance, $\sigma_{\rm VBF}=0.041$ fb | **PREDICTION (registered), uncomputed $\sigma$**; HL-LHC "PASS" implied | **PREDICTION (registered), FCC-hh era** — framework ceiling 0.082 fb vs 0.2–0.9 fb HL-LHC reach proved (§2.7); $\sigma$ computation still owed |

**Tag census, before and after.** v21.x as published: clean predictions 2 (rows 6, 22 — one of them 2.8σ off its target's central value), fits 6, inputs 6, no-statement 4, contradicted/doesn't-hold 5, partly 2 (rows may carry combined tags in the benchmark; counted by primary tag). Repaired: predictions 4 (rows 6, 17, 20, 22 — two of them *new*, earned by the scatter derivation and the [R3] operator), fits 5, inputs 5, no-statement 3, conditional-consistent 2 (rows 10, 18), partly 2, **contradicted 0**. The repair's real achievement is in the last line: nothing the repaired framework asserts is currently contradicted by the data it addresses. Its honest cost is visible in the same table: the two rows that moved furthest (10, 18) moved by becoming *conditional* or *CDM-equivalent*, not by becoming distinctive.

---

## 4. The remaining failure map

What is still broken, open, or owed after the deepest repair this hypothesis supports — stated so the next version can be a diff against it:

1. **The dark sector is not unified (Rule 31).** $\psi$ accelerates; $A^\mu$ clusters; they are two components with independent inputs, and Model v2's structural result stands unrepaired: $\psi$ alone cannot do both jobs in this kinetic structure ($w_{\rm kin}\in[1/5,1]$). The one coupling between them that could change this — the $Q(a)$ exchange — exists only in the abstract. Implementing and scoring it is the repaired framework's highest-value open computation, together with the growth run of row 5.
2. **The condensate's density has no origin.** $\omega_{A,\rm stiff}=0.11944$ is inserted. A misalignment or potential sector for $A^\mu$ would break pure unit-norm aether; a $K(Y)$ dust branch does not exist for the natural $K$ (§2.6). Until one is written, "dark matter eliminated" means "dark matter renamed, with a correct closure."
3. **$\rho_{\rm DE}$ is accommodated, not predicted** (§2.5), and the portal coupling reintroduces a $\sim10^{52}$ radiative problem for $V(\psi)$ that the framework's own decoupling claim does not cover. A version of the portal small enough to protect $V(\psi)$ must be checked against the vacuum-stability role the portal was invented for — that tension is now the dark-energy sector's central open problem.
4. **The ultraviolet sector is a spectrum away from testability.** [R1]'s proton-decay repair, the $b_i^{\rm UV}$ coefficients, and $\Delta_i^{\rm th}$ all stand or fall on the same unpublished object: the Pati–Salam Higgs spectrum and breaking chain. Publishing it converts three conditional claims into checkable ones. It is the single most valuable document the author could produce next.
5. **Leptogenesis awaits a texture** (§2.2); **the static sector awaits a PPN derivation** from the repaired action (§2.10), with two competing $\gamma$ estimators ($10^{-22}$ vs $3\times10^{-6}$) to be decided; **the resonance awaits a cross-section computation** (§2.7) and, for testability, a collider that does not exist.
6. **New dials added by the repair, declared:** $\beta$ (static sector), $y_\psi$ (if $M_R(\psi)$ is carried), the [R1] selection rule, the $c_2=0$ choice. The working dial count, already 15+ in v21.x against a "zero dials" claim, rises to $\sim$18. The repair trades the framework's marketing claim for its consistency; the trade is recorded, not disguised.
7. **Generations and masses are untouched by any repair available** (§2.9): the algebra is input, $N_{\rm gen}$ is a multiplicity, every Yukawa is an entry, $m_H$ is an input in trace form. This is the same position every current approach is in (the project's Rule 30 reference documents it field-wide) — the difference the repair makes is that this framework now *says* so, in its own text.

---

## 5. Verdict — in plain language

**How much of the initial hypothesis survives repair?** The skeleton survives whole. Unimodular gravity with $\Lambda$ as an integration constant: intact. The disformal optical metric: intact, in its general Bekenstein form. The thawing scalar: intact, with a trajectory data cannot yet separate from $\Lambda$CDM. The vector condensate: intact as a *consistent* component — its perturbation equations are now derived rather than typed in — but it does the dark matter's job by being, at linear order, exactly equivalent to dark matter, and its density is still put in by hand. "No particle dark matter" survives as a statement about composition, not about behaviour. Of the framework's headline *eliminations*, neither survives as a derivation: $\Lambda=0$ is a choice plus a fitted scalar potential, and $M_{\rm DM}=0$ is a label on a component that clusters, lenses, and dilutes like cold dark matter in every observable the framework addresses.

**What the repair actually bought.** Four things of real value. (1) The framework is no longer contradicted by any dataset it addresses: the proton-decay exclusion is removed by a structural rule, the leptogenesis arithmetic has a consistent region, the SPARC claim is replaced by a derived number that matches the data, and the cluster mechanism that could not be derived has been deleted in favour of one that works. (2) Two genuinely new predictions exist that did not exist before the repair: a cosmic birefringence angle of $0.21^\circ$–$0.27^\circ$ computed from the framework's own printed coupling and field excursion, with a registered redshift discriminator; and a RAR scatter of $0.065\pm0.006$ dex with an error budget. (3) The resonance is honestly re-registered as an FCC-hh-era prediction instead of an LHC pass. (4) Every remaining input is now labelled an input. A framework whose fits are called fits can be tested; one whose fits are called derivations cannot.

**Does the repaired framework solve anything toward a unified field theory? No — and the repair makes the "no" precise rather than rhetorical.** Against the benchmark a true unified theory must meet: the gauge group is assumed (Pati–Salam at $M_0$), three generations are contained in a chosen algebra but selected by nothing, no mass or mixing is computed from the equations, the dark-energy density is fitted, the dark-matter density is inserted, and there is no quantum-gravity dynamics. The deepest repair available inside the hypothesis moved exactly none of those — because they are not failures of execution; they are the places where the hypothesis itself has no machinery. What the hypothesis *does* have, after repair, is a consistent, empirically uncontradicted dark-energy-plus-condensate cosmology with two new falsifiable predictions. That is a real thing to have. It is a phenomenology of the dark sector with an ultraviolet completion sketched above it — not a unified field theory, and, on the evidence of this repair, not a route to one until a selection principle for the finite geometry exists. That missing object — a dynamics that *chooses* the algebra, the generation number, and the Yukawa entries rather than receiving them — is the same object the whole field is missing. Naming it exactly, and refusing to rename inputs as derivations in the meantime, is the most this repair, or any honest one, can do.

---

*Computations: `repair-computations.py` / `repair-computations-output.txt` in this folder (proton lifetime and suppression factors, Davidson–Ibarra maximum and the $(M_1,\kappa)$ region, birefringence coupling and the $\beta_3$ prediction, portal loop correction, aether sound-speed magnitudes, resonance ceiling, SPARC error budget, Coma prefactor, MaVaN regimes, static-source branch). Sources: the v21.3 handbook and v21.9 abstract (author's constants); Planck 2018; ACT DR6; DESI DR2 (arXiv:2503.14738); Super-Kamiokande proton-decay limits; Davidson & Ibarra (2002); Jacobson (aether mode speeds); Berezhiani & Khoury (superfluid DM); Li et al. 2018 and Desmond 2023 (RAR scatter decomposition); Weinberg 1989 (self-tuning no-go); Furey & Hughes, Phys. Lett. B 865 (2025) 139473; PDG 2024. Project references: NASA & CERN benchmark; Model v2; the v21.3, Neon series-context, standalone-v2, and v19.5 audits.*
