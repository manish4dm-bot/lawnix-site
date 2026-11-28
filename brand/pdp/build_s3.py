import sys; sys.path.insert(0,'/Users/manishkumar/lawnix-store/brand/pdp'); sys.argv=['x','draft']
import build_pdp as b, os
FT=os.environ.get('FT','barlow')
FF=f'''@font-face{{font-family:BX;font-weight:800;src:url('{(b.FONTS/'Barlow-ExtraBold.ttf').as_uri()}')}}
@font-face{{font-family:BS;font-weight:600;src:url('{(b.FONTS/'Barlow-SemiBold.ttf').as_uri()}')}}
@font-face{{font-family:AB;src:url('{(b.FONTS/'ArchivoBlack-Regular.ttf').as_uri()}')}}'''
TF={'barlow':'font-family:BX;font-weight:800;font-size:31px;letter-spacing:.3px','archivo':'font-family:AB;font-size:27px;letter-spacing:.2px'}[FT]
SF='font-family:BS;font-weight:600;font-size:21px'
from playwright.sync_api import sync_playwright
from PIL import Image
A=b.HERE/'approved'
shield='<svg width="70" height="80" viewBox="0 0 24 28"><path d="M12 1 L22 5 V13 C22 20 17.5 24.5 12 27 C6.5 24.5 2 20 2 13 V5 Z" fill="#BED62C" stroke="#131312" stroke-width="1.6"/><path d="M7 14 L10.5 17.5 L17 10" fill="none" stroke="#131312" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def pill(t,s):
    return f'''<div style="background:rgba(19,19,18,.86);border-left:0;border:2px solid rgba(255,255,255,.18);border-radius:14px;padding:16px 22px;backdrop-filter:blur(6px)">
<div style="display:flex;align-items:center;gap:12px"><div style="width:14px;height:14px;background:#BED62C;border-radius:3px;transform:rotate(45deg)"></div><div class="h" style="font-size:36px;color:#fff;font-style:normal">{t}</div></div>
<div style="font-size:22px;color:#d9dccf;margin:6px 0 0 26px">{s}</div></div>'''
def bub(src,pos,zoom,x,y,t,sub):
    return f'''<div class="abs" style="left:{x-125}px;top:{y-60}px;width:250px;display:flex;flex-direction:column;align-items:center;text-align:center">
<div style="width:120px;height:120px;border-radius:50%;border:4px solid #BED62C;outline:2px solid rgba(255,255,255,.8);background:url({src}) {pos}/{zoom} no-repeat;box-shadow:0 6px 18px rgba(0,0,0,.35)"></div>
<div style="background:rgba(19,19,18,.72);border-radius:10px;padding:8px 12px;margin-top:10px">
<div style="{TF};color:#fff;line-height:1.05;white-space:nowrap;text-transform:uppercase">{t}</div>
<div style="{SF};color:#BED62C;margin-top:5px;white-space:nowrap">{sub}</div></div></div>'''
def s3():
    hero=b.u(A/'03-hero-man.png'); hinge=b.u(A/'03-source.png'); grip=b.u(A/'03-grip.png')
    return f'''<img class="abs" src="{hero}" style="inset:0;width:1600px;height:1600px">
<div class="abs" style="left:0;top:0;width:1600px;height:620px;background:linear-gradient(180deg,rgba(10,12,8,.78) 0%,rgba(10,12,8,.45) 55%,rgba(10,12,8,0) 100%)"></div>
<div class="abs" style="left:70px;top:70px;width:760px">
<div style="display:flex;align-items:center;gap:22px">{shield}<div class="k lime" style="font-size:30px;letter-spacing:5px">Built to live outside</div></div>
<div class="h" style="font-size:150px;color:#fff;line-height:.86;margin-top:18px">Rust<br><span class="lime">resistant.</span></div>
<div style="margin-top:28px;display:inline-block;background:#BED62C;padding:10px 22px;border-radius:8px"><span class="h" style="font-size:46px;font-style:normal;color:#131312">304 Stainless Steel</span></div>
<div style="font-size:28px;color:#eef0ea;margin-top:20px;line-height:1.35;max-width:640px">Frame, tubes, plates and pole. Leave it out in wet soil and sand, it stays bright.</div></div>
<svg class="abs" style="inset:0" width="1600" height="1600"><g fill="none" stroke-linecap="round"><path d="M140 880 L95 1105" stroke="rgba(255,255,255,.55)" stroke-width="4"/><path d="M140 880 L95 1105" stroke="#BED62C" stroke-width="2"/><path d="M400 880 L800 1080" stroke="rgba(255,255,255,.55)" stroke-width="4"/><path d="M400 880 L800 1080" stroke="#BED62C" stroke-width="2"/><path d="M720 690 L1080 360" stroke="rgba(255,255,255,.55)" stroke-width="4"/><path d="M720 690 L1080 360" stroke="#BED62C" stroke-width="2"/></g><g fill="#BED62C" stroke="#fff" stroke-width="2.5"><circle cx="95" cy="1105" r="9"/><circle cx="800" cy="1080" r="9"/><circle cx="1080" cy="360" r="9"/></g></svg>
{bub(hero,"8% 70%","420%",140,700,"Heavy-duty<br>frame","30\u2033 x 10\u2033, no flex")}
{bub(hinge,"55% 40%","160%",400,700,"Fine welded<br>joints","Pivot stays tight")}
{bub(grip,"55% 32%","180%",660,700,"78\u2033 easy-grip<br>handle","No bending")}'''
b.WORK.mkdir(exist_ok=True); b.OUT.mkdir(exist_ok=True)
with sync_playwright() as pw:
    br=pw.chromium.launch(args=["--allow-file-access-from-files"]); pg=br.new_page(viewport={"width":b.S,"height":b.S})
    h=b.WORK/'03.html'; h.write_text(f"<!doctype html><html><head><meta charset='utf-8'><style>{b.CSS}{FF}</style></head><body>{s3()}</body></html>")
    pg.goto(h.as_uri()); pg.wait_for_timeout(500); print(pg.evaluate("[...document.querySelectorAll('.abs > div:last-child')].map(e=>Math.round(e.getBoundingClientRect().width)).slice(-3)")); pg.screenshot(path=str(b.OUT/'03-features.png')); br.close()
Image.open(b.OUT/'03-features.png').convert('RGB').save(b.OUT/'03-features.jpg',quality=92); print('ok')
