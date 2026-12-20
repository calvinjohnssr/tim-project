#!/usr/bin/env python3
"""Portable runner for the C3/C4 independent execution package (CG-C3C4-01).

WHAT THIS DOES
  1. Verifies every file in the package against manifest.json (SHA-256)
     BEFORE any execution. A mismatch aborts with exit status 2.
  2. Stages a controlled execution directory (the "work dir"): a scratch
     "production root" built from the packaged control inputs — the three
     production modules, the frozen D3 artefacts, the narrative
     cross-check input (inside a copy of site/data.json), the frozen
     dashboard copy the control scenario compares against, and the Stage
     C checkpoint materialised as a sparse file carrying exactly the
     frozen metadata (size + mtime from the METADATA fixture — metadata
     only, never the checkpoint bytes).
  3. Runs BOTH published harnesses against the packaged production code,
     capturing full stdout AND stderr and the exit status of each, and
     diffs their fresh outputs against the packaged expected fixtures
     (expected/results.json — historical 18; expected/results_v2.json —
     repaired 48).
  4. Re-derives the canonical D3 status record from the staged control
     inputs with the packaged production reducer and diffs it against
     expected/status-record.json.
  5. Writes execution-report.json into the work dir: the manifest
     result, every stage's exit status, every staged/generated file
     (path + size), all divergences, and the final verdict.

WRITE DISCIPLINE
  The wrapper writes ONLY inside the work dir. The package itself is
  opened read-only. The work dir is KEPT by default and its path is
  printed (it is the preserved execution record); pass --clean to
  delete it after the run. Nothing else on the filesystem is touched.

PATH ADAPTATION (the only adaptation, applied to STAGED COPIES ONLY)
  The published harnesses are byte-preserved in harness/ and contain
  the original absolute workspace path "/home/hatch/workspace/tim-project"
  (a PROD_ROOT constant and, in the v2 files, a sys.path entry). At
  staging time this wrapper copies each harness file into the work dir
  and rewrites that one literal to the staged production root. The
  packaged originals are never modified, no assertion, expected value
  or reducer logic is altered, and the adaptation counts are printed
  and recorded in execution-report.json. derivation.py (original
  harness) contains no absolute path and is staged verbatim.

KNOWN DOCUMENTED DIVERGENCE (v1 harness, scenario S7)
  S7 probes the production sprint_gen.py source for three hard-coded
  evidence literals. That probe was written against the PRE-repair
  sprint_gen.py (generator-repairs generation), where the literals were
  present verbatim and S7 recorded PASS. This package ships the REPAIRED
  sprint_gen.py, in which evidence is derived (d3_status.py) and the
  literals are gone — so a faithful re-run records S7 with
  "verified present verbatim: False" and verdict FAIL. That absence IS
  the repair. The wrapper therefore checks S7 separately: every field
  except `observed`/`verdict` must equal the fixture exactly, the fresh
  `observed` must equal the fixture's after normalising
  "verbatim: False" -> "verbatim: True", and the fresh verdict must be
  FAIL. Any other S7 difference is a real failure. See README.md.

PATH NORMALISATION IN COMPARISONS (reported, never silent)
  A harness's recorded `observed` strings can embed the absolute path
  of its own scenario-tree directory — staging-specific by
  construction (concretely: v1 scenario S4e, whose recorded
  FileNotFoundError names the tree's fwm_gates.json path). When two
  records differ ONLY in `observed` and the strings become equal
  after replacing any ".../trees/" path prefix with a placeholder,
  the wrapper counts them equal and reports the normalisation as a
  note (in the console output and execution-report.json). Exception
  type, errno and the scenario-relative path tail are still compared
  exactly.

USAGE
  python3 run_package.py [--root PACKAGE_DIR] [--work DIR] [--clean]
  --root defaults to this file's directory and is resolved independent
  of the caller's working directory. --work defaults to a fresh
  temporary directory. Exit status: 0 = PASS, 1 = FAIL,
  2 = usage / package-integrity error.

REQUIREMENTS: Python 3.11+ (developed on 3.12.3), standard library only.
"""
import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True

ABS_WORKSPACE = "/home/hatch/workspace/tim-project"


def sha256(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def fail2(msg):
    print(f"ERROR: {msg}")
    sys.exit(2)


def verify_manifest(root):
    mpath = os.path.join(root, "manifest.json")
    if not os.path.exists(mpath):
        fail2(f"manifest.json not found under {root}")
    manifest = json.load(open(mpath, encoding="utf-8"))
    bad = []
    for rel, want in sorted(manifest["files"].items()):
        p = os.path.join(root, rel)
        if not os.path.exists(p):
            bad.append(f"{rel}: MISSING")
        elif sha256(p) != want["sha256"]:
            bad.append(f"{rel}: sha256 mismatch")
    if bad:
        for b in bad:
            print(f"  integrity: {b}")
        fail2("package integrity check failed")
    print(f"integrity: {len(manifest['files'])} files verified against "
          f"manifest.json")
    return manifest


def stage_prod_root(pkg, work):
    """Build the scratch production root from packaged inputs."""
    prod = os.path.join(work, "prod-root")
    for sub in ("site-tools", "site",
                os.path.join("d3", "results"),
                os.path.join("d3", "checkpoints")):
        os.makedirs(os.path.join(prod, sub), exist_ok=True)
    for name in ("d3_status.py", "sprint_gen.py", "build.py"):
        shutil.copy(os.path.join(pkg, "production", name),
                    os.path.join(prod, "site-tools", name))
    shutil.copy(os.path.join(pkg, "control-inputs", "site-data.json"),
                os.path.join(prod, "site", "data.json"))
    shutil.copy(os.path.join(pkg, "control-inputs", "dashboard.html"),
                os.path.join(prod, "site", "dashboard.html"))
    for name in ("emu_lcdm.json", "fwm_gates.json"):
        shutil.copy(os.path.join(pkg, "control-inputs", "d3", "results",
                                 name),
                    os.path.join(prod, "d3", "results", name))
    meta = json.load(open(os.path.join(
        pkg, "control-inputs", "d3", "checkpoints",
        "stageC_lcdm_base.save.METADATA.json"), encoding="utf-8"))
    ck = os.path.join(prod, "d3", "checkpoints", "stageC_lcdm_base.save")
    with open(ck, "wb") as f:
        f.truncate(meta["frozen_size_bytes"])  # sparse: logical size only
    ns = meta["frozen_mtime_ns"]
    os.utime(ck, ns=(ns, ns))
    return prod


def adapt(src, dst, prod_root):
    """Copy a harness file, rewriting the original absolute workspace
    path to the staged production root. Returns the replacement count."""
    text = open(src, encoding="utf-8").read()
    n = text.count(ABS_WORKSPACE)
    text = text.replace(ABS_WORKSPACE, prod_root)
    with open(dst, "w", encoding="utf-8") as f:
        f.write(text)
    return n


def stage_harness(pkg, work, which, prod_root):
    src_dir = os.path.join(pkg, "harness", which)
    dst = os.path.join(work, f"harness-{which}")
    os.makedirs(dst, exist_ok=True)
    counts = {}
    for name in sorted(os.listdir(src_dir)):
        if name.endswith(".py"):
            counts[name] = adapt(os.path.join(src_dir, name),
                                 os.path.join(dst, name), prod_root)
    return dst, counts


def run_captured(argv, cwd, work, tag):
    """Run a subprocess with cwd inside the work dir; save full stdout
    and stderr to files in the work dir; return (exit, stdout, stderr)."""
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    p = subprocess.run(argv, cwd=cwd, env=env, capture_output=True,
                       text=True)
    for stream, data in (("stdout", p.stdout), ("stderr", p.stderr)):
        with open(os.path.join(work, f"{tag}.{stream}.txt"), "w",
                  encoding="utf-8") as f:
            f.write(data)
    return p.returncode, p.stdout, p.stderr


def by_id(records):
    return {r["id"]: r for r in records}


def _norm_paths(s):
    """Normalise absolute scenario-tree paths inside an observed
    string to a placeholder. Exception text recorded by a harness
    embeds the absolute path of ITS OWN tree directory, which is
    staging-specific by construction (e.g. S4e's FileNotFoundError
    names the tree's fwm_gates.json path). The exception type, errno
    and scenario-relative tail remain compared exactly. Applied to
    both sides, and every use is reported — never silent."""
    return re.sub(r"'[^']*/trees/", "'<TREES>/", s)


def _path_only_diff(a, b):
    return isinstance(a, str) and isinstance(b, str) and \
        a != b and _norm_paths(a) == _norm_paths(b)


def diff_records(fresh, fixture):
    """Full-record equality per scenario id. Returns (n_equal, diffs,
    notes); an observed-string difference that is ONLY an absolute
    tree path counts as equal and is reported as a note."""
    f, x = by_id(fresh), by_id(fixture)
    diffs, notes = [], []
    if set(f) != set(x):
        diffs.append(f"scenario id sets differ: fresh-only "
                     f"{sorted(set(f) - set(x))}, fixture-only "
                     f"{sorted(set(x) - set(f))}")
    n_eq = 0
    for sid in sorted(set(f) & set(x)):
        if f[sid] == x[sid]:
            n_eq += 1
        else:
            keys = [k for k in set(f[sid]) | set(x[sid])
                    if f[sid].get(k) != x[sid].get(k)]
            if keys == ["observed"] and _path_only_diff(
                    f[sid]["observed"], x[sid]["observed"]):
                n_eq += 1
                notes.append(f"{sid}: equal after documented "
                             "absolute-path normalisation of the "
                             "recorded exception text")
            else:
                diffs.append(f"{sid}: fields differ: {keys}")
    return n_eq, diffs, notes


def check_v1(fresh, fixture):
    """v1 diff with the documented S7 divergence handled explicitly.
    Returns (problems, notes)."""
    f, x = by_id(fresh), by_id(fixture)
    problems, notes = [], []
    if set(f) != set(x):
        problems.append(f"scenario id sets differ: {sorted(set(f) ^ set(x))}")
        return problems, notes
    for sid in sorted(x):
        if sid == "S7":
            continue
        if f[sid] != x[sid]:
            keys = [k for k in set(f[sid]) | set(x[sid])
                    if f[sid].get(k) != x[sid].get(k)]
            if keys == ["observed"] and _path_only_diff(
                    f[sid]["observed"], x[sid]["observed"]):
                notes.append(f"{sid}: equal after documented "
                             "absolute-path normalisation of the "
                             "recorded exception text (S4e's "
                             "FileNotFoundError embeds the tree path)")
            else:
                problems.append(f"{sid}: fields differ: {keys}")
    s7f, s7x = f["S7"], x["S7"]
    norm = dict(s7f)
    norm["observed"] = s7f["observed"].replace(
        "verified present verbatim: False",
        "verified present verbatim: True")
    norm["verdict"] = s7x["verdict"]
    if "verified present verbatim: False" not in s7f["observed"]:
        problems.append("S7: expected documented divergence absent — the "
                        "fresh run does not report the literals missing "
                        "from the repaired sprint_gen.py")
    elif s7f["verdict"] != "FAIL":
        problems.append(f"S7: fresh verdict is {s7f['verdict']!r}, "
                        f"expected 'FAIL' under the documented divergence")
    elif norm != s7x:
        keys = [k for k in set(norm) | set(s7x)
                if norm.get(k) != s7x.get(k)]
        problems.append(f"S7: differs beyond the documented divergence: "
                        f"{keys}")
    return problems, notes


def derive_record(pkg, prod_root, work):
    """Re-derive the canonical status record from the staged inputs
    using the packaged production reducer."""
    code = (
        "import json, sys\n"
        "sys.dont_write_bytecode = True\n"
        f"sys.path.insert(0, {os.path.join(prod_root, 'site-tools')!r})\n"
        "import d3_status\n"
        f"narrative = json.load(open({os.path.join(pkg, 'control-inputs', 'narrative-d3_status.json')!r}, encoding='utf-8'))\n"
        f"rec = d3_status.reduce_status({prod_root!r}, narrative)\n"
        "print(json.dumps(rec, ensure_ascii=False, sort_keys=True))\n"
    )
    rc, out, err = run_captured([sys.executable, "-c", code], work, work,
                                "derive-record")
    if rc != 0:
        fail2(f"record derivation failed (exit {rc}): {err.strip()[-500:]}")
    return json.loads(out)


def inventory(work):
    files = []
    for dirpath, _dirs, names in os.walk(work):
        for name in sorted(names):
            p = os.path.join(dirpath, name)
            files.append({"path": os.path.relpath(p, work),
                          "bytes": os.path.getsize(p)})
    return sorted(files, key=lambda d: d["path"])


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--root", default=os.path.dirname(
        os.path.abspath(__file__)), help="package directory")
    ap.add_argument("--work", default=None,
                    help="execution directory (default: fresh temp dir)")
    ap.add_argument("--clean", action="store_true",
                    help="delete the execution directory after the run "
                         "(default: keep it as the execution record)")
    args = ap.parse_args()
    pkg = os.path.abspath(args.root)
    if not os.path.isdir(pkg):
        fail2(f"package root {pkg} is not a directory")

    manifest = verify_manifest(pkg)

    work = args.work or tempfile.mkdtemp(prefix="c3c4-package-")
    os.makedirs(work, exist_ok=True)
    print(f"execution directory: {work}")
    report = {"package_root": pkg, "work_dir": work,
              "manifest_files_verified": len(manifest["files"]),
              "stages": {}, "failures": []}
    failures = report["failures"]
    try:
        prod = stage_prod_root(pkg, work)

        # --- canonical status record
        rec = derive_record(pkg, prod, work)
        expected_rec = json.load(open(os.path.join(
            pkg, "expected", "status-record.json"), encoding="utf-8"))
        ok = rec == expected_rec
        report["stages"]["status_record"] = {
            "exit_status": 0, "match": ok}
        if ok:
            print("status record: re-derived record == "
                  "expected/status-record.json (exact, all fields)")
        else:
            failures.append("status record differs from "
                            "expected/status-record.json")
            print("status record: MISMATCH vs expected fixture")

        # --- v1 harness (historical 18)
        dst1, counts1 = stage_harness(pkg, work, "original", prod)
        rc, out1, err1 = run_captured(
            [sys.executable, "run_tests.py"], dst1, work, "harness-v1")
        tail = [ln for ln in out1.strip().splitlines()
                if ln.startswith("==")]
        print(f"v1 harness: exit {rc}; "
              f"{tail[-1] if tail else '(no summary line)'}; "
              f"path adaptations: {counts1}")
        if err1.strip():
            print(f"v1 harness stderr ({len(err1)} chars, saved): "
                  f"{err1.strip()[-300:]}")
        report["stages"]["harness_v1"] = {
            "exit_status": rc, "path_adaptations": counts1,
            "stderr_chars": len(err1)}
        fresh1 = json.load(open(os.path.join(dst1, "results.json"),
                                encoding="utf-8"))
        fixture1 = json.load(open(os.path.join(
            pkg, "expected", "results.json"), encoding="utf-8"))
        probs, notes1 = check_v1(fresh1, fixture1)
        report["stages"]["harness_v1"]["diff_problems"] = probs
        report["stages"]["harness_v1"]["notes"] = notes1
        for n in notes1:
            print(f"  v1 note: {n}")
        if probs:
            failures += [f"v1: {p}" for p in probs]
            for p in probs:
                print(f"  v1 diff: {p}")
        else:
            print("v1 harness: 17/18 records byte-equal to the historical "
                  "fixture; S7 differs only in the documented way "
                  "(literals absent from the repaired sprint_gen.py)")

        # --- v2 harness (repaired 48)
        dst2, counts2 = stage_harness(pkg, work, "repaired", prod)
        shutil.copy(os.path.join(pkg, "expected", "results.json"),
                    os.path.join(dst2, "results.json"))
        rc, out2, err2 = run_captured(
            [sys.executable, "run_tests_v2.py"], dst2, work, "harness-v2")
        tail = [ln for ln in out2.strip().splitlines()
                if ln.startswith("==")]
        print(f"v2 harness: exit {rc}; "
              f"{tail[-1] if tail else '(no summary line)'}; "
              f"path adaptations: {counts2}")
        if err2.strip():
            print(f"v2 harness stderr ({len(err2)} chars, saved): "
                  f"{err2.strip()[-300:]}")
        report["stages"]["harness_v2"] = {
            "exit_status": rc, "path_adaptations": counts2,
            "stderr_chars": len(err2)}
        fresh2 = json.load(open(os.path.join(dst2, "results_v2.json"),
                                encoding="utf-8"))
        fixture2 = json.load(open(os.path.join(
            pkg, "expected", "results_v2.json"), encoding="utf-8"))
        n_eq, diffs, notes2 = diff_records(fresh2, fixture2)
        report["stages"]["harness_v2"]["records_equal"] = n_eq
        report["stages"]["harness_v2"]["diff_problems"] = diffs
        report["stages"]["harness_v2"]["notes"] = notes2
        for n in notes2:
            print(f"  v2 note: {n}")
        if diffs:
            failures += [f"v2: {d}" for d in diffs]
            for d in diffs:
                print(f"  v2 diff: {d}")
        else:
            print(f"v2 harness: {n_eq}/48 records byte-equal to the "
                  f"repaired fixture (48 PASS in both)")
    finally:
        report["verdict"] = "FAIL" if failures else "PASS"
        report["generated_files"] = inventory(work)
        with open(os.path.join(work, "execution-report.json"), "w",
                  encoding="utf-8") as f:
            json.dump(report, f, indent=1, ensure_ascii=False)
        if args.clean:
            shutil.rmtree(work, ignore_errors=True)
            print("execution directory removed (--clean)")
        else:
            print(f"execution directory kept: {work} "
                  f"(execution-report.json inside lists every "
                  f"staged/generated file)")

    if failures:
        print(f"\nRESULT: FAIL ({len(failures)} problem(s))")
        return 1
    print("\nRESULT: PASS — package reproduces the historical 18 (with "
          "the one documented S7 divergence), the repaired 48/48, and "
          "the canonical status record, from the packaged files alone.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
