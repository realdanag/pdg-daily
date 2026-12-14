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
def logo(col): return f'<div style="position:absolute;left:24px;top:22px;display:flex;align-items:center;gap:7px"><div style="width:22px;height:22px;border-radius:50%;border:2px solid {col};display:flex;align-items:center;justify-content:center;font-family:AN;font-size:11px;color:{col}">A</div><div style="font-family:AN;font-size:15px;letter-spacing:1px;color:{col}">AKOSUA\'S SPA</div></div>'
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
# 1 value up front (selection box + giant word behind)
b1=box('#fde7ef', f'<div style="position:absolute;left:14px;top:14px;right:14px;bottom:14px;border:3px double #c2185b"></div>'
   +m(20,40,'Gift Certificate',34,'#c2185b',700,"width:360px;text-align:center;font-family:'DejaVu Serif';font-style:italic")
   +m(40,110,"This certificate entitles the bearer to enjoy any of our wonderful services at Akosua's Spa, Osu, up to the value of GHS 300. Thank you for choosing us this Christmas season and we hope to see you soon.",14,'#555',400,f"width:320px;text-align:center;{DS};line-height:1.7")
   +m(40,300,'Merry Christmas and Happy New Year!!!',15,'#2e7d32',700,f"width:320px;text-align:center;{DS}")
   +m(40,420,"Akosua's Spa · 000 000 0000",12,'#999',400,f"width:320px;text-align:center;{DS}"))
a1=box(DR, f'<div style="position:absolute;inset:0;background:{redbg}"></div>'+bokeh(31)
   +an(-8,232,'GIFT',230,'rgba(255,246,234,.07)')+logo(CR)
   +m(24,84,'CHRISTMAS GIFT VOUCHER',12,GD,800,'letter-spacing:3px')
   +an(22,106,'A PAMPER DAY',44,CR)
   +sel(30,190,'GHS 300',96)
   +m(24,338,'To spend on any treatment at our Osu spa.',13,CR,600,'opacity:.85')
   +f'<div style="position:absolute;left:24px;top:384px;{pill}">THE PERFECT GIFT</div>'
   +baub(326,-14,70,'gold',4)+bar(GD,DR,WA+'Buy on WhatsApp · 000 000 0000'))
# 2 gift feel (ribbon)
b2=box('#ffffff', f'<div style="position:absolute;left:30px;top:40px;right:30px;height:300px;border:1px solid #000"></div>'
   +m(30,70,'VOUCHER',40,'#000',700,f"width:340px;text-align:center;{DS}")
   +m(30,140,'★ ★ ★',22,'#f9a825',400,f"width:340px;text-align:center;{DS}")
   +m(30,190,'Value: GHS 200',20,'#000',400,f"width:340px;text-align:center;{DS}")
   +m(30,236,"Akosua's Spa",16,'#000',400,f"width:340px;text-align:center;{DS}")
   +m(30,380,'Tel: 000 000 0000',14,'#000',400,f"width:340px;text-align:center;{DS}"))
a2=box(DG, f'<div style="position:absolute;inset:0;background:{grnbg}"></div>'+bokeh(37)+logo(CR)+ribbon(318)
   +m(24,124,'WRAPPED FOR YOU',12,GD,800,'letter-spacing:3px')
   +an(22,146,'A GIFT<br>OF CALM',64,CR)
   +m(24,282,'Gift voucher worth',13,CR,600,'opacity:.85')
   +an(22,304,'GHS 200',62,GD)
   +m(24,378,'Massage, facial or nails.',13,CR,600,'opacity:.85')
   +baub(-26,410,58,'red',4)+bar(GD,DG,WA+'Buy on WhatsApp · 000 000 0000'))
# 3 to and from (glass card + script names)
b3=box('#fff3e0', m(20,36,'GIFT VOUCHER',36,'#e65100',900,f"width:360px;text-align:center;{DS}")
   +m(20,100,"AKOSUA'S SPA OSU",18,'#6d4c41',700,f"width:360px;text-align:center;{DS}")
   +m(20,150,'GHS 250',54,'#e65100',900,f"width:360px;text-align:center;{DS}")
   +m(20,250,'Massage * Facial * Pedicure * Manicure * Hair * Waxing',14,'#555',400,f"width:360px;text-align:center;{DS};line-height:1.7")
   +m(20,410,'Call 000 000 0000',13,'#555',400,f"width:360px;text-align:center;{DS}"))
def line(y,lab,name):
    return (f'<div style="position:absolute;left:22px;right:22px;top:{y}px;display:flex;align-items:flex-end;gap:12px;border-bottom:1px solid rgba(255,246,234,.45);padding-bottom:4px">'
            f'<span style="font-size:11px;letter-spacing:3px;font-weight:900;color:{GD};width:46px">{lab}</span>'
            f'<span style="font-family:SC;font-size:36px;line-height:.9;color:{CR}">{name}</span></div>')
a3=box(DR, f'<div style="position:absolute;inset:0;background:{redbg}"></div>'+bokeh(43)+logo(CR)
   +m(24,70,'CHRISTMAS GIFT VOUCHER',12,GD,800,'letter-spacing:3px')
   +an(22,92,'GHS 250',64,CR)+m(24,164,'Any treatment at our Osu spa.',13,CR,600,'opacity:.85')
   +f'<div style="position:absolute;left:24px;right:24px;top:206px;height:190px;{glass}">'
   +f'<style>@font-face{{font-family:SC;src:url({FN}sacramento-latin-400-normal.woff2)}}</style>'
   +line(20,'TO','Ama')+line(80,'FROM','Kofi')
   +m(22,140,'Merry Christmas. Relax, you deserve it.',12,CR,600,'opacity:.85')+'</div>'
   +baub(330,-14,64,'green',4)+bar(GD,DR,WA+'Buy on WhatsApp · 000 000 0000'))
# 4 how to use (service pills + details)
b4=box('#ffffff', m(24,30,'GIFT VOUCHER',32,'#6a1b9a',900,f"{DS}")
   +m(24,90,'GHS 300',48,'#000',700,f"{DS}")
   +m(24,180,'Enjoy!',22,'#6a1b9a',400,"font-family:'DejaVu Serif';font-style:italic")
   +m(24,250,'Terms and conditions apply.',12,'#999',400,f"{DS}")
   +m(24,420,"Akosua's Spa",14,'#333',700,f"{DS}"))
tag=lambda t: f'<span style="display:inline-block;margin:0 6px 7px 0;padding:6px 12px;border-radius:20px;border:1px solid rgba(255,246,234,.45);background:rgba(255,255,255,.08);color:{CR};font-size:12px;font-weight:700">{t}</span>'
def det(lab,val,last=False):
    bd='' if last else 'border-bottom:1px solid rgba(255,255,255,.16);'
    return f'<div style="display:flex;justify-content:space-between;padding:9px 0;{bd}font-size:14px"><span style="color:{CR};opacity:.8;font-weight:600">{lab}</span><span style="color:{GD};font-weight:800">{val}</span></div>'
a4=box(DG, f'<div style="position:absolute;inset:0;background:{grnbg}"></div>'+bokeh(47)+logo(CR)
   +m(24,84,'GIFT VOUCHER · GHS 300',12,GD,800,'letter-spacing:3px')
   +an(22,106,'HOW TO USE IT',50,CR)
   +f'<div style="position:absolute;left:24px;right:24px;top:176px">'+''.join(tag(t) for t in ['Massage','Facial','Manicure','Pedicure'])+'</div>'
   +f'<div style="position:absolute;left:24px;right:24px;top:236px;padding:6px 16px;{glass}">'
   +det('Voucher code','AS-0142')+det('Valid until','31 March 2027')+det('How to book','WhatsApp us',True)+'</div>'
   +m(24,392,'Quote your code when you book.',12,CR,600,'opacity:.85')
   +baub(330,-14,64,'red',4)+bar(GD,DG,WA+'Book on WhatsApp · 000 000 0000'))
def deco(spots): return ''.join(baub(x,y,w,k,b,'z-index:4') for x,y,w,k,b in spots)
spec={"kicker":"DESIGN TIP 16","labels":["Typical","Ours"],
 "cover":{"l1":"Gift vouchers","l2":"worth giving","text":"This Christmas, a gift voucher is an easy sale. Here's how we design one customers are proud to give.",
   "visual":a1,"visual_back":a2,"deco":deco([(356,-30,76,'green',5),(350,560,54,'gold',5)])},
 "tips":[
  {"title1":"We make the","title2":"value pop","problem":"Most vouchers hide the amount in a long sentence, so the gift feels small.","fix":"We make the value the hero, so the gift feels generous.","before":b1,"after":a1,"before_note":"Value hidden<br>in small print.","after_note":"The value is<br>the first thing seen.","deco":deco([(338,-6,96,'green',5),(-34,520,54,'gold',5)])},
  {"title1":"We make it","title2":"feel like a gift","problem":"A plain box with a few stars looks like a receipt, not a present.","fix":"We add rich colour and a gold ribbon, so it is a joy to give.","before":b2,"after":a2,"before_note":"Looks like<br>a receipt.","after_note":"Looks like<br>a present.","deco":deco([(338,-6,96,'red',5),(870,540,50,'gold',5)])},
  {"title1":"We leave room","title2":"for names","problem":"Without a To and From, a voucher feels impersonal.","fix":"We add To and From lines, so every voucher feels personal.","before":b3,"after":a3,"before_note":"No space for<br>a name.","after_note":"To and From<br>make it personal.","deco":deco([(338,-6,96,'green',5),(-34,520,54,'red',5)])},
  {"title1":"We spell out","title2":"how to use it","problem":"With no code, end date or booking details, vouchers get put away and forgotten.","fix":"We add the code, the end date and how to book.","before":b4,"after":a4,"before_note":"How do I<br>use this?","after_note":"Code, date and<br>booking, all clear.","deco":deco([(338,-6,96,'red',5),(870,540,50,'gold',5)])}],
 "recap":{"l1":"What you get","l2":"from us","items":["The value, big and clear","A real gift feel","Space for To and From","Code, end date and booking","Easy to send on WhatsApp"],
   "deco":deco([(860,170,130,'red',5),(930,390,58,'green',5)])},
 "cta":{"l1":"Selling gift","l2":"vouchers?","size":104,"text":"Send us your services and prices, and we'll design festive vouchers people are proud to give.","gallery":[a1,a2,a3]}}
json.dump(spec,open('/home/claude/pdg-daily/edu-posts/16/spec.json','w'),indent=1)
print('ok')
