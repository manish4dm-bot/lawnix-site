import sys; sys.path.insert(0, '/Users/manishkumar/lawnix-store/brand/pdp'); sys.argv = ['x', 'draft']
import build_pdp as b
from playwright.sync_api import sync_playwright
from PIL import Image
A = b.HERE / 'approved'; P = b.HERE / 'photoreal' / 'setup'
FF = f'''@font-face{{font-family:BX;font-weight:800;src:url('{(b.FONTS/'Barlow-ExtraBold.ttf').as_uri()}')}}
@font-face{{font-family:BS;font-weight:600;src:url('{(b.FONTS/'Barlow-SemiBold.ttf').as_uri()}')}}'''
LIME, INK = '#BED62C', '#131312'
CW, CH, CY = 482, 420, 380          # step card size and top
XS = [60, 559, 1058]

wrench = (f'<svg class="abs" style="left:300px;top:110px" width="150" height="150" viewBox="0 0 24 24">'
          f'<path d="M14.7 6.3a4 4 0 0 0 5 5l-8.6 8.6a2.1 2.1 0 0 1-3-3z" fill="{LIME}" stroke="{INK}" stroke-width="1.2" stroke-linejoin="round"/>'
          f'<circle cx="18" cy="6" r="3.2" fill="none" stroke="{INK}" stroke-width="1.2"/></svg>')


def step(i, src, pos, size, title, sub, overlay=''):
    x = XS[i]
    return f'''<div class="abs" style="left:{x}px;top:{CY}px;width:{CW}px">
<div style="position:relative;width:{CW}px;height:{CH}px;border-radius:26px;overflow:hidden;box-shadow:0 8px 22px rgba(0,0,0,.18);background:url({b.u(src)}) {pos}/{size} no-repeat">{overlay}</div>
<div style="position:absolute;left:-14px;top:-24px;width:86px;height:86px;border-radius:50%;background:{LIME};border:5px solid {INK};display:flex;align-items:center;justify-content:center;font-family:BX;font-weight:800;font-size:50px;color:{INK}">{i+1}</div>
<div style="font-family:BX;font-weight:800;font-size:36px;color:{INK};text-transform:uppercase;margin-top:22px;line-height:1.05">{title}</div>
<div style="font-family:BS;font-weight:600;font-size:25px;color:#55564f;margin-top:6px">{sub}</div></div>'''


def page():
    arrow = (f'<svg class="abs" style="inset:0" width="{CW}" height="{CH}"><path d="M300 300 A70 70 0 1 1 410 250" fill="none" stroke="#fff" stroke-width="12" stroke-linecap="round"/>'
             f'<path d="M300 300 A70 70 0 1 1 410 250" fill="none" stroke="{LIME}" stroke-width="7" stroke-linecap="round"/>'
             f'<path d="M392 226 L414 254 L380 262" fill="none" stroke="{LIME}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>')
    steps = (step(0, P / 'joint.png', '50% 50%', 'cover', 'Connect the handle', 'Screw the 3 pole sections together')
             + step(1, P / 'rod-out.png', '55% 45%', '125%', 'Fit the bracket', 'Slide the rod through plates and bracket')
             + step(2, A / '03-source.png', '55% 45%', '125%', 'Tighten the nut', 'Snug it up and start leveling', arrow))
    return f'''<div class="abs" style="inset:0;background:#F3F4EE"></div>
<div class="abs" style="left:0;top:0;width:1000px;height:300px;background:{INK};border-bottom-right-radius:60px"></div>
<div class="abs" style="left:70px;top:46px">
<div class="h" style="font-size:118px;color:#fff">Quick <span class="lime">setup</span></div>
<div class="k" style="font-size:40px;color:#fff;letter-spacing:8px;margin-top:8px">in minutes &middot; 3 easy steps</div></div>
{steps}
<div class="abs" style="left:60px;top:1010px;width:1000px;height:540px;border-radius:30px;overflow:hidden;box-shadow:0 8px 22px rgba(0,0,0,.18)">
<img src="{b.u(P / 'storage-b.png')}" style="width:100%;height:100%;object-fit:cover;object-position:50% 60%"></div>
<div class="abs" style="left:900px;top:1110px;width:640px;height:400px;border-radius:40px;background:{INK};padding:44px 50px;box-sizing:border-box">
<div style="font-family:BX;font-weight:800;font-size:42px;color:#fff;text-transform:uppercase;line-height:1">Breaks down for</div>
<div class="h" style="font-size:104px;color:{LIME};margin-top:8px">Compact<br>storage</div>
<div style="font-family:BS;font-weight:600;font-size:30px;color:#fff;margin-top:14px">Stores flat in the garage or shed</div></div>'''


b.WORK.mkdir(exist_ok=True); b.OUT.mkdir(exist_ok=True)
with sync_playwright() as pw:
    br = pw.chromium.launch(args=["--allow-file-access-from-files"]); pg = br.new_page(viewport={"width": b.S, "height": b.S})
    h = b.WORK / 'setup.html'; h.write_text(f"<!doctype html><html><head><meta charset='utf-8'><style>{b.CSS}{FF}</style></head><body>{page()}</body></html>")
    pg.goto(h.as_uri()); pg.wait_for_timeout(500); pg.screenshot(path=str(b.OUT / 'setup.png')); br.close()
Image.open(b.OUT / 'setup.png').convert('RGB').save(b.OUT / 'setup.jpg', quality=92); print('ok')
