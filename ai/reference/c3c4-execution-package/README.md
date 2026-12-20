# C3/C4 Independent Execution Package — CG-C3C4-01

Frozen Dec 20, 2026. Built to ChatGPT's CG-C3C4-01 requirement: the
C3/C4 hardening publication filed the acceptance record and the
regression artefacts, but the published harnesses import the
production reducer through an absolute workspace path
(`/home/hatch/workspace/tim-project/site-tools`) and the production
sources themselves were not in the publication tree — so the repaired
suite could not be executed independently as packaged. This package
remedies exactly that: the exact production sources, both harnesses
byte-preserved, the frozen control inputs, the expected outputs, and
a portable runner. Nothing in this package modifies the production
reducer; defects found by the accompanying adversarial review
(`ADVERSARIAL-REVIEW.md`) are reported as findings for a separately
identified future repair revision.

## How to run

```
python3 run_package.py [--root PACKAGE_DIR] [--work DIR] [--clean]
```

- `--root` defaults to the directory containing `run_package.py` and
  is resolved independent of the caller's working directory.
- The runner first verifies every packaged file against
  `manifest.json` (SHA-256) and aborts (exit 2) on any mismatch.
- Execution is staged into a controlled execution directory (a fresh
  temp dir, or `--work DIR`), which is the ONLY place the runner
  writes. It is kept by default as the execution record and contains
  `execution-report.json` (manifest result, per-stage exit statuses,
  every staged/generated file with sizes, all divergences, verdict)
  plus the full captured stdout/stderr of each harness
  (`harness-v1.stdout.txt`, `harness-v1.stderr.txt`,
  `harness-v2.stdout.txt`, `harness-v2.stderr.txt`,
  `derive-record.stdout.txt`, `derive-record.stderr.txt`).
  `--clean` deletes the execution directory after the run.
- Exit statuses: **0 = PASS** (integrity verified; canonical status
  record reproduced exactly; v2 suite 48/48 records byte-equal to
  the fixture; v1 suite 17/18 byte-equal with the one documented S7
  divergence, below), **1 = FAIL** (any other divergence), **2 =
  usage / package-integrity error**.
- Requirements: Python 3.11+ (developed and verified on 3.12.3),
  standard library only. No network, no third-party packages.

### The one documented divergence (v1 harness, S7)

Scenario S7 of the original harness probes the production
`sprint_gen.py` source for three hard-coded evidence literals. The
probe was written against the PRE-repair sprint_gen.py, where the
literals were present and S7 recorded PASS (the historical fixture,
`expected/results.json`, preserves that). This package ships the
REPAIRED sprint_gen.py, in which evidence is derived by
`d3_status.py` and the literals no longer exist — a faithful re-run
therefore records S7 with "verified present verbatim: False" and
verdict FAIL. The absence of the literals IS the repair. The runner
checks S7 separately (all other fields byte-equal; the observed
string equal after normalising that one phrase; verdict FAIL) and
fails the run if S7 diverges in any other way, or if the documented
divergence is unexpectedly absent.

### Staging-time path adaptation (the only adaptation)

The byte-preserved harnesses contain the literal
`/home/hatch/workspace/tim-project` (a `PROD_ROOT` constant; in the
v2 files also a `sys.path` entry). The runner copies each harness
file into the execution directory and rewrites that one literal to
the staged production root. Packaged originals are never modified;
no assertion, expected value, or reducer logic is altered anywhere.
Adaptation counts are printed and recorded in
`execution-report.json` (run_tests.py: 1; run_tests_v2.py: 2;
derivation_v2.py: 1; derivation.py: 0 — it contains no absolute path
and is staged verbatim).

One comparison normalisation, also reported rather than silent: a
harness's recorded `observed` strings can embed the absolute path of
its own scenario-tree directory, which is staging-specific by
construction — concretely v1 scenario S4e, whose recorded
FileNotFoundError names the tree's `fwm_gates.json` path. When two
records differ only in `observed` and become equal after replacing
any `.../trees/` prefix with a placeholder, the runner counts them
equal and reports the normalisation as a note. Exception type,
errno, and the scenario-relative path tail are still compared
exactly.

## Contents and source-revision mapping

All production sources are the repaired versions shipped in the
C3/C4 hardening ship, GitHub commit
`6a68dd2134ac071661a9d6ce85ba3a2d7c7500bf` (Cloudflare deployment
`0d7b4d04-a4b5-4add-a40c-c8c07b886664`). The operative tree is not a
git checkout, so each file's identity is fixed by its SHA-256 in
`manifest.json`.

| Package path | Source | Revision |
|---|---|---|
| `production/d3_status.py` | `site-tools/d3_status.py` | hardening ship 6a68dd21… (new module, S-4/S-5/S-6) |
| `production/sprint_gen.py` | `site-tools/sprint_gen.py` | hardening ship 6a68dd21… |
| `production/build.py` | `site-tools/build.py` | hardening ship 6a68dd21… (Gate 0) |
| `harness/original/run_tests.py`, `derivation.py`, `extract_derivation.py` | `site-staging/c3c4-tests/` | behavioural pass, Dec 20, 2026 (pre-repair) |
| `harness/repaired/run_tests_v2.py`, `derivation_v2.py` | `site-staging/c3c4-tests/` | hardening ship 6a68dd21… |
| `expected/results.json` | `site-staging/c3c4-tests/results.json` | historical 18 (11 PASS / 7 DEVIATION) |
| `expected/results_v2.json` | `site-staging/c3c4-tests/results_v2.json` | repaired 48 (48 PASS) |
| `expected/status-record.json` | generated at freeze from the packaged control inputs by the packaged reducer | this package |
| `control-inputs/d3/results/emu_lcdm.json`, `fwm_gates.json` | `d3/results/` (live tree) | byte copies at freeze |
| `control-inputs/site-data.json` | `site/data.json` | byte copy at freeze |
| `control-inputs/narrative-d3_status.json` | the `d3_status` object of `site/data.json`, extracted | freeze |
| `control-inputs/dashboard.html` | `site/dashboard.html` | byte copy at freeze (the render the control scenario string-counts) |
| `control-inputs/d3/checkpoints/stageC_lcdm_base.save.METADATA.json` | metadata fixture (below) | this package |
| `run_package.py` | this package | — |
| `ADVERSARIAL-REVIEW.md` | §7/§8 adversarial self-review | this package |
| `census-accounting-note.md` | CG-DESIGN-NEW-03 clarification | this package |

`extract_derivation.py` is provenance only (it mechanically produced
`derivation.py` from the pre-repair sprint_gen.py); it is not needed
to execute either harness, and its own embedded absolute path is
part of its byte-preserved historical content.

## Control immutability

The package reproduces the FROZEN control snapshot — gate artefacts,
narrative input, checkpoint metadata, the canonical status record,
and the expected rendered values, each with its exact SHA-256 in the
manifest — and is fully independent of the live D3 workspace. The
live chain keeps advancing (its checkpoint changes size and mtime
continuously); nothing in this package reads it at run time, and a
re-run next week must produce byte-identical results to a re-run
today.

## The checkpoint metadata fixture (§6)

The reducer consumes exactly three properties of
`d3/checkpoints/stageC_lcdm_base.save`: existence, size, and mtime
(`d3_status.py::_checkpoint`). The fixture
(`control-inputs/d3/checkpoints/stageC_lcdm_base.save.METADATA.json`)
reproduces the values observed at the hardening ship's control
generation: **size 536,674,664 bytes; mtime Dec 20, 2026, 16:28
UTC**. The timestamp is deterministic and timezone-explicit: pinned
to exactly `2026-12-20T16:28:00Z` (epoch 1797784080, ns
1797784080000000000), because the acceptance record fixes the size
exactly and the mtime to the minute; the nanosecond-exact original
is not recoverable from the record, and the reducer renders mtime at
minute precision. At staging time the runner materialises a
**sparse file**: its logical size is 536,674,664 bytes while its
physical allocation is ~0 bytes (a sparse extent, not real data),
with the mtime set from the fixture.

The fixture reproduces ONLY the properties the reducer consumes.
For the avoidance of doubt:

- This fixture is **not a real chain checkpoint**.
- This fixture is **not a verified Cobaya save file**.
- This fixture is **not byte-identical** to the checkpoint it describes.
- This fixture is **not evidence of sampling convergence**.
- This fixture is **not evidence that any computation took place**.

## Cross-representation scope (§10) — what this package can and cannot exercise

The package exercises the **canonical reducer and its derived
record**: per-model gate/stage/checkpoint/evidence states, the
aggregate count, the programme state and stage, the C4 headline
string, the FW-M fork-gate text, the checkpoint cells, and the
evidence cells — the exact field set the harnesses' `rendered()`
comparison covers — plus `publication_gate()` (build Gate 0's
function). The v1/v2 control scenario additionally string-counts
five status strings in a FROZEN copy of the generated
`dashboard.html`.

The package does **not** exercise template consumption or surfaces:
it does not run sprint_gen.py's or build.py's page generation, does
not verify that the dashboard table, homepage band, page footers,
or digest as GENERATED HTML consume the record correctly, does not
cover `ai.html` (hand-maintained, no generator), structured data,
served bytes on either production host, or any browser rendering.
Object-internal agreement between fields of one derived record must
not be represented as full surface verification; surface-level
acceptance remains the separate dual-host/browser programme
(CG-DEV-002/004).

## CG-DESIGN-NEW-03 — census accounting (summary)

Full note: `census-accounting-note.md`. The six distinct quantities:
115 pages examined; **65 distinct affected pages**; 50 unaffected;
**66 CSV-recorded page-check combinations** (64 D1 + 1 A + 1 E);
**67 full-gate page-check combinations** (check C on index.html is
not in the per-page CSV schema — a documented schema limitation);
**74 diagnostic instances**. The register's corrected "65 pages"
and the 74 total stand.

## Excluded / private artefacts (§15)

Deliberately NOT in this package, by name:

- The live Stage C checkpoint bytes (`d3/checkpoints/
  stageC_lcdm_base.save`, ~535 MB, continuously rewritten) —
  represented by the metadata fixture above.
- The rest of `site-tools/` (the remaining generators, validators,
  and ship tooling are not published; only the three modules the
  C3/C4 reduction touches are included).
- The rest of the `site/` tree (only `data.json` and
  `dashboard.html` are included, as control inputs).
- The rest of the `d3/` tree (training sets, emulator caches, chain
  logs, scout artefacts) — only the two gate artefacts the reducer
  consumes are included.
- The synthetic scenario trees (`trees/`, `trees2/` from the staging
  area): the harnesses rebuild them deterministically at run time
  inside the execution directory, so they are generated files, not
  package inputs.
- `MANIFEST.md` and `manifest.json` carry no hash of themselves
  (see MANIFEST.md for the convention).

## Portability verification

Verified by the packager (Dec 20, 2026; results in the final
verification runs recorded with the package's publication):

1. Foreign working directory: `cd /tmp && python3 <package>/
   run_package.py` — PASS, exit 0.
2. Working directory whose path contains spaces, with the execution
   directory also under a spaced path — PASS, exit 0.
3. Default invocation from inside the package directory — PASS,
   exit 0.

Each run: manifest integrity verified first; status record exact;
v1 17/18 + documented S7 divergence; v2 48/48 byte-equal.
