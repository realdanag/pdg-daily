import re,sys,json
from playwright.sync_api import sync_playwright
from PIL import Image
R='/home/claude/pdg-daily'; sys.path.insert(0,f'{R}/book-flyer')
from contacts import IC
F=f'{R}/fonts/'; G='#FFC107'; N='#022452'; RD1='#B20E26'; RD2='#3A000A'
def logo(kind,h=56):
    s=re.sub(r'<\?xml[^>]*>','',open(f'{R}/book-flyer/logo-on-{kind}.svg').read())
    return s.replace('<svg',f'<svg style="height:{h}px;width:auto;display:block"',1)
M=json.load(open(f'{R}/book-flyer/mark.json'))
def mark(style,fill):
    return f'<svg class="mk" style="{style}" fill="{fill}"><path fill-rule="evenodd" d="{M["nodot"]}"/><path d="{M["dot"]}"/></svg>'
def ic(k,bg,fg='#fff',s=38):
    return f'<span style="width:{s}px;height:{s}px;border-radius:50%;background:{bg};display:inline-flex;align-items:center;justify-content:center;flex:none"><svg viewBox="0 0 24 24" width="{s//2}" height="{s//2}" style="color:{fg}">{IC[k]}</svg></span>'
FONTS=f'''@font-face{{font-family:M;font-weight:400;src:url({F}montserrat-latin-400-normal.woff2)}}@font-face{{font-family:M;font-weight:500;src:url({F}montserrat-latin-500-normal.woff2)}}@font-face{{font-family:M;font-weight:600;src:url({F}montserrat-latin-600-normal.woff2)}}@font-face{{font-family:M;font-weight:700;src:url({F}montserrat-latin-700-normal.woff2)}}@font-face{{font-family:M;font-weight:900;src:url({F}montserrat-latin-900-normal.woff2)}}@font-face{{font-family:GB;src:url(file:///home/claude/fonts-private/Gobold%20Extra2.otf)}}@font-face{{font-family:S;src:url({F}sacramento-latin-400-normal.woff2)}}
*{{margin:0;padding:0;box-sizing:border-box}}body{{width:1080px;height:1350px;overflow:hidden;position:relative;font-family:M}}.a{{position:absolute}}'''
GRAIN='<svg class="a" style="inset:0;width:1080px;height:1350px;opacity:.09;mix-blend-mode:overlay;pointer-events:none"><filter id="g"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" stitchTiles="stitch"/><feColorMatrix type="saturate" values="0"/></filter><rect width="100%" height="100%" filter="url(#g)"/></svg>'
FIT='<script>document.querySelectorAll("svg.mk").forEach(s=>{const b=s.getBBox();s.setAttribute("viewBox",`${b.x} ${b.y} ${b.width} ${b.height}`)})</script>'
def render(html,out,css=''):
    doc=f'<html><head><style>{FONTS}{css}</style></head><body>{html}{FIT}</body></html>'
    open(f'{out}.html','w').write(doc)
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg=b.new_page(viewport={'width':1080,'height':1350},device_scale_factor=2)
        pg.goto(f'file://{out}.html'); pg.wait_for_timeout(1200); pg.screenshot(path='/tmp/_r.png')
        im=Image.open('/tmp/_r.png').convert('RGB'); im.save(f'{out}.jpg',quality=93,subsampling=0); im.resize((1080,1350),Image.LANCZOS).save(f'{out}-1080.jpg',quality=93); b.close()
