"""Expensive Oops #5: el último sueldo, 915 dólares en centavos con aceite (Peachtree City, Georgia, EE. UU., 2021). Sin nombres ni caras reales: Nickel hace de jefe y Dime de trabajadora."""
from atrezo import *
SUELDO,CENT,MULTA,GENTE=915,91500,39934,9
assert CENT/100==SUELDO and 39000<MULTA<40000
COB,COB2,ACE,GAR=hx("C97A45"),hx("8F4B25"),hx("23202E"),hx("E8B9A0")
def cent(c,x,y,r=26,a=0,ac=0):
    en(c,x,y,r/26,a);c.arc(3,3,26,0,7);path_fs(c,COB2,6);c.arc(0,0,26,0,7);path_fs(c,COB,6);c.arc(0,0,17,0,7);path_fs(c,None,3,COB2)
    if ac: c.arc(-7,-6,12,0,7);c.arc(8,8,8,0,7);c.set_source_rgba(*ACE,.85);c.fill()
    c.restore()
def charco(c,x,y,w):
    if w<=1:return
    en(c,x,y,w/300)
    for a,b,r,q in((0,0,150,.3),(-120,14,70,.34),(120,12,80,.3),(40,26,90,.3)): c.save();c.translate(a,b);c.scale(1,q);c.arc(0,0,r,0,7);c.restore();c.set_source_rgb(*ACE);c.fill()
    c.save();c.translate(-40,-12);c.scale(1,.22);c.arc(0,0,46,0,7);c.restore();c.set_source_rgba(1,1,1,.35);c.fill();c.restore()
def gota(c,x,y,r=18): c.move_to(x,y-r*2);c.curve_to(x+r*.4,y-r,x+r,y-r*.4,x+r,y);c.arc(x,y,r,0,math.pi);c.curve_to(x-r,y-r*.4,x-r*.4,y-r,x,y-r*2);c.close_path();path_fs(c,ACE,5,AZUL)
def monton(c,x,y,w,h,r=30,sem=0):
    def forma(): c.move_to(x-w/2,y);c.curve_to(x-w*.3,y-h*.6,x-w*.14,y-h,x,y-h);c.curve_to(x+w*.14,y-h,x+w*.3,y-h*.6,x+w/2,y);c.close_path()
    c.save();forma();c.clip();c.set_source_rgb(*COB2);c.paint()
    for j in range(int(h/(r*1.05))+2):
        v=y-h+j*r*1.05;an=w*min(1,.34+.75*max(0,j*r*1.05/h)**1.3);m=int(an/(r*1.75))+2
        for i in range(m): cent(c,x+(i-(m-1)/2+.5*(j%2))*r*1.75+((i*7+j*3+sem)%5-2)*3,v,r,i+j,(i*5+j*3)%3==0)
    c.restore();forma();path_fs(c,None,14)
    for i in range(4):
        q=x+(i-1.5)*w*.15;l_=h*(.3+.14*((i*2+1)%3));yy=y-h*(.88 if i in(1,2) else .55);c.set_line_cap(1);c.set_source_rgb(*ACE);c.set_line_width(26);c.move_to(q,yy);c.line_to(q,yy+l_*.7);c.stroke()
def carro(c,x,y,s=1,a=0,lleno=1):
    """carretilla que mira a la derecha; rueda delante"""
    en(c,x,y,s,a)
    if lleno: monton(c,0,-150,330,170,26)
    c.move_to(-190,-165);c.line_to(190,-165);c.line_to(120,-45);c.line_to(-120,-45);c.close_path();path_fs(c,SKY2,13)
    for col,w in((INK,24),(MAD,10)): c.set_source_rgb(*col);c.set_line_width(w);c.set_line_cap(1);c.move_to(-130,-120);c.line_to(-275,-165);c.stroke()
    c.set_source_rgb(*INK);c.set_line_width(16);c.move_to(-80,-45);c.line_to(-110,0);c.stroke();c.arc(85,-34,36,0,7);path_fs(c,NOCHE,11);c.arc(85,-34,13,0,7);path_fs(c,GRIS,6);c.restore()
def calle(c,t,col=SKY,cs=.78):
    bg(c,col,t,3000);casa(c,790,1210,cs);c.rectangle(-50,1205,1200,900);path_fs(c,hx("7FC06B"),13);c.move_to(560,1205);c.line_to(1010,1205);c.line_to(1160,2000);c.line_to(-100,2000);c.close_path();path_fs(c,hx("B9BECF"),13)
def taller(c,t,col=GAR):
    bg(c,col,t);rr(c,120,600,840,560,20);path_fs(c,hx("9AA3BE"),16)
    for i in range(6): c.rectangle(130,660+i*84,820,9);c.set_source_rgba(*INK,.35);c.fill()
def rayador(c,x,y,s,tx,sz=84): en(c,x,y,s);rr(c,-190,-120,380,240,24);path_fs(c,WHITE,14);txt(c,tx,0,30,sz);c.restore()
@es_("vuelca")
def _(c,p,t):
    d=p.get("d",0);calle(c,t);u=1 if d else ez((p.t-.05)/1.1);charco(c,620,1535,300*u+120);monton(c,610,1530,120+520*u,40+270*u,30)
    a=.62 if d else .62*ez((p.t+.25)/.35);coin(c,"N",175,1500,1.02,t,(.9,.1),"happy" if p.boca("K")<.05 else "flat",(-190,20),(215,-60),talk=p.boca("K"));carro(c,420,1330,.9,a,0 if d else 1)
    if not d:
        for i in range(16): q=(p.t*1.9+i*.0625)%1;cent(c,530+150*q+(i%4)*16,1210+290*q*q,27,q*8+i,i%2)
    coin(c,"D",905,1560,1.2,t,(-.8,.3),"flat" if d else "panic",(-170,40 if not d else -130),(165,40),talk=p.boca("D"))
    if d: cent(c,905-170*1.2,1560-220*1.2-130*1.2-30,46,.2,1);gota(c,905-170*1.2,1100+((p.t*1.3)%1)*300,20)
    elif p.t<2: letrero(c,"Georgia, US, 2021",300,620,52,WHITE,INK)
@es_("sueldo")
def _(c,p,t):
    bg(c,LILA,t)
    if 1:
        rr(c,210,640,660,400,20);path_fs(c,WHITE,15);txt(c,"PAYCHECK",540,750,92);k=pop((p.t-1.45)/.25) if p.t>1.45 else 0
        if k: letrero(c,f"${SUELDO}",540,900,170,VER,WHITE,-.03,k)
        coin(c,"N",250,1530,1.0,t,(.4,-.8),"smug",(-210,20),(210,-150));coin(c,"D",830,1530,1.3,t,(-.4,-.8),"happy")
@es_("barril")
def _(c,p,t):
    bg(c,LILA,t);o=p.get("o",0)
    if 1:
        u=1 if o else ez((p.t+.05)/.4);charco(c,540,1520,620*cl((p.t-.3)/.4)*o);monton(c,540,1510,300+660*u,150+450*u,34)
        if o:
            q=p.t;en(c,760,690,1,-.9-.5*ez(q/.3));rr(c,-90,-130,180,260,26);path_fs(c,ACE,13,AZUL);txt(c,"OIL",0,24,80,BUT);c.restore()
            c.set_source_rgb(*ACE);c.set_line_cap(1);c.set_line_width(44);c.move_to(640,760);c.curve_to(570,760,545,830,540,760+cl(q/.35)*160);c.stroke()
        letrero(c,f"{CENT:,} pennies",540,1290,92,NOCHE,BUT,-.02,1 if o else (pop((p.t-.25)/.2) if p.t>.25 else 0))
        coin(c,"D",905,1700,.95,t,(-.5,-.9),"panic");coin(c,"N",185,1700,.75,t,(.5,-.9),"happy")
@es_("jefe")
def _(c,p,t):
    k=p.get("k",0);taller(c,t,BUT if not k else CORAL);letrero(c,"AUTO SHOP",540,622,84,NOCHE,BUT)
    coin(c,"N",500,1520,1.6,t,(.3,-.1),"happy" if p.boca("K")<.05 else "flat",(-240,-120+math.sin(t*12)*20*(1-k)),(240,-120-math.sin(t*12)*20*(1-k)),talk=p.boca("K"))
    for sx in(-1,1): cent(c,500+sx*240*1.6,1520-310*1.6-120*1.6-math.sin(t*12)*20*1.6*(1-k)*sx*-1*-1-50,44,.2,1)
@es_("limpia")
def _(c,p,t):
    a=p.t;bg(c,AGUA,t) 
    if a<2.3:
        j=8*math.exp(-max(0,a-.3)*6)*math.sin(t*60);rr(c,150,1390+j,780,120,26);path_fs(c,AZUL,16);monton(c,540,1395+j,700,430,32);rr(c,330,1420+j,420,70,14);path_fs(c,NOCHE,9);txt(c,"500+ lb",540,1475+j,60,MINT);letrero(c,"500 pounds",540,720,130,BUT,INK,-.03,pop((a-.25)/.25) if a>.25 else 0);coin(c,"D",900,1700,1.0,t,(-.5,-.9),"panic")
    else:
        q=a-2.3;charco(c,420,1530,700);monton(c,330,1520,600*(1-.25*cl(q/2)),330*(1-.35*cl(q/2)),30);sx=math.sin(t*9)*40;coin(c,"D",760,1500,1.45,t,(-.7,.4),"flat",(-190+sx*.5,-10),(60+sx*.5,-60))
        en(c,760-190*1.45+sx,1500-220*1.45-10,1,.35);rr(c,-13,-330,26,640,10);path_fs(c,MAD,11);rr(c,-90,290,180,46,12);path_fs(c,RED,11);[(c.rectangle(-82+i*29,334,18,50),path_fs(c,BUT,6)) for i in range(6)];c.restore()
        x,y=300,800;c.arc(x,y,150,0,7);path_fs(c,WHITE,16);h=cl(q/1.9)*7;c.move_to(x,y);c.arc(x,y,118,-math.pi/2,-math.pi/2+h/12*2*math.pi+.001);c.close_path();c.set_source_rgba(*RED,.45);c.fill();c.set_source_rgb(*INK);c.set_line_cap(1)
        for an,l_,w in((h/12*2*math.pi,74,17),(h*2*math.pi,112,11)): c.set_line_width(w);c.move_to(x,y);c.line_to(x+math.sin(an)*l_,y-math.cos(an)*l_);c.stroke()
        letrero(c,"7 hours",720,740,110,BUT,INK,.03,pop((q-1.2)/.25) if q>1.2 else 0)
@es_("puerta")
def _(c,p,t):
    taller(c,t,MINT);k=ez((p.t-.25)/.25);rr(c,420,640,420,870,16);path_fs(c,NOCHE,15);en(c,430,640);c.scale(1-.72*k,1);rr(c,0,0,400,865,16);path_fs(c,MAD,14);c.restore()
    if k>.2: gente(c,650,1500,2.3,t,4,"flat",(-.8,0),0,0,"corbata");letrero(c,"US LABOR DEPT.",610,1600,66,UVA,WHITE)
    coin(c,"N",215,1540,1.1,t,(.9,-.2),"panic" if p.t>.4 else "happy",(-200,20),(200,20));coin(c,"D",930,1560,1.0,t,(-.5,-.3),"smug")
    if p.t>1.9: hoja_(c,230,815,.95,-.06,"COURT",2,"PENNIES",pop((p.t-1.9)/.2))
    if p.t>3.1: letrero(c,"+ ???",690,730,120,RED,WHITE,.05,pop((p.t-3.1)/.2))
@es_("sudor")
def _(c,p,t): bg(c,NOCHE,t);coin(c,"N",540,1560,2.15,t,(math.sin(t*6)*.9,0),"panic",(-225,30),(225,30),talk=p.boca("K"))
@es_("fichar")
def _(c,p,t):
    bg(c,SKY,t);rr(c,110,620,470,720,26);path_fs(c,WHITE,16);txt(c,"THIS WEEK",345,720,68);D_=("Mon","Tue","Wed","Thu","Fri","Sat")
    for i,d in enumerate(D_):
        if p.t>-.1+i*.1: y=800+i*84;txt(c,d,150,y+22,50,INK,al=0);rr(c,290,y-18,240*(1 if i<5 else .7),46,14);path_fs(c,VER if i<4 else RED,9)
    if p.t>1.0: letrero(c,"extra: $0",345,1400,86,RED,WHITE,-.04,pop((p.t-1.0)/.2))
    coin(c,"D",810,1520,1.55,t,(-.7,-.1),"mad" if p.boca("D")<.05 else "flat",(-175,-90),(165,30),talk=p.boca("D"))
@es_("regla")
def _(c,p,t):
    bg(c,UVA,t);x0,y0,w=130,1060,820;u=cl((p.t-.3)/3.2)*50
    for i in range(50):
        if i<u: x=x0+(i%10)*82;y=690+(i//10)*104;rr(c,x+6,y,70,86,14);path_fs(c,BUT if i<40 else RED,9);txt(c,"$" if i<40 else "1.5",x+41,y+(62 if i<40 else 57),56 if i<40 else 38,INK if i<40 else WHITE)
    letrero(c,"40 hours",310,1275,84,BUT,INK,0,pop((p.t-2.5)/.25) if p.t>2.5 else 0);letrero(c,"then x1.5",765,1275,84,RED,WHITE,0,pop((p.t-3.0)/.25) if p.t>3.0 else 0)
    coin(c,"N",200,1760,.72,t,(.4,-.9),"panic");coin(c,"D",880,1700,1.05,t,(-.4,-.9),"smug")
@es_("factura")
def _(c,p,t):
    bg(c,hx("8A2F5B"),t);a=p.t;g=ez((a-.9)/.7);letrero(c,f"${MULTA*g:,.0f}",540,700,160,RED,WHITE,-.03,pop((a-.85)/.2) if a>.85 else 0);letrero(c,"court order, June 2023",540,870,54,WHITE,INK,0,pop((a-1.3)/.25) if a>1.3 else 0)
    for i in range(GENTE):
        q=a-1.95-i*.06
        if q>0: f=i//5;gente(c,150+(i%5)*195+f*98,1260+f*230,1.02*max(.02,pop(q/.2)),t+i,i,"happy",(0,-.5),0,1,("gorra",None)[i%2])
    if a<1.95: coin(c,"N",540,1570,1.25,t,(0,-.8),"panic",(-240,-120),(240,-120))
@es_("cobro")
def _(c,p,t):
    k=p.get("k",0);calle(c,t);dx=-260*(1-ez(p.t/.6)) if not k else 0
    coin(c,"N",175+dx,1500-abs(math.sin(t*9))*10*(1-k),1.02,t,(.9,-.1) if not k else (.6,-.5),"smug" if p.boca("K")<.05 else "flat",(-190,20),(215,-20),talk=p.boca("K"));carro(c,455+dx,1490,.95);[gota(c,430+dx+i*60,1450+((t*1.2+i*.4)%1)*50,11) for i in range(3)]
    coin(c,"D",880,1560,1.35,t,(-.8,.1),"flat",(-165,-40),(165,40),talk=p.boca("D"))
@es_("mini")
def _(c,p,t):
    calle(c,0,CORAL,.01);charco(c,540,1740,800);monton(c,540,1750,1120,640,44);coin(c,"N",540,1215,.9,1.3,(0,.3),"happy",(-215,-170),(215,-170));coin(c,"D",880,1870,1.4,1.3,(-.6,-.8),"panic")
