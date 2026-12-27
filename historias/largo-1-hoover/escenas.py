"""Largo #1: Hoover, 1992. Los dólares se calculan con el cambio de UPI (31-3-1993: 100 libras = 149 dólares)."""
from atrezo import *
CAMBIO=1.49
r10=lambda v,q=10:int(round(v/q)*q)
ASP=r10(119.99*CAMBIO);VUE=r10(600*CAMBIO,50);GAN=r10(30*CAMBIO,5);PIE=r10((600-30)*CAMBIO,50);MIN=r10(100*CAMBIO,50)
assert (ASP,VUE,GAN,PIE,MIN)==(180,900,45,850,150);VECES=VUE//ASP;assert VECES==5
CLI,PREV,ASI=300000,50000,300000*2
CASP=(CORAL,SKY2,VER,UVA,NAR,ROSA)
@es_("oferta")
def _(c,p,t):
    fondo(c,UVA,t);k=pop(p.t/.35) if not p.get("pre") else 1;aspira(c,560,880,1.28*k,CORAL,math.sin(t*2)*.03)
    if p.get("pre"): letrero(c,f"${ASP}",300,330,96,RED,WHITE,-.1)
    else: letrero(c,"1992",250,200,110,BUT,INK,-.06,pop((p.t-.15)/.3) if p.t>.15 else 0)
    f=math.sin(t*2.2)*10;ticket(c,1270,330+f,1.75,.07,"TO AMERICA",BUT,K(p,"t1"));ticket(c,1310,690-f,1.75,-.05,"TO AMERICA",MINT,K(p,"t2"))
    if not p.get("pre") and p.t>4.4: avion(c,-300+(p.t-4.4)*1500,120,.6,-.08)
@es_("precio")
def _(c,p,t):
    fondo(c,MINT,t);d=ez((p.t-p.get("t2",9))/.5) if p.t>p.get("t2",9) else 0;a=-.06+.26*d
    c.move_to(960,880);c.line_to(890,880);c.line_to(960,400);c.line_to(1030,880);c.close_path();path_fs(c,AZUL,14);en(c,960,400,1,a);rr(c,-640,-22,1280,44,20);path_fs(c,AZUL,13);c.restore()
    ca,sa=math.cos(a),math.sin(a);xl,yl=960-600*ca,400-600*sa;xr,yr=960+600*ca,400+600*sa
    for x,y in((xl,yl),(xr,yr)): c.set_source_rgb(*INK);c.set_line_width(9);c.move_to(x,y);c.line_to(x-170,y+300);c.move_to(x,y);c.line_to(x+170,y+300);c.stroke();rr(c,x-210,y+300,420,38,18);path_fs(c,GRIS,12)
    aspira(c,xl+10,yl+300,.45,CORAL)
    if d>0 or p.t>p.get("t2",9)-.05: ticket(c,xr-10,yr+232,.8,.08,"FLIGHT");ticket(c,xr+12,yr+150,.8,-.07,"FLIGHT",SKY)
    letrero(c,f"about ${ASP}",xl,yl+425,74,WHITE,INK,-.03,K(p,"t1"));letrero(c,f"about ${VUE}",xr,min(870,yr+425),92,RED,WHITE,.03,K(p,"t2"))
@es_("cara")
def _(c,p,t):
    fondo(c,COL[p["col"]],t);N=p["q"]=="N";k=p.boca("K" if N else "D");m=p["m"];y=1010 if N else 985
    if p.get("brillo"):
        for i in range(16): a=i*math.pi/8+t*.5;c.move_to(960,520);c.arc(960,520,1300,a,a+.18);c.close_path();c.set_source_rgba(1,1,1,.28);c.fill()
    mm="flat" if (m=="happy" and k>.05) else m;hl,hr=((-250,-120+math.sin(t*10)*18),(250,-120-math.sin(t*10)*18)) if m in("happy","panic") else ((-240,70),(245,-40+math.sin(t*6)*12)) if N else ((-160,60),(165,-10+math.sin(t*5)*10))
    coin(c,p["q"],960,y,1.6 if N else 2.15,t,(0,-.15) if m!="flat" else (.35,-.1),mm,hl,hr,talk=k)
    if p.get("corona"): corona(c,960,215+math.sin(t*3.1)*8,1.25,-.06)
    if p.get("calc"): en(c,1420,640,1.2,.12);rr(c,-130,-190,260,380,28);path_fs(c,NOCHE,13);rr(c,-100,-160,200,84,10);path_fs(c,hx("CFE8C8"),9);txt(c,"0",80,-95,66,INK,al=1);[(rr(c,-98+q%3*70,-50+q//3*72,54,54,12),path_fs(c,GRIS if q!=8 else CORAL,8)) for q in range(9)];c.restore()
    if p.get("lagrima"): q=(p.t*.8)%1;c.arc(1085,470+q*260,20,0,7);path_fs(c,SKY,8)
@es_("multitud")
def _(c,p,t):
    fondo(c,SKY,t,700);n=int(p["n"]*ez(p.t/2.4)/1000)*1000
    for j in range(5):
        for i in range(13):
            q=pop((p.t-(j*.12+(i*7%13)*.05))/.3) if p.t>j*.12+(i*7%13)*.05 else 0
            if q>0: gente(c,20+i*158+(j%2)*70,560+j*130,.82*q,t,i*3+j,"happy",(0,-.6),brazos=(i+j)%2)
    letrero(c,f"{n:,}",960,210,170,BUT,INK,-.02,pop(p.t/.3))
@es_("billetes")
def _(c,p,t):
    fondo(c,ROSA,t)
    for i in range(60): v=340+(i*83)%360;x=(i*211)%1960-20;y=((i*157)%1400+p.t*v)%1500-200;billete(c,x,y,.6,math.sin(i+t*2)*.6)
    coin(c,"N",960,900,1.35,t,(0,-.8),"panic",(-250,-170+math.sin(t*20)*20),(250,-170-math.sin(t*20)*20))
@es_("sillas")
def _(c,p,t):
    fondo(c,NAR,t);c.rectangle(0,0,1920,560);c.set_source_rgb(*hx("F29A4A"));c.fill();ventana(c,150,90,420,300);ventana(c,1350,90,420,300)
    letrero(c,"THE BOSSES",960,140,86,NOCHE,WHITE,0)
    for i in range(3):
        x=460+i*500;t0=p.get("t0",.4)+i*.25;d=p.t-t0;rr(c,x-120,430,240,300,40);path_fs(c,RED,14);rr(c,x-150,680,300,70,26);path_fs(c,RED,14);c.rectangle(x-20,750,40,90);path_fs(c,AZUL,11);rr(c,x-120,835,240,36,14);path_fs(c,AZUL,11)
        if d<0: gente(c,x,718,1.5,t,i+2,"flat" if p.t<t0-.5 else "mad",(0,0 if p.t<t0-.4 else -.8),gorro="corbata")
        elif d<1.2: en(c,x+(i-1)*d*500,718-1700*d+500*d*d,1,d*6*(1 if i else -1));gente(c,0,100,1.5,t,i+2,"mad",brazos=1,gorro="corbata");c.restore()
        if d>.15: letrero(c,"FIRED",x,560,72,WHITE,RED,-.15,pop((d-.15)/.25))
    k=K(p,"bolsa") if "bolsa" in p else 0
    if k>0: en(c,960,900,k*1.1);c.move_to(-60,-250);c.curve_to(-260,-120,-260,0,-150,0);c.line_to(150,0);c.curve_to(260,0,260,-120,60,-250);c.close_path();path_fs(c,hx("C99B5E"),15);rr(c,-80,-285,160,50,20);path_fs(c,MAD,12);txt(c,"$30M",0,-65,108,WHITE,14,INK);c.restore()
@es_("furgo13")
def _(c,p,t):
    fondo(c,AGUA,t);furgo(c,960,880,1.7)
    for i in range(3): y=840-i*130;c.set_source_rgb(*INK);c.set_line_width(34);c.move_to(330,y-(i-1)*60);c.line_to(1560,y+(i-1)*40);c.stroke();c.set_source_rgb(*hx("E8C78A"));c.set_line_width(18);c.move_to(330,y-(i-1)*60);c.line_to(1560,y+(i-1)*40);c.stroke()
    letrero(c,"HOSTAGE",900,240,150,RED,WHITE,-.05,K(p,"t0"))
    if p.t>2: letrero(c,"DAY 13",1560,300,84,BUT,INK,.08,pop((p.t-2)/.3))
@es_("duo")
def _(c,p,t):
    fondo(c,COL[p["col"]],t);q=p.get("prop");nk,dk=p.boca("K"),p.boca("D");x1,x2=(430,1500) if q or p.get("cola") else (560,1330)
    coin(c,"N",x1,890,p.get("n",1.2),t,(.75,.05),p["nm"] if not(p["nm"]=="happy" and nk>.05) else "flat",(-240,60),(250,(-60 if nk>.05 else 50)+math.sin(t*9)*12*(nk>.05)),talk=nk)
    coin(c,"D",x2,890,p.get("d",1.5),t,(-.75,-.15),p["dm"],(-165,(-20 if dk>.05 else 40)+math.sin(t*9)*10*(dk>.05)),(160,60),talk=dk)
    f=math.sin(t*2)*10
    if q=="ticket": ticket(c,960,330+f,1.15,.06,"FREE?")
    if q=="form": hoja_(c,930,430+f,1.15,-.08);hoja_(c,1010,470-f,1.15,.09)
    if q=="aspira": aspira(c,985,880,.95,CORAL)
    if p.get("cola"):
        rr(c,760,110,420,420,20);path_fs(c,SKY,15);c.save();rr(c,768,118,404,404,14);c.clip();c.rectangle(760,430,420,110);c.set_source_rgb(*VER);c.fill()
        for i in range(9): gente(c,700+((i*92-p.t*40)%830),500,.62,t,i,"happy")
        c.restore();rr(c,760,110,420,420,20);path_fs(c,None,15);c.set_source_rgb(*INK);c.set_line_width(12);c.move_to(970,110);c.line_to(970,530);c.stroke()
@es_("titulo")
def _(c,p,t):
    fondo(c,NOCHE,t);nubes(c,t,5,40,90,.10);k=pop((p.t-.05)/.35);avion(c,-500+ez(p.t/1.5)*2050,235-ez(p.t/1.5)*70,.95,-.07)
    en(c,960,520,k);txt(c,"BUY A VACUUM,",0,-20,170,WHITE,30,INK);c.restore();k=pop((p.t-.5)/.35)
    if p.t>.5: en(c,960,520,k);txt(c,"FLY TO AMERICA",0,170,186,BUT,30,INK);c.restore()
    if p.t>1: letrero(c,"a true story",960,800,64,CORAL,WHITE,-.02,pop((p.t-1)/.3))
    aspira(c,190,1040,.62,CORAL,math.sin(t*4)*.05);aspira(c,1760,1040,.62,SKY2,-math.sin(t*4)*.05)
@es_("salon")
def _(c,p,t):
    fondo(c,hx("F7C98B"),t,760,0);c.rectangle(0,760,1920,320);c.set_source_rgb(*hx("C98F5A"));c.fill();ventana(c,250,130,380,330);rr(c,1230,150,280,220,12);path_fs(c,MAD,14);rr(c,1256,176,228,168,6);path_fs(c,MINT,7);txt(c,"HOME",1370,285,60)
    rr(c,1330,500,520,270,50);path_fs(c,UVA,15);rr(c,1290,590,90,200,36);path_fs(c,UVA,13);rr(c,1800,590,90,200,36);path_fs(c,UVA,13)
    c.save();c.translate(900,930);c.scale(1,.22);c.arc(0,0,620,0,7);c.restore();path_fs(c,CORAL,15);x=880+math.sin(t*1.9)*230
    coin(c,"D",x-330,960,1.28,t,(.8,.2),"smug",(-160,60),(270,-30));aspira(c,x+30,965,.86,SKY2,-.13+math.cos(t*1.9)*.05)
    if p.t>p["t0"]: letrero(c,"TO HOOVER (verb)",960,250,110,BUT,INK,-.03,K(p,"t0"))
@es_("almacen")
def _(c,p,t):
    fondo(c,hx("8FA3C9"),t,880,0);c.rectangle(0,0,1920,120);c.set_source_rgb(*AZUL);c.fill();txt(c,"WAREHOUSE",960,88,72,WHITE)
    for j in range(3):
        y=880-j*255;rr(c,60,y-14,1800,28,6);path_fs(c,MAD,10)
        for i in range(9):
            d=(i*5%9)*.16+j*1.3
            if p.t>d:
                q=ez((p.t-d)/.25);x=170+i*200;yy=y-16-(1-q)*400
                if (i+j)%3==1: lavadora(c,x,yy,.5,0)
                else: aspira(c,x,yy,.34,CASP[(i+j*2)%6])
    for q in(60,1836): rr(c,q,120,26,780,6);path_fs(c,MAD2,9)
    if p.t>5.6: q=(p.t-5.6);en(c,300+q*330,905,.7);c.arc(0,-70,64,0,7);path_fs(c,hx("D9B97A"),10);[(c.arc(0,-70,20+i*16,q*4+i,q*4+i+4),c.set_source_rgb(*MAD),c.set_line_width(7),c.stroke()) for i in range(3)];c.restore()
    if p.t>6.8: letrero(c,"NOBODY BUYING",960,470,130,RED,WHITE,-.05,pop((p.t-6.8)/.3))
@es_("oficina")
def _(c,p,t):
    fondo(c,hx("F6D9A8"),t,880,0);ventana(c,130,110,430,360);rr(c,1330,120,440,300,16);path_fs(c,WHITE,14);c.set_source_rgb(*RED);c.set_line_width(20);c.set_line_join(1);c.move_to(1370,180);c.line_to(1480,230);c.line_to(1570,220);c.line_to(1720,370);c.stroke();txt(c,"SALES",1660,190,48)
    x=780 if p["entra"]<0 else -300+ez((p.t-p["entra"])/.7)*1080;coin(c,"N",x,860,1.12,t,(.2,-.2),p.get("nm","flat"),(-215,40),(215,-20),talk=p.boca("K"));mesa(c,780,905,980,230)
    letrero(c,"MARKETING",780,800,88,NOCHE,WHITE,0,K(p,"cartel"));rr(c,1080,590,150,96,10);path_fs(c,GRIS,10);c.rectangle(1140,686,30,14);path_fs(c,AZUL,6)
@es_("pizarra")
def _(c,p,t):
    fondo(c,LILA,t);rr(c,560,110,820,560,24);path_fs(c,WHITE,16);txt(c,"WHAT PEOPLE WANT",970,200,62)
    txt(c,"vacuums",970,310,74,hx("9AA3CC"));q=ez((p.t-1.2)/.3)
    if q>0: c.set_source_rgb(*RED);c.set_line_width(16);c.move_to(790,285);c.line_to(790+360*q,285);c.stroke()
    for k,y,s,co in(("t1",425,"a vacuum that works",hx("9AA3CC")),("t2",575,"VACATION!",CORAL)):
        z=K(p,k)
        if z>0: en(c,970,y,z);txt(c,s,0,0,66 if k=="t1" else 128,co,0 if k=="t1" else 16,INK);c.restore()
    if p.t>p["t2"]-.1: c.set_source_rgb(*RED);c.set_line_width(14);c.move_to(640,402);c.line_to(1300,402);c.stroke()
    nk,dk=p.boca("K"),p.boca("D");coin(c,"N",300,890,1.12,t,(.8,-.3),"happy" if p.t>p["t2"] and nk<.05 else "flat",(-220,60),(250,-130+math.sin(t*8)*14),talk=nk);coin(c,"D",1610,890,1.4,t,(-.8,-.2),"smug",(-160,20),(150,60),talk=dk)
@es_("trato")
def _(c,p,t):
    fondo(c,SKY,t);k=K(p,"t1");avion(c,-400+(p.t-p["t3"])*1100,130,.55,-.05) if p.t>p["t3"] else None;letrero(c,"SPEND £100",420,200,96,VER,WHITE,-.03,k)
    letrero(c,f"about ${MIN}",420,350,64,WHITE,INK,.02,K(p,"tb"))
    aspira(c,420,880,.68,CORAL) if p.t>p["t1"]+.3 else None
    if p.t>p["t2"]: txt(c,"+",790,610,240,WHITE,30,INK)
    ticket(c,1330,370,1.75,.05,"TO EUROPE",BUT,K(p,"t2"));ticket(c,1370,700,1.75,-.05,"TO EUROPE",MINT,pop((p.t-p["t2"]-.35)/.25) if p.t>p["t2"]+.35 else 0)
@es_("cajon")
def _(c,p,t):
    fondo(c,CREMA,t);rr(c,420,300,1080,560,30);path_fs(c,MAD,17);o=ez((p.t-.3)/.7)*150;c.rectangle(480,360,960,430);path_fs(c,MAD2,13)
    c.save();c.rectangle(486,200,948,580);c.clip()
    for i in range(16): x=560+(i*173)%800;y=700-(i*67)%260+(1-ez((p.t-.3-i*.05)/.5))*400;[lambda:hoja_(c,x,y,.55,math.sin(i*3)*.5,"REBATE",4),lambda:ticket(c,x,y,.62,math.sin(i*2)*.5,"COUPON",(BUT,MINT,ROSA)[i%3])][i%2]()
    c.restore();rr(c,440,640+o*.4,1040,220,24);path_fs(c,MAD,16);rr(c,860,720+o*.4,200,46,22);path_fs(c,BUT,12)
    if p.t>3.6: letrero(c,"I'LL DO IT TOMORROW",960,190,96,RED,WHITE,-.03,pop((p.t-3.1)/.3))
@es_("papeleo")
def _(c,p,t):
    fondo(c,BUT,t);q=p.get("cae")
    if q is not None:
        y=880-(1-ez((p.t-q)/.35))*1200 if p.t>q else -900
        coin(c,"D",330,890,1.35,t,(.8,-.6),"flat" if p.t<q+.3 else "panic");
        if p.t>q: [hoja_(c,1080+math.sin(i*2.3)*26,y-170-i*24,1.25,math.sin(i*1.9)*.05,"FORM") for i in range(18)]
        return
    PA=[("1","MAIL RECEIPT","14 days"),("2","GET A FORM","wait"),("3","MAIL IT BACK","14 days"),("4","PICK 3 TRIPS","30 days"),("5","HOOVER SAYS","NO")]
    for i,(n,a,b) in enumerate(PA):
        k=pop((p.t-p["ts"][i])/.28) if p.t>p["ts"][i] else 0;x=230+i*365;y=420+(i%2)*130
        if i<4 and p.t>p["ts"][i+1]: c.set_source_rgb(*INK);c.set_line_width(20);c.set_line_cap(1);c.move_to(x+120,y);c.line_to(x+245,y+(130 if i%2==0 else -130));c.stroke()
        if k>0: en(c,x,y,k,(-1)**i*.03);rr(c,-168,-200,336,400,34);path_fs(c,RED if i==4 else WHITE,15);tc=WHITE if i==4 else INK;c.arc(0,-125,52,0,7);path_fs(c,CORAL if i<4 else NOCHE,10);txt(c,n,0,-102,68,WHITE);txt(c,a,0,15,42 if len(a)<11 else 38,tc);txt(c,b,0,128,130 if b=="NO" else 72,tc if i==4 else VER);c.restore()
@es_("experto")
def _(c,p,t):
    fondo(c,AGUA,t,880,0);c.rectangle(0,0,1920,880);c.set_source_rgb(*hx("9ED9D2"));c.fill();rr(c,1330,120,420,420,16);path_fs(c,MAD,14);[(rr(c,1350+i*56,150+j*195,44,160,6),path_fs(c,CASP[(i+j*3)%6],8)) for j in range(2) for i in range(7)]
    rr(c,240,130,420,250,16);path_fs(c,WHITE,13);txt(c,"PROMOTION",450,225,56);txt(c,"INSURANCE",450,310,56)
    n=p.t>p["t0"];gente(c,960,760,2.25,t,4,"mad" if n else "flat",(math.sin(t*2)*.6,.6),gorro="corbata");mesa(c,960,900,1080,200);hoja_(c,960,650,.78,-.05+math.sin(t*3)*.01,"FLIGHTS",4)
    letrero(c,"REFUSED",960,470,170,RED,WHITE,-.1,K(p,"t0"))
@es_("anuncio")
def _(c,p,t):
    fondo(c,hx("C9B79A"),t);k=ez(p.t/.5) if p["t1"]>0 else 1;en(c,900,560,1,(1-k)*-3-.03);c.scale(k,k);rr(c,-470,-460,940,920,10);path_fs(c,hx("FBF6EA"),15);txt(c,"THE DAILY NEWS",0,-370,82);c.rectangle(-430,-340,860,8);path_fs(c,INK,0)
    if p.t>p["t1"]: q=K(p,"t1");en(c,0,-90,q);rr(c,-430,-215,860,430,20);path_fs(c,RED,13);txt(c,"TWO FREE FLIGHTS",0,-85,88,WHITE);c.restore()
    if p.t>p["t1"]+1.15: q=pop((p.t-p["t1"]-1.15)/.25);en(c,0,20,q,-.05);txt(c,"UNBELIEVABLE!",0,55,112,BUT,22,INK);c.restore()
    c.set_source_rgb(*hx("B9B2A2"));c.set_line_width(13);c.set_line_cap(1);[(c.move_to(-420+i%3*300,180+i//3*48),c.line_to(-190+i%3*300,180+i//3*48)) for i in range(15)];c.stroke();c.restore()
    if p.get("dime"): coin(c,"D",1640,890,1.6,t,(-.6,-.1),"smug",(-165,20),(160,40),talk=p.boca("D"))
@es_("ventas")
def _(c,p,t):
    fondo(c,MINT,t);rr(c,520,130,1250,730,26);path_fs(c,WHITE,16)
    for i in range(7):
        h=(70+i*i*13)*ez((p.t-.4-i*.2)/.4)
        if h>1: c.rectangle(620+i*160,820-h,110,h);path_fs(c,CASP[i%6],12)
    if p.t>1: q=ez((p.t-1)/1.2);c.set_source_rgb(*RED);c.set_line_width(22);c.set_line_cap(1);c.move_to(640,690);c.curve_to(1000,680,1300,560,640+1030*q,690-480*q);c.stroke()
    txt(c,"SALES",700,245,88);coin(c,"N",300,890,1.18,t,(.7,-.5),"happy",(-240,-130),(250,-140+math.sin(t*9)*16))
@es_("parar")
def _(c,p,t):
    fondo(c,hx("FFC27A"),t,820);c.arc(960,820,300,math.pi,0);c.set_source_rgb(*BUT);c.fill();c.rectangle(0,820,1920,260);c.set_source_rgb(*hx("E39A55"));c.fill();casa(c,1480,860,.62);en(c,470,860,1);rr(c,-14,-260,28,260,8);path_fs(c,AZUL,10);c.move_to(-60,-420);[c.line_to(x,y) for x,y in((60,-420),(130,-350),(130,-250),(60,-180),(-60,-180),(-130,-250),(-130,-350))];c.close_path();path_fs(c,RED,14);txt(c,"STOP",0,-272,84,WHITE);c.restore()
    x=720+min(p.t,3.5)*130;coin(c,"N",x,880,.92,t,(.7,0) if p.t<3.4 else (-.2,-.5),"happy" if p.t<3.4 else "flat");billete(c,x+240,640,.6,.2)
@es_("america")
def _(c,p,t):
    fondo(c,SKY2,t,2000);[(c.set_source_rgba(1,1,1,.3),c.set_line_width(8),c.move_to(700+(i*197)%560,120+i*88),c.rel_curve_to(30,-22,60,22,90,0),c.stroke()) for i in range(10)]
    c.move_to(-20,60);c.curve_to(300,40,560,130,600,240);c.curve_to(640,360,470,420,470,560);c.curve_to(470,760,560,860,440,1000);c.line_to(380,1100);c.line_to(-20,1100);c.close_path();path_fs(c,VER,17)
    c.move_to(1560,240);c.curve_to(1660,180,1720,280,1700,380);c.curve_to(1800,470,1830,640,1740,720);c.curve_to(1640,770,1540,740,1580,640);c.curve_to(1600,560,1530,500,1560,420);c.curve_to(1510,360,1500,290,1560,240);c.close_path();path_fs(c,BUT,16);txt(c,"UK",1660,570,84);txt(c,"USA",200,560,130,WHITE,22,INK)
    for k,x,y,s in(("t1",500,360,"NEW YORK"),("t2",430,800,"ORLANDO")):
        q=K(p,k)
        if q>0: en(c,x,y,q);c.move_to(0,0);c.curve_to(-70,-90,-52,-150,0,-150);c.curve_to(52,-150,70,-90,0,0);c.close_path();path_fs(c,RED,11);c.arc(0,-98,18,0,7);path_fs(c,WHITE,7);c.restore();letrero(c,s,x+60,y+62,64,WHITE,INK,0,q)
    u=(p.t*.28)%1;x=1560-u*980;avion(c,x,470-math.sin(u*3.14)*170,.5,(.5-u)*.5,WHITE,"",-1)
@es_("calculo")
def _(c,p,t):
    fondo(c,hx("F2B98A"),t);rr(c,480,90,960,640,20);path_fs(c,MAD,17);rr(c,512,122,896,576,10);path_fs(c,hx("2F6B57"),10);W_=hx("F4F7EE");txt(c,"1 VACUUM SOLD",960,205,64,W_)
    for k,y,a,b,co in(("t1",335,"we make",f"+${GAN}",hx("A8F0C0")),("t2",465,"2 flights",f"-${VUE}",hx("FFA0A0")),("t3",645,"TOTAL",f"-${PIE}",hx("FF7D7D"))):
        q=K(p,k)
        if q>0:
            if k=="t3": c.set_source_rgb(*W_);c.set_line_width(9);c.move_to(570,520);c.line_to(1350,520);c.stroke()
            txt(c,a,580,y,70 if k!="t3" else 86,W_,al=0);en(c,1340,y,q);txt(c,b,0,0,92 if k!="t3" else 132,co,al=1);c.restore()
    nk,dk=p.boca("K"),p.boca("D");m="happy" if p.t<p["t2"]-.9 else "flat" if p.t<p["t3"]-.5 else "panic";coin(c,"N",240,890,1.0,t,(.5,-.2) if p.t<p["t3"]-1.2 else (.1,.3),"flat" if m=="happy" and nk>.05 else m,(-215,70),(220,40),talk=nk);coin(c,"D",1690,890,1.45,t,(-.7,-.3),"smug",(-165,-40+math.sin(t*8)*12*(dk>.05)),(150,60),talk=dk)
@es_("pozo")
def _(c,p,t):
    fondo(c,hx("9AD3F0"),t,2000);nubes(c,t,4);n=cl((p.t-p["t0"])/3.6);h=int(max(0,min(4,(p.t-p["t0"])/.9+1))) if p.t>p["t0"] else 0;y=470;prof=130+h*92;c.rectangle(0,y,1920,900);path_fs(c,hx("A8703F"),16);c.rectangle(0,y,1920,40);path_fs(c,VER,12)
    [(c.arc((i*311)%1920,y+110+(i*127)%440,16+i%3*8,0,7),path_fs(c,hx("8F5C31"),0)) for i in range(26)]
    c.rectangle(640,y-4,640,prof+8);c.set_source_rgb(*hx("5E3A1D"));c.fill();c.set_source_rgb(*INK);c.set_line_width(14);c.move_to(640,y);c.line_to(640,y+prof);c.line_to(1280,y+prof);c.line_to(1280,y);c.stroke()
    q=(p.t*3)%1 if h else 0;coin(c,"N",960,y+prof-2,.62,t,(0,-.8),"happy" if p.t<p["t0"] else "panic",(-250,-150),(250,-150));
    for i in range(3 if p.t>1 else 0): aspira(c,700+i*250+(i==1)*20,y-40-((p.t*220+i*160)%420),.3,CASP[i],math.sin(t*3+i)*.3)
    letrero(c,"SOLD "+str([1,10,100,"1,000","100,000"][h]),960,130,110,BUT,INK,-.02);letrero(c,"-$"+f"{PIE*[1,10,100,1000,100000][h]:,}",1600,320,70,RED,WHITE,.04,1 if h else 0)
@es_("limonada")
def _(c,p,t):
    fondo(c,hx("9AD3F0"),t,820);nubes(c,t,4,20,90);c.rectangle(0,820,1920,260);c.set_source_rgb(*VER);c.fill();k=K(p,"t1");n=0 if p.t<p["cola"] else (30 if p.get("larga") else 12)
    for i in range(n):
        x=1040+i*105 if not p.get("larga") else 900+i*(92-i*1.2);q=ez((p.t-p["cola"]-i*.05)/.35);y=880 if not p.get("larga") else 880-min(i,30)*9
        if p.get("larga"): gente(c,820+(i%2)*46+i*62 if i<18 else 1900-(i-18)*150,870 if i<18 else 660,(.95 if i<18 else .7),t,i,"happy",(-.6,0),brazos=i%3==0)
        else: gente(c,x+(1-q)*900,y,1.02,t,i,"happy",(-.7,0),brazos=i%3==0)
    if not p.get("larga") and k>0:
        for i in range(3): en(c,1120+i*250,430+(i%2)*60+math.sin(t*3+i)*12,1.25*k,.1*(i-1));c.move_to(-90,-60);c.curve_to(-40,-95,40,-95,90,-60);c.line_to(0,90);c.close_path();path_fs(c,NAR,11);[(c.arc(a,b,13,0,7),path_fs(c,RED,5)) for a,b in((-30,-40),(25,-30),(0,15))];c.restore()
    nk,dk=p.boca("K"),p.boca("D");puesto(c,640,900,.98 if not p.get("larga") else 1.0,p["cartel"],k,p.get("nm","happy") if nk<.05 or p.get("nm") else "flat",t,nk)
    if not p.get("larga"): coin(c,"D",165,905,.92,t,(.6,-.2),"flat" if p.t<p["cola"]+1.5 else "smug",talk=dk)
@es_("compras")
def _(c,p,t):
    fondo(c,hx("7C8FD6"),t,830);c.rectangle(260,200,1400,650);path_fs(c,hx("E7C6A0"),17);rr(c,330,360,520,330,12);path_fs(c,hx("BFE6FF"),14);rr(c,1070,360,520,330,12);path_fs(c,hx("BFE6FF"),14);rr(c,880,430,160,420,10);path_fs(c,NOCHE,13);[(c.rectangle(260+i*140,190,140,90),path_fs(c,RED if i%2 else WHITE,10)) for i in range(10)]
    [aspira(c,440+i*150,690,.36,CASP[i]) for i in range(3)];[aspira(c,1170+i*150,690,.36,CASP[i+3]) for i in range(3)];letrero(c,"HOOVER SOLD HERE",960,140,80,BUT,INK)
    for i in range(9):
        x=(960+(i*260+p.t*210)%2300)%2300-190;gente(c,x,960,1.2,t,i,"happy",(.6,0));en(c,x+130,950,1);aspira(c,0,0,.4,CASP[i%6],.05);c.restore();ticket(c,x-20,690,.42,.1*math.sin(t*3+i),"FLIGHT") if i%2 else None
    [(c.arc((i*241+math.sin(t+i)*30)%1920,(i*97+p.t*90)%1080,7,0,7),c.set_source_rgba(1,1,1,.85),c.fill()) for i in range(46)]
@es_("segunda")
def _(c,p,t):
    fondo(c,hx("D9C7A0"),t,2000)
    A=[("HOOVER","never used"),("VACUUM","still in box"),("HOOVER","brand new"),("WASHER","never used"),("HOOVER","like new"),("VACUUM x2","never used")]
    for i,(a,b) in enumerate(A):
        q=pop((p.t-.4-i*.45)/.3) if p.t>.4+i*.45 else 0;x=370+i%3*590;y=290+i//3*430
        if q>0: en(c,x,y,q,(-.05,.04,-.03,.05,-.04,.03)[i]);rr(c,-250,-190,500,370,10);path_fs(c,(hx("FFF4C2"),WHITE,hx("D8F1E4"))[i%3],13);c.arc(0,-172,18,0,7);path_fs(c,RED,8);txt(c,"FOR SALE",-215,-105,52,RED,al=0);txt(c,a,-215,-15,64 if len(a)<8 else 50,INK,al=0);txt(c,b,-215,60,44,AZUL,al=0);(lavadora(c,165,160,.36) if a=="WASHER" else aspira(c,150,160,.36,CASP[i]));c.restore()
@es_("fabrica")
def _(c,p,t):
    fondo(c,hx("F3C6A5"),t);nave(c,620,700,1.05,"HOOVER");[(c.arc(230+j*330+math.sin(i)*22,250-((p.t*120+i*70)%260),30+((p.t*120+i*70)%260)*.13,0,7),c.set_source_rgba(1,1,1,.75),c.fill()) for j in range(3) for i in range(4)]
    rr(c,-20,790,1960,60,10);path_fs(c,NOCHE,13);[aspira(c,(i*250+p.t*300)%2200-140,794,.33,CASP[i%6]) for i in range(9)]
    rr(c,1230,140,560,420,20);path_fs(c,WHITE,15);rr(c,1230,140,560,96,20);path_fs(c,RED,15);txt(c,"OPEN",1510,212,72,WHITE)
    for i,d in enumerate("MTWTFSS"):
        x=1300+i%4*140;y=320+i//4*130;txt(c,d,x,y+26,84,INK if i<5 else CORAL)
        if p.t>.5+i*.2: c.arc(x,y,54,0,7);c.set_source_rgb(*VER);c.set_line_width(12);c.stroke()
@es_("barras")
def _(c,p,t):
    fondo(c,LILA,t);H1=620*PREV/CLI;k1=ez((p.t-p["t1"])/.6);k2=ez((p.t-p["t2"])/1.3);c.rectangle(560,860-H1*k1,260,H1*k1+1);path_fs(c,VER,15);c.rectangle(1040,860-620*k2,260,620*k2+1);path_fs(c,RED,15)
    if k1>0: txt(c,f"{int(PREV*k1/1000)*1000:,}",690,860-H1*k1-34,84,WHITE,20,INK);txt(c,"EXPECTED",690,930,52)
    if k2>0: txt(c,f"{int(CLI*k2/1000)*1000:,}",1170,860-620*k2-30,104,BUT,22,INK);txt(c,"GOT",1170,930,52)
    if p.t>p["t3"]: ticket(c,1600,430,1.0,.08,"x 2",BUT,K(p,"t3"));ticket(c,1620,600,1.0,-.06,"x 2",MINT,K(p,"t3"))
    coin(c,"N",270,890,1.0,t,(.7,-.4),"happy" if p.t<p["t2"] else "panic")
@es_("asientos")
def _(c,p,t):
    fondo(c,NOCHE,t,2000)
    for j in range(8):
        for i in range(17):
            x=20+i*118;y=20+j*142;rr(c,x,y,86,84,18);path_fs(c,CASP[(i+j)%2*3],9);rr(c,x-6,y+66,98,40,14);path_fs(c,CASP[(i+j)%2*3],9)
    n=int(ASI*ez(p.t/1.4)/1000)*1000;letrero(c,f"{n:,}",960,430,210,BUT,INK,-.02);letrero(c,"FREE SEATS",960,680,110,WHITE,INK,.01);coin(c,"D",1660,1010,1.15,t,(-.6,-.5),"flat",talk=p.boca("D"))
@es_("marco")
def _(c,p,t):
    fondo(c,hx("C2506B"),t,880,0);c.rectangle(0,0,1920,880);c.set_source_rgb(*hx("D9687F"));c.fill();[(c.rectangle(i*160,0,60,880),c.set_source_rgba(1,1,1,.10),c.fill()) for i in range(13)];rr(c,620,120,680,660,16);path_fs(c,BUT,20);rr(c,670,170,580,560,8);path_fs(c,WHITE,12);txt(c,"RECEIPT",960,280,84);txt(c,"1 vacuum",720,390,54,AZUL,al=0);txt(c,f"${ASP}",1200,390,54,AZUL,al=1);txt(c,"2 flights",720,480,54,AZUL,al=0);txt(c,"FREE",1200,480,54,VER,al=1);c.set_source_rgb(*INK);c.set_line_width(7);c.move_to(720,530);c.line_to(1200,530);c.stroke();en(c,960,640,1,-.06);txt(c,"DO NOT LOSE",0,20,64,RED);c.restore()
    c.move_to(960,-10);c.line_to(700,125);c.move_to(960,-10);c.line_to(1220,125);c.set_source_rgb(*INK);c.set_line_width(9);c.stroke();coin(c,"D",330,890,1.4,t,(.7,-.4),"smug",(-160,60),(210,-90),talk=p.boca("D"));gente(c,1600,890,1.6,t,1,"happy",(-.6,-.5),brazos=1)
@es_("excusas")
def _(c,p,t):
    fondo(c,NAR,t)
    if p.t<p["ts"][0]+.05:
        coin(c,"N",960,900,1.45,t,(math.sin(t*2)*.7,-.6),"smug",(-250,60),(235,-60+math.sin(t*7)*20));letrero(c,"TRAVEL AGENT",960,130,96,WHITE,INK,-.02,pop((p.t-.5)/.3) if p.t>.5 else 0)
        for i in range(3): en(c,1330+i*95,330-i*80,1);c.arc(0,0,26+i*20,0,7);path_fs(c,WHITE,11);c.restore()
        txt(c,"?!",1520,192,60)
    S_=[("WRONG AIRPORT",SKY),("WORST DATE",ROSA),("EXTRA FEES",MINT)]
    for i,(s,co) in enumerate(S_):
        q=pop((p.t-p["ts"][i])/.28) if p.t>p["ts"][i] else 0;x=350+i*610
        if q>0:
            en(c,x,440,q,(-.03,.02,-.02)[i]);rr(c,-265,-300,530,600,36);path_fs(c,co,16);txt(c,s,0,235,52)
            if i==0: avion(c,0,-120,.5,-.1);c.set_source_rgb(*INK);c.set_line_width(12);c.set_dash([24,20]);c.move_to(-190,90);c.curve_to(-60,20,60,150,190,60);c.stroke();c.set_dash([]);txt(c,"300 miles",0,150,52,RED)
            if i==1: rr(c,-150,-240,300,330,18);path_fs(c,WHITE,12);rr(c,-150,-240,300,76,18);path_fs(c,RED,12);txt(c,"MON",0,-182,56,WHITE);txt(c,"4 am",0,20,100)
            if i==2: [billete(c,-60+j*60,-150+j*85,.7,.1*(-1)**j) for j in range(3)]
            c.restore()
@es_("telefono")
def _(c,p,t):
    c.set_source_rgb(*CORAL);c.paint();c.move_to(1010,0);c.line_to(1920,0);c.line_to(1920,1080);c.line_to(910,1080);c.close_path();path_fs(c,SKY,0);c.set_source_rgb(*INK);c.set_line_width(18);c.move_to(1010,-10);c.line_to(910,1090);c.stroke();nk,mk=p.boca("K"),p.boca("M")
    def tel(x,y,s,a): en(c,x,y,s,a);rr(c,-26,-110,52,220,24);path_fs(c,NOCHE,10);rr(c,-52,-125,80,64,20);path_fs(c,NOCHE,10);rr(c,-52,61,80,64,20);path_fs(c,NOCHE,10);c.restore()
    coin(c,"N",470,900,1.3,t,(.5,-.2),"smug",(-250,60),(262,-70),talk=nk);tel(765,500,1.1,.18);gente(c,1440,900,2.7,t,1,"flat" if p.t<5.4 else "mad",(-.5,-.1),talk=mk);tel(1165,545,1.1,-.18);letrero(c,"TRAVEL AGENT",420,110,64,WHITE,INK);letrero(c,"CUSTOMER",1470,110,64,WHITE,INK);letrero(c,"imaginary call",960,850,46,BUT,INK,-.03)
@es_("quejas")
def _(c,p,t):
    fondo(c,hx("9FB7E8"),t);h=ez(p.t/4)*520;coin(c,"N",960,900,1.25,t,(0,-.8),"panic",(-250,-200),(250,-200))
    for i in range(120):
        x=(i*157)%2000-40;y=1040-(i%9)*62*(h/520)-abs(x-960)*-.02;d=(i*.031)
        if p.t>d: q=ez((p.t-d)/.4);yy=y-(1-q)*1100;en(c,x,yy,.9,math.sin(i*2.7)*.4);rr(c,-85,-55,170,110,8);path_fs(c,WHITE if i%4 else hx("FFD9D9"),9);c.move_to(-82,-50);c.line_to(0,12);c.line_to(82,-50);c.set_source_rgb(*INK);c.set_line_width(8);c.stroke();c.restore()
    letrero(c,"COMPLAINTS",960,150,120,RED,WHITE,-.02,pop((p.t-1.8)/.3) if p.t>1.8 else 0)
def dave(c,x,y,s,t,m="flat",look=(0,0),talk=0,brazos=0): gente(c,x,y,s,t,0,m,look,talk,brazos,"boina",(hx("F0CF7A"),hx("B98F35")))
def campo(c,t):
    fondo(c,hx("A9D8F2"),t,700,0);nubes(c,t,4,14,80);c.move_to(-10,720);c.curve_to(400,520,800,640,1100,700);c.curve_to(1400,560,1700,560,1930,690);c.line_to(1930,1090);c.line_to(-10,1090);c.close_path();path_fs(c,hx("8CCB7A"),13);c.rectangle(0,800,1920,300);c.set_source_rgb(*hx("79B868"));c.fill()
@es_("dave")
def _(c,p,t):
    campo(c,t);casa(c,1500,840,.95);solo=p.get("solo");rota=p.t>p.get("roto",99)
    dave(c,560,930,2.6 if solo else 2.2,t,"flat" if not rota else "mad",(0,0) if solo else (.8,-.1));letrero(c,"DAVE",560,180 if solo else 270,130 if solo else 90,BUT,INK,-.04,pop((p.t-.9)/.3) if solo else 1) if not solo or p.t>.9 else None
    if not solo and p.t>p.get("t1",0):
        lavadora(c,1080,930,1.12*K(p,"t1"),t,1 if rota else 0)
        if rota:
            for i in range(7): q=(p.t*.8+i*.143)%1;c.arc(1080+math.sin(i*2+q*3)*80,480-q*330,40+q*70,0,7);c.set_source_rgba(.35,.36,.45,.7*(1-q));c.fill()
            letrero(c,"BROKEN",1080,760,84,RED,WHITE,-.12,pop((p.t-p["roto"])/.3))
        elif p.t<2.6 and "roto" in p: en(c,1040,270,1);c.set_dash([22,18]);rr(c,-210,-90,420,180,24);c.set_source_rgb(*INK);c.set_line_width(10);c.stroke();c.set_dash([]);txt(c,"no tickets",0,20,62);c.restore()
@es_("puerta")
def _(c,p,t):
    campo(c,t);casa(c,420,860,1.25);furgo(c,1560,860,.85,d=-1);rk=p.boca("R");dave(c,760,960,2.1,t,"mad" if p.t>8 else "flat",(.8,0));gente(c,1190,960,2.1,t,2,"flat",(-.8,-.1),rk,gorro="gorra")
    if rk>.02 or p.t>5: letrero(c,"according to Dave",1190,360,50,WHITE,INK,-.02)
@es_("bloqueo")
def _(c,p,t):
    campo(c,t);casa(c,300,830,.9);q=ez((p.t-p["t0"])/1.3);furgo(c,900,960,1.0);x=2500-q*990;gente(c,560,965,1.45,t,2,"flat" if q<.8 else "mad",(.8,0),gorro="gorra")
    if p.t>p["t0"]-.1: camion(c,x,985,1.02,-1,t)
    if q<.95 and not p.get("orgullo"): dave(c,900+p.t*170 if p.t<3.6 else 1700,1000,1.5,t,"mad",(.8,0)) if p.t<3.6 else None
    if q>.97: letrero(c,"BLOCKED",1150,240,130,RED,WHITE,-.05,pop((p.t-p["t0"]-1.25)/.3)) if not p.get("orgullo") else dave(c,560,1010,1.9,t,"happy",(.5,0),brazos=1)
@es_("dias")
def _(c,p,t):
    n=p.t>p["t3"];campo(c,t)
    dia=1 if p.t<p["t1"] else 2 if p.t<p["t2"] else 7 if p.t<p["t2"]+.9 else 13;nc=max(0,math.sin((p.t-p["t1"])*5))*.45 if p["t1"]<p.t<p["t3"] else 0
    furgo(c,760,930,1.15);camion(c,1400,960,1.0,-1,t);dave(c,250,1000,1.9,t,"happy",(.3,-.2),brazos=1)
    if p.t<p["t1"]+.4:
        for i,x in enumerate((560,960,1330)): en(c,x,1075,1.1);rr(c,-90,-200,180,110,14);path_fs(c,NOCHE,11);c.arc(0,-145,38,0,7);path_fs(c,SKY,9);c.set_source_rgb(*INK);c.set_line_width(12);[(c.move_to(0,-90),c.line_to(a,0)) for a in(-60,0,60)];c.stroke();txt(c,"TV",55,-168,30,WHITE);c.restore()
        if (p.t*4)%1<.2: c.set_source_rgba(1,1,1,.55);c.paint()
    c.set_source_rgba(*NOCHE,nc);c.paint();letrero(c,f"DAY {dia}",960,180,150,BUT if dia<13 else RED,INK if dia<13 else WHITE,-.03)
    if p.t>p["t3"]+1.3: hoja_(c,1660,360,1.15,.08,"COURT",4,"RETURN IT",pop((p.t-p["t3"]-1.3)/.3))
@es_("maytag")
def _(c,p,t):
    fondo(c,hx("BFD4A8"),t,840);nubes(c,t,3,16,70);en(c,960,860,1);c.rectangle(-560,-560,1120,560);path_fs(c,hx("E9E2D0"),17);[(rr(c,-500+i*172,-440+j*150,110,90,8),path_fs(c,SKY,10)) for i in range(6) for j in range(2) if not(j==1 and i in(2,3))];rr(c,-90,-190,180,190,8);path_fs(c,NOCHE,12);letrero(c,"MAYTAG",0,-560,110,NOCHE,WHITE);c.restore()
    if p.t>p["t1"]:
        q=ez((p.t-p["t1"])/1.4);en(c,1500,150,1,.03);h=120+q*760;rr(c,-170,0,340,h,8);path_fs(c,WHITE,13);txt(c,"BILL",0,90,76,RED);[(txt(c,"flights",-135,170+i*62,42,AZUL,al=0),txt(c,"$$$",135,170+i*62,42,RED,al=1)) for i in range(int((h-150)/62))];c.restore()
@es_("aerolinea")
def _(c,p,t):
    fondo(c,SKY,t,2000);nubes(c,t,8,190,60,.95);y=520+math.sin(t*1.6)*22;avion(c,960,y,1.75,-.03+math.sin(t*1.3)*.015,CORAL,"",1,NOCHE);en(c,960,y,1,-.03);txt(c,"VACUUM AIR",-60,96,92,WHITE,18,INK);c.restore();en(c,1560,y+20,1,.0);c.set_line_cap(1);c.set_source_rgb(*INK);c.set_line_width(64);c.move_to(0,0);c.curve_to(90,30,40,170,150,190);c.stroke();c.set_source_rgb(*AZUL);c.set_line_width(38);c.move_to(0,0);c.curve_to(90,30,40,170,150,190);c.stroke();rr(c,110,160,120,64,16);path_fs(c,NOCHE,12);c.restore()
    letrero(c,"not the real name",330,960-820,46,WHITE,INK,-.03)
@es_("cabina")
def _(c,p,t):
    c.set_source_rgb(*hx("E8EDF8"));c.paint();c.rectangle(0,0,1920,190);path_fs(c,hx("CBD4EA"),14)
    for i in range(6): x=150+i*330;rr(c,x-70,260,140,190,60);path_fs(c,WHITE,13);rr(c,x-48,284,96,142,42);path_fs(c,SKY,9)
    c.rectangle(0,900,1920,200);c.set_source_rgb(*AZUL);c.fill();[(gente(c,1050+i*270,900,1.55,t,i+1,"flat" if p.t<p["t0"] else "mad",(-.6,-.6 if p.t>p["t0"] else 0)),rr(c,950+i*270,820,220,180,24),path_fs(c,UVA,14)) for i in range(4)]
    nk=p.boca("K");coin(c,"N",430,960,1.3,t,(.4,-.1),"smug",(-250,-20),(255,-60+math.sin(t*6)*20),talk=nk);en(c,430,385,1);rr(c,-120,-62,240,70,20);path_fs(c,NOCHE,12);rr(c,-150,-6,300,28,12);path_fs(c,NOCHE,10);txt(c,"PILOT",0,-10,46,BUT);c.restore()
    if p.t>p["t0"]:
        q=pop((p.t-p["t0"])/.35)
        for i in range(4): x=1050+i*270;yy=190+q*(250+(i%2)*50);w=math.sin(t*3+i)*16;c.set_line_cap(1);c.set_source_rgb(*INK);c.set_line_width(40);c.move_to(x,180);c.curve_to(x+40,yy*.6,x-40,yy*.8,x+w,yy);c.stroke();c.set_source_rgb(*AZUL);c.set_line_width(22);c.move_to(x,180);c.curve_to(x+40,yy*.6,x-40,yy*.8,x+w,yy);c.stroke();rr(c,x+w-50,yy,100,44,12);path_fs(c,CORAL,10)
@es_("investiga")
def _(c,p,t):
    fondo(c,hx("A58F78"),t);rr(c,330,170,1260,720,20);path_fs(c,hx("E3BE7F"),17);rr(c,330,110,420,100,20);path_fs(c,hx("E3BE7F"),15);txt(c,"HOOVER FILE",540,185,50);rr(c,390,230,1140,600,8);path_fs(c,WHITE,11)
    n=int(1400*ez((p.t-p["t1"])/1.6)/10)*10
    if p.t>p["t1"]: txt(c,"time spent",450,340,58,AZUL,al=0);txt(c,f"{n:,} hours",1470,340,84,INK,al=1)
    if p.t>p["t2"]: txt(c,"crimes found",450,470,58,AZUL,al=0);en(c,1470,470,K(p,"t2"));txt(c,"0",0,0,110,VER,al=1);c.restore()
    if p.t>p["t2"]+1.4: txt(c,"but...",450,600,58,AZUL,al=0)
    letrero(c,"EXTREME GULLIBILITY",960,690,124,RED,WHITE,-.05,K(p,"t3"))
@es_("club")
def _(c,p,t):
    fondo(c,hx("F7A36B"),t,760);on=p.t>p["t0"]
    for j in range(3):
        for i in range(8):
            x=120+i*240+(j%2)*110;y=690+j*170;s=1.25;m="mad" if on else "flat"
            if (i+j)%2==0:
                a=math.sin(t*4+i+j)*.08;en(c,x+110,y-170,1,a);rr(c,-9,-150,18,260,6);path_fs(c,MAD,8);rr(c,-125,-290,250,150,12);path_fs(c,WHITE if j%2 else BUT,11)
                if on: txt(c,"WE WANT",0,-228,46);txt(c,"TICKETS",0,-172,54,RED)
                else: txt(c,"?",0,-180,96)
                c.restore()
            gente(c,x,y,s,t,i+j*2,m,(0,0),brazos=(i+j)%2==0)
    if not on: letrero(c,"4,000+ MEMBERS",960,150,120,NOCHE,WHITE,-.02,pop((p.t-3.4)/.3) if p.t>3.4 else 0)
    elif p.t>p["t0"]+1.45: letrero(c,"WE WANT TICKETS",960,160,150,RED,WHITE,-.03,pop((p.t-p["t0"]-1.45)/.25))
@es_("acciones")
def _(c,p,t):
    fondo(c,hx("9ED9D2"),t);q=ez((p.t-p["t2"])/.8);en(c,1430,880,1);rr(c,-300,-620,600,620,12);path_fs(c,hx("E9E2D0"),16);txt(c,"MAYTAG",0,-520,78);txt(c,"ANNUAL MEETING",0,-440,56,AZUL);c.rectangle(-170,-370,340,370);path_fs(c,hx("5E4630"),13);en(c,-170,0,1);c.scale(1-q*.82,1);c.rectangle(0,-370,340,370);path_fs(c,MAD,13);c.arc(290,-180,16,0,7);path_fs(c,BUT,7);c.restore();c.restore()
    for i in range(3): x=330+i*230+q*(420+0*i);gente(c,x,930,1.65,t,i+3,"happy" if p.t>p["t1"] else "flat",(.6,0),brazos=p.t>p["t1"] and p.t<p["t2"]);
    k=K(p,"t1")
    if k>0 and p.t<p["t2"]+.6: en(c,560,300,k,-.04);rr(c,-330,-180,660,340,18);path_fs(c,hx("FFF4D6"),15);rr(c,-300,-150,600,280,10);path_fs(c,None,8,VER);txt(c,"SHARE",0,-30,110,VER);txt(c,"Maytag Corporation",0,60,50,INK);c.restore()
@es_("iowa")
def _(c,p,t):
    fondo(c,hx("8CC8FF"),t,640);nubes(c,t,3,16,60);c.rectangle(0,640,1920,440);c.set_source_rgb(*hx("7DBE63"));c.fill()
    for j in range(5):
        for i in range(24): x=i*88+(j%2)*44-20;y=700+j*92;w=math.sin(t*2+i+j)*5;c.set_source_rgb(*hx("4E9A4A"));c.set_line_width(12);c.move_to(x,y+60);c.line_to(x+w,y-46);c.stroke();en(c,x+w,y-52,1,w*.02);c.scale(.5,1);c.arc(0,0,26,0,7);c.restore();path_fs(c,BUT,7)
    letrero(c,"NEWTON, IOWA",960,330,170,WHITE,INK,-.02,pop(p.t/.3));avion(c,2100-p.t*900,120,.5,.03,WHITE,"",-1)
@es_("vuelan")
def _(c,p,t):
    fondo(c,SKY,t,2000);nubes(c,t,7,120,60)
    if p.t<p["t0"]:
        for i in range(6): avion(c,(i*420+p.t*430)%2700-350,640+(i%3)*130,.42,-.06,WHITE,"",1,CASP[i])
        letrero(c,f"{int(220000*ez(p.t/2)/1000)*1000:,}",960,280,190,BUT,INK,-.02);letrero(c,"people flew",960,450,80,WHITE,INK)
    else:
        y=1993+int(5*cl((p.t-p["t0"])/1.8)+.01);mesa(c,960,960,900,240);coin(c,"D",960,720,1.05,t,(0,.2),"flat");[(c.arc(960+a*(128+(i%2)*14),410+i*52,42,0,7),path_fs(c,WHITE,9)) for a in(-1,1) for i in range(4)];[(c.arc(864+i*48,360-(18 if 0<i<4 else 0),40,0,7),path_fs(c,WHITE,9)) for i in range(5)];letrero(c,str(y),1540,260,150,BUT,INK,.04);letrero(c,"IN COURT",380,260,96,NOCHE,WHITE,-.04)
@es_("yunque")
def _(c,p,t):
    fondo(c,ROSA,t);d=p.t-p["cae"];y=880-(1100*(1-cl((d+.28)/.28)**2) if d<0 else 0);sh=math.sin(t*70)*16*cl(1-d/.4) if d>0 else 0;c.save();c.translate(0,sh);letrero(c,"1993",250,190,110,BUT,INK,-.05)
    if d<=0: coin(c,"N",960,880,1.2,t,(0,-.9 if d>-1 else .2),"panic" if d>-1 else "flat")
    else: en(c,960,880,1);c.scale(1.5,.16);coin(c,"N",0,0,1.3,t,(0,0),"panic",(-330,120),(330,120));c.restore()
    if d>-.3:
        yy=y-(50 if d>0 else 0);c.move_to(720,yy-430);c.line_to(1200,yy-430);c.line_to(1400,yy);c.line_to(520,yy);c.close_path();path_fs(c,hx("454C70"),18);c.arc(960,yy-480,64,0,7);c.set_source_rgb(*INK);c.set_line_width(34);c.stroke()
        txt(c,"ABOUT",960,yy-330,58,hx("B9C2F0"));txt(c,f"${p['n']*ez(d/.8) if d>0 else 0:.0f}M",960,yy-125,220,BUT);txt(c,"LOST",960,yy-35,76,WHITE)
    c.restore()
@es_("vendido")
def _(c,p,t):
    fondo(c,hx("A9D8F2"),t);nave(c,900,880,1.15,"HOOVER EUROPE");letrero(c,"1995",230,170,110,BUT,INK,-.05);k=K(p,"t1")
    if k>0: en(c,960,330,k,-.06);letrero(c,"SOLD",0,0,210,RED,WHITE);c.restore()
    if p.t>p["t2"]: letrero(c,"loss: about $130 million",960,820,100,NOCHE,hx("FF9A9A"),.0,K(p,"t2"))
    coin(c,"D",1690,900,1.15,t,(-.7,-.3),"flat")
@es_("escudo")
def _(c,p,t):
    fondo(c,hx("7E6BC9"),t);d=p.t-p["t0"];letrero(c,"2004",230,170,110,BUT,INK,-.05)
    if p.t<p["t0"]-.8:
        rr(c,520,230,880,560,36);path_fs(c,NOCHE,18);rr(c,570,280,780,440,16);path_fs(c,SKY,11);c.save();rr(c,570,280,780,440,16);c.clip();aspira(c,830,720,.55,CORAL);avion(c,1130,430,.45,-.1);c.restore();txt(c,"DOCUMENTARY",960,775,46,WHITE);[(c.set_source_rgb(*INK),c.set_line_width(16),c.move_to(960,230),c.line_to(960+a,100),c.stroke()) for a in(-120,120)];c.rectangle(560,790,60,90);path_fs(c,NOCHE,12);c.rectangle(1300,790,60,90);path_fs(c,NOCHE,12)
    else:
        rr(c,660,120,600,760,24);path_fs(c,hx("F2E5C8"),17);cae=cl(d/.7)**2*440 if d>0 else 0;en(c,960,470+cae,1.15,d*1.3 if 0<d<.7 else (.9 if d>0 else 0));c.move_to(-130,-120);c.line_to(130,-120);c.line_to(130,30);c.curve_to(120,130,40,170,0,190);c.curve_to(-40,170,-120,130,-130,30);c.close_path();path_fs(c,RED,15);c.move_to(0,-120);c.line_to(0,188);c.move_to(-130,0);c.line_to(130,0);c.set_source_rgb(*BUT);c.set_line_width(18);c.stroke();corona(c,0,-130,.9);c.restore()
        if d>.5: c.set_dash([24,20]);rr(c,800,320,320,360,40);c.set_source_rgba(*INK,.45);c.set_line_width(10);c.stroke();c.set_dash([])
        txt(c,"ROYAL WARRANT",960,825 if d<0 else 230,58,INK)
@es_("leccion")
def _(c,p,t):
    fondo(c,MINT,t);aspira(c,420,880,.95,CORAL);letrero(c,f"${ASP}",420,190,96,WHITE,INK,-.03)
    if p.t<p["t1"]: gente(c,1050,890,1.9,t,1,"happy",(-.5,0));gente(c,1390,890,1.9,t,3,"happy",(-.6,0));gente(c,1710,890,1.7,t,2,"happy",(-.6,0));letrero(c,"did what the ad said" if p["t1"]>50 else "nobody will bother",1330,240,66,NOCHE,WHITE,.02)
    else:
        for i in range(VECES):
            q=pop((p.t-p["t1"]-i*.2)/.25) if p.t>p["t1"]+i*.2 else 0
            if q>0: en(c,1130+(i%2)*60,840-i*150,q,(-1)**i*.04);rr(c,-250,-66,500,132,20);path_fs(c,BUT if i%2 else SKY,14);txt(c,f"${ASP}",0,34,96);c.restore()
        if p.t>p["t1"]+1.3: letrero(c,"x5",1640,470,220,RED,WHITE,.08,pop((p.t-p["t1"]-1.3)/.3))
@es_("pregunta")
def _(c,p,t):
    fondo(c,UVA,t);coin(c,"D",470,900,1.95,t,(.6,-.3),"smug",(-160,60),(200,-90+math.sin(t*5)*10),talk=p.boca("D"))
    if p.t>2.5: letrero(c,"WHO'S PAYING",1310,370,120,WHITE,INK,-.03,pop((p.t-2.4)/.3));letrero(c,"FOR IT?",1310,600,170,BUT,INK,.02,pop((p.t-3.0)/.3) if p.t>3 else 0)
@es_("fin")
def _(c,p,t):
    # YouTube solo deja enlaces entre y=140 y y=915: los huecos van en y 545-896
    c.set_source_rgb(*INK);c.paint();txt(c,"Would you have bought the vacuum?",960,98,80,WHITE)
    for i,(k,a,col,w) in enumerate((("A","Yes. Two, please.",CORAL,"N"),("B","No. What's the catch?",SKY,"D"))):
        u=pop((p.t-.0-.35*i)/.3) if p.t>.35*i else 0
        if u<=0: continue
        x=70+i*910;c.save();c.translate((1-u)*(-1 if i==0 else 1)*1100,0);rr(c,x,145,870,265,40);path_fs(c,col,14);c.save();rr(c,x+7,152,856,251,34);c.clip();hop=abs(math.sin(t*5+i*1.5))*12;coin(c,w,x+165,475-hop,.62 if w=="N" else .84,t,(.5,-.1),"happy" if w=="N" else "smug",(-200,-40),(200,-40));c.restore()
        c.arc(x+575,222,54,0,7);path_fs(c,WHITE,12);txt(c,k,x+575,248,74);txt(c,a,x+575,356,46);c.restore()
    if p.t>1.0: letrero(c,"Comment A or B",960,478,60,BUT,INK,0,pop((p.t-1)/.3))
    if p.t>1.6:
        for x in(290,1005): rr(c,x-6,539,637,363,22);path_fs(c,NOCHE,10,AZUL)
        txt(c,"more bad ideas",602,735,54,hx("8C97C9"));txt(c,"start here",1317,735,54,hx("8C97C9"))
        txt(c,"subscribe for more expensive mistakes",960,1000,56,hx("8C97C9"))
@es_("mini")
def _(c,p,t):
    fondo(c,hx("2F6BFF"),.4,2000);[(c.move_to(960,560),c.arc(960,560,1500,i*math.pi/9,i*math.pi/9+.17),c.close_path(),c.set_source_rgba(1,1,1,.12),c.fill()) for i in range(18)]
    aspira(c,330,1050,1.55,CORAL,-.05);avion(c,1290,800,1.55,-.12,WHITE,"",1,RED);en(c,1230,640,1,-.12);coin(c,"N",0,40,1.0,.4,(-.6,.35),"panic",(-265,-120),(265,-150));c.restore()
    en(c,1180,150,1,-.02);txt(c,"FREE FLIGHTS?!",0,56,168,BUT,44,INK);c.restore()
    en(c,420,800,1,-.1);rr(c,-235,-125,470,230,44);path_fs(c,RED,22);txt(c,f"${ASP}",0,56,188,WHITE);c.restore()
