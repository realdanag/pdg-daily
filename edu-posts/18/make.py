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
# 1 brand on it
tree=('<div style="position:absolute;left:150px;top:250px;width:0;height:0;border-left:50px solid transparent;border-right:50px solid transparent;border-bottom:70px solid #2e9e44"></div>'
      '<div style="position:absolute;left:135px;top:295px;width:0;height:0;border-left:65px solid transparent;border-right:65px solid transparent;border-bottom:80px solid #2e9e44"></div>'
      '<div style="position:absolute;left:188px;top:375px;width:24px;height:26px;background:#8d5524"></div>'
      '<div style="position:absolute;left:186px;top:228px;font-size:30px;color:#f9c80e;'+DS+'">★</div>')
stars=''.join(f'<div style="position:absolute;left:{x}px;top:{y}px;font-size:{s}px;color:#e8b923;{DS}">★</div>' for x,y,s in ((40,40,18),(330,60,22),(60,200,14),(320,210,16),(40,420,20),(340,400,14)))
b1=box('#fff8ec', stars+m(20,84,'Merry Christmas',32,'#c62828',700,f"white-space:nowrap;width:360px;text-align:center;font-family:'DejaVu Serif';font-style:italic")
   +m(20,150,'Wishing you love, peace and joy this season',15,'#555',400,C)+tree
   +m(20,430,'and a prosperous New Year',14,'#555',400,C))
a1=box(GD, f'<div style="position:absolute;left:0;right:0;top:0;bottom:44px;background:{redbg}"></div>'+bokeh(11)
   +glow(220,-40,220)+hang(300,70,54,'gold')+hang(250,40,36,'green')+hang(345,30,30,'gold')
   +org("EFUA'S BAKES")
   +m(24,176,'FROM OUR OVEN TO YOUR HOME',11.5,GD,800,'letter-spacing:2.5px')
   +an(20,200,'MERRY',124,CR)+an(22,316,'CHRISTMAS',66,GD)
   +m(24,384,'Thank you for every order this year.',14,CR,700,'opacity:.92')
   +bar(GD,DR,"Efua's Bakes · Osu, Accra · 000 000 0000"))
# 2 short and warm
long_=('As we step into the new year, the management and staff of Adom Hair Studio would like to sincerely thank all our loyal customers '
       'for their support throughout the year 2026. We pray that the new year brings you good health, prosperity, happiness and success '
       'in all your endeavours. May God bless you and your family abundantly. We look forward to serving you better in 2027. Happy New Year once again!')
b2=box('#ffffff', m(20,34,'HAPPY NEW YEAR',28,'#1565c0',700,C)
   +m(28,96,long_,13,'#333',400,f'width:344px;text-align:justify;{DS};line-height:1.75')
   +m(28,396,'From the Management',13,'#333',700,DS)
   +m(28,440,'Tel: 000 000 0000',12,'#777',400,DS))
a2=box(GD, f'<div style="position:absolute;left:0;right:0;top:0;bottom:44px;background:{grnbg}"></div>'+bokeh(22)
   +an(-6,236,'2027',230,'rgba(255,246,234,.08)','letter-spacing:-4px')
   +confetti(12,50,440,[(20,20,220,50),(20,100,380,330)])
   +org('ADOM HAIR STUDIO')
   +an(22,104,'HAPPY',112,CR)+an(22,206,'NEW YEAR',78,GD)
   +m(24,298,'Thank you for a beautiful 2026.',16,CR,700)
   +bar(GD,DG,'Adom Hair Studio · Spintex · 000 000 0000'))
# 3 one strong image, no clip art
snow=''.join(f'<div style="position:absolute;left:{x}px;top:{y}px;width:{d}px;height:{d}px;border-radius:50%;background:#fff;border:1px solid #cfe3f5"></div>' for x,y,d in ((40,30,10),(300,50,8),(120,120,7),(350,170,10),(30,250,8),(220,30,6),(360,300,7)))
snowman=('<div style="position:absolute;left:270px;top:300px;width:90px;height:90px;border-radius:50%;background:#fff;border:2px solid #9ec5e8"></div>'
         '<div style="position:absolute;left:285px;top:246px;width:60px;height:60px;border-radius:50%;background:#fff;border:2px solid #9ec5e8"></div>'
         '<div style="position:absolute;left:300px;top:270px;width:6px;height:6px;border-radius:50%;background:#000"></div><div style="position:absolute;left:322px;top:270px;width:6px;height:6px;border-radius:50%;background:#000"></div>'
         '<div style="position:absolute;left:290px;top:222px;width:50px;height:28px;background:#d32f2f"></div>')
b3=box('linear-gradient(#e3f2fd,#bbdefb)', snow
   +m(16,34,'SEASON\'S<br>GREETINGS!!!',30,'#d32f2f',900,f'width:368px;text-align:center;{DS};line-height:1.15;text-shadow:3px 3px 0 #2e7d32,5px 5px 0 #f9a825')
   +m(16,118,'from',20,'#6a1b9a',400,"width:368px;text-align:center;font-family:'DejaVu Serif';font-style:italic")
   +m(16,148,'Akwaaba Pharmacy',26,'#00897b',700,"width:368px;text-align:center;font-family:'DejaVu Serif'")
   +stars+snowman
   +m(26,300,'Ho ho ho!<br>Merry Xmas<br>and Happy<br>New Year!!',17,'#ef6c00',700,f'{DS};line-height:1.5')
   +'<div style="position:absolute;left:8px;top:8px;right:8px;bottom:8px;border:3px dashed #d32f2f"></div>')
a3=box(GD, '<div style="position:absolute;left:0;right:0;top:0;bottom:44px;background:radial-gradient(circle at 60% 26%,#b3122b 0%,#6d0718 45%,#25000a 100%)"></div>'+bokeh(33)
   +glow(110,-30,260,o=.4)+hang(118,120,64,'green')+hang(186,170,82,'gold')+hang(272,100,58,'green')
   +org('AKWAABA PHARMACY')
   +an(22,284,"SEASON'S",64,CR)+an(22,342,'GREETINGS',64,GD)
   +m(24,410,'Wishing you health and peace this season.',13.5,CR,700,'opacity:.92')
   +bar(GD,DR,'Akwaaba Pharmacy · Adum, Kumasi · 000 000 0000'))
# 4 next step
b4=box('#2e7d32', m(20,190,'Happy Holidays!',36,'#ffffff',700,C)
   +m(20,250,'From all of us at Nkwa Fitness',16,'#e8f5e9',400,C))
pl=lambda t: f'<span style="display:inline-block;padding:6px 12px;border:1.5px solid {GD};border-radius:20px;color:{CR};font-size:12px;font-weight:800;white-space:nowrap">{t}</span>'
a4=box(GD, f'<div style="position:absolute;left:0;right:0;top:0;bottom:44px;background:{redbg}"></div>'+bokeh(44)
   +hang(334,46,44,'gold')
   +org('NKWA FITNESS')
   +an(22,74,'HAPPY',84,CR)+an(22,150,'HOLIDAYS',60,GD)
   +m(24,214,'Rest well. Your New Year plan starts here.',13.5,CR,700,'opacity:.92')
   +f'<div style="position:absolute;left:24px;right:24px;top:248px;padding:16px 20px;{glass}">'
   +f'<div style="font-size:10.5px;letter-spacing:2.5px;font-weight:900;color:{GD}">WE ARE BACK</div>'
   +f'<div style="font-size:26px;font-weight:900;color:{CR};margin-top:4px">Monday 4 January</div>'
   +f'<div style="font-size:13px;font-weight:600;color:{CR};opacity:.85;margin-top:4px">New Year plans from GHS 250 a month</div></div>'
   +f'<div style="position:absolute;left:24px;top:396px;display:flex;gap:8px">{pl("Gym")}{pl("Classes")}{pl("Personal training")}</div>'
   +bar(GD,DR,WA+'Book your first session · 000 000 0000'))
def deco(spots): return ''.join(baub(x,y,w,k,b,'z-index:4') for x,y,w,k,b in spots)
spec={"kicker":"DESIGN TIP 18","labels":["Typical","Ours"],"start":"navy",
 "cover":{"l1":"Festive greetings","l2":"that still sell","text":"A greeting can do more than say hello. Here's how we design ones that bring customers back.",
   "visual":a1,"visual_back":a2,"deco":deco([(356,-30,76,'green',5),(350,560,54,'gold',5)])},
 "tips":[
  {"title1":"We put your","title2":"name on it","problem":"A downloaded greeting card could be from anyone.","fix":"We add your name, colours and logo mark to every greeting.","before":b1,"after":a1,"before_note":"A nice card, but<br>who sent it?","after_note":"Clearly from you,<br>in your colours."},
  {"title1":"We keep it","title2":"short and warm","problem":"A long speech of good wishes gets scrolled past.","fix":"We use one big greeting and one short line of thanks.","before":b2,"after":a2,"before_note":"Too long to read<br>on a phone.","after_note":"One warm line,<br>read in a second."},
  {"title1":"We drop","title2":"the clip art","problem":"Snowmen, shadows and five fonts look cheap.","fix":"We build it around one strong festive image.","before":b3,"after":a3,"before_note":"Busy, and snow<br>in Kumasi?","after_note":"One strong image<br>feels premium."},
  {"title1":"We add a","title2":"next step","problem":"Most greetings end there, and customers move on.","fix":"We add your reopening date and one way to book.","before":b4,"after":a4,"before_note":"Lovely, but<br>then what?","after_note":"Warm wishes and<br>a reason to return."}],
 "recap":{"l1":"What you get","l2":"from us","items":["Your name on every greeting","One short, warm message","One strong festive image","A clear next step"],
   "deco":deco([(860,170,130,'green',5),(930,390,58,'gold',5)])},
 "cta":{"l1":"Ready for","l2":"the New Year?","size":104,"text":"Send us your logo and reopening date, and we'll design a greeting your customers remember.","gallery":[a1,a2,a4]}}
json.dump(spec,open('/home/claude/pdg-daily/edu-posts/18/spec.json','w'),indent=1)
print('ok')
