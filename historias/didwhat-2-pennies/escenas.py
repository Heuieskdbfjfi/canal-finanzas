"""He Did What? #2: 2.987 dólares en monedas de un centavo (Lebanon, Virginia, 2017). Sin nombre: Nickel cuenta el papel y Dime es la ventanilla."""
from atrezo import *
CENT,DEUDA,MARTILLOS,CARROS=298745,2987.14,440,400
assert abs(CENT/100-DEUDA)<.35 and MARTILLOS+CARROS==840
COB,COB2,OFI=hx("D9824A"),hx("A95A2C"),hx("CFE0C3")
def cent(c,x,y,r=26,a=0):
    en(c,x,y,r/26,a);c.arc(3,3,26,0,7);path_fs(c,COB2,6);c.arc(0,0,26,0,7);path_fs(c,COB,6);c.arc(0,0,17,0,7);path_fs(c,None,3,COB2);c.restore()
def monton(c,x,y,w,h,r=30,sem=0):
    """montaña de centavos con base en y"""
    c.move_to(x-w/2,y);c.curve_to(x-w*.3,y-h*.6,x-w*.14,y-h,x,y-h);c.curve_to(x+w*.14,y-h,x+w*.3,y-h*.6,x+w/2,y);c.close_path();path_fs(c,COB2,14)
    n=int(h/(r*1.05))
    for j in range(n):
        v=1-j/max(1,n);an=w*(.06+.88*v**1.45);m=max(1,int(an/(r*1.75)))
        for i in range(m): cent(c,x-an/2+an*(i+.5)/m+((i*7+j*3+sem)%5-2)*3,y-12-j*r*1.05,r,i+j)
def carro(c,x,y,s=1,tem=0):
    en(c,x,y,s,tem);monton(c,0,-150,330,170,26);c.move_to(-190,-160);c.line_to(190,-160);c.line_to(120,-45);c.line_to(-120,-45);c.close_path();path_fs(c,RED,13);c.set_source_rgb(*INK);c.set_line_width(24);c.set_line_cap(1);c.move_to(130,-120);c.line_to(275,-165);c.stroke();c.set_source_rgb(*MAD);c.set_line_width(10);c.move_to(130,-120);c.line_to(275,-165);c.stroke()
    c.set_source_rgb(*INK);c.set_line_width(16);c.move_to(80,-45);c.line_to(110,0);c.stroke();c.arc(-85,-34,36,0,7);path_fs(c,NOCHE,11);c.arc(-85,-34,13,0,7);path_fs(c,GRIS,6);c.restore()
def ofi(c,t,col=OFI):
    bg(c,col,t);rr(c,300,590,480,96,18);path_fs(c,NOCHE,13);txt(c,"TAX DESK",540,662,72,BUT)
def mostr(c,x,y,w=620,h=230): rr(c,x-w/2,y-h-50,w,54,14);path_fs(c,MAD,13);c.rectangle(x-w/2+28,y-h,w-56,h);path_fs(c,MAD2,13)
def martillo(c,x,y,s,a): en(c,x,y,s,a);rr(c,-12,-190,24,200,8);path_fs(c,MAD,9);rr(c,-62,-235,124,64,12);path_fs(c,GRIS,11);c.restore()
def rollo(c,x,y,s=1,a=0): en(c,x,y,s,a);rr(c,-78,-30,156,60,12);path_fs(c,hx("F2D6B0"),10);c.rectangle(-34,-30,68,60);path_fs(c,RED,7);c.restore()
@es_("ventanilla")
def _(c,p,t):
    d=p.get("d",0);ofi(c,t);coin(c,"D",800,1330,1.25,t,(-.8,.2),"flat",(-160,60),(160,60),talk=p.boca("D"));mostr(c,780,1500,560)
    n=99 if d else int(max(0,p.t-.7)*26)
    for i in range(min(n,44)): cent(c,560+(i*61)%400,1212-(i//11)*20-(i*13)%12,24,i)
    if not d and p.t>.7:
        for i in range(8): q=((p.t*2.1+i*.125)%1);cent(c,400+250*q,960+260*q*q-60*q,24,q*8)
    a=ez((p.t-.45)/.35) if not d else 1;coin(c,"N",260,1530,1.15,t,(.8,0),"happy" if p.boca("K")<.05 else "flat",(-220,-60),(150,-110),talk=p.boca("K"));en(c,400,1050-20,1,1.9*a-.2);rr(c,-95,-170,190,230,30);path_fs(c,hx("B8C7E8"),13);txt(c,"¢",0,-15,130,COB2);c.restore()
    if not d and p.t<2: letrero(c,"Virginia, US, 2017",270,760,50,WHITE,INK)
@es_("monton")
def _(c,p,t):
    bg(c,SKY,t);u=ez(p.t/1.6);monton(c,540,1510,1150*u+20,480*u+40,34);k=pop((p.t-1.5)/.25) if p.t>1.5 else 0
    coin(c,"N",540,1510-480*u-10,.78,t,(0,-.2),"happy",(-200,-170),(200,-170));letrero(c,"$2,987",540,1330,190,WHITE,RED,-.04,k);coin(c,"D",915,1690,.95,t,(-.6,-.9),"panic")
@es_("carretillas")
def _(c,p,t):
    bg(c,MINT,t)
    P_=((250,1060,.78),(800,1060,.78),(250,1330,.85),(800,1330,.85),(540,1640,1.0))
    for i,(x,y,s) in enumerate(P_):
        k=ez((p.t-.02-i*.1)/.28);carro(c,x-(1-k)*1200*(1 if i%2==0 else -1),y,s,math.sin(t*9+i)*.02)
        if p.t>2.1+i*.17: letrero(c,str(i+1),x-20*s,y-250*s-30,72,BUT,INK,0,pop((p.t-2.1-i*.17)/.15))
    letrero(c,f"{CENT:,}",540,650,124,NOCHE,BUT,-.02,pop((p.t-.1)/.25) if p.t>.1 else 0)
@es_("porque")
def _(c,p,t): bg(c,CORAL,t);[cent(c,(i*173)%1080,1540+(i*37)%360,34,i) for i in range(46)];coin(c,"D",540,1540,2.4,t,(0,-.1),"flat",(-165,20),(165,20),talk=p.boca("D"))
@es_("espera")
def _(c,p,t):
    bg(c,LILA,t);x,y=790,860;c.arc(x,y,185,0,7);path_fs(c,WHITE,17);c.set_source_rgb(*INK);c.set_line_cap(1)
    for i in range(12): a=i*math.pi/6;c.set_line_width(10);c.move_to(x+math.cos(a)*150,y+math.sin(a)*150);c.line_to(x+math.cos(a)*165,y+math.sin(a)*165);c.stroke()
    q=cl(p.t/2.2);c.move_to(x,y);c.arc(x,y,140,-math.pi/2,-math.pi/2+q*2*math.pi*.999);c.close_path();c.set_source_rgba(*RED,.45);c.fill()
    for a,l_,w in((q*math.pi*2,130,14),(q*math.pi/6+1,85,19)): c.set_source_rgb(*INK);c.set_line_width(w);c.move_to(x,y);c.line_to(x+math.sin(a)*l_,y-math.cos(a)*l_);c.stroke()
    coin(c,"N",370,1520,1.5,t,(.5,-.3),"mad" if p.boca("K")<.05 else "flat",(-235,60),(205,-30),talk=p.boca("K"));en(c,370+205*1.5,1520-465-40,1.35,-.15);rr(c,-46,-90,92,180,20);path_fs(c,NOCHE,11);rr(c,-34,-72,68,136,8);path_fs(c,MINT,6);txt(c,"HOLD",0,8,23);c.restore();coin(c,"D",900,1560,.95,t,(-.4,-.8),"smug")
@es_("martillos")
def _(c,p,t):
    bg(c,BUT,t);on=p.t>1.6
    for i in range(6): rollo(c,170+i*148,1130+(i%2)*26-(0 if on else abs(math.sin(t*6+i))*20),1.05,(i%3-1)*.25)
    rr(c,40,1190,1000,50,14);path_fs(c,MAD,13);c.rectangle(80,1240,920,260);path_fs(c,MAD2,13)
    if on:
        for i in range(11):
            f=i//6;x=110+(i%6)*170+f*85;y=1530+f*210;k=pop((p.t-1.6-i*.05)/.2) if p.t>1.6+i*.05 else 0;h=math.sin(p.t*18+i*1.3)
            if k: gente(c,x,y,.95*k,t+i,i,"happy",(0,-.8),0,1,("gorra",None,"boina")[i%3]);martillo(c,x+112,y-190,.62*k,.25+h*.55)
        for i in range(14): q=((p.t*1.6+i*.071)%1);cent(c,540+(i-7)*75*(.6+q*.6),1120-math.sin(q*math.pi)*330,24,q*7)
        letrero(c,"11 people",540,680,120,CORAL,WHITE,-.03,pop((p.t-1.9)/.25) if p.t>1.9 else 0)
    else: coin(c,"N",300,1720,.9,t,(.3,-.9),"flat");coin(c,"D",830,1720,1.05,t,(-.3,-.9),"smug")
@es_("recibo")
def _(c,p,t):
    k=p.get("k",0);bg(c,AGUA,t);rr(c,190,590,700,620,18);path_fs(c,WHITE,15);txt(c,"RECEIPT",540,695,88)
    for i,(a,b,y,q) in enumerate((("11 people",f"${MARTILLOS}",850,.5),("wheelbarrows",f"${CARROS}",990,2.3))):
        if k and p.t>q: txt(c,a,230,y,50,INK,al=0);txt(c,b,850,y,92,RED,al=1)
    coin(c,"N",240,1590,.95,t,(.4,-.9),"happy" if k and p.boca("K")<.05 else "flat",(-210,-60),(215,-130),talk=p.boca("K"));coin(c,"D",840,1590,1.2,t,(-.4,-.8),"flat",(-165,-60),None,talk=p.boca("D"))
@es_("maquina")
def _(c,p,t):
    bg(c,CORAL if p.t<2.6 else UVA,t)
    if p.t<2.6:
        j=p.t>1.5;q=math.sin(t*50)*(9 if j else 2);en(c,540+q,1500);rr(c,-280,-640,560,640,40);path_fs(c,hx("B8C7E8"),17);c.move_to(-200,-640);c.line_to(-300,-800);c.line_to(300,-800);c.line_to(200,-640);c.close_path();path_fs(c,GRIS,15);rr(c,-200,-540,400,170,18);path_fs(c,NOCHE,12);txt(c,"JAM!" if j and int(t*7)%2 else ("ERROR" if j else "..."),0,-420,100,RED if j else MINT);rr(c,-130,-250,260,80,16);path_fs(c,NOCHE,11);c.restore()
        for i in range(16): cent(c,300+i*32,700-(i*17)%46,28,i)
        if j: [(c.arc(540+math.sin(i*2+t*2)*140,640-((p.t*190+i*60)%330),46+i*5,0,7),c.set_source_rgba(.35,.36,.45,.45),c.fill()) for i in range(5)]
    else:
        monton(c,540,1290,900,430,30);rr(c,40,1290,1000,50,14);path_fs(c,MAD,13);c.rectangle(80,1340,920,190);path_fs(c,MAD2,13);coin(c,"D",540,1700,1.35,t,(math.sin(t*8)*.8,-.5),"panic" if p.t>4 else "flat",(-170,-150+math.sin(t*14)*24),(170,-150-math.sin(t*14)*24));[gente(c,x,1690,1.15,t+x,i,"flat",(0,-.8),0,1) for i,x in enumerate((170,910))]
        letrero(c,"7 hours",540,690,150,BUT,INK,-.04,pop((p.t-3.9)/.25) if p.t>3.9 else 0)
@es_("cuentas")
def _(c,p,t):
    k=p.get("k",0);ofi(c,t);monton(c,540,1500,760,420,30);coin(c,"D",830,1540,1.35,t,(-.8,-.3),"flat",(-165,-40),(165,40),talk=p.boca("D"));coin(c,"N",270,1540,1.2,t,(.7,-.2) if not k else (0,-.4),"flat" if not k or p.boca("K")>.05 else "happy",(-220,40 if not k else -170),(220,40 if not k else -170),talk=p.boca("K"));letrero(c,f"${MARTILLOS+CARROS}",540,840,170,RED,WHITE,-.05,1 if k else (pop((p.t-1.5)/.22) if p.t>1.5 else 0) if 0 else (1 if k else (pop((p.t-.5)/.22) if p.t>.5 else 0)))
@es_("mini")
def _(c,p,t):
    bg(c,SKY,0);monton(c,540,1740,1150,760,42);coin(c,"N",540,1160,.85,1.3,(0,.1),"happy",(-215,-180),(215,-180));coin(c,"D",880,1850,1.35,1.3,(-.6,-.8),"panic");carro(c,230,1860,1.15)
