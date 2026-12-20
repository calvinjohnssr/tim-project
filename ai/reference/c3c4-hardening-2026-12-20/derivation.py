#!/usr/bin/env python3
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
    d3st = d3st_in
    d3_models = [("lcdm", "ΛCDM"), ("cpl", "CPL"), ("fwe", "FW-E"),
                 ("fwm", "FW-M"), ("mf1", "MF-1")]

    def emu_passed(key):
        p = os.path.join(root, "d3", "results", f"emu_{key}.json")
        return os.path.exists(p) and bool(load_json(p).get("gate", {}).get("passed"))

    def stagec_path(key):
        return os.path.join(root, "d3", "checkpoints", f"stageC_{key}_base.save")

    def stage_label(key):
        if os.path.exists(stagec_path(key)):
            return "Stage C — base sampling RUNNING"
        if emu_passed(key):
            return "Stage C — gated, sampling not yet running"
        lab = "Stage B — not yet gated"
        if key == "fwm":
            fg = load_json(os.path.join(root, "d3", "results", "fwm_gates.json"))
            if fg.get("fwm_route_open"):
                lab += " (route OPEN)"
        return lab

    def ck_cell(key, absent_txt):
        p = stagec_path(key)
        if os.path.exists(p):
            st = os.stat(p)
            when = datetime.fromtimestamp(st.st_mtime, timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
            return (f"stageC_{key}_base.save — {st.st_size:,} bytes, last written {when} "
                    f"(read from disk at page generation)")
        return absent_txt

    def sci_sup(x):
        e = int(math.floor(math.log10(abs(x))))
        m = x / 10 ** e
        sup = str(e).translate(str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹"))
        return f"{m:.2f}×10{sup}"

    _fg = load_json(os.path.join(root, "d3", "results", "fwm_gates.json"))
    if _fg["gate_i"]["passed"] and _fg["gate_ii"]["passed"]:
        fwm_gate = (f"Fork-extension gates PASSED: ε→0 recovery rel. RMS "
                    f"{sci_sup(_fg['gate_i']['rel_rms_tt_10_2000'])}; fiducial σ₈ "
                    f"{_fg['gate_ii']['sigma8_fork_fwM']:.4f} (fork) vs "
                    f"{_fg['gate_ii']['sigma8_D2_integrator_fwM']:.4f} (D2 integrator), "
                    f"{_fg['gate_ii']['rel_diff']:+.2%}")
    else:
        fwm_gate = "Fork-extension gates NOT passed — see d3/results/fwm_gates.json"

    gated_lbls = [lbl for key, lbl in d3_models if emu_passed(key)]
    running_lbl = next((lbl for key, lbl in d3_models
                        if os.path.exists(stagec_path(key))), "—")
    stage_name = d3st["stage"].split("—")[0].strip()
    c4_txt = (f"D3 full-Planck evidence {d3st['state']} — {stage_name}, {running_lbl} base; "
              f"{len(gated_lbls)} of {len(d3_models)} models gated; ")

    return {
        "labels": {key: stage_label(key) for key, _ in d3_models},
        "gated_lbls": gated_lbls,
        "gated_count": len(gated_lbls),
        "running_lbl": running_lbl,
        "c4_txt": c4_txt,
        "fwm_gate": fwm_gate,
        "ck_cells": {key: ck_cell(key, "<absent>") for key, _ in d3_models},
    }
