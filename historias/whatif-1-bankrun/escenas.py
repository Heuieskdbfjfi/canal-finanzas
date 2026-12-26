"""What If #1: ¿y si todos quisieran su dinero hoy? Reserva Federal H.8 (semana del 9-12-2026) y revisión de SVB (2023)."""
from dibujo import *
CAJA,DEP=3118.6,20000.0; POR100=round(CAJA/DEP*100)          # miles de millones de dólares
SVB,DIA1,DIA2=175,42,100; SEGURO=250000
assert POR100==16 and round((DIA1+DIA2)/SVB*100)==81
VER,LILA,UVA,NAR,NOCHE=map(hx,("35B27F","B79CFF","6A5AE0","FFB35C","2B2F5C"))
def es_(n): return lambda f:ES.setdefault(n,f)
def fajo(c,x,y,s,a=0,vivo=1):
    c.save();c.translate(x,y);c.rotate(a);c.scale(s,s);rr(c,-150,-78,300,156,16)
    if vivo: path_fs(c,hx("8FE0BF"),14);c.arc(0,0,48,0,7);path_fs(c,WHITE,9);txt(c,"$",0,24,66,VER)
    else: c.set_source_rgba(*INK,.16);c.fill_preserve();c.set_source_rgba(*INK,.4);c.set_line_width(9);c.set_dash([24,20]);c.stroke();c.set_dash([])
    c.restore()
def banco(c,x,y,s,cierra=0):
    c.save();c.translate(x,y);c.scale(s,s);c.rectangle(-300,-60,600,60);path_fs(c,hx("DDE3F5"),13);c.rectangle(-260,-400,520,340);path_fs(c,WHITE,13)
    for i in(-205,-95,95,205): c.rectangle(i-26,-392,52,332);path_fs(c,hx("DDE3F5"),10)
    c.rectangle(-62,-290,124,230);path_fs(c,hx("8A5A3C"),11);c.move_to(-330,-400);c.line_to(0,-590);c.line_to(330,-400);c.close_path();path_fs(c,hx("DDE3F5"),14);txt(c,"BANK",0,-428,82)
    if cierra>0: c.translate(0,-215);c.rotate(-.1);c.scale(cierra,cierra);rr(c,-270,-80,540,160,24);path_fs(c,RED,16);txt(c,"CLOSED",0,42,118,WHITE)
    c.restore()
@es_("estampida")
def _(c,p,t):
    bg(c,NAR,t);banco(c,760,1500,1.05);z=t*5
    for i in range(16):
        x=-1500+i*165+p.t*620;lim=690-(i%5)*60;sc=.42+(i%4)*.07;q=x<lim;x=min(x,lim)
        y=1500+(i%4)*38;coin(c,"N" if i%2 else "D",x,y-abs(math.sin(z*2+i))*(46 if q else 14),sc,t+i,(.8,0),"panic",(-150,-120+math.sin(z*3+i)*40),(170,-120-math.sin(z*3+i)*40))
        if q: c.arc(x-110,y-12,18+8*math.sin(z+i),0,7);c.set_source_rgba(1,1,1,.6);c.fill()
@es_("camara")
def _(c,p,t):
    bg(c,MINT,t);rr(c,470,690,540,810,50);path_fs(c,hx("5B6285"),16);rr(c,515,735,450,720,30);path_fs(c,hx("8C97C9"),12)
    c.save();c.translate(740,1010);c.rotate(t*.8);c.arc(0,0,120,0,7);path_fs(c,hx("454C70"),14)
    for i in range(3): c.rotate(2*math.pi/3);c.rectangle(-14,-190,28,190);path_fs(c,BUT,9);c.arc(0,-190,30,0,7);path_fs(c,BUT,9)
    c.arc(0,0,42,0,7);path_fs(c,BUT,9);c.restore();rr(c,560,1250,360,130,18);path_fs(c,WHITE,11);txt(c,"NICKEL'S",740,1306,54);txt(c,"MONEY",740,1360,50)
    coin(c,"N",270,1500,1.22,t,(.7,-.2),"happy" if p.boca("K")<.05 else "flat",(-215,40),(260,-60),talk=p.boca("K"))
@es_("cien")
def _(c,p,t):
    bg(c,SKY,t);k=ez((p.t-p.get("t0",1.7))/.9)
    for i in range(100):
        x,y=117+(i%10)*94,640+(i//10)*56;vivo=i>=100-POR100 or (99-i)/99.>k*1.02-(i%7)*.004 and k<1
        fajo(c,x,y,.27,0,vivo)
    if k>.95: q=pop((p.t-p.get("t0",1.7)-.9)/.25);c.save();c.translate(760,1330);c.scale(q,q);txt(c,f"${POR100}",0,40,190,BUT,28,INK);c.restore();txt(c,"in cash, per $100",730,1440,52,INK)
    coin(c,"D",270,1500,.98,t,(.5,-.8),"smug",(-160,10),(170,-110),talk=p.boca("D"))
@es_("vacio")
def _(c,p,t):
    bg(c,CORAL,t);[fajo(c,150+(i%3)*390,700+(i//3)*230,.95,.05*(-1)**i,0) for i in range(6)]
    coin(c,"N",540,1500,1.6,t,(math.sin(t*9)*.6,-.2),"panic",(-250,-110+math.sin(t*20)*30),(250,-110-math.sin(t*20)*30),talk=p.boca("K"))
@es_("barrio")
def _(c,p,t):
    bg(c,LILA,t)
    for i,(x,col) in enumerate(((210,CORAL),(560,BUT))):
        k=pop((p.t-.05-i*.18)/.3);c.save();c.translate(x,1240);c.scale(k,k);c.rectangle(-130,-250,260,250);path_fs(c,col,13);c.move_to(-170,-250);c.line_to(0,-410);c.line_to(170,-250);c.close_path();path_fs(c,hx("8A5A3C"),13);c.rectangle(-38,-130,76,130);path_fs(c,WHITE,10);fajo(c,0,-190,.42);c.restore()
    k=pop((p.t-.45)/.3);c.save();c.translate(870,1240);c.scale(k,k);rr(c,-150,-120,300,90,30);path_fs(c,SKY,13);c.move_to(-90,-120);c.line_to(-50,-200);c.line_to(60,-200);c.line_to(100,-120);c.close_path();path_fs(c,WHITE,12)
    for q in(-85,85): c.arc(q,-28,34,0,7);path_fs(c,INK,0);c.arc(q,-28,13,0,7);path_fs(c,WHITE,0)
    fajo(c,0,-76,.36);c.restore();c.rectangle(0,1240,W,24);c.set_source_rgb(*INK);c.fill()
    coin(c,"D",310,1560,.7,t,(.2,-.8),"smug",None,(170,-110),talk=p.boca("D"));coin(c,"N",760,1560,.56,t,(0,-.9),"mad")
@es_("fecha")
def _(c,p,t):
    u=ez((p.t-p.get("t0",1.6))/.3);bg(c,tuple(MINT[i]*(1-u)+NOCHE[i]*u for i in range(3)),t)
    c.save();c.translate(540,1010);c.rotate(math.sin(t*22)*.02*u);rr(c,-300,-330,600,660,50);path_fs(c,WHITE,18);c.save();rr(c,-291,-321,582,642,42);c.clip();c.rectangle(-300,-330,600,190);c.set_source_rgb(*RED);c.fill();c.restore()
    txt(c,"MARCH",0,-200,110,WHITE);d=1+int(8*u);txt(c,str(d),0,200,390,INK);txt(c,"2023",0,295,72,hx("5B6285"));c.restore()
@es_("fuga")
def _(c,p,t):
    bg(c,NOCHE,t);a,b=ez((p.t-p.get("t1",1.0))/1.3),ez((p.t-p.get("t2",4.2))/1.3);x,y,w,h=120,620,360,860;q=(SVB-DIA1*a)/SVB
    rr(c,x,y,w,h,44);path_fs(c,hx("454C70"),16);c.save();rr(c,x+9,y+9,w-18,h-18,36);c.clip();c.rectangle(x,y+h*(1-q),w,h);c.set_source_rgb(*VER);c.fill()
    if b>0: c.rectangle(x,y+h*(1-q),w,h*DIA2/SVB*b);c.set_source_rgb(*RED);c.fill()
    c.set_source_rgba(1,1,1,.25);[c.rectangle(x,y+h*i/7,w,5) for i in range(1,7)];c.fill();c.restore();rr(c,x,y,w,h,44);path_fs(c,None,16)
    if a>.02: txt(c,"THURSDAY",780,690,54,hx("B9C2F0"));txt(c,f"-${DIA1*a:.0f}B",780,830,140,WHITE)
    if b>.02: txt(c,"FRIDAY, IN LINE",780,960,54,hx("B9C2F0"));txt(c,f"-${DIA2*b:.0f}B",780,1100,140,hx("FF6B7D"))
    for i in range(12):
        if 0<a<1 or 0<b<1: s_=(p.t*1.4+i*.083)%1;fajo(c,480+s_*700,1300+math.sin(i*2)*120-math.sin(s_*3)*160,.3,s_*4+i)
    coin(c,"N",770,1500,.62,t,(-.6,-.5),"panic",(-200,-150),(200,-150))
@es_("cerrado")
def _(c,p,t):
    bg(c,hx("5B6285"),t);k=pop((p.t-p.get("t0",.9))/.2) if p.t>p.get("t0",.9) else 0;banco(c,540,1500,1.45,k)
    coin(c,"N",150,1560,.55,t,(.6,-.6),"panic");coin(c,"D",950,1560,.6,t,(-.6,-.6),"flat")
@es_("colchon")
def _(c,p,t):
    bg(c,hx("FF9EBB"),t);[fajo(c,230+i*125,1330+(i%2)*26,.55,.15*(-1)**i) for i in range(6)]
    c.save();c.translate(0,math.sin(t*5)*6);rr(c,110,1130,860,150,60);path_fs(c,WHITE,15);c.set_source_rgb(*SKY)
    for i in range(6): c.rectangle(170+i*135,1140,50,130)
    c.fill();rr(c,110,1130,860,150,60);path_fs(c,None,15);c.restore();rr(c,70,1380,940,60,20);path_fs(c,hx("8A5A3C"),13)
    for x in(110,910): c.rectangle(x,1440,60,70);path_fs(c,hx("70452D"),11)
    coin(c,"N",540,1150+math.sin(t*5)*6,1.0,t,(0,.2),"mad",(-220,120),(220,120),talk=p.boca("K"))
@es_("paraguas")
def _(c,p,t):
    bg(c,hx("6FD6D0"),t)
    for i in range(26):
        x=(i*157)%1080;y=560+((p.t*900+i*211)%1000);lim=880 if 130<x<950 else 1500
        if y<lim: c.set_source_rgba(*INK,.3);c.set_line_width(9);c.set_line_cap(1);c.move_to(x,y);c.line_to(x-10,y+44);c.stroke()
    c.set_line_width(20);c.set_source_rgb(*INK);c.move_to(540,900);c.line_to(540,1330);c.stroke()
    c.save();c.translate(540,1010);c.scale(1,.62);c.arc(0,0,440,math.pi,0);c.restore();c.close_path();path_fs(c,UVA,16);txt(c,f"${SEGURO:,}",540,930,108,WHITE)
    if p.get("anios"):
        k=ez((p.t-.3)/1.3);txt(c,f"1933 - {int(1933+93*k)}",540,665,88,WHITE,20,INK)
    coin(c,"D",370,1500,.98,t,(.4,-.4),"smug",None,(170,-40),talk=p.boca("D"));coin(c,"N",745,1500,.72,t,(-.3,-.9),"flat")
@es_("mini")
def _(c,p,t):
    bg(c,NAR,t);banco(c,540,1290,1.15)
    for i,(k,x,y,s) in enumerate((("N",190,1560,.72),("D",420,1600,.85),("N",660,1570,.78),("D",900,1600,.85))): coin(c,k,x,y,s,1.3+i,(.2,-.7),"panic",(-170,-170),(170,-170))
