#!/usr/bin/env python3
"""Adapter for the REPAIRED C3/C4 derivation: the production canonical
reduction in site-tools/d3_status.py (S-4/S-5/S-6, Dec 20, 2026).

Exposes derive2(root, d3st) with the same rendered-output shape the
original harness asserted (labels / gated count / C4 headline / FW-M
fork-gate text / checkpoint cells), plus the full record, so the v2
suite can compare expected vs historical-observed vs repaired-observed.
Production code is imported, never copied — what the suite tests is
what ships.
"""
import os
import sys

sys.path.insert(0, "/home/hatch/workspace/tim-project/site-tools")
import d3_status  # noqa: E402


def derive2(root, d3st):
    rec = d3_status.reduce_status(root, d3st)
    m = rec["models"]
    return {
        "record": rec,
        "labels": {k: m[k]["stage_label"] for k, _ in d3_status.MODELS},
        "gated_lbls": rec["aggregate"]["gated_labels"],
        "gated_count": rec["aggregate"]["gated_count"],
        "running_lbl": rec["programme"]["running_label"],
        "c4_txt": rec["programme"]["headline"],
        "fwm_gate": rec["fwm_fork_gates"]["text"],
        "ck_cells": {k: (m[k]["checkpoint"]["cell"] or "<absent>")
                     for k, _ in d3_status.MODELS},
        "evidence_cells": {k: m[k]["evidence"]["cell"]
                           for k, _ in d3_status.MODELS},
        "evidence_states": {k: m[k]["evidence"]["state"]
                            for k, _ in d3_status.MODELS},
        "gate_dispositions": {k: m[k]["gate_disposition"]
                              for k, _ in d3_status.MODELS},
        "stage_display": rec["programme"]["stage_display"],
        "programme_state": rec["programme"]["state"],
        "blockers": rec["publication_blockers"],
        "violations": rec["consistency_violations"],
        "diagnostics": rec["diagnostics"],
    }


def rendered(out):
    """The cross-representation comparable subset (excludes diagnostics,
    which legitimately differ when narrative cross-checks fire)."""
    return {k: out[k] for k in ("labels", "gated_lbls", "gated_count",
                                "running_lbl", "c4_txt", "fwm_gate",
                                "ck_cells", "evidence_cells",
                                "stage_display", "programme_state")}
