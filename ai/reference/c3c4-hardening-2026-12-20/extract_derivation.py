#!/usr/bin/env python3
"""Extract the C3/C4 derivation block from production sprint_gen.py
(lines 485-538: d3st assignment through the c4_txt composition) and
wrap it as derive(root, d3st) in derivation.py.

Only three mechanical substitutions are applied to the copied text:
  * the module global ROOT          -> the derive() parameter `root`
  * `d3st = data["d3_status"]`      -> `d3st = d3st_in` (the argument)
  * a return statement is appended collecting the block's outputs.
Everything else is byte-identical to production, which fidelity_check()
below proves by re-deriving the block from the generated file and
diffing it against the original slice after the same substitutions.
"""
import re

SRC = "/home/hatch/workspace/tim-project/site-tools/sprint_gen.py"
OUT = "/home/hatch/workspace/tim-project/site-staging/c3c4-tests/derivation.py"
FIRST, LAST = 485, 538  # 1-indexed, inclusive

HEADER = '''#!/usr/bin/env python3
"""VERBATIM COPY of the C3/C4 D3-status derivation block from
site-tools/sprint_gen.py (round2(), lines 485-538 as shipped in the
generator-repairs pass, Dec 20, 2026), extracted mechanically by
extract_derivation.py. DO NOT EDIT BY HAND -- regenerate instead.

Substitutions vs production (the only ones): the module global ROOT
becomes the derive() parameter `root`; `data["d3_status"]` becomes the
`d3st_in` argument; a return dict is appended. load_json is copied
verbatim from sprint_gen.py line 69-70.
"""
import json
import math
import os
from datetime import datetime, timezone


def load_json(path):
    return json.load(open(path, encoding="utf-8"))


def derive(root, d3st_in):
    """Run the copied derivation block against the artifact tree at
    `root` (which must contain d3/results/ and d3/checkpoints/) with
    the given d3_status dict. Returns the block's rendered outputs."""
'''

RETURN = '''
    return {
        "labels": {key: stage_label(key) for key, _ in d3_models},
        "gated_lbls": gated_lbls,
        "gated_count": len(gated_lbls),
        "running_lbl": running_lbl,
        "c4_txt": c4_txt,
        "fwm_gate": fwm_gate,
        "ck_cells": {key: ck_cell(key, "<absent>") for key, _ in d3_models},
    }
'''


def build():
    lines = open(SRC, encoding="utf-8").read().splitlines(keepends=True)
    block = "".join(lines[FIRST - 1:LAST])
    assert block.lstrip().startswith('d3st = data["d3_status"]'), block[:80]
    assert "models gated; " in block
    block = block.replace('d3st = data["d3_status"]', "d3st = d3st_in")
    block = re.sub(r"\bROOT\b", "root", block)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(HEADER)
        f.write(block)
        f.write(RETURN)
    return block


def fidelity_check(block):
    """Re-read derivation.py, strip the wrapper, and confirm the body
    matches the production slice after the same substitutions."""
    gen = open(OUT, encoding="utf-8").read()
    body = gen[len(HEADER):-len(RETURN)]
    assert body == block, "generated body differs from substituted slice"
    # and the unsubstituted original must differ only at the known spots
    lines = open(SRC, encoding="utf-8").read().splitlines(keepends=True)
    orig = "".join(lines[FIRST - 1:LAST])
    diff = [(a, b) for a, b in zip(orig.splitlines(), block.splitlines())
            if a != b]
    print(f"fidelity: body identical after substitutions; "
          f"{len(diff)} line(s) differ from raw production slice:")
    for a, b in diff:
        print(f"  prod: {a.strip()}")
        print(f"  copy: {b.strip()}")


if __name__ == "__main__":
    fidelity_check(build())
    print(f"wrote {OUT}")
