#!/usr/bin/env python3
"""Five print-ready handle-wrap directions for the Lawnix LX-30, plus a review board.

Run unsandboxed (Chromium):  ~/.venvs/onetake/bin/python brand/label/variants.py
Outputs brand/label/variants/<n>-<name>.svg (print art, outlined text, mm units),
<n>-<name>.png (flat render) and board.png (flat art + on-handle mockup + phone thumbnail).
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_label import (BLEED, CAP, FACE, HERO, INK, LIME, LOGO, PHRASE, W_H, W_LEN, WHITE,  # noqa: E402
                         chevrons, embed_logo, fit_text, text_path)

OUT = Path(__file__).resolve().parent / "variants"
BI = "BarlowCondensed-BlackItalic.ttf"
BB = "BarlowCondensed-Bold.ttf"
L, H, BF = W_LEN, W_H, W_H - FACE
STEEL = "#C9CCC4"
SPEC = "30\" FRAME  /  304 STAINLESS STEEL  /  LAWNIXINDUSTRY.COM"


def logo(file, x, y, h, uid, mono=None):
    svg, w = embed_logo(file, x, y, h, uid)
    if mono:
        svg = re.sub(r'(<path[^>]*?)fill="#[0-9A-Fa-f]{6}"', lambda m: f'{m.group(1)}fill="{mono}"', svg)
    return svg, w


def hero(x0, x1, color, size_cap=0.84, track=0.6, extra=""):
    """HEAVY DUTY as large as the face allows between x0 and x1, centred vertically."""
    size = fit_text(HERO, BI, x1 - x0, FACE * size_cap / CAP, tracking=track)
    _, w = text_path(HERO, BI, size, 0, 0, tracking=track)
    x = x0 + (x1 - x0 - w) / 2
    d, _ = text_path(HERO, BI, size, x, FACE / 2 + size * CAP / 2, tracking=track)
    return d, size * CAP, x, w


def back(bg, phrase_col, spec_col, mark_file, accent, uid, ticks=False):
    """Back face: LAWN LEVELING RAKE + spec line + mark."""
    p = [f'<rect x="{-BLEED}" y="{FACE}" width="{L + 2 * BLEED}" height="{BF + BLEED}" fill="{bg}"/>']
    mk, mw = logo(mark_file, 12, FACE + (BF - 24) / 2, 24, uid)
    p.append(mk)
    sx = 12 + mw + 14
    size = fit_text(PHRASE, BI, L - sx - 44, BF * 0.56 / CAP)
    d, pw = text_path(PHRASE, BI, size, sx, FACE + 4 + size * CAP)
    p.append(f'<path d="{d}" fill="{phrase_col}"/>')
    ss = fit_text(SPEC, BB, pw, 7.5, tracking=0.4)
    sd, sw = text_path(SPEC, BB, ss, sx, H - 4.5, tracking=0.4)
    p.append(f'<path d="{sd}" fill="{spec_col}"/>')
    p.append(chevrons(sx + max(pw, sw) + 10, FACE + BF / 2 - 7, 14, n=2, color=accent))
    return "".join(p)


def back_mono(bg, ink, uid):
    """Back face with the mark recoloured to one ink (for light backgrounds)."""
    svg = back(bg, ink, ink, "lawnix-mark-black.svg", ink, uid)
    return _mono_mark(svg, ink)


def _mono_mark(svg, ink):
    # only the nested mark <svg> gets recoloured; text paths already use ink
    a = svg.index("<svg"); b = svg.index("</svg>") + 6
    mark = re.sub(r'(<path[^>]*?)fill="#[0-9A-Fa-f]{6}"', lambda m: f'{m.group(1)}fill="{ink}"', svg[a:b])
    return svg[:a] + mark + svg[b:]


def wrap(front: str, back_svg: str, title: str) -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{L + 2 * BLEED}mm" height="{H + 2 * BLEED}mm" '
            f'viewBox="{-BLEED} {-BLEED} {L + 2 * BLEED} {H + 2 * BLEED}"><title>{title}</title>{front}{back_svg}</svg>')


# ---------------------------------------------------------------- 1. PRO SPLIT
def v1():
    """Grid: 12 mm side margins; logo + tagline as one block; 12 mm gap to the divider;
    HEAVY DUTY, LAWN LEVELING RAKE and the spec line share one left edge (X0);
    front and back arrows share one right edge."""
    M, slant = 12.0, FACE * 0.21
    logo_h = 14.0
    _, lw = embed_logo("lawnix-wordmark-white.svg", 0, 0, logo_h, "tmp")
    tag = "POWER  PRECISION  PERFORMANCE"
    # stretch the tagline to the logo's width (minus the TM mark, ~3%)
    tag_w = lw * 0.94
    tag_size = 3.2
    _, raw_w = text_path(tag, BB, tag_size, 0, 0, tracking=0)
    n_gaps = len(tag) - 1
    track = (tag_w - raw_w) / n_gaps
    cap_tag = tag_size * CAP
    group_h = logo_h + 3.4 + cap_tag
    gy = (FACE - group_h) / 2
    split = M + lw + 12.0                     # divider bottom edge
    f = [f'<rect x="{-BLEED}" y="{-BLEED}" width="{L + 2 * BLEED}" height="{FACE + BLEED}" fill="{LIME}"/>',
         f'<path d="M{-BLEED} {-BLEED} L{split + slant} {-BLEED} L{split + slant} 0 L{split} {FACE} L{-BLEED} {FACE} Z" fill="{INK}"/>']
    lg, _ = logo("lawnix-wordmark-white.svg", M, gy, logo_h, "a1")
    f.append(lg)
    td, _ = text_path(tag, BB, tag_size, M + lw * 0.015, gy + logo_h + 3.4 + cap_tag, tracking=track)
    f.append(f'<path d="{td}" fill="{LIME}"/>')
    X0 = split + slant + 10.0                 # shared left edge for the big words
    ch_h = FACE * 0.34
    ch_x = L - M - ch_h * 0.62                # shared right edge for arrows
    size = fit_text(HERO, BI, ch_x - 8 - X0, FACE * 0.78 / CAP, tracking=0.6)   # 78%: stays fully visible on a round tube
    hd, hw = text_path(HERO, BI, size, X0, FACE / 2 + size * CAP / 2, tracking=0.6)
    f.append(f'<path d="{hd}" fill="{INK}"/>')
    f.append(chevrons(ch_x, (FACE - ch_h) / 2, ch_h, n=1, color=INK))
    # back face: one centre line for LX, 30", the phrase and the arrows.
    # The visible back face is y FACE..FACE+FACE (the last 3 mm is the hidden overlap).
    bk = [f'<rect x="{-BLEED}" y="{FACE}" width="{L + 2 * BLEED}" height="{BF + BLEED}" fill="{INK}"/>']
    vis_mid = FACE + FACE / 2
    gap, spec_size = 3.6, 5.2
    spec_cap = spec_size * CAP
    ps = fit_text(PHRASE, BI, ch_x - ch_h * 0.42 - 8 - X0, 21.5 / CAP)
    cap = ps * CAP
    block = cap + gap + spec_cap
    base = vis_mid - block / 2 + cap                 # phrase baseline
    mid = base - cap / 2                             # shared centre line
    pd, pw = text_path(PHRASE, BI, ps, X0, base)
    bk.append(f'<path d="{pd}" fill="{LIME}"/>')
    spec1 = "304 STAINLESS STEEL  /  LAWNIXINDUSTRY.COM"
    ss = min(spec_size, fit_text(spec1, BB, pw, spec_size, tracking=0.5))
    sd, _ = text_path(spec1, BB, ss, X0, base + gap + ss * CAP, tracking=0.5)
    bk.append(f'<path d="{sd}" fill="{WHITE}"/>')
    # LX mark centred on the line, left edge on the margin
    mk_h = cap * 1.25
    mk, mw = logo("lawnix-mark-white.svg", M, mid - mk_h / 2, mk_h, "b1")
    bk.append(mk)
    # big 30" centred in the slot between the mark and the divider, same cap height and baseline as the phrase
    div_x = X0 - 6.0
    num = '30"'
    _, nw = text_path(num, BI, ps, 0, 0, tracking=0.3)
    nx = (M + mw + div_x) / 2 - nw / 2
    nd, _ = text_path(num, BI, ps, nx, base, tracking=0.3)
    bk.append(f'<path d="{nd}" fill="{WHITE}"/>')
    lbl_size = 3.4
    ld, lw2 = text_path("FRAME", BB, lbl_size, 0, 0, tracking=0.9)
    ld, _ = text_path("FRAME", BB, lbl_size, nx + (nw - lw2) / 2, base + gap + lbl_size * CAP, tracking=0.9)
    bk.append(f'<path d="{ld}" fill="{LIME}"/>')
    bk.append(f'<path d="M{div_x + slant * 0.25:.2f} {mid - cap / 2 - 1:.2f} L{div_x - slant * 0.25:.2f} {base + gap + spec_cap + 1:.2f}" stroke="{LIME}" stroke-width="0.9"/>')
    bk.append(chevrons(ch_x - ch_h * 0.42, mid - ch_h / 2, ch_h, n=2, color=LIME))
    return wrap("".join(f), "".join(bk), "Pro Split")


# ---------------------------------------------------------------- 2. FULL VOLT
def v2():
    f = [f'<rect x="{-BLEED}" y="{-BLEED}" width="{L + 2 * BLEED}" height="{FACE + BLEED}" fill="{LIME}"/>']
    # black logo stamp in a skewed tag on the far left
    tag_w = 74
    f.append(f'<path d="M{-BLEED} 4 L{tag_w + 6} 4 L{tag_w - 2} {FACE - 4} L{-BLEED} {FACE - 4} Z" fill="{INK}"/>')
    lg, lw = logo("lawnix-wordmark-white.svg", 8, FACE / 2 - 5.5, 11, "a2")
    f.append(lg)
    d, cap, x, w = hero(tag_w + 10, L - 8, INK, size_cap=0.86, track=0.2)
    f.append(f'<path d="{d}" fill="{INK}"/>')
    # speed slashes after the word
    f.append(chevrons(x + w + 4, FACE * 0.3, FACE * 0.4, n=2, color=INK))
    return wrap("".join(f), back(INK, LIME, WHITE, "lawnix-mark-white.svg", LIME, "b2"), "Full Volt")


# ---------------------------------------------------------------- 3. STEALTH
def v3():
    f = [f'<rect x="{-BLEED}" y="{-BLEED}" width="{L + 2 * BLEED}" height="{FACE + BLEED}" fill="{INK}"/>']
    # precision tick rails top and bottom (every 5 mm, longer every 25 mm)
    for y0, sgn in ((0, 1), (FACE, -1)):
        ticks = "".join(f'M{x} {y0} V{y0 + sgn * (2.6 if x % 25 == 0 else 1.3)} ' for x in range(5, int(L), 5))
        f.append(f'<path d="{ticks}" stroke="{LIME}" stroke-width="0.35"/>')
    lg, lw = logo("lawnix-wordmark-white.svg", 10, FACE / 2 - 8, 15, "a3")
    f.append(lg)
    f.append(f'<path d="M{10 + lw + 8} 7 V{FACE - 7}" stroke="#3a3d34" stroke-width="0.6"/>')
    x0 = 10 + lw + 16
    d, cap, x, w = hero(x0, L - 12, WHITE, size_cap=0.78)
    d_sh, *_ = hero(x0 + 1.4, L - 12 + 1.4, LIME, size_cap=0.78)
    # lime offset shadow under white letters
    f.append(f'<g transform="translate(1.3 1.3)"><path d="{d}" fill="{LIME}"/></g><path d="{d}" fill="{WHITE}"/>')
    return wrap("".join(f), back_mono(LIME, INK, "b3"), "Stealth")


# ---------------------------------------------------------------- 4. SITE GRADE
def v4():
    end = 34.0
    f = [f'<rect x="{-BLEED}" y="{-BLEED}" width="{L + 2 * BLEED}" height="{FACE + BLEED}" fill="{INK}"/>',
         f'<clipPath id="hz"><rect x="{-BLEED}" y="{-BLEED}" width="{end + BLEED}" height="{FACE + BLEED}"/><rect x="{L - end}" y="{-BLEED}" width="{end + BLEED}" height="{FACE + BLEED}"/></clipPath>']
    stripes = "".join(f'<path d="M{x} {-BLEED} l12 0 l-{FACE * 0.5:.1f} {FACE + BLEED} l-12 0 Z"/>' for x in range(-20, int(L) + 40, 24))
    f.append(f'<g clip-path="url(#hz)"><rect x="{-BLEED}" y="{-BLEED}" width="{L + 2 * BLEED}" height="{FACE + BLEED}" fill="{LIME}"/><g fill="{INK}">{stripes}</g></g>')
    lg, lw = logo("lawnix-wordmark-white.svg", end + 8, FACE / 2 - 7.5, 14, "a4")
    f.append(lg)
    x0 = end + 8 + lw + 10
    f.append(f'<rect x="{x0 - 5}" y="4" width="0.8" height="{FACE - 8}" fill="{LIME}"/>')
    d, *_ = hero(x0, L - end - 6, LIME, size_cap=0.8)
    f.append(f'<path d="{d}" fill="{LIME}"/>')
    return wrap("".join(f), back(INK, WHITE, LIME, "lawnix-mark-white.svg", LIME, "b4"), "Site Grade")


# ---------------------------------------------------------------- 5. MEASURE
def v5():
    f = [f'<rect x="{-BLEED}" y="{-BLEED}" width="{L + 2 * BLEED}" height="{FACE + BLEED}" fill="{WHITE}"/>']
    blk = 92.0
    f.append(f'<path d="M{-BLEED} {-BLEED} L{blk + 8} {-BLEED} L{blk} {FACE + 0.1} L{-BLEED} {FACE + 0.1} Z" fill="{LIME}"/>')
    lg, lw = logo("lawnix-wordmark-black.svg", 8, FACE / 2 - 8.5, 13.5, "a5", mono=INK)
    f.append(lg)
    t, _ = text_path("LX-30", BB, 5, 9, FACE / 2 + 13, tracking=0.6)
    f.append(f'<path d="{t}" fill="{INK}"/>')
    # true-scale inch ruler along the bottom edge (25.4 mm per inch, 1/4 in ticks)
    rx0, inch = blk + 10, 25.4
    n_in = int((L - rx0 - 6) // inch)
    ticks, nums = [], []
    for q in range(n_in * 4 + 1):
        x = rx0 + q * inch / 4
        hgt = 5.0 if q % 4 == 0 else (3.0 if q % 2 == 0 else 1.8)
        ticks.append(f"M{x:.2f} {FACE} V{FACE - hgt}")
        if q % 4 == 0 and q:
            nd, nw = text_path(str(q // 4), BB, 3.4, 0, 0)
            nd, _ = text_path(str(q // 4), BB, 3.4, x - nw / 2, FACE - 6.2)
            nums.append(nd)
    f.append(f'<path d="{" ".join(ticks)}" stroke="{INK}" stroke-width="0.35"/><path d="{" ".join(nums)}" fill="{INK}"/>')
    d, *_ = hero(rx0, L - 8, INK, size_cap=0.62)
    # lift the word above the ruler
    f.append(f'<g transform="translate(0 -4.2)"><path d="{d}" fill="{INK}"/></g>')
    return wrap("".join(f), back(INK, LIME, WHITE, "lawnix-mark-white.svg", LIME, "b5"), "Measure")


VARIANTS = [
    ("1-pro-split", "Pro Split", v1, "Brand block + lime field. Clean, premium, closest to the website."),
    ("2-full-volt", "Full Volt", v2, "All-lime front, the word runs almost the whole length. Loudest shelf and thumbnail presence."),
    ("3-stealth", "Stealth", v3, "Black front, white word with a lime offset shadow, precision tick rails. Premium tool feel."),
    ("4-site-grade", "Site Grade", v4, "Lime/black hazard ends, lime word on black. Pro jobsite equipment look."),
    ("5-measure", "Measure", v5, "White front with a true-scale inch ruler: lets buyers measure sand depth in dips. A real feature."),
]


def main():
    from playwright.sync_api import sync_playwright
    OUT.mkdir(exist_ok=True)
    px_w = 2400
    scale = px_w / (L + 2 * BLEED)
    face_px = int((FACE + BLEED) * scale)
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        pg = b.new_page(viewport={"width": px_w, "height": int((H + 2 * BLEED) * scale)})
        for slug, name, fn, desc in VARIANTS:
            svg = fn()
            (OUT / f"{slug}.svg").write_text(svg)
            sized = re.sub(r'width="[\d.]+mm" height="[\d.]+mm"', f'width="{px_w}" height="{int((H + 2 * BLEED) * scale)}"', svg, count=1)
            pg.set_content(f'<html><body style="margin:0">{sized}</body></html>')
            pg.screenshot(path=str(OUT / f"{slug}.png"))
            print("built", slug)
        # board: flat art, on-handle mockup (front face on a shaded tube), phone thumbnail
        rows = []
        for slug, name, fn, desc in VARIANTS:
            png = (OUT / f"{slug}.png").as_uri()
            tube = (f'<div class="tube" style="background-image:url({png})"></div>')
            rows.append(f'''<section><h2>{name}</h2><p>{desc}</p>
              <div class="grid"><div><span>Print art (front face on top, back below)</span><img class="flat" src="{png}"></div>
              <div><span>On the handle (front face)</span>{tube}
              </div></div></section>''')
        css = f"""body{{margin:0;padding:48px;background:#eceee6;font-family:Arial,sans-serif;color:#131312;width:2300px}}
          h1{{font-size:46px;margin:0 0 8px}} .sub{{font-size:22px;color:#555;margin-bottom:30px}}
          section{{background:#fff;border-radius:10px;padding:30px 34px;margin-bottom:28px}}
          h2{{margin:0;font-size:34px}} p{{margin:6px 0 20px;font-size:20px;color:#444}}
          .grid{{display:grid;grid-template-columns:1.25fr 1fr;gap:34px;align-items:start}} span{{display:block;font-size:15px;color:#777;margin-bottom:8px;text-transform:uppercase;letter-spacing:.08em}}
          .flat{{width:100%;display:block;border:1px solid #ddd}}
          .tube{{height:{int(face_px * 950 / px_w)}px;width:950px;border-radius:999px/60px;background-size:950px auto;background-position:0 0;position:relative;
                box-shadow:0 18px 30px rgba(0,0,0,.25)}}
          .tube::after{{content:"";position:absolute;inset:0;border-radius:inherit;background:linear-gradient(180deg,rgba(0,0,0,.55) 0%,rgba(0,0,0,.05) 18%,rgba(255,255,255,.28) 34%,rgba(255,255,255,0) 46%,rgba(0,0,0,.08) 72%,rgba(0,0,0,.6) 100%)}}
          .thumb{{width:180px;height:180px;background:#fff;border:1px solid #ccc;position:relative;overflow:hidden}}
          .mini{{position:absolute;inset:0}} .plate{{position:absolute;left:18px;bottom:16px;width:120px;height:26px;border:3px solid #b9bcb3;border-radius:2px;transform:skewX(-30deg)}}"""
        board = OUT / ".board.html"
        board.write_text(f"<!doctype html><html><head><style>{css}</style></head><body><h1>Lawnix LX-30 handle wrap: 5 directions</h1>"
                         f"<div class='sub'>All exact vector print files with your real logo and outlined text. 400 x 82.8 mm wrap, front face {FACE:.1f} mm tall.</div>{''.join(rows)}</body></html>")
        pg.set_viewport_size({"width": 2396, "height": 1200})
        pg.goto(board.as_uri())
        pg.wait_for_timeout(600)
        pg.screenshot(path=str(OUT / "board.png"), full_page=True)
        board.unlink()
        b.close()


if __name__ == "__main__":
    main()
