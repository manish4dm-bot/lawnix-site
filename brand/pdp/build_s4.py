import sys, math; sys.path.insert(0, '/Users/manishkumar/lawnix-store/brand/pdp'); sys.argv = ['x', 'draft']
import build_pdp as b
from playwright.sync_api import sync_playwright
from PIL import Image
A = b.HERE / 'approved'
FF = f'''@font-face{{font-family:BX;font-weight:800;src:url('{(b.FONTS/'Barlow-ExtraBold.ttf').as_uri()}')}}
@font-face{{font-family:BS;font-weight:600;src:url('{(b.FONTS/'Barlow-SemiBold.ttf').as_uri()}')}}'''
ruler = '<svg width="70" height="70" viewBox="0 0 24 24"><rect x="1.5" y="7" width="21" height="10" rx="2" fill="#BED62C" stroke="#131312" stroke-width="1.4"/><path d="M6 7v4M10 7v3M14 7v4M18 7v3" stroke="#131312" stroke-width="1.6" stroke-linecap="round"/></svg>'


def dim(x1, y1, x2, y2, label, off=0, lx=None, ly=None):
    """Dimension line with end ticks and a lime pill label at the midpoint (or lx, ly)."""
    a = math.atan2(y2 - y1, x2 - x1); nx, ny = -math.sin(a) * 18, math.cos(a) * 18
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    lx = mx if lx is None else lx; ly = my if ly is None else ly
    path = f'M{x1} {y1} L{x2} {y2} M{x1-nx} {y1-ny} L{x1+nx} {y1+ny} M{x2-nx} {y2-ny} L{x2+nx} {y2+ny}'
    svg = (f'<path d="{path}" stroke="rgba(0,0,0,.45)" stroke-width="7"/>'
           f'<path d="{path}" stroke="#fff" stroke-width="3.5"/>')
    pill = (f'<div class="abs" style="left:{lx}px;top:{ly}px;transform:translate(-50%,-50%);background:#BED62C;'
            f'border:3px solid #131312;border-radius:12px;padding:6px 18px;box-shadow:0 6px 16px rgba(0,0,0,.35)">'
            f'<span style="font-family:BX;font-weight:800;font-size:46px;color:#131312;line-height:1">{label}</span></div>')
    return svg, pill


def s4():
    photo = b.u(A / '04-size-photo.png')
    d = [dim(300, 1100, 1478, 1398, '30″', lx=860, ly=1300),
         dim(262, 968, 520, 808, '10″', lx=360, ly=840),
         dim(858, 905, 990, 385, '78″', lx=860, ly=620)]
    svg = ''.join(x[0] for x in d); pills = ''.join(x[1] for x in d)
    return f'''<img class="abs" src="{photo}" style="inset:0;width:1600px;height:1600px">
<div class="abs" style="left:0;top:0;width:1600px;height:560px;background:linear-gradient(180deg,rgba(10,12,8,.78) 0%,rgba(10,12,8,.42) 58%,rgba(10,12,8,0) 100%)"></div>
<div class="abs" style="left:0;bottom:0;width:1600px;height:360px;background:linear-gradient(0deg,rgba(10,12,8,.72) 0%,rgba(10,12,8,0) 100%)"></div>
<div class="abs" style="left:70px;top:70px;width:900px">
<div style="display:flex;align-items:center;gap:20px">{ruler}<div class="k lime" style="font-size:30px;letter-spacing:5px">Real size, no guesswork</div></div>
<div class="h" style="font-size:136px;color:#fff;line-height:.86;margin-top:16px">Covers more<br><span class="lime">ground.</span></div></div>
<svg class="abs" style="inset:0" width="1600" height="1600"><g fill="none" stroke-linecap="round">{svg}</g></svg>
{pills}
<div class="abs" style="left:70px;top:1405px;display:flex;gap:18px">
<div style="background:rgba(19,19,18,.8);border:2px solid rgba(255,255,255,.18);border-radius:14px;padding:14px 22px">
<div style="font-family:BX;font-weight:800;font-size:31px;color:#fff;text-transform:uppercase;line-height:1.05">30″ wide base</div>
<div style="font-family:BS;font-weight:600;font-size:22px;color:#BED62C;margin-top:5px">Fewer passes on big lawns</div></div>
<div style="background:rgba(19,19,18,.8);border:2px solid rgba(255,255,255,.18);border-radius:14px;padding:14px 22px">
<div style="font-family:BX;font-weight:800;font-size:31px;color:#fff;text-transform:uppercase;line-height:1.05">78″ handle</div>
<div style="font-family:BS;font-weight:600;font-size:22px;color:#BED62C;margin-top:5px">Stand tall, save your back</div></div></div>'''


b.WORK.mkdir(exist_ok=True); b.OUT.mkdir(exist_ok=True)
with sync_playwright() as pw:
    br = pw.chromium.launch(args=["--allow-file-access-from-files"]); pg = br.new_page(viewport={"width": b.S, "height": b.S})
    h = b.WORK / '04.html'; h.write_text(f"<!doctype html><html><head><meta charset='utf-8'><style>{b.CSS}{FF}</style></head><body>{s4()}</body></html>")
    pg.goto(h.as_uri()); pg.wait_for_timeout(500); pg.screenshot(path=str(b.OUT / '04-size.png')); br.close()
Image.open(b.OUT / '04-size.png').convert('RGB').save(b.OUT / '04-size.jpg', quality=92); print('ok')
