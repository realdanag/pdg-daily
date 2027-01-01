"""Design Tip 21 in Style D (Tips carousel). usage: python3 edu-posts/21d/make.py"""
import json, re, pathlib
from PIL import Image, ImageEnhance
import numpy as np
from playwright.sync_api import sync_playwright

D = pathlib.Path(__file__).resolve().parent; R = D.parents[1]; F = R / 'fonts'; K = R / 'edu-kit'
MK = json.load(open(K / 'mark.json')); IC = json.load(open(R / 'book-flyer' / 'icons.json'))
OLD = json.load(open(R / 'edu-posts' / '21' / 'spec.json'))
logo_w = re.sub(r'<\?xml[^>]*>', '', (R / 'book-flyer' / 'logo-on-white.svg').read_text())
def logo(h): return logo_w.replace('<svg', f'<svg style="height:{h}px;width:auto;display:block"', 1)

# ---------- cover photo: whiten the backdrop, place the model right ----------
ph = Image.open(D / 'cover-photo.jpg').convert('RGB')
ph = ImageEnhance.Contrast(ph).enhance(1.04); ph = ImageEnhance.Sharpness(ph).enhance(1.25)
a = np.asarray(ph).astype(np.float32); mn = a.min(axis=2, keepdims=True)
t = np.clip((mn - 212) / (232 - 212), 0, 1); a = a * (1 - t) + 255 * t
ph = Image.fromarray(a.clip(0, 255).astype(np.uint8))
s = 1440 / ph.height; ph = ph.resize((round(ph.width * s), 1440), Image.LANCZOS)
cv = Image.new('RGB', (1080, 1350), 'white'); cv.paste(ph, (160, 60))
c = np.asarray(cv).astype(np.float32); mn = c.min(axis=2); sat = c.max(axis=2) - mn
yy, xx = np.mgrid[0:1350, 0:1080]; zone = (yy < 165) | (xx > 985) & (yy < 440)
w = zone & (sat < 14) & (mn > 185); c[w] = 255
cv = Image.fromarray(c.astype(np.uint8))
cv.save(D / 'cover-bg.png')
pn = Image.open(D / 'cover-photo-navy.jpg').convert('RGB')
pn = ImageEnhance.Contrast(pn).enhance(1.05); pn = ImageEnhance.Sharpness(pn).enhance(1.2)
s2 = 1440 / pn.height; pn = pn.resize((round(pn.width * s2), 1440), Image.LANCZOS)
cn = Image.new('RGB', (1080, 1350)); cn.paste(pn, (150, -20))
strip = pn.crop((0, 0, 150, 1440)).transpose(Image.FLIP_LEFT_RIGHT); cn.paste(strip, (0, -20))
cn.save(D / 'cover-bg-navy.png')
logo_n = re.sub(r'<\?xml[^>]*>', '', (R / 'book-flyer' / 'logo-on-navy.svg').read_text())

INK = '#0A1630'; GOLD = '#FFC107'; MUT = '#4A5468'
CSS = f'''@font-face{{font-family:M;font-weight:500;src:url({(F/"montserrat-latin-500-normal.woff2").as_uri()})}}
@font-face{{font-family:M;font-weight:600;src:url({(F/"montserrat-latin-600-normal.woff2").as_uri()})}}
@font-face{{font-family:M;font-weight:700;src:url({(F/"montserrat-latin-700-normal.woff2").as_uri()})}}
@font-face{{font-family:M;font-weight:900;src:url({(F/"montserrat-latin-900-normal.woff2").as_uri()})}}
@font-face{{font-family:SC;src:url({(F/"sacramento-latin-400-normal.woff2").as_uri()})}}
*{{margin:0;padding:0;box-sizing:border-box}}body{{width:1080px;height:1350px;overflow:hidden;font-family:M;color:{INK}}}
.s{{position:relative;width:1080px;height:1350px;overflow:hidden;background:#fff}}.a{{position:absolute}}
.hd{{position:absolute;left:84px;right:84px;top:60px;display:flex;justify-content:space-between;align-items:center;z-index:5}}
.tag{{font-weight:700;font-size:17px;letter-spacing:4px;color:{INK};opacity:.62}}
.ft{{position:absolute;left:84px;right:84px;bottom:50px;display:flex;justify-content:space-between;align-items:center;font-weight:600;font-size:18px;z-index:5}}
.ft span{{opacity:.6}}
.ey{{font-weight:900;font-size:20px;letter-spacing:5px;color:#a87c00}}
.h{{font-weight:900;font-size:76px;line-height:1.02;letter-spacing:-2.5px;margin-top:16px}}
.dot{{display:inline-block;width:.2em;height:.2em;border-radius:50%;background:{GOLD};margin-left:.04em}}
.p{{font-weight:500;font-size:30px;line-height:1.42;color:{MUT};margin-top:22px;max-width:900px}}
.col{{position:absolute;left:84px;right:84px;top:150px;bottom:110px;display:flex;flex-direction:column;justify-content:space-evenly}}
.pill{{display:inline-block;padding:10px 26px;border-radius:30px;font-weight:700;font-size:22px}}
.lab{{font-weight:600;font-size:21px;color:{MUT}}}'''

def mark(): return f'<svg class="a" viewBox="252 255 749 664" style="right:-230px;bottom:-80px;width:780px;opacity:.045"><path fill="#022452" fill-rule="evenodd" d="{MK["nodot"]}"/><path fill="#022452" d="{MK["dot"]}"/></svg>'
ARROW = f'<svg width="54" height="54" viewBox="0 0 54 54"><circle cx="27" cy="27" r="25.5" fill="none" stroke="{INK}" stroke-width="2"/><path d="M19 35 L35 19 M22 19 H35 V32" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def small_arrow(c, bg='none'): return f'<svg width="44" height="44" viewBox="0 0 44 44"><circle cx="22" cy="22" r="20.5" fill="{bg}" stroke="{c}" stroke-width="1.8"/><path d="M16 28 L28 16 M19 16 H28 V25" fill="none" stroke="{c}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def head(i, T): return f'<div class="hd">{ARROW}<span class="tag">#DESIGNTIPS · {i:02d}/{T:02d}</span></div>'
def foot(last): return f'<div class="ft">{logo(34)}<span>@thedanagstudio &nbsp;·&nbsp; {"Save for later" if last else "Swipe &rarr;"}</span></div>'
def H(t): return t + '<span class="dot"></span>'

# ---------- one post tile, reused so every example is the same system ----------
def tile(w, h, bg, fg, ac, l1, l2, small, org, orgbg, orgfg, extra='', logo_pos='top'):
    k = w / 292
    o = (f'<div class="a" style="left:{18*k}px;{"top" if logo_pos=="top" else "bottom"}:{18*k}px;display:flex;align-items:center;gap:{8*k}px">'
         f'<span style="width:{30*k}px;height:{30*k}px;border-radius:50%;background:{orgbg};color:{orgfg};display:flex;align-items:center;justify-content:center;font-weight:900;font-size:{12*k}px">{org[0]}</span>'
         f'<span style="font-weight:900;font-size:{11*k}px;letter-spacing:{2*k}px;color:{fg}">{org[1]}</span></div>')
    top = 64 if logo_pos == 'top' else 24
    return (f'<div style="position:relative;width:{w}px;height:{h}px;border-radius:{18*k}px;overflow:hidden;background:{bg};box-shadow:0 14px 34px rgba(10,22,48,.14)">{extra}{o}'
            f'<div class="a" style="left:{18*k}px;top:{top*k}px;font-weight:900;font-size:{34*k}px;line-height:1;letter-spacing:{-1.2*k}px;color:{fg}">{l1}<br><span style="color:{ac}">{l2}</span></div>'
            f'<div class="a" style="left:{18*k}px;{"bottom" if logo_pos=="top" else "top"}:{(20 if logo_pos=="top" else 150)*k}px;font-weight:600;font-size:{13*k}px;color:{fg};opacity:.85">{small}</div></div>')

G, CR, OR = '#0f3d2e', '#f6ecd9', '#f08a24'
KK = ('KK', "KOFI'S KITCHEN")
def orb(c1, c2, k=1): return f'<div class="a" style="right:{-40*k}px;bottom:{-40*k}px;width:{190*k}px;height:{190*k}px;border-radius:50%;background:radial-gradient(circle at 35% 35%,{c1},{c2});box-shadow:0 0 {60*k}px {c1}"></div>'

slides = []
# 1 cover
def cover(i, T, nv=False): return f'''<img class="a" src="{(D/('cover-bg-navy.png' if nv else 'cover-bg.png')).as_uri()}" style="left:0;top:0;width:1080px;height:1350px">
<div class="a" style="left:84px;bottom:150px;width:520px">
<div class="ey" style="color:{GOLD if nv else '#a87c00'}">DESIGN TIP 21</div>
<div id="tt" style="display:inline-block;width:max-content;color:{'#fff' if nv else INK};font-weight:900;line-height:.98;letter-spacing:-3px;margin-top:22px;text-transform:uppercase">One<br>business,<br>{'<span style="color:'+GOLD+'">One look.</span>' if nv else '<span style="background:linear-gradient(transparent 14%,'+GOLD+' 14%,'+GOLD+' 88%,transparent 88%);padding:0 10px;margin-left:-10px">One look.</span>'}</div>
<div style="font-weight:600;font-size:28px;line-height:1.4;margin-top:28px;color:{'rgba(255,255,255,.78)' if nv else MUT}">Why matching posts<br>earn <span style="color:{GOLD if nv else INK};{'' if nv else 'border-bottom:5px solid '+GOLD}">more trust</span>.</div></div>
<script>const e=document.getElementById('tt');let f=120;e.style.fontSize=f+'px';while(e.offsetWidth>450&&f>40){{f-=2;e.style.fontSize=f+'px'}}
</script>'''
slides.append(cover)

# 2 the idea: four proportion cards
def pc(bg, fg, bd, num, lab, role, ac):
    return (f'<div style="position:relative;height:300px;border-radius:30px;background:{bg};border:2px solid {bd};padding:30px 32px;color:{fg}">'
            f'<div class="a" style="right:24px;top:24px">{small_arrow(fg)}</div>'
            f'<div style="display:flex;align-items:baseline;gap:16px"><span style="font-weight:900;font-size:92px;letter-spacing:-4px;line-height:1">{num}</span><span style="font-weight:900;font-size:19px;letter-spacing:3px;color:{ac}">{lab}</span></div>'
            f'<div class="a" style="left:32px;bottom:30px;font-weight:700;font-size:26px">{role}</div></div>')
slides.append(lambda i, T: f'''<div class="col"><div><div class="ey">THE IDEA</div><div class="h">{H("What consistency<br>really means")}</div>
<div class="p">Every post uses the same colours, fonts, logo spot and layout, so people know it's you before they read your name.</div></div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:22px">
{pc('#fff', INK, INK, '2–3', 'COLOURS', 'The same set, always', '#a87c00')}
{pc(INK, '#fff', INK, '2', 'FONTS', 'Headline and body', GOLD)}
{pc(GOLD, INK, GOLD, '1', 'LOGO SPOT', 'Same corner, same size', INK)}
{pc('#fff', INK, INK, '1', 'LAYOUT', 'Swap words, keep the grid', '#a87c00')}
</div></div>''')

# 3 colours: swatches with connectors into three posts
def s3(i, T):
    sw = [(G, 60, '#0F3D2E', '#fff', 'Background'), (CR, 30, '#F6ECD9', INK, 'Cards'), (OR, 10, '#F08A24', INK, 'Buttons')]
    tot = 912 - 2 * 14; x = 0; bars = ''; mids = []
    for c, p, hx, tc, role in sw:
        w = tot * p / 100
        bars += (f'<div class="a" style="left:{x}px;top:0;width:{w}px"><div style="font-weight:900;font-size:30px;letter-spacing:-1px">{p}%</div>'
                 f'<div style="margin-top:10px;height:170px;border-radius:18px;background:{c};border:{"2px solid #e6dcc6" if c==CR else "none"};position:relative">'
                 f'<span class="a" style="left:18px;bottom:16px;writing-mode:vertical-rl;transform:rotate(180deg);font-weight:700;font-size:16px;letter-spacing:2px;color:{tc}">{hx}</span></div></div>')
        mids.append(x + w / 2); x += w + 14
    tw, th, g = 292, 330, 18
    tiles = [tile(tw, th, G, CR, OR, 'Jollof', 'Friday.', 'Order · 000 000 0000', KK, OR, G),
             tile(tw, th, CR, G, OR, 'Waakye', 'combo.', 'Egg · Gari · Wele', KK, G, OR),
             tile(tw, th, G, CR, OR, 'Order', 'now.', '', KK, OR, G, extra=f'<div class="a" style="left:18px;right:18px;bottom:18px;height:44px;border-radius:12px;background:{OR};color:{G};display:flex;align-items:center;justify-content:center;font-weight:900;font-size:16px">000 000 0000</div>')]
    tx = [tw / 2, tw + g + tw / 2, 2 * (tw + g) + tw / 2]
    targets = [(tx[0], 356), (tx[1], 356), (tx[2], 356)]
    lines = ''.join(f'<path d="M{m} 214 C{m} 290,{tx_} 280,{tx_} {ty}" fill="none" stroke="{INK}" stroke-width="2" stroke-dasharray="6 6"/><circle cx="{m}" cy="214" r="6" fill="{INK}"/><circle cx="{tx_}" cy="{ty}" r="8" fill="#fff" stroke="{INK}" stroke-width="3"/>'
                    for m, (tx_, ty) in zip(mids, targets))
    return f'''<div class="col"><div><div class="ey">01 · COLOURS</div><div class="h">{H("Pick your colours<br>once")}</div>
<div class="p">Choose two or three and use them on every post. One set, doing every job:</div></div>
<div style="position:relative;height:720px">{bars}
<div class="a" style="left:0;top:360px;display:flex;gap:{g}px">{''.join(tiles)}</div>
<svg class="a" style="left:0;top:0;overflow:visible;z-index:3" width="912" height="720">{lines}</svg></div></div>'''
slides.append(s3)

# 4 fonts: two specimen cards + three posts using them
AH = ('AH', "AMA'S HAIR STUDIO"); PL, PU, RO = '#f8e1e8', '#4a1838', '#d9577f'
def spec_card(bg, fg, bd, w, lab, name, sample, ac):
    return (f'<div style="position:relative;height:330px;border-radius:30px;background:{bg};border:2px solid {bd};padding:30px 34px;color:{fg}">'
            f'<div class="a" style="right:26px;top:26px">{small_arrow(fg)}</div>'
            f'<div style="font-weight:{w};font-size:120px;letter-spacing:-4px;line-height:1">Aa</div>'
            f'<div style="margin-top:18px;font-weight:900;font-size:18px;letter-spacing:3px;color:{ac}">{lab}</div>'
            f'<div style="margin-top:6px;font-weight:{w};font-size:30px">{name}</div>'
            f'<div class="a" style="left:34px;bottom:28px;font-weight:{w};font-size:22px;opacity:.75">{sample}</div></div>')
slides.append(lambda i, T: f'''<div class="col"><div><div class="ey">02 · FONTS</div><div class="h">{H("Two fonts.<br>Every post")}</div>
<div class="p">One bold font for headlines, one plain font for the details. Never a new font for each post.</div></div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:22px">
{spec_card(INK, '#fff', INK, 900, 'HEADLINES', 'Montserrat Black', 'Knotless braids.', GOLD)}
{spec_card('#fff', INK, INK, 500, 'BODY TEXT', 'Montserrat Medium', 'Book · 000 000 0000', '#a87c00')}</div>
<div style="display:flex;gap:18px">
{tile(292, 250, PL, PU, RO, 'Knotless', 'braids.', 'Book · 000 000 0000', AH, PU, PL)}
{tile(292, 250, PU, '#fff', '#f29bb8', 'Silk', 'press.', 'From Friday', AH, PL, PU)}
{tile(292, 250, PL, PU, RO, 'Wig', 'install.', 'Walk-ins welcome', AH, PU, PL)}</div></div>''')

# 5 logo: same spot, gold dashed frames and a guide line
TT = ('TT', 'TAMALE THREADS'); RU, SA, DK = '#a4471f', '#f2e4d3', '#2b1409'
def s5(i, T):
    fr = '<div class="a" style="left:8px;bottom:8px;width:188px;height:50px;border:3px dashed #FFC107;border-radius:10px;z-index:4"></div>'
    ts = [tile(292, 365, RU, '#fff8ef', '#ffd2a8', 'Smocks', 'made to fit.', 'Measured by hand', TT, SA, DK, logo_pos='bottom'),
          tile(292, 365, SA, DK, RU, 'Kaftans', 'for Eid.', 'Order by the 20th', TT, DK, SA, logo_pos='bottom'),
          tile(292, 365, RU, '#fff8ef', '#ffd2a8', 'Alterations', 'in 2 days.', 'Mon to Sat', TT, SA, DK, logo_pos='bottom')]
    ts = [f'<div style="position:relative">{t}{fr}</div>' for t in ts]
    return f'''<div class="col"><div><div class="ey">03 · LOGO</div><div class="h">{H("Give your logo<br>one home")}</div>
<div class="p">Pick one corner and one size, then keep it there. People learn exactly where to look.</div></div>
<div><div style="position:relative;display:flex;gap:18px">{''.join(ts)}
<div class="a" style="left:-20px;right:-20px;top:332px;border-top:2px dashed {INK};opacity:.45;z-index:5"></div></div>
<div style="display:flex;align-items:center;gap:16px;margin-top:34px"><span class="pill" style="background:{GOLD}">Same spot</span><span class="pill" style="background:{INK};color:#fff">Same size</span><span class="lab">on every single post.</span></div></div></div>'''
slides.append(s5)

# 6 layout: template wireframe -> two posts
FS = ('FS', 'FRESH SQUEEZE'); FG = '#1d3b27'
def s6(i, T):
    blk = lambda t, y, h, w='calc(100% - 36px)': f'<div class="a" style="left:18px;top:{y}px;width:{w};height:{h}px;border-radius:10px;background:#eef1f5;border:1.5px dashed #9aa4b6;display:flex;align-items:center;padding-left:14px;font-weight:700;font-size:15px;color:#6b7488">{t}</div>'
    tpl = (f'<div style="position:relative;width:268px;height:335px;border-radius:18px;border:2px solid {INK};background:#fff">'
           + blk('Logo', 16, 34, '130px') + blk('Headline', 64, 44) + blk('Line two', 114, 34, '150px') + blk('Picture', 162, 106) + blk('Price', 282, 36, '110px') + '</div>')
    p = lambda a, b, pr, c1, c2: tile(268, 335, FG, '#fff', c1, a, b, '', FS, GOLD, FG,
        extra=orb(c1, c2, .85) + f'<div class="a" style="left:16px;bottom:16px;padding:7px 16px;border-radius:20px;background:{GOLD};color:{FG};font-weight:900;font-size:15px;z-index:2">{pr}</div>')
    arr = f'<svg width="40" height="40" viewBox="0 0 40 40"><path d="M6 20 H32 M23 11 L32 20 L23 29" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    cap = lambda t: f'<div class="lab" style="margin-top:18px;text-align:center">{t}</div>'
    return f'''<div class="col"><div><div class="ey">04 · LAYOUT</div><div class="h">{H("Build one template,<br>swap the words")}</div>
<div class="p">Keep the grid the same. Only the words, prices and pictures change, so posting takes minutes.</div></div>
<div style="display:flex;align-items:center;justify-content:space-between">
<div>{tpl}{cap('The template')}</div>{arr}<div>{p('Fresh', 'mango.', 'GH₵ 25', '#ffc93c', '#f29a05')}{cap('Post one')}</div>{arr}<div>{p('Cool', 'watermelon.', 'GH₵ 20', '#ff6f8e', '#e0244f')}{cap('Post two')}</div></div></div>'''
slides.append(s6)

# 7 example: the same shop, two feeds (before/after from the approved designs)
t1 = OLD['tips'][0]
card = lambda html: f'<div style="width:440px;height:550px;border-radius:26px;overflow:hidden;position:relative;box-shadow:0 20px 44px rgba(10,22,48,.18)"><div style="position:absolute;left:0;top:0;width:400px;height:500px;transform:scale(1.1);transform-origin:0 0">{html}</div></div>'
slides.append(lambda i, T: f'''<div class="col"><div><div class="ey">EXAMPLE</div><div class="h">{H("Same shop,<br>two feeds")}</div>
<div class="p">Left, a new look on every post. Right, one look. Which one would you trust with your order?</div></div>
<div style="display:flex;justify-content:space-between">
<div>{card(t1['before'])}<div style="display:flex;gap:14px;align-items:center;margin-top:22px"><span class="pill" style="border:2px solid {INK};padding:8px 24px">Before</span><span class="lab">Four posts, four shops.</span></div></div>
<div>{card(t1['after'])}<div style="display:flex;gap:14px;align-items:center;margin-top:22px"><span class="pill" style="background:{GOLD}">After</span><span class="lab">One brand at a glance.</span></div></div>
</div></div>''')

# 8 recap + CTA
ic = lambda k: f'<span style="width:52px;height:52px;border-radius:50%;background:{GOLD};display:inline-flex;align-items:center;justify-content:center"><svg viewBox="0 0 24 24" width="28" height="28" style="color:{INK}">{IC[k]}</svg></span>'
chip = lambda n, l, bg, fg, bd: f'<div style="flex:1;border-radius:24px;background:{bg};color:{fg};border:2px solid {bd};padding:22px 20px"><div style="font-weight:900;font-size:56px;letter-spacing:-2px;line-height:1">{n}</div><div style="font-weight:700;font-size:21px;margin-top:10px">{l}</div></div>'
plus = f'<span style="font-weight:900;font-size:34px;align-self:center">+</span>'
slides.append(lambda i, T: f'''<div class="col"><div><div class="ey">RECAP</div><div class="h" style="font-size:88px">{H("One business,<br>one look")}</div></div>
<div style="display:flex;gap:12px">{chip('2–3', 'colours', '#fff', INK, INK)}{plus}{chip('2', 'fonts', INK, '#fff', INK)}{plus}{chip('1', 'logo spot', GOLD, INK, GOLD)}{plus}{chip('1', 'layout', '#fff', INK, INK)}</div>
<div style="display:flex;align-items:center;gap:20px"><svg viewBox="0 0 24 24" width="50" height="50"><path d="M6 3h12v18l-6-4-6 4z" fill="none" stroke="{INK}" stroke-width="2"/></svg><span style="font-weight:600;font-size:32px;color:{MUT}">Save this for your next post.</span></div>
<div><div style="display:flex;align-items:center;justify-content:space-between;background:{INK};border-radius:70px;padding:30px 36px 30px 50px;color:#fff">
<span style="font-weight:900;font-size:32px">Want posts that match?</span><span style="font-weight:700;font-size:30px;color:{GOLD}">+233 (0)50 332 0548</span></div>
<div style="margin-top:34px;display:flex;align-items:center;gap:12px;font-weight:600;font-size:30px">{ic("IG")}{ic("TT")}{ic("X")}<span style="margin-left:12px">@thedanagstudio</span></div></div></div>''')

T = len(slides)
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page(viewport={'width': 1080, 'height': 1350}, device_scale_factor=2)
    jobs = [(i, fn, f'{i:02d}', False) for i, fn in enumerate(slides, 1)] + [(1, lambda i, T: cover(i, T, True), '01-navy', True)]
    for i, fn, nm, nv in jobs:
        hd = head(i, T); ft = foot(i == T)
        if nv:
            hd = hd.replace('stroke="#0A1630"', 'stroke="#fff"').replace('class="tag"', 'class="tag" style="color:#fff"')
            ft = f'<div class="ft" style="color:#fff">{logo_n.replace("<svg", "<svg style=\"height:34px;width:auto;display:block\"", 1)}<span>@thedanagstudio &nbsp;·&nbsp; Swipe &rarr;</span></div>'
        if i == 1:  # cover: keep the handle on the clear left side, never over the model
            lg_ = logo_n.replace("<svg", "<svg style=\"height:34px;width:auto;display:block\"", 1) if nv else logo(34)
            ft = f'<div class="ft" style="justify-content:flex-start;gap:22px;{"color:#fff" if nv else ""}">{lg_}<span>@thedanagstudio &nbsp;·&nbsp; Swipe &rarr;</span></div>'
        gr = f'<div class="a" style="inset:0;background-image:url({(R/"grain.png").as_uri()});background-size:256px;opacity:.16;mix-blend-mode:overlay;z-index:4"></div>' if nv else ''
        html = f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="s">{"" if i==1 else mark()}{gr}{hd}{fn(i,T)}{ft}</div></body></html>'
        i = nm; p = D / f'{nm}.html'; p.write_text(html); pg.goto(p.as_uri()); pg.wait_for_timeout(800)
        pg.screenshot(path=str(D / f'{i}.png'))
        im = Image.open(D / f'{i}.png').convert('RGB'); im.save(D / f'{i}.jpg', quality=95, subsampling=0)
        im.resize((1080, 1350), Image.LANCZOS).save(D / f'{i}-1080.jpg', quality=95, subsampling=0)
        (D / f'{i}.png').unlink(); p.unlink()
    b.close()
print('slides', T)
