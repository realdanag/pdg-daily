import json
FN='file:///home/claude/pdg-daily/fonts/'
FF=f'<style>@font-face{{font-family:AN;src:url({FN}anton-latin-400-normal.woff2)}}</style>'
W='width:400px;height:500px;position:relative;overflow:hidden;font-family:M'
DS="font-family:'DejaVu Sans'"
def box(bg,inner): return f'<div style="{W};background:{bg}">{FF}{inner}</div>'
def an(x,y,txt,sz,col,extra=''): return f'<div style="position:absolute;left:{x}px;top:{y}px;font-family:AN;font-size:{sz}px;line-height:.92;color:{col};white-space:nowrap;{extra}">{txt}</div>'
def m(x,y,txt,sz,col,w=700,extra=''): return f'<div style="position:absolute;left:{x}px;top:{y}px;font-weight:{w};font-size:{sz}px;line-height:1.3;color:{col};{extra}">{txt}</div>'
def H(x,y,c,b): return f'<span style="position:absolute;{x};{y};width:10px;height:10px;background:{c};border:2px solid {b}"></span>'
def sel(x,y,word,sz,col,b,hc,pad='8px 14px 4px'):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;display:inline-block;border:2px solid {b};padding:{pad}">'
            f'<span style="display:inline-block;font-family:AN;font-size:{sz}px;line-height:1;color:{col};white-space:nowrap">{word}</span>'
            +H('left:-7px','top:-7px',hc,b)+H('right:-7px','top:-7px',hc,b)+H('left:-7px','bottom:-7px',hc,b)+H('right:-7px','bottom:-7px',hc,b)+'</div>')
def org(name,col): return f'<div style="position:absolute;left:24px;top:24px;display:flex;align-items:center;gap:8px"><div style="width:24px;height:24px;border-radius:50%;border:2px solid {col};display:flex;align-items:center;justify-content:center;font-family:AN;font-size:12px;color:{col}">{name[0]}</div><div style="font-family:AN;font-size:15px;letter-spacing:1.5px;color:{col}">{name}</div></div>'
def bar(bg,fg,txt): return f'<div style="position:absolute;left:0;right:0;bottom:0;height:44px;background:{bg};display:flex;align-items:center;justify-content:center;gap:8px;color:{fg};font-weight:800;font-size:13px">{txt}</div>'
def glow(x,y,d,col,o): return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{d}px;height:{d}px;border-radius:50%;background:radial-gradient(circle,rgba({col},{o}) 0%,transparent 68%)"></div>'
glass='background:linear-gradient(160deg,rgba(255,255,255,.18),rgba(255,255,255,.06));border:1px solid rgba(255,255,255,.28);border-radius:14px;box-shadow:0 12px 26px rgba(0,0,0,.25)'
pl=lambda t,b,c: f'<span style="display:inline-block;padding:6px 13px;border:1.5px solid {b};border-radius:20px;color:{c};font-size:12.5px;font-weight:800;white-space:nowrap">{t}</span>'
C=lambda w=360: f"width:{w}px;text-align:center;{DS}"

# 1 make it about them (bakery)
b1=box('#fff176', m(20,34,'THANK YOU 2026!!',30,'#e53935',700,C()+';font-weight:bold')
   +m(30,120,'What a year for us! We bought a second oven, won Best Cake at a local fair, hired three new bakers and moved into a bigger shop. We are so proud of how far we have come. Thank you for your support.',15,'#333',400,C(340)+';line-height:1.6')
   +m(20,330,'From the Management',15,'#333',700,C())
   +m(20,440,"Abena's Bakes, Osu",12,'#666',400,C()))
CAR='#3b1f12'; CRM='#fff3e0'; PCH='#ffb38a'
a1=box(CAR, f'<div style="position:absolute;inset:0;background:linear-gradient(165deg,#7a3e22 0%,#4a2616 55%,#2a140a 100%)"></div>'+glow(180,-80,320,'255,179,138',.35)
   +an(-6,96,'YOU',290,'rgba(255,243,224,.08)','letter-spacing:-4px')
   +org("ABENA'S BAKES",CRM)
   +m(24,108,'THANK YOU, OSU',12,PCH,800,'letter-spacing:3px')
   +an(22,134,'YOU MADE',76,CRM)+an(22,212,'OUR 2026',76,PCH)
   +m(24,306,'Every birthday cake, every<br>Saturday queue, every<br>"just one more meat pie".',16,CRM,600,'line-height:1.45')
   +bar(PCH,CAR,"Abena's Bakes · Osu · 000 000 0000"))
# 2 one real number (car wash)
b2=box('#ffffff', m(20,170,'Thanks for all your support<br>this year!',22,'#1565c0',400,C()+';line-height:1.5')
   +m(20,290,'We appreciate you.',16,'#555',400,C())
   +m(20,440,"Kofi's Car Wash · Spintex",12,'#888',400,C()))
TL='#0e3b43'; AQ='#5fe0d0'; WH='#f2fbfa'
a2=box(TL, f'<div style="position:absolute;inset:0;background:linear-gradient(160deg,#145a63 0%,#0e3b43 55%,#061d22 100%)"></div>'+glow(-60,180,300,'95,224,208',.22)
   +org("KOFI'S CAR WASH",WH)
   +m(24,92,'IN 2026 YOU TRUSTED US WITH',12,AQ,800,'letter-spacing:2.5px')
   +sel(18,122,'3,412',110,WH,AQ,TL)
   +an(24,262,'CARS, BACK TO SHINY',38,AQ)
   +f'<div style="position:absolute;left:24px;right:24px;top:322px;padding:14px 18px;{glass}">'
   +f'<div style="font-size:14px;font-weight:700;color:{WH};line-height:1.5">Thank you, Spintex. We could not<br>have done it without you.</div></div>'
   +f'<div style="position:absolute;left:24px;top:404px;display:flex;gap:8px">{pl("Full valet",AQ,WH)}{pl("Interior",AQ,WH)}{pl("Engine bay",AQ,WH)}</div>'
   +bar(AQ,TL,"Kofi's Car Wash · Spintex · 000 000 0000"))
# 3 look like your brand (tailor)
b3=box('linear-gradient(135deg,#ff80ab,#b388ff,#80d8ff,#ccff90)',
   ''.join(f'<div style="position:absolute;left:{x}px;top:{y}px;font-size:{s}px;color:{c};{DS}">&#9733;</div>' for x,y,s,c in ((30,40,30,'#fff59d'),(320,60,40,'#ffffff'),(60,380,26,'#ff4081'),(330,360,34,'#ffeb3b'),(180,20,22,'#7c4dff')))
   +m(20,130,'Thank You',64,'#d500f9',400,C()+";font-family:'DejaVu Serif';font-style:italic;text-shadow:3px 3px 0 #ffeb3b")
   +m(20,240,'FOR A WONDERFUL YEAR',18,'#00897b',700,C())
   +m(20,290,'Happy holidays from all of us',15,'#3e2723',400,C()+";font-family:'DejaVu Serif'")
   +m(20,440,'Efua Styles, Kumasi',13,'#1a237e',700,C()))
EM='#0b3d2e'; GLD='#e2c178'; IV='#fbf6ea'
a3=box(EM, f'<div style="position:absolute;inset:0;background:linear-gradient(170deg,#11573f 0%,#0b3d2e 55%,#04211a 100%)"></div>'
   +f'<div style="position:absolute;left:16px;top:16px;right:16px;bottom:60px;border:1px solid rgba(226,193,120,.45)"></div>'
   +m(0,52,'EFUA STYLES · KUMASI',12,GLD,700,'width:400px;text-align:center;letter-spacing:5px')
   +m(0,108,'THANK YOU',20,IV,500,'width:400px;text-align:center;letter-spacing:12px;padding-left:12px')
   +m(0,140,'for wearing us',46,IV,900,'width:400px;text-align:center;letter-spacing:-1px;line-height:1.05')
   +m(0,190,'in 2026',46,GLD,900,'width:400px;text-align:center;letter-spacing:-1px;line-height:1.05')
   +f'<div style="position:absolute;left:170px;width:60px;top:268px;height:1px;background:{GLD}"></div>'
   +m(0,290,'KABA · SUITS · BRIDAL · ALTERATIONS',11.5,IV,600,'width:400px;text-align:center;letter-spacing:3px;opacity:.85')
   +m(0,336,'Same colours, same fonts,<br>same feel as every post we share.',13,GLD,600,'width:400px;text-align:center;line-height:1.5')
   +bar(GLD,EM,'Efua Styles · Adum, Kumasi · 000 000 0000'))
# 4 say what's next (gym)
b4=box('#212121', m(20,150,'THANK YOU',40,'#ffffff',700,C())
   +m(20,214,'HAPPY NEW YEAR',22,'#ff5252',700,C())
   +m(20,272,'See you next year.',16,'#bdbdbd',400,C())
   +m(20,440,"Nana's Fitness, Tema",12,'#9e9e9e',400,C()))
PU='#2a1450'; OR='#ff8a3d'; LT='#fff4ec'
a4=box(PU, f'<div style="position:absolute;inset:0;background:linear-gradient(160deg,#4a2585 0%,#2a1450 55%,#140828 100%)"></div>'+glow(220,-60,300,'255,138,61',.3)
   +org("NANA'S FITNESS",LT)
   +m(24,84,'THANK YOU FOR SWEATING WITH US',11.5,OR,800,'letter-spacing:2.5px')
   +an(22,108,'BACK ON',78,LT)+an(22,188,'MONDAY 4 JAN',62,OR)
   +f'<div style="position:absolute;left:24px;right:24px;top:270px;padding:14px 18px;{glass}">'
   +f'<div style="font-size:10.5px;letter-spacing:2.5px;font-weight:900;color:{OR}">YOUR FIRST CLASS OF 2027</div>'
   +f'<div style="font-size:22px;font-weight:900;color:{LT};margin-top:4px">Book it free this week</div></div>'
   +f'<div style="position:absolute;left:24px;top:376px;display:flex;gap:8px">{pl("Spin",OR,LT)}{pl("Strength",OR,LT)}{pl("Yoga",OR,LT)}{pl("Boxing",OR,LT)}</div>'
   +bar(OR,PU,"Nana's Fitness · Tema · 000 000 0000"))
spec={"kicker":"DESIGN TIP 20",
 "cover":{"l1":"Thank-you posts","l2":"they remember","text":"Ending the year with a thank-you post? Here's how we design one that brings customers back.","visual":a1,"visual_back":a2},
 "tips":[
  {"title1":"We make it","title2":"about them","problem":"Most thank-you posts only talk about the business.","fix":"We put your customers at the centre of the message.","before":b1,"after":a1,"before_note":"All about us,<br>nothing for them.","after_note":"The customer is<br>the hero."},
  {"title1":"We show","title2":"one real number","problem":"\"Thanks for your support\" is polite but forgettable.","fix":"We turn one real figure from your year into the headline.","before":b2,"after":a2,"before_note":"Vague, and gone<br>in a second.","after_note":"One number<br>people remember."},
  {"title1":"We keep it","title2":"on brand","problem":"A random glittery template looks nothing like you.","fix":"We use your colours, fonts and logo so it is clearly yours.","before":b3,"after":a3,"before_note":"Could be<br>anyone's post.","after_note":"Clearly<br>Efua Styles."},
  {"title1":"We say","title2":"what's next","problem":"\"See you next year\" gives customers nothing to do.","fix":"We add your return date and an easy first booking.","before":b4,"after":a4,"before_note":"A nice goodbye,<br>no next step.","after_note":"A date and a<br>reason to book."}],
 "recap":{"l1":"What you get","l2":"from us","items":["Customers at the centre","One real number","Your brand, not a template","A clear next step"]},
 "cta":{"l1":"Ready for","l2":"2027?","text":"Send us your highlights from 2026 and we'll design a thank-you post that brings customers back."}}
json.dump(spec,open('/home/claude/pdg-daily/edu-posts/20/spec.json','w'),indent=1)
print('ok')
