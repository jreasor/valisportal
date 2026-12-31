#!/usr/bin/env python3
"""Screenshot the og markups at 1200x630 with playwright."""
from pathlib import Path
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
VARIANTS = ["a_minimal", "b_products", "c_crt"]
OUT = HERE / "shots"
OUT.mkdir(exist_ok=True)

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1200, "height": 630}, device_scale_factor=1)
    for slug in VARIANTS:
        pg.goto((HERE / f"{slug}.html").as_uri())
        status = pg.evaluate("() => document.fonts.ready.then(() => document.fonts.status)")
        pg.wait_for_timeout(300)
        pg.screenshot(path=str(OUT / f"{slug}.png"))
        print(slug, "fonts:", status)
    b.close()
print("rendered ->", OUT)
