import json, pathlib
FN='file:///home/claude/pdg-daily/fonts/'
FF=f'<style>@font-face{{font-family:AN;src:url({FN}anton-latin-400-normal.woff2)}}</style>'
W='width:400px;height:500px;position:relative;overflow:hidden;font-family:M'
RED='#c8102e'; GRN='#0b6b3a'; CR='#fff6ea'; GD='#f3c969'; DR='#4d0410'; DG='#03311a'
redbg='linear-gradient(160deg,#d3122f 0%,#9e0a20 55%,#4d0410 100%)'; grnbg='linear-gradient(160deg,#0f8a47 0%,#0b6b3a 50%,#03311a 100%)'
def box(bg,inner): return f'<div style="{W};background:{bg}">{FF}{inner}</div>'
def an(x,y,txt,sz,col,extra=''): return f'<div style="position:absolute;left:{x}px;top:{y}px;font-family:AN;font-size:{sz}px;line-height:.9;color:{col};{extra}">{txt}</div>'
def m(x,y,txt,sz,col,w=700,extra=''): return f'<div style="position:absolute;left:{x}px;top:{y}px;font-weight:{w};font-size:{sz}px;line-height:1.2;color:{col};{extra}">{txt}</div>'
def bokeh(seed, col='255,214,120'):
    import random; r=random.Random(seed); s=''
    for _ in range(16):
        d=r.randint(18,70); x=r.randint(-20,400); y=r.randint(-20,500); o=r.uniform(.10,.32)
        s+=f'<div style="position:absolute;left:{x}px;top:{y}px;width:{d}px;height:{d}px;border-radius:50%;background:radial-gradient(circle,rgba({col},{o:.2f}) 0%,rgba({col},{o*.5:.2f}) 55%,transparent 72%);filter:blur({r.uniform(1,3):.1f}px)"></div>'
    return s
def baub(x,y,w,kind='red',b=3,z=''):
    base={'red':('#ff5a6e','#c8102e','#4d0410'),'green':('#4fd18b','#0b6b3a','#02240f'),'gold':('#fff1c2','#e0b347','#6b4a0c')}[kind]
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{w*1.08:.0f}px;filter:blur({b}px);{z}">'
            f'<div style="position:absolute;left:{w*.4:.0f}px;top:0;width:{w*.2:.0f}px;height:{w*.14:.0f}px;border-radius:3px;background:linear-gradient(90deg,#8a6a1f,#f3d27a,#8a6a1f)"></div>'
            f'<div style="position:absolute;left:0;top:{w*.08:.0f}px;width:{w}px;height:{w}px;border-radius:50%;background:radial-gradient(circle at 34% 30%,rgba(255,255,255,.9) 0%,{base[0]} 10%,{base[1]} 45%,{base[2]} 100%);box-shadow:0 {w*.12:.0f}px {w*.2:.0f}px rgba(0,0,0,.35)"></div></div>')
def _old(col): return f'<div style="position:absolute;left:24px;top:22px;display:flex;align-items:center;gap:7px"><div style="width:22px;height:22px;border-radius:50%;border:2px solid {col};display:flex;align-items:center;justify-content:center;font-family:AN;font-size:11px;color:{col}">A</div><div style="font-family:AN;font-size:15px;letter-spacing:1px;color:{col}">AKOSUA\'S SPA</div></div>'
WA='<span style="width:18px;height:18px;border-radius:50%;background:#25D366;display:inline-block"></span>'
WA='<span style="width:18px;height:18px;border-radius:50%;background:#25D366;display:inline-block"></span>'
def bar(bg,fg,txt): return f'<div style="position:absolute;left:0;right:0;bottom:0;height:44px;background:{bg};display:flex;align-items:center;justify-content:center;gap:8px;color:{fg};font-weight:800;font-size:13px">{txt}</div>'
pill=f'background:{GD};color:{DR};font-weight:900;font-size:11px;letter-spacing:2px;padding:5px 12px;border-radius:20px'
glass='background:linear-gradient(160deg,rgba(255,255,255,.18),rgba(255,255,255,.06));border:1px solid rgba(255,255,255,.28);border-radius:14px;backdrop-filter:blur(8px);box-shadow:0 12px 26px rgba(0,0,0,.25)'
DS="font-family:'DejaVu Sans'"
H=lambda x,y,c=CR,b=GD: f'<span style="position:absolute;{x};{y};width:10px;height:10px;background:{c};border:2px solid {b}"></span>'
def sel(x,y,word,sz,col=CR,b=GD,pad='6px 12px 0'):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;display:inline-block;border:2px solid {b};padding:{pad}">'
            f'<span style="display:inline-block;font-family:AN;font-size:{sz}px;line-height:1;color:{col}">{word}</span>'
            +H('left:-7px','top:-7px')+H('right:-7px','top:-7px')+H('left:-7px','bottom:-7px')+H('right:-7px','bottom:-7px')+'</div>')
def ribbon(x):
    return (f'<div style="position:absolute;left:{x}px;top:0;bottom:44px;width:26px;background:linear-gradient(90deg,#8a6a1f,#f3d27a 45%,#e0b347 60%,#8a6a1f)"></div>'
            f'<div style="position:absolute;left:{x-44}px;top:58px;width:56px;height:34px;border-radius:50% 10% 10% 50%;background:radial-gradient(circle at 70% 50%,#f3d27a,#b8862a 70%,#6b4a0c);transform:rotate(-18deg)"></div>'
            f'<div style="position:absolute;left:{x+14}px;top:58px;width:56px;height:34px;border-radius:10% 50% 50% 10%;background:radial-gradient(circle at 30% 50%,#f3d27a,#b8862a 70%,#6b4a0c);transform:rotate(18deg)"></div>'
            f'<div style="position:absolute;left:{x-2}px;top:62px;width:30px;height:30px;border-radius:50%;background:radial-gradient(circle at 40% 35%,#fff1c2,#e0b347 50%,#8a6a1f)"></div>')

import math, random
def org(name,col=CR): return f'<div style="position:absolute;left:24px;top:24px;display:flex;align-items:center;gap:7px"><div style="width:22px;height:22px;border-radius:50%;border:2px solid {col};display:flex;align-items:center;justify-content:center;font-family:AN;font-size:11px;color:{col}">{name[0]}</div><div style="font-family:AN;font-size:15px;letter-spacing:1px;color:{col}">{name}</div></div>'
def svg(inner,extra=''): return f'<svg viewBox="0 0 400 500" width="400" height="500" style="position:absolute;left:0;top:0;{extra}">{inner}</svg>'
def lights(y0,sag,n=9,cols=('#ffe29a','#ff6b7d','#ffe29a','#7be0a3')):
    """festive string lights on a curved wire"""
    f=lambda x: y0+sag*(1-((x-200)/200)**2)
    s=f'<path d="M-5 {f(-5):.0f} Q200 {y0+2*sag:.0f} 405 {f(405):.0f}" fill="none" stroke="rgba(0,0,0,.45)" stroke-width="2"/>'
    for k in range(n):
        x=22+k*(356/(n-1)); y=f(x); c=cols[k%len(cols)]
        s+=f'<circle cx="{x:.0f}" cy="{y+13:.0f}" r="17" fill="{c}" opacity=".22"/><rect x="{x-3:.0f}" y="{y:.0f}" width="6" height="6" rx="1.5" fill="#3b2a10"/><ellipse cx="{x:.0f}" cy="{y+13:.0f}" rx="5.5" ry="8" fill="{c}"/><ellipse cx="{x-1.5:.0f}" cy="{y+10:.0f}" rx="1.6" ry="3" fill="#fff" opacity=".8"/>'
    return svg(s)
def candle(x,top,w,bot=456):
    g=f'c{x}'
    return (f'<defs><linearGradient id="{g}" x1="0" x2="1"><stop offset="0" stop-color="#d9c39a"/><stop offset=".35" stop-color="#fff6e2"/><stop offset="1" stop-color="#b8965c"/></linearGradient><radialGradient id="{g}h"><stop offset="0" stop-color="#ffd978" stop-opacity=".75"/><stop offset="1" stop-color="#ffd978" stop-opacity="0"/></radialGradient></defs>'
     f'<circle cx="{x+w/2}" cy="{top-20}" r="62" fill="url(#{g}h)"/><rect x="{x}" y="{top}" width="{w}" height="{bot-top}" rx="3" fill="url(#{g})"/><ellipse cx="{x+w/2}" cy="{top}" rx="{w/2}" ry="5" fill="#fff3d2"/>'
     f'<path d="M{x+w/2} {top} v-9" stroke="#3a2608" stroke-width="2"/><path d="M{x+w/2} {top-38} c11 15 10 31 0 31 c-10 0 -11 -16 0 -31z" fill="#ffb52e"/><path d="M{x+w/2} {top-25} c5 8 5 17 0 17 c-5 0 -5 -9 0 -17z" fill="#fff4c9"/>')
def disco(cx,cy,R):
    r=random.Random(5); s=f'<defs><radialGradient id="dg"><stop offset="0" stop-color="#ffd36b" stop-opacity=".55"/><stop offset="1" stop-color="#ffd36b" stop-opacity="0"/></radialGradient><radialGradient id="ds" cx=".35" cy=".3"><stop offset="0" stop-color="#fff" stop-opacity=".35"/><stop offset=".5" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#1a0004" stop-opacity=".75"/></radialGradient></defs>'
    for a in (100,125,150,172,196,220): 
        p=lambda t:(cx+520*math.cos(math.radians(t)),cy+520*math.sin(math.radians(t)))
        x1,y1=p(a-4);x2,y2=p(a+4); s+=f'<path d="M{cx} {cy} L{x1:.0f} {y1:.0f} L{x2:.0f} {y2:.0f}z" fill="#ffd98a" opacity=".07"/>'
    s+=f'<circle cx="{cx}" cy="{cy}" r="{R*1.9}" fill="url(#dg)"/><path d="M{cx} -5V{cy-R}" stroke="#e0b347" stroke-width="2"/><circle cx="{cx}" cy="{cy}" r="{R}" fill="#4a2c06"/>'
    P=lambda la,lo:(cx+R*math.cos(la)*math.sin(lo),cy+R*math.sin(la))
    cols=['#fff3c4','#f3c969','#e0b347','#b8862a','#8a6a1f','#f7dc8f']
    for i in range(-6,6):
        a0,a1=[math.radians(v) for v in (i*15+1.2,(i+1)*15-1.2)]
        n=12
        for j in range(n):
            b0,b1=[math.radians(-90+v) for v in (j*15+1.2,(j+1)*15-1.2)]
            pts=' '.join(f'{x:.1f},{y:.1f}' for x,y in (P(a0,b0),P(a0,b1),P(a1,b1),P(a1,b0)))
            s+=f'<polygon points="{pts}" fill="{r.choice(cols)}"/>'
    s+=f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="url(#ds)"/>'
    for dx,dy,z in ((-.45,-.5,15),(.3,-.1,9)):
        x,y=cx+dx*R,cy+dy*R; s+=f'<path d="M{x} {y-z} L{x+2} {y-2} L{x+z} {y} L{x+2} {y+2} L{x} {y+z} L{x-2} {y+2} L{x-z} {y} L{x-2} {y-2}z" fill="#fff"/>'
    return svg(s)
def confetti(seed,n=34,ymax=440,avoid=()):
    r=random.Random(seed); s=''
    for _ in range(n):
        x,y=r.randint(0,400),r.randint(0,ymax)
        if any(a-10<x<c+4 and b-10<y<d+6 for a,b,c,d in avoid): continue
        s+=f'<rect x="{x}" y="{y}" width="{r.randint(4,8)}" height="3" rx="1" fill="{r.choice([GD,CR,"#4fd18b","#ff8a98"])}" opacity="{r.uniform(.25,.7):.2f}" transform="rotate({r.randint(0,180)} {x} {y})"/>'
    return svg(s)
C=f"width:360px;text-align:center;{DS}"
def hang(x,len_,w,kind):
    return (f'<div style="position:absolute;left:{x+w/2-1:.0f}px;top:0;width:2px;height:{len_}px;background:linear-gradient(#8a6a1f,#e0b347)"></div>'
            +baub(x,len_-2,w,kind,0))
def glow(x,y,d,col='255,214,120',o=.35): return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{d}px;height:{d}px;border-radius:50%;background:radial-gradient(circle,rgba({col},{o}) 0%,transparent 68%)"></div>'
# ---- Design tip 19: New Year price notices ----
pl=lambda t,b=GD,c=CR: f'<span style="display:inline-block;padding:6px 12px;border:1.5px solid {b};border-radius:20px;color:{c};font-size:12px;font-weight:800;white-space:nowrap">{t}</span>'
# 1 good news first
b1=box('#ffffff', f'<div style="position:absolute;left:0;right:0;top:0;height:54px;background:#d50000;{DS};color:#fff;font-weight:700;font-size:20px;display:flex;align-items:center;justify-content:center">IMPORTANT NOTICE</div>'
   +m(16,96,'PRICE<br>INCREASE!!!',48,'#d50000',900,f'width:368px;text-align:center;{DS};line-height:1.1')
   +m(36,236,'Dear valued customers, due to the rising cost of everything, all our prices will go up in the new year. We are sorry for any inconvenience.',15,'#333',400,f'width:328px;text-align:center;{DS};line-height:1.6')
   +m(16,388,'Management',15,'#333',700,f'width:368px;text-align:center;{DS}')
   +m(16,440,"Kwaku's Cuts · 000 000 0000",12,'#777',400,f'width:368px;text-align:center;{DS}'))
a1=box(GD, f'<div style="position:absolute;left:0;right:0;top:0;bottom:44px;background:{grnbg}"></div>'+bokeh(19)
   +an(-10,250,'2027',236,'rgba(255,246,234,.08)','letter-spacing:-4px')
   +org("KWAKU'S CUTS")
   +m(24,96,'NEW YEAR, FRESH LOOK',11.5,GD,800,'letter-spacing:2.5px')
   +an(20,120,'BETTER',104,CR)+an(22,214,'IN 2027',70,GD)
   +f'<div style="position:absolute;left:24px;right:24px;top:296px;padding:14px 18px;{glass}">'
   +f'<div style="font-size:13.5px;font-weight:700;color:{CR};line-height:1.5">Online booking, longer sessions and a<br>hot towel finish on every cut.</div>'
   +f'<div style="margin-top:10px;display:inline-block;{pill}">NEW PRICES FROM 4 JANUARY</div></div>'
   +bar(GD,DG,"Kwaku's Cuts · East Legon · 000 000 0000"))
# 2 prices easy to read
b2=box('#f4f1ea', m(20,40,'Price Update',30,'#1a237e',700,f"width:360px;text-align:center;font-family:'DejaVu Serif'")
   +m(30,110,'Please note that from January our gel manicure will be GHS 120 instead of GHS 100, pedicure is now GHS 150 (was 120), acrylic full set GHS 220 instead of 180 and nail art will be GHS 10 per nail. Gel removal stays the same unless done with a new set, then it is free.',14,'#333',400,f"width:340px;text-align:justify;font-family:'DejaVu Serif';line-height:1.7")
   +m(20,420,'Serwaa Nail Bar, Adenta',13,'#555',400,f"width:360px;text-align:center;font-family:'DejaVu Serif'"))
row=lambda s,p: (f'<div style="display:flex;align-items:baseline;gap:8px;padding:9px 0;border-bottom:1px solid rgba(255,246,234,.18)">'
                 f'<span style="font-size:15px;font-weight:700;color:{CR};white-space:nowrap">{s}</span><span style="flex:1;border-bottom:2px dotted rgba(243,201,105,.55);transform:translateY(-4px)"></span>'
                 f'<span style="font-size:17px;font-weight:900;color:{GD};white-space:nowrap">{p}</span></div>')
a2=box(GD, f'<div style="position:absolute;left:0;right:0;top:0;bottom:44px;background:{redbg}"></div>'+bokeh(29)+glow(240,-60,240)
   +org('SERWAA NAIL BAR')
   +m(24,80,'FROM 4 JANUARY 2027',11.5,GD,800,'letter-spacing:2.5px')
   +an(22,102,'OUR PRICES',72,CR)
   +f'<div style="position:absolute;left:24px;right:24px;top:186px;padding:8px 20px 10px;{glass}">'
   +row('Gel manicure','GHS 120')+row('Pedicure','GHS 150')+row('Acrylic full set','GHS 220')+row('Nail art, per nail','GHS 10')
   +f'<div style="font-size:12px;font-weight:700;color:{CR};opacity:.85;padding-top:9px">Free gel removal with every new set.</div></div>'
   +bar(GD,DR,WA+'Book on WhatsApp · 000 000 0000'))
# 3 clear start date
b3=box('#fff59d', m(20,150,'NOTICE',34,'#000',700,f'width:360px;text-align:center;{DS}')
   +m(40,214,'Our prices will change soon.<br>Watch this space.<br>Thank you.',17,'#000',400,f'width:320px;text-align:center;{DS};line-height:1.6')
   +m(20,440,"Mama Esi's Kitchen",12,'#444',400,f'width:360px;text-align:center;{DS}'))
RD='#b20e26'
a3=box(CR, glow(-80,-80,320,'200,16,46',.12)+glow(200,300,320,'243,201,105',.35)
   +org("MAMA ESI'S KITCHEN",RD)
   +m(24,96,'NEW MENU PRICES START',12,'#0b6b3a',800,'letter-spacing:2.5px')
   +an(22,122,'MONDAY',58,RD)
   +sel(18,188,'4 JANUARY',72,RD,'#0b6b3a','6px 12px 2px')
   +m(24,300,'Same jollof, same love.<br>Fresh prices from the first<br>working day of 2027.',16,'#3a1a10',700,'line-height:1.45')
   +f'<div style="position:absolute;left:24px;top:388px;display:flex;gap:8px">{pl("Jollof","#0b6b3a",RD)}{pl("Waakye","#0b6b3a",RD)}{pl("Banku and tilapia","#0b6b3a",RD)}</div>'
   +bar(RD,CR,"Mama Esi's Kitchen · Tema Comm. 25 · 000 000 0000"))
# 4 reason to book
b4=box('#1e88e5', m(20,60,'NEW PRICES',36,'#fff',700,f'width:360px;text-align:center;{DS}')
   +m(60,140,'Wash and fold ..... GHS 60<br>Ironing ..... GHS 5 per item<br>Duvets ..... GHS 80',16,'#fff',400,f'width:280px;{DS};line-height:2')
   +m(20,330,'Thank you for your understanding.',16,'#e3f2fd',400,f'width:360px;text-align:center;{DS}')
   +m(20,440,"Ama's Laundry",12,'#e3f2fd',400,f'width:360px;text-align:center;{DS}'))
a4=box(GD, f'<div style="position:absolute;left:0;right:0;top:0;bottom:44px;background:{grnbg}"></div>'+bokeh(47)
   +confetti(19,40,440,[(20,20,240,50),(20,70,390,440)])
   +org("AMA'S LAUNDRY")
   +an(22,76,'BEAT THE',76,CR)+an(22,148,'NEW PRICES',70,GD)
   +f'<div style="position:absolute;left:24px;right:24px;top:236px;padding:16px 20px;{glass}">'
   +f'<div style="font-size:10.5px;letter-spacing:2.5px;font-weight:900;color:{GD}">BOOK BY SATURDAY 2 JANUARY</div>'
   +f'<div style="font-size:24px;font-weight:900;color:{CR};margin-top:4px">Pay 2026 prices</div>'
   +f'<div style="font-size:13px;font-weight:600;color:{CR};opacity:.85;margin-top:4px">on every order booked this week</div></div>'
   +f'<div style="position:absolute;left:24px;top:362px;display:flex;gap:8px">{pl("Wash and fold")}{pl("Ironing")}{pl("Duvets")}</div>'
   +bar(GD,DG,WA+'Book a pickup · 000 000 0000'))
def deco(spots): return ''.join(baub(x,y,w,k,b,'z-index:4') for x,y,w,k,b in spots)
spec={"kicker":"DESIGN TIP 19","labels":["Typical","Ours"],
 "cover":{"l1":"New Year prices,","l2":"zero panic","text":"Changing your prices in January? Here's how we design the notice so customers stay.",
   "visual":a1,"visual_back":a2,"deco":deco([(356,-30,76,'gold',5),(350,560,54,'green',5)])},
 "tips":[
  {"title1":"We lead with","title2":"the good news","problem":"Shouting PRICE INCREASE makes customers panic.","fix":"We open with what is better in 2027, then the new prices.","before":b1,"after":a1,"before_note":"Loud, and it<br>scares people off.","after_note":"Good news first,<br>prices second."},
  {"title1":"We make prices","title2":"easy to read","problem":"Prices buried in a paragraph get misread or ignored.","fix":"We set every service and price in one clean list.","before":b2,"after":a2,"before_note":"Lost in one<br>long sentence.","after_note":"Every price clear<br>at a glance."},
  {"title1":"We give a","title2":"clear start date","problem":"\"Prices will change soon\" leaves customers guessing.","fix":"We make the start date the biggest thing on the notice.","before":b3,"after":a3,"before_note":"Soon? When<br>exactly?","after_note":"The date is<br>impossible to miss."},
  {"title1":"We give a","title2":"reason to book","problem":"\"Thank you for your understanding\" ends the conversation.","fix":"We add a short window to book at this year's prices.","before":b4,"after":a4,"before_note":"Polite, but<br>no next step.","after_note":"A reason to<br>book this week."}],
 "recap":{"l1":"What you get","l2":"from us","items":["Good news first","Prices easy to read","A clear start date","A reason to book now"],
   "deco":deco([(860,170,130,'gold',5),(930,390,58,'green',5)])},
 "cta":{"l1":"New prices","l2":"for 2027?","size":104,"text":"Send us your new price list and we'll design a notice your customers are happy to read.","gallery":[a1,a2,a4]}}
json.dump(spec,open('/home/claude/pdg-daily/edu-posts/19/spec.json','w'),indent=1)
print('ok')
