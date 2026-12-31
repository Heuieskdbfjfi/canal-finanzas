"""What If #3: oro Tudor bajo la valla (New Forest, Inglaterra, 2020; vendido en 2025). La pareja no es famosa: no se la nombra ni se la dibuja; Nickel y Dime hacen su papel."""
from atrezo import *
MONEDAS,CHF,USD=70,403100,504168;assert 490000<USD<510000
HIERBA,TIERRA,ORO=hx("7FC06B"),hx("8A5A3C"),hx("FFC93C")
def oro(c,x,y,r=40,a=0,cara=1):
    en(c,x,y,r/40,a);c.arc(4,4,40,0,7);path_fs(c,hx("D99A1E"),8);c.arc(0,0,40,0,7);path_fs(c,ORO,8);c.arc(0,0,29,0,7);path_fs(c,None,4,hx("D99A1E"))
    if cara: corona(c,0,18,.17)
    c.restore()
def jardin(c,t,cielo=SKY,suelo=1180):
    bg(c,cielo,t,3000);en(c,850,640,.6);c.set_source_rgba(1,1,1,.8);[(c.arc(q,w,r_,0,7),c.fill()) for q,w,r_ in((0,0,60),(70,10,44),(-70,12,44))];c.restore();c.rectangle(-50,suelo,1200,900);path_fs(c,HIERBA,14)
def valla(c,x,y,n,rota=None):
    for w in(-250,-120): rr(c,x-30,y+w,n*118+30,34,8);path_fs(c,MAD,11)
    for i in range(n):
        en(c,x+45+i*118,y,1,0 if i!=rota else .55);c.move_to(-42,0);c.line_to(-42,-310);c.line_to(0,-360);c.line_to(42,-310);c.line_to(42,0);c.close_path();path_fs(c,WHITE,12);c.restore()
def hoyo(c,x,y,s=1,n=9):
    en(c,x,y,s);c.save();c.scale(1,.32);c.arc(0,0,250,0,7);c.restore();path_fs(c,hx("4A2E20"),14)
    for i in range(n): oro(c,-150+(i*83)%300,-8+(i*37)%46-20*(i%2),44,i)
    c.restore()
def pala(c,x,y,s=1,a=0):
    en(c,x,y,s,a);rr(c,-12,-330,24,260,8);path_fs(c,MAD,10);rr(c,-46,-360,92,34,14);path_fs(c,MAD,10);c.move_to(-60,-80);c.line_to(60,-80);c.curve_to(60,0,30,50,0,64);c.curve_to(-30,50,-60,0,-60,-80);c.close_path();path_fs(c,GRIS,11);c.restore()
def tel(c,x,y,s=1,a=0): en(c,x,y,s,a);rr(c,-46,-90,92,180,20);path_fs(c,NOCHE,11);rr(c,-34,-72,68,136,8);path_fs(c,SKY,6);c.restore()
@es_("hoyo")
def _(c,p,t):
    d=p.get("d",0);jardin(c,t);valla(c,-30,1190,10);hoyo(c,560,1500,1.15)
    if not d:
        for i in range(6): q=(p.t*1.1+i*.17)%1;oro(c,560+(i-2.5)*110*q,1480-math.sin(q*math.pi)*420,36,q*6)
    coin(c,"N",240,1480,1.1,t,(.6,.4) if not d else (.9,-.1),"happy" if p.boca("K")<.05 else "flat",(-215,-60),(230,-190+math.sin(t*12)*16),talk=p.boca("K"));pala(c,430,1470,1.0,.3)
    coin(c,"D",870,1500,1.3,t,(-.7,.3) if not d else (-.8,-.2),"flat",(-160,40),(160,-90) if d else None,talk=p.boca("D"))
    if d: tel(c,870+160*1.3,1500-220*1.3-90*1.3-60,.9,.1)
    elif p.t<2.4: letrero(c,"England, 2020",540,630,60,WHITE,INK)
@es_("nadie")
def _(c,p,t):
    jardin(c,t,LILA);valla(c,-30,1190,10);hoyo(c,800,1480,1.0,7);coin(c,"N",430,1500,1.6,t,(.6,.2),"panic",(-245,-170),(245,-170),talk=p.boca("K"))
@es_("ley")
def _(c,p,t):
    bg(c,AGUA,t);puesto_=hoja_(c,400,970,1.9,-.03,"TREASURE",3,"REPORT IT",1,pop((p.t-2.05)/.2) if p.t>2.05 else 0)
    if p.t>2.6: k=pop((p.t-2.6)/.25);en(c,830,860,k,.05);rr(c,-150,-170,300,320,24);path_fs(c,WHITE,14);rr(c,-150,-170,300,80,24);path_fs(c,RED,12);txt(c,"14",0,60,170,INK);txt(c,"days",0,122,60,INK);c.restore()
    coin(c,"N",200,1680,.75,t,(.5,-.9),"flat");coin(c,"D",880,1680,1.0,t,(-.5,-.9),"smug");letrero(c,"Treasure Act, 1996",560,1375,54,WHITE,INK)
@es_("olvido")
def _(c,p,t):
    jardin(c,t,BUT);valla(c,-30,1190,10);x=430+math.sin(t*5)*8;coin(c,"N",x,1500,1.5,t,(.9,-.3),"smug" if p.boca("K")<.05 else "flat",(-150,150),(160,150),talk=p.boca("K"));[oro(c,x+q,1500-w,40,q) for q,w in((-190,235),(-130,205),(200,225),(140,200))];coin(c,"D",900,1560,.9,t,(-.8,-.6),"flat")
@es_("reja")
def _(c,p,t):
    bg(c,GRIS,t);coin(c,"N",400,1500,1.35,t,(.3,-.2),"panic",(-190,20),(190,20));b=ez((p.t-.1)/.18)
    for i in range(6): rr(c,40+i*130,-1000*(1-b)+570,32,940,14);path_fs(c,AZUL,11)
    c.rectangle(10,-1000*(1-b)+570,720,38);path_fs(c,AZUL,11);coin(c,"D",890,1520,1.25,t,(-.8,-.3),"flat",(-160,-40),None,talk=p.boca("D"));letrero(c,"+ unlimited fine",700,760,66,RED,WHITE,-.04,pop((p.t-.75)/.25) if p.t>.75 else 0)
@es_("llama")
def _(c,p,t):
    bg(c,CORAL,t);coin(c,"N",540,1520,1.85,t,(.0,.0),"panic" if p.boca("K")<.05 else "flat",(-245,60),(214,-20),talk=p.boca("K"));tel(c,540+212*1.85,1520-310*1.85-20*1.85,1.5,-.15)
@es_("tudor")
def _(c,p,t):
    bg(c,UVA,t);n=int(cl((p.t-1.5)/1.0)*28)
    for i in range(n): oro(c,150+(i%7)*130,730+(i//7)*130,52,(i*7%5-2)*.15)
    if p.t<1.6: letrero(c,"New Forest, England",540,800,70,WHITE,INK);casa(c,540,1230,.6)
    coin(c,"N",200,1640,.72,t,(.4,-.9),"happy",(-200,-150),(200,-150));coin(c,"D",890,1640,.95,t,(-.4,-.9),"flat");letrero(c,f"{MONEDAS} coins",560,1290,96,BUT,INK,-.03,pop((p.t-1.6)/.25) if p.t>1.6 else 0)
def castillo(c,x,y,s):
    en(c,x,y,s);c.rectangle(-260,-330,520,330);path_fs(c,hx("B9C2D8"),14)
    for i in range(5): c.rectangle(-260+i*116,-390,58,62);path_fs(c,hx("B9C2D8"),12)
    for q in(-330,330): c.rectangle(q-75,-460,150,460);path_fs(c,hx("A5AFC9"),14);c.move_to(q-100,-460);c.line_to(q,-640);c.line_to(q+100,-460);c.close_path();path_fs(c,RED,13)
    c.arc(0,-130,75,math.pi,0);c.line_to(75,0);c.line_to(-75,0);c.close_path();path_fs(c,MAD2,13);c.restore()
@es_("epoca")
def _(c,p,t):
    k=p.get("k",0);bg(c,hx("F2C893"),t,3000);castillo(c,650,1190,.95);c.rectangle(-50,1185,1200,800);path_fs(c,HIERBA,14);hoyo(c,620,1470,.9,6);coin(c,"N",240,1530,1.0,t,(.7,.1) if not k else (.2,-.9),"happy" if not k else "flat",(-215,-60),(225,-110),talk=p.boca("K"));corona(c,240,1530-500,.95,-.05);coin(c,"D",900,1530,1.05,t,(-.6,-.2),"flat")
    if p.t<2.4 and not k: letrero(c,"about 1537",300,650,66,WHITE,INK)
    if p.t>2.6 or k: letrero(c,"£26",300 if not k else 420,740,170,BUT,INK,-.05,1 if k else pop((p.t-2.6)/.25))
@es_("subasta")
def _(c,p,t):
    bg(c,hx("8A2F5B"),t);a=p.t
    if a<3.45:
        rr(c,130,680,820,560,20);path_fs(c,GRIS,15);c.move_to(80,690);c.line_to(540,560);c.line_to(1000,690);c.close_path();path_fs(c,WHITE,15);txt(c,"MUSEUM",540,790,92);[(rr(c,190+i*170,830,70,410,10),path_fs(c,WHITE,11)) for i in(0,1,3,4)];letrero(c,"no buyer",540,1040,100,RED,WHITE,-.06,pop((a-2.45)/.25) if a>2.45 else 0)
        coin(c,"N",220,1540,.8,t,(.4,-.9),"flat",(-200,-60),(210,-160));coin(c,"D",870,1540,1.05,t,(-.4,-.9),"flat")
    else:
        g=ez((a-3.45)/1.3);letrero(c,f"${USD*g:,.0f}",540,700,140,VER,WHITE,-.02);letrero(c,"Zurich, November 2025",540,870,54,WHITE,INK)
        rr(c,330,1180,420,330,18);path_fs(c,MAD,14);h=-.7 if a<4.85 else 0;en(c,690,1160,1,h);rr(c,-230,-16,230,32,10);path_fs(c,MAD2,10);rr(c,-300,-70,110,140,16);path_fs(c,MAD,12);c.restore();[oro(c,400+i*70,1150,38,i) for i in range(2)]
        coin(c,"N",185,1540,.85,t,(.5,-.9),"happy",(-200,-190),(200,-190));coin(c,"D",890,1540,1.1,t,(-.4,-.8),"happy" if a>4.85 else "flat",(-160,-20),None)
@es_("valla")
def _(c,p,t):
    k=p.get("k",0);jardin(c,t);valla(c,-30,1260,10,5 if k and p.t>.08 else None);m=(-1.0 if not k else (.5 if p.t>.06 else -1.0))
    coin(c,"N",330,1520,1.2,t,(.8,-.1),"happy" if p.boca("K")<.05 else "flat",(-215,-40),(230,-150),talk=p.boca("K"));en(c,330+230*1.2,1520-460*1.2,1.1,m+.4);rr(c,-14,-250,28,290,8);path_fs(c,MAD,10);rr(c,-80,-310,160,80,14);path_fs(c,GRIS,12);c.restore()
    coin(c,"D",880,1520,1.25,t,(-.8,-.3),"panic" if k and p.t>.1 else "flat",(-160,20),None,talk=p.boca("D"))
    if k: [paper(c,640+q*p.t*3,1000-w*p.t*3+900*p.t*p.t,p.t*7+q,.6) for q,w in((120,160),(-60,220),(60,100))] if 0 else None
@es_("mini")
def _(c,p,t):
    jardin(c,0,SKY,1150);valla(c,-30,1160,10,4);hoyo(c,540,1640,1.75,11);coin(c,"N",200,1500,1.0,1.3,(.7,.5),"happy",(-200,-190),(210,-190));coin(c,"D",900,1480,1.2,1.3,(-.7,.5),"panic",(-160,-110),(150,-110));[oro(c,x,y,66,a) for x,y,a in((420,1330,.3),(640,1260,-.4),(540,1080,.1))]
