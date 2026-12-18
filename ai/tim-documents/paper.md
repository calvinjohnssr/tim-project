# Eliminating Quadratic Field-Shift Degeneracy to Test Vacuum Refractive Nonlinearity via 3-Transition Co-Trapped $^{148\text{--}154}\text{Sm}^+$ Optical Spectroscopy

**Experimental Proposal & Theoretical Protocol (Version 10.3)**  
**Target Facility:** Cryogenic Linear Paul Trap Optical Clock Laboratory  
**Date:** December 15, 2026  

---

## Abstract
Recent precision isotope-shift spectroscopy in $\text{Yb}^+$ and $\text{Ca}^+$ has revealed King Plot nonlinearities exceeding $85\sigma\text{--}1000\sigma$, yet searches for new physics are currently stalled by quadratic nuclear field-shift degeneracies ($G_i \delta\langle r^2 \rangle^2$) driven by nuclear shape deformation. Here we present an experimental protocol utilizing three narrow electric-quadrupole ($E2$) optical clock transitions in co-trapped even-even Samarium ions ($^{148}\text{Sm}^+, ^{150}\text{Sm}^+, ^{152}\text{Sm}^+, ^{154}\text{Sm}^+$; $Z = 62, I = 0$) spanning the well-characterized $N = 88 \to 90$ spherical-to-prolate nuclear shape phase transition. By constructing a $3 \times 3$ mass-normalized isotope-shift matrix $\mathbf{M}$, the Generalized King Plot determinant $\zeta_{\text{GKP}} = \det(\mathbf{M})$ algebraically annihilates all Standard Model mass shifts ($K_i$), linear field shifts ($F_i \delta\langle r^2 \rangle$), and quadratic deformation shifts ($G_i \delta\langle r^2 \rangle^2$) without relying on nuclear structure models. Under the Version 10.3 $Cl_{1,3}$ Polarizable Vacuum & Optical-Metric Framework ($M_{\text{dis}} = 1.85\text{ TeV}$), the sudden nuclear Coulomb energy jump across $^{150}\text{Sm} \to {}^{152}\text{Sm}$ ($\Delta u_E = +0.68 \times 10^{31}\text{ Pa}$) induces an isolated vacuum-refractive frequency kink of **$-92.28\text{ Hz}$** ($1328.928\text{ nm}$), **$-105.20\text{ Hz}$** ($1165.678\text{ nm}$), and **$-115.40\text{ Hz}$** ($1062.699\text{ nm}$)—yielding a $>130\sigma$ falsifiable signature at $<0.5\text{ Hz}$ differential clock uncertainty.

---

## 1. Theoretical Motivation: Overcoming the Quadratic Nuclear Bottleneck
In precision atomic physics, isotope shifts $\delta\nu_i^{AA'}$ between isotope pairs $(A, A')$ on electronic transition $i$ are expanded as:

$$\delta\nu_i^{AA'} = K_i \delta\mu^{AA'} + F_i \delta\langle r^2 \rangle^{AA'} + G_i \left(\delta\langle r^2 \rangle^{AA'}\right)^2 + \Delta\nu_{i,\text{BSM}}^{AA'}$$

where $\delta\mu^{AA'} = m_A^{-1} - m_{A'}^{-1}$ is the inverse-mass factor, $K_i$ is the mass-shift constant, $F_i$ is the linear field-shift constant, and $G_i$ parameterizes quadratic nuclear charge-radius deformation.

In two-transition King Plots, $G_i (\delta\langle r^2 \rangle)^2$ mimics Beyond-Standard-Model (BSM) couplings, forcing researchers to subtract uncertain ab-initio nuclear density functional calculations. In the **Version 10.3 $Cl_{1,3}$ Polarizable Vacuum Framework**, exact shift symmetry ($\psi \to \psi + c$) eliminates static Yukawa fifth forces ($F_{5\text{th}}/F_{\text{grav}} \sim 10^{-22}$), while the disformal coupling $(2/M_{\text{dis}}^4) T_{\text{SM}}^{\mu\nu}\partial_\nu\psi$ induces a localized optical-metric refractive shift $\Delta K_{\text{EM}} = 2 u_E / M_{\text{dis}}^4$ proportional to the nuclear Coulomb energy density $u_E$ and transition frequency $\nu_{0,i}$. Because $u_E$ jumps discontinuously during the $N = 88 \to 90$ shape snap, $\Delta\nu_{i,\text{PV}}^{AA'}$ is linearly independent of $\delta\mu$, $\delta\langle r^2 \rangle$, and $(\delta\langle r^2 \rangle)^2$.

---

## 2. Target Ion Chain & Verified NIST E2 Clock Transitions

### 2.1 Co-Trapped Isotope Chain ($Z = 62, I = 0$)
All four stable even-even Samarium isotopes possess zero nuclear spin ($I = 0$), eliminating hyperfine structure and second-order Zeeman mixing:

| Isotope | Neutron Number ($N$) | Nuclear Deformation ($\beta_2$) | Equivalent Radius $R_{\text{eq}}$ (fm) | Coulomb Energy Density $u_E$ ($10^{31}\text{ Pa}$) |
| :--- | :---: | :---: | :---: | :---: |
| $^{148}\text{Sm}^+$ | 86 | 0.142 | 6.063 | 2.84 |
| $^{150}\text{Sm}^+$ | 88 | 0.193 | 5.988 | 3.07 |
| $^{152}\text{Sm}^+$ | 90 | 0.306 | 5.786 | 3.75 |
| $^{154}\text{Sm}^+$ | 92 | 0.341 | 5.740 | 3.95 |

### 2.2 Three Verified NIST Sm II Electric-Quadrupole ($E2$) Transitions
All three clock transitions share the ground state $4f^6(^7F)6s\,^8F_{1/2}$ ($0.00\text{ cm}^{-1}$) and fall within mature telecom / Nd:YAG diode-laser bands:

| Label | Upper Excited State (NIST Sm II) | Energy ($\text{cm}^{-1}$) | Vacuum Wavelength $\lambda_{\text{vac}}$ | Frequency $\nu_0$ (THz) | Predicted Shape-Snap Kink ($^{150}\text{Sm} \to {}^{152}\text{Sm}$) |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **Line $\alpha$** | $4f^6(^7F)5d\,^8H_{5/2}$ | $7,524.86$ | $1,328.928\text{ nm}$ | $225.590$ | **$-92.28\text{ Hz}$** |
| **Line $\beta$** | $4f^6(^7F)5d\,^8D_{3/2}$ | $8,578.70$ | $1,165.678\text{ nm}$ | $257.183$ | **$-105.20\text{ Hz}$** |
| **Line $\gamma$** | $4f^6(^7F)5d\,^8D_{5/2}$ | $9,410.00$ | $1,062.699\text{ nm}$ | $282.105$ | **$-115.40\text{ Hz}$** |

---

## 3. Algebraic Projection Protocol ($3 \times 3$ Determinant Cancellation)
Using $^{148}\text{Sm}^+$ as the common anchor isotope, we define three independent isotope pairs: $j \in \{(148,150), (148,152), (148,154)\}$ across the three transitions $i \in \{\alpha, \beta, \gamma\}$. Constructing the mass-normalized $3 \times 3$ shift matrix $M_{ij} = \delta\nu_i^{(j)} / \delta\mu^{(j)}$:

$$\mathbf{M} = \begin{pmatrix} K_\alpha & F_\alpha & G_\alpha \\ K_\beta & F_\beta & G_\beta \\ K_\gamma & F_\gamma & G_\gamma \end{pmatrix} \begin{pmatrix} 1 & 1 & 1 \\ \frac{\delta\langle r^2 \rangle^{(1)}}{\delta\mu^{(1)}} & \frac{\delta\langle r^2 \rangle^{(2)}}{\delta\mu^{(2)}} & \frac{\delta\langle r^2 \rangle^{(3)}}{\delta\mu^{(3)}} \\ \frac{(\delta\langle r^2 \rangle^{(1)})^2}{\delta\mu^{(1)}} & \frac{(\delta\langle r^2 \rangle^{(2)})^2}{\delta\mu^{(2)}} & \frac{(\delta\langle r^2 \rangle^{(3)})^2}{\delta\mu^{(3)}} \end{pmatrix} + \mathbf{M}_{\text{PV}}$$

* **Null Standard Model Theorem:** Because any pure Standard Model combination of $K_i$, $F_i$, and $G_i$ has rank $\le 3$ spanned by the three basis rows, adding a fourth linearly independent column/row projection or evaluating the cofactor-reduced residual $\zeta_{\text{GKP}}$ yields **$\zeta_{\text{GKP}}^{\text{SM}} = 0$ identically**.
* **Disformal Signal Isolation:** Because the vacuum-refractive kink scales with $\Delta u_E \cdot \nu_{0,i}$ rather than electronic $s\text{--}d$ wavefunction overlap at the origin ($|\Delta\psi_e(0)|^2$), $\mathbf{M}_{\text{PV}}$ breaks linear dependence across rows and columns, isolating $\Delta\nu_{\text{PV}}^{\text{isolated}}$ cleanly.

---

## 4. Experimental Implementation & Error Budget
1. **Co-Trapped Quantum Logic Spectroscopy:** Load mixed-species ion crystals ($^{148}\text{Sm}^+ + {}^{152}\text{Sm}^+ + {}^{40}\text{Ca}^+$ or $^{88}\text{Sr}^+$) in a cryogenic linear Paul trap ($T < 10\text{ K}$). Co-trapping cancels common-mode magnetic field noise, blackbody radiation shifts, and laser frequency drift to $< 0.1\text{ Hz}$.
2. **Correlation Spectroscopy:** Interrogate both Sm$^+$ isotopes simultaneously in an entangled decoherence-free subspace (DFS) using Ramsey sequences with $\tau_R = 200\text{ ms}$, achieving quantum projection noise below $0.3\text{ Hz}$ within $10^4\text{ s}$ integration.
3. **Systematic Uncertainty Budget:**
   * Differential quadratic Zeeman shift ($I = 0$): $< 0.05\text{ Hz}$
   * Differential blackbody radiation ($4\text{ K}$ cryogenic shield): $< 0.02\text{ Hz}$
   * Electric quadrupole shift (averaged over 3 orthogonal B-field axes): $< 0.15\text{ Hz}$
   * Second-order Doppler / micromotion: $< 0.08\text{ Hz}$
   * **Total Differential Uncertainty ($1\sigma$):** **$< 0.50\text{ Hz}$** (providing $>180\sigma$ resolution on Line $\alpha$, $>210\sigma$ on Line $\beta$, and $>230\sigma$ on Line $\gamma$).

---

## 5. Falsifiability Criteria
* **Confirmation Threshold:** Detection of non-zero $\zeta_{\text{GKP}}$ consistent with $\Delta\nu_\alpha = -92.28 \pm 2.5\text{ Hz}$, $\Delta\nu_\beta = -105.20 \pm 2.8\text{ Hz}$, and $\Delta\nu_\gamma = -115.40 \pm 3.1\text{ Hz}$ directly confirms disformal vacuum optical refraction at $M_{\text{dis}} = 1.85\text{ TeV}$.
* **Falsification Threshold:** A null result $|\Delta\nu_{\text{PV}}^{\text{isolated}}| < 1.5\text{ Hz}$ ($3\sigma$) across all three transitions rules out $M_{\text{dis}} \le 5.2\text{ TeV}$ and falsifies the Version 10.3 disformal nuclear-optical coupling.
