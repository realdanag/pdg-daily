from common import *
N=RD1
T='file:///home/claude/posts/dec/tiles/'
tiles=''.join(f'<div style="background:url({T}{n}.jpg) center/cover;border-radius:10px"></div>' for n in ['december','month-end','bold-brands','look-sharp','menu','slider-jollof'])
dot=lambda s,c=G,ml=6:f'<span style="display:inline-block;width:{s}px;height:{s}px;border-radius:50%;background:{c};margin-left:{ml}px"></span>'
html=f'''<div class="a" style="inset:0;background:#fff"></div>
{mark("position:absolute;right:-120px;top:520px;width:640px;height:600px","rgba(178,14,38,.045)")}
<div class="a" style="left:80px;top:100px">
 <div style="font-weight:700;font-size:20px;letter-spacing:7px;color:{G};margin-bottom:34px">FEED CHECK</div>
 <div style="font-weight:900;font-size:88px;line-height:1;letter-spacing:-3px;color:rgba(178,14,38,.45);position:relative;display:inline-block">Stop posting<span style="position:absolute;left:-6px;right:-6px;top:50%;height:10px;margin-top:-2px;background:{G};border-radius:6px"></span></div>
 <div style="font-weight:900;font-size:88px;line-height:1.05;letter-spacing:-3px;color:{N};margin-top:6px">Start designing{dot(21)}</div>
 <div style="font-weight:500;font-size:27px;line-height:1.45;color:#7a3640;margin-top:26px;width:860px">Random posts get scrolled past. A feed that looks like one brand gets followed.</div>
</div>
<div class="a" style="left:80px;right:80px;top:500px;height:680px;background:#fff;border-radius:30px;box-shadow:0 24px 60px rgba(90,0,15,.14);padding:26px 26px 26px">
 <div style="display:flex;align-items:center;gap:18px;margin-bottom:22px">
  <img src="file:///home/claude/pdg-daily/refs/dec/profile-red.png" style="width:76px;height:76px;border-radius:50%;box-shadow:0 0 0 3px #fff,0 0 0 6px {G}">
  <div style="flex:1"><div style="font-weight:900;font-size:27px;color:{N}">thedanagstudio</div><div style="font-weight:500;font-size:20px;color:rgba(178,14,38,.45);margin-top:4px">Graphic designer · Accra</div></div>
  <div style="background:{N};color:#fff;font-weight:700;font-size:20px;padding:13px 26px;border-radius:14px">Follow</div>
 </div>
 <div style="display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:repeat(2,1fr);gap:8px;height:530px">{tiles}</div>
</div>
<div class="a" style="left:50%;transform:translateX(-50%);bottom:56px;display:flex;align-items:center;gap:14px;background:linear-gradient(135deg,{RD1},{RD2});color:#fff;font-weight:900;font-size:25px;border-radius:22px;padding:14px 24px;white-space:nowrap;box-shadow:0 10px 30px rgba(90,0,15,.25)">
 {ic("PH",G,RD2)}+233 (0)50 332 0548<span style="width:1.5px;height:32px;background:rgba(255,255,255,.3)"></span>{ic("IG","rgba(255,255,255,.15)")}{ic("TT","rgba(255,255,255,.15)")}{ic("X","rgba(255,255,255,.15)")}<span style="font-weight:700;font-size:21px">@thedanagstudio</span></div>'''
render(html,'/home/claude/posts/dec/white1')
