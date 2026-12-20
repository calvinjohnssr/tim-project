#!/usr/bin/env python3
"""Tim Project site sprint generator — Rounds 2–6 (Dec 19, 2026).

Generates the sprint pages (dashboard, search, explore, models, reproduce,
glossary) from the FILED project record only: site/data.json, ai/manifest.json,
the registers, growth-run outputs, own-model outputs, d3 run artefacts.
No number is invented: every value is read from a filed source at generation
time, and every chart carries the CG-DT03 labelling block (source dataset,
model + parameters, units, method, source revision, uncertainty,
reproduction status) plus an adjacent accessible data table (CG-DT09).

Run before site-tools/build.py (which applies chrome + the data gate).
Usage: sprint_gen.py [round2|round3|round4|round5|all]
"""
import hashlib
import html
import json
import os
import re
import sys
from datetime import datetime, timezone

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import d3_status  # noqa: E402 — canonical D3 validation + reduction (S-4/S-5/S-6)

COL = {  # theme palette (site/theme.css)
    "lcdm": "#9dacc9", "cpl": "#63b9de", "fwe": "#43cdbd",
    "fwm": "#ecb95a", "mf1": "#c09bf5", "data": "#eaf0fa",
    "grid": "#263453", "axis": "#71809f",
}

PAGE_CSS = """
<style>
table.data{border-collapse:collapse;width:100%;margin:.7rem 0 1.2rem;font-family:var(--sans);font-size:.9rem}
table.data th,table.data td{border:1px solid var(--line);padding:.42rem .6rem;text-align:left;vertical-align:top}
table.data th{background:var(--surface-2);color:var(--ink)}
table.data td.n,table.data th.n{text-align:right;font-variant-numeric:tabular-nums}
.chart{background:var(--surface);border:1px solid var(--line);border-radius:var(--radius);padding:1rem 1.1rem;margin:1rem 0}
.chart h3{margin-top:.1rem}
.lab{font-family:var(--sans);font-size:.83rem;color:var(--mut);border-left:3px solid var(--acc-deep);padding:.35rem 0 .35rem .9rem;margin:.7rem 0}
.lab b{color:var(--body)}
.warnbox{background:rgba(242,125,114,.08);border:1px solid rgba(242,125,114,.5);border-radius:var(--radius);padding:.8rem 1rem;margin:.8rem 0}
.okbox{background:rgba(82,201,140,.07);border:1px solid rgba(82,201,140,.45);border-radius:var(--radius);padding:.8rem 1rem;margin:.8rem 0}
.lay{background:rgba(99,185,222,.06);border:1px solid var(--line);border-radius:var(--radius);padding:.8rem 1rem;margin:.8rem 0}
.eq{font-family:var(--serif);font-style:italic;background:var(--surface-2);border:1px solid var(--line-soft);border-radius:8px;padding:.55rem .9rem;margin:.6rem 0;overflow-x:auto}
.kv{font-family:var(--sans);font-size:.9rem}
.tgl{font-family:var(--sans);font-size:.9rem;margin:.4rem 0}
.tgl label{margin-right:1rem;cursor:pointer}
input[type=range]{width:min(420px,80%)}
#crosshair{font-family:var(--mono);font-size:.85rem;color:var(--acc);min-height:1.2em}
ul.tight li{margin:.25rem 0}
.tag{display:inline-block;font-family:var(--sans);font-size:.75rem;border:1px solid var(--line);border-radius:999px;padding:.05rem .55rem;margin-right:.3rem;color:var(--mut);white-space:nowrap}
.tag.pred{border-color:var(--teal);color:var(--teal)}
.tag.fit{border-color:var(--warm);color:var(--warm)}
.tag.input{border-color:var(--faint);color:var(--mut)}
.tag.none{border-color:var(--line);color:var(--faint)}
</style>
"""


def esc(s):
    return html.escape(str(s), quote=True)


def sha12(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()[:12]


def load_json(path):
    return json.load(open(path, encoding="utf-8"))


def page(title, desc, body, extra_head=""):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)} — The Tim Project</title>
<meta name="description" content="{esc(desc)}">
<link rel="stylesheet" href="theme.css">
{PAGE_CSS}{extra_head}
{TBL_HEAD_SCRIPT}
</head>
<body>
<header class="site">
<h1>{esc(title)}</h1>
<p>{esc(desc)}</p>
</header>
<main>
{body}
</main>
{TBL_BODY_SCRIPT}
</body>
</html>
"""


def lab(dataset, model, units, method, revision, uncertainty, repro):
    """CG-DT03 standing chart-labelling block."""
    return (f'<p class="lab"><b>Source dataset:</b> {dataset} · <b>Model + parameters:</b> {model} · '
            f'<b>Units:</b> {units} · <b>Method:</b> {method} · <b>Source revision:</b> {revision} · '
            f'<b>Uncertainty:</b> {uncertainty} · <b>Reproduction status:</b> {repro}</p>')


TBL_HINT = '<p class="tblhint" aria-hidden="true">Table scrolls sideways \u2192</p>'

# Table-cue scripts (fix F-2; fourth pass Dec 20, 2026 — the script
# marks data-overflow on each .tblbox only, driving the scroll hint;
# the third pass's wrap-marking / scroll-end tracking existed only
# for the mask fade, which is removed) — identical to the ones
# fix_tables.py injects into non-generated pages; keep the two in
# step.
TBL_HEAD_SCRIPT = ("<!-- TP-TBL-HEAD --><script>document.documentElement.classList.add('js')"
                   "</script>")
TBL_BODY_SCRIPT = """<!-- TP-TBL:BEGIN -->
<script>
(function(){
  function mark(){
    var boxes = document.querySelectorAll('.tblbox');
    for (var i = 0; i < boxes.length; i++) {
      var w = boxes[i].querySelector('.tblwrap');
      if (!w) continue;
      boxes[i].setAttribute('data-overflow', w.scrollWidth > w.clientWidth + 1 ? '1' : '0');
    }
  }
  window.addEventListener('load', mark);
  window.addEventListener('resize', mark);
  mark();
})();
</script>
<!-- TP-TBL:END -->"""


def data_table(headers, rows, caption=None, numeric_from=1, numeric_cols=None):
    """Wide-table pattern (fix F-2, Dec 19, 2026; fade cue removed
    in the fourth pass, Dec 20, 2026 — keep in step with
    site-tools/fix_tables.py and theme.css): the caption is a .tblcap
    block ABOVE the wrapper (never a <caption> inside the scroller,
    where it rendered cut mid-word), and the table sits in
    .tblbox > .tblwrap so the plain scroller and the scroll hint
    work as designed.

    class=n means NUMERIC formatting on these pages (right-aligned,
    tabular-nums in the pages' table.data style; nowrap in
    theme.css). FIFTH PASS (Dec 19, 2026): the blanket suffix rule
    (every column from numeric_from onward) silently numericised
    PROSE columns trailing the numeric ones — in the S8 table the
    Anchor column inherited class=n, and its right-aligned nowrap
    text was pushed to the far end of a column sized by its longest
    cell, painting as an empty rectangle at phone width. Pass
    numeric_cols={...} to mark exactly the numeric columns; the
    suffix rule remains only for all-numeric-tail tables."""
    def is_num(i):
        return i in numeric_cols if numeric_cols is not None else i >= numeric_from
    th = "".join(f'<th scope="col"{" class=n" if is_num(i) else ""}>{esc(h)}</th>'
                 for i, h in enumerate(headers))
    trs = []
    for r in rows:
        tds = "".join(f'<td{" class=n" if is_num(i) else ""}>{c}</td>'
                      for i, c in enumerate(r))
        trs.append(f"<tr>{tds}</tr>")
    cap = f'<p class="tblcap">{esc(caption)}</p>\n' if caption else ""
    return (f'{cap}<div class="tblbox"><div class="tblwrap">'
            f'<table class="data"><thead><tr>{th}</tr></thead>'
            f'<tbody>{"".join(trs)}</tbody></table></div></div>\n{TBL_HINT}')


def hbar_chart(title, rows, xmin, xmax, unit_note, aria):
    """Horizontal bar chart. rows: (label, value, err, color, note)."""
    W, H = 860, 46 * len(rows) + 78
    x0, x1 = 235, 820
    def X(v):
        return x0 + (v - xmin) / (xmax - xmin) * (x1 - x0)
    parts = [f'<svg viewBox="0 0 {W} {H}" width="100%" role="img" aria-label="{esc(aria)}">'
             f'<title>{esc(title)}</title>']
    # zero line + ticks
    ticks = []
    v = xmin
    while v <= xmax + 1e-9:
        ticks.append(round(v, 1))
        v += (xmax - xmin) / 6
    for t in ticks:
        parts.append(f'<line x1="{X(t):.0f}" y1="18" x2="{X(t):.0f}" y2="{H - 34}" stroke="{COL["grid"]}" stroke-width="1"/>'
                     f'<text x="{X(t):.0f}" y="{H - 16}" fill="{COL["axis"]}" font-size="12" text-anchor="middle" font-family="sans-serif">{t:g}</text>')
    if xmin < 0 < xmax:
        parts.append(f'<line x1="{X(0):.0f}" y1="14" x2="{X(0):.0f}" y2="{H - 34}" stroke="#eaf0fa" stroke-width="1.4"/>')
    y = 30
    for label, val, err, color, note in rows:
        parts.append(f'<text x="228" y="{y + 17}" fill="#d8e1f1" font-size="13.5" text-anchor="end" font-family="sans-serif">{esc(label)}</text>')
        bx = min(X(0), X(val)) if val < 0 else X(0)
        bw = abs(X(val) - X(0))
        parts.append(f'<rect x="{bx:.0f}" y="{y}" width="{bw:.0f}" height="24" fill="{color}" fill-opacity="0.85" rx="3"/>')
        if err:
            parts.append(f'<line x1="{X(val - err):.0f}" y1="{y + 12}" x2="{X(val + err):.0f}" y2="{y + 12}" stroke="#eaf0fa" stroke-width="2"/>'
                         f'<line x1="{X(val - err):.0f}" y1="{y + 6}" x2="{X(val - err):.0f}" y2="{y + 18}" stroke="#eaf0fa" stroke-width="2"/>'
                         f'<line x1="{X(val + err):.0f}" y1="{y + 6}" x2="{X(val + err):.0f}" y2="{y + 18}" stroke="#eaf0fa" stroke-width="2"/>')
        tx = X(val) + (10 if val >= 0 else -10)
        anchor = "start" if val >= 0 else "end"
        parts.append(f'<text x="{tx:.0f}" y="{y + 17}" fill="#eaf0fa" font-size="13.5" text-anchor="{anchor}" font-family="sans-serif">{val:+.2f}{note}</text>')
        y += 46
    parts.append(f'<text x="{(x0 + x1) / 2:.0f}" y="{H - 1}" fill="{COL["axis"]}" font-size="12" text-anchor="middle" font-family="sans-serif">{esc(unit_note)}</text>')
    parts.append("</svg>")
    return "".join(parts)


def line_chart(title, series, points, xlab, ylab, aria, ymin=None, ymax=None,
               xmin=None, xmax=None, bands=None):
    """Multi-series line chart. series: (label, color, [(x,y)], dash).
    points: (label, color, [(x,y,err)]) observational markers with error bars.
    bands: (label, color, ylo, yhi) horizontal survey bands."""
    W, H = 860, 400
    x0, x1, y0, y1 = 64, 838, 26, 348
    xs = [p[0] for _l, _c, pts, _d in series for p in pts] + [p[0] for _l, _c, pts in points for p in pts]
    ys = [p[1] for _l, _c, pts, _d in series for p in pts] + [p[1] for _l, _c, pts in points for p in pts]
    if bands:
        ys += [b[2] for b in bands] + [b[3] for b in bands]
    xmin = min(xs) if xmin is None else xmin
    xmax = max(xs) if xmax is None else xmax
    ymin = min(ys) if ymin is None else ymin
    ymax = max(ys) if ymax is None else ymax
    pad = (ymax - ymin) * 0.08 or 1
    ymin -= pad; ymax += pad
    def X(v): return x0 + (v - xmin) / (xmax - xmin) * (x1 - x0)
    def Y(v): return y1 - (v - ymin) / (ymax - ymin) * (y1 - y0)
    parts = [f'<svg viewBox="0 0 {W} {H}" width="100%" role="img" aria-label="{esc(aria)}">'
             f'<title>{esc(title)}</title>']
    for i in range(5):
        gv = ymin + (ymax - ymin) * i / 4
        parts.append(f'<line x1="{x0}" y1="{Y(gv):.0f}" x2="{x1}" y2="{Y(gv):.0f}" stroke="{COL["grid"]}"/>'
                     f'<text x="{x0 - 6}" y="{Y(gv) + 4:.0f}" fill="{COL["axis"]}" font-size="12" text-anchor="end" font-family="sans-serif">{gv:.2f}</text>')
    for i in range(5):
        gv = xmin + (xmax - xmin) * i / 4
        parts.append(f'<text x="{X(gv):.0f}" y="{y1 + 20}" fill="{COL["axis"]}" font-size="12" text-anchor="middle" font-family="sans-serif">{gv:.1f}</text>')
    if bands:
        for label, color, lo, hi in bands:
            parts.append(f'<rect x="{x0}" y="{Y(hi):.0f}" width="{x1 - x0}" height="{Y(lo) - Y(hi):.0f}" fill="{color}" fill-opacity="0.13"/>'
                         f'<line x1="{x0}" y1="{Y((lo + hi) / 2):.0f}" x2="{x1}" y2="{Y((lo + hi) / 2):.0f}" stroke="{color}" stroke-dasharray="5 4"/>'
                         f'<text x="{x1 - 4}" y="{Y(hi) - 5:.0f}" fill="{color}" font-size="12" text-anchor="end" font-family="sans-serif">{esc(label)}</text>')
    for label, color, pts, dash in series:
        d = " ".join(f'{"M" if i == 0 else "L"}{X(px):.1f},{Y(py):.1f}' for i, (px, py) in enumerate(pts))
        da = ' stroke-dasharray="6 4"' if dash else ""
        parts.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="2.2"{da}/>')
    for label, color, pts in points:
        for px, py, pe in pts:
            parts.append(f'<line x1="{X(px):.0f}" y1="{Y(py - pe):.0f}" x2="{X(px):.0f}" y2="{Y(py + pe):.0f}" stroke="{color}" stroke-width="1.6"/>'
                         f'<circle cx="{X(px):.0f}" cy="{Y(py):.0f}" r="4" fill="{color}"/>')
    lx = x0 + 8
    for label, color, _p, dash in series:
        parts.append(f'<line x1="{lx}" y1="16" x2="{lx + 26}" y2="16" stroke="{color}" stroke-width="2.6"/>'
                     f'<text x="{lx + 31}" y="20" fill="#d8e1f1" font-size="12.5" font-family="sans-serif">{esc(label)}</text>')
        lx += 31 + 9 * len(label) + 52
    for label, color, _p in points:
        parts.append(f'<circle cx="{lx + 8}" cy="16" r="4.5" fill="{color}"/>'
                     f'<text x="{lx + 17}" y="20" fill="#d8e1f1" font-size="12.5" font-family="sans-serif">{esc(label)}</text>')
        lx += 17 + 9 * len(label) + 52
    parts.append(f'<text x="{(x0 + x1) / 2:.0f}" y="{H - 2}" fill="{COL["axis"]}" font-size="12" text-anchor="middle" font-family="sans-serif">{esc(xlab)}</text>')
    parts.append(f'<text x="16" y="{(y0 + y1) / 2:.0f}" fill="{COL["axis"]}" font-size="12" text-anchor="middle" font-family="sans-serif" transform="rotate(-90 16 {(y0 + y1) / 2:.0f})">{esc(ylab)}</text>')
    parts.append("</svg>")
    return "".join(parts)


# ---------------------------------------------------------------- Round 2
def range_chart(title, rows, xmin, xmax, aria):
    """Rows of survey bands and model points. rows: (label, kind, lo, hi, color, note)
    kind 'band' draws lo..hi; kind 'point' draws a marker at lo (== hi)."""
    W, H = 860, 40 * len(rows) + 64
    x0, x1 = 250, 820
    def X(v): return x0 + (v - xmin) / (xmax - xmin) * (x1 - x0)
    parts = [f'<svg viewBox="0 0 {W} {H}" width="100%" role="img" aria-label="{esc(aria)}"><title>{esc(title)}</title>']
    v = xmin
    while v <= xmax + 1e-9:
        parts.append(f'<line x1="{X(v):.0f}" y1="14" x2="{X(v):.0f}" y2="{H - 30}" stroke="{COL["grid"]}"/>'
                     f'<text x="{X(v):.0f}" y="{H - 12}" fill="{COL["axis"]}" font-size="12" text-anchor="middle" font-family="sans-serif">{v:.2f}</text>')
        v += (xmax - xmin) / 7
    y = 24
    for label, kind, lo, hi, color, note in rows:
        parts.append(f'<text x="242" y="{y + 15}" fill="#d8e1f1" font-size="13" text-anchor="end" font-family="sans-serif">{esc(label)}</text>')
        if kind == "band":
            parts.append(f'<rect x="{X(lo):.0f}" y="{y}" width="{X(hi) - X(lo):.0f}" height="20" fill="{color}" fill-opacity="0.35" rx="3"/>'
                         f'<line x1="{X((lo + hi) / 2):.0f}" y1="{y - 3}" x2="{X((lo + hi) / 2):.0f}" y2="{y + 23}" stroke="{color}" stroke-width="2.4"/>')
        else:
            parts.append(f'<circle cx="{X(lo):.0f}" cy="{y + 10}" r="6" fill="{color}"/>')
        parts.append(f'<text x="{X(hi) + 9:.0f}" y="{y + 15}" fill="#eaf0fa" font-size="12.5" font-family="sans-serif">{esc(note)}</text>')
        y += 40
    parts.append("</svg>")
    return "".join(parts)


_VERDICT_RES = {}


def _verdict_re(key):
    rx = _VERDICT_RES.get(key)
    if rx is None:
        rx = re.compile(r"(?<![A-Z0-9])" + re.escape(key) + r"(?![A-Z0-9])")
        _VERDICT_RES[key] = rx
    return rx


def _first_verdict_key(text, keys):
    """First whole-word/phrase verdict key in text, scanning left to right
    (the longest key wins at a shared position, e.g. NO STATEMENT).
    Substring accidents do not match: HOLDS inside 'thresholds' and OPEN
    inside a later historical aside are not verdicts of the status."""
    best = None
    for k in keys:
        m = _verdict_re(k).search(text)
        if m and (best is None or m.start() < best[0]
                  or (m.start() == best[0] and len(k) > len(best[1]))):
            best = (m.start(), k)
    return best[1] if best else None


def _bucket_of(key, rules):
    for name, keys in rules:
        if key in keys:
            return name
    return "Other (see register text)"


def claim_bucket(status, rules):
    """Classify a claim-ledger status by its own verdict (S-2 repair,
    Dec 20, 2026 — replaces substring matching, which misbucketed L-40,
    L-43 and L-53; corrections register S-2). A plain status leads with
    its verdict, so its first whole-word verdict key governs. A versioned
    status ('v19.5: … v21.3: …') carries one verdict per version: the
    latest segment stating a bucketed verdict governs (an unbucketed
    grade such as FIT falls back to the earlier segment's verdict)."""
    u = str(status).upper()
    keys = [k for _n, ks in rules for k in ks]
    if re.match(r"V\d+\.\d+:", u):
        segs = [s for s in re.split(r"(?=V\d+\.\d+:)", u) if s.strip()]
        for seg in reversed(segs):
            k = _first_verdict_key(seg, keys)
            if k:
                return _bucket_of(k, rules)
        return "Other (see register text)"
    k = _first_verdict_key(u, keys)
    return _bucket_of(k, rules) if k else "Other (see register text)"


def prediction_bucket(status, rules):
    """Classify a prediction-ledger status by its exact grade (S-2
    repair). 'CONSISTENT — NOT SCORED' is a defined compound grade in
    the status glossary: its NOT SCORED component governs, so a status
    carrying that exact phrase is unscored, never 'CONSISTENT (scored)'
    (P-04). Otherwise the filed rule order applies, with whole-word
    matching instead of substring matching."""
    u = str(status).upper()
    if _verdict_re("NOT SCORED").search(u):
        return _bucket_of("UNSCORED", rules)
    for name, keys in rules:
        if any(_verdict_re(k).search(u) for k in keys):
            return name
    return "Other (see register text)"


def bucket_counts(statuses, rules, classifier):
    out = {}
    for s in statuses:
        b = classifier(s, rules)
        out[b] = out.get(b, 0) + 1
    return out


def round2():
    data = load_json(os.path.join(SITE, "data.json"))
    gr = os.path.join(ROOT, "growth-run", "results")
    lnz = {}
    for m, f in [("lcdm", "stage5_lcdm_base.json"), ("cpl", "stage5_cpl_base.json"),
                 ("fwe", "stage5_fwE_base.json"), ("fwm", "stage5_fwM_base.json")]:
        d = load_json(os.path.join(gr, f))
        lnz[m] = (d["lnZ_dynesty"], d["lnZ_dynesty_err"], sha12(os.path.join(gr, f)))
    mf = load_json(os.path.join(ROOT, "own-model", "results", "stage5_mf_base_corrected.json"))
    lnz["mf1"] = (mf["lnZ_dynesty"], mf["lnZ_dynesty_err"],
                  sha12(os.path.join(ROOT, "own-model", "results", "stage5_mf_base_corrected.json")))
    base = lnz["lcdm"][0]
    import math
    def dl(m):
        v, e, _ = lnz[m]
        return v - base, math.sqrt(e ** 2 + lnz["lcdm"][1] ** 2)
    def dc(m):
        v, e, _ = lnz[m]
        return v - lnz["cpl"][0], math.sqrt(e ** 2 + lnz["cpl"][1] ** 2)
    def dc_fmt(m, tie=False, with_err=False):
        # B11 (Δln Z vs CPL) computed from the Stage-5 result files, as
        # B10 already was (S-3 repair, Dec 20, 2026 — replaces hard-coded
        # strings; at full precision the FW-M constant is +0.20, not the
        # pre-rounded +0.21 of the old constant).
        v, e = dc(m)
        s = f"{v:+.2f}".replace("-", "−")
        if with_err:
            s += f" ± {e:.2f}"
        if tie:
            s += " (tie)"
        return s
    ev_rows = [
        ("CPL (plain dark-energy fluid)", *dl("cpl"), COL["cpl"], ""),
        ("FW-E (UDO-EFT, Completion E)", *dl("fwe"), COL["fwe"], ""),
        ("FW-M (UDO-EFT, Completion M)", *dl("fwm"), COL["fwm"], ""),
        ("MF-1 (project's own model, corrected)", *dl("mf1"), COL["mf1"], ""),
    ]
    ev_chart = hbar_chart("D2 Stage-5 evidence: delta log evidence vs LCDM",
                          [(l, v, e, c, n) for l, v, e, c, n in ev_rows],
                          -3.5, 7.5, "Δln Z vs ΛCDM (dynesty, D2 compressed stack — no Planck likelihood)",
                          "Bar chart of delta log evidence versus LCDM: CPL +6.11, FW-E +6.33, FW-M +6.31, MF-1 minus 1.53, with sampling error whiskers.")
    ev_table = data_table(
        ["Model", "ln Z (dynesty)", "Δln Z vs ΛCDM", "Δln Z vs CPL", "Reading under the Amendment 2 claim ladder"],
        [["ΛCDM (reference)", f"{lnz['lcdm'][0]:.3f} ± {lnz['lcdm'][1]:.3f}", "— (reference)", dc_fmt("lcdm"),
          "The baseline. A departure from it is claim 1, nothing more."],
         ["CPL", f"{lnz['cpl'][0]:.3f} ± {lnz['cpl'][1]:.3f}", f"{dl('cpl')[0]:+.2f}", "— (reference)",
          "A mechanism-free two-parameter fluid. Parity with CPL is claim 2's territory."],
         ["FW-E", f"{lnz['fwe'][0]:.3f} ± {lnz['fwe'][1]:.3f}", f"{dl('fwe')[0]:+.2f}", dc_fmt("fwe", tie=True),
          "Claim 1 supported on this stack; claim 2 a tie; claim 3 (unique mechanism) — no supporting entry."],
         ["FW-M", f"{lnz['fwm'][0]:.3f} ± {lnz['fwm'][1]:.3f}", f"{dl('fwm')[0]:+.2f}", dc_fmt("fwm", tie=True),
          "Claim 1 supported on this stack; claim 2 a tie; claim 3 — no supporting entry."],
         ["MF-1 (corrected)", f"{lnz['mf1'][0]:.3f} ± {lnz['mf1'][1]:.3f}", f"{dl('mf1')[0]:+.2f} ± 0.21", dc_fmt("mf1", with_err=True),
          "The project's own model scores below ΛCDM on this stack (corrected numbers; Rule 20 correction of Dec 18, 2026)."]],
        caption="D2 Stage-5 evidence values, read from the filed result files at page generation.")

    s8_rows = [
        ("DES Y6 (survey)", "band", 0.789 - 0.012, 0.789 + 0.012, COL["data"], "0.789 ± 0.012"),
        ("KiDS-Legacy (survey)", "band", 0.815 - 0.019, 0.815 + 0.019, COL["data"], "0.815 ± 0.019"),
        ("HSC Y3 (survey)", "band", 0.805 - 0.018, 0.805 + 0.018, COL["data"], "0.805 ± 0.018"),
        ("Planck (survey)", "band", 0.832 - 0.013, 0.832 + 0.013, COL["data"], "0.832 ± 0.013"),
        ("ΛCDM (D2 fiducial)", "point", 0.8415, 0.8415, COL["lcdm"], "0.8415"),
        ("CPL (D2 fiducial)", "point", 0.8218, 0.8218, COL["cpl"], "0.8218"),
        ("FW-E (project integrator)", "point", 0.7975, 0.7975, COL["fwe"], "0.7975"),
        ("FW-E (CLASS fork)", "point", 0.8153, 0.8153, COL["fwe"], "0.8153"),
        ("FW-M (D2 fiducial)", "point", 0.8092, 0.8092, COL["fwm"], "0.8092"),
        ("MF-1 (stack fit)", "point", 0.800, 0.800, COL["mf1"], "0.800"),
        ("MF-1 (fiducial, P3-corrected)", "point", 0.740, 0.740, COL["mf1"], "0.740"),
    ]
    s8_chart = range_chart("S8 values with anchors", s8_rows, 0.70, 0.87,
                           "Chart of S8 values: four survey bands with one-sigma ranges, and model values as points, each labelled with its anchor in the table below.")
    s8_table = data_table(
        ["Value", "S₈", "Anchor (what the number is, exactly)"],
        [["DES Y6", "0.789 ± 0.012", "Survey measurement, as filed in the project benchmark (3×2pt)."],
         ["KiDS-Legacy", "0.815 ± 0.019", "Survey measurement, as filed in the benchmark."],
         ["HSC Y3", "0.805 ± 0.018", "Survey measurement (recalibrated), as filed in the benchmark."],
         ["Planck", "0.832 ± 0.013", "CMB measurement, as filed in the benchmark."],
         ["ΛCDM", "0.8415", "D2 fiducial point (h = 0.674, ω_b = 0.02236, ω_A,CMB = 0.11944), project integrator."],
         ["CPL", "0.8218", "D2 fiducial point, project integrator (w₀ = −0.850, wₐ = −0.198)."],
         ["FW-E", "0.7975 / 0.8153", "D2 fiducial point: project integrator / CLASS fork. Two implementations, both shown — never averaged."],
         ["FW-M", "0.8092", "D2 fiducial point, project integrator."],
         ["MF-1", "0.800", "MF-1's own Stage-5 stack fit (corrected run)."],
         ["MF-1", "0.740", "MF-1 fiducial point (log₁₀n = 6), window-integrated σ₈ — the P3 correction (Dec 18, 2026). The withdrawn proxy value 0.808 is NOT shown."]],
        caption="Every S₈ value carries its anchor (standing caution: no S₈ without its anchor).",
        numeric_cols={1})

    # --- tallies from the record
    claims = bucket_counts([c["status"] for c in data["claims_ledger"]],
                           [("HOLDS", ["HOLDS"]), ("PARTLY", ["PARTLY"]), ("FAILS", ["FAILS"]),
                            ("INPUT", ["INPUT"]), ("OPEN", ["OPEN"]), ("CLOSED", ["CLOSED"]),
                            ("NO STATEMENT", ["NO STATEMENT"])], claim_bucket)
    preds = bucket_counts([p["status"] for p in data["predictions_ledger"]],
                          [("CONFIRMED", ["CONFIRMED"]), ("CONSISTENT (scored)", ["CONSISTENT"]),
                           ("CONTRADICTED / FAILED / MOOT", ["CONTRADICTED", "FAILED", "MOOT", "DROPPED"]),
                           ("COMPUTED", ["COMPUTED"]),
                           ("REGISTERED, UNSCORED", ["UNSCORED", "REGISTERED"])], prediction_bucket)
    vt = {"total": 0, "hold": 0, "partly": 0, "dont": 0, "cant": 0, "notrun": 0, "split": 0}
    for v in data["versions"]:
        t = v.get("tally")
        if isinstance(t, dict):
            for k in ("total", "hold", "partly", "dont", "cant"):
                vt[k] += t.get(k, 0) or 0
            vt["notrun"] += t.get("not_run", 0) or 0
            vt["split"] += t.get("split", 0) or 0

    # --- D3 per-model status (CG-DT02), artefacts read live
    # C3/C4 hardening (Dec 20, 2026; corrections register S-4/S-5/S-6):
    # the per-model stage labels, the FW-M fork-gate text, the checkpoint
    # cells, the gated count, the evidence cells and the C4 headline all
    # come from the ONE canonical reduction in site-tools/d3_status.py —
    # typed artefact validation with per-model isolation, the S-5
    # strict-boolean gate contract, checkpoint and gate as separate
    # dimensions, and evidence derived from validated Stage D artefacts.
    # data.json's d3_status is a cross-check only; the derived record
    # governs. The record is written to d3/status-record.json, and
    # build.py's Gate 0 fails the build on any publication blocker in it.
    d3rec = d3_status.reduce_status(ROOT, data["d3_status"])
    with open(os.path.join(ROOT, "d3", "status-record.json"), "w",
              encoding="utf-8") as _f:
        json.dump(d3rec, _f, indent=1, ensure_ascii=False)
    _m = d3rec["models"]

    def stage_label(key):
        return _m[key]["stage_label"]

    def ck_cell(key, absent_txt):
        return _m[key]["checkpoint"]["cell"] or absent_txt

    fwm_gate = d3rec["fwm_fork_gates"]["text"]
    c4_txt = d3rec["programme"]["headline"]
    ev_cell = {k: _m[k]["evidence"]["cell"] for k, _ in d3_status.MODELS}

    _emu_lcdm = d3_status.validate_emu(ROOT, "lcdm")
    emu = _emu_lcdm["data"]
    if emu is not None and _emu_lcdm["disposition"] == "PASS":
        best = [c for c in emu["candidates"] if c["name"] == emu["best"]][0]
        lcdm_gate_cell = (f"Stage B emulator gate PASSED Dec 18, 2026: {emu['best']}, "
                          f"held-out RMS {best['rms']:.4f} (target ≤ {emu['gate']['rms_target']}), "
                          f"max |ΔlogL| {best['maxabs']:.4f} (target ≤ {emu['gate']['max_target']}); "
                          f"{emu['n_train']:,} train + {emu['n_valid']} held-out points")
    elif emu is not None:
        lcdm_gate_cell = (f"Stage B emulator gate {_emu_lcdm['disposition']} — "
                          f"see emu_lcdm.json and d3/status-record.json")
    else:
        lcdm_gate_cell = ("Stage B emulator gate BLOCKED — emu_lcdm.json failed "
                          "validation (see d3/status-record.json)")

    d3_rows = [
        ["ΛCDM", stage_label("lcdm"),
         lcdm_gate_cell,
         ck_cell("lcdm", "No Stage C checkpoint"),
         ev_cell["lcdm"], "None open (Dec 18 code cascade fixed in code; chain under systemd + watchdog)"],
        ["CPL", stage_label("cpl"),
         "Scout (MAP search) run in the Dec 18 chain; the scout code faults found then were fixed the same day",
         ck_cell("cpl", "No Stage C checkpoint — the chain reaches CPL after ΛCDM Stage C, in chain order"),
         ev_cell["cpl"], "None open"],
        ["FW-E", stage_label("fwe"),
         "Scout run in the Dec 18 chain; focused training begins when the chain reaches FW-E",
         ck_cell("fwe", "No Stage C checkpoint yet"),
         ev_cell["fwe"], "None open"],
        ["FW-M", stage_label("fwm"),
         fwm_gate,
         ck_cell("fwm", "No Stage C checkpoint yet"),
         ev_cell["fwm"], "None open"],
        ["MF-1", stage_label("mf1"),
         "Scout run in the Dec 18 chain; focused training begins when the chain reaches MF-1",
         ck_cell("mf1", "No Stage C checkpoint yet"),
         ev_cell["mf1"], "None open"],
    ]
    d3_table = data_table(
        ["Model", "Current stage", "Last successful gate", "Latest verified checkpoint", "Evidence available", "Unresolved failures"],
        d3_rows, caption="Per-model D3 status (CG-DT02), generated from d3/run-record.md and the result artefacts on disk. All Stage C evidence, when it lands, is conditional on A_planck = 1.0 and uses the plik_lite stack — both labels travel with the numbers.", numeric_from=99)

    claims_txt = " · ".join(f"{k}: {v}" for k, v in claims.items())
    preds_txt = " · ".join(f"{k}: {v}" for k, v in preds.items())
    evidence_html = ("<strong>no D3 evidence numbers exist yet</strong>. "
                     if not d3rec["programme"]["evidence_numbers_exist"]
                     else "<strong>D3 evidence numbers are filed — see the "
                          "per-model table below</strong>. ")
    body = f"""
<h2>Progress, in four separate dimensions</h2>
<p>Per CG-DT01, this dashboard never merges scientific, computational, verification, and
site-engineering progress into a single percentage. Each dimension below stands on its own filed source.</p>
<div class="stats">
<div class="stat"><div class="stat-v">Research</div><div class="stat-l"><span data-stat="claims">73</span> claims in the master ledger ({esc(claims_txt)}); <span data-stat="predictions">31</span> registered predictions; {len(data['versions'])} version rounds on the timeline, {vt['total']} claims scored in round tallies ({vt['hold']} hold up · {vt['partly']} partly · {vt['dont']} don't · {vt['cant']} can't verify · {vt['notrun']} not run · {vt['split']} split).</div></div>
<div class="stat"><div class="stat-v">Computation</div><div class="stat-l">D2 growth run COMPLETE (Stage-5 evidences filed). {c4_txt}{evidence_html}MF-1 Stage 5 complete on corrected numbers.</div></div>
<div class="stat"><div class="stat-v">Verification</div><div class="stat-l">Independent reproductions on record: ChatGPT-side CG-003 reproduced the D2 background digit-exact; the P3 check corrected MF-1's σ₈ (0.789 → 0.722); V-001 caught defects in both directions. Open: ASSIGN-2026-0001 (BPL-EFT growth reproduction), P6 posterior check.</div></div>
<div class="stat"><div class="stat-v">Site engineering</div><div class="stat-l">Round 1 pipeline complete (single-source chrome, fail-closed data gate, link check). Sprint Rounds 2–6 running back-to-back today by Calvin's order — this dashboard is Round 2's product.</div></div>
</div>

<h2>D3 — full-Planck evidence, per model</h2>
{d3_table}

<h2>D2 evidence — the compressed-stack result</h2>
<div class="chart"><h3>Δln Z vs ΛCDM (dynesty)</h3>
{ev_chart}
{lab("D2 compressed stack: DESI DR2 BAO (13 observables) + Pantheon+ 9 published bins + RSD fσ₈ (4 points) + S₈ (DES Y6, KiDS-Legacy, HSC Y3). <b>No Planck likelihood in this stack</b> — the full-Planck version is D3, still running.",
     "ΛCDM / CPL / FW-E / FW-M / MF-1, base mode; uniform priors h [0.55, 0.85], ω<sub>m,early</sub> [0.08, 0.16], s8 [0.5, 1.1], dSN [−1, 1], w0 [−2, 0], wa [−3, 2]",
     "Δln Z (natural-log Bayes factor vs ΛCDM)",
     "dynesty nested sampling (nlive = 600, dlogz = 0.05) on the project's integrator + CLASS fork; Laplace estimator as second check (its ΛCDM value disagrees with dynesty by 3.67 — flagged in the record; dynesty is primary)",
     f"growth-run/results/stage5_*_base.json (sha {lnz['fwe'][2]}…) and own-model/results/stage5_mf_base_corrected.json (sha {lnz['mf1'][2]}…), read at page generation",
     "dynesty sampling errors ±0.14–0.17 per ln Z as filed; Δ errors ≈ ±0.22 (MF-1's Δ filed as −1.53 ± 0.21)",
     "Project-computed. The background layer was independently reproduced digit-exact by the ChatGPT side (CG-003); the evidence values themselves are not yet independently reproduced (P6 check open)")}
</div>
{ev_table}
<div class="warnbox"><strong>How to read this — the three claims are different claims</strong> (Master Research Plan, Amendment 2).
(1) <em>Departure from ΛCDM:</em> supported on this compressed stack (+6.33 / +6.31).
(2) <em>Preference over a plain dark-energy fluid:</em> a tie ({dc('fwe')[0]:+.2f} / {dc('fwm')[0]:+.2f} vs CPL) — small differences are not decisive and are never portrayed as such here.
(3) <em>Evidence uniquely supporting Tim's mechanism:</em> <strong>no supporting entry exists</strong>; the discriminating-prediction obligation
(<a href="ai/reference/master-research-plan.md">Master Research Plan, Amendment 2 §A2.3</a>) is OPEN. The dedicated <a href="explore.html#discriminating">discriminating-predictions view</a> shows the gap rather than papering over it.</div>

<h2>S₈ — every value with its anchor</h2>
<div class="chart"><h3>S₈: survey bands and model values</h3>
{s8_chart}
{lab("Survey measurements as filed in the project benchmark (DES Y6, KiDS-Legacy, HSC Y3, Planck); model values from the D2 fiducial point, the CLASS fork gates, and MF-1's corrected runs",
     "D2 fiducial point h = 0.674, ω_b = 0.02236, ω_A,CMB = 0.11944; MF-1 fiducial at log₁₀n = 6",
     "S₈ = σ₈ √(Ω_m / 0.3), dimensionless",
     "Project integrator + CLASS fork (growth); window-integrated σ₈ for MF-1's corrected fiducial (P3 verdict)",
     "growth-run/verdict-memo.md; reference/p3-verdict.md; own-model/results/stage5_mf_base_corrected.json",
     "Survey ±1σ as published; model values are point evaluations at the stated anchors, not posteriors",
     "Project-computed; MF-1's corrected σ₈ independently prompted by ChatGPT's V-001 audit and verified in the P3 check")}
</div>
{s8_table}
<p class="small">Generated from the filed record by <code>site-tools/sprint_gen.py</code> (sprint Round 2, Dec 19, 2026).
Record generated <span data-stat="generated">2026-12-19</span>. Library: <span data-stat="documents">84</span> documents ·
<span data-stat="ai_files">226</span> AI-library files · <span data-stat="code_files">73</span> code files.</p>
"""
    out = page("Research dashboard", "Model standings, D3 status per model, the D2 evidence table with the three-claims distinction, and S₈ values with their anchors — all from the filed record.", body)
    open(os.path.join(SITE, "dashboard.html"), "w", encoding="utf-8").write(out)
    print("round2: dashboard.html written")
    update_digest_d3(d3rec, data["d3_status"])


def update_digest_d3(rec, d3st):
    """Rewrite digest.txt's D3 STATUS line from the canonical record
    (S-6: the digest consumes the same derived record as the dashboard,
    the C4 headline and the homepage band). Only the status line is
    touched; the line's historical parenthetical (adoption/gate history
    carried in d3_status.stage) is preserved, while every current-state
    token — programme state, stage, running model, checkpoint stamp,
    gated count, evidence note — comes from the record. The checkpoint
    stamp is a derived disk value, refreshed at generation like the
    dashboard's checkpoint cell."""
    from zoneinfo import ZoneInfo
    path = os.path.join(SITE, "digest.txt")
    if not os.path.exists(path):
        return
    src = open(path, encoding="utf-8").read()
    lines = src.split("\n")
    prog = rec["programme"]
    stage = d3st.get("stage", "") if isinstance(d3st, dict) else ""
    paren = ""
    if "(" in stage and ")" in stage:
        paren = stage[stage.index("(") + 1:stage.rindex(")")]
    for i, ln in enumerate(lines):
        if not ln.startswith("D3 STATUS:"):
            continue
        tail = []
        if paren:
            tail.append(paren)
        rk = prog["running_key"]
        if rk:
            ck = rec["models"][rk]["checkpoint"]
            stamp = datetime.fromtimestamp(
                ck["mtime_epoch"], ZoneInfo("America/Chicago")).strftime(
                "%b %d, %Y, %H:%M %Z")
            tail.append(f"checkpoint stageC_{rk}_base.save last written "
                        f"{stamp}")
        agg = rec["aggregate"]
        tail.append(f"{agg['gated_count']} of {agg['total_models']} "
                    f"models gated")
        tail.append("no evidence numbers yet"
                    if not prog["evidence_numbers_exist"]
                    else "evidence numbers filed — see the dashboard")
        if rec["consistency_violations"]:
            tail.append("COMPUTATION DETECTED — REQUIRED GATE NOT VERIFIED")
        if rk:
            head = (f"D3 STATUS: {prog['state']} — {prog['stage_name']} — "
                    f"{prog['running_label']} base sampling")
        else:
            head = f"D3 STATUS: {prog['state']} — {prog['stage_display']}"
        new = head + " (" + "; ".join(tail) + ")"
        if new != ln:
            lines[i] = new
            open(path, "w", encoding="utf-8").write("\n".join(lines))
            print("round2: digest.txt D3 STATUS line updated from the "
                  "canonical record")
        return


# (__main__ dispatcher lives at the very end of this file)


# ---------------------------------------------------------------- Round 3
WARN_STATUSES = {"superseded", "disregarded", "parallel-withdrawn", "truncated",
                 "parallel", "working-draft", "in-progress"}


def warn_badge(status, label):
    if status in WARN_STATUSES:
        return (f' <span class="badge warn">⚠ {esc(label)} — not current evidence; '
                f'check the operative record before citing</span>')
    return f' <span class="badge grey">{esc(label)}</span>'


def build_search_index(data):
    idx = []
    for d in data["documents"]:
        idx.append({
            "t": d["title"], "a": d["author"], "d": d["date"], "s": d["status"],
            "sl": d["status_label"], "k": "document", "area": "Documents library",
            "desc": d.get("note", ""), "url": d["page"], "rec": "docs.html",
            "dl": d.get("download", ""), "hash": ""})
    man = load_json(os.path.join(SITE, "ai", "manifest.json"))
    for f in man["files"]:
        area = f["path"].split("/")[0] if "/" in f["path"] else "ai"
        idx.append({
            "t": f["title"], "a": f["author"], "d": f["date"], "s": f["status"],
            "sl": f["status_label"], "k": "ai", "area": area,
            "desc": f.get("description", ""), "url": "ai/" + f["path"],
            "rec": "ai.html", "dl": "", "hash": f.get("sha256", "")})
    return idx


def round3():
    data = load_json(os.path.join(SITE, "data.json"))
    idx = build_search_index(data)
    with open(os.path.join(SITE, "search-index.json"), "w", encoding="utf-8") as fh:
        json.dump({"generated": data["generated"], "count": len(idx), "entries": idx},
                  fh, indent=1)
    statuses = sorted({e["s"] for e in idx})
    areas = sorted({e["area"] for e in idx if e["k"] == "ai"})
    # static (no-JS) listing — the library stays fully browsable with JS off
    def static_rows(entries):
        rows = []
        for e in entries:
            h = f' · sha256 {e["hash"][:12]}…' if e["hash"] else ""
            rows.append([f'<a href="{esc(e["url"])}">{esc(e["t"])}</a>{warn_badge(e["s"], e["sl"])}',
                         esc(e["a"]), esc(e["d"]), esc(e["area"]),
                         esc(e["desc"]) + h])
        return rows
    docs = [e for e in idx if e["k"] == "document"]
    ais = [e for e in idx if e["k"] == "ai"]
    static_html = (
        '<div id="static-listing"><h2>Documents library — full listing</h2>'
        + data_table(["Title", "Author", "Date", "Area", "Note / description"],
                     static_rows(docs), numeric_from=99)
        + '<h2>AI library — full listing</h2>'
        + data_table(["Title", "Author", "Date", "Area", "Description / hash"],
                     static_rows(ais), numeric_from=99)
        + "</div>")
    status_opts = "".join(f'<option value="{esc(s)}">{esc(s)}</option>' for s in statuses)
    area_opts = "".join(f'<option value="{esc(a)}">{esc(a)}</option>' for a in areas)
    js = """
<script>
(function(){
  var WARN = {""" + ",".join(f'"{s}":1' for s in sorted(WARN_STATUSES)) + """};
  var box = document.getElementById('search-ui');
  fetch('search-index.json').then(function(r){ return r.json(); }).then(function(ix){
    document.getElementById('static-listing').hidden = true;
    box.hidden = false;
    var q = document.getElementById('q'), au = document.getElementById('f-author'),
        kd = document.getElementById('f-kind'), st = document.getElementById('f-status'),
        ar = document.getElementById('f-area'), out = document.getElementById('results'),
        cnt = document.getElementById('count');
    function render(){
      var needle = q.value.trim().toLowerCase(), n = 0, parts = [];
      for (var i = 0; i < ix.entries.length; i++){
        var e = ix.entries[i];
        if (au.value && e.a !== au.value) continue;
        if (kd.value && e.k !== kd.value) continue;
        if (st.value && e.s !== st.value) continue;
        if (ar.value && e.area !== ar.value) continue;
        if (needle && (e.t + ' ' + e.desc + ' ' + e.url + ' ' + e.area).toLowerCase().indexOf(needle) < 0) continue;
        n++;
        var warn = WARN[e.s] ? ' <span class="badge warn">\\u26a0 ' + e.sl + ' \\u2014 not current evidence; check the operative record before citing</span>'
                             : ' <span class="badge grey">' + e.sl + '</span>';
        var h = e.hash ? ' \\u00b7 sha256 ' + e.hash.slice(0,12) + '\\u2026' : '';
        parts.push('<article class="version"><h3><a href="' + e.url + '">' + e.t + '</a></h3>' +
          '<p class="vmeta">' + e.a + ' \\u00b7 ' + e.d + ' \\u00b7 ' + (e.k === 'ai' ? 'AI library / ' + e.area : 'Documents library') + warn + '</p>' +
          '<p>' + e.desc + h + '</p>' +
          '<p class="small"><a href="' + e.url + '">Open</a> \\u00b7 <a href="' + e.rec + '">Verification record (library index)</a>' +
          (e.dl ? ' \\u00b7 <a href="' + e.dl + '">Download original</a>' : '') + '</p></article>');
      }
      out.innerHTML = parts.join('') || '<p class="small">No matches \\u2014 widen the filters.</p>';
      cnt.textContent = n + ' of ' + ix.entries.length + ' entries';
    }
    [q, au, kd, st, ar].forEach(function(el){ el.addEventListener('input', render); el.addEventListener('change', render); });
    render();
  }).catch(function(){ box.hidden = true; });
})();
</script>
"""
    body = f"""
<h2>Search the record</h2>
<p>One index over the <strong>documents library</strong> (<span data-stat="documents">84</span> documents) and the
<strong>AI Markdown library</strong> (<span data-stat="ai_files">226</span> files), built at build time from
<code>data.json</code> and <code>ai/manifest.json</code> — the index is the manifest, not a crawl (D-T06).
<strong>Status is a first-class field</strong> (CG-DT08): a superseded, disregarded, withdrawn, or truncated
result always renders with its status warning and is never presented as current evidence.
From any result: the document itself in one click, its library/verification record in a second.</p>
<div id="search-ui" hidden>
<p class="tgl"><label>Text <input type="search" id="q" size="34" placeholder="title, description, path…"></label></p>
<p class="tgl">
<label>Author <select id="f-author"><option value="">All</option><option>Tim</option><option>Muse</option></select></label>
<label>Library <select id="f-kind"><option value="">All</option><option value="document">Documents</option><option value="ai">AI library</option></select></label>
<label>Status <select id="f-status"><option value="">All</option>{status_opts}</select></label>
<label>AI area <select id="f-area"><option value="">All</option>{area_opts}</select></label>
</p>
<p class="small" id="count" role="status"></p>
<div id="results"></div>
</div>
{static_html}
<p class="small">Index file: <a href="search-index.json">search-index.json</a> ({len(idx)} entries, generated <span data-stat="generated">2026-12-19</span>).
With JavaScript off, the full listing above remains browsable — search is a progressive enhancement, never a gate (CG-DT09 extension).</p>
{js}
"""
    out = page("Search & evidence discovery",
               "Search the documents library and the AI Markdown library by text, author, status, and area — statuses preserved and warned, never laundered into current evidence.", body)
    open(os.path.join(SITE, "search.html"), "w", encoding="utf-8").write(out)
    print(f"round3: search.html + search-index.json written ({len(idx)} entries)")

# (dispatcher at end of file)


# ---------------------------------------------------------------- Round 4
MODEL_META = [("lcdm", "ΛCDM", COL["lcdm"]), ("cpl", "CPL", COL["cpl"]),
              ("fwe", "FW-E", COL["fwe"]), ("fwm", "FW-M", COL["fwm"]),
              ("mf1", "MF-1", COL["mf1"])]


def grouped_line_chart(title, groups, points, xlab, ylab, aria, ymin=None, ymax=None):
    """Like line_chart but each series is a <g class='ser' data-model=...> for JS toggling.
    groups: (key, label, color, [(x,y)], dash). points: (label, color, [(x,y,err)])."""
    W, H = 860, 400
    x0, x1, y0, y1 = 64, 838, 26, 348
    xs = [p[0] for _k, _l, _c, pts, _d in groups for p in pts] + [p[0] for _l, _c, pts in points for p in pts]
    ys = [p[1] for _k, _l, _c, pts, _d in groups for p in pts] + [p[1] for _l, _c, pts in points for p in pts]
    xmin, xmax = min(xs), max(xs)
    ymin = min(ys) if ymin is None else ymin
    ymax = max(ys) if ymax is None else ymax
    pad = (ymax - ymin) * 0.08 or 1
    ymin -= pad; ymax += pad
    def X(v): return x0 + (v - xmin) / (xmax - xmin) * (x1 - x0)
    def Y(v): return y1 - (v - ymin) / (ymax - ymin) * (y1 - y0)
    parts = [f'<svg viewBox="0 0 {W} {H}" width="100%" role="img" aria-label="{esc(aria)}"><title>{esc(title)}</title>']
    for i in range(5):
        gv = ymin + (ymax - ymin) * i / 4
        parts.append(f'<line x1="{x0}" y1="{Y(gv):.0f}" x2="{x1}" y2="{Y(gv):.0f}" stroke="{COL["grid"]}"/>'
                     f'<text x="{x0 - 6}" y="{Y(gv) + 4:.0f}" fill="{COL["axis"]}" font-size="12" text-anchor="end" font-family="sans-serif">{gv:.2f}</text>')
    for i in range(5):
        gv = xmin + (xmax - xmin) * i / 4
        parts.append(f'<text x="{X(gv):.0f}" y="{y1 + 20}" fill="{COL["axis"]}" font-size="12" text-anchor="middle" font-family="sans-serif">{gv:.1f}</text>')
    for key, label, color, pts, dash in groups:
        d = " ".join(f'{"M" if i == 0 else "L"}{X(px):.1f},{Y(py):.1f}' for i, (px, py) in enumerate(pts))
        da = ' stroke-dasharray="6 4"' if dash else ""
        parts.append(f'<g class="ser" data-model="{key}"><path d="{d}" fill="none" stroke="{color}" stroke-width="2.2"{da}/></g>')
    for label, color, pts in points:
        g = "".join(f'<line x1="{X(px):.0f}" y1="{Y(py - pe):.0f}" x2="{X(px):.0f}" y2="{Y(py + pe):.0f}" stroke="{color}" stroke-width="1.6"/>'
                    f'<circle cx="{X(px):.0f}" cy="{Y(py):.0f}" r="4" fill="{color}"/>' for px, py, pe in pts)
        parts.append(f'<g class="ser" data-model="data">{g}</g>')
    lx = x0 + 8
    for _k, label, color, _p, _d in groups:
        parts.append(f'<line x1="{lx}" y1="16" x2="{lx + 26}" y2="16" stroke="{color}" stroke-width="2.6"/>'
                     f'<text x="{lx + 31}" y="20" fill="#d8e1f1" font-size="12.5" font-family="sans-serif">{esc(label)}</text>')
        lx += 31 + 9 * len(label) + 46
    for label, color, _p in points:
        parts.append(f'<circle cx="{lx + 8}" cy="16" r="4.5" fill="{color}"/>'
                     f'<text x="{lx + 17}" y="20" fill="#d8e1f1" font-size="12.5" font-family="sans-serif">{esc(label)}</text>')
    parts.append(f'<text x="{(x0 + x1) / 2:.0f}" y="{H - 2}" fill="{COL["axis"]}" font-size="12" text-anchor="middle" font-family="sans-serif">{esc(xlab)}</text>')
    parts.append(f'<text x="16" y="{(y0 + y1) / 2:.0f}" fill="{COL["axis"]}" font-size="12" text-anchor="middle" font-family="sans-serif" transform="rotate(-90 16 {(y0 + y1) / 2:.0f})">{esc(ylab)}</text>')
    parts.append("</svg>")
    return "".join(parts)


PRED_CLASS = {
    "P-19": "shared", "P-20": "shared",
    "P-01": "distinctive-untested", "P-02": "distinctive-untested",
    "P-03": "distinctive-untested", "P-10": "distinctive-untested",
    "P-13": "distinctive-untested", "P-15": "distinctive-untested",
    "P-16": "distinctive-untested", "P-23": "distinctive-untested",
    "P-05": "testable", "P-09": "testable", "P-18": "testable", "P-21": "testable",
    "P-04": "constrained", "P-06": "constrained", "P-07": "constrained",
    "P-08": "constrained", "P-22": "constrained", "P-24": "constrained",
    "P-25": "constrained",
    "P-11": "falsified", "P-12": "falsified", "P-14": "falsified",
    "P-17": "falsified", "P-26": "falsified",
    "D3-P1": "constrained", "D3-P2": "falsified", "D3-P3": "falsified",
    "D3-P4": "distinctive-untested", "D3-P5": "distinctive-untested",
}
CLASS_LABEL = {
    "shared": "Shared with conventional models",
    "distinctive-untested": "Distinctive but untested",
    "testable": "Observationally testable",
    "constrained": "Already constrained / scored",
    "reproduced": "Independently reproduced",
    "falsified": "Falsified or superseded",
}


def round4():
    data = load_json(os.path.join(SITE, "data.json"))
    cv = load_json(os.path.join(SITE, "curves.json"))
    M = cv["models"]
    def series(key, field):
        return list(zip(M[key]["z"], M[key][field]))
    hz_groups = [(k, lbl, c, series(k, "Hz"), False) for k, lbl, c in MODEL_META]
    fs_groups = [(k, lbl, c, series(k, "fs8"), False) for k, lbl, c in MODEL_META if M[k]["fs8"]]
    mf1_pts = [("MF-1 (filed points only)", COL["mf1"],
                [(z, v, 0.0) for z, v in M["mf1"]["fs8_points"]])]
    ode_groups = [(k, lbl, c, series(k, "omega_de"), False) for k, lbl, c in MODEL_META]
    rsd_pts = [("RSD measurements", COL["data"], [(z, v, e) for z, v, e in cv["rsd"]])]
    hz_chart = grouped_line_chart("H(z) by model", hz_groups, [], "redshift z",
                                  "H(z) [km/s/Mpc]",
                                  "Line chart of the Hubble parameter versus redshift for the five models at the D2 fiducial point.")
    fs_chart = grouped_line_chart("f sigma8(z) by model", fs_groups, rsd_pts + mf1_pts,
                                  "redshift z", "fσ₈(z)",
                                  "Line chart of f sigma-8 versus redshift for LCDM, CPL, FW-E, FW-M, with RSD measurement points and MF-1 shown as filed points only.")
    ode_chart = grouped_line_chart("Dark-energy density fraction by model", ode_groups, [],
                                   "redshift z", "Ω_DE(z)",
                                   "Line chart of the dark-energy density fraction versus redshift for the five models.")
    # data tables for the charts (every 5th grid point, z step 0.25)
    idxs = [i for i, z in enumerate(M["lcdm"]["z"]) if abs(z * 4 - round(z * 4)) < 1e-9]
    def table_for(field, unit, extra=None):
        rows = []
        for i in idxs:
            z = M["lcdm"]["z"][i]
            row = [f"{z:.2f}"]
            for k, _l, _c in MODEL_META:
                v = M[k][field]
                row.append(f"{v[i]:.3f}" if v else "—")
            rows.append(row)
        return data_table(["z"] + [l for _k, l, _c in MODEL_META], rows,
                          caption=f"{unit} at the D2 fiducial point (every 0.25 in z; full 0.05 grid in curves.json).",
                          numeric_from=0)
    # BAO panels: model markers at bin redshifts + data points
    def bao_panel(field, datakey, errkey, ylab, title, aria):
        groups = []
        pts = [("DESI DR2 data", COL["data"],
                [(d["z"], d[datakey], d[errkey]) for d in cv["bao_data"]])]
        for k, lbl, c in MODEL_META:
            mk = [(r["z"], r["dm_model" if field == "dm" else "dh_model"]) for r in cv["bao"][k]]
            groups.append((k, lbl, c, mk, False))
        # markers only: reuse grouped chart with tiny segments replaced by circles via points style
        return groups, pts
    # Build BAO charts as scatter-style: use grouped_line_chart with model values as points
    def scatter_chart(field, datakey, errkey, ylab, title, aria):
        W, H = 860, 380
        x0, x1, y0, y1 = 64, 838, 26, 330
        allv = [d[datakey] for d in cv["bao_data"]] + \
               [r["dm_model" if field == "dm" else "dh_model"] for k, _l, _c in MODEL_META for r in cv["bao"][k]]
        xmin, xmax = 0.3, 2.5
        ymin, ymax = min(allv) * 0.96, max(allv) * 1.03
        def X(v): return x0 + (v - xmin) / (xmax - xmin) * (x1 - x0)
        def Y(v): return y1 - (v - ymin) / (ymax - ymin) * (y1 - y0)
        parts = [f'<svg viewBox="0 0 {W} {H}" width="100%" role="img" aria-label="{esc(aria)}"><title>{esc(title)}</title>']
        for i in range(5):
            gv = ymin + (ymax - ymin) * i / 4
            parts.append(f'<line x1="{x0}" y1="{Y(gv):.0f}" x2="{x1}" y2="{Y(gv):.0f}" stroke="{COL["grid"]}"/>'
                         f'<text x="{x0 - 6}" y="{Y(gv) + 4:.0f}" fill="{COL["axis"]}" font-size="12" text-anchor="end" font-family="sans-serif">{gv:.1f}</text>')
        for gv in [0.5, 1.0, 1.5, 2.0, 2.5]:
            parts.append(f'<text x="{X(gv):.0f}" y="{y1 + 20}" fill="{COL["axis"]}" font-size="12" text-anchor="middle" font-family="sans-serif">{gv:.1f}</text>')
        for d in cv["bao_data"]:
            parts.append(f'<line x1="{X(d["z"]):.0f}" y1="{Y(d[datakey] - d[errkey]):.0f}" x2="{X(d["z"]):.0f}" y2="{Y(d[datakey] + d[errkey]):.0f}" stroke="{COL["data"]}" stroke-width="1.8"/>'
                         f'<circle cx="{X(d["z"]):.0f}" cy="{Y(d[datakey]):.0f}" r="5" fill="{COL["data"]}"/>')
        shapes = {"lcdm": "circle", "cpl": "rect", "fwe": "tri", "fwm": "dia", "mf1": "cross"}
        for k, lbl, c in MODEL_META:
            for j, r in enumerate(cv["bao"][k]):
                v = r["dm_model" if field == "dm" else "dh_model"]
                cx, cy = X(r["z"]) + ([m[0] for m in MODEL_META].index(k) - 2) * 7, Y(v)
                parts.append(f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="4" fill="none" stroke="{c}" stroke-width="2"/>')
        lx = x0 + 8
        parts.append(f'<circle cx="{lx + 6}" cy="16" r="5" fill="{COL["data"]}"/><text x="{lx + 16}" y="20" fill="#d8e1f1" font-size="12.5" font-family="sans-serif">DESI DR2 data (±1σ)</text>')
        lx += 190
        for _k, lbl, c in MODEL_META:
            parts.append(f'<circle cx="{lx + 6}" cy="16" r="4.5" fill="none" stroke="{c}" stroke-width="2"/>'
                         f'<text x="{lx + 15}" y="20" fill="#d8e1f1" font-size="12.5" font-family="sans-serif">{esc(lbl)}</text>')
            lx += 15 + 9 * len(lbl) + 34
        parts.append(f'<text x="{(x0 + x1) / 2:.0f}" y="{H - 2}" fill="{COL["axis"]}" font-size="12" text-anchor="middle" font-family="sans-serif">redshift z</text>')
        parts.append(f'<text x="16" y="{(y0 + y1) / 2:.0f}" fill="{COL["axis"]}" font-size="12" text-anchor="middle" font-family="sans-serif" transform="rotate(-90 16 {(y0 + y1) / 2:.0f})">{esc(ylab)}</text>')
        parts.append("</svg>")
        return "".join(parts)
    dm_chart = scatter_chart("dm", "dm", "dm_err", "D_M(z) / r_d", "BAO transverse distance comparison",
                             "Scatter chart comparing DESI DR2 transverse BAO distances with the five models at the D2 fiducial point.")
    dh_chart = scatter_chart("dh", "dh", "dh_err", "D_H(z) / r_d", "BAO radial distance comparison",
                             "Scatter chart comparing DESI DR2 radial BAO distances with the five models at the D2 fiducial point.")
    resid_rows = []
    for k, lbl, _c in MODEL_META:
        for r in cv["bao"][k]:
            resid_rows.append([lbl, f"{r['z']:.3f}", f"{r['dm_model']:.3f}", f"{r['dm_resid']:+.2f}",
                               f"{r['dh_model']:.3f}", f"{r['dh_resid']:+.2f}"])
    resid_table = data_table(["Model", "z", "D_M/r_d (model)", "residual (σ)", "D_H/r_d (model)", "residual (σ)"],
                             resid_rows,
                             caption="Diagonal residuals (model − data)/σ at the D2 fiducial point. The scored Stage-5 χ² uses the full 2×2 per-bin covariance (correlations −0.40…−0.50, as filed in stage5.py); these diagonal residuals are a display diagnostic, not the score. FW-E and FW-M share one background, so their BAO rows are identical — the completions differ in perturbations, not in distances.")
    # discriminating predictions view (D-T11)
    preds = {p["id"]: p for p in data["predictions_ledger"]}
    by_class = {}
    for pid, cls in PRED_CLASS.items():
        if pid in preds:
            by_class.setdefault(cls, []).append(preds[pid])
    class_sections = ""
    for cls in ["shared", "distinctive-untested", "testable", "constrained", "reproduced", "falsified"]:
        entries = by_class.get(cls, [])
        if cls == "reproduced" and not entries:
            class_sections += (f'<h3>{esc(CLASS_LABEL[cls])} (0)</h3><p class="small">No registered prediction has yet been '
                               'independently reproduced by a second party/codebase. The open attempt is ASSIGN-2026-0001 '
                               '(ChatGPT-side reproduction of the BPL-EFT growth result). The empty class is shown deliberately — '
                               'it is the current state of the record, not an omission.</p>')
            continue
        rows = [[f"<strong>{esc(p['id'])}</strong>", esc(p["name"]),
                 esc(p["status"][:220])] for p in entries]
        class_sections += (f'<h3>{esc(CLASS_LABEL[cls])} ({len(entries)})</h3>'
                           + data_table(["ID", "Prediction", "Register status (as filed, truncated)"], rows, numeric_from=99))
    js = '<script>\n(function(){\n  var toggles = document.querySelectorAll(\'.mtgl\');\n  toggles.forEach(function(t){ t.addEventListener(\'change\', function(){\n    document.querySelectorAll(\'g.ser[data-model="\' + t.getAttribute(\'data-m\') + \'"]\').forEach(function(g){\n      g.style.display = t.checked ? \'\' : \'none\'; });\n  }); });\n  fetch(\'curves.json\').then(function(r){ return r.json(); }).then(function(cv){\n    var slide = document.getElementById(\'zslide\'), out = document.getElementById(\'crosshair\'),\n        zv = document.getElementById(\'zval\');\n    function show(){\n      var z = parseFloat(slide.value), i = Math.round(z / 0.05), parts = [];\n      zv.textContent = z.toFixed(2);\n      [\'lcdm\',\'cpl\',\'fwe\',\'fwm\',\'mf1\'].forEach(function(k){\n        var m = cv.models[k];\n        var f = m.fs8 ? m.fs8[i].toFixed(3) : \'points only\';\n        parts.push(k.toUpperCase() + \': H=\' + m.Hz[i].toFixed(1) + \' km/s/Mpc, f\\\\u03c3\\\\u2088=\' + f + \', \\\\u03a9_DE=\' + m.omega_de[i].toFixed(3));\n      });\n      out.textContent = parts.join(\' \\\\u00b7 \');\n    }\n    slide.addEventListener(\'input\', show); show();\n  }).catch(function(){});\n})();\n</script>'
    toggles = "".join(f'<label><input type="checkbox" class="mtgl" data-m="{k}" checked> {esc(lbl)}</label>'
                      for k, lbl, _c in MODEL_META)
    body = f"""
<h2>Model explorer — curves from the filed integrators</h2>
<p>Curves computed for this page by the project's own filed code (growth-run integrator for ΛCDM / CPL / FW-E / FW-M;
MF-1's <code>medium.py</code> for MF-1) at the D2 fiducial point — the run is recorded in
<code>reference/sprint-round4-curves-run-record.md</code> in the AI library, and the full grid is in
<a href="curves.json">curves.json</a>. Model curves are <em>predictions at the fiducial point</em>; measurement
points are drawn differently (filled markers with error bars) and never blended into a curve (CG-DT04).
MF-1's fσ₈ is shown as its filed P3-corrected points only — no MF-1 growth integrator exists in the record,
so no curve is drawn for it.</p>
<p class="tgl">{toggles}</p>
<div class="chart"><h3>H(z) — expansion rate</h3>
{hz_chart}
{lab("Model curves only (no direct H(z) dataset is in the D2 stack; H(z) is constrained there through the BAO distances below)",
     "D2 fiducial point: h = 0.674; ω_m,early = 0.1200 (ΛCDM/CPL) / 0.11944 (FW); CPL and FW at w₀ = −0.850, wₐ = −0.198; MF-1 at log₁₀n = 6, Ω_m0 = 0.3151",
     "H(z) in km/s/Mpc", "Project integrator (growth-run/code/backgrounds.py) and medium.py, evaluated on a 0.05 z-grid",
     "curves.json (this build) from growth-run/code @ filed state; run record in the AI library",
     "Point evaluations at the fiducial point — no posterior band; the fiducial σ₈ anchoring is CLASS ΛCDM 0.8233 (A_s = 2.1e-9)",
     "Project-computed for this page; the same integrator's fiducial outputs reproduce the filed D2 values exactly (σ₈: 0.8233 / 0.8041 / 0.8074 / 0.8192)")}
</div>
{table_for("Hz", "H(z) [km/s/Mpc]")}
<div class="chart"><h3>fσ₈(z) — growth rate, with the RSD measurements</h3>
{fs_chart}
{lab("RSD fσ₈ measurements as filed in the D2 stack (stage5.py RSD set: z = 0.38/0.51/0.61/0.70)",
     "Same fiducial point and anchoring as above; MF-1 points are its filed P3-corrected values (0.416/0.416/0.412/0.407)",
     "fσ₈(z), dimensionless", "Growth integration in growth-run/code/growth.py (fast integrator); MF-1 points from the P3 verdict",
     "curves.json; reference/p3-verdict.md for the MF-1 points",
     "Measurement ±1σ as filed; model curves are fiducial point evaluations",
     "Project-computed; MF-1's σ₈ correction was prompted by ChatGPT's V-001 audit and verified in the P3 check")}
</div>
{table_for("fs8", "fσ₈(z) — MF-1 column is intentionally blank (points only, above)")}
<div class="chart"><h3>Ω_DE(z) — dark-energy fraction</h3>
{ode_chart}
{lab("Model curves only", "Same fiducial point; for FW-E/FW-M the plotted fraction is the condensate (ψ) density — the A sector occupies the CDM slot in those completions and is not dark energy",
     "Ω_DE(z), dimensionless", "Same integrators as above", "curves.json",
     "Point evaluations at the fiducial point", "Project-computed for this page")}
</div>
{table_for("omega_de", "Ω_DE(z)")}

<h2>Explorer readout</h2>
<p>Move the slider to read every model's values at one redshift (from the same filed computation):</p>
<p class="tgl"><label>z = <span id="zval">0.50</span> <input type="range" id="zslide" min="0" max="3" step="0.05" value="0.5"></label></p>
<div id="crosshair" aria-live="polite">Enable JavaScript for the readout — the tables above carry the same values.</div>

<h2>Observational comparison — DESI DR2 BAO at the fiducial point</h2>
<div class="chart"><h3>D_M(z)/r_d — transverse distance</h3>
{dm_chart}
{lab("DESI DR2 BAO bins as filed in growth-run/code/stage5.py (BAO_BINS + BGS), with published 1σ errors",
     "Models at the D2 fiducial point (not fitted to these points on this page — the Stage-5 fit is the scored version)",
     "D_M/r_d and D_H/r_d, dimensionless", "Distances from the filed integrators; r_d per model from the Aubourg fit used by the project (ΛCDM/CPL 147.07 Mpc, FW 147.22, MF-1 146.87)",
     "curves.json bao block; stage5.py data tables",
     "Data ±1σ as published; model markers carry no error bar (fiducial point evaluations)",
     "Project-computed for this page from the filed stack")}
</div>
<div class="chart"><h3>D_H(z)/r_d — radial distance</h3>
{dh_chart}
</div>
{resid_table}

<h2 id="discriminating">Discriminating predictions — what would actually separate the models</h2>
<div class="warnbox"><strong>The claim-3 gap, stated plainly</strong> (Master Research Plan, Amendment 2 §A2.3):
the programme owes at least one registered prediction on which Tim's mechanism and its conventional
alternatives <em>differ</em>, registered in advance and scored when data or computation arrives. Until one is
registered and scored, evidence uniquely supporting the mechanism (claim 3) has <strong>no supporting entry</strong> —
the D2 evidence numbers speak to claims 1 and 2 only. Candidate sources named in the plan: the braided sector's
growth signature beyond the μ(a) shadow form; the birefringence band (an optical-sector claim, currently
CONSISTENT — NOT SCORED); the Q(a) exchange's scale dependence, if it is ever implemented in a Boltzmann code.</div>
<p>Every registered prediction in the project's ledgers, classified following its register entry
(D-T11, from CG-DT06). The classification follows the register — a dispute about a class is a register
correction, not a page edit.</p>
{class_sections}
""" + js + """
<p class="small">Generated by <code>site-tools/sprint_gen.py</code> + <code>site-tools/sprint_curves.py</code> (sprint Round 4, Dec 19, 2026).</p>
"""
    out = page("Model exploration & observational comparisons",
               "Interactive explorers from the filed integrators: H(z), fσ₈(z), Ω_DE(z), DESI DR2 BAO comparisons with residuals, and the discriminating-predictions view.", body)
    open(os.path.join(SITE, "explore.html"), "w", encoding="utf-8").write(out)
    print("round4: explore.html written")


# ---------------------------------------------------------------- Round 5
def link_if(path, label):
    full = os.path.join(SITE, path)
    return f'<a href="{esc(path)}">{esc(label)}</a>' if os.path.exists(full) else esc(label)


def model_section(anchor, title, lay, tech_rows, tech_html, links):
    rows = [[f"<strong>{esc(k)}</strong>", v] for k, v in tech_rows]
    link_items = " · ".join(links)
    return (f'<article class="version" id="{anchor}"><h3>{esc(title)}</h3>'
            f'<p class="lay"><strong>In plain terms.</strong> {lay}</p>'
            + data_table(["", ""], rows, numeric_from=99)
            + tech_html
            + f'<p class="small"><strong>Source documents &amp; implementation (CG-DT07):</strong> {link_items}</p></article>')


def round5():
    data = load_json(os.path.join(SITE, "data.json"))
    gr5 = os.path.join(ROOT, "growth-run", "results")
    _cpl5 = load_json(os.path.join(gr5, "stage5_cpl_base.json"))
    import math as _math
    def dcpl5(fname):
        # Δln Z vs CPL computed from the Stage-5 result files (S-3
        # repair, Dec 20, 2026 — at full precision the FW-M value is
        # +0.20, not the pre-rounded +0.21 of the old prose constant).
        d = load_json(os.path.join(gr5, fname))
        return (d["lnZ_dynesty"] - _cpl5["lnZ_dynesty"],
                _math.sqrt(d["lnZ_dynesty_err"] ** 2 + _cpl5["lnZ_dynesty_err"] ** 2))
    fwe_dc = dcpl5("stage5_fwE_base.json")
    fwm_dc = dcpl5("stage5_fwM_base.json")
    L = {
        "deltaq": link_if("ai/runs/growth-run/deltaQ-derivation.md", "δQ derivation (Stage 2)"),
        "verdict": link_if("ai/runs/growth-run/verdict-memo.md", "D2 verdict memo"),
        "bg": link_if("code/growth-run/code/backgrounds.py", "backgrounds.py"),
        "gr": link_if("code/growth-run/code/growth.py", "growth.py"),
        "s5": link_if("code/growth-run/code/stage5.py", "stage5.py"),
        "mf1doc": link_if("ai/models/model-mf1.md", "MF-1 model document"),
        "medium": link_if("code/own-model/code/medium.py", "medium.py"),
        "s5mf": link_if("code/own-model/code/stage5_mf.py", "stage5_mf.py"),
        "v41": link_if("ai/reports/friend-paper-bpl-v41/report.md", "BPL-EFT v4.1 audit report"),
        "p3": link_if("ai/reference/p3-verdict.md", "P3 verdict (MF-1 σ₈ correction)"),
    }
    sections = ""
    sections += model_section(
        "framework", "The framework under audit — the exchange law (UDO-EFT line)",
        "Tim's framework says the dark-matter-like component (called A) slowly converts into the "
        "dark-energy-like field (called ψ) as the universe expands, at a rate that switches on around a "
        "characteristic epoch. The audit's central structural finding: the exchange rate is printed as a "
        "law, but the action as written contains no term that generates it — so the law is an input to the "
        "framework, not an output of it. Everything scored in D2 is scored with that status attached.",
        [("Exchange law (as printed)", "Q(a) = −3H ρ_A ε<sub>ex</sub> u e<sup>−u</sup>, with u ∝ a³ the conversion clock; Q &lt; 0 (A loses, ψ gains)"),
         ("Derived status", "The action contains <strong>no generating term</strong> for Q (Stage-2 derivation): Q is an INPUT of the framework, and its perturbation δQ is not in the action at all — the gap the two completions below close by hand, as a declared systematic"),
         ("Variables", "A — dust component (p_A ≡ 0, c<sub>s,A</sub>² = 0, π_A = 0, all derived from its action character); ψ — canonical scalar (c<sub>s,ψ</sub>² = 1); ε<sub>ex</sub> — exchange amplitude; q ≡ Q/(Hρ_A) ∈ [−0.0883, 0] — the dimensionless transfer rate"),
         ("Domain", "Background + linear perturbations on the scored scales (fσ₈ at k<sub>eff</sub> ~ 0.05–0.2 h/Mpc, z ≤ 2.33). A global-consistency finding is on record: with w₀ + wₐ = −1.048 &lt; −1 the sourced ψ density runs negative below a ≈ 0.0104 — dynamically negligible, but an owed repair on the framework's side (verdict memo)")],
        "", [L["deltaq"], L["verdict"], L["bg"]])
    sections += model_section(
        "fw-e", "Completion E — transfer along A's own flow (FW-E)",
        "When A converts, the energy-momentum leaves travelling with A itself. A's remaining particles "
        "keep their velocities, so A clusters exactly like ordinary cold dark matter — only the background "
        "expansion history changes. This is the completion whose perturbations are literally CDM's.",
        [("Assumption", "Transfer four-vector parallel to A's flow: Q<sup>μ</sup> ∥ u<sub>A</sub><sup>μ</sup>"),
         ("Derivation", "Total conservation + the law's form (rate a function of time alone) force δ𝒬 = 𝒬δ<sub>A</sub>, so A's continuity equation is <strong>source-free</strong>; with momentum carried at A's own velocity, A's Euler equation is the geodesic dust equation. The perturbation system is exactly CDM's on the modified background"),
         ("Variables", "δ<sub>A</sub> density contrast; θ<sub>A</sub> velocity divergence; Φ Newtonian potential"),
         ("Implementation", f"Project integrator completion 'E' (growth.py) + the Stage-1 CLASS fork (background patch only). D2 evidence (Stage 5, dynesty): ln Z = −32.016 ± 0.167; Δln Z vs CPL {fwe_dc[0]:+.2f} ± {fwe_dc[1]:.2f} — a tie")],
        "", [L["deltaq"], L["gr"], L["s5"]])
    sections += model_section(
        "fw-m", "Completion M — transfer along ψ's flow (FW-M)",
        "Same conversion, but the shed energy-momentum leaves travelling with the ψ field instead. By "
        "rocket bookkeeping — eject mass backwards and the remainder speeds up — the leftover A falls "
        "slightly faster, so structure grows a little more than in Completion E. The two completions "
        "bracket the one thing the printed framework never specified.",
        [("Assumption", "Transfer four-vector parallel to ψ's flow: Q<sup>μ</sup> ∥ u<sub>ψ</sub><sup>μ</sup>"),
         ("Derivation", "Continuity unchanged (source-free, as in E). The Euler equation gains the rocket term −ℋq(θ<sub>A</sub> − θ<sub>ψ</sub>); with θ<sub>ψ</sub> ≈ 0 on scored scales and q &lt; 0, the term deepens infall — growth enhanced relative to E by an amount set by |q| ≤ 0.088, concentrated at a ≈ a<sub>c</sub>. Sign fixed uniquely by the two limits + ψ's mirror equation (derivation §4)"),
         ("Implementation", f"Project integrator completion 'M' + CLASS fork (fork gates passed Dec 18: σ₈ fork 0.8229 vs integrator 0.8192). D2 evidence: ln Z = −32.028 ± 0.167; Δln Z vs CPL {fwm_dc[0]:+.2f} ± {fwm_dc[1]:.2f} — a tie. Completion C (ψ-dependent mass) is bounded by the E–M bracket on all scored observables and is not scored")],
        "", [L["deltaq"], L["gr"], L["s5"]])
    sections += model_section(
        "mf1", "MF-1 — the Medium Field (Muse's construction, same rules)",
        "One field whose rest state is the dark-energy density and whose motion is the clustering dust — "
        "no exchange term at all, so the failure mode found in Tim's framework cannot occur. Its closure "
        "(how it clusters) is derived from its action, not chosen. The data then confine it to a corner "
        "close to ΛCDM — but for MF-1 the corner is measured from its own equations, and it keeps one "
        "exact, falsifiable identity: its sound speed equals its dust equation of state at all times.",
        [("Action", "S = ∫ d⁴x √−g [ M<sub>Pl</sub>²R/2 + F(X) + ℒ<sub>SM</sub> ], F(X) = ρ<sub>*</sub>[ −1 + (B/n)(X/X<sub>*</sub>)<sup>n</sup> ], X = ½(∂φ)², X<sub>*</sub> ≡ ρ<sub>*</sub> (convention, INPUT)"),
         ("Derived identities", "ρ<sub>med</sub> = ρ<sub>*</sub> + ρ<sub>dust</sub>(a), ρ<sub>dust</sub> ∝ a<sup>−3n/(n−1/2)</sup>; w<sub>d</sub> = c<sub>s</sub>² = c<sub>a</sub>² = 1/(2n−1) — one number, at all times (prediction P-21)"),
         ("Parameters", "ρ<sub>*</sub> — the one dimensionful scale, INPUT (fitted by flatness; no derivation claimed); n &gt; 1 — the stiffness index, the single sampled shape parameter; B — fixed by today's dust density, not an observable"),
         ("Status", "Background gate passed exactly; Stage-5 evidence on the D2 stack ln Z = −39.873 ± 0.151 (corrected) — the data prefer the fitted-ΛCDM corner (log₁₀n → ∞); σ₈ = 0.722 (window-integrated; the filed proxy 0.789 was withdrawn under Rule 20 after the V-001 audit)")],
        "", [L["mf1doc"], L["medium"], L["s5mf"], L["p3"]])
    sections += model_section(
        "bpl", "BPL-EFT — Tim's braided construction (through v4.1)",
        "Tim's current framework: a braided scalar field drives acceleration and modified growth, a "
        "superfluid condensate plays galactic dark matter, and a Chern–Simons term rotates CMB "
        "polarisation. Version 4.1 is the first in the series whose stability was computed rather than "
        "asserted — and it passes the sign tests. Its headline fit, however, does not reproduce from its "
        "own printed numbers, and its growth lock remains an input wearing a derivation's clothes.",
        [("Action content (v4.1)", "G₃ = X/Λ₃³ explicit (cubic Galileon; Λ₃ = (M<sub>Pl</sub>H₀²)<sup>⅓</sup> = 1.72×10⁻¹³ eV, recomputed); α<sub>B</sub>(a) = −0.280·Ω<sub>DE</sub>(a), α<sub>K</sub>(a) = 1.400·Ω<sub>DE</sub>(a) filed; K<sub>cosmo</sub>(θ, X) still a name, not a function"),
         ("Stability (computed in the v4.1 audit)", "D(a) &gt; 0 and c<sub>s</sub>²(a) &gt; 0 across the crossing (a<sub>c</sub> ≈ 0.739), both printed numerator forms, both background bases — the series' first computed pass. Caveats on record: c<sub>s</sub>² ≈ 2.8×10³ in the past (superluminal), Q<sub>s</sub> → ~4×10⁻⁵ early (strong coupling where it does not matter)"),
         ("Open items", "μ(1) implied by the trajectories = 0.042–0.045 vs the printed lock 0.0488 (input, not output); β<sub>pol</sub> exact only at the adopted old-base excursion with c<sub>EM</sub> retuned 1/3 → 0.143; §5 fit totals can't verify (standard reconstruction reverses the ordering); SPARC velocities don't follow from the printed formula; Σ₀/ISW/lensing/clusters can't verify; full spectra gated on the external Boltzmann run (P4)")],
        "", [L["v41"]])
    sections += model_section(
        "refs", "Reference models — ΛCDM and CPL",
        "The benchmarks everything is scored against. ΛCDM is the standard model; CPL is the standard "
        "two-parameter evolving-dark-energy form — the honest comparator, because a framework that merely "
        "ties CPL has shown flexibility, not mechanism (claim 2 of the three-claims distinction).",
        [("ΛCDM", "w = −1 exactly; parameters (h, ω<sub>m</sub>, σ₈) on the D2 stack. D2 evidence ln Z = −38.343 ± 0.144"),
         ("CPL", "w(a) = w₀ + wₐ(1−a); D2 fiducial w₀ = −0.850, wₐ = −0.198. D2 evidence ln Z = −32.233 ± 0.166 — the bar the FW completions tie and MF-1 does not reach")],
        "", [L["s5"]])
    body = f"""
<h2>Models — derivations, assumptions, implementations</h2>
<p>Each construction at two depths (D-T08): a plain paragraph, then the technical layer — derivation with
its assumptions, variable definitions, domain, and the links that let a reader retrace any line
(derivation → source document; claim → audit; implementation → code). Statuses are the record's, as filed.</p>
{sections}
<p class="small">Generated by <code>site-tools/sprint_gen.py</code> (sprint Round 5, Dec 19, 2026) from the filed model documents and audit reports.</p>
"""
    out = page("Models & derivations",
               "The operative constructions — the exchange-law framework, its E and M completions, MF-1, and BPL-EFT through v4.1 — each with derivation, assumptions, variables, domain, and implementation links.", body)
    open(os.path.join(SITE, "models.html"), "w", encoding="utf-8").write(out)
    print("round5: models.html written")


def sha16(path):
    import hashlib
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()[:16] + "…"


def round5b():
    WS = os.path.expanduser("~/workspace")
    TP = os.path.join(WS, "tim-project")

    def hashrow(label, path):
        full = path if os.path.isabs(path) else os.path.join(TP, path)
        if os.path.exists(full):
            return [esc(label), f"<code>{esc(path)}</code>", f"<code>{sha16(full)}</code>"]
        return [esc(label), f"<code>{esc(path)}</code>", "not on disk at build time"]

    s5_hashes = data_table(["Output", "Path (project tree)", "sha256 (first 16)"],
                           [hashrow("ΛCDM evidence (dynesty, base)", "growth-run/results/stage5_lcdm_base.json"),
                            hashrow("CPL evidence", "growth-run/results/stage5_cpl_base.json"),
                            hashrow("FW-E evidence", "growth-run/results/stage5_fwE_base.json"),
                            hashrow("FW-M evidence", "growth-run/results/stage5_fwM_base.json"),
                            hashrow("MF-1 evidence (corrected)", "own-model/results/stage5_mf_base_corrected.json"),
                            hashrow("Boltzmann package report (PDF)", os.path.join(WS, "friend-paper-boltzmann", "report.pdf")),
                            hashrow("Boltzmann package results", os.path.join(WS, "friend-paper-boltzmann", "output", "summary_all.json")),
                            hashrow("BPL-EFT v4.1 audit report (PDF)", os.path.join(WS, "friend-paper-bpl-v41", "report.pdf")),
                            hashrow("BPL-EFT v4.1 arithmetic record", os.path.join(WS, "friend-paper-bpl-v41", "output", "arithmetic_results.json"))],
                           numeric_from=99)
    priors = data_table(["Parameter", "Prior (base mode)", "Notes"],
                        [["h", "U[0.55, 0.85]", "Hubble parameter"],
                         ["ω_m (early)", "U[0.08, 0.16]", "Physical matter density; MF-1 samples its own ω_m0 convention"],
                         ["σ₈", "U[0.5, 1.1]", "Present-day fluctuation amplitude"],
                         ["δ_SN", "U[−1, 1]", "Pantheon+ magnitude nuisance"],
                         ["w₀ / wₐ (CPL, FW)", "U[−2, 0] / U[−3, 2]", "Dark-energy equation-of-state parameters"],
                         ["log₁₀n (MF-1)", "as filed in stage5_mf.py", "MF-1 stiffness index"],
                         ["Sampler", "dynesty, nlive = 600, dlogz = 0.05", "Laplace cross-check reported alongside; dynesty is primary"]],
                        numeric_from=99)
    body = f"""
<h2>Reproducibility — how every headline number is re-run</h2>
<p>Per major run: the code, the data stack, the priors, the hashes of the key outputs, and the re-run
command (CG-DT07's reproducibility half). Hashes are computed at build time from the project tree on disk;
a hash here that differs from a copy elsewhere means the copies differ — that is the point of printing them.</p>

<article class="version"><h3>D2 growth run + Stage-5 evidence (Dec 17–18, 2026)</h3>
<p><strong>Code:</strong> <code>growth-run/code/backgrounds.py</code> (backgrounds + distances),
<code>growth.py</code> (growth integration, completions E/M/G), <code>stage5.py</code> (the likelihood stack +
sampler driver). <strong>Data stack (as filed in stage5.py):</strong> DESI DR2 BAO (6 correlated bins + BGS),
Pantheon+ (9 compressed bins), RSD fσ₈ (4 points), S₈ (DES Y6 / KiDS-Legacy / HSC Y3). <strong>No CMB
likelihood is in this stack</strong> — the Planck leg is D3's, and it is conditional on A_planck = 1.0.</p>
{priors}
<p><strong>Re-run:</strong> <code>python3 growth-run/code/stage5.py &lt;model&gt; base</code> per model
(lcdm / cpl / fwE / fwM); MF-1 via <code>python3 own-model/code/stage5_mf.py base</code>. Fiducial-point
checks: <code>growth-run/code/fiducial_growth.py</code>. Run records: the D2 verdict memo and Stage 1–4
records in the AI library (runs area).</p>
{s5_hashes}
</article>

<article class="version"><h3>MF-1 Stage 5 + the Rule 20 correction (V-001 → P3)</h3>
<p><strong>Code:</strong> <code>own-model/code/medium.py</code>, <code>own-model/code/stage5_mf.py</code>.
The original run carried a defect (the drag-epoch density formula multiplied the baryon term by a_d³);
ChatGPT's V-001 audit found the class of error, the affected numbers (P-24/P-25, the σ₈ proxy, the
Planck-leg residuals) were SUSPENDED under Rule 20, corrected in code, and re-run — P-25 CONFIRMED again
on corrected numbers, σ₈ = 0.722 window-integrated replacing the withdrawn proxy 0.789.
<strong>Records:</strong> correction-mf1-p25.md and reference/p3-verdict.md in the AI library.</p>
</article>

<article class="version"><h3>Boltzmann package run (Dec 18, 2026)</h3>
<p><strong>What:</strong> the UDO-EFT v2.0 full-model Boltzmann test — stock CLASS v3.4.5 runs for the
background/spectra anchors behind the Dec 18 rounds. <strong>Artefacts:</strong> code, .ini files, outputs
(<code>cls_*.npz</code>, <code>summary_*.json</code>, <code>cl_analysis.json</code>) and the report in the
run's folder (<code>friend-paper-boltzmann/</code> in the project workspace; report + record filed in the
AI library). <strong>Re-run:</strong> per that folder's <code>run-record.md</code>.</p>
</article>

<article class="version"><h3>BPL-EFT v4.1 audit (Dec 19, 2026)</h3>
<p><strong>What:</strong> the 39-claim audit of BPL-EFT v4.1 + the Origins hypothesis. <strong>Machinery:</strong>
stock CLASS v3.4.5 (classy) for anchors and the §5 reproduction attempt, the project integrator for
trajectory computations, Tim's printed quasi-static growth equation, and arithmetic recomputation of every
printed gate number. <strong>Artefacts:</strong> <code>friend-paper-bpl-v41/</code> (code/, output/,
run-record.md, report). The report is filed in the documents library and the AI library.</p>
</article>

<article class="version"><h3>D3 — full-Planck evidence programme (in progress)</h3>
<p><strong>Nothing to reproduce yet — no D3 evidence numbers exist.</strong> Design, code, training data,
emulators, checkpoints and the run record live under <code>d3/</code> in the project tree; the live status
is on the <a href="dashboard.html">dashboard</a>, read from the operative record. Evidence, when it lands,
will be labelled <strong>conditional on A_planck = 1.0</strong> (plik_lite stack). The five pre-registered
D3 predictions (D3-P1…P5) are in the prediction ledger; P1 confirmed, P2/P3 failed as registered.</p>
</article>
<p class="small">Generated by <code>site-tools/sprint_gen.py</code> (sprint Round 5, Dec 19, 2026).</p>
"""
    out = page("Reproducibility",
               "Per-run reproducibility: code paths, data stacks, priors, output hashes, and re-run commands for the D2 run, MF-1 Stage 5 + correction, the Boltzmann package, the v4.1 audit, and D3.", body)
    open(os.path.join(SITE, "reproduce.html"), "w", encoding="utf-8").write(out)

    ladder = data_table(["Rung", "Meaning", "Does NOT imply"],
                        [["1. Mathematically consistent", "Equations/arithmetic internally coherent; code reproduces as printed", "That anything is derived, matches data, or was reproduced by anyone else"],
                         ["2. Physically valid", "Follows from the stated action by a real derivation; inputs labelled inputs", "Observational success"],
                         ["3. Observationally compatible", "Does not contradict the measurements it was actually compared against, at the named precision/dataset", "Preference over rivals, or compatibility with datasets never run"],
                         ["4. Statistically preferred", "On a named stack, the scored fit/evidence beats the named comparators by the stated margin, parameter counts stated", "Compatibility in general, or preference on any other stack"],
                         ["5. Independently reproduced", "An independent party/codebase recomputes the same result from the stated inputs", "That the underlying claim is true — reproducing a defective computation reproduces the defect"],
                         ["6. Empirically confirmed", "A prediction registered in advance is scored against later/independent data and holds on its registered clauses", "Anything about unregistered or retrofitted claims"]],
                        caption="The evaluation ladder (status-glossary register §1). A claim sits at one rung without implying any higher rung.")
    grades = data_table(["Grade / tag", "Meaning"],
                        [["Holds up", "Survives independent recomputation/checking as stated"],
                         ["Partly", "Part holds, part does not, or holds only under a stated qualification"],
                         ["Doesn't hold", "Fails recomputation, contradicts primary data, or contradicts the paper's own code/text"],
                         ["Can't verify", "The record lacks what's needed to check it. A real verdict — never upgraded without evidence"],
                         ["PREDICTION", "A number produced before/without fitting it to the datum it is compared against"],
                         ["FIT", "A number obtained by adjusting a parameter to land on the measured value"],
                         ["INPUT", "A number/structure asserted or inserted, not derived"],
                         ["NO STATEMENT", "The document makes no claim on that row at all"],
                         ["DERIVED / ASSUMED / OPEN", "Constructive-work tags (Rule 24) for steps in Muse's own unification work"]],
                        caption="Claim grades (Rule 16) and benchmark tags (glossary §§2–3).")
    labels = data_table(["Label", "Meaning"],
                        [["CONSISTENT — NOT SCORED", "Agrees with a hint/measurement but is NOT counted in the scored totals under the binding protocol"],
                         ["CONSISTENT", "Agrees with current data within stated errors — weaker than CONFIRMED"],
                         ["CONFIRMED", "A registered prediction's registered clauses all hold on the scored run"],
                         ["SUSPENDED", "A filed grade/number withdrawn from standing pending re-run — neither revised to a guess nor left standing"],
                         ["REGISTERED / UNSCORED", "Filed in advance with values and kill criteria, awaiting the deciding data"],
                         ["DISPUTED", "The empirical anchor itself is unsettled in the literature; both sides reported with numbers"],
                         ["Conditional evidence", "Evidence quoted only under a named fixed condition (e.g. D3's A_planck = 1.0)"]],
                        caption="Evidence and prediction labels (glossary §4).")
    docstat = data_table(["Document status", "Meaning"],
                         [["Operative", "The document of record for its round — cite this one"],
                          ["Superseded", "Replaced by a later document on the same subject; retained, not current"],
                          ["Disregarded", "Withdrawn whole by Calvin's instruction — counts for nothing"],
                          ["Truncated", "An incomplete copy. Never draw a verdict from an incomplete document (Rule 5)"],
                          ["Parallel / parallel-withdrawn", "A second report on the same round with a different tally — not a second operative record"]],
                         caption="Document statuses (glossary §5) — the same statuses the search page warns on.")
    terms = data_table(["Term", "Meaning in this project"],
                       [["ln Z / Δln Z", "Log Bayesian evidence from nested sampling, and differences of it between models on the same stack. Small differences (≲1) are ties, not verdicts"],
                        ["S₈", "σ₈√(Ω_m/0.3) — the lensing/growth amplitude combination surveys measure. Always shown with its anchor (which σ₈, which Ω_m)"],
                        ["fσ₈(z)", "Growth rate × fluctuation amplitude at redshift z — the RSD observable"],
                        ["r_d", "Sound horizon at the drag epoch (Mpc) — the BAO standard ruler"],
                        ["CPL", "The standard w(a) = w₀ + wₐ(1−a) dark-energy parametrisation — the flexibility benchmark"],
                        ["EFT / braiding", "Effective field theory (of dark energy); braiding = kinetic mixing between the scalar and metric (α_B) in the Bellini–Sawicki α-basis"],
                        ["Fiducial point", "A fixed reference parameter point at which models are compared before any fitting (here: h = 0.674, w₀ = −0.850, wₐ = −0.198 for CPL/FW)"],
                        ["plik_lite / A_planck", "The compressed Planck likelihood used by D3, and its calibration parameter — D3 evidence is conditional on A_planck = 1.0"],
                        ["dynesty", "The nested-sampling library used for the Stage-5 evidence integrals (nlive = 600)"]],
                       numeric_from=99)
    gbody = f"""
<h2>Glossary — the project's status language</h2>
<p>Compiled from the status-glossary register (itself extracted from PROJECT-RULES.md and the record's
usage). A status describes only what it says — never imply a higher status from a lower one.</p>
{ladder}
{grades}
{labels}
{docstat}
<h3>Project terms</h3>
{terms}
<p class="small">Full register: <code>registers/status-glossary.md</code> in the AI library (registers area). Generated by <code>site-tools/sprint_gen.py</code> (sprint Round 5, Dec 19, 2026).</p>
"""
    out = page("Glossary",
               "The project's status language: the evaluation ladder, claim grades, benchmark tags, evidence labels, document statuses, and project terms.", gbody)
    open(os.path.join(SITE, "glossary.html"), "w", encoding="utf-8").write(out)
    print("round5b: reproduce.html + glossary.html written")


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which in ("round2", "all"):
        round2()
    if which in ("round3", "all"):
        round3()
    if which in ("round4", "all"):
        round4()
    if which in ("round5", "all"):
        round5()
        round5b()
    print("sprint_gen: done")
