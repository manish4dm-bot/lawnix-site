"""Design options for listing images 3 (use cases), 5 (304 vs others) and 6 (setup).
Run unsandboxed:  ~/.venvs/onetake/bin/python build_variants.py [3a 5b ...]"""
import sys
want = sys.argv[1:]
sys.path.insert(0, '/Users/manishkumar/lawnix-store/brand/pdp'); sys.argv = ['x', 'draft']
import build_pdp as b
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFont

A = b.HERE / 'approved'; R = b.HERE / 'photoreal'
U = R / 'img4v' / 'fix'; C = R / 'cmp'; S = R / 'setup'
OUT = b.HERE / 'draft' / 'options'; OUT.mkdir(parents=True, exist_ok=True)
LIME, INK, RED = '#BED62C', '#131312', '#D64532'
FF = f'''@font-face{{font-family:BX;font-weight:800;src:url('{(b.FONTS/'Barlow-ExtraBold.ttf').as_uri()}')}}
@font-face{{font-family:BS;font-weight:600;src:url('{(b.FONTS/'Barlow-SemiBold.ttf').as_uri()}')}}
.bx{{font-family:BX;font-weight:800;text-transform:uppercase}} .bs{{font-family:BS;font-weight:600}}'''
u = b.u
YARD = A / '04-size-photo-fixed.png'

shield = f'<svg width="62" height="72" viewBox="0 0 24 28"><path d="M12 1 L22 5 V13 C22 20 17.5 24.5 12 27 C6.5 24.5 2 20 2 13 V5 Z" fill="{LIME}" stroke="{INK}" stroke-width="1.6"/><path d="M7 14 L10.5 17.5 L17 10" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def photo(src, x, y, w, h, pos='50% 50%', size='cover', extra=''):
    return f'<div class="abs" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:url({u(src)}) {pos}/{size} no-repeat;{extra}"></div>'


def fade(h=620, a=.78):
    return f'<div class="abs" style="left:0;top:0;width:1600px;height:{h}px;background:linear-gradient(180deg,rgba(10,12,8,{a}) 0%,rgba(10,12,8,{a*.55}) 55%,rgba(10,12,8,0) 100%)"></div>'


def head(kicker, l1, l2, x=70, y=64, size=118, w=900, icon=shield):
    return f'''<div class="abs" style="left:{x}px;top:{y}px;width:{w}px">
<div style="display:flex;align-items:center;gap:20px">{icon}<div class="k lime" style="font-size:29px;letter-spacing:5px">{kicker}</div></div>
<div class="h" style="font-size:{size}px;color:#fff;line-height:.88;margin-top:16px">{l1}<br><span class="lime">{l2}</span></div></div>'''


def pill(t, x, y, bg=LIME, fg=INK, size=40, anchor='left', border=True):
    side = f'left:{x}px' if anchor == 'left' else (f'right:{x}px' if anchor == 'right' else f'left:{x}px;transform:translateX(-50%)')
    bd = f'border:3px solid {INK};' if border else 'border:2px solid rgba(255,255,255,.2);'
    return f'<div class="abs bx" style="{side};top:{y}px;white-space:nowrap;background:{bg};{bd}border-radius:13px;padding:8px 22px;font-size:{size}px;color:{fg};line-height:1.05">{t}</div>'


def bub(src, pos, zoom, cx, cy, d, title, sub, ring=LIME, subc=LIME, num=None, w=260, ts=25):
    n = '' if num is None else f'<div class="bx" style="position:absolute;left:{w/2-d/2-8}px;top:-10px;width:56px;height:56px;border-radius:50%;background:{LIME};border:4px solid {INK};display:flex;align-items:center;justify-content:center;font-size:32px;color:{INK}">{num}</div>'
    return f'''<div class="abs" style="left:{cx-w/2}px;top:{cy-d/2}px;width:{w}px;display:flex;flex-direction:column;align-items:center;text-align:center">{n}
<div style="width:{d}px;height:{d}px;border-radius:50%;border:5px solid {ring};outline:2px solid rgba(255,255,255,.85);background:url({u(src)}) {pos}/{zoom} no-repeat;box-shadow:0 6px 18px rgba(0,0,0,.4)"></div>
<div style="background:rgba(19,19,18,.74);border-radius:10px;padding:8px 13px;margin-top:10px">
<div class="bx" style="font-size:{ts}px;color:#fff;line-height:1.05">{title}</div>
<div class="bs" style="font-size:{ts-6}px;color:{subc};margin-top:4px;white-space:nowrap">{sub}</div></div></div>'''


def seal(x, y, d=200):
    return f'''<div class="abs" style="left:{x}px;top:{y}px;width:{d}px;height:{d}px;border-radius:50%;background:{LIME};border:5px solid {INK};outline:3px solid #fff;display:flex;flex-direction:column;align-items:center;justify-content:center;color:{INK};box-shadow:0 8px 20px rgba(0,0,0,.4)">
<div class="bx" style="font-size:{d*.42}px;line-height:.85">1</div><div class="bx" style="font-size:{d*.15}px;letter-spacing:2px">YEAR</div>
<div class="bs" style="font-size:{d*.098}px;letter-spacing:1px">WARRANTY</div></div>'''


def strip(kicker, l1, l2, h=236, size=92):
    """Header band: a real yard photo under a dark fade, same headline style as images 1-4."""
    return f'''<div class="abs" style="left:0;top:0;width:1600px;height:{h}px;overflow:hidden"><div style="position:absolute;left:-40px;top:-40px;width:1680px;height:{h+80}px;background:url({u(R/'img4v'/'hero.png')}) 0 -60px/1680px 1680px no-repeat;filter:blur(9px)"></div></div>
<div class="abs" style="left:0;top:0;width:1600px;height:{h}px;background:linear-gradient(90deg,rgba(10,12,8,.86) 0%,rgba(10,12,8,.72) 60%,rgba(10,12,8,.45) 100%)"></div>
<div class="abs" style="left:60px;top:34px;width:1500px">
<div style="display:flex;align-items:center;gap:18px">{shield.replace('width="62" height="72"','width="46" height="54"')}<div class="k lime" style="font-size:26px;letter-spacing:5px">{kicker}</div></div>
<div class="h" style="font-size:{size}px;color:#fff;margin-top:12px;white-space:nowrap">{l1} <span class="lime">{l2}</span></div></div>'''


# ---------------------------------------------------------------- image 3: use cases
USES = [('compost.png', 'Compost'), ('sand3.png', 'Sand'), ('topsoil.png', 'Topsoil'), ('green3.png', 'Putting green')]


def uses_a():
    """Big action photo on top, four use tiles in a row below."""
    tw, gap, ty = 391, 12, 1152
    pos = {'compost.png': '85% 60%', 'sand3.png': '45% 70%', 'topsoil.png': '50% 80%', 'green3.png': '50% 70%'}
    tiles = ''.join(photo(U / f, i * (tw + gap), ty, tw, 1600 - ty, pos[f]) + pill(t, i * (tw + gap) + tw / 2, ty + 18, 'rgba(19,19,18,.8)', '#fff', 34, 'center', False)
                    for i, (f, t) in enumerate(USES))
    return (f'<div class="abs" style="inset:0;background:{LIME}"></div>' + photo(U / 'hero-dirt.png', 0, 0, 1600, 1140, '0 -400px', '1600px 1600px') + fade(430)
            + head('Lawn &middot; Garden &middot; Green', 'One rake.', 'Every leveling job.', size=82)
            + pill('Bumpy lawns', 60, 1052) + tiles)


def uses_b():
    """One full photo with a column of close-up bubbles, like image 2."""
    z = {'compost.png': ('80% 68%', '190%'), 'sand3.png': ('45% 85%', '135%'), 'topsoil.png': ('50% 96%', '150%'), 'green3.png': ('50% 85%', '135%')}
    bs = ''.join(bub(U / f, z[f][0], z[f][1], 1462, 150 + i * 292, 178, t, 'Levels it flat', w=250, ts=24) for i, (f, t) in enumerate(USES))
    return (photo(U / 'hero.png', 0, 0, 1600, 1600) + fade(520)
            + head('Lawn &middot; Garden &middot; Green', 'One rake.', 'Every leveling job.', size=96, w=860)
            + pill('Bumpy lawns', 60, 1500) + bs)


def uses_c():
    """Photo cards on a blurred yard background."""
    def card(f, x, y, w, h, rot, t, pos='50% 60%'):
        return f'''<div class="abs" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;transform:rotate({rot}deg);border:9px solid #fff;border-radius:20px;overflow:hidden;box-shadow:0 14px 34px rgba(0,0,0,.5);background:url({u(U/f)}) {pos}/cover no-repeat">
<div class="bx" style="position:absolute;left:16px;bottom:14px;background:{LIME};border:3px solid {INK};border-radius:11px;padding:5px 16px;font-size:30px;color:{INK}">{t}</div></div>'''
    bg = f'<div class="abs" style="left:-80px;top:-80px;width:1760px;height:1760px;background:url({u(U/"hero.png")}) center/cover;filter:blur(16px) brightness(.5)"></div>'
    return (bg + head('Lawn &middot; Garden &middot; Green', 'One rake.', 'Every leveling job.', x=70, y=50, size=104, w=1400)
            + card('compost.png', 50, 372, 480, 400, -4, 'Compost', '80% 60%') + card('sand3.png', 1070, 372, 480, 400, 4, 'Sand', '45% 70%')
            + card('topsoil.png', 70, 1090, 520, 440, 3, 'Topsoil', '50% 85%') + card('green3.png', 1010, 1090, 520, 440, -3, 'Putting green', '50% 70%')
            + card('hero.png', 400, 560, 800, 640, -1, 'Bumpy lawns', '40% 78%'))


# ---------------------------------------------------------------- image 5: 304 vs others
ROWS = [(C / 'ours-material.png', '50% 50%', '304 stainless steel', C / 'material.png', 'Painted carbon steel'),
        (A / '01-main-source.png', '50% 56%', 'Rust-resistant, stays bright', C / 'rust.png', 'Rusts once paint chips'),
        (A / '03-grip.png', '50% 42%', 'Stainless pole + foam grip', C / 'pole.png', 'Coating peels, hard cap')]
tick = f'<svg width="40" height="40" viewBox="0 0 24 24"><circle cx="12" cy="12" r="11" fill="{LIME}" stroke="{INK}" stroke-width="1.6"/><path d="M7 12.5l3.2 3.2L17 9" fill="none" stroke="{INK}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
cross = f'<svg width="40" height="40" viewBox="0 0 24 24"><circle cx="12" cy="12" r="11" fill="{RED}" stroke="#fff" stroke-width="1.6"/><path d="M8 8l8 8M16 8l-8 8" stroke="#fff" stroke-width="2.6" stroke-linecap="round"/></svg>'


def cap(t, x, y, ours):
    ic, bg, fg = (tick, LIME, INK) if ours else (cross, RED, '#fff')
    return f'<div class="abs bx" style="left:{x}px;top:{y}px;display:flex;align-items:center;gap:10px;background:{bg};border:3px solid {INK if ours else "#fff"};border-radius:13px;padding:7px 18px 7px 10px;font-size:31px;color:{fg};white-space:nowrap">{ic}{t}</div>'


def cmp_a():
    """Photo header, three edge-to-edge photo rows, lime warranty strip."""
    top, bh, g = 236, 396, 8
    s = f'<div class="abs" style="inset:0;background:{INK}"></div>' + strip('Lawnix vs painted steel rakes', 'Why 304 stainless', 'lasts longer.')
    for i, (o, op, oc, t, tc) in enumerate(ROWS):
        y = top + g + i * (bh + g)
        s += photo(o, 0, y, 796, bh, op) + photo(t, 804, y, 796, bh) + cap(oc, 18, y + bh - 72, True) + cap(tc, 822, y + bh - 72, False)
    y = top + g + 3 * (bh + g)
    s += f'''<div class="abs" style="left:0;top:{y}px;width:1600px;height:{1600-y}px;background:{LIME};display:flex;align-items:center;justify-content:center;gap:26px">
<div class="bx" style="width:112px;height:112px;border-radius:50%;background:{INK};color:{LIME};display:flex;align-items:center;justify-content:center;font-size:74px;line-height:1">1</div>
<div><div class="bx" style="font-size:54px;color:{INK};line-height:1">1-Year Lawnix Warranty</div>
<div class="bs" style="font-size:27px;color:{INK};margin-top:4px">Built from 304 stainless steel and backed for a full year.</div></div></div>'''
    return s


def cmp_b():
    """Backyard photo with red bubbles showing what painted steel does."""
    o = [(C / 'material.png', '45% 45%', '150%', 'Paint chips'), (C / 'rust.png', '55% 55%', '150%', 'Rust spreads'), (C / 'pole.png', '55% 50%', '150%', 'Coating peels')]
    bs = ''.join(bub(s_, p, z, 180 + i * 262, 520, 190, t, 'Painted steel', RED, '#FF9B88', w=250, ts=26) for i, (s_, p, z, t) in enumerate(o))
    return (photo(YARD, 0, 0, 1600, 1600) + fade(640) + f'<div class="abs" style="left:0;bottom:0;width:1600px;height:330px;background:linear-gradient(0deg,rgba(10,12,8,.72),rgba(10,12,8,0))"></div>'
            + head('304 stainless steel', 'Paint chips.', 'Stainless doesn&rsquo;t.', size=104, w=880)
            + f'<div class="abs k" style="left:72px;top:372px;font-size:26px;letter-spacing:4px;color:#fff">Other rakes, after a season outside:</div>'
            + bs + pill('Lawnix: nothing to chip, nothing to peel', 60, 738, size=34)
            + seal(60, 1352, 206)
            + f'<div class="abs" style="left:292px;top:1396px"><div class="bx" style="font-size:54px;color:#fff;line-height:1;text-shadow:0 2px 10px rgba(0,0,0,.6)">1-Year Lawnix Warranty</div><div class="bs" style="font-size:28px;color:{LIME};margin-top:8px;text-shadow:0 2px 8px rgba(0,0,0,.7)">Built from 304 stainless and backed for a full year.</div></div>')


def cmp_c():
    """One photo, the pole as the divider: Lawnix bubbles on the left, others on the right."""
    L = [(C / 'ours-material.png', '50% 50%', '150%', '304 stainless steel', 'No paint to chip'), (A / '01-main-source.png', '62% 78%', '260%', 'Rust-resistant', 'Stays bright outside'), (A / '03-grip.png', '60% 34%', '170%', 'Stainless pole', 'Soft foam grip')]
    Rr = [(C / 'material.png', '45% 45%', '150%', 'Painted carbon steel', 'Paint chips off'), (C / 'rust.png', '55% 55%', '150%', 'Rust takes over', 'Once paint chips'), (C / 'pole.png', '55% 50%', '150%', 'Coating peels', 'Hard plastic cap')]

    def row(items, x, ring, subc, flip):
        s = ''
        for i, (src, pos, z, t, sub) in enumerate(items):
            y = 300 + i * 212
            bx = x if not flip else x + 490
            tx = x + 200 if not flip else x
            al = 'left' if not flip else 'right'
            s += f'<div class="abs" style="left:{bx}px;top:{y}px;width:180px;height:180px;border-radius:50%;border:5px solid {ring};outline:2px solid rgba(255,255,255,.85);background:url({u(src)}) {pos}/{z} no-repeat;box-shadow:0 6px 18px rgba(0,0,0,.4)"></div>'
            s += f'<div class="abs" style="left:{tx}px;top:{y+40}px;width:448px;text-align:{al}"><div style="display:inline-block;background:rgba(19,19,18,.74);border-radius:12px;padding:10px 16px;text-align:{al}"><div class="bx" style="font-size:31px;color:#fff;line-height:1.05">{t}</div><div class="bs" style="font-size:24px;color:{subc};margin-top:4px">{sub}</div></div></div>'
        return s
    return (photo(U / 'topsoil.png', 0, 0, 1600, 1600) + fade(700, .82)
            + f'''<div class="abs" style="left:60px;top:60px;width:690px"><div style="display:flex;align-items:center;gap:14px">{tick}<div class="k lime" style="font-size:30px;letter-spacing:5px">Lawnix</div></div>
<div class="h lime" style="font-size:98px;margin-top:10px">304 stainless</div></div>
<div class="abs" style="right:60px;top:60px;width:690px;text-align:right"><div style="display:flex;align-items:center;gap:14px;justify-content:flex-end"><div class="k" style="font-size:30px;letter-spacing:5px;color:#fff">Others</div>{cross}</div>
<div class="h" style="font-size:98px;margin-top:10px;color:#fff">Painted steel</div></div>'''
            + row(L, 60, LIME, LIME, False) + row(Rr, 870, RED, '#FF9B88', True)
            + seal(60, 1380, 180) + f'<div class="abs" style="left:262px;top:1420px"><div class="bx" style="font-size:52px;color:#fff;line-height:1;text-shadow:0 2px 10px rgba(0,0,0,.7)">1-Year Lawnix Warranty</div><div class="bs" style="font-size:27px;color:{LIME};margin-top:8px;text-shadow:0 2px 8px rgba(0,0,0,.7)">Built from 304 stainless and backed for a full year.</div></div>')


# ---------------------------------------------------------------- image 6: setup
STEPS = [(S / 'joint.png', '50% 50%', 'Connect the handle', 'Screw the 3 pole sections together'),
         (S / 'rod-out.png', '55% 45%', 'Fit the bracket', 'Slide the rod through plates and bracket'),
         (A / '03-source.png', '55% 45%', 'Tighten the nut', 'Snug it up and start leveling')]


def num(n, x, y, d=84):
    return f'<div class="abs bx" style="left:{x}px;top:{y}px;width:{d}px;height:{d}px;border-radius:50%;background:{LIME};border:5px solid {INK};display:flex;align-items:center;justify-content:center;font-size:{d*.58}px;color:{INK};box-shadow:0 4px 12px rgba(0,0,0,.35)">{n}</div>'


def stepcap(t, sub, x, y, w, h=150):
    return f'''<div class="abs" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:linear-gradient(0deg,rgba(10,12,8,.88),rgba(10,12,8,0))"></div>
<div class="abs" style="left:{x+22}px;top:{y+h-92}px;width:{w-40}px"><div class="bx" style="font-size:36px;color:#fff;line-height:1">{t}</div><div class="bs" style="font-size:23px;color:{LIME};margin-top:5px">{sub}</div></div>'''


def setup_a():
    """Photo header, three step panels, storage photo band."""
    top, ph, g = 236, 690, 8
    pw = (1600 - 2 * g) // 3
    s = f'<div class="abs" style="inset:0;background:{INK}"></div>' + strip('3 easy steps', 'Quick setup.', 'In minutes.')
    for i, (src, pos, t, sub) in enumerate(STEPS):
        x = i * (pw + g)
        s += photo(src, x, top + g, pw, ph, pos) + stepcap(t, sub, x, top + g + ph - 150, pw) + num(i + 1, x + 18, top + g + 18)
    y = top + 2 * g + ph
    s += photo(S / 'storage-c.png', 0, y, 1600, 1600 - y, '50% 72%') + pill('Breaks down for compact storage', 28, y + 22, size=40)
    s += f'<div class="abs bs" style="right:30px;top:{y+30}px;background:rgba(19,19,18,.74);border-radius:11px;padding:8px 16px;font-size:26px;color:#fff">Stores flat in the garage or shed</div>'
    return s


def setup_b():
    """Photo header and a 2 x 2 grid: three steps plus storage."""
    top, g = 236, 8
    tw, th = (1600 - g) // 2, (1600 - top - 2 * g) // 2
    s = f'<div class="abs" style="inset:0;background:{INK}"></div>' + strip('3 easy steps', 'Quick setup.', 'In minutes.')
    for i, (src, pos, t, sub) in enumerate(STEPS):
        x, y = (i % 2) * (tw + g), top + g + (i // 2) * (th + g)
        s += photo(src, x, y, tw, th, pos) + stepcap(t, sub, x, y + th - 150, tw) + num(i + 1, x + 20, y + 20)
    x, y = tw + g, top + 2 * g + th
    s += photo(S / 'storage-b.png', x, y, tw, th, '42% 60%', 'auto 135%') + stepcap('Compact storage', 'Breaks down, stores flat in garage or shed', x, y + th - 150, tw)
    s += f'<div class="abs" style="left:{x+20}px;top:{y+20}px;width:84px;height:84px;border-radius:50%;background:{LIME};border:5px solid {INK};display:flex;align-items:center;justify-content:center"><svg width="46" height="46" viewBox="0 0 24 24" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/></svg></div>'
    return s


def setup_c():
    """Backyard photo with numbered step bubbles, like image 2, plus a storage card."""
    z = [('50% 50%', '170%'), ('58% 46%', '160%'), ('58% 46%', '160%')]
    bs = ''.join(bub(src, z[i][0], z[i][1], 180 + i * 262, 520, 190, t, sub2, w=256, ts=25, num=i + 1)
                 for i, ((src, pos, t, sub), sub2) in enumerate(zip(STEPS, ['Screw 3 sections', 'Slide the rod in', 'Start leveling'])))
    card = f'''<div class="abs" style="left:56px;top:1262px;width:500px;height:290px;border:7px solid #fff;border-radius:20px;overflow:hidden;box-shadow:0 12px 28px rgba(0,0,0,.5);background:url({u(S/'storage-b.png')}) 42% 62%/auto 150% no-repeat"></div>'''
    return (photo(YARD, 0, 0, 1600, 1600) + fade(640) + f'<div class="abs" style="left:0;bottom:0;width:1600px;height:330px;background:linear-gradient(0deg,rgba(10,12,8,.72),rgba(10,12,8,0))"></div>'
            + head('3 easy steps', 'Quick setup.', 'In minutes.', size=112, w=880) + bs + card
            + f'<div class="abs" style="left:586px;top:1424px"><div class="bx" style="font-size:44px;color:#fff;line-height:1.02;text-shadow:0 2px 10px rgba(0,0,0,.7)">Breaks down for<br><span style="color:{LIME}">compact storage</span></div></div>')


def cmp_d():
    """One rake dead centre, split down the pole: left half Lawnix stainless, right half painted steel."""
    def rows(items, ours):
        ic = tick if ours else cross; s = ''
        for i, (t, sub) in enumerate(items):
            y = 318 + i * 132
            side = 'left:60px' if ours else 'right:60px'
            flow = 'row' if ours else 'row-reverse'; al = 'left' if ours else 'right'
            s += f'''<div class="abs" style="{side};top:{y}px;display:flex;flex-direction:{flow};align-items:center;gap:16px;background:rgba(19,19,18,.76);border:2px solid {LIME if ours else RED};border-radius:16px;padding:12px 20px">{ic.replace('width="40" height="40"','width="52" height="52"')}
<div style="text-align:{al}"><div class="bx" style="font-size:36px;color:#fff;line-height:1.02;white-space:nowrap">{t}</div><div class="bs" style="font-size:25px;color:{LIME if ours else '#FF9B88'};margin-top:3px;white-space:nowrap">{sub}</div></div></div>'''
        return s
    Lr = [('304 stainless steel', 'Solid, no paint to chip'), ('Rust-resistant', 'Stays bright outside'), ('Clean welded joints', 'Nothing to flake off')]
    Rr = [('Painted carbon steel', 'Thin coat over plain steel'), ('Paint chips and peels', 'After a season outside'), ('Rust takes over', 'Spreads from every chip')]
    return (photo(C / 'split-front.png', 0, 0, 1600, 1600, '0 0', '1600px 1600px')
            + f'<div class="abs" style="left:814px;top:0;width:786px;height:1600px;background:rgba(70,10,0,.16)"></div>' + fade(760, .84)
            + f'''<div class="abs" style="left:60px;top:54px;width:700px"><div style="display:flex;align-items:center;gap:14px">{tick}<div class="k lime" style="font-size:32px;letter-spacing:6px">Lawnix</div></div>
<div class="h lime" style="font-size:108px;margin-top:10px;line-height:.88">304<br>stainless</div></div>
<div class="abs" style="right:60px;top:54px;width:700px;text-align:right"><div style="display:flex;align-items:center;gap:14px;justify-content:flex-end"><div class="k" style="font-size:32px;letter-spacing:6px;color:#fff">Others</div>{cross}</div>
<div class="h" style="font-size:108px;margin-top:10px;color:#fff;line-height:.88">Painted<br>steel</div></div>'''
            + rows(Lr, True) + rows(Rr, False)
            + seal(60, 1436, 150) + f'<div class="abs" style="left:230px;top:1452px"><div class="bx" style="font-size:46px;color:#fff;line-height:1;text-shadow:0 2px 10px rgba(0,0,0,.8)">1-Year Lawnix<br>Warranty</div><div class="bs" style="font-size:25px;color:#fff;margin-top:6px;text-shadow:0 2px 8px rgba(0,0,0,.8)">Backed for a full year.</div></div>')


PAGES = {'3a': uses_a, '3b': uses_b, '3c': uses_c, '5a': cmp_a, '5b': cmp_b, '5c': cmp_c, '5d': cmp_d, '6a': setup_a, '6b': setup_b, '6c': setup_c}
todo = want or list(PAGES)
b.WORK.mkdir(exist_ok=True)
with sync_playwright() as pw:
    br = pw.chromium.launch(args=["--allow-file-access-from-files"]); pg = br.new_page(viewport={"width": b.S, "height": b.S})
    for k in todo:
        h = b.WORK / f'opt-{k}.html'; h.write_text(f"<!doctype html><html><head><meta charset='utf-8'><style>{b.CSS}{FF}</style></head><body>{PAGES[k]()}</body></html>")
        pg.goto(h.as_uri()); pg.wait_for_timeout(500); pg.screenshot(path=str(OUT / f'{k}.png'))
        Image.open(OUT / f'{k}.png').convert('RGB').save(OUT / f'{k}.jpg', quality=92); (OUT / f'{k}.png').unlink()
    br.close()
f = ImageFont.truetype(str(b.FONTS / 'Barlow-ExtraBold.ttf'), 44)
for grp, name in [('3', 'Image 3 use cases'), ('5', 'Image 5 304 vs others'), ('6', 'Image 6 setup')]:
    T, P, L = 800, 26, 76
    o = Image.new('RGB', (3 * T + 4 * P, T + L + 2 * P), (243, 244, 238)); d = ImageDraw.Draw(o)
    for i, v in enumerate('abc'):
        p = OUT / f'{grp}{v}.jpg'
        if p.exists():
            o.paste(Image.open(p).resize((T, T)), (P + i * (T + P), P)); d.text((P + i * (T + P), P + T + 12), f'{name} · option {v.upper()}', font=f, fill=(19, 19, 18))
    o.save(OUT / f'sheet-{grp}.jpg', quality=88)
print('ok', todo)
