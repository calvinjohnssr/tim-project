#!/usr/bin/env python3
"""Tim Project site build — Round 1 engineering foundation (Dec 19, 2026).

Single source of truth: site/data.json (+ ai/manifest.json). This build:
  1. validates data.json (validate_data.py) — FAIL-CLOSED: any error, no build;
  2. applies the shared site chrome (navigation + footer) from the single
     template in this file into every HTML page (root pages + docs/ viewer
     pages), between TP-NAV / TP-FOOT markers — re-running is idempotent;
  3. regenerates publication-manifest.json from the tree, with a build
     section (timestamp, tool, data.json hash, inventory hash);
  4. runs the internal link check (check_links.py) and reports.

The chrome is deliberately self-styled (a scoped <style> in the nav block) so
it renders identically on pages that use theme.css and on ai.html, which
carries inline styles. _headers is not page chrome and is never touched.

Dec 20, 2026 (site quality audit fix list): the build also injects the
TP-META sharing block (full og:/twitter: set + favicon links, absolute
primary-host URLs) into every page and gates on it (validate_data.py
--pages, fail-closed), writes robots.txt, and generates sitemap.xml
from the publication manifest's page paths.

Usage:
  build.py [--site DIR] [--chrome-only] [--skip-links]
Exit 0 = built and clean; 1 = gate failed (nothing deployed by this tool —
deployment is a separate, verified step: cf.py deploy + gh.py push-site).
"""
import hashlib
import json
import os
import re
import subprocess
import sys
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import d3_status  # noqa: E402 — canonical D3 validation + reduction (S-4/S-5/S-6)

_D3REC = None


def _d3_record(data: dict) -> dict:
    """The one canonical D3 status record for this build (computed once).
    Project root = parent of site-tools/; artefacts live in <root>/d3/."""
    global _D3REC
    if _D3REC is None:
        root = os.path.abspath(os.path.join(HERE, ".."))
        _D3REC = d3_status.reduce_status(root, data.get("d3_status", {}))
    return _D3REC

HERE = os.path.dirname(os.path.abspath(__file__))
NAV_BEGIN, NAV_END = "<!-- TP-NAV:BEGIN -->", "<!-- TP-NAV:END -->"
FOOT_BEGIN, FOOT_END = "<!-- TP-FOOT:BEGIN -->", "<!-- TP-FOOT:END -->"
META_BEGIN, META_END = "<!-- TP-META:BEGIN -->", "<!-- TP-META:END -->"
PRIMARY = "https://tim-project.pages.dev/"
DEFAULT_DESC = ("The Tim Project — the public record of an independent fact-check of a "
                "claimed unified theory: every version checked, every number recomputed, "
                "every correction on the record.")

STYLE = """<style>
.tp-nav{font-family:system-ui,-apple-system,"Segoe UI",sans-serif}
.tp-check{position:absolute;width:1px;height:1px;opacity:0}
.tp-check:focus-visible~.tp-bar .tp-menubtn{outline:2px solid #63b9de;outline-offset:2px}
.tp-bar{background:#0e1626;border-bottom:1px solid #263453;padding:.45rem 1rem;font-size:.92rem}
.tp-bar-inner{max-width:880px;margin:0 auto;display:flex;gap:.6rem;align-items:center;min-height:44px}
.tp-brand{color:#eaf0fa;font-weight:600;white-space:nowrap}
.tp-here{color:#9dacc9;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.tp-here::before{content:"·";margin-right:.6rem;color:#3d5178}
.tp-links{display:none}
.tp-menubtn{margin-left:auto;min-height:44px;display:inline-flex;align-items:center;gap:.55rem;padding:0 .95rem;color:#eaf0fa;border:1px solid #263453;border-radius:999px;cursor:pointer;user-select:none;-webkit-user-select:none;font-size:.95rem}
.tp-menubtn:hover{border-color:#63b9de}
.tp-burger{width:16px;height:2px;background:#eaf0fa;position:relative;display:inline-block;flex:none}
.tp-burger::before,.tp-burger::after{content:"";position:absolute;left:0;width:16px;height:2px;background:#eaf0fa}
.tp-burger::before{top:-5px}
.tp-burger::after{top:5px}
.tp-scrim{position:fixed;inset:0;background:rgba(4,8,16,.55);z-index:1100;opacity:0;pointer-events:none;transition:opacity .28s ease;cursor:pointer}
.tp-check:checked~.tp-scrim{opacity:1;pointer-events:auto}
.tp-drawer{position:fixed;top:0;left:0;bottom:0;width:min(320px,86vw);background:#0e1626;border-right:1px solid #263453;z-index:1200;transform:translateX(-106%);visibility:hidden;transition:transform .28s ease,visibility 0s linear .28s;overflow-y:auto;-webkit-overflow-scrolling:touch;padding-bottom:calc(1rem + env(safe-area-inset-bottom));font-size:.92rem;box-sizing:border-box}
.tp-check:checked~.tp-drawer{transform:translateX(0);visibility:visible;transition:transform .28s ease}
.tp-drawer-head{display:flex;align-items:center;justify-content:space-between;gap:.6rem;padding:.55rem .6rem .55rem 1.1rem;border-bottom:1px solid #263453;position:sticky;top:0;background:#0e1626}
.tp-drawer-title{color:#eaf0fa;font-weight:600}
.tp-close{min-height:44px;display:inline-flex;align-items:center;padding:0 .75rem;color:#eaf0fa;border:1px solid #263453;border-radius:999px;cursor:pointer;user-select:none;-webkit-user-select:none;white-space:nowrap}
.tp-close:hover{border-color:#63b9de}
.tp-group-name{margin:1.05rem 1.1rem .3rem;color:#5f7194;font-size:.76rem;letter-spacing:.09em;text-transform:uppercase}
.tp-drawer a{display:flex;align-items:center;min-height:44px;padding:.5rem 1.1rem;color:#9dacc9;text-decoration:none;font-size:1rem;border-left:3px solid transparent;box-sizing:border-box}
.tp-drawer a:hover{color:#eaf0fa;background:#16223c}
.tp-drawer a.active{color:#eaf0fa;border-left-color:#63b9de;background:#16223c}
@media (min-width:1024px){
.tp-check{display:none}
.tp-menubtn,.tp-drawer,.tp-scrim,.tp-here{display:none}
.tp-links{display:flex;flex-wrap:wrap;gap:.4rem .9rem;align-items:center}
.tp-links a{color:#9dacc9;text-decoration:none;padding:.15rem .55rem;border:1px solid transparent;border-radius:999px}
.tp-links a:hover{color:#eaf0fa;border-color:#263453}
.tp-links a.active{color:#eaf0fa;border-color:#63b9de}
}
@media (prefers-reduced-motion:reduce){
.tp-drawer,.tp-scrim{transition:none}
}
@media print{
.tp-menubtn,.tp-drawer,.tp-scrim{display:none}
}
.tp-foot{background:#0e1626;border-top:1px solid #263453;color:#9dacc9;padding:1.1rem 1rem 1.4rem;margin-top:2.5rem;font-family:system-ui,-apple-system,"Segoe UI",sans-serif;font-size:.9rem;line-height:1.55}
.tp-foot .tp-wrap{max-width:880px;margin:0 auto}
.tp-foot a{color:#63b9de;text-decoration:none}
.tp-foot p{margin:.3rem 0}
</style>"""

LINKS = [
    ("home", "Home", "index.html"),
    ("dashboard", "Dashboard", "dashboard.html"),
    ("search", "Search", "search.html"),
    ("explore", "Explore", "explore.html"),
    ("sparc", "SPARC explorer", "sparc-explorer.html"),
    ("journey", "Journey", "journey.html"),
    ("models", "Models", "models.html"),
    ("reproduce", "Reproduce", "reproduce.html"),
    ("glossary", "Glossary", "glossary.html"),
    ("docs", "Documents", "docs.html"),
    ("ai", "AI library", "ai.html"),
    ("code", "Code space", "code/index.html"),
    ("digest", "Digest", "digest.txt"),
]


def active_key(relpath: str) -> str:
    if relpath == "index.html":
        return "home"
    if relpath == "dashboard.html":
        return "dashboard"
    if relpath == "search.html":
        return "search"
    if relpath == "explore.html":
        return "explore"
    if relpath == "sparc-explorer.html":
        return "sparc"
    if relpath == "journey.html":
        return "journey"
    if relpath == "models.html":
        return "models"
    if relpath == "reproduce.html":
        return "reproduce"
    if relpath == "glossary.html":
        return "glossary"
    if relpath == "ai.html":
        return "ai"
    if relpath == "docs.html" or relpath.startswith("docs/"):
        return "docs"
    if relpath == "code/index.html":
        return "code"
    return ""


GROUPS = [
    ("Start", ["home", "dashboard", "search"]),
    ("The Research", ["explore", "sparc", "journey", "models", "reproduce", "glossary"]),
    ("The Record", ["docs", "ai", "code", "digest"]),
]

# Progressive enhancement only: the drawer opens/closes without JS via the
# checkbox + <label> mechanism; this script merely adds Esc-to-close.
NAV_SCRIPT = ("<script>document.addEventListener('keydown',function(e){"
              "if(e.key==='Escape'){var t=document.getElementById('tp-menu-toggle');"
              "if(t&&t.checked){t.checked=false;}}});</script>")


def nav_block(prefix: str, active: str) -> str:
    linkmap = {k: (label, target) for k, label, target in LINKS}

    def anchor(key: str) -> str:
        label, target = linkmap[key]
        cls = ' class="active"' if key == active else ""
        aria = ' aria-current="page"' if key == active else ""
        return f'<a href="{prefix}{target}"{cls}{aria}>{label}</a>'

    inline = "".join(anchor(k) for k, _l, _t in LINKS)
    groups = []
    for gname, keys in GROUPS:
        groups.append(f'<div class="tp-group"><p class="tp-group-name">{gname}</p>'
                      + "".join(anchor(k) for k in keys) + "</div>")
    here = ""
    if active in linkmap:
        here = f'<span class="tp-here">{linkmap[active][0]}</span>'
    return (f'{NAV_BEGIN}\n<div class="tp-nav">'
            '<input class="tp-check" type="checkbox" id="tp-menu-toggle" aria-label="Site menu">'
            '<div class="tp-bar"><div class="tp-bar-inner">'
            '<span class="tp-brand">The Tim Project</span>' + here
            + '<span class="tp-links">' + inline + "</span>"
            '<label class="tp-menubtn" for="tp-menu-toggle">'
            '<span class="tp-burger" aria-hidden="true"></span>Menu</label>'
            "</div></div>"
            '<label class="tp-scrim" for="tp-menu-toggle" aria-hidden="true"></label>'
            '<nav class="tp-drawer" aria-label="Site">'
            '<div class="tp-drawer-head"><span class="tp-drawer-title">The Tim Project</span>'
            '<label class="tp-close" for="tp-menu-toggle">&#10005;&nbsp;Close</label></div>'
            + "".join(groups)
            + "</nav></div>\n" + STYLE + "\n" + NAV_SCRIPT + f"\n{NAV_END}")


def foot_block(prefix: str, data: dict) -> str:
    dc = data["document_counts"]
    lib = data["ai_markdown_library"]
    cs = data["code_space"]
    # D3 stamp from the canonical derived record (S-6), not from the
    # d3_status narrative: the derived record governs.
    prog = _d3_record(data)["programme"]
    stats = (f'Documents: {dc["total"]} ({dc["tim"]} by Tim / {dc["Muse"]} by Muse) · '
             f'AI library: {lib["file_count"]} files · Code space: {cs["files"]} source files · '
             f'D3: {prog["state"]} — {prog["stage_display"]} · Record generated {data["generated"]}')
    links = " · ".join(f'<a href="{prefix}{t}">{label}</a>' for _k, label, t in LINKS)
    return (f"{FOOT_BEGIN}\n<footer class=\"tp-foot\"><div class=\"tp-wrap\">"
            f"<p><strong style=\"color:#eaf0fa\">The Tim Project</strong> — public reference. "
            f"Every version checked. Every number recomputed. Every correction on the record — including ours.</p>"
            f"<p>{stats}</p>"
            f"<p>{links}</p>"
            f"<p>Numbers are copied from the filed project record; where the record carries two tallies, "
            f"the operative one is shown and the reconciliation noted. Chrome generated by "
            f"site-tools/build.py from data.json, the single source of truth.</p>"
            f"</div></footer>\n{FOOT_END}")


def stat_values(data: dict) -> dict:
    dc = data["document_counts"]
    lib = data["ai_markdown_library"]
    cs = data["code_space"]
    prog = _d3_record(data)["programme"]
    return {
        "documents": str(dc["total"]),
        "documents_tim": str(dc["tim"]),
        "documents_claude": str(dc["Muse"]),
        "ai_files": str(lib["file_count"]),
        "ai_tim": str(lib["tim_files"]),
        "ai_claude": str(lib["claude_files"]),
        "code_files": str(cs["files"]),
        "claims": str(len(data["claims_ledger"])),
        "predictions": str(len(data["predictions_ledger"])),
        "generated": str(data["generated"]),
        "d3_state": str(prog["state"]),
        "d3_stage": prog["stage_display"],
    }


def apply_stats(src: str, stats: dict) -> str:
    """Fill <span data-stat="key">…</span> placeholders from data.json.

    This is the record-synchronization mechanism for summary numbers that
    live in page prose: the prose carries the placeholder once, and every
    build rewrites its contents from the single source of truth."""
    def repl(m):
        key = m.group(1)
        if key in stats:
            return f'<span data-stat="{key}">{stats[key]}</span>'
        return m.group(0)
    return re.sub(r'<span data-stat="([a-z0-9_]+)">[^<]*</span>', repl, src)


def apply_chrome(site: str, data: dict) -> int:
    changed = 0
    targets = []
    for name in os.listdir(site):
        if name.endswith(".html"):
            targets.append(name)
    docs_dir = os.path.join(site, "docs")
    if os.path.isdir(docs_dir):
        for name in os.listdir(docs_dir):
            if name.endswith(".html"):
                targets.append(os.path.join("docs", name))
    code_index = os.path.join("code", "index.html")
    if os.path.exists(os.path.join(site, code_index)):
        targets.append(code_index)
    for rel in sorted(targets):
        path = os.path.join(site, rel)
        src = open(path, encoding="utf-8").read()
        prefix = "../" if (rel.startswith("docs/") or rel.startswith("code/")) else ""
        nav = nav_block(prefix, active_key(rel))
        foot = foot_block(prefix, data)
        stats = stat_values(data)
        out = src
        # nav: replace marked block, else insert right after <body...>
        # NOTE: replacements go through lambdas — a plain string replacement
        # would let re.sub interpret backslash escapes in the chrome text
        # (a CSS "\00B7" once became a NUL byte in every page, Dec 19, 2026).
        if NAV_BEGIN in out:
            out = re.sub(re.escape(NAV_BEGIN) + r".*?" + re.escape(NAV_END),
                         lambda m: nav, out, flags=re.S)
        else:
            out, n = re.subn(r"(<body[^>]*>)", lambda m: m.group(1) + "\n" + nav, out, count=1)
            if n == 0:
                print(f"  WARN: no <body> in {rel}; nav skipped")
        # footer: replace marked block, else replace existing <footer>, else insert before </body>
        if FOOT_BEGIN in out:
            out = re.sub(re.escape(FOOT_BEGIN) + r".*?" + re.escape(FOOT_END),
                         lambda m: foot, out, flags=re.S)
        elif "<footer" in out:
            out = re.sub(r"<footer.*?</footer>", lambda m: foot, out, count=1, flags=re.S)
        else:
            out = out.replace("</body>", foot + "\n</body>", 1)
        out = apply_stats(out, stats)
        if out != src:
            open(path, "w", encoding="utf-8").write(out)
            changed += 1
    return changed


def page_targets(site: str):
    """(relpath, prefix) for every HTML page the build decorates:
    root pages, docs/ viewers, and the code space front door."""
    pages = []
    for name in sorted(os.listdir(site)):
        if name.endswith(".html"):
            pages.append((name, ""))
    docs_dir = os.path.join(site, "docs")
    if os.path.isdir(docs_dir):
        for name in sorted(os.listdir(docs_dir)):
            if name.endswith(".html"):
                pages.append((os.path.join("docs", name), "../"))
    code_index = os.path.join("code", "index.html")
    if os.path.exists(os.path.join(site, code_index)):
        pages.append((code_index, "../"))
    return pages


def page_url(rel: str) -> str:
    rel = rel.replace(os.sep, "/")
    if rel == "index.html":
        return PRIMARY
    return PRIMARY + rel


def meta_block(rel: str, prefix: str, title: str, desc: str) -> str:
    url = page_url(rel)
    og_type = "article" if rel.replace(os.sep, "/").startswith("docs/") else "website"
    img = PRIMARY + "og-image.png"
    lines = [
        META_BEGIN,
        '<meta property="og:site_name" content="The Tim Project">',
        f'<meta property="og:type" content="{og_type}">',
        f'<meta property="og:title" content="{title}">',
        f'<meta property="og:description" content="{desc}">',
        f'<meta property="og:url" content="{url}">',
        f'<meta property="og:image" content="{img}">',
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        '<meta property="og:image:alt" content="The Tim Project — Can one framework explain the dark universe?">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<meta name="twitter:title" content="{title}">',
        f'<meta name="twitter:description" content="{desc}">',
        f'<meta name="twitter:image" content="{img}">',
        f'<link rel="icon" href="{prefix}favicon.ico" sizes="any">',
        f'<link rel="icon" type="image/svg+xml" href="{prefix}favicon.svg">',
        f'<link rel="apple-touch-icon" href="{prefix}apple-touch-icon.png">',
        '<meta name="theme-color" content="#0e1626">',
        META_END,
    ]
    return "\n".join(lines)


def apply_meta(site: str) -> int:
    """Inject the TP-META sharing block into every page's <head>.

    Any pre-existing og:/twitter: tags are stripped first (older docs
    pages carried a partial 3-tag set), so the generated block is the
    single sharing record per page. Title/description are read from the
    page itself; URLs are absolute on the primary host."""
    changed = 0
    for rel, prefix in page_targets(site):
        path = os.path.join(site, rel)
        src = open(path, encoding="utf-8").read()
        m = re.search(r"<title>(.*?)</title>", src, re.S)
        title = m.group(1).strip() if m else "The Tim Project"
        m = re.search(r'<meta name="description" content="(.*?)"', src, re.S)
        desc = m.group(1).strip() if m else DEFAULT_DESC
        out = re.sub(re.escape(META_BEGIN) + r".*?" + re.escape(META_END) + r"\n?",
                     "", src, flags=re.S)
        out = re.sub(r'<meta (?:property="og:|name="twitter:)[^>]*>[ \t]*\n?', "", out)
        out = out.replace("</head>", meta_block(rel, prefix, title, desc) + "\n</head>", 1)
        if out != src:
            open(path, "w", encoding="utf-8").write(out)
            changed += 1
    return changed


def write_robots(site: str) -> None:
    open(os.path.join(site, "robots.txt"), "w", encoding="utf-8").write(
        "User-agent: *\nAllow: /\n\n"
        "Sitemap: https://tim-project.pages.dev/sitemap.xml\n")


def write_sitemap(site: str, manifest: dict) -> None:
    """sitemap.xml from the publication manifest's HTML page paths,
    as absolute URLs on the primary host."""
    pages = sorted(p for p in manifest["files"]
                   if p.endswith(".html") and p != "404.html")
    lines = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for p in pages:
        lines.append(f"  <url><loc>{page_url(p)}</loc></url>")
    lines.append("</urlset>")
    open(os.path.join(site, "sitemap.xml"), "w", encoding="utf-8").write(
        "\n".join(lines) + "\n")


def regen_manifest(site: str, data: dict, built_at: str) -> dict:
    mpath = os.path.join(site, "publication-manifest.json")
    old = json.load(open(mpath, encoding="utf-8")) if os.path.exists(mpath) else {}
    files = {}
    for root, dirs, fnames in os.walk(site):
        dirs.sort()
        for fn in sorted(fnames):
            p = os.path.join(root, fn)
            rel = os.path.relpath(p, site)
            if rel in (".last-update.json", "publication-manifest.json"):
                continue
            files[rel] = hashlib.sha256(open(p, "rb").read()).hexdigest()
    inventory = hashlib.sha256(
        "\n".join(f"{p}:{h}" for p, h in sorted(files.items())).encode()).hexdigest()
    data_hash = hashlib.sha256(open(os.path.join(site, "data.json"), "rb").read()).hexdigest()
    manifest = {
        "kind": old.get("kind", "publication-manifest"),
        "generated": built_at,
        "scope": old.get("scope", ""),
        "integrity_note": old.get("integrity_note", ""),
        "cloudflare_bundle_exclusions": old.get("cloudflare_bundle_exclusions",
                                                ["AZURE-RUNBOOK.md", ".last-update.json", "comms/"]),
        "file_count": len(files),
        "files": files,
        "build": {
            "tool": "site-tools/build.py (Round 1 pipeline, Dec 19, 2026)",
            "built_at": built_at,
            "data_json_sha256": data_hash,
            "inventory_sha256": inventory,
        },
    }
    json.dump(manifest, open(mpath, "w", encoding="utf-8"), indent=1, sort_keys=False)
    return manifest


def main() -> int:
    args = sys.argv[1:]
    site = os.path.abspath(os.path.join(HERE, "..", "site"))
    if "--site" in args:
        site = os.path.abspath(args[args.index("--site") + 1])
    chrome_only = "--chrome-only" in args

    # Gate 1: validate (fail closed)
    r = subprocess.run([sys.executable, os.path.join(HERE, "validate_data.py"), site])
    if r.returncode != 0:
        print("BUILD ABORTED: data.json validation failed — nothing built, nothing to deploy.")
        return 1

    data = json.load(open(os.path.join(site, "data.json"), encoding="utf-8"))

    # Gate 0: D3 artefact validation (C3/C4 hardening, Dec 20, 2026) —
    # the canonical reduction's publication blockers fail the build
    # closed (S-4): a malformed or missing mandatory D3 artefact
    # (emu_lcdm.json, any present emu_<model>.json, fwm_gates.json, a
    # Stage D evidence artefact) blocks certification of the build.
    # No degraded-publication policy is in force.
    _rec = _d3_record(data)
    if _rec["publication_blockers"]:
        for b in _rec["publication_blockers"]:
            print(f"BUILD ABORTED: D3 publication blocker [{b['code']}] "
                  f"{b['artifact']}: {b['message']}")
        return 1

    built_at = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    changed = apply_chrome(site, data)
    print(f"build: chrome applied; {changed} page(s) changed")
    meta_changed = apply_meta(site)
    print(f"build: sharing meta applied; {meta_changed} page(s) changed")

    # Gate 2: every generated page carries the full sharing set (fail closed)
    r = subprocess.run([sys.executable, os.path.join(HERE, "validate_data.py"),
                        "--pages", site])
    if r.returncode != 0:
        print("BUILD ABORTED: page-meta gate failed — sharing set incomplete.")
        return 1

    # Gate 3: structure gate (hardened validator, Dec 20, 2026 design ship) —
    # checks A (duplicate ids), C (component cardinality), D (heading
    # hierarchy), E (fragment integrity), F (JS-independent navigation),
    # profile design-v2 (the single-scroll homepage's component set).
    # Fail-closed: any error, no build.
    r = subprocess.run([sys.executable, os.path.join(HERE, "validate_data.py"),
                        "--structure", site, "--profile", "design-v2"])
    if r.returncode != 0:
        print("BUILD ABORTED: structure gate failed — see errors above.")
        return 1

    if not chrome_only:
        write_robots(site)
        manifest = regen_manifest(site, data, built_at)
        write_sitemap(site, manifest)
        manifest = regen_manifest(site, data, built_at)
        print(f"build: publication manifest regenerated — {manifest['file_count']} files, "
              f"inventory {manifest['build']['inventory_sha256'][:12]}…")
        if "--skip-links" not in args:
            r = subprocess.run([sys.executable, os.path.join(HERE, "check_links.py"), site])
            if r.returncode != 0:
                print("BUILD WARNING: link check found breakage (see above).")
                return 1
    print("build: OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
