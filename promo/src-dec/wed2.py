from deco import *
H='font-family:GB;font-size:150px;line-height:1;color:{c};-webkit-text-stroke:5px {c};letter-spacing:2px'
days=['M','T','W','T','F','S','S']
def day(i,d):
    if i<2: return f'<div style="width:44px;height:44px;border-radius:50%;background:{RD1};display:flex;align-items:center;justify-content:center"><svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></div>'
    if i==2: return f'<div style="width:58px;height:58px;border-radius:50%;background:{G};color:{RD2};font-weight:900;font-size:28px;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 5px #fff,0 0 0 7px {G}">{d}</div>'
    return f'<div style="width:44px;height:44px;border-radius:50%;border:2.5px solid rgba(178,14,38,.25);color:rgba(178,14,38,.6);font-weight:900;font-size:17px;display:flex;align-items:center;justify-content:center;box-sizing:border-box">{d}</div>'
row=''.join(day(i,d) for i,d in enumerate(days))
html=f'''<div class="a" style="inset:0;background:#fff"></div>
{pattern(RD1,.03)}
{mark("position:absolute;right:-60px;top:120px;width:760px;height:700px","rgba(178,14,38,.05)")}
<img class="a" src="file:///home/claude/posts/dec/img/gift_cut.png" style="left:395px;top:80px;height:1300px">
<div class="a" style="left:80px;top:70px">{logo("white",56).replace('#022452',RD1)}</div>
<div class="a" style="left:80px;top:300px;width:560px">
 <div style="font-family:S;font-size:74px;line-height:1;color:{RD1};margin-bottom:34px;white-space:nowrap">Happy Wednesday</div>
 <div style="{H.format(c=RD1)}"><span style="display:inline-block;transform:scaleY(1.2);transform-origin:left center">HALFWAY</span></div>
 <div style="{H.format(c=RD1)};margin-top:44px;display:inline-block;position:relative"><span style="display:inline-block;transform:scaleY(1.2)">THERE</span><span style="position:absolute;left:100%;bottom:2px;margin-left:12px;width:34px;height:34px;border-radius:50%;background:{G}"></span></div>
 <div style="font-weight:700;font-size:17px;letter-spacing:5px;color:rgba(178,14,38,.55);margin-top:74px;margin-bottom:20px">THIS WEEK</div>
 <div style="display:flex;align-items:center;gap:9px">{row}</div>
 <div style="height:8px;width:410px;border-radius:6px;background:rgba(178,14,38,.1);margin-top:24px;overflow:hidden"><div style="width:42%;height:100%;border-radius:6px;background:linear-gradient(90deg,{RD1},{G})"></div></div>
 <div style="font-weight:500;font-size:27px;line-height:1.45;color:#7a3640;margin-top:34px;width:420px">Keep the pace. The weekend can already see you.</div>
</div>
<div class="a" style="left:50%;transform:translateX(-50%);bottom:56px;display:flex;align-items:center;gap:14px;background:linear-gradient(135deg,{RD1},{RD2});color:#fff;font-weight:900;font-size:25px;border-radius:22px;padding:14px 24px;white-space:nowrap;box-shadow:0 10px 30px rgba(90,0,15,.25)">
 {ic("PH",G,RD2)}+233 (0)50 332 0548<span style="width:1.5px;height:32px;background:rgba(255,255,255,.3)"></span>{ic("IG","rgba(255,255,255,.15)")}{ic("TT","rgba(255,255,255,.15)")}{ic("X","rgba(255,255,255,.15)")}<span style="font-weight:700;font-size:21px">@thedanagstudio</span></div>'''
render(html,'/home/claude/posts/dec/wed2')
