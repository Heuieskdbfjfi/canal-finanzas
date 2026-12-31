"""The Nudge #3: la opción trampa. Cine y precios inventados. El mediano es un cubo con cara, siempre sin elegir."""
from atrezo import *
PR=dict(S=4.0,M=7.5,L=8.0);assert PR["L"]-PR["M"]==.5 and PR["L"]==2*PR["S"]
ROJO,CINE=hx("E8485A"),hx("4A2C6B")
def precio(v): return f"${v:.0f}" if v==int(v) else f"${v:.2f}"
def cubo(c,x,y,s=1,t=0,m=None,talk=0,look=(0,0),a=0):
    """cubo de palomitas; m: cara (happy, flat, triste) o None"""
    en(c,x,y,s,a)
    if m:
        for q in(-1,1): limb(c,(q*45,-20),(q*48,40),q*-4,16);limb(c,(q*112,-130),(q*165,-100 if m!="happy" else -190),q*10,14)
    for i in range(13): c.arc(-105+(i%7)*35,-262-(i//7)*34-(i*13)%17,30,0,7);path_fs(c,hx("FFF3C4") if i%3 else BUT,8)
    c.move_to(-135,-250);c.line_to(135,-250);c.line_to(98,0);c.line_to(-98,0);c.close_path();path_fs(c,WHITE,0);c.save();c.move_to(-135,-250);c.line_to(135,-250);c.line_to(98,0);c.line_to(-98,0);c.close_path();c.clip()
    for i in range(4): x0=-135+i*77;c.move_to(x0,-250);c.line_to(x0+39,-250);c.line_to((x0+39)*.73,0);c.line_to(x0*.73,0);c.close_path();c.set_source_rgb(*ROJO);c.fill()
    c.restore();c.move_to(-135,-250);c.line_to(135,-250);c.line_to(98,0);c.line_to(-98,0);c.close_path();path_fs(c,None,13)
    if m:
        rr(c,-84,-190,168,128,40);path_fs(c,WHITE,8)
        for q in(-1,1):
            c.arc(q*34,-142,21,0,7);path_fs(c,WHITE,7);c.arc(q*34+look[0]*8,-142+look[1]*8,10,0,7);path_fs(c,INK,0)
            if m=="triste": c.set_source_rgb(*INK);c.set_line_width(9);c.set_line_cap(1);c.move_to(q*14,-178);c.line_to(q*56,-166);c.stroke()
        if talk>.1: c.save();c.translate(0,-92);c.scale(1,.4+talk*.6);c.arc(0,0,18,0,7);c.restore();path_fs(c,hx("7A1830"),7)
        elif m=="happy": c.arc(0,-106,26,.15,math.pi-.15);c.close_path();path_fs(c,hx("7A1830"),7)
        else: c.set_source_rgb(*INK);c.set_line_width(8);c.move_to(-20,-84);c.curve_to(-8,-98,8,-98,20,-84);c.stroke()
        if m=="triste": q=(t*.8)%1;c.arc(40,-112+q*70,8,0,7);path_fs(c,SKY,5)
    c.restore()
def cine(c,t,col=CINE):
    bg(c,col,t)
    for i in range(10): c.arc(60+i*107,585,15,0,7);path_fs(c,BUT if (i+int(t*4))%2 else WHITE,7)
def barra(c,y=1330,w=1000):
    rr(c,540-w/2,y,w,50,14);path_fs(c,RED,13);c.rectangle(540-w/2+30,y+50,w-60,1500-y-50);path_fs(c,hx("A8303F"),13)
def tabla(c,qs,t,sube=1,hl=None):
    """qs: lista de letras; cada una con su cubo y su precio"""
    n=len(qs);X={3:(215,540,865),2:(290,790)}[n]
    for x,q in zip(X,qs):
        y=1140;z=dict(S=.72,M=.95,L=1.16)[q]
        if q=="M": y+=(1-sube)*900
        if hl==q: c.arc(x,y-140,215,0,7);path_fs(c,BUT,13)
        cubo(c,x,y,z,t,"flat" if q=="M" else None,look=(0,-.3));letrero(c,precio(PR[q]),x,y+66,78 if q!="M" else 70,WHITE if hl!=q else BUT,INK)
@es_("cine")
def _(c,p,t):
    cine(c,t);txt(c,"POPCORN",540,705,104,BUT,22,INK);barra(c,1330);d=p.get("d",0)
    cubo(c,560,1325,.95,t,"happy",look=(-.8 if not d else .8,0));coin(c,"N",245,1560,1.12,t,(.8,-.2),"happy" if p.boca("K")<.05 and not d else "flat",(-215,-80),(225,-120+math.sin(t*10)*14),talk=p.boca("K"))
    coin(c,"D",860,1335,1.15,t,(-.8,-.1),"flat",(-160,50),(160,50),talk=p.boca("D"))
@es_("menu3")
def _(c,p,t):
    cine(c,t,hx("2F6B7A"));rr(c,45,610,990,680,34);path_fs(c,NOCHE,16);txt(c,"MENU",540,725,100,BUT);tabla(c,"SML",t,1,"L" if p.get("g") and p.t>.6 else None)
    coin(c,"N",210,1660,.78,t,(.4,-.9),"flat",(-200,-60),(205,-100),talk=p.boca("K"));coin(c,"D",870,1660,1.0,t,(-.3,-.9),"smug",(-160,-90),None,talk=p.boca("D"))
@es_("menu2")
def _(c,p,t):
    k=p.get("k",0);cine(c,t,hx("2F6B7A"));rr(c,45,610,990,680,34);path_fs(c,NOCHE,16);txt(c,"MENU",540,725,100,BUT);c.save();rr(c,55,620,970,660,28);c.clip()
    u=1 if k else ease((p.t-.85)/.45);z=lambda a,b:a+(b-a)*u
    for q,x,s in(("S",z(215,290),.72),("L",z(865,790),1.16)):
        h=q=="S" and k and p.t>1.6
        if h: c.arc(x,1000,215,0,7);path_fs(c,BUT,13)
        cubo(c,x,1140,s,t);letrero(c,precio(PR[q]),x,1206,78,WHITE,INK)
    if u<1: cubo(c,540,1140+u*760,.95,t,"flat",look=(0,-1),a=u*.5)
    c.restore();coin(c,"N",210,1660,.78,t,(.4,-.9) if p.t<1.6 else (.1,-1),"panic" if k and p.t<1.4 else "flat",(-200,-60),(205,-100),talk=p.boca("K"));coin(c,"D",870,1660,1.0,t,(-.3,-.9),"flat")
@es_("vuelve")
def _(c,p,t):
    cine(c,t,hx("2F6B7A"));rr(c,45,610,990,680,34);path_fs(c,NOCHE,16);txt(c,"MENU",540,725,100,BUT);c.save();rr(c,55,620,970,660,28);c.clip();tabla(c,"SML",t,pop((p.t-.4)/.5) if p.t>.4 else 0);c.restore()
    coin(c,"N",210,1660,.78,t,(.4,-.9),"flat",(-200,-60),(205,-60));coin(c,"D",870,1660,1.0,t,(-.3,-.9),"smug")
@es_("genio")
def _(c,p,t):
    bg(c,BUT,t);cubo(c,800,1140,1.55,t);g=p.t>1.7
    coin(c,"N",330,1520,1.35,t,(.6,-.4),"happy" if p.boca("K")<.05 else "flat",(-235,-190 if g else 40),(235,-190 if g else -60),talk=p.boca("K"));coin(c,"D",880,1660,.95,t,(-.5,-.9),"flat");letrero(c,"only +50¢",780,1225,88,VER,WHITE,-.05,pop((p.t-1.0)/.25) if p.t>1 else 0)
@es_("doble")
def _(c,p,t):
    k=p.get("k",0);bg(c,CORAL if not k else ROSA,t);on=p.t>1.75 or k
    for x,q,s in((250,"S",.72),(700,"L",1.16)):
        if k and q=="S": continue
        cubo(c,x,1010,s,t);letrero(c,precio(PR[q]),x,1080,92,WHITE,INK,0,1)
    if on and not k: letrero(c,"x2",470,860,150,RED,WHITE,-.1,pop((p.t-1.75)/.22))
    coin(c,"N",240,1600,.82,t,(.4,-.9),"panic" if on and not k else "flat",(-210,-60),(210,-60 if not k else -170),talk=p.boca("K"));coin(c,"D",820,1600,1.2,t,(-.5,-.8),"smug",(-165,-60),None,talk=p.boca("D"))
    if k==1: letrero(c,"what a deal!",330,820,84,VER,WHITE,-.05,pop(p.t/.25))
    if k==2: letrero(c,"+$4.00",320,790,108,RED,WHITE,-.05,pop((p.t-.3)/.25) if p.t>.3 else 0);letrero(c,"-$0.50",310,960,92,VER,WHITE,.04,pop((p.t-1.3)/.25) if p.t>1.3 else 0)
@es_("prueba")
def _(c,p,t):
    bg(c,AGUA,t);letrero(c,"DECOY EFFECT",540,650,96,NOCHE,BUT,0,pop((p.t-.3)/.25) if p.t>.3 else 0);T=(3.95,4.35,4.75)
    k=lambda i:pop((p.t-T[i])/.22) if p.t>T[i] else 0
    if k(0): en(c,200,1090,k(0));rr(c,60,-190,80,130,40);path_fs(c,None,26);rr(c,-90,-230,170,230,20);path_fs(c,BUT,13);[(c.arc(-70+i*36,-240,34,0,7),path_fs(c,WHITE,9)) for i in range(5)];c.restore()
    if k(1): en(c,540,1090,k(1)*.95);c.move_to(-170,-60);c.line_to(-150,-120);c.line_to(-90,-130);c.line_to(-50,-200);c.line_to(70,-200);c.line_to(110,-130);c.line_to(170,-110);c.line_to(175,-40);c.line_to(-170,-40);c.close_path();path_fs(c,RED,13);c.move_to(-60,-130);c.line_to(-32,-178);c.line_to(55,-178);c.line_to(80,-130);c.close_path();path_fs(c,SKY,9);[(c.arc(q,-36,36,0,7),path_fs(c,NOCHE,11)) for q in(-100,100)];c.restore()
    if k(2): en(c,880,1090,k(2));rr(c,-140,-230,280,200,26);path_fs(c,MAD,14);rr(c,-112,-202,180,146,30);path_fs(c,SKY,10);[(c.arc(103,q,13,0,7),path_fs(c,BUT,6)) for q in(-170,-120)];c.set_source_rgb(*INK);c.set_line_width(11);c.move_to(-60,-300);c.line_to(0,-232);c.line_to(60,-300);c.stroke();c.restore()
    letrero(c,"US researchers, 1982",540,790,58,WHITE,INK,0,pop((p.t-1.7)/.25) if p.t>1.7 else 0)
    cubo(c,540,1470,.95,t,"flat",look=(0,-.9));coin(c,"N",210,1560,.8,t,(.6,-.6),"flat");coin(c,"D",870,1560,1.05,t,(-.6,-.6),"smug",(-165,-80),None)
@es_("triste")
def _(c,p,t):
    c.set_source_rgb(*NOCHE);c.paint();c.move_to(420,560);c.line_to(660,560);c.line_to(860,1500);c.line_to(220,1500);c.close_path();c.set_source_rgba(1,.95,.7,.28);c.fill();c.rectangle(0,1500,W,420);c.set_source_rgba(0,0,0,.3);c.fill();c.save();c.translate(540,1500);c.scale(1,.18);c.arc(0,0,320,0,7);c.restore();c.set_source_rgba(1,.95,.7,.3);c.fill()
    cubo(c,540,1440,2.0,t,"triste",p.boca("M"),(0,-.5))
@es_("abrazo")
def _(c,p,t):
    bg(c,ROSA,t);u=ez((p.t-.1)/.4);cubo(c,700-70*u,1440,1.5,t,"happy" if p.t>.25 else "triste",0,(-.8,-.2));coin(c,"N",290+40*u,1520,1.5,t,(.7,0),"happy" if p.boca("K")<.05 else "flat",(-225,40),(230+20*u,0),talk=p.boca("K"));coin(c,"D",950,1660,.8,t,(-.7,-.9),"flat")
@es_("mini")
def _(c,p,t):
    bg(c,hx("2F6B7A"),0);cubo(c,180,1240,.95,0);cubo(c,900,1240,1.35,0);cubo(c,540,1560,1.9,0,"triste",0,(0,-.4));coin(c,"N",160,1820,.85,1.3,(.6,-.6),"happy",(-200,-60),(210,-140));coin(c,"D",920,1820,1.05,1.3,(-.7,-.5),"smug")
