"""He Did What? #3: los billetes falsos de un dólar de «Mister 880» (Nueva York, 1938-1948). Sin nombre ni cara real y sin explicar cómo se hace."""
from atrezo import *
SEP,VB,LAD=hx("E9D3A6"),hx("BFE3C4"),hx("B5694B")
def dolar(c,x,y,s=1,a=0,mal=1,ojo=0):
    """billete inventado y mal hecho: nada que ver con uno de verdad"""
    en(c,x,y,s,a);rr(c,-330,-160,660,320,20);path_fs(c,VB,15);rr(c,-300,-130,600,260,12);path_fs(c,None,7,VER);c.arc(0,-10,96,0,7);path_fs(c,WHITE,9)
    c.arc(6,-14,62,0,7);path_fs(c,hx("F1D3B0"),7);[(c.arc(q,-24+(6 if q>0 else 0),r_,0,7),path_fs(c,INK,0)) for q,r_ in((-18,8),(30,11))];c.set_source_rgb(*INK);c.set_line_width(7);c.move_to(-18,18);c.curve_to(0,4,16,30,38,12);c.stroke();[(c.arc(-58+i*21,-66-(i%2)*8,19,0,7),path_fs(c,WHITE,6)) for i in range(7)]
    for q in(-1,1): txt(c,"$1",q*212,-20+q*9,104,VER)
    rr(c,-175,92,350,56,10);path_fs(c,WHITE,7);txt(c,"WAHSINGTON" if mal else "WASHINGTON",0,136,44,INK);c.restore()
def mini_d(c,x,y,s=1,a=0): billete(c,x,y,s,a,1,"$1")
def tienda_(c,t,col=SEP):
    bg(c,col,t);rr(c,70,600,940,330,18);path_fs(c,MAD,13)
    for j in(0,1):
        for i in range(9): rr(c,100+i*100,625+j*150,72,112,10);path_fs(c,(CORAL,MINT,SKY,BUT,LILA)[(i*3+j)%5],9);rr(c,108+i*100,670+j*150,56,30,5);path_fs(c,WHITE,5)
    rr(c,60,1300,960,52,14);path_fs(c,MAD,13);c.rectangle(95,1352,890,170);path_fs(c,MAD2,13)
def edif(c,x,y,w,h,col,i=0):
    c.rectangle(x,y-h,w,h);path_fs(c,col,13)
    for a in range(int(w//85)):
        for b in range(int(h//140)): rr(c,x+28+a*85,y-h+36+b*140,46,74,6);path_fs(c,BUT if (a*2+b+i)%3 else NOCHE,7)
def prensa(c,x,y,s,t):
    en(c,x,y,s);c.rectangle(-170,-60,340,60);path_fs(c,AZUL,13);rr(c,-150,-300,46,250,8);path_fs(c,AZUL,12);rr(c,104,-300,46,250,8);path_fs(c,AZUL,12);rr(c,-170,-340,340,56,14);path_fs(c,AZUL,13);h=abs(math.sin(t*4))*60;c.rectangle(-14,-290,28,90+h);path_fs(c,GRIS,9);rr(c,-90,-205+h,180,50,10);path_fs(c,RED,12);en(c,0,-340,1,math.sin(t*4)*.5);c.set_source_rgb(*INK);c.set_line_width(22);c.set_line_cap(1);c.move_to(-120,-30);c.line_to(120,-30);c.stroke();[(c.arc(q,-30,22,0,7),path_fs(c,RED,8)) for q in(-120,120)];c.restore();c.restore()
@es_("billete1")
def _(c,p,t):
    d=p.get("d",0);bg(c,CORAL if not d else SKY,t);dolar(c,540,860,1.42,math.sin(t*2)*.02)
    if d:
        k=pop((p.t-.35)/.25) if p.t>.35 else 0
        if k: en(c,540,860+118*1.42,k);c.save();c.scale(1,.27);c.arc(0,0,300,0,7);c.restore();c.set_source_rgb(*RED);c.set_line_width(16);c.stroke();c.restore()
    coin(c,"N",300,1650,1.05,t,(.2,-.9),"happy" if p.boca("K")<.05 and not d else "flat",(-215,-150),(215,-150),talk=p.boca("K"));coin(c,"D",820,1650,1.3,t,(-.3,-.9),"flat",(-165,-20),(165,-100) if d else None,talk=p.boca("D"))
    if not d: letrero(c,"New York, 1938",540,600,56,WHITE,INK)
@es_("tienda")
def _(c,p,t):
    tienda_(c,t);gente(c,790,1300,2.0,t,3,"happy",(-.6,.2),0,0,"gorra");u=ease((p.t-.35)/.5);mini_d(c,430+250*u,1130-120*math.sin(u*3.14)+60*u,.62,-.1+u*.2);coin(c,"N",260,1540,1.15,t,(.8,-.1),"smug" if p.boca("K")<.05 else "flat",(-215,60),(220,-60 if u>.6 else -120),talk=p.boca("K"))
@es_("calle")
def _(c,p,t):
    bg(c,hx("9FD0E8"),t);[edif(c,x,1500,w,h,hx(q),i) for i,(x,w,h,q) in enumerate(((-20,230,760,"B5694B"),(215,190,620,"C98A5B"),(410,250,840,"A85C44"),(665,190,680,"D9A066"),(860,240,790,"B5694B")))]
    an=1938+min(10,int(cl(p.t/1.6)*10));letrero(c,str(an),540,655,150,NOCHE,BUT,-.02)
    for i in range(4): gente(c,150+i*265,1530,1.15,t+i,i,"happy",(0,-.7),0,1,("gorra",None,"boina","corbata")[i]);k=pop((p.t-1.9-i*.18)/.2) if p.t>1.9+i*.18 else 0;mini_d(c,150+i*265,1235,.55*k+.001,(-.1,.1)[i%2])
    coin(c,"N",300,1770,.75,t,(.3,-.9),"happy");coin(c,"D",790,1770,.95,t,(-.3,-.9),"flat")
@es_("archivo")
def _(c,p,t):
    bg(c,hx("5B6285"),t);en(c,540,980,1,-.02);c.move_to(-400,-330);c.line_to(-130,-330);c.line_to(-90,-270);c.line_to(400,-270);c.line_to(400,300);c.line_to(-400,300);c.close_path();path_fs(c,hx("F2D08A"),17);rr(c,-340,-200,680,150,12);path_fs(c,WHITE,11);txt(c,"US SECRET SERVICE",0,-100,62);txt(c,"suspect: ?",0,50,70,INK)
    if p.t>3.0: k=pop((p.t-3.0)/.22);en(c,20,190,k,-.1);rr(c,-200,-95,400,190,20);path_fs(c,WHITE,17,RED);txt(c,"880",0,56,160,RED);c.restore()
    c.restore();coin(c,"D",830,1640,1.15,t,(-.6,-.9),"flat",(-165,-60),None);lupa=1;x=300+math.sin(t*2)*60;c.set_source_rgb(*INK);c.set_line_width(34);c.set_line_cap(1);c.move_to(x+70,1500);c.line_to(x+160,1610);c.stroke();c.arc(x,1430,105,0,7);c.set_source_rgba(.8,.93,1,.55);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(22);c.stroke()
@es_("mapa")
def _(c,p,t):
    c.set_source_rgb(*NOCHE);c.paint();c.rectangle(0,1500,W,420);c.set_source_rgba(0,0,0,.3);c.fill();rr(c,90,580,900,640,18);path_fs(c,hx("D9A066"),16);X=((230,720),(480,680),(760,740),(300,980),(560,1060),(830,980));c.set_source_rgb(*RED);c.set_line_width(9)
    for a,b in((0,1),(1,2),(0,3),(3,4),(4,5),(2,5),(1,4)): c.move_to(*X[a]);c.line_to(*X[b])
    c.stroke();[(mini_d(c,x,y,.5,(i%3-1)*.12)) for i,(x,y) in enumerate(X)];letrero(c,"MASTERMIND?",540,870,84,WHITE,RED,-.04,pop((p.t-.9)/.25) if p.t>.9 else 0);coin(c,"D",790,1540,1.35,t,(-.7,-.4),"flat",(-165,-60),None,talk=p.boca("D"));coin(c,"N",270,1540,.95,t,(.5,-.7),"smug")
@es_("cocina")
def _(c,p,t):
    bg(c,MINT,t);rr(c,70,620,250,230,14);path_fs(c,SKY,14);c.set_source_rgb(*INK);c.set_line_width(10);c.move_to(195,620);c.line_to(195,850);c.stroke();rr(c,560,1230,480,46,12);path_fs(c,WHITE,13);c.rectangle(590,1276,420,224);path_fs(c,hx("F3E3C8"),13);prensa(c,800,1230,1.15,t);[mini_d(c,640+i*120,1420-(i%2)*30,.42,-.15+i*.15) for i in range(3)]
    coin(c,"N",310,1520,1.35,t,(.5,-.2),"happy" if p.boca("K")<.05 else "flat",(-230,-150),(230,-60),talk=p.boca("K"));letrero(c,"$15 a week",600,720,100,BUT,INK,-.04,pop((p.t-.45)/.25) if p.t>.45 else 0)
@es_("fuego")
def _(c,p,t):
    bg(c,NOCHE,t);edif(c,40,1500,560,900,LAD,1);f=p.t>1.3
    for i,(x,y) in enumerate(((150,840),(320,800),(470,850))):
        h=120+40*math.sin(t*9+i*2);c.move_to(x-62,y);c.curve_to(x-80,y-h*.6,x-10,y-h*.5,x,y-h*1.5);c.curve_to(x+20,y-h*.6,x+80,y-h*.5,x+62,y);c.close_path();path_fs(c,CORAL,12);c.move_to(x-30,y);c.curve_to(x-36,y-h*.4,x,y-h*.3,x,y-h*.75);c.curve_to(x+6,y-h*.3,x+36,y-h*.4,x+30,y);c.close_path();path_fs(c,BUT,0)
    if f:
        gente(c,420,1130,1.25,t,0,"flat",(.7,0),0,1,"gorra")
        for i in range(5):
            q=cl((p.t-1.7-i*.22)/.9)
            if 0<q<1: x=520+340*q;y=1050-220*math.sin(q*2.2)+520*q*q;en(c,x,y,.55,q*6+i);(prensa(c,0,150,1,0) if i==0 else (rr(c,-90,-70,180,140,12),path_fs(c,(MAD,UVA,VER,NAR)[i-1],13)));c.restore()
    c.set_source_rgb(*INK);c.set_line_width(5);coin(c,"N",830,1560,.95,t,(-.6,-.9),"panic",(-215,-170),(215,-170));coin(c,"D",250,1700,1.0,t,(.5,-.9),"flat")
@es_("nieve")
def _(c,p,t):
    k=p.get("k",0);bg(c,hx("9FC6EA"),t,3000);edif(c,-20,1240,330,560,LAD);edif(c,820,1240,300,640,hx("A85C44"),1);c.move_to(-50,1230);c.curve_to(250,1160,500,1260,760,1190);c.curve_to(900,1160,1000,1210,1130,1190);c.line_to(1130,2000);c.line_to(-50,2000);c.close_path();path_fs(c,WHITE,14)
    for i in range(26): c.arc((i*211+math.sin(t+i)*40)%1080,560+(i*97+t*110)%1000,9,0,7);c.set_source_rgba(1,1,1,.95);c.fill()
    [gente(c,500+i*190,1500-(i%2)*30,1.15,t+i,i,"happy",(-.4,.3) if not k else (-.9,0),0,i==1,("gorra","boina",None)[i]) for i in range(3)]
    en(c,690,1240,1.0,math.sin(t*3)*.05);rr(c,-150,-80,300,160,14);path_fs(c,hx("A9B4C8"),14);txt(c,"1$",0,30,104,AZUL);c.restore()
    if k or p.t>1.2: coin(c,"N",240,1560,1.1,t,(.8,-.1),"panic" if k else "happy",(-215,60),(220,-90 if p.t<.75 else 60),talk=p.boca("K"))
@es_("juez")
def _(c,p,t):
    d=p.get("d",0);bg(c,hx("8A2F5B"),t);rr(c,250,1040,580,470,20);path_fs(c,MAD2,15);rr(c,210,1000,660,64,16);path_fs(c,MAD,14);coin(c,"D",540,1010,1.35,t,(-.3,.5) if not d else (0,.1),"flat",(-160,30),(170,-40+(0 if d else abs(math.sin(p.t*5))*30)),talk=p.boca("D"));en(c,540+170*1.35,1010-260*1.35,.9,.6);rr(c,-14,-120,28,150,8);path_fs(c,MAD,9);rr(c,-75,-180,150,76,14);path_fs(c,MAD,12);c.restore()
    coin(c,"N",190,1640,.85,t,(.6,-.9),"panic",(-200,60),(200,60))
    if not d: letrero(c,"1 year + 1 day",600,1230,88,WHITE,INK,-.03,pop((p.t-.9)/.25) if p.t>.9 else 0);letrero(c,"+ fine",700,1390,80,RED,WHITE,.04,pop((p.t-2.0)/.25) if p.t>2 else 0)
    else: letrero(c,"FINE: $1",560,1260,170,BUT,INK,-.05,pop(p.t/.22))
@es_("paga")
def _(c,p,t):
    bg(c,hx("8A2F5B"),t);rr(c,560,1180,560,330,20);path_fs(c,MAD2,15);rr(c,520,1140,640,64,16);path_fs(c,MAD,14);coin(c,"D",830,1150,1.35,t,(-.8,.3),"flat");coin(c,"N",300,1560,1.4,t,(.7,-.3),"happy" if p.boca("K")<.05 else "flat",(-230,60),(190,-190),talk=p.boca("K"));dolar(c,430,860,.85,-.08+math.sin(t*5)*.04)
@es_("mini")
def _(c,p,t):
    bg(c,CORAL,0);dolar(c,540,980,1.5,-.05);coin(c,"N",280,1860,1.15,1.3,(.2,-.9),"happy",(-225,-210),(225,-210));coin(c,"D",850,1840,1.35,1.3,(-.3,-.9),"flat",(-165,-60),None)
