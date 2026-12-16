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
# 1 the event name (selection box, candles, giant word behind)
b1=box('#ffffff', m(20,28,'HARMONY VOICES CHOIR PRESENTS',19,'#0b6b3a',700,C)
   +m(20,92,'You are all cordially invited to our annual end of year programme of Christmas songs and carols by candlelight',15,'#333',400,C+';line-height:1.7')
   +m(20,212,'With guest choirs and soloists',16,'#c62828',700,C)
   +m(20,262,'Sunday 20 December, 6pm<br>Harbour Hall, Tema',15,'#333',400,C+';line-height:1.7')
   +m(20,350,'All are welcome. Bring a friend!',16,'#0b6b3a',700,C)
   +m(20,440,'Call 000 000 0000',13,'#777',400,C))
a1=box(GD, f'<div style="position:absolute;left:0;right:0;top:0;bottom:40px;background:{grnbg}"></div>'+bokeh(61)
   +an(18,300,'JOY',170,'rgba(255,246,234,.07)')
   +svg(candle(262,352,30)+candle(304,318,32)+candle(348,368,28))+org('HARMONY VOICES')
   +m(24,78,'A NIGHT OF CHRISTMAS SONGS',11.5,GD,800,'letter-spacing:2.5px')
   +sel(30,112,'CAROLS',112)
   +an(22,262,'BY CANDLELIGHT',40,GD)
   +m(24,322,'Sunday 20 December, 6pm',14,CR,800)
   +m(24,344,'Harbour Hall, Tema',14,CR,600,'opacity:.85')
   +f'<div style="position:absolute;left:24px;top:388px;{pill};color:{DG}">FREE ENTRY</div>'
   +bar(GD,DG,WA+'Save a seat · 000 000 0000'))
# 2 the date (giant numeral)
b2=box('#fffbe6', m(20,40,'FAMILY FUN DAY',34,'#d84315',900,C)
   +m(20,110,'Games, food, music, face painting and lots more for the whole family!',15,'#444',400,C+';line-height:1.6')
   +m(20,200,'★ ★ ★ ★ ★',20,'#f9a825',400,C)
   +m(20,250,'Come and have fun with us!',18,'#2e7d32',700,C)
   +m(24,424,'Date: 26/12/26. Time: 11 till 5. Venue: Palm Park, Tema. Contact: 000 000 0000. Gate opens at 10:30.',10,'#777',400,f'width:352px;text-align:center;{DS};line-height:1.6'))
def fact(lab,val): return f'<div style="flex:1;padding:11px 14px;{glass}"><div style="font-size:10px;letter-spacing:2.5px;font-weight:900;color:{GD}">{lab}</div><div style="font-size:15px;font-weight:800;color:{CR};margin-top:4px;white-space:nowrap">{val}</div></div>'
a2=box(GD, f'<div style="position:absolute;left:0;right:0;top:0;bottom:40px;background:{redbg}"></div>'+confetti(8,90,440,[(20,20,150,50),(20,62,350,360),(20,368,380,434)])+org('PALM PARK')
   +an(22,68,'FAMILY FUN DAY',54,CR)
   +m(24,126,'Games, food and live music for all ages.',13,CR,600,'opacity:.9')
   +an(20,164,'26',206,GD,'letter-spacing:-2px')
   +an(240,176,'SAT',78,CR)+an(240,262,'DEC',78,CR)
   +f'<div style="position:absolute;left:24px;right:24px;top:372px;display:flex;gap:12px">'+fact('TIME','11am to 5pm')+fact('PLACE','Palm Park, Tema')+'</div>'
   +bar(GD,DR,WA+'Ask us anything · 000 000 0000'))
# 3 the mood (disco ball)
b3=box('#e8eef5', m(20,40,'CHRISTMAS PARTY',34,'#1f3b64',700,C)
   +'<div style="position:absolute;left:40px;right:40px;top:100px;height:2px;background:#1f3b64"></div>'
   +m(20,130,'Saturday 19 December',18,'#333',400,C)+m(20,166,'9pm',18,'#333',400,C)
   +m(20,202,'Blue Gate Lounge, Labone',18,'#333',400,C)
   +m(20,270,'There will be a DJ, drinks and dancing.',15,'#333',400,C)
   +m(20,330,'Dress code: red and gold',15,'#333',400,C)
   +m(20,430,'RSVP: 000 000 0000',14,'#333',400,C))
a3=box(GD, '<div style="position:absolute;left:0;right:0;top:0;bottom:40px;background:radial-gradient(circle at 74% 24%,#b3122b 0%,#6d0718 42%,#25000a 100%)"></div>'+bokeh(71)+disco(292,128,82)+confetti(3,60,440,[(20,20,150,50),(20,208,330,436),(205,40,380,215)])
   +org('BLUE GATE')
   +m(24,214,'THE CHRISTMAS PARTY',12,GD,800,'letter-spacing:3px')
   +an(22,236,'DANCE',92,CR)+an(22,324,'TILL LATE',58,GD)
   +m(24,392,'Sat 19 December, 9pm · Labone, Accra',14,CR,800)
   +m(24,416,'Dress code: red and gold',13,CR,600,'opacity:.85')
   +bar(GD,DR,WA+'Join the list · 000 000 0000'))
# 4 tickets (ticket stub)
b4=box('#ffffff', m(24,36,'Christmas Brunch',32,'#b71c1c',700,"font-family:'DejaVu Serif'")
   +m(24,96,"Ama's Garden Kitchen",16,'#333',700,DS)
   +m(24,140,'Sunday 27 December<br>East Legon, Accra',15,'#333',400,f'{DS};line-height:1.7')
   +m(24,230,'Enjoy a lovely buffet with family and friends.',14,'#333',400,f'width:340px;{DS};line-height:1.6')
   +m(24,310,'Tickets available.',20,'#b71c1c',700,DS)
   +m(24,346,'DM for price.',16,'#333',400,DS))
def price(n,s,p,last=False):
    bd='' if last else 'border-bottom:1px dashed rgba(3,49,26,.28);'
    return f'<div style="display:flex;justify-content:space-between;align-items:center;padding:7px 0;{bd}"><span><span style="display:block;font-size:14px;font-weight:800;color:{DG}">{n}</span><span style="display:block;font-size:11px;font-weight:600;color:#5c7365">{s}</span></span><span style="font-family:AN;font-size:25px;color:{RED}">{p}</span></div>'
ticket=(f'<div style="position:absolute;left:24px;right:24px;top:212px;height:172px;background:{CR};border-radius:14px;padding:8px 24px;filter:drop-shadow(0 12px 18px rgba(0,0,0,.3));'
        '-webkit-mask:radial-gradient(circle 11px at 0 50%,transparent 97%,#000) left/51% 100% no-repeat,radial-gradient(circle 11px at 100% 50%,transparent 97%,#000) right/51% 100% no-repeat">'
        +price('Adult','Full buffet and a drink','GHS 180')+price('Child','Ages 4 to 12','GHS 90')+price('Table of six','Best value','GHS 950',True)+'</div>')
a4=box(GD, f'<div style="position:absolute;left:0;right:0;top:0;bottom:40px;background:{grnbg}"></div>'+bokeh(83)+lights(-12,24)
   +org("AMA'S GARDEN").replace('top:24px','top:52px')
   +an(22,92,'CHRISTMAS BRUNCH',47.5,CR)
   +m(24,146,'Sunday 27 December, 11am',14,GD,800)+m(24,168,'East Legon, Accra',13,CR,600,'opacity:.9')
   +ticket+m(24,406,'Pay by mobile money to hold your seat.',13,CR,700)
   +bar(GD,DG,WA+'Book on WhatsApp · 000 000 0000'))
def deco(spots): return ''.join(baub(x,y,w,k,b,'z-index:4') for x,y,w,k,b in spots)
spec={"kicker":"DESIGN TIP 17","labels":["Typical","Ours"],
 "cover":{"l1":"Event flyers","l2":"that fill seats","text":"Concert, party or family day, your flyer is the first invitation. Here's how we design it.",
   "visual":a3,"visual_back":a1,"deco":deco([(356,-30,76,'green',5),(350,560,54,'gold',5)])},
 "tips":[
  {"title1":"We lead with","title2":"the event","problem":"A long invitation hides what the event actually is.","fix":"We make the event name the biggest thing on the flyer.","before":b1,"after":a1,"before_note":"The event is lost<br>in the text.","after_note":"You know what it is<br>in a second.","deco":deco([(338,-6,96,'red',5),(-34,520,54,'gold',5)])},
  {"title1":"We make the","title2":"date stick","problem":"Date, time and place often end up in tiny print at the bottom.","fix":"We make the date huge, with the time and place below.","before":b2,"after":a2,"before_note":"When is it?<br>Where is it?","after_note":"The date is<br>hard to forget.","deco":deco([(338,-6,96,'green',5),(870,540,50,'gold',5)])},
  {"title1":"We set","title2":"the mood","problem":"A plain party flyer feels like an office memo.","fix":"We use colour, light and one strong image.","before":b3,"after":a3,"before_note":"Reads like<br>an office memo.","after_note":"Feels like the party<br>has started.","deco":deco([(338,-6,96,'red',5),(-34,520,54,'gold',5)])},
  {"title1":"We make it","title2":"easy to book","problem":"“DM for price” makes people wait, and many never ask.","fix":"We show every ticket price and one clear way to book.","before":b4,"after":a4,"before_note":"No price, no time,<br>no number.","after_note":"Prices and booking,<br>all in one place.","deco":deco([(338,-6,96,'red',5),(870,540,50,'gold',5)])}],
 "recap":{"l1":"What you get","l2":"from us","items":["An event name that leads","A date people remember","A mood that matches the event","Clear ticket prices","One easy way to book"],
   "deco":deco([(860,170,130,'red',5),(930,390,58,'green',5)])},
 "cta":{"l1":"Hosting a","l2":"festive event?","size":104,"text":"Send us the name, date, place and ticket prices, and we'll design a flyer that gets people talking.","gallery":[a1,a2,a4]}}
json.dump(spec,open('/home/claude/pdg-daily/edu-posts/17/spec.json','w'),indent=1)
print('ok')
