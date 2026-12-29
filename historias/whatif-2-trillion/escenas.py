"""What If #2: el billete de 100 billones (100 trillion) de Zimbabue. Billete dibujado de forma genérica, sin copiar el real."""
from atrezo import *
N100=100*10**12;TIPO=250*10**12;CENT=N100/TIPO*100;PIDE=129
assert CENT==40 and str(N100).count("0")==14
def nota(c,x,y,s=1,a=0,tx="100 TRILLION",ceros=None):
    en(c,x,y,s,a);rr(c,-420,-190,840,380,26);path_fs(c,hx("A9D8B8"),15);rr(c,-390,-160,780,320,16);path_fs(c,None,7,VER);c.arc(-270,-10,88,0,7);path_fs(c,WHITE,9)
    c.save();c.translate(-270,45);c.scale(1,.8)
    for q,w,z in((0,0,46),(-6,-46,36),(4,-84,27)): c.arc(q,w,z,0,7);path_fs(c,hx("9AA3B5"),8)
    c.restore();txt(c,tx if ceros is None else ceros,105,20 if ceros is None else 14,74 if ceros is None else min(74,880/max(1,len(ceros))),INK);txt(c,"DOLLARS",105,100,56,VER);txt(c,"ZIMBABWE",105,-90,46,VER);c.restore()
def autobus(c,x,y,s=1,t=0):
    en(c,x,y,s);rr(c,-430,-430,860,390,44);path_fs(c,BUT,15)
    for i in range(4): rr(c,-395+i*170,-385,145,150,18);path_fs(c,SKY,10)
    rr(c,290,-385,110,310,16);path_fs(c,SKY,10);c.rectangle(-430,-200,715,34);path_fs(c,RED,9);txt(c,"BUS",-70,-95,84)
    for q in(-260,220): c.arc(q,-40,74,0,7);path_fs(c,NOCHE,14);c.arc(q,-40,30,0,7);path_fs(c,GRIS,8)
    c.restore()
@es_("rico")
def _(c,p,t):
    bg(c,VER,t);k=pop((p.t+.1)/.3);nota(c,540,790,1.05*k,math.sin(t*3)*.04);coin(c,"N",380,1500,1.2,t,(.2,-.9),"happy" if p.boca("K")<.05 else "flat",(-235,-190),(235,-190),talk=p.boca("K"));coin(c,"D",850,1500,1.15,t,(-.6,-.5),"flat")
@es_("bus")
def _(c,p,t):
    bg(c,SKY,t);u=ez(p.t/.5);autobus(c,1500-880*u,1330,1.02,t);c.rectangle(0,1330,W,40);path_fs(c,AZUL,10);letrero(c,"NO",830,760,150,RED,WHITE,.1,pop((p.t-.9)/.25) if p.t>.9 else 0)
    coin(c,"N",240,1560,.85,t,(.7,-.7),"panic",(-200,30),(220,-120));nota(c,470,1200,.38,.1);coin(c,"D",830,1560,1.0,t,(-.6,-.5),"smug",talk=p.boca("D"))
@es_("ceros")
def _(c,p,t):
    bg(c,CORAL,t);n=14 if p.get("n") else int(cl((p.t-2.0)/1.55)*14);s="1"+"0"*n;s=f"{int(s):,}"
    letrero(c,"Zimbabwe, 2009",540,605,58,WHITE,INK);nota(c,540,865,1.1,math.sin(t*2)*.015,ceros=s)
    if p.get("n"): txt(c,"14 zeros",540,1155,92,WHITE,22,INK);
    x=250;coin(c,"N",x,1560,.78,t,(.5,-.9),"happy" if n<10 else "panic",(-200,-100),(200,-100));coin(c,"D",830,1560,1.0,t,(-.5,-.8),"smug",(-160,-120),None,talk=p.boca("D"))
@es_("cartera")
def _(c,p,t):
    bg(c,UVA,t);k=1+.12*math.sin(t*4);c.save();c.translate(650,1110);c.scale(k,k);nota(c,0,-190,.62,-.06);nota(c,20,-150,.62,.05);rr(c,-330,-130,660,420,46);path_fs(c,MAD,15);rr(c,-300,-100,600,360,34);path_fs(c,None,7,hx("E2A45A"));rr(c,170,20,190,100,30);path_fs(c,MAD2,12);c.arc(225,70,18,0,7);path_fs(c,BUT,7);c.restore()
    coin(c,"N",290,1560,1.15,t,(.7,-.5),"happy" if p.boca("K")<.05 else "flat",(-230,40),(250,-60),talk=p.boca("K"))
def banco_(c,t,col):
    bg(c,col,t);c.rectangle(0,600,W,90);path_fs(c,hx("454C70"),12);txt(c,"CENTRAL BANK",540,668,64,WHITE);rr(c,560,740,430,420,24);path_fs(c,WHITE,14);c.rectangle(500,1160,560,60);path_fs(c,MAD,13);c.rectangle(530,1220,500,280);path_fs(c,MAD2,13)
@es_("ventanilla")
def _(c,p,t):
    banco_(c,t,AGUA);coin(c,"D",775,1160+92*1.05,1.05,t,(-.6,-.1),"flat",(-150,-10),(150,40),talk=p.boca("D"));c.rectangle(500,1160,560,60);path_fs(c,MAD,13);c.rectangle(530,1220,500,280);path_fs(c,MAD2,13)
    letrero(c,"June 2015",770,1350,62,BUT,INK);a=p.get("ansia",0);coin(c,"N",270,1500,1.15,t,(.8,-.4),"happy",(-220,-140 if a else 40),(240,-90),talk=p.boca("K"));nota(c,480,1080+math.sin(t*(16 if a else 3))*(8 if a else 3),.36,-.1)
@es_("centavos")
def _(c,p,t):
    c.set_source_rgb(*NOCHE);c.paint();c.move_to(430,0);c.line_to(650,0);c.line_to(900,1500);c.line_to(180,1500);c.close_path();c.set_source_rgba(1,1,.85,.18);c.fill();c.rectangle(0,1500,W,420);c.set_source_rgba(0,0,0,.25);c.fill()
    q=cl((p.t-.05)/.3);y=1395-(1-q*q)*900
    for i in range(4): en(c,390+i*100,y-(i%2)*8,1);c.arc(0,0,52,0,7);path_fs(c,GRIS,11);txt(c,"10¢",0,16,42);c.restore()
    if p.t>.3: txt(c,f"{CENT:.0f} cents",540,960,190*pop((p.t-.3)/.25)+1,WHITE)
@es_("triste")
def _(c,p,t):
    bg(c,hx("7C8FB8"),t);c.set_source_rgba(1,1,1,.5);c.set_line_width(7)
    for i in range(40): x=(i*131)%1080;y=560+((t*900+i*217)%940);c.move_to(x,y);c.line_to(x-8,y+46)
    c.stroke();c.move_to(380,640);c.curve_to(420,580,520,560,560,590);c.curve_to(620,540,740,570,740,640);c.close_path();path_fs(c,GRIS,12)
    coin(c,"N",540,1500,1.45,t,(0,.8),"flat",(-200,150),(200,150),talk=p.boca("K"))
    for i in range(4): c.arc(700+i*70,1500-20,30,0,7);path_fs(c,GRIS,9)
@es_("lupa")
def _(c,p,t):
    bg(c,ROSA,t);nota(c,540,830,1.08,.03);x,y=430+math.sin(t*2)*150,830;c.set_line_cap(1);c.set_source_rgb(*INK);c.set_line_width(52);c.move_to(x+95,y+95);c.line_to(x+230,y+260);c.stroke();c.set_source_rgb(*MAD);c.set_line_width(28);c.move_to(x+95,y+95);c.line_to(x+230,y+260);c.stroke();c.arc(x,y,130,0,7);c.set_source_rgba(1,1,1,.35);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(30);c.stroke()
    coin(c,"D",760,1560,1.3,t,(-.4,-.8),"smug",(-190,-120),None,talk=p.boca("D"));coin(c,"N",270,1560,.95,t,(.4,-.9),"panic")
@es_("escaparate")
def _(c,p,t):
    bg(c,NAR,t);rr(c,90,650,900,640,30);path_fs(c,hx("8A2F5B"),15)
    for i in range(6): c.rectangle(90+i*150,590,150,120);path_fs(c,(WHITE,RED)[i%2],12)
    rr(c,150,750,780,470,18);path_fs(c,SKY,12);nota(c,540,900,.72,-.02+math.sin(t*2)*.02);k=pop((p.t-2.4)/.25)
    if p.t>2.4: letrero(c,f"${PIDE}",640,1110,150,BUT,INK,-.06,k)
    letrero(c,"Nov 2026, asking price",540,1360,52,WHITE,INK);coin(c,"N",200,1700,.6,t,(.6,-.9),"panic" if p.t>2.4 else "flat");coin(c,"D",880,1700,.8,t,(-.6,-.9),"smug")
@es_("museo")
def _(c,p,t):
    bg(c,hx("B8433F"),t);rr(c,130,590,820,480,16);path_fs(c,BUT,16);rr(c,175,635,730,390,8);path_fs(c,hx("FFF6E0"),10);nota(c,540,830,.76)
    for x in(170,910): c.arc(x,1300,24,0,7);path_fs(c,BUT,9);c.rectangle(x-11,1320,22,200);path_fs(c,BUT,9)
    c.set_source_rgb(*INK);c.set_line_width(30);c.move_to(170,1330);c.curve_to(400,1440,680,1440,910,1330);c.stroke();c.set_source_rgb(*RED);c.set_line_width(15);c.move_to(170,1330);c.curve_to(400,1440,680,1440,910,1330);c.stroke()
    f=p.get("fama");coin(c,"N",330,1560,1.0,t,(.2,-.9),"panic" if not f else "flat",talk=p.boca("K"));coin(c,"D",740,1560,1.15,t,(-.1,-.7) if f else (-.6,-.4),"smug",(-160,-60),(160,-120),talk=p.boca("D"))
    if f:
        for a in(1.2,1.45):
            if 0<=p.t-a<.12: c.set_source_rgba(1,1,1,.75*(1-(p.t-a)/.12));c.paint()
@es_("mini")
def _(c,p,t):
    bg(c,VER,0);nota(c,540,960,1.15,-.05);coin(c,"N",350,1780,1.3,1.3,(.3,-.9),"panic",(-230,-200),(230,-200));coin(c,"D",830,1780,1.35,1.3,(-.4,-.8),"smug")
