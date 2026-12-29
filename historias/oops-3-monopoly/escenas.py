"""Expensive Oops #3: el fraude del juego del Monopoly de McDonald's (1990s-2001). Sin logotipos ni caras reales: Nickel hace de «el guardia»."""
from atrezo import *
ACERO,AZUL2=hx("B9C2D8"),hx("2F6BD8")
def boleto(c,x,y,s=1,a=0,win=1,k=1):
    if k<=0:return
    en(c,x,y,s*k,a);rr(c,-115,-75,230,150,18);path_fs(c,BUT if win else WHITE,11);txt(c,"WIN" if win else "LOSE",0,28,84 if win else 70,RED if win else AZUL);c.restore()
def gorrag(c,x,y,s=1):
    en(c,x,y,s);c.arc(0,0,118,math.pi,0);c.close_path();path_fs(c,NOCHE,12);rr(c,-150,-14,300,36,16);path_fs(c,NOCHE,12);c.arc(0,-55,27,0,7);path_fs(c,BUT,8);c.restore()
def guardia(c,x,y,s,t,look=(0,0),m="flat",hl=None,hr=None,talk=0):
    coin(c,"N",x,y,s,t,look,m,hl,hr,talk=talk);gorrag(c,x,y-(120+190+150)*s+math.sin(t*3.1)*5*s,s*1.05)
def maletin(c,x,y,s=1,ab=0,a=0):
    en(c,x,y,s,a);rr(c,-70,-310,140,70,24);path_fs(c,None,24);rr(c,-70,-310,140,70,24);path_fs(c,None,8,ACERO);rr(c,-240,-260,480,260,30);path_fs(c,ACERO,15);c.rectangle(-240,-150,480,16);path_fs(c,AZUL,7)
    rr(c,-130,-215,260,150,14);path_fs(c,WHITE,9);txt(c,"SEALED" if not ab else "OPEN",0,-122,56,RED);c.restore()
def panel(c,col):
    c.set_source_rgb(*col);c.paint();c.set_source_rgba(1,1,1,.16);c.set_line_width(6)
    for i in range(10): c.move_to(i*120,0);c.line_to(i*120,1500);c.move_to(0,i*150);c.line_to(W,i*150)
    c.stroke();c.rectangle(0,1500,W,420);path_fs(c,hx("8FA3B8"),13)
@es_("caja")
def _(c,p,t):
    bg(c,hx("8A2F5B"),t);rr(c,300,620,480,560,30);path_fs(c,ACERO,16);rr(c,350,670,380,460,16);path_fs(c,NOCHE,10)
    n=9-int(cl(p.t/2.2)*4) if not p.get("b") else 4
    for i in range(n): boleto(c,450+(i%2)*180,1080-(i//2)*88,.62,(-.05,.05)[i%2])
    u=(p.t*1.15)%1 if not p.get("b") else 0
    if u: boleto(c,L_(540,300,u),L_(900,1230,u)-math.sin(u*math.pi)*180,.75,u*2)
    guardia(c,270,1500,1.12,t,(.2,-.1) if p.get("b") else (math.sin(t*5)*.9,-.1),"happy" if p.get("b") and p.boca("K")<.05 else "flat",(-215,60),(180,60),p.boca("K"))
    if p.get("b"): [boleto(c,270+q*150,1330+w,.42,a) for q,w,a in((-1,0,-.4),(1.05,-20,.4),(.2,60,.1))]
    coin(c,"D",860,1500,1.2,t,(-.8,-.2),"flat",talk=p.boca("D"))
L_=lambda a,b,u:a+(b-a)*u
@es_("bolsillo")
def _(c,p,t):
    bg(c,SKY,t);c.arc(330,1010,330,0,7);path_fs(c,hx("D9CDB8"),18);rr(c,150,1010,400,330,50);path_fs(c,NOCHE,16);rr(c,170,1030,360,290,40);path_fs(c,None,6,hx("8C97C9"))
    for i in range(4): boleto(c,215+i*78,985-(i%2)*36+math.sin(t*4+i)*6,.72,-.3+i*.2)
    rr(c,150,1090,400,250,46);path_fs(c,NOCHE,14);coin(c,"D",830,1500,1.5,t,(-.9,-.4),"smug",(-200,-110),None,talk=p.boca("D"))
@es_("pegatina")
def _(c,p,t):
    bg(c,RED,t);letrero(c,"US, 1990s to 2001",540,590,56,WHITE,INK);en(c,540,960,1,.03);c.move_to(-190,-230);c.line_to(190,-230);c.line_to(140,250);c.line_to(-140,250);c.close_path();path_fs(c,WHITE,16);c.move_to(-60,-230);c.line_to(-84,-300);path_fs(c,None,26);rr(c,-215,-262,430,50,20);path_fs(c,GRIS,13)
    u=ez((p.t-2.0)/.6)
    if u<1: en(c,40*u,0,1,.9*u);rr(c,-115,-90*(1-u*.4),230,180*(1-u*.7),16);path_fs(c,CORAL,12);txt(c,"PEEL",0,26,76*(1-u)+1,WHITE);c.restore()
    if u>.4: boleto(c,0,0,1.05,0,1,pop((u-.4)/.6))
    c.restore()
    if p.t>3.3: letrero(c,"$1,000,000",540,1275,128,BUT,INK,-.03,pop((p.t-3.4)/.25) if p.t>3.4 else 0)
    coin(c,"N",170,1690,.62,t,(.5,-.9),"happy",(-190,-140),(190,-140));coin(c,"D",920,1690,.8,t,(-.5,-.9),"flat")
def puerta_(c,x,ab=0):
    rr(c,x-210,640,420,860,20);path_fs(c,NOCHE,15);w=400*(1-.75*ab);rr(c,x-200,650,w,850,14);path_fs(c,AZUL2,13);c.arc(x-200+w-40,1100,18,0,7);path_fs(c,BUT,8);rr(c,x-200+w*.18,800,w*.64,150,16);path_fs(c,WHITE,10);txt(c,"WC",x-200+w/2,905,96*(1-.6*ab))
@es_("aeropuerto")
def _(c,p,t):
    panel(c,hx("9FD0E8"));u=ease(p.t/2.0);rr(c,60,600,400,90,18);path_fs(c,NOCHE,12);txt(c,"AIRPORT",260,666,64,BUT);en(c,120+(p.t*70),800,.32);avion(c,0,0,1,-.1);c.restore();puerta_(c,790,0)
    x=230+330*u;h=abs(math.sin(t*9))*12*(u<1);maletin(c,x+175,1500-h,.62);guardia(c,x,1500-h,.85,t,(.8,-.1),"flat",None,(205,60))
    coin(c,"D",190+90*u,1560,.92,t,(.8,-.3),"flat");letrero(c,"auditor",190+90*u,1610,46,WHITE,INK)
@es_("bano")
def _(c,p,t):
    panel(c,hx("9FD0E8"));puerta_(c,740,1-ez((p.t-.6)/.15));maletin(c,960,1500,.5) if p.t<.6 else None
    if p.t<.72: guardia(c,740,1500,1.05,t,(-.7,0),"happy" if p.boca("K")<.05 else "flat",(-220,-130),(220,40),p.boca("K"))
    coin(c,"D",250,1500,1.35,t,(.8,-.3),"flat");letrero(c,"auditor",250,1570,54,WHITE,INK)
@es_("cambiazo")
def _(c,p,t):
    panel(c,hx("F6C6D8"));maletin(c,620,1240,1.3,p.t<2.7);u=ease((p.t-.9)/1.1)
    boleto(c,540-330*u,900-200*math.sin(u*3.14)+u*60,1.0,-u*.5);boleto(c,870-330*u,960-200*math.sin(u*3.14)-u*60,1.0,.5-u*.5,0,1 if p.t<2.7 else 0) if p.t<2.7 else None
    if p.t>2.7: letrero(c,"SEALED",630,1080,120,RED,WHITE,-.1,pop((p.t-2.7)/.2))
    guardia(c,230,1600,.95,t,(.6,-.6),"happy",(-190,-60),(230,-150+math.sin(t*8)*20))
@es_("sellos")
def _(c,p,t):
    bg(c,VER,t);a=p.get("abre",0);rr(c,400,1080,340,240,18);path_fs(c,hx("D9A066"),14);c.rectangle(545,1080,50,240);path_fs(c,hx("F2D08A"),8);c.rectangle(360,1320,420,180);path_fs(c,MAD2,13)
    if a:
        for i in range(8):
            q=ez((p.t-.05*i)/.5);en(c,570+math.cos(i*.8)*330*q,1080-abs(math.sin(i*1.3))*330*q-60,q+.01,i);c.arc(0,0,48,0,7);path_fs(c,RED,10);txt(c,"SEAL",0,13,32,WHITE);c.restore()
        letrero(c,"oops, wrong address",560,800,56,WHITE,INK,.03,pop((p.t-1.1)/.25) if p.t>1.1 else 0)
    guardia(c,220,1500,.95,t,(.6,-.3),"happy" if a and p.boca("K")<.05 else "flat",(-200,40),(210,-60),p.boca("K"));coin(c,"D",890,1500,1.15,t,(-.8,-.3),"smug" if not a else "flat",(-165,-30),None,talk=p.boca("D"))
@es_("ganadores")
def _(c,p,t):
    bg(c,BUT,t)
    for i in range(6):
        k=pop((p.t-.2-.28*i)/.2) if p.t>.2+.28*i else 0;x=170+(i%3)*370;y=1130+(i//3)*340
        if k: gente(c,x,y,1.15*k,t+i,i,"happy",(0,-.8),0,1,("gorra",None,"boina","corbata")[i%4]);boleto(c,x,y-300,.62*k,(-.08,.08)[i%2])
    if p.t>2.2: letrero(c,"$24 million+",540,650,124,VER,WHITE,-.02,pop((p.t-2.3)/.25) if p.t>2.3 else 0)
@es_("fbi")
def _(c,p,t):
    c.set_source_rgb(*(NOCHE if int(t*5)%2 else hx("3A2B5C")));c.paint()
    for x,col in((0,RED),(1080,SKY2)): c.move_to(x,700);a=math.sin(t*4+x)*300;c.line_to(540-a,1500);c.line_to(540+a+260,1500);c.close_path();c.set_source_rgba(*col,.35);c.fill()
    c.rectangle(0,1500,W,420);c.set_source_rgba(0,0,0,.3);c.fill();v=p.t>1.95
    if not v: letrero(c,"FBI",540,760,240,BUT,INK,0,pop((p.t-.9)/.25) if p.t>.9 else 0)
    else: letrero(c,"50+ convicted",540,700,112,WHITE,RED,-.03,pop((p.t-1.95)/.25))
    for i in range(3 if v else 0): gente(c,180+i*360,1180,1.1,t+i,i+1,"flat",(0,.4))
    guardia(c,400,1540,1.0,t,(math.sin(t*7),-.4),"panic",(-220,-190),(220,-190));coin(c,"D",850,1540,1.05,t,(-.6,-.2),"smug")
@es_("vacante")
def _(c,p,t):
    bg(c,hx("8A2F5B"),t);rr(c,470,620,480,470,30);path_fs(c,ACERO,16);rr(c,520,670,380,370,16);path_fs(c,NOCHE,10);[boleto(c,620+(i%2)*180,980-(i//2)*88,.62,(-.05,.05)[i%2]) for i in range(6)];letrero(c,"GUARD WANTED",705,690,60,BUT,INK,-.03)
    b=p.get("b",0);x=230 if b else -200;y=1500
    guardia(c,300 if b else 160,y,1.12,t,(.6,-.2),"happy" if b and p.boca("K")<.05 else "flat",(-215,-160) if b else None,(215,-190+math.sin(t*12)*20) if b else (215,40),p.boca("K"));coin(c,"D",860,1500,1.25,t,(-.7,-.2) if b else (0,-.5),"flat",talk=p.boca("D"))
@es_("mini")
def _(c,p,t):
    bg(c,hx("8A2F5B"),0);[boleto(c,x,y,1.25,a) for x,y,a in((200,1000,-.3),(880,1000,.3),(540,920,.04))];guardia(c,390,1790,1.4,1.3,(.7,-.2),"happy",(-235,-150),(235,-150));coin(c,"D",880,1780,1.2,1.3,(-.7,-.4),"smug")
