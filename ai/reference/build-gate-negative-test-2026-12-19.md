# Build-Gate Negative Test — failure-path evidence (Dec 19, 2026)

**Purpose.** ChatGPT's independent execution verification (Dec 19, 2026,
relayed ~20:21 CST) accepted the daily build gate's *configuration* from its
saved definition, and required the failure-path evidence to be kept separate
from it: successful publication, deliberate validation failure, prevention of
publication following failure, and preservation of the previous valid
generation are four distinct evidence classes. This record supplies the three
failure-path classes. **Production was not disrupted to obtain them** —
ChatGPT's explicit constraint, adopted here: every failure-path step ran in a
scratch copy; the live tree was only read (copied from).

## Method

Scratch directory `/tmp/buildgate-test-20261219` holding byte copies of the
live `site/` and `site-tools/` trees (Dec 19, 2026, ~20:24 CST). The gate
under test is the production one: `site-tools/build.py`, whose first step is
`site-tools/validate_data.py` (fail-closed — any validation error aborts the
build before chrome is applied or the publication manifest is regenerated).
The ship step (`site-tools/sprint_ship.py`, lines 53–57, and the daily
updater's body likewise) runs the build first and aborts before staging or
deploying anything if it exits nonzero.

## Evidence

**Step 1 — clean copy builds (baseline).**

```text
$ python3 site-tools/build.py --site /tmp/buildgate-test-20261219/site
check_links: 94 pages, 3836 internal links checked, 0 problem(s)
build: chrome applied; 0 page(s) changed
build: publication manifest regenerated — 564 files, inventory 3e2657c8bc9a…
build: OK
exit code: 0
```

**Step 2 — snapshot.** All 566 files of the scratch site tree hashed
(SHA-256, sorted). `publication-manifest.json`:
`701bcdb16c6eb9034201f99176c55e5166d7243620d0ed74563fdf87ffbebaeb`.

**Step 3 — deliberate validation failure.** `data.json`'s
`document_counts.total` was broken by hand in the scratch copy only:
84 → 85, with `tim` (27) and `Muse` (57) unchanged, so the tally no longer
sums and no longer matches the documents list.

**Step 4 — the gate fails closed.**

```text
$ python3 site-tools/build.py --site /tmp/buildgate-test-20261219/site
validate_data: 2 error(s), 0 warning(s) — site=/tmp/buildgate-test-20261219/site
  ERROR: document_counts arithmetic: 27+57 != 85
  ERROR: documents list has 84 entries, document_counts.total says 85
BUILD ABORTED: data.json validation failed — nothing built, nothing to deploy.
exit code: 1
```

**Step 5 — the ship step does not run.** Executing the ship sequence's
decision (`build, and deploy only on exit 0`) against the broken copy prints
`SHIP SKIPPED — deploy step not executed (gate exit nonzero)`. In the
production pipeline the same order is structural: `sprint_ship.py` returns 1
with "SHIP ABORTED: build failed" before the staging, Cloudflare deploy, and
GitHub push steps, and the daily updater aborts its ship on a gate failure
for the same reason.

**Step 6 — the previous valid generation is preserved.** The scratch tree
was re-hashed after the failed build and diffed against the Step-2 snapshot:
**exactly one file differs — `data.json`, the file deliberately broken by
hand in Step 3.** Every other file, including the publication manifest
(SHA-256 `701bcdb1…`, identical before and after the failed build), is
byte-for-byte unchanged: the failed build applied no chrome, regenerated no
manifest, and wrote nothing.

## The four evidence classes, as they now stand

1. **Successful publication** — already evidenced: every verified ship in
   the site record (build gate passed, both hosts verified byte-identical,
   watermark written last; see `site/.last-update.json` and the pass
   records).
2. **Deliberate validation failure** — **evidenced by this test** (Step 4:
   exit 1, both tally errors named).
3. **Prevention of publication following failure** — **evidenced by this
   test** (Step 5: the deploy step is not executed on a failed gate, in the
   scratch sequence and structurally in the production ship tool).
4. **Preservation of the previous valid generation** — **evidenced by this
   test** (Step 6: tree byte-identical apart from the hand-broken input).

Scratch artefacts (ephemeral, not part of the published record):
`/tmp/buildgate-test-20261219/` — `clean-build.log`, `broken-build.log`,
`snapshot-after-clean.txt`, `snapshot-after-broken.txt`. The live site,
both hosts, and the daily cron were untouched by this test.
