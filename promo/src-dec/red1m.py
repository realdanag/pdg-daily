from common import *
chk=f'<span style="width:44px;height:44px;border-radius:50%;background:{G};display:inline-flex;align-items:center;justify-content:center;flex:none"><svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="{RD2}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></span>'
rows=[('Christmas sale flyer','Prices, dates and a reason to buy now'),('Holiday hours post','Tell customers when you open and close'),('New Year greeting','Close the year looking polished'),('Gift voucher design','Turn December gifts into sales')]
rh=''.join(f'<div style="display:flex;align-items:center;gap:22px;padding:20px 0;{"border-top:1.5px solid #f0e3e5;" if i else ""}">{chk}<div><div style="font-weight:900;font-size:30px;color:{RD1}">{a}</div><div style="font-weight:500;font-size:21px;color:#8a5a62;margin-top:5px">{b}</div></div></div>' for i,(a,b) in enumerate(rows))
H='font-family:GB;font-size:138px;line-height:1;color:#fff;-webkit-text-stroke:5px #fff;letter-spacing:1px'
html=f'''<div class="a" style="inset:0;background:linear-gradient(135deg,{RD1} 0%,#7a0617 55%,{RD2} 100%)"></div>
{GRAIN}
{mark("position:absolute;right:-150px;top:150px;width:700px;height:650px;opacity:.07","#fff")}
<div class="a" style="left:80px;top:70px">{logo("navy")}</div>
<div class="a" style="right:80px;top:84px;font-weight:700;font-size:19px;letter-spacing:6px;color:{G}">DECEMBER RUSH</div>
<div class="a" style="left:0;right:0;top:178px;text-align:center">
 <div style="font-weight:700;font-size:30px;letter-spacing:9px;color:{G};margin-bottom:34px">IS YOUR</div>
 <div style="{H}"><span style="display:inline-block;transform:scaleY(1.22)">CHRISTMAS</span></div>
 <div style="{H};margin-top:42px;position:relative;display:inline-block"><span style="display:inline-block;transform:scaleY(1.22)">FLYER READY</span><span style="position:absolute;left:100%;top:0;margin-left:14px;display:inline-block;transform:scaleY(1.22);transform-origin:50% 50%"><span style="color:#fff;display:inline-block;clip-path:inset(-10% -10% 25% -10%)">?</span><span style="position:absolute;left:50%;bottom:2px;width:42px;height:34px;margin-left:-23px;border-radius:50%;background:{G}"></span></span></div>
</div>
<div class="a" style="left:110px;right:110px;top:630px;background:#fff;border-radius:30px;padding:30px 46px 18px;box-shadow:0 30px 70px rgba(30,0,6,.45)">
 <div style="font-weight:700;font-size:19px;letter-spacing:6px;color:#b07a82;margin-bottom:6px">YOUR DECEMBER CHECKLIST</div>
 {rh}
</div>
<div class="a" style="left:110px;top:1118px;background:{G};color:{RD2};font-weight:900;font-size:24px;padding:13px 22px;border-radius:16px;box-shadow:0 12px 26px rgba(30,0,6,.35)">Book before the rush</div>
<img class="a" src="file:///home/claude/posts/dec/img/santa_cut.png" style="left:560px;top:600px;height:820px;filter:drop-shadow(0 18px 36px rgba(30,0,6,.45))">
<div class="a" style="left:50%;transform:translateX(-50%);bottom:56px;display:flex;align-items:center;gap:14px;background:#fff;color:{RD1};font-weight:900;font-size:25px;border-radius:22px;padding:14px 24px;white-space:nowrap;box-shadow:0 10px 30px rgba(30,0,6,.35)">
 {ic("PH",G,RD2)}+233 (0)50 332 0548<span style="width:1.5px;height:32px;background:rgba(178,14,38,.25)"></span>{ic("IG",RD1)}{ic("TT",RD1)}{ic("X",RD1)}<span style="font-weight:700;font-size:21px">@thedanagstudio</span></div>'''
render(html.replace('bottom:56px;display:flex','bottom:56px;z-index:5;display:flex'),'/home/claude/posts/dec/red1m')
