"""He Did What? #4: 182.000 dólares en la pared de un baño (Ohio, EE. UU., 2006). Sin nombres ni caras reales: Nickel hace de albañil y Dime de dueña."""
from atrezo import *
TOTAL,PARTE,HER,COBRO=182000,.10,21,5400
DIEZ=TOTAL*PARTE;assert DIEZ==18200 and COBRO<DIEZ
AZU,TIN=hx("CDEBEA"),hx("F6F1E4")
def banio(c,t,col=AZU):
    bg(c,col,t)
    c.set_source_rgba(*INK,.09);c.set_line_width(6)
    for i in range(11): c.move_to(i*108,1020);c.line_to(i*108,1500)
    for j in range(6): c.move_to(0,1020+j*96);c.line_to(W,1020+j*96)
    c.stroke();c.rectangle(0,1000,W,24);path_fs(c,hx("7FC7C4"),9)
def fajo(c,x,y,s=1,a=0):
    en(c,x,y,s,a)
    for i in(2,1,0): rr(c,-78+i*5,-40-i*9,156,80,10);path_fs(c,MINT,8)
    c.rectangle(-20,-40,40,80);path_fs(c,CREMA,7);txt(c,"$",0,18,48,VER);c.restore()
def hueco(c,x,y,s=1):
    en(c,x,y,s);P_=[(-250,-120),(-150,-250),(-20,-205),(90,-275),(210,-190),(265,-40),(200,110),(230,215),(60,190),(-60,250),(-190,190),(-270,60)]
    c.move_to(*P_[0]);[c.line_to(*q) for q in P_[1:]];c.close_path();path_fs(c,hx("3A2A33"),16)
    for q in(-150,140): c.rectangle(q-22,-190,44,360);path_fs(c,MAD2,9)
    for i,(a,b) in enumerate(((-90,130),(40,130),(150,120),(-30,62),(95,58),(30,-6))): fajo(c,a,b,.86,(i%3-1)*.06)
    c.restore()
def mazo_(c,x,y,s,a): en(c,x,y,s,a);rr(c,-14,-290,28,320,8);path_fs(c,MAD,10);rr(c,-85,-350,170,84,14);path_fs(c,GRIS,12);c.restore()
def casco(c,x,y,s): en(c,x,y,s);c.arc(0,0,130,math.pi,0);c.close_path();path_fs(c,BUT,13);rr(c,-165,-14,330,34,14);path_fs(c,BUT,12);rr(c,-22,-138,44,120,14);path_fs(c,BUT,9);c.restore()
def nick(c,x,y,s,t,look,m,hl,hr,p,cas=1):
    coin(c,"N",x,y,s,t,look,m if p.boca("K")<.05 or m=="panic" else "flat",hl,hr,talk=p.boca("K"))
    if cas: casco(c,x,y-470*s+math.sin(t*3.1)*5*s,s*.95)
def sobre(c,x,y,s=1,a=0,tx="OWNER"):
    en(c,x,y,s,a);rr(c,-260,-150,520,300,14);path_fs(c,CREMA,14);c.move_to(-255,-145);c.line_to(0,30);c.line_to(255,-145);c.set_source_rgb(*INK);c.set_line_width(9);c.stroke()
    if tx: letrero(c,tx,40,70,56,RED,WHITE,-.05)
    c.restore()
def caja_(c,x,y,s=1,abierta=1,tx="SHOES"):
    en(c,x,y,s);c.rectangle(-230,-190,460,190);path_fs(c,CORAL,15);txt(c,tx,0,-62,92,WHITE)
    if not abierta: rr(c,-250,-250,500,74,12);path_fs(c,RED,14)
    c.restore()
@es_("muro")
def _(c,p,t):
    d=p.get("d",0);banio(c,t);hueco(c,560,960,1.15);a=p.t
    nick(c,255,1530,1.12,t,(.8,-.3) if not d else (.9,0),"happy",(-215,-60),(225,-150),p);h=1.1-1.5*math.exp(-a*9)*0 if d else (.2+.9*ez(a/.12));mazo_(c,255+225*1.12,1530-310*1.12-150*1.12+40,.95,h)
    if not d:
        for i in range(9): q=a*1.5-i*.02;  (0<q<1.2) and paper(c,560+(i-4)*120*q,900-420*q+760*q*q,q*6+i,.55)
        for i in range(7): q=(a*.8+i*.143)%1;billete(c,560+(i-3)*110*q,960-math.sin(q*math.pi)*360,.42,q*6+i)
        if a<1.9: letrero(c,"Ohio, US, 2006",300,615,56,WHITE,INK)
    coin(c,"D",870,1540,1.3,t,(-.7,-.3),"happy" if p.boca("D")<.05 else "flat",(-165,-40),(165,-110),talk=p.boca("D"))
    if d: letrero(c,"10%",870,960,130,SKY,INK,.05,pop((a-.75)/.2) if a>.75 else 0)
@es_("pide")
def _(c,p,t):
    bg(c,CORAL,t);nick(c,400,1550,1.55,t,(.4,-.1),"mad",(-225,-120),(235,-150),p);letrero(c,"40%",800,800,170,BUT,INK,.08,pop((p.t-.25)/.18) if p.t>.25 else 0)
@es_("cajas")
def _(c,p,t):
    banio(c,t,LILA);a=p.t;n=int(cl((a-.2)/1.6)*36)
    for i in range(n):
        f=0;k=i
        while k>=8-f: k-=8-f;f+=1
        fajo(c,540+(k-(7-f)/2)*118,1470-f*82,.78,0)
    letrero(c,f"${TOTAL*ez((a-.15)/1.7):,.0f}",540,690,150,VER,WHITE,-.02)
    nick(c,150,1690,.72,t,(.5,-.9),"happy",(-200,-150),(200,-150),p);coin(c,"D",930,1690,1.0,t,(-.5,-.9),"happy")
    if a>2.5: letrero(c,"old cash, 1930s and later",540,1600,46,WHITE,INK,0,pop((a-2.5)/.25))
@es_("pulso")
def _(c,p,t):
    k=p.get("k",0);bg(c,BUT,t);c.rectangle(540,-10,600,2000);c.set_source_rgb(*SKY);c.fill();c.rectangle(0,1500,W,500);c.set_source_rgba(*INK,.14);c.fill();c.rectangle(532,0,16,H);c.set_source_rgb(*INK);c.fill()
    tira=math.sin(t*16)*16+(34 if not k else -34);billete(c,540+tira,1180,1.25,math.sin(t*16)*.05)
    nick(c,245,1540,1.15,t,(.9,0),"mad",(-215,40),(150+tira*.5,50),p);coin(c,"D",845,1540,1.45,t,(-.9,-.1),"mad" if p.boca("D")<.05 else "flat",(-100+tira*.5,-10),(165,40),talk=p.boca("D"))
    letrero(c,"40%",255,690,120,RED if k else WHITE,WHITE if k else INK,-.05,1.15 if k else .85);letrero(c,"10%",835,690,120,RED if not k else WHITE,WHITE if not k else INK,.05,1.15 if not k else .85)
@es_("diario")
def _(c,p,t):
    bg(c,NOCHE,t);k=ez(p.t/.5);en(c,540,1000,.2+.8*k,(1-k)*9);rr(c,-420,-400,840,800,14);path_fs(c,TIN,16);txt(c,"THE NEWSPAPER",0,-310,86);c.rectangle(-380,-280,760,8);c.set_source_rgb(*INK);c.fill();txt(c,"CASH IN WALL:",0,-185,88,RED);txt(c,"THEY'RE STILL",0,-95,76);txt(c,"ARGUING",0,-10,96)
    c.rectangle(-380,40,400,310);path_fs(c,SKY,10);c.save();c.rectangle(-376,44,392,302);c.clip();coin(c,"N",-275,350,.55,t,(.9,0),"mad",(-200,20),(210,-60));coin(c,"D",-75,350,.68,t,(-.9,0),"mad",(-150,-40),(150,30));c.restore()
    for i in range(7): rr(c,50,50+i*44,330-(i*53)%120,18,9);path_fs(c,hx("B5B0A3"),0)
    c.restore();letrero(c,"December 2007",540,1470,58,BUT,INK,0,pop((p.t-.9)/.25) if p.t>.9 else 0)
@es_("familia")
def _(c,p,t):
    a=p.t;bg(c,MINT,t);n=HER
    for i in range(n):
        f=i//7;q=a-.35-i*.07
        if q>0: x=120+(i%7)*140+(f%2)*0;y=1100+f*195;gente(c,x+(f-1)*18,y+(1-ez(q/.25))*300,.78,t+i,i,"happy",(0,.2),.5+.5*math.sin(t*9+i) if a>2.3 else 0,1,(None,"gorra",None,"boina")[i%4])
    letrero(c,f"{HER} heirs",540,730,140,CORAL,WHITE,-.03,pop((a-2.2)/.25) if a>2.2 else 0)
    nick(c,160,1745,.62,t,(.3,-.9),"panic",(-200,20),(200,20),p);coin(c,"D",930,1745,.85,t,(-.3,-.9),"panic")
@es_("sobre")
def _(c,p,t):
    d=p.get("d",0);banio(c,t,hx("F3D9A8"));sobre(c,600,850,1.35 if not d else 1.45,-.04,"OLD OWNER" if d and p.t>.45 else None);fajo(c,700,690,.9,.3)
    nick(c,200,1570,.95,t,(.7,-.6),"flat" if not d else "panic",(-215,30),(220,-110),p);coin(c,"D",850,1550,1.35,t,(-.5,-.8),"flat",(-165,-110),(165,30),talk=p.boca("D"))
@es_("hawai")
def _(c,p,t):
    a=p.t
    if a<1.55:
        banio(c,t,GRIS);hueco(c,540,1000,1.0);en(c,540,1000);u=ez((a-.5)/.7);
        for i in range(6): billete(c,(i-2.5)*80+u*900*(1 if i%2 else -1),90-60*(i%3)-u*520,.5,u*5+i)
        c.restore();coin(c,"D",850,1560,1.2,t,(-.6,-.6),"panic",(-160,-110),(160,-110));nick(c,230,1560,1.05,t,(.5,-.6),"panic",(-215,-110),(215,-110),p);letrero(c,"by early 2008",540,640,70,WHITE,INK)
    else:
        q=a-1.55;c.set_source_rgb(*hx("FFB35C"));c.paint();c.arc(540,900,230,0,7);path_fs(c,BUT,14);c.rectangle(-20,1080,1200,400);path_fs(c,hx("3FA9D6"),13)
        for i in range(5): rr(c,60+i*220+math.sin(t*2+i)*24,1150+(i%2)*90,140,16,8);path_fs(c,WHITE,0)
        c.move_to(-20,1420);c.curve_to(300,1340,800,1340,1120,1420);c.line_to(1120,2000);c.line_to(-20,2000);c.close_path();path_fs(c,CREMA,14)
        c.set_line_cap(1);c.set_source_rgb(*INK);c.set_line_width(62);c.move_to(190,1480);c.curve_to(200,1200,230,1000,300,850);c.stroke();c.set_source_rgb(*MAD);c.set_line_width(38);c.move_to(190,1480);c.curve_to(200,1200,230,1000,300,850);c.stroke()
        for g in(-2.9,-2.3,-1.2,-.5,.15,2.9): en(c,300,850,1,g+math.sin(t*2)*.05);c.move_to(0,0);c.curve_to(80,-90,200,-70,270,20);c.curve_to(190,0,90,10,0,0);c.close_path();path_fs(c,VER,11);c.restore()
        coin(c,"D",660,1590,1.75,t,(-.1,-.3),"smug",(-175,-60),(165,-10));X=660-175*1.75;Y=1590-220*1.75-60*1.75;rr(c,X-50,Y-130,100,140,22);path_fs(c,ROSA,12);c.set_source_rgb(*RED);c.set_line_width(12);c.move_to(X+10,Y-130);c.line_to(X+45,Y-205);c.stroke()
        letrero(c,"HAWAII",700,690,120,CORAL,WHITE,.04,pop((q-.9)/.25) if q>.9 else 0)
@es_("zapatos")
def _(c,p,t):
    k=p.get("k",0);bg(c,hx("C9B6F2"),t);rr(c,300,1230,480,46,14);path_fs(c,MAD,13);c.rectangle(340,1276,400,224);path_fs(c,MAD2,13);caja_(c,560,1232,.9)
    for i in range(3): q=(t*.5+i*.33)%1;c.arc(540+math.sin(q*7+i*2)*70,1010-q*230,10+8*q,0,7);c.set_source_rgba(1,1,1,.8*(1-q));c.fill()
    letrero(c,"empty",560,860,84,WHITE,INK,-.06,1 if k else (pop((p.t-1.3)/.25) if p.t>1.3 else 0))
    nick(c,165,1570,.85,t,(.8,-.1),"panic",(-215,-90),(215,-90),p);coin(c,"D",925,1570,1.1,t,(-.7,0),"flat",(-160,40),(160,40),talk=p.boca("D"))
@es_("reparto")
def _(c,p,t):
    bg(c,SKY,t);a=p.t;g=ez((a-1.95)/.35)
    letrero(c,f"about ${round(COBRO,-3):,}",540,690,110,VER,WHITE,-.02,pop((a-.7)/.25) if a>.7 else 0)
    for sx in(-1,1): en(c,540+sx*180*g,930,1.5,sx*.1*g);c.rectangle(0 if sx>0 else -170,-120,170,240);c.clip();billete(c,0,0,1,0);c.restore()
    nick(c,230,1550,1.1,t,(.7,-.5),"flat" if a<2 else "panic",(-215,30),(215,-90),p);gente(c,870,1550,2.3,t,4,"happy" if a>1.9 else "flat",(-.6,-.5),0,1 if a>1.9 else 0,"corbata");letrero(c,"LAWYER",860,1610,58,UVA,WHITE)
@es_("resta")
def _(c,p,t):
    banio(c,t,BUT);letrero(c,"40% of a fight",540,620,60,WHITE,INK);letrero(c,f"10% = ${DIEZ:,.0f}",540,760,112,RED,WHITE,-.03,pop((p.t-.85)/.2) if p.t>.85 else 0)
    nick(c,240,1560,1.0,t,(.4,-.6),"panic",(-215,60),(215,60),p);coin(c,"D",800,1550,1.6,t,(-.8,-.1),"smug" if p.boca("D")<.05 else "flat",(-170,-90),(165,30),talk=p.boca("D"))
@es_("mini")
def _(c,p,t):
    banio(c,0,LILA);hueco(c,540,1080,1.55);nick(c,250,1830,1.25,1.3,(.5,-.6),"mad",(-215,-60),(225,-150),P(_t=9));coin(c,"D",830,1830,1.6,1.3,(-.6,-.5),"mad",(-165,-110),(165,30))
