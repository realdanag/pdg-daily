import re,json,sys
sys.argv=['x','/tmp/none']
import common as C
from common import *
B={'december':'c9dcd4eba6bda0054fcbbc985b03415b','month-end':'f3328060ce0e8f86e04a6c186436e76d','bold-brands':'7472467dddff95f72fb0c09e3a58d26b','look-sharp':'644e8e23d38c13987d28deba8685e3d8','menu':'ac407ae87e0005fec3a7ba42cebdadc6','slider-jollof':'0970d0e4b67af805bf08ab21ad37afb8'}
PROF='/_blob/8c725f2b30279bf9a29dd69c025b8a04'; GOB='/_blob/88a0a44b9d698c9709beb0d2d62e054b'
def markc(style,fill):
    s=re.sub(r'<\?xml[^>]*>','',open(f'{R}/book-flyer/logo-on-white.svg').read())
    s=s.replace('viewBox="0 0 1064 300"','viewBox="0 0 300 300" aria-hidden="true"',1).replace('<svg',f'<svg style="{style}"',1)
    return re.sub(r'fill="#[0-9A-Fa-f]{6}"',f'fill="{fill}"',s)
captured={}
def fake_render(html,out,css=''): captured[out]=html
C.render=fake_render; C.mark=markc
import builtins
for name in ['white1','red2','wed2','time1']:
    src=open(f'{name}.py').read().replace('from common import *','')
    g=dict(C.__dict__); g['render']=fake_render; g['mark']=markc
    exec(src,g)
def page(title,body,w=1080,h=1350):
    body=re.sub(r'file:///home/claude/posts/dec/tiles/([a-z-]+)\.jpg',lambda m:'/_blob/'+B[m.group(1)],body)
    body=body.replace('file:///home/claude/pdg-daily/refs/dec/profile-red.png',PROF)
    for k,v in {'man':'b5783a9a41786f5c5e8c547fac61554a','santa':'436c98ac29bca6dcc3744b9d87bed279','gift':'a17558bcee317a7d0cc4a7d43793c6f4'}.items(): body=body.replace(f'file:///home/claude/posts/dec/img/{k}_cut.png','/_blob/'+v)
    body=body.replace('<div class="a" style="','<div style="position:absolute;').replace('class="a" style="','style="position:absolute;')
    body=body.replace('font-family:GB;','font-family:\'Gobold Extra2\';')
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700;800;900&amp;display=swap" rel="stylesheet">
<style>
@font-face{{font-family:'Gobold Extra2';src:url({GOB}) format('opentype')}}
body{{margin:0}}
</style>
</helmet>
<div style="position:relative;width:{w}px;height:{h}px;overflow:hidden;font-family:Montserrat,sans-serif;box-sizing:border-box">
{body}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{w},"height":{h}}}}}'>
class Component extends DCLogic {{
renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>'''
P='/home/claude/canvas/dec/project/'
open(P+'Main.dc.html','w').write(page('Stop posting, start designing',captured['/home/claude/posts/dec/white1']))
open(P+'Wed-greeting.dc.html','w').write(page('Happy Wednesday, halfway there',captured['/home/claude/posts/dec/wed2']))
open(P+'Times-running-out.dc.html','w').write(page("Time's running out",captured['/home/claude/posts/dec/time1']))
open(P+'Christmas-flyer.dc.html','w').write(page('Is your Christmas flyer ready',captured['/home/claude/posts/dec/red2']))
import datetime
cj={"v":3,"createdOnFiles":{"v":1,"at":datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')},"title":"DANAG STUDIO · December posts","launch":{"view":"canvas"},"pages":[],
 "boards":{"Main.dc.html":{"x":0,"y":0,"w":1080,"h":1350,"title":"Tue 1 Dec · 1pm · Stop posting"},"Christmas-flyer.dc.html":{"x":1160,"y":0,"w":1080,"h":1350,"title":"Tue 1 Dec · 3pm · Christmas flyer"},"Wed-greeting.dc.html":{"x":2320,"y":0,"w":1080,"h":1350,"title":"Wed 2 Dec · 8:30 · Halfway there"},"Times-running-out.dc.html":{"x":3480,"y":0,"w":1080,"h":1350,"title":"Promo · Time's running out"}},
 "order":["Main.dc.html","Christmas-flyer.dc.html","Wed-greeting.dc.html","Times-running-out.dc.html"],"notes":{},"designSystems":[]}
json.dump(cj,open(P+'canvas.json','w'),indent=1)
for f in ['Main.dc.html','Christmas-flyer.dc.html','Wed-greeting.dc.html','Times-running-out.dc.html']: print(f,len(open(P+f).read()), 'file://' in open(P+f).read())
