# R4-P1 Frozen Package — Reproduction Check

**Run:** December 20, 2026, ~07:33 CST, on the package's own copied code and copied dataset (nothing read from the source pass folders during the primary check). No parameter was adjusted; no value was hard-coded.

## Primary check — `code/sparc_run.py` on `data/sparc_3gal.csv`

The package copy was executed in place (it resolves its dataset relative to its own location, i.e. the package copy). Exit 0, stderr empty.

| Galaxy | Reproduced RMS, RAR (km/s, unrounded) | Filed value (km/s, unrounded) | Rounds to | Published target | Match |
|---|---|---|---|---|---|
| DDO 154 | 4.4326817589800145 | 4.4326817589800145 | 4.43 | 4.43 | ✓ exact |
| NGC 3198 | 10.90540187957308 | 10.90540187957308 | 10.91 | 10.91 | ✓ exact |
| NGC 2841 | 55.50775007231856 | 55.50775007231856 | 55.51 | 55.51 | ✓ exact |

Stronger than the target check: the run's **complete JSON output is byte-identical in value to the filed `output/sparc_results.json`** (all four laws, all galaxies, pooled scatter, and the DDO 154 sensitivity grid — full-object equality, not just the three RMS values).

## Secondary check — `code/examine_ngc2841.py`

As filed, the examination code reads its dataset from the sibling SPARC pass folder by a hard-coded relative path, which does not resolve inside this package. It was therefore run unmodified in a mirror directory layout (`/tmp/r4p1-check/`) whose `friend-paper-run-sparc/data` entry points at this package's copied dataset. Exit 0. Its regenerated `ngc2841_examination.json` is value-identical to the filed `output/ngc2841_examination.json`, and its regenerated per-point CSV is byte-identical to the filed `output/ngc2841_perpoint.csv`. Fiducial scenario on rerun: RAR RMS 55.5 km/s (as filed, rounded in that output), outer ceiling 229.6 km/s.

## Outcome

**PASS — exact reproduction.** All three published targets reproduce to the filed precision, with unrounded values identical to the filed output at full float precision. No divergence was found; nothing was adjusted. This check establishes reproducibility of the filed analysis from the frozen extracted dataset (level (b) inputs). It does not speak to the upstream catalogue acquisition (level (a), not retained — see MANIFEST.md §(a) and the separate upstream comparison record).
