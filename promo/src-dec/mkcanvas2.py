import re,json,sys,datetime,importlib
from PIL import Image
sys.argv=['x']
import common as C
BLOB=json.load(open('blobs.json'))   # local path -> /_blob/id
GOB='/_blob/88a0a44b9d698c9709beb0d2d62e054b'
def capture(script):
    cap={}
    g=dict(C.__dict__)
    import deco; importlib.reload(deco)
    deco.render=lambda html,out,css='':cap.__setitem__('h',html)
    C.render=deco.render
    src=open(script).read()
    g=dict(deco.__dict__) if 'from deco' in src else dict(C.__dict__)
    g['render']=deco.render
    exec(src.replace('from deco import *','').replace('from common import *',''),g)
    return cap['h']
def blob(p):
    p=p.replace('file://','')
    if p.endswith('.png') and p.replace('.png','.webp') in BLOB: p=p.replace('.png','.webp')
    return BLOB[p]
def page(title,body,w=1080,h=1350):
    rules=[]; n=[0]
    def img(m):
        tag=m.group(0); src=re.search(r'src="([^"]+)"',tag).group(1); st=re.search(r'style="([^"]*)"',tag).group(1)
        lp=src.replace('file://',''); W,H=Image.open(lp).size
        hm=re.search(r'(?<![-\w])height:(\d+)px',st); wm=re.search(r'(?<![-\w])width:(\d+)px',st)
        if hm and not wm: st+=f';width:{round(int(hm.group(1))*W/H)}px'
        if wm and not hm: st+=f';height:{round(int(wm.group(1))*H/W)}px'
        n[0]+=1; k=f'im{n[0]}'; rules.append(f'.{k}{{background:url({blob(src)}) center/100% 100% no-repeat}}')
        return f'<div class="{k}" aria-hidden="true" style="position:absolute;{st}"></div>'
    body=re.sub(r'<img class="a" [^>]*>',img,body)
    def bg(m):
        n[0]+=1; k=f'im{n[0]}'; rules.append(f'.{k}{{background:url({blob(m.group(1))}) center/cover no-repeat}}')
        return f'<div class="{k}" style="'
    body=re.sub(r'<div style="background:url\((file://[^)]+)\) center/cover;',bg,body)
    body=re.sub(r'<img src="(file://[^"]+)" style="',lambda m:f'<img src="{blob(m.group(1))}" style="',body)
    body=body.replace('<div class="a" style="','<div style="position:absolute;').replace('class="a" style="','style="position:absolute;')
    body=body.replace('font-family:GB;',"font-family:'Gobold Extra2';").replace('font-family:S;',"font-family:Sacramento;")
    assert 'file://' not in body, re.findall(r'file://\S{0,60}',body)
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
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700;800;900&amp;family=Sacramento&amp;display=swap" rel="stylesheet">
<style>
@font-face{{font-family:'Gobold Extra2';src:url({GOB}) format('opentype')}}
body{{margin:0}}
{chr(10).join(rules)}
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
BOARDS=[('white1.py','Main.dc.html','Stop posting, start designing','Tue 1 Dec · 1pm · Stop posting'),
        ('red3.py','Christmas-flyer.dc.html','Is your Christmas flyer ready','Promo · Christmas flyer'),
        ('wed2.py','Wed-greeting.dc.html','Happy Wednesday, halfway there','Wed 2 Dec · 8:30 · Halfway there'),
        ('time2.py','Times-running-out.dc.html',"Time's running out","Promo · Time's running out")]
P='/home/claude/canvas/dec/project/'
cj={"v":3,"createdOnFiles":{"v":1,"at":"2026-12-02T06:46:00Z"},"title":"DANAG STUDIO · December posts","launch":{"view":"canvas"},"pages":[],"boards":{},"order":[],"notes":{},"designSystems":[]}
for i,(s,f,t,lab) in enumerate(BOARDS):
    open(P+f,'w').write(page(t,capture(s)))
    cj['boards'][f]={"x":i*1160,"y":0,"w":1080,"h":1350,"title":lab}; cj['order'].append(f)
json.dump(cj,open(P+'canvas.json','w'),indent=1)
print('ok')
