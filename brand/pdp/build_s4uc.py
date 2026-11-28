import sys; sys.path.insert(0, '/Users/manishkumar/lawnix-store/brand/pdp'); sys.argv = ['x', 'draft']
import build_pdp as b
from playwright.sync_api import sync_playwright
from PIL import Image
P = b.HERE / 'photoreal' / 'img4uc'
FF = f'''@font-face{{font-family:BX;font-weight:800;src:url('{(b.FONTS/'Barlow-ExtraBold.ttf').as_uri()}')}}
@font-face{{font-family:BS;font-weight:600;src:url('{(b.FONTS/'Barlow-SemiBold.ttf').as_uri()}')}}'''

# (file, number, title, sub, object-position)
TILES = [('sand.png', '01', 'Top-dress sand', 'Fill low spots and dips', '50% 88%'),
         ('topsoil.png', '02', 'Level new topsoil', 'Flat base for seed or sod', '50% 88%'),
         ('compost-a.png', '03', 'Spread compost', 'Even layer, no clumps', '50% 85%'),
         ('green.png', '04', 'Smooth putting greens', 'Pro-flat roll every time', '50% 88%')]

TOP, GAP, M = 232, 14, 18
TW = (1600 - 2 * M - GAP) // 2
TH = (1600 - TOP - M - GAP) // 2


def tile(i, t):
    f, n, title, sub, pos = t
    x = M + (i % 2) * (TW + GAP); y = TOP + (i // 2) * (TH + GAP)
    return f'''<div class="abs" style="left:{x}px;top:{y}px;width:{TW}px;height:{TH}px;border-radius:18px;overflow:hidden;box-shadow:0 8px 24px rgba(0,0,0,.35)">
<img src="{b.u(P / f)}" style="width:100%;height:100%;object-fit:cover;object-position:{pos}">
<div style="position:absolute;left:0;top:0;width:100%;height:190px;background:linear-gradient(180deg,rgba(10,12,8,.72),rgba(10,12,8,0))"></div>
<div style="position:absolute;left:22px;top:20px;display:flex;align-items:center;gap:14px">
<div style="background:#BED62C;border:3px solid #131312;border-radius:10px;padding:4px 12px;font-family:BX;font-weight:800;font-size:30px;color:#131312;line-height:1">{n}</div>
<div><div style="font-family:BX;font-weight:800;font-size:34px;color:#fff;text-transform:uppercase;line-height:1;text-shadow:0 2px 8px rgba(0,0,0,.5)">{title}</div>
<div style="font-family:BS;font-weight:600;font-size:22px;color:#BED62C;margin-top:4px;text-shadow:0 2px 6px rgba(0,0,0,.6)">{sub}</div></div></div></div>'''


def s4():
    tiles = ''.join(tile(i, t) for i, t in enumerate(TILES))
    return f'''<div class="abs" style="inset:0;background:#131312"></div>
<div class="abs" style="left:0;top:0;width:1600px;text-align:center;padding-top:44px">
<div class="k lime" style="font-size:28px;letter-spacing:6px">Sand &middot; Topsoil &middot; Compost &middot; Turf</div>
<div class="h" style="font-size:112px;color:#fff;margin-top:14px">One rake. <span class="lime">Every leveling job.</span></div></div>
{tiles}'''


b.WORK.mkdir(exist_ok=True); b.OUT.mkdir(exist_ok=True)
with sync_playwright() as pw:
    br = pw.chromium.launch(args=["--allow-file-access-from-files"]); pg = br.new_page(viewport={"width": b.S, "height": b.S})
    h = b.WORK / '04uc.html'; h.write_text(f"<!doctype html><html><head><meta charset='utf-8'><style>{b.CSS}{FF}</style></head><body>{s4()}</body></html>")
    pg.goto(h.as_uri()); pg.wait_for_timeout(500); pg.screenshot(path=str(b.OUT / '04-uses.png')); br.close()
Image.open(b.OUT / '04-uses.png').convert('RGB').save(b.OUT / '04-uses.jpg', quality=92); print('ok')
