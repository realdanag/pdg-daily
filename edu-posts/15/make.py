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
def logo(col): return f'<div style="position:absolute;left:24px;top:22px;display:flex;align-items:center;gap:7px"><div style="width:22px;height:22px;border-radius:50%;border:2px solid {col};display:flex;align-items:center;justify-content:center;font-family:AN;font-size:11px;color:{col}">E</div><div style="font-family:AN;font-size:15px;letter-spacing:1px;color:{col}">ESI\'S BAKEHOUSE</div></div>'
WA='<span style="width:18px;height:18px;border-radius:50%;background:#25D366;display:inline-block"></span>'
WA='<span style="width:18px;height:18px;border-radius:50%;background:#25D366;display:inline-block"></span>'
def bar(bg,fg,txt): return f'<div style="position:absolute;left:0;right:0;bottom:0;height:44px;background:{bg};display:flex;align-items:center;justify-content:center;gap:8px;color:{fg};font-weight:800;font-size:13px">{txt}</div>'
glass='background:linear-gradient(160deg,rgba(255,255,255,.18),rgba(255,255,255,.06));border:1px solid rgba(255,255,255,.28);border-radius:14px;backdrop-filter:blur(8px);box-shadow:0 12px 26px rgba(0,0,0,.25)'
pill=f'background:{GD};color:{DR};font-weight:900;font-size:11px;letter-spacing:2px;padding:5px 12px;border-radius:20px'
def row(name,price,fg,pc,fs=13,last=False,lead=False):
    bd='' if last else 'border-bottom:1px solid rgba(255,255,255,.16);'
    mid=f'<span style="flex:1;margin:0 8px;border-bottom:2px dotted rgba(255,255,255,.35);transform:translateY(-3px)"></span>' if lead else '<span style="flex:1"></span>'
    return f'<div style="display:flex;align-items:center;padding:6px 0;{bd}font-size:{fs}px"><span style="color:{fg};font-weight:600">{name}</span>{mid}<span style="color:{pc};font-weight:800">{price}</span></div>'
# 1 sections (glass)
b1=box('#fff8e7', m(20,24,'~ Christmas Price List ~',28,'#c2185b',700,"width:360px;text-align:center;font-family:'Comic Relief'")
   +m(20,80,"Fruit cake small 150 / Cupcakes 12 pcs 120 / Meat pie x10 90 / Chin chin 1kg jar 70 / Fruit cake large 280 / Bofrot box 60 / Sausage rolls x10 80 / Red velvet cake 220 / Spring rolls 50 / Doughnuts 6 pcs 40 / Party Box 450 / Chocolate cake 200",16,'#333',400,"width:360px;text-align:center;font-family:'DejaVu Sans';line-height:1.9")
   +m(20,420,"Esi's Bakehouse, Dzorwulu. Call 000 000 0000",12,'#c2185b',700,"width:360px;text-align:center;font-family:'DejaVu Sans'"))
def sec(title,items,top):
    s=''.join(row(n,p,CR,GD,13,i==len(items)-1) for i,(n,p) in enumerate(items))
    return f'<div style="position:absolute;left:24px;right:24px;top:{top}px;padding:8px 16px 4px;{glass}"><div style="font-size:10px;letter-spacing:3px;font-weight:900;color:{GD};margin-bottom:2px">{title}</div>{s}</div>'
a1=box(DR, f'<div style="position:absolute;inset:0;background:{redbg}"></div>'+bokeh(5)+logo(CR)
   +m(24,62,'CHRISTMAS 2026',12,GD,800,'letter-spacing:3px')+an(22,82,'PRICE LIST',52,CR)
   +sec('CAKES',[('Fruit cake, small','GHS 150'),('Fruit cake, large','GHS 280'),('Red velvet cake','GHS 220')],140)
   +sec('PASTRIES',[('Meat pies, 10 pcs','GHS 90'),('Sausage rolls, 10 pcs','GHS 80')],268)
   +sec('SNACKS',[('Chin chin, 1kg jar','GHS 70'),('Bofrot, box of 20','GHS 60')],364)
   +baub(330,-16,70,'gold',4)+bar(GD,DR,WA+'Order on WhatsApp · 000 000 0000'))
# 2 prices in a column (giant word behind)
b2=box('#ffffff', m(24,26,'Our Christmas Treats',30,'#2e7d32',700,"font-family:'DejaVu Serif'")
   +m(24,90,"Our fruit cakes are 150 cedis for small and 280 for large. Meat pies cost 90 for 10 pieces while cupcakes are 120 for a box of 12. We also have chin chin at 70 a jar and bofrot at 60 for a box of 20. Sausage rolls are 80 for 10.",16,'#444',400,"width:352px;font-family:'DejaVu Sans';line-height:1.7")
   +m(24,400,"Esi's Bakehouse · Tel 000 000 0000",13,'#777',400,"font-family:'DejaVu Sans'"))
a2=box(DG, f'<div style="position:absolute;inset:0;background:{grnbg}"></div>'+bokeh(9)
   +an(14,318,'TREATS',118,'rgba(255,246,234,.10)')+logo(CR)
   +m(24,62,'CHRISTMAS TREATS',12,GD,800,'letter-spacing:3px')+an(22,82,'OUR PRICES',52,CR)
   +f'<div style="position:absolute;left:24px;right:24px;top:150px">'
   +''.join(row(n,p,CR,GD,15,i==5,True) for i,(n,p) in enumerate([('Fruit cake, small','GHS 150'),('Fruit cake, large','GHS 280'),('Cupcakes, box of 12','GHS 120'),('Meat pies, 10 pcs','GHS 90'),('Sausage rolls, 10 pcs','GHS 80'),('Chin chin, 1kg jar','GHS 70')]))+'</div>'
   +m(24,428,'Collect in Dzorwulu or get it delivered.',12,CR,500,'opacity:.8')
   +baub(334,-14,62,'red',3)+bar(GD,DG,WA+'Order on WhatsApp · 000 000 0000'))
# 3 best seller (selection box)
def plain(x,y,w,t,p):
    return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:110px;border:1px solid #bbb;background:#fff;text-align:center;font-family:\'DejaVu Sans\';color:#333"><div style="margin-top:22px;font-size:15px;font-weight:700">{t}</div><div style="margin-top:10px;font-size:14px">{p}</div></div>'
b3=box('#eef3fb', m(20,30,'CHRISTMAS PACKAGES',24,'#1565c0',900,"width:360px;text-align:center;font-family:'DejaVu Sans'")
   +m(20,74,'Choose any package below',14,'#555',400,"width:360px;text-align:center;font-family:'DejaVu Sans'")
   +plain(14,140,116,'Mini Box','GHS 180')+plain(142,140,116,'Party Box','GHS 450')+plain(270,140,116,'Big Box','GHS 650')
   +m(20,300,'All packages available till 24th December',14,'#1565c0',700,"width:360px;text-align:center;font-family:'DejaVu Sans'")
   +m(20,380,"Esi's Bakehouse · 000 000 0000",13,'#555',400,"width:360px;text-align:center;font-family:'DejaVu Sans'"))
H=lambda x,y: f'<span style="position:absolute;{x};{y};width:10px;height:10px;background:{CR};border:2px solid {GD}"></span>'
sel=(f'<div style="position:absolute;left:24px;top:172px;display:inline-block;border:2px solid {GD};padding:8px 12px 2px">'
     f'<span style="display:inline-block;font-family:AN;font-size:76px;line-height:.95;color:{CR}">GHS 450</span>'
     +H('left:-6px','top:-6px')+H('right:-6px','top:-6px')+H('left:-6px','bottom:-6px')+H('right:-6px','bottom:-6px')+'</div>')
def small(x,t,p): return f'<div style="position:absolute;left:{x}px;top:362px;width:166px;padding:10px 14px;{glass}"><div style="font-size:12px;font-weight:700;color:{CR}">{t}</div><div style="font-family:AN;font-size:24px;color:{GD};margin-top:2px">{p}</div></div>'
a3=box(DR, f'<div style="position:absolute;inset:0;background:{redbg}"></div>'+bokeh(13)+logo(CR)
   +f'<div style="position:absolute;left:24px;top:62px;{pill}">MOST POPULAR</div>'
   +an(24,98,'FAMILY PARTY BOX',40,CR)+m(24,140,'Fruit cake, 12 cupcakes and 10 meat pies',12,CR,600,'opacity:.85')+sel
   +m(24,290,'Feeds 10 to 15 guests.',14,GD,700)
   +small(24,'Mini Box','GHS 180')+small(210,'Big Box','GHS 650')
   +baub(324,-12,70,'green',4)+bar(GD,DR,WA+'Order on WhatsApp · 000 000 0000'))
# 4 what's included (pills)
b4=box('#ffffff', m(24,30,'PACKAGES',34,'#000',900,"font-family:'DejaVu Sans'")
   +f'<div style="position:absolute;left:24px;right:24px;top:84px;height:3px;background:#000"></div>'
   +''.join(m(24,120+i*56,f'{t} ........ {p}',20,'#222',400,"font-family:'DejaVu Sans'") for i,(t,p) in enumerate([('Package A','180'),('Package B','450'),('Package C','650')]))
   +m(24,330,'Call to order: 000 000 0000',14,'#222',400,"font-family:'DejaVu Sans'"))
tag=lambda t: f'<span style="display:inline-block;margin:0 6px 7px 0;padding:5px 11px;border-radius:20px;border:1px solid rgba(255,246,234,.45);background:rgba(255,255,255,.08);color:{CR};font-size:11px;font-weight:700">{t}</span>'
def pkg(top,name,price,items,hl=False):
    st=f'background:linear-gradient(160deg,rgba(243,201,105,.30),rgba(243,201,105,.10));border:1.5px solid {GD};border-radius:14px' if hl else glass
    return (f'<div style="position:absolute;left:24px;right:24px;top:{top}px;padding:10px 14px 4px;{st}">'
            f'<div style="display:flex;justify-content:space-between;align-items:baseline;margin-bottom:7px"><span style="font-family:AN;font-size:22px;color:{CR}">{name}</span><span style="font-family:AN;font-size:22px;color:{GD}">{price}</span></div>'
            +''.join(tag(i) for i in items)+'</div>')
a4=box(DG, f'<div style="position:absolute;inset:0;background:{grnbg}"></div>'+bokeh(21)+logo(CR)
   +m(24,62,"WHAT'S INSIDE",12,GD,800,'letter-spacing:3px')+an(22,82,'CHRISTMAS BOXES',44,CR)
   +pkg(134,'MINI BOX','GHS 180',['Small fruit cake','6 cupcakes','Chin chin jar'])
   +pkg(234,'PARTY BOX','GHS 450',['Large fruit cake','12 cupcakes','10 meat pies'],True)
   +pkg(334,'BIG BOX','GHS 650',['2 fruit cakes','24 cupcakes','20 meat pies'])
   +baub(334,-14,62,'red',3)+bar(GD,DG,WA+'Order on WhatsApp · 000 000 0000'))
def deco(spots): return ''.join(baub(x,y,w,k,b,'z-index:4') for x,y,w,k,b in spots)
spec={"kicker":"DESIGN TIP 15","labels":["Typical","Ours"],"start":"navy",
 "cover":{"l1":"Price lists","l2":"that sell","text":"Over the holidays, customers decide in seconds. Here's how we design a festive price list that makes choosing easy.",
   "visual":a1,"visual_back":b1,"deco":deco([(356,-30,76,'green',5),(350,560,54,'gold',5)])},
 "tips":[
  {"title1":"We sort it into","title2":"clear sections","problem":"Most price lists are one long jumble, so customers can't find what they want.","fix":"We group items under clear headings, so people find things fast.","before":b1,"after":a1,"before_note":"One long jumble.<br>Hard to scan.","after_note":"Clear sections,<br>easy to scan.","deco":deco([(338,-6,96,'red',5),(-34,520,54,'green',5)])},
  {"title1":"We line up","title2":"every price","problem":"When prices hide inside sentences, customers have to hunt for them.","fix":"We put every price in one neat column, so they are easy to compare.","before":b2,"after":a2,"before_note":"Prices hidden<br>in sentences.","after_note":"Every price<br>in one column.","deco":deco([(338,-6,96,'green',5),(870,540,50,'gold',5)])},
  {"title1":"We spotlight","title2":"one best seller","problem":"When every option looks the same, customers take longer to decide.","fix":"We make one package the star, so the easy choice is obvious.","before":b3,"after":a3,"before_note":"All look the same.<br>Hard to choose.","after_note":"The best choice<br>stands out.","deco":deco([(338,-6,96,'red',5),(-34,520,54,'green',5)])},
  {"title1":"We show what's","title2":"in each box","problem":"A package name and a price alone leave customers with questions.","fix":"We list what is inside each package, so customers can order without calling.","before":b4,"after":a4,"before_note":"Package A, B, C.<br>But what's inside?","after_note":"Every item<br>listed clearly.","deco":deco([(338,-6,96,'green',5),(870,540,50,'gold',5)])}],
 "recap":{"l1":"What you get","l2":"from us","items":["Items in clear sections","Prices in one neat column","One best seller in the spotlight","What's inside every package","Made to read on a phone"],
   "deco":deco([(860,170,130,'green',5),(930,390,58,'red',5)])},
 "cta":{"l1":"Need a festive","l2":"price list?","size":104,"text":"Send us your items and prices, and we'll design a festive price list that helps customers choose fast.","gallery":[a1,a3,a4]}}
json.dump(spec,open('/home/claude/pdg-daily/spec.json','w'),indent=1)
print('ok')
