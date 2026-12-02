from deco import *
GB='font-family:GB;line-height:1;color:#fff;-webkit-text-stroke:6px #fff'
chk=f'<span style="width:30px;height:30px;border-radius:50%;background:{G};display:inline-flex;align-items:center;justify-content:center;flex:none"><svg viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="{RD2}" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></span>'
items=['Christmas sale flyer','Holiday hours post','New Year greeting','Gift voucher design']
lst=''.join(f'<div style="display:flex;align-items:center;gap:12px;padding:11px 0;{"border-top:1.5px dashed #ecd6d9;" if i else ""}">{chk}<span style="font-weight:800;font-size:21px;color:{RD1}">{t}</span></div>' for i,t in enumerate(items))
html=f'''<div class="a" style="inset:0;background:radial-gradient(120% 90% at 30% 20%,#c8142e 0%,{RD1} 35%,#6e0515 75%,{RD2} 100%)"></div>
<img class="a" src="{IMG}treebg.jpg" style="left:0;top:0;width:1080px;height:1350px;object-fit:cover;mix-blend-mode:screen;opacity:.85">
<div class="a" style="inset:0;background:linear-gradient(180deg,rgba(150,10,30,.55) 0%,rgba(150,10,30,.25) 45%,rgba(58,0,10,.35) 100%)"></div>
{pattern('#fff',.05)}{GRAIN}
{flake(120,560,40,'#fff',.35)}{flake(960,520,34,'#fff',.3)}{flake(70,1020,28,'#fff',.25)}{flake(560,150,26,'#fff',.25)}
<div class="a" style="left:0;right:0;top:640px;text-align:center;font-family:GB;font-size:250px;line-height:.9;color:transparent;-webkit-text-stroke:2px rgba(255,255,255,.16);transform:scaleY(1.2)">CHRISTMAS</div>
<div class="a" style="left:0;right:0;top:900px;text-align:center;font-family:GB;font-size:250px;line-height:.9;color:transparent;-webkit-text-stroke:2px rgba(255,255,255,.10);transform:scaleY(1.2)">CHRISTMAS</div>
{el('baubles_0.png','left:-90px;top:500px;width:240px;filter:blur(6px)')}
<div class="a" style="left:80px;top:66px">{logo("navy")}</div>
<div class="a" style="right:80px;top:70px;border:2px solid rgba(255,255,255,.7);color:#fff;font-weight:700;font-size:20px;padding:12px 22px;border-radius:30px">December 2026</div>
<div class="a" style="left:0;right:0;top:170px;text-align:center">
 <div style="font-weight:900;font-size:46px;letter-spacing:2px;color:{G};margin-bottom:46px">Is your</div>
 <div style="{GB};font-size:206px"><span style="display:inline-block;transform:scaleY(1.22)">CHRISTMAS</span></div>
 <div style="{GB};font-size:136px;margin-top:50px"><span style="display:inline-block;transform:scaleY(1.22)">FLYER READY{qmark(30,25)}</span></div>
</div>
<img class="a" src="{IMG}santa_cut.png" style="left:180px;top:615px;height:1070px;filter:drop-shadow(0 22px 44px rgba(30,0,6,.6))">
{el('baubles_2.png','right:50px;top:975px;width:160px;filter:blur(5px)')}
<div class="a" style="left:52px;top:820px;width:330px;background:#fff;border-radius:22px;padding:22px 24px 12px;box-shadow:0 26px 60px rgba(30,0,6,.5);transform:rotate(-3deg)">
 <div style="font-weight:800;font-size:15px;letter-spacing:4px;color:#b07a82;margin-bottom:4px">YOUR DECEMBER LIST</div>{lst}
</div>
<div class="a" style="right:62px;top:790px;width:150px;height:150px;border-radius:50%;background:{G};display:flex;flex-direction:column;align-items:center;justify-content:center;box-shadow:0 0 0 7px rgba(255,193,7,.35),0 18px 34px rgba(30,0,6,.45);color:{RD2};text-align:center">
 <div style="font-weight:900;font-size:22px;line-height:1.05">BOOK<br>BEFORE<br>THE RUSH</div></div>
{footer(True)}'''
render(html,'/home/claude/posts/dec/red3')
