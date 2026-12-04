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
def logo(col): return f'<div style="position:absolute;left:24px;top:22px;display:flex;align-items:center;gap:7px"><div style="width:22px;height:22px;border-radius:50%;border:2px solid {col};display:flex;align-items:center;justify-content:center;font-family:AN;font-size:11px;color:{col}">A</div><div style="font-family:AN;font-size:15px;letter-spacing:1px;color:{col}">ADWOA\'S KITCHEN</div></div>'
WA='<span style="width:18px;height:18px;border-radius:50%;background:#25D366;display:inline-block"></span>'
def bar(bg,fg,txt): return f'<div style="position:absolute;left:0;right:0;bottom:0;height:44px;background:{bg};display:flex;align-items:center;justify-content:center;gap:8px;color:{fg};font-weight:800;font-size:13px">{txt}</div>'
HRS=[('Thu 24 Dec','9am to 4pm'),('Fri 25 Dec','Closed'),('Sat 26 Dec','Closed'),('Thu 31 Dec','9am to 3pm'),('Fri 1 Jan','Closed'),('Sat 2 Jan','Normal hours')]
def rows(fg, sub, closed_style=None, fs=14, pad=9):
    s=''
    for i,(d,h) in enumerate(HRS):
        bd='' if i==len(HRS)-1 else f'border-bottom:1px solid rgba(255,255,255,.18);'
        if h=='Closed' and closed_style: hv=f'<span style="{closed_style}">CLOSED</span>'
        else: hv=f'<span style="color:{sub};font-weight:600">{h}</span>'
        s+=f'<div style="display:flex;justify-content:space-between;align-items:center;padding:{pad}px 0;{bd}font-size:{fs}px"><span style="color:{fg};font-weight:700">{d}</span>{hv}</div>'
    return s
glass='background:linear-gradient(160deg,rgba(255,255,255,.18),rgba(255,255,255,.06));border:1px solid rgba(255,255,255,.28);border-radius:16px;backdrop-filter:blur(8px);box-shadow:0 14px 30px rgba(0,0,0,.28)'
# 1 table (glass)
b1=box('#fff', m(20,26,'&#9733; NOTICE!!! &#9733;',34,'#e0001b',900,"width:360px;text-align:center;font-family:'DejaVu Serif';-webkit-text-stroke:1px #000")
   +m(26,86,"Please be informed that Adwoa's Kitchen will be open on 24th December from 9am to 4pm but we will close on 25th and 26th December and open again on 31st December from 9am to 3pm then close on 1st January and resume normal working hours on 2nd January 2027. We are sorry for any inconvenience caused. Thank you and Merry Christmas to all our customers!!!",17,'#1a3fbf',400,"width:348px;text-align:center;font-family:'Comic Relief';line-height:1.5")
   +m(20,440,'Management',14,'#333',700,"width:360px;text-align:center;font-family:'DejaVu Serif';font-style:italic"))
def a1f(): return box(DR, f'<div style="position:absolute;inset:0;background:{redbg}"></div>'+bokeh(3)+logo(CR)
   +m(24,66,'FESTIVE OPENING HOURS',12,GD,800,'letter-spacing:3px')+an(22,88,'CHRISTMAS',66,CR)+an(24,152,'HOURS',66,GD)
   +f'<div style="position:absolute;left:24px;right:24px;top:216px;padding:2px 18px;{glass}">{rows(CR,GD,None,14,8)}</div>'
   +baub(326,-18,78,'gold',4)+bar(GD,DR,WA+'Order on WhatsApp · 000 000 0000'))
a1=a1f()
# 2 closed days stand out (pills)
b2=box('#f2f2f2', m(24,26,'Holiday Hours',36,'#555',700,"font-family:'DejaVu Serif'")
   +f'<div style="position:absolute;left:24px;right:24px;top:96px;font-family:\'DejaVu Sans\';font-size:14px;color:#888;border:1px solid #bbb">'
   +''.join(f'<div style="display:flex;justify-content:space-between;padding:12px 12px;border-bottom:1px solid #ccc"><span>{d}</span><span>{h}</span></div>' for d,h in HRS)+'</div>'
   +m(24,410,"Adwoa's Kitchen, Labone",13,'#888',400,"font-family:'DejaVu Sans'")+m(24,432,'Tel: 000 000 0000',13,'#888',400,"font-family:'DejaVu Sans'"))
pill=f'background:{GD};color:{DG};font-weight:900;font-size:12px;letter-spacing:2px;padding:5px 12px;border-radius:20px'
a2=box(DG, f'<div style="position:absolute;inset:0;background:{grnbg}"></div>'+bokeh(7)+logo(CR)
   +m(24,66,'PLAN YOUR VISIT',12,GD,800,'letter-spacing:3px')+an(22,88,'HOLIDAY',66,CR)+an(24,152,'HOURS',66,GD)
   +f'<div style="position:absolute;left:24px;right:24px;top:222px">{rows(CR,CR,pill,14,7)}</div>'
   +baub(338,-14,62,'red',3)+bar(GD,DG,WA+'Questions? 000 000 0000'))
# 3 last order date (selection box)
b3=box('#fffbe0', m(20,30,'Christmas Trays Available',30,'#7a1fa2',900,"width:360px;text-align:center;font-family:'DejaVu Sans';line-height:1.15")
   +m(20,112,'Jollof, fried rice, chicken, salad and more',14,'#333',400,"width:360px;text-align:center;font-family:'DejaVu Sans'")
   +m(20,170,'&#9733; &#9733; &#9733;',60,'#0a0',400,"width:360px;text-align:center;font-family:'DejaVu Sans'")
   +m(20,300,'Order early!!',22,'#e00',700,"width:360px;text-align:center;font-family:'Comic Relief'")
   +m(20,360,"Adwoa's Kitchen · Labone",14,'#333',700,"width:360px;text-align:center;font-family:'DejaVu Sans'")
   +m(20,384,'Call 000 000 0000',14,'#1a3fbf',700,"width:360px;text-align:center;font-family:'DejaVu Sans'"))
H=lambda x,y: f'<span style="position:absolute;{x};{y};width:11px;height:11px;background:{CR};border:2px solid {GD}"></span>'
sel=(f'<div style="position:absolute;left:24px;top:150px;display:inline-block;border:2px solid {GD};padding:10px 14px 2px">'
     f'<span style="display:inline-block;font-family:AN;font-size:118px;line-height:.95;color:{CR}">22 DEC</span>'
     +H('left:-7px','top:-7px')+H('right:-7px','top:-7px')+H('left:-7px','bottom:-7px')+H('right:-7px','bottom:-7px')+'</div>')
a3=box(DR, f'<div style="position:absolute;inset:0;background:{redbg}"></div>'+bokeh(11)+logo(CR)
   +m(24,70,'CHRISTMAS TRAYS',12,GD,800,'letter-spacing:3px')+an(24,94,'ORDER BY',44,GD)+sel
   +m(24,316,'Jollof, fried rice, grilled chicken and salad for the whole family.',14,CR,600,'width:300px;line-height:1.45')
   +f'<div style="position:absolute;left:24px;top:390px;{pill}">COLLECT 24 DEC · LABONE</div>'
   +baub(320,-10,70,'green',4)+bar(GD,DR,WA+'Pre-order · 000 000 0000'))
# 4 warm greeting (giant word behind)
b4=box('#ffffff', m(24,28,'HOLIDAY HOURS',30,'#000',900,"font-family:'DejaVu Sans'")
   +f'<div style="position:absolute;left:24px;right:24px;top:84px;height:3px;background:#000"></div>'
   +''.join(m(24,110+i*36,f'{d}: {h}',16,'#222',400,"font-family:'DejaVu Sans'") for i,(d,h) in enumerate(HRS))
   +m(24,350,'For enquiries call 000 000 0000.',14,'#222',400,"font-family:'DejaVu Sans'")
   +m(24,372,'Management.',14,'#222',400,"font-family:'DejaVu Sans'"))
a4=box(DG, f'<div style="position:absolute;inset:0;background:{grnbg}"></div>'+bokeh(19)
   +an(40,40,'JOY',230,'rgba(255,246,234,.09)')+logo(CR)
   +m(24,74,'THANK YOU FOR 2026',12,GD,800,'letter-spacing:3px')+an(22,98,"SEASON'S",54,CR)+an(24,150,'GREETINGS',54,GD)
   +m(24,214,'Thank you for eating with us this year. Here is when we are open over the holidays.',13,CR,500,'width:330px;line-height:1.45')
   +f'<div style="position:absolute;left:24px;right:24px;top:276px;padding:0 16px;{glass}">{rows(CR,GD,f"color:{GD};font-weight:800;font-size:12px;letter-spacing:2px",12,6)}</div>'
   +baub(330,-16,76,'red',4)+bar(GD,DG,"With love from Adwoa's Kitchen, Labone"))
def deco(spots):
    return ''.join(baub(x,y,w,k,b,'z-index:4') for x,y,w,k,b in spots)
spec={"kicker":"DESIGN TIP 14","labels":["Typical","Ours"],
 "cover":{"l1":"Holiday hours,","l2":"made clear","text":"Customers need to know when you're open over the holidays. Here's how we design a festive notice they can read in seconds.",
   "visual":a1,"visual_back":b1,"deco":deco([(356,-30,76,'green',5),(350,560,54,'red',5)])},
 "tips":[
  {"title1":"We turn it into","title2":"a clear table","problem":"Most holiday notices are one long sentence, so customers give up reading.","fix":"We put every date on its own line, with its hours beside it.","before":b1,"after":a1,"before_note":"One long sentence.<br>Nobody reads it.","after_note":"Every date<br>at a glance.","deco":deco([(338,-6,96,'green',5),(-34,520,54,'green',5)])},
  {"title1":"We make closed","title2":"days stand out","problem":"When closed days look like open days, customers travel for nothing.","fix":"We mark closed days so they are the first thing people see.","before":b2,"after":a2,"before_note":"Closed days hide<br>in the list.","after_note":"Closed days<br>are seen first.","deco":deco([(338,-6,96,'red',5),(870,540,50,'red',5)])},
  {"title1":"We add the","title2":"last order date","problem":"Customers miss your Christmas specials because they don't know when to order by.","fix":"We make the cut-off date big and bold, so nobody leaves it too late.","before":b3,"after":a3,"before_note":"No date, so people<br>wait too long.","after_note":"The cut-off date<br>can't be missed.","deco":deco([(338,-6,96,'green',5),(-34,520,54,'green',5)])},
  {"title1":"We add a","title2":"warm thank-you","problem":"A notice with only facts feels cold at the warmest time of year.","fix":"We add a short festive message, so your notice also builds goodwill.","before":b4,"after":a4,"before_note":"Just the facts.<br>Feels cold.","after_note":"Clear hours and<br>a warm message.","deco":deco([(338,-6,96,'red',5),(870,540,50,'red',5)])}],
 "recap":{"l1":"What you get","l2":"from us","items":["Every date on its own line","Closed days that stand out","A clear last order date","A warm festive message","Made to read on a phone"],
   "deco":deco([(860,170,130,'green',5),(930,390,58,'red',5)])},
 "cta":{"l1":"Need your","l2":"holiday notice?","size":104,"text":"Send us your dates and we'll design a festive notice your customers can read in seconds.","gallery":[a1,a3,a4]}}
json.dump(spec,open('/home/claude/pdg-daily/spec.json','w'),indent=1)
print('ok')
