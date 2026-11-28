import sys; sys.path.insert(0, '/Users/manishkumar/lawnix-store/brand/pdp'); sys.argv = ['x', 'draft']
import build_pdp as b
from playwright.sync_api import sync_playwright
from PIL import Image
A = b.HERE / 'approved'; O = b.HERE / 'photoreal' / 'cmp'
FF = f'''@font-face{{font-family:BX;font-weight:800;src:url('{(b.FONTS/'Barlow-ExtraBold.ttf').as_uri()}')}}
@font-face{{font-family:BS;font-weight:600;src:url('{(b.FONTS/'Barlow-SemiBold.ttf').as_uri()}')}}'''
LIME, INK, RED = '#BED62C', '#131312', '#D64532'

# (ours img, ours pos/zoom, ours caption, theirs img, theirs pos, theirs caption)
ROWS = [(O / 'ours-material.png', '50% 50%', '100%', '304 Stainless Steel', O / 'material.png', '50% 50%', '100%', 'Painted Carbon Steel'),
        (A / '01-main-source.png', '50% 55%', '100%', 'Rust-Resistant, Stays Bright', O / 'rust.png', '50% 50%', '100%', 'Rusts Once Paint Chips'),
        (A / '03-grip.png', '50% 42%', '108%', 'Stainless Pole + Foam Grip', O / 'pole.png', '50% 50%', '100%', 'Coating Peels, Hard Cap')]

M, GAP, TOP, CW = 40, 20, 336, 750
RH, IH = 300, 228

tick = f'<svg width="54" height="54" viewBox="0 0 24 24"><circle cx="12" cy="12" r="11" fill="{LIME}" stroke="{INK}" stroke-width="1.6"/><path d="M7 12.5l3.2 3.2L17 9" fill="none" stroke="{INK}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
cross = f'<svg width="54" height="54" viewBox="0 0 24 24"><circle cx="12" cy="12" r="11" fill="{RED}" stroke="#fff" stroke-width="1.6"/><path d="M8 8l8 8M16 8l-8 8" stroke="#fff" stroke-width="2.6" stroke-linecap="round"/></svg>'


def cell(x, y, src, pos, zoom, cap, ours):
    bg = LIME if ours else '#3A3B38'; fg = INK if ours else '#fff'
    filt = '' if ours else 'filter:saturate(.9);'
    return f'''<div class="abs" style="left:{x}px;top:{y}px;width:{CW}px;height:{RH}px;border-radius:22px;overflow:hidden;background:#ddd;box-shadow:0 6px 18px rgba(0,0,0,.18);{'' if ours else 'border:0'}">
<div style="height:{IH}px;background:url({b.u(src)}) {pos}/{zoom} no-repeat;{filt}"></div>
<div style="height:{RH-IH}px;background:{bg};display:flex;align-items:center;justify-content:center;font-family:BX;font-weight:800;font-size:36px;color:{fg};text-transform:uppercase;letter-spacing:.3px">{cap}</div></div>'''


def page():
    cells = ''
    for i, (os_, op, oz, oc, ts, tp, tz, tc) in enumerate(ROWS):
        y = TOP + i * (RH + GAP)
        cells += cell(M, y, os_, op, oz, oc, True) + cell(1600 - M - CW, y, ts, tp, tz, tc, False)
    return f'''<div class="abs" style="inset:0;background:#F3F4EE"></div>
<div class="abs" style="left:0;top:0;width:1600px;height:250px;background:{INK}"></div>
<div class="abs" style="left:0;top:40px;width:1600px;text-align:center">
<div class="h" style="font-size:96px;color:#fff">Why <span class="lime">304 stainless</span></div>
<div class="k" style="font-size:40px;color:#fff;letter-spacing:8px;margin-top:10px">makes the difference</div></div>
<div class="abs" style="left:{M}px;top:266px;width:{CW}px;display:flex;align-items:center;gap:14px">{tick}<span style="font-family:BX;font-weight:800;font-size:44px;color:{INK}">LAWNIX</span></div>
<div class="abs" style="right:{M}px;top:266px;width:{CW}px;display:flex;align-items:center;justify-content:flex-end;gap:14px"><span style="font-family:BX;font-weight:800;font-size:44px;color:#55564f">OTHERS</span>{cross}</div>
{cells}
<div class="abs" style="left:{M}px;top:1312px;width:{1600-2*M}px;height:248px;border-radius:24px;background:{INK};display:flex;align-items:center;gap:40px;padding:0 50px;box-sizing:border-box">
<div style="flex:none;width:190px;height:190px;border-radius:50%;background:{LIME};border:6px solid #fff;outline:3px solid {LIME};display:flex;flex-direction:column;align-items:center;justify-content:center;color:{INK}">
<div style="font-family:BX;font-weight:800;font-size:84px;line-height:.85">1</div>
<div style="font-family:BX;font-weight:800;font-size:28px;letter-spacing:2px">YEAR</div>
<div style="font-family:BS;font-weight:600;font-size:19px;letter-spacing:1px">WARRANTY</div></div>
<div><div style="font-family:BX;font-weight:800;font-size:58px;color:#fff;text-transform:uppercase;line-height:1">1-Year Lawnix Warranty</div>
<div style="font-family:BS;font-weight:600;font-size:30px;color:{LIME};margin-top:12px;line-height:1.3">Built from 304 stainless steel and backed<br>by Lawnix for a full year.</div></div></div>'''


b.WORK.mkdir(exist_ok=True); b.OUT.mkdir(exist_ok=True)
with sync_playwright() as pw:
    br = pw.chromium.launch(args=["--allow-file-access-from-files"]); pg = br.new_page(viewport={"width": b.S, "height": b.S})
    h = b.WORK / 'cmp.html'; h.write_text(f"<!doctype html><html><head><meta charset='utf-8'><style>{b.CSS}{FF}</style></head><body>{page()}</body></html>")
    pg.goto(h.as_uri()); pg.wait_for_timeout(500); pg.screenshot(path=str(b.OUT / 'compare-304.png')); br.close()
Image.open(b.OUT / 'compare-304.png').convert('RGB').save(b.OUT / 'compare-304.jpg', quality=92); print('ok')
