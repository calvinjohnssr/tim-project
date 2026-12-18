# Planck leg — D2 growth run (UDO-EFT): point Δχ² evaluations

Computed 2026-12-16 (CST). Method: cobaya + classy, likelihoods
`planck_2018_highl_plik.TTTEEE_lite` + `planck_2018_lowl.TT` + `planck_2018_lowl.EE`,
packages at `~/workspace/tim-project/growth-run/cobaya_packages`, theory extra_args
`output 'tCl,lCl', lensing 'yes', non linear 'halofit'`, CLASS-native parameter names,
`A_planck` fixed = 1.0.

**Scope — read before quoting any number below.** These are single point evaluations
at each model's *fiducial* parameters. They are **NOT** evaluations at Stage-5 best-fit
parameters and they are **NOT** a Planck evidence / Bayes-factor calculation. The
high-ℓ likelihood is plik_lite (nuisance-marginalised), not full plik. Only Δχ² against
the ΛCDM reference is meaningful: lowl.EE carries a large constant offset (~396) that
is common to every model here.

## Reference (already computed, not redone)

ΛCDM at omega_b=0.02236, omega_cdm=0.1200, h=0.674, A_s=2.09897e-9, n_s=0.9649,
tau_reio=0.054:

| likelihood | χ² |
|---|---|
| plik TTTEEE_lite | 607.29 |
| lowl.TT | 23.57 |
| lowl.EE | 396.01 |
| **TOTAL** | **1026.86** |

## (a) CPL fiducial — stock classy

Python: `~/workspace/tim-project/.venv-d2/bin/python`. Parameters: omega_b=0.02236,
omega_cdm=0.1200, h=0.674, A_s=2.1e-9, n_s=0.9649, tau_reio=0.054, with CLASS fluid
parameters w0_fld=-0.850, wa_fld=-0.198, cs2_fld=1.0. `Omega_fld` was **not** passed;
CLASS closed the budget with the fluid, using **Omega_fld = 0.68653**
(Omega0_fld = 0.6865301581825017, read back from a direct classy run with identical
parameters).

Implementation note (deviation from the literal recipe, same model): with no
`Omega_fld` and Λ left at its default, stock CLASS silently refuses the fluid
parameters — the first attempt failed with CLASS error
`Class did not read input parameter(s): w0_fld, wa_fld, cs2_fld` (χ² = inf).
The run below therefore also passes `Omega_Lambda = 0.0`, which is what makes CLASS
close the budget with the fluid instead of Λ. No `Omega_fld` value was imposed.

| likelihood | χ² | Δχ² vs ΛCDM |
|---|---|---|
| plik TTTEEE_lite | 1344.87 | +737.58 |
| lowl.TT | 24.56 | +0.99 |
| lowl.EE | 396.00 | −0.01 |
| **TOTAL** | **1765.43** | **+738.57** |

Control check (same pipeline, w0_fld=-1.0, wa_fld=0.0, Omega_Lambda=0.0): TOTAL χ² =
1028.10 (plik_lite 608.50, lowl.TT 23.60, lowl.EE 396.00), i.e. Δχ² = +1.24 vs the
reference — the fluid machinery recovers ΛCDM, so the +738.57 above is the CPL point
itself (w(a) ≠ −1 at ΛCDM-held parameters), not a setup artefact.

## (b) FW-E fiducial — fork classy

Python: `~/workspace/tim-project/growth-run/class-fork/.venv-f/bin/python`.
Sampled parameters: omega_b=0.02236, omega_cdm=0.11944 (the EARLY normalisation),
h=0.674, A_s=2.1e-9, n_s=0.9649, tau_reio=0.054, A_planck=1.0. FW-specific parameters
via classy extra_args: Omega_fld=0.70721, fluid_equation_of_state='TAB',
wpsi_table_file='/home/hatch/workspace/tim-project/growth-run/class-fork/wpsi_table_fiducial.dat',
cs2_fld=1.0, gdm_eps=0.08, gdm_ac=0.676.

| likelihood | χ² | Δχ² vs ΛCDM |
|---|---|---|
| plik TTTEEE_lite | 669.33 | +62.04 |
| lowl.TT | 23.49 | −0.08 |
| lowl.EE | 395.97 | −0.04 |
| **TOTAL** | **1088.79** | **+61.93** |

Environment notes: the fork venv lacks `astropy`, which clipy needs (first attempt
failed at model construction: `ComponentNotInstalledError: Could not find clipy …
No module named 'clik' / 'astropy' / 'pyfits'`). It was supplied via a narrow
PYTHONPATH shim (/tmp/fwe_path: symlinks to the astropy, erfa and astropy_iers_data
packages of the .venv-d2 environment) — a first, broader PYTHONPATH attempt put the
stock classy ahead of the fork build and failed inside CLASS with
`incomprehensible input 'TAB' for the field 'fluid_equation_of_state'`; with the
narrow shim, cobaya loaded classy from the fork venv
(`class-fork/.venv-f/lib/python3.12/site-packages/classy`) and the evaluation above
is the fork's. A direct fork-classy run with the same parameters was also verified
to compute and return Omega0_fld = 0.70721 as passed.

## (c) FW-M — no separate Planck number

FW-M gets no separate Planck number: its C_l differs from FW-E's only through
horizon-scale matter-perturbation drag (ISW / low-ℓ), an effect that is bounded and
stated rather than evaluated as a separate χ² here.

## Summary

| model | TOTAL χ² | Δχ² vs ΛCDM (1026.86) |
|---|---|---|
| ΛCDM (reference) | 1026.86 | — |
| CPL fiducial (stock classy) | 1765.43 | +738.57 |
| FW-E fiducial (fork classy) | 1088.79 | +61.93 |
| FW-M | — (see §c) | — |
