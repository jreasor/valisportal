#!/usr/bin/env python3
"""Build the three og:image markup variants from the brand kit."""
import sys
from pathlib import Path

SRC = Path(__file__).resolve().parent.parent / "public" / "valis_logo.svg"
HERE = Path(__file__).resolve().parent

svg = SRC.read_text().strip()
if "<text" in svg or "<image" in svg:
    sys.exit("wordmark no longer self-contained — inspect before use")

HEAD = """<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face{font-family:'IPM';font-weight:400;src:url('fonts/IBMPlexMono-Regular.ttf') format('truetype')}
@font-face{font-family:'IPM';font-weight:500;src:url('fonts/IBMPlexMono-Medium.ttf') format('truetype')}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1200px;height:630px;overflow:hidden}
body{background:#0a0b10;font-family:'IPM',monospace;position:relative}
.scanlines{position:fixed;inset:0;pointer-events:none;background:repeating-linear-gradient(#ffffff05 0 1px,transparent 1px 3px)}
.wordmark svg{display:block;width:100%;height:auto}
.stack{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:52px}
.tagline{color:#19c8f2;font-weight:500;font-size:34px;letter-spacing:.06em}
</style></head><body>
<div class="scanlines"></div>
"""

A_CSS = "<style>.frame{position:absolute;inset:28px;border:1px solid #23242e}</style>"
A_BODY = """<div class="frame"></div>
<div class="stack">
  <div class="wordmark" style="width:820px">%%SVG%%</div>
  <div class="tagline">&gt; the future at your command</div>
</div>"""

B_CSS = "<style>.frame{position:absolute;inset:28px;border:1px solid #23242e}"
B_CSS += ".stack{padding-bottom:36px}"
B_CSS += ".strip{position:absolute;left:0;right:0;bottom:72px;display:flex;justify-content:center;gap:54px;font-size:24px;color:#e9e9f0}"
B_CSS += ".strip b{color:#19c8f2;font-weight:500}</style>"
B_BODY = """<div class="frame"></div>
<div class="stack">
  <div class="wordmark" style="width:700px">%%SVG%%</div>
  <div class="tagline" style="font-size:30px">&gt; the future at your command</div>
</div>
<div class="strip">
  <span><b>&gt;</b>&nbsp;Pixel-Dispatch</span>
  <span><b>&gt;</b>&nbsp;Run Away!</span>
  <span><b>&gt;</b>&nbsp;Vox Domus</span>
</div>"""

C_CSS = "<style>"
C_CSS += ".stack{gap:44px}.wordmark,.stack .wordmark{width:760px}"
C_CSS += ".tagline{text-shadow:0 0 28px rgba(25,200,242,.4)}"
C_CSS += ".boot{position:absolute;top:44px;left:48px;color:#9a9aaf;font-size:25px;letter-spacing:.05em}"
C_CSS += ".cursor{display:inline-block;width:13px;height:26px;background:#19c8f2;vertical-align:-3px;margin-left:8px}"
C_CSS += ".tk{position:absolute;width:26px;height:26px;opacity:.5}"
C_CSS += ".tl{top:24px;left:24px;border-top:2px solid #19c8f2;border-left:2px solid #19c8f2}"
C_CSS += ".tr{top:24px;right:24px;border-top:2px solid #19c8f2;border-right:2px solid #19c8f2}"
C_CSS += ".bl{bottom:24px;left:24px;border-bottom:2px solid #19c8f2;border-left:2px solid #19c8f2}"
C_CSS += ".br{bottom:24px;right:24px;border-bottom:2px solid #19c8f2;border-right:2px solid #19c8f2}"
C_CSS += "</style>"
C_BODY = """<span class="tk tl"></span><span class="tk tr"></span><span class="tk bl"></span><span class="tk br"></span>
<div class="boot">boot&gt; valis<span class="cursor"></span></div>
<div class="stack">
  <div class="wordmark">%%SVG%%</div>
  <div class="tagline">&gt; the future at your command</div>
</div>"""

variants = {
    "a_minimal": A_CSS + "<!--BODY-->" + A_BODY,
    "b_products": B_CSS + "<!--BODY-->" + B_BODY,
    "c_crt": C_CSS + "<!--BODY-->" + C_BODY,
}
for slug, tpl in variants.items():
    assert "%%SVG%%" in tpl or "<!--BODY-->"[:0] == "", slug
    body = tpl.replace("%%SVG%%", svg)
    html = HEAD.replace("<!--BODY-->", "") + body + "\n</body></html>\n"
    out = HERE / f"{slug}.html"
    out.write_text(html)
    assert out.exists() and out.stat().st_size > 15000, slug  # svg alone is ~12kb
    assert "the future at your command" in out.read_text(), slug
print("built:", ", ".join(variants))
