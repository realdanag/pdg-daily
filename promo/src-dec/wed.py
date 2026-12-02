from common import *
H='font-family:GB;font-size:206px;line-height:1;color:{c};-webkit-text-stroke:6px {c};letter-spacing:2px'
days=['M','T','W','T','F','S','S']
def day(i,d):
    if i<2: return f'<div style="width:86px;height:86px;border-radius:50%;background:{RD1};color:#fff;font-weight:900;font-size:30px;display:flex;align-items:center;justify-content:center"><svg viewBox="0 0 24 24" width="34" height="34" fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></div>'
    if i==2: return f'<div style="width:112px;height:112px;border-radius:50%;background:{G};color:{RD2};font-weight:900;font-size:44px;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 8px #fff,0 0 0 11px {G}">{d}</div>'
    return f'<div style="width:86px;height:86px;border-radius:50%;border:3px solid rgba(178,14,38,.25);color:rgba(178,14,38,.6);font-weight:900;font-size:30px;display:flex;align-items:center;justify-content:center;box-sizing:border-box">{d}</div>'
row=''.join(f'<div style="display:flex;justify-content:center;width:112px">{day(i,d)}</div>' for i,d in enumerate(days))
html=f'''<div class="a" style="inset:0;background:#fff"></div>
{mark("position:absolute;left:-170px;top:690px;width:640px;height:600px","rgba(178,14,38,.045)")}
<div class="a" style="left:0;right:0;top:66px;display:flex;justify-content:center">{logo("white",58).replace('#022452',RD1).replace('#022452'.lower(),RD1)}</div>
<div class="a" style="left:0;right:0;top:160px;text-align:center">
 <div style="font-family:S;font-size:96px;line-height:1;color:{RD1};position:relative;z-index:2;margin-bottom:34px">Happy Wednesday</div>
 <div style="{H.format(c=RD1)}"><span style="display:inline-block;transform:scaleY(1.2)">HALFWAY</span></div>
 <div style="{H.format(c=RD1)};margin-top:64px;display:inline-block;position:relative"><span style="display:inline-block;transform:scaleY(1.2)">THERE</span><span style="position:absolute;left:100%;bottom:10px;margin-left:14px;width:50px;height:50px;border-radius:50%;background:{G}"></span></div>
</div>
<div class="a" style="left:80px;right:80px;top:850px;background:#fff;border-radius:30px;padding:36px 40px 34px;box-shadow:0 24px 60px rgba(90,0,15,.13)">
 <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:26px"><div style="font-weight:700;font-size:19px;letter-spacing:6px;color:rgba(178,14,38,.55)">THIS WEEK</div><div style="background:{RD1};color:#fff;font-weight:800;font-size:19px;padding:9px 16px;border-radius:12px">You are here</div></div>
 <div style="display:flex;justify-content:space-between;align-items:center">{row}</div>
 <div style="height:12px;border-radius:8px;background:rgba(178,14,38,.1);margin-top:30px;overflow:hidden"><div style="width:43%;height:100%;border-radius:8px;background:linear-gradient(90deg,{RD1},{G})"></div></div>
 <div style="font-weight:500;font-size:24px;color:#7a3640;margin-top:22px;text-align:center">Keep the pace. The weekend can already see you.</div>
</div>
<div class="a" style="left:50%;transform:translateX(-50%);bottom:56px;display:flex;align-items:center;gap:14px;background:linear-gradient(135deg,{RD1},{RD2});color:#fff;font-weight:900;font-size:25px;border-radius:22px;padding:14px 24px;white-space:nowrap;box-shadow:0 10px 30px rgba(90,0,15,.25)">
 {ic("PH",G,RD2)}+233 (0)50 332 0548<span style="width:1.5px;height:32px;background:rgba(255,255,255,.3)"></span>{ic("IG","rgba(255,255,255,.15)")}{ic("TT","rgba(255,255,255,.15)")}{ic("X","rgba(255,255,255,.15)")}<span style="font-weight:700;font-size:21px">@thedanagstudio</span></div>'''
render(html,'/home/claude/posts/dec/wed')
