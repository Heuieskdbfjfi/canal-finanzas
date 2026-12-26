"""Pick One #1: 1.000 $ hoy o 100 $ al mes durante un año. Todo calculado aquí."""
from dibujo import *
A_,CUOTA,MESES,TARJ=1000,100,12,22.36            # TARJ: interés medio de tarjetas con deuda, Reserva Federal G.19, 7-12-2026
va=lambda r,n=MESES:CUOTA*(1-(1+r)**-n)/r
lo,hi=1e-6,.1
for _ in range(99):
    m_=(lo+hi)/2; lo,hi=(m_,hi) if va(m_)>A_ else (lo,m_)
CORTE=m_*1200; EMP=A_//CUOTA; TOTAL=CUOTA*MESES
assert round(CORTE)==35 and TARJ<CORTE and EMP==10 and TOTAL==1200
VER,LILA,UVA,AGUA=map(hx,("35B27F","B79CFF","6A5AE0","6FD6D0"))
def es_(n): return lambda f:ES.setdefault(n,f)
def fajo(c,x,y,s,a=0,tx="$100"):
    c.save();c.translate(x,y);c.rotate(a);c.scale(s,s);rr(c,-150,-72,300,144,14);path_fs(c,hx("8FE0BF"),11);rr(c,-128,-52,256,104,8);path_fs(c,None,5,VER);txt(c,tx,0,26,76,INK);c.restore()
def telon(c,t,col=UVA):
    c.set_source_rgb(*col);c.paint()
    for i in range(14): c.rectangle(i*80,0,40,1500);c.set_source_rgba(*INK,.13);c.fill()
    for i in range(12): c.arc(45+i*90,560,17,0,7);path_fs(c,BUT if (i+int(t*4))%2 else WHITE,8)
    c.rectangle(0,1500,W,420);c.set_source_rgb(*hx("454C70"));c.fill();c.rectangle(0,1500,W,18);c.set_source_rgb(*BUT);c.fill()
def puerta(c,x,l,sub,col,k,y=1500):
    c.save();c.translate(x,y);c.scale(k,k);rr(c,-215,-780,430,780,34);path_fs(c,col,16);c.arc(0,-660,88,0,7);path_fs(c,WHITE,14);txt(c,l,0,-617,120)
    for i,q in enumerate(sub): txt(c,q,0,-478+i*74,(84,56,56)[i],INK)
    c.restore()
@es_("puertas")
def _(c,p,t):
    telon(c,t);puerta(c,290,"A",["$1,000","today"],CORAL,pop((p.t+.1)/.3));puerta(c,790,"B",["$100","a month,","one year"],SKY,pop((p.t-p.get("tb",1.2))/.3) if p.t>p.get("tb",1.2) else .001)
    coin(c,"N",290,1500,.56,t,(0,-.8),"happy",(-190,-150),(190,-150))
    if p.t>p.get("tb",1.2): coin(c,"D",790,1500,.7,t,(0,-.6),"smug")
@es_("cogeA")
def _(c,p,t):
    bg(c,CORAL,t)
    for i in range(10): fajo(c,540+math.cos(i*2.4+t)*(250+i*18),900+math.sin(i*1.9+t*1.3)*330,.62,math.sin(i+t)*.4)
    coin(c,"N",540,1500,1.6,t,(0,-.4),"happy" if p.boca("K")<.05 else "flat",(-230,-160+math.sin(t*14)*25),(230,-160-math.sin(t*14)*25),talk=p.boca("K"))
@es_("cuentaB")
def _(c,p,t):
    bg(c,SKY,t);n=min(MESES,max(0,int((p.t-p.get("t0",.8))/p.get("paso",.14))+1)) if p.t>p.get("t0",.8) else 0
    for i in range(MESES):
        x,y=150+(i%4)*200,640+(i//4)*190;rr(c,x-84,y-76,168,152,18);path_fs(c,WHITE,9);c.save();rr(c,x-79,y-71,158,142,14);c.clip();c.rectangle(x-84,y-76,168,40);c.set_source_rgb(*RED);c.fill();c.restore()
        txt(c,str(i+1),x,y-44,30,WHITE);
        if i<n: fajo(c,x,y+18,.46,.06*(-1)**i)
    c.save();c.translate(930,770);k=1+.1*math.sin(t*20) if n<MESES else 1;c.scale(k,k);c.restore()
    txt(c,f"${n*CUOTA:,}",330,1370,140,BUT,24,INK);coin(c,"D",800,1500,1.15,t,(-.6,-.5),"smug",(-190,-60),None,talk=p.boca("D"))
@es_("corte")
def _(c,p,t):
    if p.get("cerca"):
        bg(c,LILA,t);g=ez((p.t-.2)/1.0);c.set_line_width(26);c.set_line_cap(1);c.set_source_rgb(*INK);c.move_to(800,1330);c.curve_to(770,1330-200*g,830,1330-300*g,800,1330-430*g-1);c.stroke()
        for i,(a,b) in enumerate(((-95,.35),(95,.6),(0,1.0))):
            if g>b-.2: fajo(c,800+a,1330-430*b*g,.62*cl((g-b+.2)/.2),a*.003)
        c.move_to(700,1310);c.line_to(900,1310);c.line_to(870,1500);c.line_to(730,1500);c.close_path();path_fs(c,CORAL,14)
        coin(c,"N",340,1500,1.35,t,(.8,-.3),"happy" if p.boca("K")<.05 else "flat",(-230,-40),(230,-60),talk=p.boca("K"));return
    bg(c,LILA,t);k=ez((p.t-p.get("t0",2.0))/.9);v=CORTE*k;cx,cy,R=540,1010,350;an=lambda q:math.pi*(1+min(q,50)/50)
    for a,b,col in((0,CORTE,RED),(CORTE,50,VER)): c.set_line_width(110);c.set_line_cap(0);c.set_source_rgb(*col);c.arc(cx,cy,R,an(a),an(b));c.stroke()
    for r in(R-55,R+55): c.set_line_width(12);c.set_source_rgb(*INK);c.arc(cx,cy,r,math.pi,2*math.pi);c.stroke()
    a=an(v)+math.sin(t*30)*.012;c.set_line_width(22);c.set_line_cap(1);c.set_source_rgb(*INK);c.move_to(cx,cy);c.line_to(cx+math.cos(a)*300,cy+math.sin(a)*300);c.stroke();c.arc(cx,cy,34,0,7);path_fs(c,BUT,12)
    txt(c,f"{v:.0f}%",540,1175,150,WHITE,24,INK);txt(c,"a year",540,1240,56,INK)
    coin(c,"N",240,1500,.72,t,(.5,-.8),p.get("cara","flat"),talk=p.boca("K"));coin(c,"D",850,1500,.85,t,(-.5,-.8),"smug",talk=p.boca("D"))
@es_("tarjeta")
def _(c,p,t):
    bg(c,BUT,t)
    for i,(l,v,col) in enumerate(() if p.get("cerca") else (("Average US card with debt",TARJ,CORAL),("What A has to beat",CORTE,VER))):
        y=650+i*200;w=860*v/40*ez((p.t-.3-i*.5)/.8);txt(c,l,110,y-22,48,INK,al=0);rr(c,110,y,max(60,w),110,24);path_fs(c,col,12)
        if w>260: txt(c,f"{v:.0f}%",110+max(60,w)-24,y+78,72,WHITE if i else INK,al=1)
    coin(c,"N",290,1500,.98,t,(.4,-.8),p.get("cara","mad"),(-200,-40),(210,-80),talk=p.boca("K"));coin(c,"D",800,1500,1.1,t,(-.4,-.8),"smug",talk=p.boca("D"))
@es_("huye")
def _(c,p,t):
    bg(c,MINT,t);n=p.get("mes",6);x0=330+max(0,p.t-p.get("corre",2.2))*900
    for i in range(6): c.rectangle((i*260-(p.t*260)%260),1440,150,16);c.set_source_rgba(*INK,.2);c.fill()
    for i in range(12):
        x=130+(i%6)*164;y=640+(i//6)*170;rr(c,x-68,y-62,136,124,16);path_fs(c,WHITE if i<n else hx("DDE3F5"),9);txt(c,str(i+1),x,y-8 if i<n else y+22,46 if i<n else 60,INK if i<n else hx("8C97C9"))
        if i<n: fajo(c,x,y+38,.3)
        elif p.t>p.get("corre",2.2): c.set_source_rgb(*RED);c.set_line_width(16);c.move_to(x-42,y-36);c.line_to(x+42,y+36);c.move_to(x+42,y-36);c.line_to(x-42,y+36);c.stroke()
    if x0<1400:
        coin(c,"D",x0+80,1500-abs(math.sin(t*12))*30*(p.t>p.get("corre",2.2)),1.05,t,(.8,0),"smug",(-170,60),(180,40))
        rr(c,x0+240,1290,240,170,24);path_fs(c,hx("8A5A3C"),13);rr(c,x0+320,1258,80,40,14);path_fs(c,None,13);txt(c,"$",x0+360,1405,100,BUT)
    coin(c,"N",820 if x0>900 else 900,1500,.7 if x0<900 else 1.0,t,(.5,-.4),"panic" if x0>500 else "flat")
@es_("empate")
def _(c,p,t):
    bg(c,AGUA,t);y0=1230;h=lambda v:v/1200*560;k=min(12,max(0,(p.t-.3)*p.get("vel",5)))
    c.set_line_width(14);c.set_source_rgb(*CORAL);c.move_to(90,y0-h(1000));c.line_to(990,y0-h(1000));c.stroke();txt(c,"A  $1,000",100,y0-h(1000)-26,54,INK,al=0)
    for i in range(12):
        if i<k: v=(i+1)*100*min(1,k-i);x=100+i*74;c.rectangle(x,y0-h(v),58,h(v));path_fs(c,VER if (i+1)*100>=1000 else WHITE,8);txt(c,str(i+1),x+29,y0+46,36,INK)
    txt(c,"months",540,y0+104,44,INK);coin(c,"D",850,1560,.62,t,(-.3,-.8),"smug",talk=p.boca("D"));coin(c,"N",230,1560,.52,t,(.3,-.8),"flat",talk=p.boca("K"))
@es_("mini")
def _(c,p,t):
    telon(c,0);c.rectangle(0,0,W,1920);c.set_source_rgb(*UVA);c.fill();c.rectangle(0,0,540,1920);c.set_source_rgb(*CORAL);c.fill();c.rectangle(540,0,540,1920);c.set_source_rgb(*SKY);c.fill();c.rectangle(530,0,20,1920);c.set_source_rgb(*INK);c.fill()
    txt(c,"A",270,1020,190,WHITE,26,INK);txt(c,"B",810,1020,190,WHITE,26,INK);coin(c,"N",265,1640,1.12,1.3,(.6,-.2),"happy",(-190,-130),(200,-130));coin(c,"D",815,1640,1.45,1.3,(-.6,-.2),"smug")
