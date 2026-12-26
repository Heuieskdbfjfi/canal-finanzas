"""The Nudge #1: el vestido de 34, 39 y 44 $ (Anderson y Simester, 2003)."""
from dibujo import *
P1,P2,P3=34,39,44; SUBE=1/3
ROSA,LILA,CREMA,AGUA,VER,NAR=map(hx,("FF9EBB","B79CFF","FFE9B0","6FD6D0","35B27F","FFB35C"))
def es_(n): return lambda f:ES.setdefault(n,f)
def vestido(c,x,y,s,col=CORAL,a=0):
    c.save();c.translate(x,y);c.rotate(a);c.scale(s,s);c.set_line_width(10);c.set_source_rgb(*INK);c.arc(0,-262,22,math.pi,.6);c.stroke();c.move_to(-90,-200);c.line_to(0,-240);c.line_to(90,-200);c.stroke()
    c.move_to(-86,-200);c.line_to(-40,-200);c.curve_to(-30,-140,30,-140,40,-200);c.line_to(86,-200);c.line_to(72,-40);c.line_to(170,230);c.curve_to(60,265,-60,265,-170,230);c.line_to(-72,-40);c.close_path();path_fs(c,col,14)
    c.rectangle(-76,-56,152,34);path_fs(c,WHITE,9)
    for i in range(3): c.arc(-70+i*70,110+(i%2)*50,16,0,7);c.set_source_rgba(1,1,1,.7);c.fill()
    c.restore()
def etiq(c,x,y,s,tx,col=BUT,a=.1):
    c.save();c.translate(x,y);c.rotate(a);c.scale(s,s);c.move_to(-170,0);c.line_to(-110,-80);c.line_to(170,-80);c.line_to(170,80);c.line_to(-110,80);c.close_path();path_fs(c,col,13);c.arc(-112,0,14,0,7);path_fs(c,WHITE,8);txt(c,tx,35,42,112 if len(tx)<5 else 82);c.restore()
@es_("sube")
def _(c,p,t):
    bg(c,ROSA,t);k=ez((p.t-.7)/.5);vestido(c,540,900,1.15);etiq(c,810,760,1,f"${P1+(P2-P1)*k:.0f}",BUT if k<.5 else RED)
    n=int(cl((p.t-1.7)/1.1)*8)
    for i in range(8):
        if i<n: vestido(c,110+i*123,1370,.36,(SKY,MINT,BUT,LILA)[i%4],math.sin(t*4+i)*.08)
    coin(c,"N",150,1130,.42,t,(.7,-.3),"panic" if n else "flat")
@es_("mate")
def _(c,p,t):
    bg(c,CREMA,t);rr(c,470,640,540,500,24);path_fs(c,hx("1F5C46"),16);txt(c,"price ↑".replace("↑","UP"),740,790,84,WHITE);txt(c,"sales DOWN",740,920,76,WHITE);txt(c,"(basic math)",740,1040,54,hx("8FE0BF"))
    coin(c,"N",290,1500,1.25,t,(.6,-.2),"mad",(-215,40),(200,-60+math.sin(t*9)*14),talk=p.boca("K"))
@es_("catalogo")
def _(c,p,t):
    bg(c,MINT,t)
    for i,(x,l,tt_) in enumerate(((290,P1,p.get("t1",2.9)),(790,P2,p.get("t2",4.0)))):
        rr(c,x-225,630,450,600,24);path_fs(c,WHITE,14);txt(c,"CATALOG",x,700,48,hx("5B6285"));vestido(c,x,940,.82)
        if p.t>tt_: k=pop((p.t-tt_)/.25);etiq(c,x+30,1170,.95*k,f"${l}",BUT,0)
    coin(c,"D",540,1530,.68,t,(0,-.8),"smug")
@es_("tercio")
def _(c,p,t):
    bg(c,SKY,t);k=ez((p.t-.6)/.8)
    for x,l,v in((560,P1,1),(850,P2,1+SUBE*k)): h=430*v;c.rectangle(x-95,1420-h,190,h);path_fs(c,WHITE if l==P1 else VER,13);txt(c,f"${l}",x,1490,72)
    if k>.95: q=pop((p.t-1.45)/.25);c.save();c.translate(850,770);c.scale(q,q);txt(c,"+1/3",0,30,130,BUT,24,INK);c.restore()
    coin(c,"D",260,1500,1.15,t,(.6,-.4),"smug",None,(180,-110),talk=p.boca("D"))
@es_("codicia")
def _(c,p,t):
    bg(c,NAR,t);[billete(c,540+math.cos(i*.9+t)*430,1050+math.sin(i*.9+t)*330,.5,i+t) for i in range(7)];etiq(c,540,690,1.3,f"${P3}",BUT,math.sin(t*6)*.05)
    coin(c,"N",540,1500,1.12,t,(0,-.7),"happy" if p.boca("K")<.05 else "flat",(-230,-170),(230,-170),talk=p.boca("K"))
@es_("nada")
def _(c,p,t):
    bg(c,hx("5B6285"),t);vestido(c,660,960,1.1,hx("8C97C9"));etiq(c,850,800,.95,f"${P3}",WHITE)
    for i in range(3): q=(p.t*.35+i*.33)%1;x=-150+q*1400;c.save();c.translate(x,1360+math.sin(q*20)*24);c.rotate(q*14);[ (c.arc(0,0,30+j*16,j,j+4.2),c.set_source_rgb(*hx("D9A45A")),c.set_line_width(8),c.stroke()) for j in range(3)];c.restore()
    coin(c,"D",250,1500,1.1,t,(.6,-.2),"smug",talk=p.boca("D"))
@es_("nueve")
def _(c,p,t):
    bg(c,LILA,t);k=pop((p.t-p.get("t0",1.2))/.3) if p.t>p.get("t0",1.2) else 0
    txt(c,"3",400,1080,460,WHITE,30,INK);txt(c,"9",690,1080,460*(1+.12*k),BUT if k else WHITE,34,INK)
    if p.t>p.get("t1",3.0): q=pop((p.t-p.get("t1",3.0))/.25);c.save();c.translate(540,1240);c.rotate(-.04);c.scale(q,q);rr(c,-360,-72,720,144,30);path_fs(c,RED,14);txt(c,"GOOD DEAL!",0,36,104,WHITE);c.restore()
    coin(c,"N",170,1530,.6,t,(.5,-.9),"happy");coin(c,"D",910,1530,.68,t,(-.5,-.9),"smug")
@es_("corbata")
def _(c,p,t):
    bg(c,AGUA,t);coin(c,"N",420,1500,1.7,t,(p.v("mx",.4),p.v("my",0)),p.get("cara","flat"),(-250,30),(200,130),talk=p.boca("K"));coin(c,"D",900,1500,1.0,t,(-.7,-.3),"smug",(-150,-40),None,talk=p.boca("D"))
    if p.get("precio") is not None and p.t>p["precio"]: k=pop((p.t-p["precio"])/.25);etiq(c,690,1330,.8*k,"$19.99",WHITE,.15)
@es_("mini")
def _(c,p,t):
    bg(c,ROSA,0);vestido(c,540,1130,1.7);etiq(c,820,930,1.35,"$39",BUT);coin(c,"N",215,1780,.85,1.3,(.5,-.8),"panic",(-190,-170),(190,-170));coin(c,"D",890,1780,.95,1.3,(-.5,-.8),"smug")
