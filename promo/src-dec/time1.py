from common import *
H='font-family:GB;font-size:136px;line-height:1;color:{c};-webkit-text-stroke:5px {c};letter-spacing:1px'
html=f'''<div class="a" style="inset:0;background:#fff"></div>
{mark("position:absolute;right:-140px;top:430px;width:780px;height:720px","rgba(178,14,38,.05)")}
<div class="a" style="left:80px;top:70px">{logo("white",56).replace('#022452',RD1)}</div>
<div class="a" style="right:80px;top:84px;font-weight:700;font-size:19px;letter-spacing:6px;color:{RD1}">CHRISTMAS COUNTDOWN</div>
<div class="a" style="left:0;right:0;top:196px;text-align:center">
 <div style="{H.format(c=RD1)}"><span style="display:inline-block;transform:scaleY(1.2)">TIME'S RUNNING</span></div>
 <div style="{H.format(c=RD1)};margin-top:40px;display:inline-block;position:relative"><span style="display:inline-block;transform:scaleY(1.2)">OUT</span><span style="position:absolute;left:100%;bottom:0;margin-left:10px;width:32px;height:32px;border-radius:50%;background:{G}"></span></div>
</div>
<div class="a" style="left:70px;top:600px;width:390px;border-radius:28px;padding:42px 36px 42px;background:linear-gradient(150deg,{RD1},{RD2});box-shadow:0 26px 60px rgba(90,0,15,.3);color:#fff">
 <div style="display:flex;align-items:flex-end;gap:14px"><div style="font-family:GB;font-size:150px;line-height:.8;color:{G};-webkit-text-stroke:4px {G}">23</div><div style="font-weight:900;font-size:24px;line-height:1.15;padding-bottom:4px">DAYS TO<br>CHRISTMAS</div></div>
 <div style="height:1.5px;background:rgba(255,255,255,.2);margin:32px 0 26px"></div>
 <div style="font-weight:500;font-size:23px;line-height:1.55;color:rgba(255,255,255,.9)">Festive flyers, sale posts and New Year greetings. Book yours before the queue fills up.</div>
 <div style="margin-top:32px;display:inline-block;background:{G};color:{RD2};font-weight:900;font-size:22px;padding:13px 22px;border-radius:14px">Book your slot</div>
</div>
<img class="a" src="file:///home/claude/posts/dec/img/man_cut.png" style="left:372px;top:340px;height:1090px;filter:drop-shadow(0 16px 34px rgba(90,0,15,.2))">
<div class="a" style="left:50%;transform:translateX(-50%);bottom:56px;display:flex;align-items:center;gap:14px;background:linear-gradient(135deg,{RD1},{RD2});color:#fff;font-weight:900;font-size:25px;border-radius:22px;padding:14px 24px;white-space:nowrap;box-shadow:0 10px 30px rgba(90,0,15,.25)">
 {ic("PH",G,RD2)}+233 (0)50 332 0548<span style="width:1.5px;height:32px;background:rgba(255,255,255,.3)"></span>{ic("IG","rgba(255,255,255,.15)")}{ic("TT","rgba(255,255,255,.15)")}{ic("X","rgba(255,255,255,.15)")}<span style="font-weight:700;font-size:21px">@thedanagstudio</span></div>'''
render(html,'/home/claude/posts/dec/time1')
