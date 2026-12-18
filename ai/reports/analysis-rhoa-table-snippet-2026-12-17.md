# Analysis — Tim Reynolds email, Dec 17, 2026, 16:02 CST
## "May my AI wants me to drop this into something and calculate it. Not sure what it means exactly.."

Forwarded by Calvin Dec 17, 17:09 CST with the one-word instruction "Anaylize."
Attachments: `code.c` (209 bytes, 5 lines) and a phone screenshot of a Gemini
("Neon") answer headed "D2 Growth Run V…", gemini.google.com.

## What Tim actually sent

Not a new paper and not new data. Two things:

1. `code.c` — a proposed 1-line change to `background.c` in the project's
   patched CLASS fork:
   - Old: `factor = exp(-pba->gdm_eps * (1.0 - exp(-pow(a / pba->gdm_ac, 3))));`
   - New: `factor = interpolate_rhoA_ratio(pba, a);`
2. The screenshot, which supplies the context the code file omits: export a
   two-column table `rhoA_ratio_table.dat` containing
   `(a, rho_A(a) * a**3 / rho_A_CMB)`, replace the analytic multiplier in
   `background.c` with the table lookup, then re-run the Stage 3 verification
   gates (especially Gate B Q→0 and Gate 1b E(z) match) and see how much the
   late-time χ² shifts relative to the D2 memo's 24.87 (FW-E) / 24.68 (FW-M).
   It also asserts: with `gdm_eps == 0`, `factor = 1.0` and the fork stays
   bitwise identical to stock CLASS (preserving Gate 1a).

## The calculation — done

The table's second column is, by definition, the old analytic factor itself:

  rho_A(a)·a³ / rho_A,CMB = exp[−ε(1 − e^(−(a/a_c)³))],  ε = 0.08, a_c = 0.676

Recomputed independently (Dec 17, 2026):

| a | u=(a/a_c)³ | factor | deviation from a⁻³ |
|---|---|---|---|
| 0.100 | 0.0032 | 0.999741 | −0.03% |
| 0.200 | 0.0259 | 0.997957 | −0.20% |
| 0.300 | 0.0874 | 0.993327 | −0.67% |
| 0.500 | 0.4046 | 0.973729 | −2.63% |
| 0.676 (=a_c) | 1.0000 | 0.950688 | −4.93% |
| 0.800 | 1.6574 | 0.937302 | −6.27% |
| 1.000 | 3.2371 | 0.926021 | −7.40% |

These match the project's already-filed deeper-pass values at a = 0.300,
0.676, 1.000 (−0.67%, −4.93%, −7.40%) exactly. So:

- **If the table is generated from the printed exchange law, there is
  nothing new to calculate.** It is the same function, re-implemented as a
  lookup. The Stage 3 gates should pass unchanged and the late-time χ²
  should stay at 24.87 (FW-E) / 24.68 (FW-M) up to interpolation error only.
  Linear interpolation error is bounded by max|f″|·h²/8, max|f″| ≈ 0.37:
  ~1.2×10⁻⁴ in the factor on a 20-point uniform-in-a grid, ~4.6×10⁻⁶ on a
  100-point grid — far below anything that could move those χ² values
  meaningfully. Any larger shift after such a swap would be a bug or
  interpolation artefact, not physics.
- **If Gemini meant the table to come from a different, phase-boundary
  calculation of rho_A(a), that calculation is not in what Tim sent.**
  No table file, no rho_A(a) values, no phase-boundary model/equations, and
  no definition of `interpolate_rhoA_ratio()` were attached. Verdict on that
  stronger reading: **can't verify — nothing to run.** The missing items are
  exactly: (1) `rhoA_ratio_table.dat`, (2) the code/model that generated it,
  (3) the interpolation function.

## Problems in the snippet as written

1. **It is not drop-in code for the actual fork.** The real D2 patch
   (growth-run/class-fork/class_src/source/background.c, lines 459–462) has
   no `factor` variable; it multiplies directly:
   `pvecback[pba->index_bg_rho_cdm] *= exp(-pba->gdm_eps*(1.-exp(-u_gdm)));`,
   guarded by `if (pba->gdm_eps != 0.)`. The snippet would not compile
   as-is against that fork.
2. **The Gate 1a claim is not in the code shown.** The screenshot claims
   `gdm_eps == 0` ⇒ factor = 1.0, bitwise-identical to stock CLASS. The
   snippet replaces the guarded analytic line with an *unconditional*
   table call and shows no eps==0 guard, no missing-table fallback, and no
   function body. As written, Gate 1a preservation is asserted, not
   implemented.
3. **A second site must be changed too, and neither Gemini text mentions
   it.** The fork also uses the analytic factor at a = 1 for the density
   normalisation correction (background.c ~line 1101, `T1_gdm`). Replacing
   only the first site leaves the normalisation using the old T(1) while
   the evolution uses the table — an inconsistency that would shift
   rho_A today / Omega_m(0) and break the exact closure the D2 run
   verified, producing a spurious χ² shift that looks like a result.
4. **No new physics / no unification content.** A table lookup vs. a closed
   form for the same rho_A(a) changes numerics, not dynamics: no new term
   in the action, no δQ, no matter/gauge sector. Against the project's
   Rule 30 benchmark it derives nothing, inputs the same exchange law in a
   new format, and touches none of the unification requirements. It does
   not solve anything toward a unified field theory.

## Verdict, in one line for Tim

What his AI gave him is a re-packaging instruction, not a new calculation:
drop-in of the same factor as a table; if the table is built from his own
printed law the answers (gates, χ² = 24.87 / 24.68) will not move except by
interpolation noise, and if it is meant to come from a new phase-boundary
model, he needs to send that model and the table itself — neither was in
the email.

## Delivery note

No copy was sent to Tim from the Muse mailbox in this turn. The standing
Tim-project route is one copy from Calvin's Hotmail, PDF attached, verified
in Sent Items (Project Rules §A.1–2); sending a second, Muse-mailbox copy
here would risk the duplicate-send failure already recorded on Dec 16.
This analysis is filed here, ready to go out by that route.
