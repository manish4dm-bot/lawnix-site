#!/usr/bin/env python3
"""Lawnix LX-30 Amazon image stack (open-frame rake), 2048 x 2048 JPGs.

Renders = renders/*.png (our own Higgsfield images). Text and graphics are HTML
rendered by headless Chromium. Run unsandboxed:
  ~/.venvs/onetake/bin/python brand/product-images/open-frame/build_slides.py
Specs below come from site/content.py; confirm them against the factory sample.
"""
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
R = HERE / "renders"
OUT = HERE / "slides"
FONTS = HERE.parents[1] / "fonts"
LOGO = HERE.parents[1] / "vector" / "logo"
S = 2048

CSS = f"""
@font-face {{ font-family: BC; font-weight: 900; font-style: italic; src: url('{(FONTS / 'BarlowCondensed-BlackItalic.ttf').as_uri()}'); }}
@font-face {{ font-family: BC; font-weight: 700; src: url('{(FONTS / 'BarlowCondensed-Bold.ttf').as_uri()}'); }}
@font-face {{ font-family: BM; font-weight: 500; src: url('{(FONTS / 'Barlow-Medium.ttf').as_uri()}'); }}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
body {{ width: {S}px; height: {S}px; position: relative; overflow: hidden; font-family: BM, Arial, sans-serif; color: #131312; }}
.bg {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }}
.h {{ font-family: BC; font-weight: 900; font-style: italic; text-transform: uppercase; line-height: .9; letter-spacing: -1px; }}
.k {{ font-family: BC; font-weight: 700; text-transform: uppercase; letter-spacing: 4px; }}
.lime {{ color: #BED62C; }}
.panel {{ position: absolute; background: #131312; color: #fff; }}
.tag {{ display: inline-block; background: #BED62C; color: #131312; padding: 10px 26px; transform: skewX(-12deg); }}
.tag > span {{ display: inline-block; transform: skewX(12deg); }}
.logo {{ position: absolute; height: 74px; }}
"""


def img(name):
    return (R / name).as_uri()


def logo(name="lawnix-wordmark-white.svg"):
    return (LOGO / name).as_uri()


def slide_dimensions():
    # positions measured on renders/flatlay.png (2048 px)
    return f"""<img class="bg" src="{img('flatlay.png')}">
<svg style="position:absolute;inset:0" width="{S}" height="{S}" viewBox="0 0 {S} {S}">
  <g stroke="#131312" stroke-width="5" fill="none">
    <path d="M470 357 V1691 M440 357 H500 M440 1691 H500"/>
    <path d="M58 290 H404 M58 260 V320 M404 260 V320"/>
    <path d="M460 1260 H1990 M460 1230 V1290 M1990 1230 V1290"/>
  </g>
</svg>
<div class="h" style="position:absolute;left:510px;top:930px;font-size:150px">30"<div class="k" style="font-size:40px;letter-spacing:3px;font-style:normal">frame width</div></div>
<div class="h" style="position:absolute;left:120px;top:150px;font-size:110px">10"</div>
<div class="h" style="position:absolute;left:1050px;top:1300px;font-size:120px">78" <span class="k" style="font-size:40px;font-style:normal">handle, sets to 50"</span></div>
<div style="position:absolute;right:90px;top:120px;text-align:right">
  <div class="k" style="font-size:44px;color:#5f7010">Built to measure</div>
  <div class="h" style="font-size:150px">LX-30 lawn<br>leveling rake</div>
</div>
<div style="position:absolute;left:560px;right:90px;bottom:110px;display:flex;gap:26px;justify-content:flex-end">
  <div class="tag k" style="font-size:44px"><span>304 stainless</span></div>
  <div class="tag k" style="font-size:44px"><span>Tool-free assembly</span></div>
  <div class="tag k" style="font-size:44px"><span>Center mount</span></div>
</div>"""


def slide_in_use():
    return f"""<img class="bg" src="{img('in-use.png')}">
<div class="panel" style="right:0;top:110px;padding:60px 90px 64px 120px;clip-path:polygon(70px 0,100% 0,100% 100%,0 100%)">
  <div class="h" style="font-size:150px">Fill the dips.<br><span class="lime">Skim the bumps.</span></div>
  <div style="font-size:46px;margin-top:26px;max-width:900px;line-height:1.3;color:#d9dccf">The open frame drops sand into low spots and carries it off the high ones on every pass.</div>
</div>
<img class="logo" src="{logo()}" style="right:90px;bottom:80px">"""


def slide_steps():
    steps = [("1", "Spread", "Tip piles of sand, topsoil or compost onto the low spots.", "in-use.png", "18% 30%"),
             ("2", "Rake", "Push and pull in long, overlapping passes, handle held low.", "in-use.png", "70% 88%"),
             ("3", "Level", "Water it in. The lawn grows through a flat, even surface.", "label-closeup.png", "50% 10%")]
    cards = "".join(f"""<div style="flex:1;display:flex;flex-direction:column;gap:30px">
      <div style="aspect-ratio:1;overflow:hidden;clip-path:polygon(40px 0,100% 0,calc(100% - 40px) 100%,0 100%)"><img src="{img(f)}" style="width:100%;height:100%;object-fit:cover;object-position:{pos};transform:scale(1.9);transform-origin:{pos}"></div>
      <div style="display:flex;align-items:center;gap:22px"><div class="tag h" style="font-size:90px;padding:0 30px"><span>{n}</span></div><div class="h" style="font-size:110px">{t}</div></div>
      <div style="font-size:44px;line-height:1.3;color:#3f4438">{d}</div></div>""" for n, t, d, f, pos in steps)
    return f"""<div style="position:absolute;inset:0;background:#f3f4ee"></div>
<div style="position:absolute;left:110px;right:110px;top:120px">
  <div class="k" style="font-size:46px;color:#5f7010">How it works</div>
  <div class="h" style="font-size:170px;margin:10px 0 70px">Flat lawn in 3 steps</div>
  <div style="display:flex;gap:70px">{cards}</div>
</div>"""


def slide_materials():
    items = ["Sand", "Topsoil", "Compost", "Sand and soil mix", "Peat moss blends"]
    li = "".join(f'<div style="display:flex;align-items:center;gap:34px;margin:0 0 40px"><div class="tag" style="padding:4px 22px"><span class="h" style="font-size:70px">&#10003;</span></div><div class="h" style="font-size:118px">{i}</div></div>' for i in items)
    return f"""<img class="bg" src="{img('label-closeup.png')}" style="object-position:70% 50%">
<div class="panel" style="left:0;top:0;bottom:0;width:1120px;padding:150px 100px;clip-path:polygon(0 0,100% 0,calc(100% - 160px) 100%,0 100%)">
  <div class="k lime" style="font-size:46px">Works with</div>
  <div class="h" style="font-size:150px;margin:10px 0 80px">Any dry<br>topdressing</div>
  <div style="color:#fff">{li}</div>
</div>"""


def slide_build():
    pts = [("304", "stainless steel frame and handle. Rinse it off, it will not rust."),
           ("78\"", "handle reach. Work standing upright, save your back."),
           ("0", "tools to assemble. The handle threads together by hand.")]
    rows = "".join(f'<div style="display:flex;gap:40px;align-items:baseline;margin-bottom:56px"><div class="h lime" style="font-size:170px;min-width:330px">{a}</div><div style="font-size:52px;line-height:1.25;color:#e8eadf;max-width:760px">{b}</div></div>' for a, b in pts)
    return f"""<img class="bg" src="{img('main.png')}" style="object-position:20% 50%;transform:scale(1.15);transform-origin:20% 60%">
<div class="panel" style="right:0;top:0;bottom:0;width:1260px;padding:150px 100px 0 240px;clip-path:polygon(200px 0,100% 0,100% 100%,0 100%)">
  <div class="k lime" style="font-size:46px">Built to last</div>
  <div class="h" style="font-size:150px;margin:10px 0 90px">Pro grade,<br>homeowner priced</div>
  {rows}
  <img src="{logo()}" style="height:80px;margin-top:20px">
</div>"""


SLIDES = {
    "02-dimensions": slide_dimensions,
    "03-in-use": slide_in_use,
    "04-three-steps": slide_steps,
    "05-works-with": slide_materials,
    "06-built-to-last": slide_build,
}


def main():
    OUT.mkdir(exist_ok=True)
    from PIL import Image
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        pg = b.new_page(viewport={"width": S, "height": S})
        for name, fn in SLIDES.items():
            html = HERE / f".{name}.html"
            html.write_text(f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{fn()}</body></html>")
            pg.goto(html.as_uri())
            pg.wait_for_timeout(400)
            png = OUT / f"{name}.png"
            pg.screenshot(path=str(png))
            Image.open(png).convert("RGB").save(OUT / f"{name}.jpg", quality=92)
            png.unlink(); html.unlink()
            print("built", name)
        b.close()
    # main and close-up go straight in as JPGs
    for src, dst in (("main.png", "01-main-white.jpg"), ("label-closeup.png", "07-label-closeup.jpg")):
        Image.open(R / src).convert("RGB").save(OUT / dst, quality=92)


if __name__ == "__main__":
    main()
