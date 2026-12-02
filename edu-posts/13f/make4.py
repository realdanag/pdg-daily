import json
I='file:///home/claude/posts/dec/img/'; FN='file:///home/claude/pdg-daily/fonts/'
FF=f'<style>@font-face{{font-family:AN;src:url({FN}anton-latin-400-normal.woff2)}}</style>'
W='width:400px;height:500px;position:relative;overflow:hidden;font-family:M'
RED='#c8102e'; GRN='#0b6b3a'; CR='#fff6ea'; GD='#f3c969'; BR='#4a2412'
def box(bg,inner): return f'<div style="{W};background:{bg}">{FF}{inner}</div>'
def ab(x): return f'<div style="position:absolute;{x}">'
def an(x,y,txt,sz,col,extra=''): return f'<div style="position:absolute;left:{x}px;top:{y}px;font-family:AN;font-size:{sz}px;line-height:.9;color:{col};{extra}">{txt}</div>'
def m(x,y,txt,sz,col,w=700,extra=''): return f'<div style="position:absolute;left:{x}px;top:{y}px;font-weight:{w};font-size:{sz}px;line-height:1.2;color:{col};{extra}">{txt}</div>'
def cake(x,y,w,sh='rgba(40,0,8,.55)'): return f'<img src="{I}cake_cut.png" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;filter:drop-shadow(0 16px 20px {sh})">'
def bokeh(op=.5): return f'<img src="{I}treebg.jpg" style="position:absolute;inset:0;width:400px;height:500px;object-fit:cover;opacity:{op}">'
def baub(x,y,w,b=3): return f'<img src="{I}baubles_2.png" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;filter:blur({b}px)">'
logo=lambda col: f'<div style="position:absolute;left:24px;top:22px;display:flex;align-items:center;gap:7px"><div style="width:22px;height:22px;border-radius:50%;border:2px solid {col};display:flex;align-items:center;justify-content:center;font-family:AN;font-size:11px;color:{col}">A</div><div style="font-family:AN;font-size:15px;letter-spacing:1px;color:{col}">AMA\'S BAKERY</div></div>'
bar=lambda bg,fg,txt: f'<div style="position:absolute;left:0;right:0;bottom:0;height:44px;background:{bg};display:flex;align-items:center;justify-content:center;gap:8px;color:{fg};font-weight:800;font-size:13px">{txt}</div>'
WA='<span style="width:18px;height:18px;border-radius:50%;background:#25D366;display:inline-block"></span>'
redbg=f'linear-gradient(160deg,#d3122f 0%,#9e0a20 55%,#4d0410 100%)'; grnbg=f'linear-gradient(160deg,#0f8a47 0%,#0b6b3a 50%,#03311a 100%)'
ovR='<div style="position:absolute;inset:0;background:linear-gradient(170deg,rgba(211,18,47,.78) 0%,rgba(158,10,32,.55) 45%,rgba(77,4,16,.82) 100%)"></div>'
ovG='<div style="position:absolute;inset:0;background:linear-gradient(170deg,rgba(15,138,71,.8) 0%,rgba(11,107,58,.55) 45%,rgba(3,49,26,.85) 100%)"></div>'
# 1 lead with offer
b1=box(CR, f'<div style="position:absolute;left:24px;top:26px;width:62px;height:62px;border-radius:50%;border:3px solid {BR};display:flex;align-items:center;justify-content:center;font-family:AN;font-size:30px;color:{BR}">A</div>'+m(100,26,"Ama's<br>Bakery",44,BR,900,'letter-spacing:-2px;line-height:.95')+m(24,118,'Fresh cakes, pastries and bread since 2015',12,BR,600)+cake(70,150,260,'rgba(0,0,0,.2)')+m(24,408,'Christmas promo: 20% off all cakes this season',11,BR,600)+m(24,428,'Osu, Accra · Open daily 8am to 8pm',11,BR,600)+m(24,448,'Call 000 000 0000',11,BR,600))
a1=box('#4d0410', bokeh(1)+ovR+logo(CR)+m(24,70,'CHRISTMAS SPECIAL',12,GD,800,'letter-spacing:3px')+an(20,92,'20%',150,CR)+an(24,228,'OFF ALL CAKES',30,GD,'letter-spacing:1px')+baub(330,-14,80,4)+baub(14,330,46,3)+cake(140,250,250)+bar(GD,BR,WA+'Order on WhatsApp · 000 000 0000'))
# 2 deadline
b2=box('#fff', m(24,30,'Christmas<br>cake sale',44,BR,900,'letter-spacing:-1px')+m(24,140,"Our famous fruit cakes and sponge cakes are back for the season.",12,BR,600,'width:340px')+cake(70,180,260,'rgba(0,0,0,.2)')+m(24,438,"Ama's Bakery, Osu",12,BR,700)+m(24,456,'Order now · 000 000 0000',12,BR,700))
a2=box('#03311a', bokeh(1)+ovG+logo(CR)+an(24,62,'CHRISTMAS',56,CR)+an(24,114,'CAKE SALE',56,GD)+baub(312,-22,96,4)+baub(330,300,44,3)+cake(120,175,260)+f'<div style="position:absolute;left:22px;top:330px;transform:rotate(-6deg);background:{RED};color:{CR};padding:10px 14px;border-radius:8px;box-shadow:0 8px 18px rgba(0,0,0,.35)"><div style="font-family:AN;font-size:26px;line-height:1">ENDS DEC 24</div><div style="font-weight:700;font-size:10px;margin-top:4px">Only 50 cakes left</div></div>'+bar(GD,'#03311a',WA+'Pre-order · 000 000 0000'))
# 3 festive touch
b3=box('#fff', m(24,30,'20% off<br>cakes',48,'#333',900)+m(24,150,'All sizes. Pick up or delivery.',12,'#333',600)+cake(70,180,260,'rgba(0,0,0,.2)')+m(24,440,"Ama's Bakery · Osu",12,'#333',700)+m(24,458,'000 000 0000',12,'#333',700))
a3=box('#4d0410', bokeh(1)+ovR+baub(300,10,90,4)+baub(-25,330,70,3)+logo(CR)+m(24,66,'MERRY CHRISTMAS',12,GD,800,'letter-spacing:3px')+an(22,88,'20% OFF',72,CR)+an(24,160,'FESTIVE CAKES',28,GD)+cake(80,215,250)+bar(GD,BR,WA+'000 000 0000'))
# 4 one way to buy
b4=box(CR, m(24,30,'Christmas<br>cakes',40,BR,900)+m(24,130,'Order yours today',13,BR,600)+cake(178,96,206,'rgba(0,0,0,.2)')+m(24,320,'Call 0244 000 000 / 0201 000 000<br>WhatsApp 0559 000 000<br>DM us on IG, TikTok, Facebook<br>Visit us in Osu or order online<br>Email: orders@amasbakery<br>Or call our second branch 0277 000 000',12,BR,600,'line-height:1.55'))
a4=box('#03311a', bokeh(1)+ovG+logo(CR)+an(24,62,'CHRISTMAS',52,CR)+an(24,110,'CAKES',52,GD)+baub(318,-20,92,4)+baub(40,250,48,3)+cake(150,120,240)+f'<div style="position:absolute;left:24px;right:24px;top:372px;background:{GD};border-radius:14px;padding:14px;display:flex;align-items:center;gap:12px;box-shadow:0 10px 22px rgba(0,0,0,.35)"><span style="width:40px;height:40px;border-radius:50%;background:#25D366;flex:none"></span><div><div style="font-weight:800;font-size:12px;color:#03311a">ORDER ON WHATSAPP</div><div style="font-family:AN;font-size:28px;color:#03311a;line-height:1">000 000 0000</div></div></div>')
PH=lambda x,y,w,h,bd='#fff': f'<img src="{I}cake.jpg" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;object-fit:cover;border:4px solid {bd}">'
def t(x,y,txt,sz,col,fam='DejaVu Sans',w=700,extra=''): return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{400-2*x}px;text-align:center;font-family:\'{fam}\';font-weight:{w};font-size:{sz}px;line-height:1.1;color:{col};{extra}">{txt}</div>'
OUT=lambda c,w=2: f'-webkit-text-stroke:{w}px {c};paint-order:stroke fill;'
b1='<div style="'+W+';background:radial-gradient(circle at 50% 40%,#fff35a,#ffb000 70%,#ff7a00)">'+t(10,22,"AMA'S<br>BAKERY",58,'#e0001b','DejaVu Serif',900,OUT('#fff',3)+'text-shadow:3px 4px 0 #000')+t(10,160,'&#9733; Sweet &amp; Delicious &#9733;',16,'#6a00a8','DejaVu Serif',700,'font-style:italic')+PH(95,190,210,170)+t(14,372,'We bake all kinds of cakes, bread, meat pie, doughnuts and pastries',12,'#222','DejaVu Sans',600)+t(14,410,'Christmas promo 20% off',13,'#c00','DejaVu Sans',700)+t(14,440,'Call: 000 000 0000',15,'#0033cc','DejaVu Sans',800)+'</div>'
b2='<div style="'+W+';background:linear-gradient(180deg,#7b1fa2,#e91e63)">'+t(10,24,'CHRISTMAS<br>CAKE SALE!!!',40,'#ffeb3b','FreeSans',900,OUT('#000',2)+'text-shadow:0 0 10px #fff')+PH(70,140,260,200,'#ffeb3b')+t(14,356,'Order your Christmas cake now',17,'#fff','DejaVu Serif',700,'font-style:italic')+t(14,390,'Fruit cake &bull; Sponge cake &bull; Red velvet',12,'#fff','DejaVu Sans',600)+t(14,420,"AMA'S BAKERY, OSU",15,'#ffeb3b','DejaVu Sans',800)+t(14,446,'Call: 000 000 0000',15,'#fff','DejaVu Sans',800)+'</div>'
b3='<div style="'+W+';background:#1e5bd8">'+t(10,26,'20% OFF',62,'#ffd400','DejaVu Sans',900,'text-shadow:3px 3px 0 #0a2a6b')+t(10,98,'ALL CAKES',30,'#fff','DejaVu Sans',800)+PH(70,148,260,200)+t(14,366,'Birthday &bull; Wedding &bull; Any occasion',13,'#fff','DejaVu Sans',600)+t(14,400,"Ama's Bakery",22,'#ffd400','DejaVu Serif',700,'font-style:italic')+t(14,440,'Call/WhatsApp: 000 000 0000',14,'#fff','DejaVu Sans',800)+'</div>'
dotc=lambda c: f'<span style="display:inline-block;width:11px;height:11px;border-radius:50%;background:{c};margin-right:6px;vertical-align:middle"></span>'
b4='<div style="'+W+';background:linear-gradient(180deg,#ff9800,#f4511e)">'+t(6,24,'CHRISTMAS CAKES',27,'#fff','DejaVu Serif',900,OUT('#7a1a00',2)+'text-shadow:2px 3px 0 #000')+PH(110,70,180,140)+'<div style="position:absolute;left:24px;right:24px;top:222px;font-family:DejaVu Sans;font-weight:700;font-size:12.5px;line-height:1.75;color:#fff">'+dotc('#2196f3')+'Call: 0244 000 000 / 0201 000 000<br>'+dotc('#25D366')+'WhatsApp: 0559 000 000<br>'+dotc('#e1306c')+'Instagram: @amas_bakery_official<br>'+dotc('#000')+'TikTok: @amasbakery1<br>'+dotc('#1877f2')+'Facebook: Ama Bakery Osu<br>'+dotc('#ffeb3b')+'Email: orders@amasbakery.com<br>'+dotc('#fff')+'Visit us: Osu, near the big mango tree<br>'+dotc('#9c27b0')+'Branch 2: 0277 000 000</div>'+'</div>'
spec=json.load(open('spec.json'))
B=lambda col,css,bl=4,w=130: f'<img src="{I}bauble_{col}.png" style="position:absolute;{css};width:{w}px;filter:blur({bl}px)">'
spec['cover']['deco']=''
for t,col in zip(spec['tips'],['green','red','red','green']): t['deco']=''
spec['recap']['deco']=f'<img src="{I}cake_cut.png" style="position:absolute;right:34px;bottom:84px;width:300px;z-index:2;filter:drop-shadow(0 22px 26px rgba(30,0,6,.55))">'
spec['cta']['gallery']=[a1,a2,a3]; spec['cta']['size']=96
spec['cover']['visual']=a1; spec['cover']['visual_back']=b1
for tt,(b,a) in zip(spec['tips'],[(b1,a1),(b2,a2),(b3,a3),(b4,a4)]): tt['before']=b; tt['after']=a
json.dump(spec,open('spec.json','w'),indent=1)
