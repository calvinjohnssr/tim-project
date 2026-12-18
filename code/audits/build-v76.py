import markdown, re

src = open('repaired-model-v76.md').read()
body = markdown.markdown(src, extensions=['tables','fenced_code','sane_lists'])

css = """
@page { size: A4; margin: 2.1cm 1.9cm; @bottom-center { content: "Version 7.6 (Repaired Draft) — p. " counter(page) " of " counter(pages); font-size: 8pt; color: #666; font-family: Georgia, serif; } }
body { font-family: Georgia, 'Times New Roman', serif; font-size: 11pt; line-height: 1.5; color: #1a1a1a; max-width: 46em; margin: 0 auto; }
h1 { font-size: 19pt; line-height: 1.25; border-bottom: 2.5px solid #1a1a1a; padding-bottom: 8px; }
h2 { font-size: 14pt; margin-top: 1.5em; border-bottom: 1px solid #bbb; padding-bottom: 3px; }
h3 { font-size: 12pt; }
table { border-collapse: collapse; width: 100%; font-size: 9.3pt; margin: 0.9em 0; }
th, td { border: 1px solid #999; padding: 4px 6px; vertical-align: top; text-align: left; }
th { background: #eee; }
blockquote { border-left: 3.5px solid #b8860b; background: #fdf6e0; margin: 0.9em 0; padding: 0.45em 0.9em; font-size: 10.3pt; }
em { }
a { color: #0b4fa0; text-decoration: underline; }
code { font-family: 'DejaVu Sans Mono', monospace; font-size: 9.5pt; }
hr { border: none; border-top: 1px solid #ccc; }
"""
html = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<title>Superfluid Pressure &amp; Geometric Knot Model — Version 7.6 (Repaired Draft)</title>
<style>{css}</style></head><body>
{body}
</body></html>"""
open('repaired-model-v76.html','w').write(html)
print("HTML bytes:", len(html))

from weasyprint import HTML
HTML(string=html).write_pdf('repaired-model-v76.pdf')
print("PDF written")
