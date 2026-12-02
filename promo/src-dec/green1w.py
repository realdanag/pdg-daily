from deco import *
G='#FFFFFF'
GR1='#0E7A3A'; GR2='#02240F'
gl=logo("navy",56).replace('#FFC107','#FFFFFF')
GB='font-family:GB;line-height:1;color:{c};-webkit-text-stroke:6px {c}'
html=f'''<div class="a" style="inset:0;background:{GR2}"></div>
<img class="a" src="{IMG}treebg.jpg" style="left:0;top:0;width:1080px;height:1350px;object-fit:cover;opacity:.55">
<div class="a" style="inset:0;background:linear-gradient(160deg,rgba(14,122,58,.88) 0%,rgba(6,70,32,.80) 45%,rgba(2,36,15,.95) 100%)"></div>
{GRAIN}
{mark("position:absolute;left:-160px;top:430px;width:760px;height:700px;opacity:.06",G)}
{flake(930,240,40,G,.35)}{flake(80,600,30,G,.28)}{flake(980,760,26,G,.25)}
{el('baubles_0.png','right:-90px;top:120px;width:300px;filter:blur(6px);opacity:.9')}
<div class="a" style="left:80px;top:66px">{gl}</div>
<div class="a" style="right:80px;top:70px;border:2px solid {G};color:{G};font-weight:700;font-size:19px;padding:11px 22px;border-radius:30px">Christmas edition</div>
<div class="a" style="left:80px;top:178px">
 <div style="font-weight:800;font-size:40px;color:{G};margin-bottom:34px">This Christmas,</div>
 <div style="{GB.format(c=G)};font-size:140px"><span style="display:inline-block;transform:scaleY(1.22);transform-origin:left center">GIFT YOUR</span></div>
 <div style="{GB.format(c=G)};font-size:140px;margin-top:40px"><span style="display:inline-block;transform:scaleY(1.22);transform-origin:left center">BRAND A</span></div>
 <div style="{GB.format(c=RD1)};font-size:140px;margin-top:40px;-webkit-text-stroke:6px {RD1};text-shadow:0 0 0 {RD1}"><span style="display:inline-block;transform:scaleY(1.22);transform-origin:left center;background:#FFC107;padding:16px 18px;border-radius:10px">GLOW-UP<span style="display:inline-block;transform:scaleY(.8197);transform-origin:center bottom">{dot(34).replace('#FFC107',GR2)}</span></span></div>
</div>
<div class="a" style="left:80px;top:868px;width:520px;font-weight:600;font-size:26px;line-height:1.5;color:{G}">Fresh flyers, festive product visuals and social posts that make customers stop, look and buy.</div>
<div class="a" style="left:80px;top:1036px;display:flex;gap:12px">
 <span style="border:2px solid {G};color:{G};font-weight:700;font-size:19px;padding:10px 18px;border-radius:30px">Flyers</span>
 <span style="border:2px solid {G};color:{G};font-weight:700;font-size:19px;padding:10px 18px;border-radius:30px">Product visuals</span>
 <span style="border:2px solid {G};color:{G};font-weight:700;font-size:19px;padding:10px 18px;border-radius:30px">Websites</span></div>
{el('gifts_0.png','left:640px;top:600px;width:420px;filter:drop-shadow(0 30px 50px rgba(0,20,8,.7))')}
{el('baubles_2.png','left:455px;top:120px;width:110px;filter:blur(5px)')}
<div class="a" style="left:50%;transform:translateX(-50%);bottom:52px;display:flex;align-items:center;gap:14px;background:{G};color:{GR2};font-weight:900;font-size:25px;border-radius:22px;padding:14px 24px;white-space:nowrap;box-shadow:0 12px 34px rgba(0,20,8,.45);z-index:9">{ic("PH",RD1,G)}+233 (0)50 332 0548<span style="width:1.5px;height:32px;background:rgba(2,36,15,.3)"></span>{ic("IG",GR2,G)}{ic("TT",GR2,G)}{ic("X",GR2,G)}<span style="font-weight:700;font-size:21px">@thedanagstudio</span></div>'''
render(html,'/home/claude/posts/dec/green1w')
