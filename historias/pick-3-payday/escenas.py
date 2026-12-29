"""Pick One #3: préstamo rápido de 300 $ a dos semanas, 15 $ por cada 100 $ (ejemplo de la CFPB, EE. UU.)."""
from atrezo import *
P0,POR100,VEZ=300,15,7
CUOTA=P0*POR100//100;PAGADO=CUOTA*VEZ;TAE=CUOTA/P0*365/14*100
assert CUOTA==45 and P0+CUOTA==345 and PAGADO==315 and 388<TAE<396
def guitarra(c,x,y,s=1,a=0,col=CORAL):
    en(c,x,y,s,a);rr(c,-20,-520,40,300,8);path_fs(c,MAD,11);rr(c,-36,-600,72,96,14);path_fs(c,MAD2,11)
    for q in(-1,1):
        for w in(-580,-550,-520): c.arc(q*46,w,10,0,7);path_fs(c,GRIS,6)
    c.move_to(0,-265);c.curve_to(150,-290,130,-170,95,-140);c.curve_to(200,-90,170,40,0,40);c.curve_to(-170,40,-200,-90,-95,-140);c.curve_to(-130,-170,-150,-290,0,-265);c.close_path();path_fs(c,col,14)
    c.arc(0,-130,42,0,7);path_fs(c,NOCHE,9);rr(c,-52,-50,104,24,8);path_fs(c,MAD2,8);c.set_source_rgb(*WHITE);c.set_line_width(4);[ (c.move_to(q,-500),c.line_to(q,-45)) for q in(-9,0,9)];c.stroke();c.restore()
def tiendap(c,x,y,s=1):
    en(c,x,y,s);c.rectangle(-230,-460,460,460);path_fs(c,BUT,15);rr(c,-260,-560,520,120,18);path_fs(c,RED,14);txt(c,"PAYDAY CASH",0,-478,66,WHITE);rr(c,-190,-370,210,180,12);path_fs(c,SKY,11);txt(c,"$$$",-85,-255,84,VER);rr(c,60,-330,130,330,10);path_fs(c,MAD,12);c.restore()
def mitad(c):
    c.rectangle(0,0,540,H);c.set_source_rgb(*CORAL);c.fill();c.rectangle(540,0,540,H);c.set_source_rgb(*SKY);c.fill();c.rectangle(0,1500,W,420);c.set_source_rgba(*INK,.14);c.fill();c.rectangle(532,0,16,H);c.set_source_rgb(*INK);c.fill()
@es_("dos")
def _(c,p,t):
    mitad(c);g,h=p.get("g",0),p.get("h",0);tiendap(c,255,1090,.88);guitarra(c,790,1105,.82,.12+math.sin(t*2)*.03)
    if g or p["_quien"]=="D": letrero(c,"FOR SALE",800,1130,64,WHITE,RED,-.06,pop((p.t-.4)/.25) if p.t>.4 else 0)
    coin(c,"N",265,1560,.92,t,(.5,-.4) if h else (.1,-.7),"happy" if h and p.boca("K")<.05 else "flat",(-205,-120),(205,-120+math.sin(t*9)*12),talk=p.boca("K"));coin(c,"D",810,1560,1.1,t,(-.5,-.4),"smug",(-160,-40),None,talk=p.boca("D"))
    if not g and not h and p.t<2.0: letrero(c,f"need ${P0}",540,1035,68,WHITE,INK,0,pop((p.t+.15)/.25))
@es_("calendario")
def _(c,p,t):
    bg(c,MINT,t);en(c,650,900,1,.03);rr(c,-300,-290,600,580,30);path_fs(c,WHITE,15);rr(c,-300,-290,600,120,30);path_fs(c,RED,14);txt(c,"14 DAYS",0,-205,76,WHITE);d=int(cl(p.t/1.1)*14)
    for i in range(14):
        x,y=-246+(i%7)*82,-90+(i//7)*92;rr(c,x-32,y-34,64,68,10);path_fs(c,GRIS,6)
        if i<d: c.set_source_rgb(*RED);c.set_line_width(11);c.set_line_cap(1);c.move_to(x-18,y-18);c.line_to(x+18,y+18);c.move_to(x+18,y-18);c.line_to(x-18,y+18);c.stroke()
    c.restore();letrero(c,f"owes ${P0+CUOTA}",710,1085,92,BUT,INK,-.04,pop((p.t-1.8)/.25) if p.t>1.8 else 0)
    coin(c,"N",205,1500,.88,t,(.7,-.5),"panic" if p.t>1.8 else "flat",(-215,40),(215,-60));coin(c,"D",880,1500,.95,t,(-.7,-.4),"smug")
@es_("nada")
def _(c,p,t):
    bg(c,BUT,t);[billete(c,800,900+i*120,.8,-.1+i*.1,1,q) for i,q in enumerate(("$20","$20","$5"))];coin(c,"N",400,1500,1.55,t,(.5,-.4),"happy" if p.boca("K")<.05 else "flat",(-250,-40),(250,-90),talk=p.boca("K"))
@es_("tasa")
def _(c,p,t):
    bg(c,NOCHE,t);u=ez((p.t-.2)/1.1);c.set_source_rgb(*WHITE);c.set_line_width(12);c.move_to(130,1240);c.line_to(960,1240);c.stroke()
    for x,l,v,col in((300,"credit card*",22.36,SKY),(720,"payday loan",TAE,RED)):
        h=560*v/TAE*u;c.rectangle(x-110,1240-h,220,h+1);path_fs(c,col,13);txt(c,f"{v*u:.0f}%",x,1240-h-26,96,WHITE,20,INK);txt(c,l,x,1305,50,WHITE)
    txt(c,"a year  ·  *US average",540,1375,44,hx("B9C2F0"));coin(c,"N",150,1640,.55,t,(.6,-.9),"panic");coin(c,"D",900,1640,.85,t,(-.5,-.9),"smug",talk=p.boca("D"))
@es_("rueda")
def _(c,p,t):
    n=p["b"];bg(c,(CORAL,CORAL,NAR,ROSA)[n],t);cx,cy,R=540,960,300;rt=(p.t if n>1 else max(0,p.t-2.0))*(3+n*1.5)
    c.arc(cx,cy,R,0,7);path_fs(c,None,46);c.arc(cx,cy,R,0,7);path_fs(c,None,24,GRIS)
    for i in range(8): a=i*math.pi/4+rt;c.set_source_rgb(*INK);c.set_line_width(16);c.move_to(cx,cy);c.line_to(cx+math.cos(a)*R,cy+math.sin(a)*R);c.stroke()
    coin(c,"N",cx,cy+R-20,.72,t,(.8,.1),"panic" if n>1 or p.t>2 else "flat",(-200,-60+math.sin(rt*4)*50),(200,-60-math.sin(rt*4)*50),talk=p.boca("K"))
    c.move_to(cx-60,cy+R);c.line_to(cx-190,1500);c.move_to(cx+60,cy+R);c.line_to(cx+190,1500);c.set_source_rgb(*INK);c.set_line_width(34);c.stroke()
    on=n>1 and p.t>.3 or n==1 and p.t>2.1
    letrero(c,f"-${CUOTA}",840,1330,104,WHITE,RED,.08,1 if on else 0);letrero(c,f"x{n if on else n-1}",240,1330,104,BUT,INK,-.08,1 if on or n>1 else 0)
    coin(c,"D",930,1710,.75,t,(-.5,-.9),"flat")
@es_("total")
def _(c,p,t):
    bg(c,SKY,t);k=int(cl(p.t/1.1)*VEZ)
    for i in range(k): billete(c,190+(i%4)*200+(i//4)*100,690+(i//4)*150,.62,(-.05,.05)[i%2],1,f"${CUOTA}")
    if p.t>1.5: letrero(c,f"${PAGADO} paid",540,1030,132,WHITE,VER,-.03,pop((p.t-1.5)/.25))
    coin(c,"N",280,1560,.85,t,(.4,-.9),"flat",(-200,-40),(200,-40));coin(c,"D",790,1560,1.25,t,(-.4,-.8),"smug",(-170,-110),None,talk=p.boca("D"))
@es_("hecho")
def _(c,p,t): bg(c,MINT,t);coin(c,"N",540,1500,1.75,t,(0,0),"happy" if p.boca("K")<.05 else "flat",(-250,-150),(250,-150),talk=p.boca("K"))
@es_("debes")
def _(c,p,t):
    c.set_source_rgb(*NOCHE);c.paint();c.rectangle(0,1500,W,420);c.set_source_rgba(0,0,0,.3);c.fill();q=cl((p.t-.65)/.22);y=-300+q*q*1130
    coin(c,"N",300,1500,1.05,t,(.5,-.9),"panic",(-220,-190),(220,-190));coin(c,"D",830,1500,1.25,t,(-.5,-.3),"flat",talk=p.boca("D"));c.arc(300,y,170,0,7);path_fs(c,hx("5B6285"),16);txt(c,f"${P0}",300,y+36,110,WHITE);c.set_source_rgb(*GRIS);c.set_line_width(14);c.move_to(300,y-175);c.line_to(300,-10);c.stroke()
@es_("cadena")
def _(c,p,t):
    bg(c,UVA,t)
    for i in range(VEZ):
        if p.t<.3+i*.33: continue
        k=pop((p.t-.3-i*.33)/.2);x,y=205+(i%4)*224+(i//4)*122,790+(i//4)*250;c.save();c.translate(x,y);c.scale(k,k);rr(c,-135,-62,270,124,62);path_fs(c,None,44);rr(c,-135,-62,270,124,62);path_fs(c,None,22,BUT if i<6 else RED);txt(c,str(i+1),0,32,88,WHITE);c.restore()
    letrero(c,"over 60%  ·  CFPB, 2014",540,1210,58,WHITE,INK,0,pop((p.t-2.0)/.25) if p.t>2 else 0);coin(c,"N",280,1600,.65,t,(.4,-.9),"panic",(-200,-100),(200,-100));coin(c,"D",800,1600,.9,t,(-.4,-.9),"flat")
@es_("guitarra")
def _(c,p,t):
    bg(c,ROSA,t);d=p.get("d",0);rr(c,120,1330,300,40,10);path_fs(c,MAD,11);c.save();rr(c,170,690,200,640,40);c.set_source_rgba(*INK,.14);c.fill_preserve();c.set_source_rgba(*INK,.45);c.set_line_width(9);c.set_dash([26,20]);c.stroke();c.restore();txt(c,"?",270,1080,180,WHITE)
    coin(c,"N",500,1500,1.1,t,(.7,0) if d else (.1,.7),"flat" if not d else "panic",(-215,90),(215,90),talk=p.boca("K"));coin(c,"D",860,1500,1.2,t,(-.3,-.3),"smug",(-160,40),(165,-90),talk=p.boca("D"))
    if d: billete(c,930,980,.7,.15,1,"$300")
@es_("mini")
def _(c,p,t):
    bg(c,NOCHE,0);coin(c,"N",350,1780,1.35,1.3,(.1,-1),"panic",(-230,-215),(230,-215));c.arc(350,1010,205,0,7);path_fs(c,hx("5B6285"),18);txt(c,"$300",350,1050,130,WHITE);coin(c,"D",850,1780,1.3,1.3,(-.5,-.6),"smug");guitarra(c,850,1300,.85,.12)
