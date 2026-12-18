#!/usr/bin/env python3
"""Fiducial growth results: FW completions E / M / G vs LCDM and CPL at the
same early matter normalisation and h; plus the doom-factor diagnostic.
Normalisation: identical primordial amplitude (same ICs at a=0.01, where all
models coincide); sigma8(0) anchored to CLASS LCDM at A_s = 2.1e-9."""
import numpy as np
import backgrounds as bg
import growth as gr

H = 0.674
S8_CLASS_LCDM = 0.8233     # from stage3_gates Gate A (A_s = 2.1e-9)
RSD = [(0.38, 0.497, 0.045), (0.51, 0.458, 0.038),
       (0.61, 0.436, 0.034), (0.70, 0.473, 0.041)]
S8DATA = [('DES Y6', 0.802, 0.010), ('KiDS-Legacy', 0.815, 0.012),
          ('HSC Y3', 0.805, 0.018)]

models = {}
b_l = bg.Background('lcdm', h=H, omega_m_early=0.1200)
models['LCDM'] = (b_l, gr.growth_factors(b_l, 'E'))
b_c = bg.Background('cpl', h=H, omega_m_early=0.1200, w0=-0.850, wa=-0.198)
models['CPL(-0.85,-0.198)'] = (b_c, gr.growth_factors(b_c, 'E'))
b_f = bg.Background('fw', h=H, omega_m_early=0.11944, w0=-0.850, wa=-0.198)
for comp in ['E', 'M', 'G']:
    models[f'FW-{comp}'] = (b_f, gr.growth_factors(b_f, comp))

D_L = models['LCDM'][1]
print(f"{'model':18s} {'sig8(0)':>8s} {'S8':>7s} " +
      " ".join(f"fs8({z})" for z, _, _ in RSD))
for name, (b, g) in models.items():
    ratio = gr.D_of_a(g, 1.0) / gr.D_of_a(D_L, 1.0) \
        if name != 'LCDM' else 1.0
    # D(a) here is unnormalised (IC delta=1 at a_ini); the ratio of D(1)
    # between models at identical ICs gives the relative sigma8.
    s8 = S8_CLASS_LCDM * (gr.D_of_a(g, 1.0) / gr.D_of_a(D_L, 1.0))
    S8 = s8 * np.sqrt(b.Om_m0 / 0.3)
    fs8 = [gr.fsigma8(g, z, s8) for z, _, _ in RSD]
    print(f"{name:18s} {s8:8.4f} {S8:7.4f} " +
          " ".join(f"{v:.4f}" for v in fs8))
print("\ndata f sigma8:", [(z, v, s) for z, v, s in RSD])
print("data S8:", S8DATA)

print("\n=== Growth suppression/enhancement vs LCDM at fixed primordial amp ===")
for z in [0.0, 0.5, 1.0, 2.0]:
    a = 1 / (1 + z)
    row = []
    for name, (b, g) in models.items():
        r = (gr.D_of_a(g, a) / gr.D_of_a(g, 1.0)) / \
            (gr.D_of_a(D_L, a) / gr.D_of_a(D_L, 1.0))
        row.append(f"{name}: D(z)/D_L(z) shape {r:.4f}, "
                   f"sig8(z) ratio {(gr.D_of_a(g, a)/gr.D_of_a(D_L, a)):.4f}")
    print(f"z={z}: " + " | ".join(row))

print("\n=== Doom factor d(a) = Q / (3 H rho_psi (1+w_psi^int)) ===")
for a in [0.2, 0.3, 0.4, 0.5, 0.676, 0.8, 1.0]:
    u = (a / 0.676) ** 3
    Qover3H = -b_f.rho_A(a) * 0.08 * u * np.exp(-u)   # Q/(3H), Omega units
    wpsi = -0.850 - 0.198 * (1 - a)
    d = Qover3H / (b_f.rho_psi(a) * (1 + wpsi))
    print(f"a={a:5.3f}  Q/(3H)={Qover3H:+.5f}  rho_psi(1+w)="
          f"{b_f.rho_psi(a)*(1+wpsi):+.5f}  d={d:+.3f}")
