import json
W='width:400px;height:500px;position:relative;overflow:hidden;font-family:M'
def box(bg,inner): return f'<div style="{W};background:{bg}">{inner}</div>'
def t(x,y,txt,sz,col,w=900,extra=''): return f'<div style="position:absolute;left:{x}px;top:{y}px;color:{col};font-weight:{w};font-size:{sz}px;line-height:1;letter-spacing:-1px;{extra}">{txt}</div>'
CAKE='<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px"><div style="position:absolute;left:0;right:0;bottom:0;height:62%;border-radius:10px;background:linear-gradient(180deg,#f3d7b6,#c98a52)"></div><div style="position:absolute;left:-4%;right:-4%;bottom:58%;height:16%;border-radius:20px;background:#fff8ef"></div><div style="position:absolute;left:44%;width:12%;bottom:74%;height:16%;border-radius:50%;background:#d61f35"></div></div>'
def cake(x,y,w,h): return CAKE.format(x=x,y=y,w=w,h=h)
RED='#c8102e'; GRN='#0b6b3a'; CR='#fff6ea'; BR='#5a2d14'
logo_big=t(40,50,"Ama's<br>Bakery",64,BR,900)
# tip1 offer first
b1=box(CR, logo_big+cake(120,230,160,140)+t(40,420,'Christmas promo, 20% off cakes',13,BR,600))
a1=box(f'linear-gradient(160deg,{RED},#7a0a1b)', t(28,26,"Ama's Bakery",13,CR,800)+t(28,66,'20%',120,CR,900,'letter-spacing:-6px')+t(28,186,'OFF ALL CAKES',26,'#ffd36b',900)+cake(210,300,160,150)+t(28,430,'This Christmas',14,CR,600))
# tip2 deadline
b2=box(CR, t(30,40,'Christmas<br>cake sale',40,BR)+cake(110,190,180,160)+t(30,400,'Order now',16,BR,700))
a2=box(f'linear-gradient(160deg,{GRN},#04301a)', t(30,36,'Christmas<br>cake sale',40,CR)+cake(170,170,190,170)+f'<div style="position:absolute;left:30px;top:380px;background:#ffd36b;color:{GRN};font-weight:900;font-size:22px;padding:10px 16px;border-radius:10px">ENDS DEC 24</div>'+t(30,446,'Only 50 cakes left',14,CR,700))
# tip3 festive touch
b3=box('#ffffff', t(30,40,'20% off<br>cakes',44,'#333')+cake(110,200,180,160)+t(30,420,"Ama's Bakery",14,'#333',700))
orn=''.join(f'<div style="position:absolute;left:{x}px;top:{y}px;width:{s}px;height:{s}px;border-radius:50%;background:radial-gradient(circle at 35% 35%,#ffe9a8,#d9a21b 60%,#8a5a00);filter:blur({bl}px)"></div>' for x,y,s,bl in [(300,20,70,2),(-20,300,60,3),(330,380,50,0)])
a3=box(f'linear-gradient(160deg,{RED},#7a0a1b)', orn+t(30,40,'20% off<br>cakes',44,CR)+'<div style="position:absolute;left:30px;top:150px;width:80px;height:4px;background:#ffd36b"></div>'+cake(110,200,180,160)+t(30,420,"Ama's Bakery",14,'#ffd36b',800))
# tip4 one way to buy
b4=box(CR, t(30,36,'Christmas<br>cakes',38,BR)+cake(200,120,170,150)+t(30,320,'Call 0244 000 000 · 0201 000 000<br>WhatsApp 0559 000 000 · DM us<br>Visit Osu · Order online<br>Email ama@...',11,BR,600,'line-height:1.5'))
a4=box(f'linear-gradient(160deg,{GRN},#04301a)', t(30,36,'Christmas<br>cakes',38,CR)+cake(200,120,170,150)+f'<div style="position:absolute;left:30px;right:30px;top:360px;background:#ffd36b;color:{GRN};font-weight:900;font-size:20px;padding:16px;border-radius:14px;text-align:center">WhatsApp to order<br><span style="font-size:24px">000 000 0000</span></div>')
spec={"kicker":"DESIGN TIP 13",
 "cover":{"l1":"Make your offer","l2":"hard to miss","text":"Christmas is when customers are ready to buy. Here's how to make your festive sale flyer actually sell.","visual":a1,"visual_back":b1},
 "tips":[
  {"title1":"Lead with","title2":"the offer","problem":"A big logo and a tiny discount means people scroll past the deal.","fix":"Make the offer the biggest thing on the flyer.","before":b1,"after":a1,"before_note":"Logo shouts,<br>offer whispers.","after_note":"The deal is seen<br>in one second."},
  {"title1":"Give it","title2":"a deadline","problem":"Without an end date, people think they can buy any time.","fix":"Add an end date or a limited quantity.","before":b2,"after":a2,"before_note":"No reason<br>to act now.","after_note":"Urgency makes<br>people move."},
  {"title1":"Dress it","title2":"for the season","problem":"A plain flyer gets lost among everyone's festive posts.","fix":"Add Christmas colours and touches, but keep your brand.","before":b3,"after":a3,"before_note":"Could be<br>any month.","after_note":"Feels like<br>Christmas."},
  {"title1":"One clear","title2":"way to buy","problem":"Five numbers and four platforms leave people confused.","fix":"Pick one main way to order and make it big.","before":b4,"after":a4,"before_note":"Too many<br>choices.","after_note":"One tap<br>to order."}],
 "recap":{"l1":"A festive offer","l2":"that sells","items":["The offer is the biggest text","A clear end date","Christmas colours, your brand","One way to order","Check it on your phone"]},
 "cta":{"l1":"Need a Christmas","l2":"sale flyer?","text":"Tell us your offer and we'll design visuals that get people buying this season."}}
json.dump(spec,open('spec.json','w'),indent=1)
