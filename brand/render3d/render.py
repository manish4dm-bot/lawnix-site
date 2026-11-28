#!/usr/bin/env python3
"""Render scene.html views headlessly. Run unsandboxed:
  ~/.venvs/onetake/bin/python brand/render3d/render.py <out.png> "<query string>"
"""
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
out, query = sys.argv[1], sys.argv[2]
size = 2048
w = h = None
for part in query.split("&"):
    if part.startswith("size="):
        size = int(part[5:])
    if part.startswith("w="):
        w = int(part[2:])
    if part.startswith("h="):
        h = int(part[2:])
w, h = w or size, h or size
with sync_playwright() as pw:
    b = pw.chromium.launch(args=["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--allow-file-access-from-files"])
    pg = b.new_page(viewport={"width": w, "height": h})
    pg.on("console", lambda m: print("console:", m.text) if m.type == "error" else None)
    pg.on("pageerror", lambda e: print("pageerror:", e))
    pg.goto((HERE / "scene.html").as_uri() + "?" + query)
    pg.wait_for_function("window.__done === true", timeout=180000)
    pg.locator("canvas").screenshot(path=out)
    b.close()
print("rendered", out)
