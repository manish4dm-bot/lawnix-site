#!/usr/bin/env python3
"""Print-ready Lawnix handle wrap and plate engraving, built from the real logo vectors.

Run with a Python that has fontTools:  ~/.venvs/onetake/bin/python brand/label/build_label.py

Outputs (brand/label/out/):
  handle-wrap-lx30.svg      full-colour wrap, all text outlined, sizes in mm
  handle-wrap-lx30-dieline.svg  same, with bleed/trim/overlap guides for the printer
  plate-engraving-lx30.svg  one-colour wordmark for laser engraving on the plate
All dimensions are assumptions until the factory confirms the tube diameter (see SPEC).
"""
from __future__ import annotations

import re
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

HERE = Path(__file__).resolve().parent
BRAND = HERE.parent
FONTS = BRAND / "fonts"
LOGO = BRAND / "vector" / "logo"
OUT = HERE / "out"

LIME, INK, WHITE = "#BED62C", "#131312", "#FFFFFF"

# ---- physical spec (mm). Confirm TUBE_D with the factory before printing. ----
TUBE_D = 25.4                    # handle tube outer diameter (1 inch assumed)
CIRC = 3.14159 * TUBE_D          # 79.8 mm
OVERLAP = 3.0                    # glue/shrink overlap
W_LEN = 400.0                    # label length along the handle
W_H = round(CIRC + OVERLAP, 1)   # 82.8 mm unrolled height
FACE = CIRC / 2                  # one visible face of the tube, 39.9 mm
BLEED = 3.0

HERO = "HEAVY DUTY"              # front face, as large as the tube allows (owner's choice)
PHRASE = "LAWN LEVELING RAKE"   # back face: top Amazon search phrase for the category
SPEC_LINE = "30\" FRAME  /  304 STAINLESS STEEL  /  LAWNIXINDUSTRY.COM"
CAP = 0.70                       # Barlow Condensed cap height as a share of the font size


def text_path(text: str, font_file: str, size_mm: float, x: float, y: float, tracking: float = 0.0) -> tuple[str, float]:
    """Outline text as one SVG path. Baseline at y, starting at x. Returns (d, advance width)."""
    font = TTFont(FONTS / font_file)
    gs = font.getGlyphSet()
    cmap = font.getBestCmap()
    upm = font["head"].unitsPerEm
    s = size_mm / upm
    hmtx = font["hmtx"]
    d_parts, cx = [], x
    for ch in text:
        name = cmap.get(ord(ch))
        if name is None:
            continue
        pen = SVGPathPen(gs)
        gs[name].draw(TransformPen(pen, (s, 0, 0, -s, cx, y)))
        d_parts.append(pen.getCommands())
        cx += hmtx[name][0] * s + tracking
    return " ".join(p for p in d_parts if p), cx - x - tracking


def fit_text(text, font_file, max_w, max_size, tracking=0.0):
    """Largest size (<= max_size) at which the text fits max_w."""
    _, w = text_path(text, font_file, max_size, 0, 0, tracking)
    return min(max_size, max_size * max_w / w)


def embed_logo(file: str, x: float, y: float, h: float, uid: str) -> tuple[str, float]:
    """Nest a logo SVG at (x, y) with height h. Renames ids so several can coexist."""
    src = (LOGO / file).read_text()
    vb = [float(v) for v in re.search(r'viewBox="([^"]+)"', src).group(1).split()]
    w = h * vb[2] / vb[3]
    inner = re.sub(r"^<svg[^>]*>", "", src).replace("</svg>", "").replace("<title>Lawnix</title>", "")
    inner = inner.replace('id="m"', f'id="m-{uid}"').replace("url(#m)", f"url(#m-{uid})")
    inner = inner.replace('id="grass"', f'id="grass-{uid}"').replace("url(#grass)", f"url(#grass-{uid})")
    return (f'<svg x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" viewBox="{" ".join(f"{v:g}" for v in vb)}">{inner}</svg>', w)


def chevrons(x, y, h, n=3, color=LIME, gap=None):
    gap = gap or h * 0.42
    out = []
    for i in range(n):
        cx = x + i * gap
        out.append(f'<path d="M{cx:.2f} {y:.2f} L{cx + h * 0.42:.2f} {y + h / 2:.2f} L{cx:.2f} {y + h:.2f} L{cx + h * 0.2:.2f} {y + h:.2f} L{cx + h * 0.62:.2f} {y + h / 2:.2f} L{cx + h * 0.2:.2f} {y:.2f} Z" fill="{color}"/>')
    return "".join(out)


def handle_wrap(guides: bool) -> str:
    L, H = W_LEN, W_H
    parts = []
    # ---------- Face A (front, y 0..FACE): black logo block + lime phrase field ----------
    split = 118.0                     # where the black block ends (bottom edge), slanted like the brand
    slant = FACE * 0.21               # ~12 degrees
    parts.append(f'<rect x="{-BLEED}" y="{-BLEED}" width="{L + 2 * BLEED}" height="{FACE + BLEED}" fill="{LIME}"/>')
    parts.append(f'<path d="M{-BLEED} {-BLEED} L{split + slant} {-BLEED} L{split + slant} 0 L{split} {FACE} L{-BLEED} {FACE} Z" fill="{INK}"/>')
    logo_h = FACE * 0.46
    logo, lw = embed_logo("lawnix-wordmark-white.svg", 12, (FACE - logo_h) / 2 - 1.5, logo_h, "wm")
    parts.append(logo)
    tag_d, _ = text_path("POWER  PRECISION  PERFORMANCE", "BarlowCondensed-Bold.ttf", 3.2, 13, (FACE + logo_h) / 2 + 4.2, tracking=0.55)
    parts.append(f'<path d="{tag_d}" fill="{LIME}"/>')
    # HERO: as large as the face allows: caps fill ~84% of the visible face height
    avail = L - (split + slant) - 30
    size = fit_text(HERO, "BarlowCondensed-BlackItalic.ttf", avail, FACE * 0.84 / CAP, tracking=0.6)
    ph_d, ph_w = text_path(HERO, "BarlowCondensed-BlackItalic.ttf", size, 0, 0, tracking=0.6)
    px = split + slant + 14 + (avail - ph_w) / 2
    base = FACE / 2 + size * CAP / 2
    ph_d, _ = text_path(HERO, "BarlowCondensed-BlackItalic.ttf", size, px, base, tracking=0.6)
    print(f"HERO cap height {size * CAP:.1f} mm on a {FACE:.1f} mm face")
    parts.append(f'<path d="{ph_d}" fill="{INK}"/>')
    parts.append(chevrons(L - 13, FACE * 0.3, FACE * 0.4, n=1, color=INK))
    # ---------- Face B (back, y FACE..H): black field, specs + mark ----------
    parts.append(f'<rect x="{-BLEED}" y="{FACE}" width="{L + 2 * BLEED}" height="{H - FACE + BLEED}" fill="{INK}"/>')
    parts.append(f'<rect x="{-BLEED}" y="{FACE}" width="{L + 2 * BLEED}" height="1.2" fill="{LIME}"/>')
    mark, mw = embed_logo("lawnix-mark-white.svg", 12, FACE + (H - FACE - 22) / 2, 22, "mk")
    parts.append(mark)
    sx = 12 + mw + 14
    bf = H - FACE                                   # back face height
    ph_size = fit_text(PHRASE, "BarlowCondensed-BlackItalic.ttf", L - sx - 40, bf * 0.56 / CAP)
    ph2, ph2_w = text_path(PHRASE, "BarlowCondensed-BlackItalic.ttf", ph_size, sx, FACE + 4 + ph_size * CAP)
    parts.append(f'<path d="{ph2}" fill="{LIME}"/>')
    sp_size = fit_text(SPEC_LINE, "BarlowCondensed-Bold.ttf", ph2_w, 7.5, tracking=0.4)
    sp_d, sp_w = text_path(SPEC_LINE, "BarlowCondensed-Bold.ttf", sp_size, sx, H - 4.5, tracking=0.4)
    parts.append(f'<path d="{sp_d}" fill="{WHITE}"/>')
    parts.append(chevrons(sx + max(ph2_w, sp_w) + 10, FACE + bf / 2 - 7, 14, n=2))
    g = ""
    if guides:
        g = (f'<g fill="none" stroke-width="0.25">'
             f'<rect x="0" y="0" width="{L}" height="{H}" stroke="#ff00ff"/>'
             f'<rect x="{-BLEED}" y="{-BLEED}" width="{L + 2 * BLEED}" height="{H + 2 * BLEED}" stroke="#00aaff" stroke-dasharray="2 1"/>'
             f'<line x1="0" y1="{CIRC:.2f}" x2="{L}" y2="{CIRC:.2f}" stroke="#ff9900" stroke-dasharray="3 1.5"/>'
             f'<line x1="0" y1="{FACE:.2f}" x2="{L}" y2="{FACE:.2f}" stroke="#00cc66" stroke-dasharray="1 1"/></g>'
             f'<g font-family="Arial" font-size="2.6" fill="#ff00ff">'
             f'<text x="2" y="{H + BLEED + 4}">TRIM {L:g} x {H:g} mm (magenta). BLEED {BLEED:g} mm (blue). Orange: start of {OVERLAP:g} mm overlap. Green: front face / back face. Tube OD assumed {TUBE_D:g} mm - confirm.</text></g>')
    pad = BLEED + (8 if guides else 0)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{L + 2 * BLEED}mm" height="{H + 2 * BLEED + (8 if guides else 0)}mm" '
            f'viewBox="{-BLEED} {-BLEED} {L + 2 * BLEED} {H + 2 * BLEED + (8 if guides else 0)}">'
            f'<title>Lawnix LX-30 handle wrap</title>{"".join(parts)}{g}</svg>')


def plate_engraving() -> str:
    """One-colour wordmark + model line for laser engraving on the stainless plate (black = engrave)."""
    w, h = 160.0, 30.0
    logo, lw = embed_logo("lawnix-wordmark-black.svg", 0, 0, 22, "pe")
    # flatten colours to solid black for engraving
    logo = re.sub(r'fill="#[0-9A-Fa-f]{6}"', 'fill="#000000"', logo)
    sc = w / lw
    model_d, _ = text_path("LX-30  /  304 STAINLESS  /  LAWNIXINDUSTRY.COM", "BarlowCondensed-Bold.ttf", 4.2, 0, 28.5, tracking=0.35)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}mm" height="{h}mm" viewBox="0 0 {lw:.2f} 30">'
            f'<title>Lawnix plate engraving</title>{logo}<path d="{model_d}" fill="#000000"/></svg>')


def main():
    OUT.mkdir(exist_ok=True)
    (OUT / "handle-wrap-lx30.svg").write_text(handle_wrap(False))
    (OUT / "handle-wrap-lx30-dieline.svg").write_text(handle_wrap(True))
    (OUT / "plate-engraving-lx30.svg").write_text(plate_engraving())
    print(f"wrap {W_LEN:g} x {W_H:g} mm, face {FACE:.1f} mm")


if __name__ == "__main__":
    main()
