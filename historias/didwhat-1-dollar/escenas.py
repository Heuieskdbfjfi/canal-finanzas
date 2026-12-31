"""He Did What? #1: el hombre que atracó un banco por un dólar (Gastonia, 2011). Sin nombre ni cara real: Nickel cuenta el papel, con respeto."""
from atrezo import *
PIDE=1
PARED,MADERA=hx("BFD9C9"),hx("A8714B")
def sala(c,t,col=PARED):
    bg(c,col,t);c.rectangle(0,1180,W,320);c.set_source_rgba(*INK,.08);c.fill()
def reloj(c,x,y,s,h):
    en(c,x,y,s);c.arc(0,0,95,0,7);path_fs(c,WHITE,15);c.set_source_rgb(*INK);c.set_line_cap(1)
    for i in range(12): c.set_line_width(7);a=i*math.pi/6;c.move_to(math.cos(a)*76,math.sin(a)*76);c.line_to(math.cos(a)*84,math.sin(a)*84);c.stroke()
    for a,l_,w in((h/12*2*math.pi,46,13),(h*2*math.pi,68,9)): c.set_line_width(w);c.move_to(0,0);c.line_to(math.sin(a)*l_,-math.cos(a)*l_);c.stroke()
    c.restore()
def silla(c,x,y,s=1):
    en(c,x,y,s)
    for q in(-130,130): c.rectangle(q-14,-150,28,150);path_fs(c,MAD2,10)
    rr(c,-165,-540,330,330,40);path_fs(c,UVA,14);rr(c,-185,-215,370,75,26);path_fs(c,UVA,14);c.restore()
def taquilla(c,x,y,s=1):
    en(c,x,y,s);rr(c,-300,-760,600,560,26);path_fs(c,hx("DDF1FF"),16);rr(c,-320,-840,640,110,20);path_fs(c,AZUL,14);txt(c,"BANK",0,-762,82,WHITE);c.restore()
def mostr(c,x,y,s=1):
    en(c,x,y,s);rr(c,-340,-250,680,56,16);path_fs(c,MADERA,14);c.rectangle(-310,-194,620,194);path_fs(c,MAD2,14);c.restore()
def boli(c,x,y,s=1,a=0):
    en(c,x,y,s,a);rr(c,-18,-150,36,250,14);path_fs(c,SKY2,10);c.move_to(-18,100);c.line_to(0,150);c.line_to(18,100);c.close_path();path_fs(c,BUT,9);rr(c,-20,-176,40,34,10);path_fs(c,NOCHE,8);c.restore()
def cadena_(c,x,y,x2,y2):
    for i in range(12):
        u=i/11;c.arc(x+(x2-x)*u,y+(y2-y)*u+math.sin(u*math.pi)*70,11,0,7);path_fs(c,None,9,NOCHE);c.arc(x+(x2-x)*u,y+(y2-y)*u+math.sin(u*math.pi)*70,11,0,7);path_fs(c,None,4,GRIS)
@es_("atraco")
def _(c,p,t):
    sala(c,t);taquilla(c,760,1500,1.0);coin(c,"D",760,1420,1.25,t,(-.8,-.1),"flat",(-160,60),(160,60),talk=p.boca("D"));mostr(c,760,1500)
    coin(c,"N",265,1540,1.15,t,(.8,-.1),"mad" if p.boca("K")<.05 else "flat",(-225,-150),(235,-130+math.sin(t*14)*8),talk=p.boca("K"))
    hoja_(c,265+240*1.15,1540-310*1.15-150,.62,.08,"GIVE ME",0);txt(c,"$1",265+276,1540-356-110,96,RED)
    if p.t<2.4: letrero(c,"Gastonia, US, 2011",300,620,52,WHITE,INK)
@es_("boli")
def _(c,p,t):
    bg(c,CORAL,t);rr(c,60,1240,960,60,16);path_fs(c,MADERA,14);c.rectangle(90,1300,900,200);path_fs(c,MAD2,14)
    cadena_(c,330,1235,250,980);boli(c,290,900,1.6,.5+math.sin(t*3)*.05);letrero(c,"$2",190,690,90,BUT,INK,-.08,pop((p.t-.35)/.2) if p.t>.35 else 0)
    coin(c,"D",690,1500,1.95,t,(-.7,-.2),"smug" if p.boca("D")<.05 else "flat",(-175,-60),None,talk=p.boca("D"))
@es_("nota")
def _(c,p,t):
    bg(c,NOCHE,t);k=ez(p.t/.35);en(c,540,960+(1-k)*900,1,-.03+math.sin(t*1.5)*.01);rr(c,-390,-340,780,640,20);path_fs(c,hx("FFF6DD"),16);c.set_source_rgb(*SKY);c.set_line_width(5)
    for i in range(6): c.move_to(-360,-190+i*88);c.line_to(360,-190+i*88)
    c.stroke();c.set_source_rgb(*CORAL);c.move_to(-300,-330);c.line_to(-300,290);c.stroke()
    for i,(s,a) in enumerate((("Please only",1.7),("give me",2.4),("one dollar.",2.9))):
        if p.t>a: txt(c,s,40,-120+i*150,108,INK if i<2 else RED)
    c.restore();letrero(c,"the real note, 2011",540,1360,54,BUT,INK);coin(c,"N",190,1720,.7,t,(.6,-.9),"happy");coin(c,"D",910,1720,.9,t,(-.6,-.9),"flat")
@es_("silla")
def _(c,p,t):
    d=p.get("d",0);sala(c,t,hx("F3D9A8"));reloj(c,540,700,1.25,9+p.t*.6+d*1.2);silla(c,300,1500,1.15)
    y=1500-150-(0 if d or p.t>.75 else 230*(1-ez((p.t-.45)/.3)))
    coin(c,"N",300,y+20,.98,t,(.4,-.2) if not d else (.9,0),"happy" if p.boca("K")<.05 else "flat",(-215,60),(215,60),talk=p.boca("K"))
    coin(c,"D",820,1500,1.35,t,(-.8,-.2),"flat",(-160,-20) if d else None,(160,-40) if d else None,talk=p.boca("D"))
@es_("motivo")
def _(c,p,t):
    bg(c,SKY,t);coin(c,"N",540,1560,.9,t,(0,-.8),"flat",(-200,80),(200,80))
    for i,(a,b,col,x,a_) in enumerate((("no job",.7,CORAL,300,-.05),("no insurance",1.55,BUT,600,.04),("sick",2.6,ROSA,540,0))):
        if p.t>b: k=pop((p.t-b)/.25);letrero(c,a,x+(40 if i==0 else 0),(690,830,975)[i],(92,84,104)[i],col,INK,a_,k)
@es_("plan")
def _(c,p,t):
    bg(c,MINT,t);rr(c,470,600,540,900,24);path_fs(c,hx("8FA3B8"),16);letrero(c,"PRISON",740,660,84,NOCHE,WHITE);rr(c,540,760,400,740,16);path_fs(c,WHITE,14)
    gente(c,740,1490,2.0,t,2,"happy",(-.6,.1));en(c,740,1130,1);rr(c,-70,-150,140,60,14);path_fs(c,WHITE,9);c.rectangle(-9,-142,18,44);c.rectangle(-22,-129,44,18);c.set_source_rgb(*RED);c.fill();c.restore()
    k=p.get("k",0);coin(c,"N",255,1500,1.1,t,(.8,-.2),"happy" if p.boca("K")<.05 else "flat",(-215,60),(220,-170 if k else 60),talk=p.boca("K"))
    if k: letrero(c,"3 years",255,820,92,BUT,INK,-.05,pop((p.t-.25)/.25) if p.t>.25 else 0)
@es_("cargo")
def _(c,p,t):
    bg(c,hx("C9B6F2"),t);hoja_(c,330,1040,2.0,-.04,"CHARGE",0);txt(c,"bank",310,1000,76,INK);txt(c,"robbery",310,1080,76,INK)
    if p.t>1.0: c.set_source_rgb(*RED);c.set_line_width(20);c.set_line_cap(1);u=ez((p.t-1.0)/.3);c.move_to(130,1080);c.line_to(130+380*u,1080-150*u);c.stroke()
    if p.t>1.85: letrero(c,"LARCENY",340,1220,96,RED,WHITE,-.08,pop((p.t-1.85)/.2))
    coin(c,"D",830,1500,1.5,t,(-.8,-.4),"flat",(-185,-60),None,talk=p.boca("D"))
@es_("celda")
def _(c,p,t):
    bg(c,GRIS,t)
    for i in range(9): rr(c,40+(i*230)%940,640+(i*173)%640,150,60,8);c.set_source_rgba(*INK,.08);c.fill()
    m=int(cl((p.t-1.1)/1.4)*12);c.set_source_rgb(*AZUL);c.set_line_width(12);c.set_line_cap(1)
    for i in range(m): x=640+(i%5)*56+(i//5)*0;y=700+(i//5)*150;c.move_to(x,y);c.line_to(x+4,y+100);c.stroke()
    coin(c,"N",330,1500,1.2,t,(.6,-.6),"flat",(-200,60),(200,60));b=ez((p.t-.7)/.2)
    for i in range(8): rr(c,30+i*138,-1000*(1-b)+570,30,940,14);path_fs(c,AZUL,11)
    c.rectangle(0,-1000*(1-b)+570,W,38);path_fs(c,AZUL,11);letrero(c,"about 1 year",700,1200,78,BUT,INK,.03,pop((p.t-1.7)/.25) if p.t>1.7 else 0)
@es_("medico")
def _(c,p,t):
    bg(c,MINT,t);hoja_(c,540,900,1.75,.02,"RESULTS",4);k=pop((p.t-1.3)/.25) if p.t>1.3 else 0
    gente(c,850,1510,1.9,t,2,"happy",(-.6,-.1),0,1);coin(c,"N",280,1510,1.15,t,(.5,-.5),"happy" if p.t>1.3 else "flat",(-220,-120 if p.t>1.3 else 60),(220,-120 if p.t>1.3 else 60))
    if k: letrero(c,"NOT CANCER",540,790,112,VER,WHITE,-.04,k)
@es_("cuenta")
def _(c,p,t):
    sala(c,t,BUT);hoja_(c,540,900,2.0,0,"CHECKUP",0);[(txt(c,a,320,y,62,INK,al=0),txt(c,b,770,y,82,RED,al=1)) for a,b,y,q in(("price",f"${PIDE}",850,.8),("plus","1 year",970,1.45)) if p.t>q]
    silla(c,250,1520,.85);coin(c,"N",250,1400,.72,t,(.5,-.3),"flat",(-200,60),(200,60));coin(c,"D",850,1520,1.35,t,(-.6,-.4),"flat",(-165,30),(165,30),talk=p.boca("D"))
@es_("mini")
def _(c,p,t):
    sala(c,0);coin(c,"N",380,1800,1.5,1.3,(.5,-.2),"mad",(-230,-150),(235,-215));billete(c,735,1120,1.35,.12,1,"$1");coin(c,"D",880,1800,1.15,1.3,(-.7,-.4),"panic")
