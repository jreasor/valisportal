# og-src — og:image render machinery

Builds the 1200x630 og card (`public/og.png`) from the brand kit:
HTML head template (`build_markups.py`, fonts + scanlines + frame) →
playwright screenshot (`render.py`).

## Regenerate og.png

```bash
# 1. build the markup variants (reads public/valis_logo.svg)
cd og-src && python3 build_markups.py
# 2. render all variants to shots/
cd /tmp && uv run --with playwright python3 ~/repos/valisportal/og-src/render.py
# 3. QA shots/, pick, and copy:
cp og-src/shots/a_minimal.png public/og.png
```

## Where the tagline lives

One string per variant in `build_markups.py` — `A_BODY`, `B_BODY`, `C_BODY`
(`&gt; escaped`). `build_markups.py` asserts the tagline is present in each
output; `render.py` renders every variant in its `VARIANTS` list.

## Track in git

Machinery only: `build_markups.py`, `render.py`, `fonts/` (OFL-licensed IBM
Plex Mono TTFs). Byproducts (`.html` variants, `shots/`, `.DS_Store`) stay
untracked — regenerate via the recipe above.
