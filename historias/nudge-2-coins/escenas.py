"""The Nudge #2: monedas de juego que nunca cuadran. Juego y precios inventados; las cuentas se hacen aquí."""
from atrezo import *
PACK,PVP,GORRO=800,7.99,1000
def saldo(packs,gorros): return packs*PACK-gorros*GORRO
def cuadra():
    g=p=0
    while True:
        g+=1
        while saldo(p,g)<0:p+=1
        if saldo(p,g)==0:return g,p
NG,NP=cuadra();TOTAL=NP*PVP
assert (NG,NP)==(4,5) and round(TOTAL,2)==39.95 and saldo(2,1)==600 and saldo(3,2)==400 and saldo(4,3)==200 and round(2*PVP)==16
MOR,ROS2=hx("4B2E83"),hx("FF6FB5")
def ficha(c,x,y,r,a=0):
    en(c,x,y,1,a)
    for i in range(6): c.line_to(r*math.cos(i*math.pi/3),r*math.sin(i*math.pi/3))
    c.close_path();path_fs(c,AGUA,max(6,r*.16));txt(c,"C",0,r*.36,r*1.0,INK);c.restore()
def gorro(c,x,y,s=1,a=0,col=UVA):
    en(c,x,y,s,a);c.move_to(-125,-20);c.curve_to(-60,-120,-50,-210,30,-300);c.curve_to(10,-220,60,-120,125,-20);c.close_path();path_fs(c,col,13)
    en(c,0,-14,1);c.scale(1,.24);c.arc(0,0,185,0,7);c.restore();path_fs(c,col,13);rr(c,-112,-72,224,36,14);path_fs(c,BUT,9)
    for q,w,z in((-20,-120,17),(35,-150,12),(12,-205,10)):
        for j in range(10):R=z*(1.5 if j%2==0 else .65);c.line_to(q+R*math.cos(j*math.pi/5),w+R*math.sin(j*math.pi/5))
        c.close_path();path_fs(c,BUT,0)
    c.restore()
def paquete(c,x,y,s=1,k=1,a=0,pvp=1):
    if k<=0:return
    en(c,x,y,s*k,a);rr(c,-140,-230,280,230,28);path_fs(c,NAR,14);rr(c,-155,-250,310,60,18);path_fs(c,CORAL,12);ficha(c,0,-135,42);txt(c,f"{PACK}",0,-28,76)
    if pvp: letrero(c,f"${PVP}",96,-262,52,WHITE,INK,.12)
    c.restore()
def contador(c,x,y,n,sz=92,col=NOCHE):
    s=f"{n:,.0f}";w=sz*(.62*len(s)+1.9);rr(c,x-w/2,y-sz*.8,w,sz*1.6,sz*.5);path_fs(c,col,13);ficha(c,x-w/2+sz*.85,y,sz*.48);txt(c,s,x+sz*.55,y+sz*.36,sz,WHITE)
def tienda(c,t,col=UVA,nuevo=0):
    bg(c,MOR,t);rr(c,120,585,840,520,46);path_fs(c,hx("6D47B8"),16);rr(c,120,585,840,92,46);path_fs(c,ROS2,14);txt(c,"HAT SHOP",540,656,66,WHITE)
    c.save();c.translate(540,1060);c.scale(1,.25);c.arc(0,0,210,0,7);c.restore();path_fs(c,LILA,12);gorro(c,540,1040+math.sin(t*3)*10,1.05,math.sin(t*2)*.04,col)
@es_("tienda")
def _(c,p,t):
    tienda(c,t);k=pop((p.t-.35)/.25)
    if p.t>.35: c.save();c.translate(800,860);c.rotate(.08);c.scale(k,k);contador(c,0,0,GORRO,74,CORAL);c.restore()
    coin(c,"N",270,1500,.92,t,(.5,-.8),"happy",(-215,-130),(215,-150+math.sin(t*10)*14),talk=p.boca("K"));coin(c,"D",830,1500,1.02,t,(-.6,-.5),"flat")
    letrero(c,"made-up game, real trick",540,1595,46,WHITE,INK)
@es_("packs")
def _(c,p,t):
    bg(c,SKY,t)
    for i in range(3):
        k=pop((p.t-.1-.3*i)/.25);paquete(c,210+i*325,900,1.0,k if p.t>.1+.3*i else 0,(-.03,.02,-.02)[i])
    c.rectangle(0,900,W,30);path_fs(c,MAD,12)
    coin(c,"D",540,1500,1.45,t,(0,-.5),"smug",(-190,-40),(190,-90),talk=p.boca("D"))
@es_("compra")
def _(c,p,t):
    bg(c,CORAL,t);d=p.get("d",0)
    for i in range(2):
        q=p.t+9*d-.5-.45*i
        if q>0 and not d: paquete(c,650+i*220,1500-(1-ez(q/.25))*700,.95-.05*i,1,(-.05,.06)[i])
    n=(0 if d==0 and p.t<.55 else 1 if d==0 and p.t<1.0 else 2);letrero(c,f"${n*PVP:.2f}",540,760,170,WHITE,INK,-.03,1+.04*math.sin(t*9)*d)
    coin(c,"N",290,1500,1.05,t,(.7,-.3) if not d else (.4,-.8),"flat" if not d else "panic",(-220,40),(240,-60));
    if d: coin(c,"D",800,1500,1.3,t,(-.6,-.4),"smug",talk=p.boca("D"))
@es_("sobra")
def _(c,p,t):
    bg(c,MINT,t);u=1 if p.get("cerca") else ez((p.t-.2)/.7);
    if not p.get("cerca"): contador(c,690,690,saldo(2,0)-GORRO*u,140);txt(c,"coins left over",700,880,62)
    coin(c,"N",300,1500,1.15,t,(.6,-.7),"happy",(-230,-150) if p.get("cerca") else (-230,40),(230,-160) if p.get("cerca") else (230,30),talk=p.boca("K"));gorro(c,300,1062+math.sin(t*3.1)*5,.95,-.06)
    coin(c,"D",800,1500,1.15,t,(-.5,-.6),"smug",None,(160,-90),talk=p.boca("D"))
@es_("cebo")
def _(c,p,t):
    c.set_source_rgb(*hx("2F6BD8"));c.paint()
    for i in range(14): c.arc((i*173)%1080,1900-((t*(60+i*9)+i*211)%1500),12+i%4*6,0,7);c.set_source_rgba(1,1,1,.25);c.fill()
    c.rectangle(0,1500,W,420);path_fs(c,hx("F2D08A"),14);sw=math.sin(t*2)*30;c.set_source_rgb(*INK);c.set_line_width(12);c.move_to(660,0);c.curve_to(660,300,660+sw,500,660+sw,760);c.stroke()
    c.set_line_width(34);c.move_to(660+sw,760);c.line_to(660+sw,960);c.curve_to(660+sw,1080,520+sw,1080,520+sw,970);c.stroke();c.set_source_rgb(*GRIS);c.set_line_width(14);c.move_to(660+sw,760);c.line_to(660+sw,960);c.curve_to(660+sw,1080,520+sw,1080,520+sw,970);c.stroke();ficha(c,590+sw,985,92,math.sin(t*3)*.15)
    letrero(c,f"{saldo(2,1)} left",800,700,74,BUT,INK,.05)
    coin(c,"N",300,1500,1.1,t,(.7,-.7),"happy",(-220,-120),(250,-190+math.sin(t*8)*16));coin(c,"D",880,1500,.95,t,(-.6,-.3),"flat",talk=p.boca("D"))
@es_("torre")
def _(c,p,t):
    g,n=p["b"],p["a"];bg(c,(BUT,ROSA)[g%2],t);cae=ez((p.t-.75)/.35) if p["_quien"]!="D" and p.t<5 else 1
    if n==g: cae=1
    packs=g+1;v=saldo(packs,g) if cae>=1 else saldo(packs,g-1) if p.t>.4 else saldo(packs-1,g-1);contador(c,760,670,v,94)
    x,y=370,1500;coin(c,"N",x,y,1.05,t,(.2,-.8),"happy" if g<3 else "panic",(-235,-120),(235,-120),talk=p.boca("K"))
    top=1500-(120+380)*1.05+30
    for i in range(g):
        yy=top-i*95+math.sin(t*3.1)*5;gorro(c,x+math.sin(t*3+i)*4*i,yy-(1-cae)*600*(i==g-1),.9,(.05,-.05,.04)[i%3],(UVA,VER,CORAL,SKY2)[i])
    if n==g: coin(c,"D",850,1500,1.15,t,(-.4,-.7),"smug",talk=p.boca("D"))
    else: paquete(c,850,1500-(1-ez((p.t-.2)/.2))*500,.9,1 if p.t>.2 else 0)
@es_("cuenta")
def _(c,p,t):
    bg(c,VER,t);k=p.get("k",0)
    for i in range(NG):
        q=pop((p.t+9*k-1.0-.12*i)/.2)
        if p.t+9*k>1.0+.12*i: gorro(c,200+i*228,815,.66*q,(-.05,.05)[i%2],(UVA,ROS2,CORAL,SKY2)[i])
    contador(c,330,930,0 if p.t+9*k>1.6 else saldo(4,3),86);letrero(c,f"${TOTAL:.2f}",730,930,104,RED,WHITE,-.03,pop((p.t+9*k-2.0)/.25) if p.t+9*k>2.0 else 0)
    coin(c,"N",300,1500,.95,t,(.6,-.7),"panic" if p.t+9*k>1.7 else "flat",(-210,-120),(210,-140),talk=p.boca("K"));coin(c,"D",790,1500,1.25,t,(-.4,-.5),"smug",(-170,-60),None,talk=p.boca("D"))
@es_("cabeza")
def _(c,p,t):
    bg(c,SKY,t);coin(c,"N",430,1500,1.2,t,(.5,-.2) if p.get("d") else (0,-.9),"panic",(-250,-60),(250,-60),talk=p.boca("K"))
    for i in range(NG): gorro(c,430+math.sin(t*2.6+i*.4)*7*i,985-i*62+math.sin(t*3.1)*6,.72,math.sin(t*2.6+i*.4)*.03*i,(UVA,VER,CORAL,SKY2)[i])
    coin(c,"D",880,1500,1.0,t,(-.6,-.4),"smug",talk=p.boca("D"))
@es_("europa")
def _(c,p,t):
    bg(c,hx("3D5BD9"),t)
    for i in range(12): 
        a=i*math.pi/6+t*.1;x,y=540+math.cos(a)*440,900+math.sin(a)*330
        for j in range(10):R=34*(1 if j%2==0 else .45);c.line_to(x+R*math.sin(j*math.pi/5),y-R*math.cos(j*math.pi/5))
        c.close_path();path_fs(c,BUT,7)
    en(c,540,930,1,.02);rr(c,-300,-280,600,560,30);path_fs(c,WHITE,15);txt(c,"GAME COINS",0,-195,72);k=p.t
    for i,(a,s) in enumerate(((.7,"Show the real price"),(2.3,"Don't force"),(2.7,"extra coins"))):
        if k>a: txt(c,s,0,-55+i*98 if i<2 else 130,54 if i==0 else 62,VER if i==0 else RED)
    c.restore()
    if k>2.2: letrero(c,"EU guidance, 2025",540,1235,66,BUT,INK,-.03,pop((k-2.2)/.25))
    coin(c,"N",190,1520,.55,t,(.6,-.8),"flat");coin(c,"D",890,1520,.72,t,(-.6,-.8),"happy")
@es_("nuevo")
def _(c,p,t):
    if p.t<.68: bg(c,MINT,t);coin(c,"N",430,1500,1.5,t,(.5,-.1),"happy",(-250,-100),(250,-100),talk=p.boca("K"));gorro(c,430,925,1.15,-.05);coin(c,"D",880,1500,1.05,t,(-.6,-.4),"smug");return
    tienda(c,t,CORAL);letrero(c,"NEW!",790,800,96,BUT,INK,.14,pop((p.t-.75)/.25) if p.t>.75 else 0);coin(c,"N",270,1500,.92,t,(.5,-.8),"happy",(-215,-130),(215,-150+math.sin(t*10)*14),talk=p.boca("K"));coin(c,"D",830,1500,1.02,t,(-.6,-.5),"flat")
@es_("mini")
def _(c,p,t):
    bg(c,MOR,0);gorro(c,560,1090,1.35,.05,ROS2);paquete(c,220,1100,.95,1,-.08,0);paquete(c,870,1100,.95,1,.08,0);coin(c,"N",330,1780,1.25,1.3,(.3,-.9),"panic",(-230,-200),(230,-200));coin(c,"D",820,1780,1.35,1.3,(-.4,-.8),"smug")
