from deco import *
GR1='#0E7A3A'; GR2='#02240F'
GB='font-family:GB;line-height:1;color:{c};-webkit-text-stroke:6px {c}'
html=f'''<div class="a" style="inset:0;background:#fff"></div>
{mark("position:absolute;left:-150px;top:640px;width:700px;height:650px",'rgba(14,122,58,.05)')}
<div class="a" style="left:590px;top:150px;width:410px;height:980px;border-radius:220px 220px 36px 36px;overflow:hidden;box-shadow:0 30px 70px rgba(2,36,15,.25)">
 <img src="{IMG}treebg.jpg" style="position:absolute;left:-380px;top:-40px;height:1100px">
 <div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,122,58,.0) 40%,rgba(2,36,15,.75) 100%)"></div>
 <div style="position:absolute;left:0;right:0;bottom:40px;text-align:center;color:#fff;font-weight:700;font-size:20px;letter-spacing:5px">CLOSE 2026 RIGHT</div>
</div>
{flake(990,110,34,GR1,.35)}{flake(470,140,26,RD1,.3)}{flake(500,1130,30,GR1,.3)}
<div class="a" style="left:80px;top:70px">{logo("white",56).replace('#022452',RD1)}</div>
<div class="a" style="left:80px;top:320px;width:520px">
 <div style="font-weight:800;font-size:38px;color:{GR1};margin-bottom:34px">Before the year ends,</div>
 <div style="{GB.format(c=RD1)};font-size:150px"><span style="display:inline-block;transform:scaleY(1.22);transform-origin:left center">FINISH</span></div>
 <div style="{GB.format(c=GR1)};font-size:150px;margin-top:44px;white-space:nowrap"><span style="display:inline-block;transform:scaleY(1.22);transform-origin:left center">STRONG{dot(36).replace(G,RD1)}</span></div>
 <div style="font-weight:500;font-size:27px;line-height:1.6;color:#3d4a42;margin-top:66px;width:440px">New Year greetings, menus, price lists and a fresh look for 2027. Book now and walk into January ready.</div>
 <div style="margin-top:44px;display:inline-flex;align-items:center;gap:12px;background:linear-gradient(135deg,{GR1},{GR2});color:#fff;font-weight:800;font-size:22px;padding:15px 26px;border-radius:16px">Book your slot <span style="font-size:26px">&rarr;</span></div>
</div>
<div class="a" style="left:50%;transform:translateX(-50%);bottom:52px;display:flex;align-items:center;gap:14px;background:linear-gradient(135deg,{RD1},{RD2});color:#fff;font-weight:900;font-size:25px;border-radius:22px;padding:14px 24px;white-space:nowrap;box-shadow:0 12px 34px rgba(90,0,15,.3);z-index:9">{ic("PH",GR1)}+233 (0)50 332 0548<span style="width:1.5px;height:32px;background:rgba(255,255,255,.3)"></span>{ic("IG","rgba(255,255,255,.15)")}{ic("TT","rgba(255,255,255,.15)")}{ic("X","rgba(255,255,255,.15)")}<span style="font-weight:700;font-size:21px">@thedanagstudio</span></div>'''
render(html,'/home/claude/posts/dec/white2')
