#!/usr/bin/env python3
"""
Dispatcher for bounded jobs (see README.md in this folder).

Usage:
  python3 run_job.py                 -> run the job named by the NEWEST
                                        *.request file in this folder
  python3 run_job.py --job <name>    -> run code/jobs/<name>.py directly
                                        (the workflow_dispatch path)

The job script is called as:  python3 <name>.py <output_dir>
with output_dir = code/results/<name>/<YYYY-MM-DD>/ (UTC date).  The
job's stdout/stderr are captured to <output_dir>/run.log and a meta.json
(job, request file, host, python, exit code, UTC start/finish) is
written alongside whatever the job itself writes.  Exit code propagates.
"""
import datetime
import json
import os
import platform
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.normpath(os.path.join(HERE, "..", "results"))


def newest_request():
    reqs = sorted(f for f in os.listdir(HERE) if f.endswith(".request"))
    if not reqs:
        return None, None
    path = os.path.join(HERE, reqs[-1])
    with open(path) as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#"):
                return line, reqs[-1]
    return None, reqs[-1]


def main():
    if "--job" in sys.argv:
        job = sys.argv[sys.argv.index("--job") + 1]
        request = "(workflow_dispatch)"
    else:
        job, request = newest_request()
    if not job:
        print("run_job: no job named (no .request file found)")
        return 2
    script = os.path.join(HERE, f"{job}.py")
    if not os.path.exists(script):
        print(f"run_job: no such job script: {script}")
        return 2
    date = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
    outdir = os.path.join(RESULTS, job, date)
    os.makedirs(outdir, exist_ok=True)
    started = datetime.datetime.now(datetime.timezone.utc)
    with open(os.path.join(outdir, "run.log"), "w") as log:
        proc = subprocess.run([sys.executable, script, outdir],
                              stdout=log, stderr=subprocess.STDOUT)
    finished = datetime.datetime.now(datetime.timezone.utc)
    meta = {"job": job, "request_file": request,
            "started_utc": started.isoformat(),
            "finished_utc": finished.isoformat(),
            "hostname": platform.node(),
            "python": platform.python_version(),
            "exit_code": proc.returncode}
    with open(os.path.join(outdir, "meta.json"), "w") as f:
        json.dump(meta, f, indent=1)
    print(f"run_job: {job} -> {outdir} (exit {proc.returncode})")
    return proc.returncode


if __name__ == "__main__":
    sys.exit(main())
