#!/usr/bin/env python3
"""Lawnix LX-30 Amazon PDP image stack with the Pro Split handle label.

Draft:  ~/.venvs/onetake/bin/python brand/pdp/build_pdp.py draft
Final:  ~/.venvs/onetake/bin/python brand/pdp/build_pdp.py final   (2000 px, no draft marks)
Product views are true-scale 3D renders from brand/render3d (exact label print art).
Lifestyle slots (04, 05) use photos from brand/pdp/photos/ when present, else a marked placeholder.
"""
import sys
from pathlib import Path

from PIL import Image, ImageOps
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
BRAND = HERE.parent
R = BRAND / "render3d" / "pdp"
PR = HERE / "photoreal" / "v4"
PHOTOS = HERE / "photos"
FONTS = BRAND / "fonts"
LABEL_FLAT = BRAND / "label" / "variants" / "1-pro-split.png"
LOGO_W = (BRAND / "vector" / "logo" / "lawnix-wordmark-white.svg").as_uri()
MODE = sys.argv[1] if len(sys.argv) > 1 else "draft"
S = 2000 if MODE == "final" else 1600
OUT = HERE / MODE
WORK = HERE / ".work"

# Facts used on the slides. Anything marked confirm must match the factory sample before final.
SPEC = {"frame": ("30\"", "10\""), "height": "78\"", "steel": "304 stainless (confirm)", "pole": "3-section pole"}


def prep():
    WORK.mkdir(exist_ok=True)
    # main image: crop the render to the product so it fills ~88% of a square, pure white
    im = Image.open(PR / "main.png").convert("RGB")
    im = im.point(lambda v: 255 if v > 244 else v)          # pure white background for Amazon
    inv = ImageOps.invert(im.convert("L")).point(lambda v: 255 if v > 18 else 0)
    x0, y0, x1, y1 = inv.getbbox()
    side = int(max(x1 - x0, y1 - y0) / 0.88)
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    box = (cx - side // 2, cy - side // 2, cx + side // 2, cy + side // 2)
    canvas = Image.new("RGB", (side, side), "white")
    # paste only the part of the render inside the box, so nothing outside turns black
    sx0, sy0 = max(box[0], 0), max(box[1], 0)
    sx1, sy1 = min(box[2], im.width), min(box[3], im.height)
    canvas.paste(im.crop((sx0, sy0, sx1, sy1)), (sx0 - box[0], sy0 - box[1]))
    canvas.save(WORK / "main-crop.png")
    for f in ("pole-front", "pole-back"):
        p = Image.open(R / f"{f}.png").convert("RGB")
        p.crop((int(p.width * 0.15), int(p.height * 0.35), int(p.width * 0.82), int(p.height * 0.65))).save(WORK / f"{f}-crop.png")
    top = Image.open(R / "top.png").convert("RGB")
    ImageOps.autocontrast(top, cutoff=2).save(WORK / "top-contrast.png")
    # label front face only (top half of the print art, without bleed)
    flat = Image.open(LABEL_FLAT).convert("RGB")
    s = flat.width / 406.0
    flat.crop((round(3 * s), round(3 * s), round(403 * s), round((3 + 39.9) * s))).save(WORK / "label-front.png")
    flat.crop((round(3 * s), round((3 + 39.9) * s), round(403 * s), round((3 + 79.8) * s))).save(WORK / "label-back.png")


def front_extent():
    """Top and bottom of the product in the photo-real front view, mapped to the 1600 px slide."""
    im = Image.open(PR / "front.png").convert("L")
    inv = ImageOps.invert(im).point(lambda v: 255 if v > 30 else 0)
    _, y0, _, y1 = inv.getbbox()
    return round(y0 / im.height * 1600), round(y1 / im.height * 1600)


FRONT_TOP, FRONT_BOT = 0, 0


def u(p):
    return Path(p).as_uri()


CSS = f"""
@font-face {{ font-family: BC; font-weight: 900; font-style: italic; src: url('{(FONTS / 'BarlowCondensed-BlackItalic.ttf').as_uri()}'); }}
@font-face {{ font-family: BC; font-weight: 700; src: url('{(FONTS / 'BarlowCondensed-Bold.ttf').as_uri()}'); }}
@font-face {{ font-family: BM; font-weight: 500; src: url('{(FONTS / 'Barlow-Medium.ttf').as_uri()}'); }}
* {{ margin:0; padding:0; box-sizing:border-box; }}
body {{ width:1600px; height:1600px; position:relative; overflow:hidden; background:#fff; font-family:BM,Arial,sans-serif; color:#131312; zoom:{S / 1600}; }}
.h {{ font-family:BC; font-weight:900; font-style:italic; text-transform:uppercase; line-height:.9; }}
.k {{ font-family:BC; font-weight:700; text-transform:uppercase; letter-spacing:3px; }}
.lime {{ color:#BED62C; }} .ink {{ color:#131312; }}
.abs {{ position:absolute; }}
.bar {{ background:#131312; color:#fff; }}
.tag {{ display:inline-block; background:#BED62C; color:#131312; padding:6px 18px; transform:skewX(-12deg); }}
.tag>span {{ display:inline-block; transform:skewX(12deg); }}
.ph {{ position:absolute; display:flex; align-items:center; justify-content:center; text-align:center; background:repeating-linear-gradient(45deg,#e9ebe2 0 24px,#f3f4ee 24px 48px); color:#5f6457; font:600 30px BM,Arial; padding:40px; border:3px dashed #b3b8a8; }}
.draft {{ position:absolute; right:18px; bottom:14px; font:700 20px Arial; color:#c00; letter-spacing:2px; }}
"""


def photo_or_ph(name, desc, style):
    for ext in (".png", ".jpg"):
        p = PHOTOS / f"{name}{ext}"
        if p.exists():
            return f'<img class="abs" src="{u(p)}" style="{style};object-fit:cover">'
    return f'<div class="ph" style="{style}">PHOTO TO GENERATE<br><br>{desc}</div>'


def s1():
    return f'<img class="abs" src="{u(WORK / "main-crop.png")}" style="inset:0;width:100%;height:100%">'


def s2():
    src = u(HERE / "approved" / "01-main-source.png")
    return f"""
<div class="abs" style="left:0;top:0;width:1600px;height:1080px;overflow:hidden">
  <img src="{src}" style="position:absolute;width:2300px;height:2300px;left:-700px;top:80px"></div>
<div class="abs bar" style="right:0;top:640px;padding:32px 60px 36px 90px;clip-path:polygon(50px 0,100% 0,100% 100%,0 100%)">
  <div class="k lime" style="font-size:26px">The Lawnix handle wrap</div>
  <div class="h" style="font-size:82px;margin-top:6px">Built heavy duty.<br><span class="lime">Looks it too.</span></div></div>
<div class="abs k" style="left:80px;top:1120px;font-size:26px;color:#777">Full wrap, unrolled: front and back</div>
<img class="abs" src="{u(LABEL_FLAT)}" style="left:80px;top:1160px;width:1000px;border:1px solid #ddd">
<div class="abs" style="left:1130px;right:60px;top:1180px;display:flex;flex-direction:column;gap:18px;align-items:flex-start">
  <div class="tag k" style="font-size:25px"><span>Printed wrap, no stickers</span></div>
  <div class="tag k" style="font-size:25px"><span>Brand you can trust</span></div></div>"""


def s3():
    return f"""
<img class="abs" src="{u(PR / 'front.png')}" style="left:-300px;top:0;width:1600px;height:1600px">
<svg class="abs" style="inset:0" width="1600" height="1600" viewBox="0 0 1600 1600"><g stroke="#131312" stroke-width="4" fill="none">
  <path d="M760 {FRONT_TOP} V{FRONT_BOT} M730 {FRONT_TOP} H790 M730 {FRONT_BOT} H790"/></g></svg>
<div class="abs h" style="left:810px;top:720px;font-size:120px">{SPEC['height']}<div class="k" style="font-size:28px;font-style:normal">total height</div></div>
<div class="abs" style="right:60px;top:60px;width:560px;border:3px solid #131312;background:#fff;padding:24px">
  <div class="k" style="font-size:26px;color:#5f7010;margin-bottom:10px">Frame, top view</div>
  <img src="{u(WORK / 'top-contrast.png')}" style="width:100%;height:300px;object-fit:cover;object-position:50% 50%">
  <div class="h" style="font-size:80px;margin-top:10px">{SPEC['frame'][0]} x {SPEC['frame'][1]}</div></div>
<div class="abs" style="right:60px;bottom:90px;display:flex;flex-direction:column;gap:16px;align-items:flex-end">
  <div class="tag k" style="font-size:30px"><span>{SPEC['frame'][0]} wide frame</span></div><div class="tag k" style="font-size:30px"><span>{SPEC['pole']}</span></div></div>"""


def s4():
    return photo_or_ph("in-use", "Homeowner pulling the LX-30 across a lawn, sand in the dips, Pro Split label visible on the pole", "inset:0;width:100%;height:100%") + f"""
<div class="abs bar" style="right:0;top:80px;padding:44px 60px 48px 100px;clip-path:polygon(60px 0,100% 0,100% 100%,0 100%)">
  <div class="h" style="font-size:110px">Fill the dips.<br><span class="lime">Skim the bumps.</span></div>
  <div style="font-size:34px;margin-top:18px;max-width:640px;line-height:1.3;color:#d9dccf">The open frame drops sand into low spots and carries it off the high ones on every pass.</div></div>"""


def s5():
    steps = [("1", "Spread", "Tip sand, topsoil or compost onto low spots."), ("2", "Rake", "Push and pull in long, overlapping passes."), ("3", "Level", "Water it in. Grass grows through a flat lawn.")]
    cards = "".join(f'''<div style="flex:1;display:flex;flex-direction:column;gap:22px">{photo_or_ph("step" + n, f"Step {n}: {t}", "position:relative;height:440px")}
      <div style="display:flex;align-items:center;gap:16px"><div class="tag h" style="font-size:70px;padding:0 22px"><span>{n}</span></div><div class="h" style="font-size:86px">{t}</div></div>
      <div style="font-size:32px;line-height:1.3;color:#3f4438">{d}</div></div>''' for n, t, d in steps)
    return f'''<div class="abs" style="inset:0;background:#f3f4ee"></div>
<div class="abs" style="left:80px;right:80px;top:90px"><div class="k" style="font-size:30px;color:#5f7010">How it works</div>
<div class="h" style="font-size:130px;margin:8px 0 56px">Flat lawn in 3 steps</div><div style="display:flex;gap:50px">{cards}</div></div>'''


def s6():
    pts = [("Open frame", "Three flat stainless bars with open gaps let material fall into the dips."), ("Pivoting bracket", "A U-bracket swings on a through-bolt between two lipped cross plates, so the frame stays flat as you push and pull."),
           (SPEC["pole"], "Assemble by hand, store it short."), ("Foam grip", "Soft, non-slip hold at the top.")]
    rows = "".join(f'<div style="margin-bottom:34px"><div class="h lime" style="font-size:64px">{a}</div><div style="font-size:32px;line-height:1.3;color:#e8eadf;max-width:620px">{b}</div></div>' for a, b in pts)
    return f'''<img class="abs" src="{u(PR / 'frame-soil.png')}" style="left:-300px;top:0;width:1600px;height:1600px;object-fit:cover">
<div class="abs bar" style="right:0;top:0;bottom:0;width:820px;padding:110px 70px 0 170px;clip-path:polygon(130px 0,100% 0,100% 100%,0 100%)">
  <div class="k lime" style="font-size:30px">Built to last</div><div class="h" style="font-size:110px;margin:8px 0 60px">Pro grade parts</div>{rows}
  <img src="{LOGO_W}" style="height:60px;margin-top:10px"></div>'''


def s7():
    items = ["Sand", "Topsoil", "Compost", "Sand and soil mix", "Peat moss blends"]
    li = "".join(f'<div style="display:flex;align-items:center;gap:26px;margin-bottom:30px"><div class="tag" style="padding:2px 16px"><span class="h" style="font-size:54px">&#10003;</span></div><div class="h" style="font-size:80px">{i}</div></div>' for i in items)
    return f'''<img class="abs" src="{u(PR / 'label-soil.png')}" style="left:960px;top:0;width:640px;height:1600px;object-fit:cover;object-position:58% 50%">
<div class="abs" style="left:90px;top:90px"><div class="k" style="font-size:30px;color:#5f7010">Works with</div>
<div class="h" style="font-size:120px;margin:8px 0 60px">Any dry<br>topdressing</div>{li}</div>'''


SLIDES = [("02-label", s2), ("03-dimensions", s3), ("04-in-use", s4), ("05-three-steps", s5), ("06-built-to-last", s6), ("07-works-with", s7)]


def main():
    global FRONT_TOP, FRONT_BOT
    prep()
    FRONT_TOP, FRONT_BOT = front_extent()
    OUT.mkdir(exist_ok=True)
    with sync_playwright() as pw:
        b = pw.chromium.launch(args=["--allow-file-access-from-files"])
        pg = b.new_page(viewport={"width": S, "height": S})
        for name, fn in SLIDES:
            mark = '<div class="draft">DRAFT</div>' if MODE == "draft" and name != "01-main" else ""
            html = WORK / f"{name}.html"
            html.write_text(f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{fn()}{mark}</body></html>")
            pg.goto(html.as_uri()); pg.wait_for_timeout(300)
            pg.screenshot(path=str(OUT / f"{name}.png"))
            Image.open(OUT / f"{name}.png").convert("RGB").save(OUT / f"{name}.jpg", quality=92)
            (OUT / f"{name}.png").unlink()
            print("built", name)
        b.close()


if __name__ == "__main__":
    main()
