# R4-P1 Frozen Package — Fiducial Parameters and Filed Sensitivity Ranges

*Everything below is taken from the filed code and reports of the two source passes (SPARC three-galaxy run and NGC 2841 examination, Dec 19, 2026). No value is added, rounded beyond the filed precision, or extended. Where the record files no range for a parameter, that is stated.*

## The law as run (all three galaxies)

Baryonic velocity (SPARC fiducial convention, Lelli, McGaugh & Schombert 2016):

```
V_bar²  =  V_gas·|V_gas|  +  Υ_disk · V_disk²  +  Υ_bulge · V_bul²        [(km/s)²]
g_bar   =  V_bar² / R                                                    [m/s²]
```

V_disk and V_bul are tabulated at Υ = 1 M☉/L☉ ([3.6 µm]); V_gas already includes the 1.33 helium factor. In code, V_bar² in (km/s)² is multiplied by 10⁶ to (m/s)² and R is converted with 1 kpc = 3.0856775814913673×10¹⁹ m.

The reproduction-target law — **RAR** (the McGaugh, Lelli & Schombert 2016 fitting function, verbatim):

```
g  =  g_bar / ( 1 − exp( −√(g_bar / g†) ) ),     g† = 1.20×10⁻¹⁰ m/s²
V_model  =  √( g · R )                                                   [km/s]
```

i.e. the interpolation function ν(y) = 1 / (1 − e^(−√y)) with y = g_bar/g†. The other laws run in the same passes, for completeness: baryons-only (g = g_bar); additive/unscreened (g = g_bar + √(g_bar·g†)); BK (g = ½·g_bar + √(¼·g_bar² + g†·g_bar), Tim's v4.1 regime-2 printed form). Zero fitted parameters anywhere.

**RMS definition, exactly as the code computes it** (`sparc_run.py`, `run()`):

```
rms_kms  =  sqrt( (1/N) · Σᵢ ( V_model,ᵢ − V_obs,ᵢ )² )                 [km/s]
```

an unweighted root-mean-square of velocity residuals over the galaxy's N points. The tabulated errors e_Vobs enter only the χ² (reported as χ²_red = χ²/N, the passes' stated convention), never the RMS.

## Fiducial inputs per galaxy

Common: Υ_disk = 0.5 M☉/L☉, Υ_bulge = 0.7 M☉/L☉, g† = 1.20×10⁻¹⁰ m/s².

| Galaxy | N points | Distance D (Mpc) | Inclination | Notes |
|---|---|---|---|---|
| DDO 154 | 12 | 4.04 | — (see note) | V_bul ≡ 0 in the table (no bulge component). R range 0.49–5.92 kpc (outer point per filed output). |
| NGC 3198 | 43 | 13.8 | — (see note) | Outer point R = 44.08 kpc per filed output. |
| NGC 2841 | 50 | 14.1 | i₀ = 74° adopted | Cepheid distance 14.1 ± 1.5 Mpc (Macri et al. 2001). R range 3.44–63.64 kpc. |

**Distance/inclination note (exact):** in the three-galaxy run the distance column of the dataset is carried but never used in the velocity computation — the tabulated V_gas/V_disk/V_bul components are already the published mass model at the adopted distance, so the fiducial velocities are computed from the components directly. Distance and inclination become explicit levers only in the examination pass, and only for NGC 2841: distance rescaling follows the SPARC convention (R ∝ D/D₀, each velocity component ∝ √(D/D₀), V_obs fixed, g_bar at fixed angular radius invariant), and inclination rescaling multiplies V_obs by sin(74°)/sin(i) about the adopted i₀ = 74°. No inclination value or lever is filed for DDO 154 or NGC 3198 in either pass.

## Permitted sensitivity ranges — as filed

Explorer parameter bounds must not exceed these filed ranges (R4-P1 acceptance §C). All ranges below are from the NGC 2841 examination unless marked otherwise; **no sensitivity range is filed for NGC 3198, and none may be invented for it.**

**Distance (NGC 2841)** — discrete grid as filed, each value with its filed source (examination report §2): 9.5 Mpc (pre-Cepheid Hubble law, Sanders 1996); 12.6 (Cepheid −1σ); **14.1 (Cepheid / SPARC adopted, fiducial)**; 15.5 (Li+2018 MCMC fit); 15.6 (Cepheid +1σ); 19.3 (Sanders 1996 MOND fit); 23.0 (Bottema+2002 free-distance MOND fit); 24.0 (I-band Tully–Fisher, Bottema+2002). Filed continuous solves: D = 20.7 Mpc matches the outer point under RAR (bisection); D = 21.0 Mpc minimizes the whole-curve RAR RMS (grid search 8.0–32.0 Mpc in 0.25 steps, filed RMS 8.8 km/s).

**Inclination (NGC 2841)** — grid as filed: {68°, 71°, **74° (adopted)**, 77°, 80°}; the report notes the photometric inclination ≈ 68° and the adopted kinematic value ≈ 74°.

**Mass-to-light (NGC 2841)** — pairs (Υ_disk, Υ_bulge) as filed: (0.5, 0.7) fiducial; (0.6, 0.84); (0.7, 0.98); (0.81, 0.93) Li+2018; (0.8, 1.0); (1.0, 1.0); (1.0, 1.4). Filed grid search: Υ_disk 0.30–1.60 and Υ_bulge 0.30–2.00 in 0.05 steps → best fit (1.10, 0.90), RMS 7.9 km/s. Filed ceiling solve: common scale ×3.82 on (0.5, 0.7) → (1.91, 2.67) makes the outer-point ceiling equal V_obs. Filed combined point (Li+2018): D = 15.5 Mpc with Υ = (0.81, 0.93), i held at 74° → RAR RMS 9.3 km/s in the examination's recomputation.

**g†** — fiducial 1.20×10⁻¹⁰ m/s² (as printed in the screenshots that specified the test; published value (1.20 ± 0.02 stat ± 0.24 sys)×10⁻¹⁰ m/s², MLS 2016). Filed edge case: **1.44×10⁻¹⁰ m/s²**, the published systematic upper edge — RAR RMS 55.5 → 48.4 km/s, outer ceiling 229.6 → 240.3 km/s (examination §6).

**DDO 154 (SPARC pass)** — the only filed sensitivity: baryons-only χ²_red against Υ_disk ∈ {0.3, 0.5, 0.7, 1.0} → {6056.7, 5866.3, 5685.9, 5431.1}. No distance, inclination, Υ-pair, or g† range is filed for DDO 154.

**NGC 3198** — no sensitivity ranges filed in either pass. Fiducial inputs only.
