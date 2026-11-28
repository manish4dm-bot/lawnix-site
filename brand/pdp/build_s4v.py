import sys; sys.path.insert(0, '/Users/manishkumar/lawnix-store/brand/pdp'); sys.argv = ['x', 'draft']
import build_pdp as b
from playwright.sync_api import sync_playwright
from PIL import Image
P = b.HERE / 'photoreal' / 'img4v' / 'fix'
FF = f'''@font-face{{font-family:BX;font-weight:800;src:url('{(b.FONTS/'Barlow-ExtraBold.ttf').as_uri()}')}}'''
LIME, INK = '#BED62C', '#131312'
G = 10          # gap between tiles
H = 1056        # hero size
# (file, x, y, w, h, label, object-position, label placement)
TILES = [('compost.png', H + G, 0, 1600 - H - G, (H - G) // 2, 'Compost', '60% 55%', 'top'),
         ('sand3.png', H + G, (H + G) // 2, 1600 - H - G, (H - G) // 2, 'Sand', '45% 60%', 'top'),
         ('topsoil.png', 0, H + G, (1600 - G) // 2, 1600 - H - G, 'Topsoil', '50% 62%', 'top'),
         ('green3.png', (1600 + G) // 2, H + G, (1600 - G) // 2, 1600 - H - G, 'Putting Green', '55% 62%', 'top')]


def label(t, size=46):
    return (f'<div style="position:absolute;left:50%;top:22px;transform:translateX(-50%);white-space:nowrap;'
            f'background:rgba(19,19,18,.78);border:2px solid rgba(255,255,255,.18);border-radius:14px;padding:8px 26px;'
            f'font-family:BX;font-weight:800;font-size:{size}px;color:#fff;text-transform:uppercase;letter-spacing:.5px">{t}</div>')


def tile(f, x, y, w, h, t, pos, _):
    return (f'<div class="abs" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;overflow:hidden">'
            f'<img src="{b.u(P / f)}" style="width:100%;height:100%;object-fit:cover;object-position:{pos}">{label(t)}</div>')


def page():
    tiles = ''.join(tile(*t) for t in TILES)
    hero = b.u(P / 'hero.png')
    return f'''<div class="abs" style="inset:0;background:{LIME}"></div>
<div class="abs" style="left:0;top:0;width:{H}px;height:{H}px;overflow:hidden"><img src="{hero}" style="width:100%;height:100%;object-fit:cover"></div>
<div class="abs" style="left:34px;top:34px;background:rgba(19,19,18,.8);border-radius:20px;padding:26px 34px 30px">
<div class="k lime" style="font-size:26px;letter-spacing:5px">Lawn &middot; Garden &middot; Green</div>
<div class="h" style="font-size:104px;color:#fff;margin-top:12px">One rake.<br><span class="lime">Every leveling job.</span></div></div>
<div class="abs" style="left:34px;bottom:{1600-H+30}px;background:{LIME};border:3px solid {INK};border-radius:14px;padding:8px 24px;font-family:BX;font-weight:800;font-size:44px;color:{INK};text-transform:uppercase">Bumpy lawns</div>
{tiles}'''


b.WORK.mkdir(exist_ok=True); b.OUT.mkdir(exist_ok=True)
with sync_playwright() as pw:
    br = pw.chromium.launch(args=["--allow-file-access-from-files"]); pg = br.new_page(viewport={"width": b.S, "height": b.S})
    h = b.WORK / '04v.html'; h.write_text(f"<!doctype html><html><head><meta charset='utf-8'><style>{b.CSS}{FF}</style></head><body>{page()}</body></html>")
    pg.goto(h.as_uri()); pg.wait_for_timeout(500); pg.screenshot(path=str(b.OUT / '04-uses.png')); br.close()
Image.open(b.OUT / '04-uses.png').convert('RGB').save(b.OUT / '04-uses.jpg', quality=92); print('ok')
