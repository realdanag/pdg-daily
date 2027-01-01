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

# Slides 3 to 7 with real work: Danag's client flyers (Scents & Spice, Maison Yusif) and real food photos
# (Pexels, free licence) for the concept shop Kofi's Kitchen. Spliced into make.py between slide 2 and slide 8.
A = R / 'portfolio' / 'src' / 'assets'; PH = D / 'photos'
def u(p): return p.as_uri()

def fly(name, w, boxes=(), cap='', r=18, pos='center'):
    h = round(w * 1.25)
    bx = ''.join(f'<div class="a" style="left:{x0*100}%;top:{y0*100}%;width:{(x1-x0)*100}%;height:{(y1-y0)*100}%;border:3px dashed {GOLD};border-radius:8px;box-shadow:0 0 0 2px rgba(10,22,48,.35)"></div>' for x0, y0, x1, y1 in boxes)
    c = f'<div class="lab" style="margin-top:14px;font-size:18px">{cap}</div>' if cap else ''
    return (f'<div style="width:{w}px"><div style="position:relative;width:{w}px;height:{h}px;border-radius:{r}px;overflow:hidden;box-shadow:0 16px 36px rgba(10,22,48,.2)">'
            f'<img src="{u(A/(name+".jpg"))}" style="width:100%;height:100%;object-fit:cover;object-position:{pos};display:block">{bx}</div>{c}</div>')

# 3 colours: Scents & Spice palette, connectors into three real flyers
def s3(i, T):
    sw = [('#12284A', 'Navy', 'Base', '#fff', 42), ('#FFFFFF', 'White', 'Space', INK, 34), ('#209CFE', 'Sky blue', 'Highlight', INK, 24)]
    gap = 14; tot = 912 - 2 * gap; x = 0; bars = ''; mids = []
    for c, nm, role, tc, p in sw:
        w = tot * p / 100
        bars += (f'<div class="a" style="left:{x}px;top:0;width:{w}px"><div style="display:flex;justify-content:space-between;align-items:baseline"><span style="font-weight:900;font-size:26px;letter-spacing:-.5px">{nm}</span><span class="lab" style="font-size:17px">{role}</span></div>'
                 f'<div style="margin-top:10px;height:130px;border-radius:18px;background:{c};border:{"2px solid #d9dee7" if c=="#FFFFFF" else "none"};position:relative">'
                 f'<span class="a" style="left:16px;bottom:14px;writing-mode:vertical-rl;transform:rotate(180deg);font-weight:700;font-size:15px;letter-spacing:2px;color:{tc}">{c}</span></div></div>')
        mids.append(x + w / 2); x += w + gap
    fw, fg = 292, 18; tx = [fw / 2 + k * (fw + fg) for k in range(3)]
    lines = ''.join(f'<path d="M{m} 176 C{m} 236,{t} 226,{t} 280" fill="none" stroke="{INK}" stroke-width="2" stroke-dasharray="6 6"/><circle cx="{m}" cy="176" r="6" fill="{INK}"/><circle cx="{t}" cy="280" r="8" fill="#fff" stroke="{INK}" stroke-width="3"/>' for m, t in zip(mids, tx))
    fl = ''.join(fly(n, fw) for n in ['fl-persian', 'ss-restock', 'ss-student'])
    return f'''<div class="col"><div><div class="ey">01 · COLOURS</div><div class="h">{H("Pick your colours<br>once")}</div>
<div class="p">Scents &amp; Spice sticks to navy, white and one bright blue, so every post looks like them.</div></div>
<div><div style="position:relative;height:650px">{bars}
<div class="a" style="left:0;top:286px;display:flex;gap:{fg}px">{fl}</div>
<svg class="a" style="left:0;top:0;overflow:visible;z-index:3" width="912" height="650">{lines}</svg></div>
<div class="lab" style="font-size:19px;margin-top:6px">Real client work by DANAG STUDIO for Scents &amp; Spice.</div></div></div>'''
slides.append(s3)

# 4 fonts: Maison Yusif headlines boxed
slides.append(lambda i, T: f'''<div class="col"><div><div class="ey">02 · FONTS</div><div class="h">{H("One headline style.<br>Every post")}</div>
<div class="p">Maison Yusif uses the same tall, bold capitals for every headline, with one plain font for the details.</div></div>
<div><div style="display:flex;gap:18px">
{fly('my-beast-nj', 292, [(.04, .225, .97, .555)])}{fly('my-tamale', 292, [(.13, .165, .87, .25)])}{fly('my-dallas', 292, [(.13, .35, .61, .59)])}</div>
<div style="display:flex;align-items:center;gap:14px;margin-top:30px"><span class="pill" style="background:{GOLD}">Same font</span><span class="pill" style="background:{INK};color:#fff">Same weight</span><span class="pill" style="border:2px solid {INK};padding:8px 24px">Same colour</span></div>
<div class="lab" style="font-size:19px;margin-top:18px">Real client work by DANAG STUDIO for Maison Yusif.</div></div></div>''')

# 5 logo: Maison Yusif logo top centre, with a guide line
def s5(i, T):
    ex = lambda x: (x - .027) / .946  # exclyusif is slightly narrower than 4:5, so cover crops its sides
    return f'''<div class="col"><div><div class="ey">03 · LOGO</div><div class="h">{H("Give your logo<br>one home")}</div>
<div class="p">Top and centre, every time. People learn where to look, and the brand is seen before the offer.</div></div>
<div><div style="position:relative;display:flex;gap:18px">
{fly('my-exclyusif', 292, [(ex(.35), .025, ex(.65), .1)])}{fly('my-xmas', 292, [(.37, .025, .63, .155)])}{fly('my-100k', 292, [(.39, .02, .61, .125)])}
<div class="a" style="left:-24px;right:-24px;top:26px;border-top:2px dashed {INK};opacity:.5"></div></div>
<div style="display:flex;align-items:center;gap:14px;margin-top:30px"><span class="pill" style="background:{GOLD}">Same spot</span><span class="pill" style="background:{INK};color:#fff">Every post</span><span class="lab">Top and centre.</span></div>
<div class="lab" style="font-size:19px;margin-top:18px">Real client work by DANAG STUDIO for Maison Yusif.</div></div></div>'''
slides.append(s5)

# Kofi's Kitchen (concept) built from real food photos
JOL, WAK, KEL, POT = [u(PH / f'{n}.jpg') for n in (17952748, 32612769, 12362284, 36707708)]
def kk_post(w, h, img, l1, l2, price, pos='center'):
    k = w / 268
    return (f'<div style="position:relative;width:{w}px;height:{h}px;border-radius:{16*k}px;overflow:hidden;background:{G};box-shadow:0 14px 32px rgba(10,22,48,.18)">'
            f'<img src="{img}" class="a" style="left:0;top:0;width:100%;height:58%;object-fit:cover;object-position:{pos}">'
            f'<div class="a" style="left:{12*k}px;top:{12*k}px;width:{30*k}px;height:{30*k}px;border-radius:50%;background:{G};color:{OR};display:flex;align-items:center;justify-content:center;font-weight:900;font-size:{12*k}px;border:{2*k}px solid {CR}">KK</div>'
            f'<div class="a" style="left:{16*k}px;top:{h*.58+14*k}px;font-weight:900;font-size:{28*k}px;line-height:1;letter-spacing:{-1*k}px;color:{CR}">{l1}<br><span style="color:{OR}">{l2}</span></div>'
            f'<div class="a" style="left:{16*k}px;bottom:{14*k}px;padding:{5*k}px {12*k}px;border-radius:{20*k}px;background:{OR};color:{G};font-weight:900;font-size:{12*k}px">{price}</div>'
            f'<div class="a" style="right:{14*k}px;bottom:{18*k}px;font-weight:600;font-size:{9.5*k}px;color:{CR};opacity:.8">000 000 0000</div></div>')

# 6 layout: template -> two real-photo posts
def s6(i, T):
    blk = lambda t, y, h, w='calc(100% - 32px)', x=16: f'<div class="a" style="left:{x}px;top:{y}px;width:{w};height:{h}px;border-radius:10px;background:#eef1f5;border:1.5px dashed #9aa4b6;display:flex;align-items:center;padding-left:12px;font-weight:700;font-size:15px;color:#6b7488">{t}</div>'
    tpl = (f'<div style="position:relative;width:268px;height:335px;border-radius:16px;border:2px solid {INK};background:#fff">'
           + blk('Picture', 12, 170) + blk('Headline', 208, 40) + blk('Line two', 254, 26, '120px') + blk('Price', 292, 30, '90px') + '</div>')
    arr = f'<svg width="40" height="40" viewBox="0 0 40 40"><path d="M6 20 H32 M23 11 L32 20 L23 29" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    cap = lambda t: f'<div class="lab" style="margin-top:16px;text-align:center">{t}</div>'
    return f'''<div class="col"><div><div class="ey">04 · LAYOUT</div><div class="h">{H("Build one template,<br>swap the words")}</div>
<div class="p">Keep the grid the same. Only the photo, words and price change, so a new post takes minutes.</div></div>
<div><div style="display:flex;align-items:center;justify-content:space-between">
<div>{tpl}{cap('The template')}</div>{arr}<div>{kk_post(268, 335, JOL, 'Jollof', 'Friday.', 'GH₵ 60')}{cap('Post one')}</div>{arr}<div>{kk_post(268, 335, WAK, 'Waakye', 'special.', 'GH₵ 45', 'center 55%')}{cap('Post two')}</div></div>
<div class="lab" style="font-size:19px;margin-top:26px">Kofi's Kitchen is a concept. Food photos: Pexels.</div></div></div>'''
slides.append(s6)

# 7 example: the same shop, two feeds, real photos in both
def grid(tiles, bgc='#fff'):
    hd = (f'<div class="a" style="left:22px;top:20px;width:40px;height:40px;border-radius:50%;background:{G};color:{OR};display:flex;align-items:center;justify-content:center;font-weight:900;font-size:15px">KK</div>'
          f'<div class="a" style="left:74px;top:21px;color:#1d1d1d;font-weight:800;font-size:16px">Kofi\'s Kitchen</div><div class="a" style="left:74px;top:42px;color:#8a8a8a;font-weight:500;font-size:12px">@kofiskitchen · Osu</div>')
    pos = [(22, 78), (205, 78), (22, 290), (205, 290)]
    return f'<div style="width:400px;height:500px;position:relative;overflow:hidden;font-family:M;background:{bgc}">{hd}' + ''.join(f'<div class="a" style="left:{x}px;top:{y}px">{t}</div>' for (x, y), t in zip(pos, tiles)) + '</div>'
def bt(bg, inner): return f'<div style="position:relative;width:173px;height:202px;border-radius:6px;overflow:hidden;background:{bg}">{inner}</div>'
img = lambda src, css: f'<img src="{src}" class="a" style="object-fit:cover;{css}">'
before = grid([
    bt('#e53935', img(JOL, 'left:40px;top:70px;width:110px;height:110px;border-radius:50%;border:4px solid #ffeb3b') + '<div class="a" style="left:10px;top:10px;font-family:\'DejaVu Sans\';font-weight:bold;font-size:22px;color:#ffeb3b;line-height:1">JOLLOF<br>FRIDAY!!!</div>'),
    bt('#7b1fa2', img(WAK, 'inset:0;width:100%;height:100%;opacity:.55') + '<div class="a" style="left:10px;top:12px;font-family:\'DejaVu Serif\';font-style:italic;font-size:24px;color:#fff">Waakye<br>combo</div>'),
    bt('#26c6da', img(KEL, 'right:10px;bottom:10px;width:88px;height:112px;transform:rotate(8deg)') + '<div class="a" style="left:8px;top:10px;font-family:\'DejaVu Sans Mono\';font-size:18px;color:#e91e63;font-weight:bold">NEW:<br>Kelewele</div><div class="a" style="left:8px;top:60px;font-family:\'DejaVu Sans\';font-size:10px;color:#333">spicy &amp; sweet</div>'),
    bt('#6d4c41', img(POT, 'left:0;top:0;width:100%;height:60%') + '<div class="a" style="left:10px;bottom:34px;font-family:\'DejaVu Serif\';font-weight:bold;font-size:22px;color:#64b5f6">Order now!</div><div class="a" style="left:10px;bottom:12px;font-size:10px;color:#cddc39;font-weight:700">000 000 0000</div>')])
after = grid([kk_post(173, 202, JOL, 'Jollof', 'Friday.', 'GH₵ 60'), kk_post(173, 202, WAK, 'Waakye', 'special.', 'GH₵ 45', 'center 55%'),
              kk_post(173, 202, KEL, 'Hot', 'kelewele.', 'GH₵ 20'), kk_post(173, 202, POT, 'Order', 'today.', 'GH₵ 60', 'center 60%')])
card = lambda html: f'<div style="width:440px;height:550px;border-radius:26px;overflow:hidden;position:relative;box-shadow:0 20px 44px rgba(10,22,48,.18)"><div style="position:absolute;left:0;top:0;width:400px;height:500px;transform:scale(1.1);transform-origin:0 0">{html}</div></div>'
slides.append(lambda i, T: f'''<div class="col"><div><div class="ey">EXAMPLE</div><div class="h">{H("Same shop,<br>two feeds")}</div>
<div class="p">Same food, same photos. Left, a new look on every post. Right, one look. Which would you order from?</div></div>
<div><div style="display:flex;justify-content:space-between">
<div>{card(before)}<div style="display:flex;gap:14px;align-items:center;margin-top:22px"><span class="pill" style="border:2px solid {INK};padding:8px 24px">Before</span><span class="lab">Four posts, four shops.</span></div></div>
<div>{card(after)}<div style="display:flex;gap:14px;align-items:center;margin-top:22px"><span class="pill" style="background:{GOLD}">After</span><span class="lab">One brand at a glance.</span></div></div></div>
<div class="lab" style="font-size:19px;margin-top:22px">Kofi's Kitchen is a concept. Food photos: Pexels.</div></div></div>''')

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
