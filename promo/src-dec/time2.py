from deco import *
import math
GB='font-family:GB;line-height:1;color:{c};-webkit-text-stroke:6px {c}'
ticks=''.join(f'<line x1="{300+math.sin(math.radians(a))*(258 if a%30 else 236):.1f}" y1="{300-math.cos(math.radians(a))*(258 if a%30 else 236):.1f}" x2="{300+math.sin(math.radians(a))*280:.1f}" y2="{300-math.cos(math.radians(a))*280:.1f}" stroke-width="{10 if a%30==0 else 4}"/>' for a in range(0,360,6))
clock=f'''<svg class="a" style="left:430px;top:330px;width:640px;height:640px" viewBox="0 0 600 600" fill="none" stroke="{RD1}" stroke-linecap="round" aria-hidden="true"><g opacity=".16"><circle cx="300" cy="300" r="292" stroke-width="6"/>{ticks}</g><g opacity=".22"><line x1="300" y1="300" x2="300" y2="90" stroke-width="14"/><line x1="300" y1="300" x2="246" y2="122" stroke-width="18"/></g><circle cx="300" cy="300" r="16" fill="{G}" stroke="none"/></svg>'''
html=f'''<div class="a" style="inset:0;background:#fff"></div>
{pattern(RD1,.03)}
{flake(950,190,34,RD1,.25)}{flake(60,640,30,RD1,.22)}{flake(980,980,26,RD1,.2)}
{clock}
{el('baubles_0.png','right:-80px;top:170px;width:240px;filter:blur(6px)')}
<div class="a" style="left:80px;top:66px">{logo("white",56).replace('#022452',RD1)}</div>
<div class="a" style="right:80px;top:70px;background:{RD1};color:#fff;font-weight:700;font-size:20px;padding:12px 22px;border-radius:30px">Christmas countdown</div>
<div class="a" style="left:80px;top:176px">
 <div style="font-family:S;font-size:80px;line-height:.8;color:{RD1};margin-bottom:34px">Tick tock</div>
 <div style="{GB.format(c=RD1)};font-size:200px"><span style="display:inline-block;transform:scaleY(1.22);transform-origin:left center">TIME'S</span></div>
 <div style="{GB.format(c=RD1)};font-size:112px;margin-top:40px"><span style="display:inline-block;transform:scaleY(1.22);transform-origin:left center">RUNNING OUT{dot(28)}</span></div>
</div>
<img class="a" src="{IMG}man_cut.png" style="left:400px;top:350px;height:1080px;filter:drop-shadow(0 18px 36px rgba(90,0,15,.22))">
<div class="a" style="left:70px;top:676px;width:280px;border-radius:24px;overflow:hidden;background:#fff;box-shadow:0 26px 60px rgba(90,0,15,.25);text-align:center">
 <div style="background:linear-gradient(135deg,{RD1},{RD2});color:#fff;font-weight:900;font-size:22px;letter-spacing:6px;padding:16px 0">DEC 2</div>
 <div style="font-family:GB;font-size:128px;line-height:1;color:{RD1};-webkit-text-stroke:4px {RD1};padding-top:20px"><span style="display:inline-block;transform:scaleY(1.15)">23</span></div>
 <div style="font-weight:900;font-size:19px;color:{RD1};letter-spacing:1px;padding:12px 0 24px">DAYS TO CHRISTMAS</div>
</div>
{el('gifts_0.png','left:62px;bottom:120px;width:165px;filter:drop-shadow(0 16px 26px rgba(90,0,15,.3))')}{el('gifts_1.png','left:212px;bottom:120px;width:118px;filter:drop-shadow(0 14px 22px rgba(90,0,15,.3))')}{el('baubles_2.png','left:930px;top:118px;width:110px;filter:drop-shadow(0 10px 18px rgba(90,0,15,.3))')}
{footer(False)}'''
render(html,'/home/claude/posts/dec/time2')
