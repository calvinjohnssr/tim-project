# Bounded jobs — how this folder works

Small, self-contained verification jobs that run on GitHub Actions,
mirroring the pattern of the independent ChatGPT research repo (one
bounded objective per run; a result is a file in this repo, or it
didn't happen). Bulk computation — D3's CLASS training generation —
does **not** live here; it stays on the project machine's chain. This
workflow is for checks that finish in minutes and whose entire output
fits in a commit.

## Layout

- `<job>.py` — a job script. Contract: it is called as
  `python3 <job>.py <output_dir>` and writes its results into
  `<output_dir>` (a `results.json` and a human-readable `summary.txt`
  by convention). It must run identically on a laptop and on the
  runner: Python 3.11, numpy/scipy; anything heavier (e.g. `classy`)
  must be optional inside the script, with the fallback recorded in
  its output.
- `run_job.py` — the dispatcher. With no arguments it runs the job
  named by the newest `*.request` file in this folder; with
  `--job <name>` it runs that job directly.
- `<YYYY-MM-DD>-<job>.request` — a request file. First non-comment
  line is the job's script stem. **Pushing a request file to `main`
  is what triggers a run**: our API token can push files but cannot
  call `workflow_dispatch`, so the request file is the trigger.
- `../results/<job>/<YYYY-MM-DD>/` — where results land. The workflow
  commits them back to `main` (bot commit) and also uploads them as a
  run artifact.

## The workflow

`.github/workflows/bounded-jobs.yml` (repo root) triggers on
(a) `workflow_dispatch` with a `job` choice (for a human with repo
access), or (b) a push to `main` touching `code/jobs/*.request`.
It installs numpy/scipy (and tries `classy`, non-fatally — jobs that
can use it record when they fall back), runs the dispatcher, commits
any new files under `code/results/` back to `main`, and uploads the
results as an artifact. Result commits touch only `code/results/**`,
which is outside the trigger path — no self-triggering loop.

**Status (Dec 18, 2026): prepared, not yet enabled.** The project's
fine-grained API token carries Contents + Metadata permissions only,
and GitHub refuses workflow-file creation from such a token on every
route (git-trees and contents APIs both answer 403 "Resource not
accessible by personal access token" — measured, not assumed). The
canonical workflow file is therefore held outside the site tree at
`~/workspace/tim-project/github-workflows/bounded-jobs.yml` on the
project machine (keeping it in the tree would break every
`push-site` at tree creation). To enable, either:

1. add the **Workflows: Read and write** permission to the
   "Muse tim-project" fine-grained token (GitHub → Settings →
   Developer settings → Personal access tokens), then copy the file
   to `site/.github/workflows/` and `push-site`; or
2. create `.github/workflows/bounded-jobs.yml` once through the
   GitHub web UI with the stashed file's contents.

Then push a fresh `*.request` file to trigger the first run. The
first job (`p3_sigma8`) has already been run and verified locally;
its Actions run is the remaining step, as a local-vs-runner
cross-check of a settled result.

## Adding a job

1. Write `code/jobs/<name>.py` to the contract above. Test it locally
   first; file the local result in the project record.
2. Add `<name>` to the `job` choice list in the workflow file.
3. Index it in the table below.
4. Trigger it with a request file; read the committed result, not the
   run page, as the record.

## Jobs

| Job | What it verifies | First run |
|---|---|---|
| `p3_sigma8` | Cross-walk P3: MF-1's σ₈ — the filed single-scale proxy (0.789) vs a top-hat window integral of the linear P(k) with MF-1's own k-dependent growth (challenge value 0.725) | Dec 18, 2026 |

## Operational warning

`gh.py push-site` (the site publisher) rebuilds the repo tree from
the local site folder. **Before any push-site, sync `code/results/`
from the repo into the local site folder**, or the bot-committed
results will be dropped from the tree by the next site push.
