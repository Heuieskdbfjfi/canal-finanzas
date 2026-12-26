"""Who's Paying? #1: Costco. Cifras del año fiscal 2026 (millones de dólares), comunicado oficial."""
from dibujo import *
VENTAS,COMPRA,GASTOS,CUOTAS,OPER=297247,264279,27190,5907,11685
C100=COMPRA/VENTAS*100;G100=GASTOS/VENTAS*100;Q100=100-C100-G100;PARTE=CUOTAS/OPER
VER,AZ,CREMA,UVA=map(hx,("35B27F","2F6BD8","FFE9B0","8E7BFF"))
assert round(C100)==89 and round(G100)==9 and Q100<2 and .48<PARTE<.52
def es_(n): return lambda f:ES.setdefault(n,f)
def perrito(c,x,y,s,t=0):
    c.save();c.translate(x,y);c.scale(s,s);c.rotate(math.sin(t*2)*.05)
    rr(c,-250,-10,500,130,64);path_fs(c,hx("E2A45A"),13);rr(c,-285,-62,570,112,56);path_fs(c,hx("D2523C"),13);rr(c,-250,20,500,110,55);path_fs(c,hx("F2BE78"),13)
    c.set_line_width(24);c.set_line_cap(1);c.set_line_join(1);c.set_source_rgb(*BUT);c.move_to(-220,-20)
    for i in range(1,12): c.line_to(-220+i*40,-20+(-26 if i%2 else 12))
    c.stroke();c.restore()
def carro(c,x,y,s,lleno=1):
    c.save();c.translate(x,y);c.scale(s,s)
    if lleno:
        for i,(a,b,w,h,k) in enumerate(((-120,-330,120,170,CORAL),(0,-290,110,130,MINT),(90,-360,90,200,BUT),(-60,-240,150,90,SKY))): rr(c,a,b,w,h,14);path_fs(c,k,10)
    c.move_to(-190,-210);c.line_to(215,-210);c.line_to(170,-50);c.line_to(-140,-50);c.close_path();path_fs(c,hx("DCEBFA"),13)
    c.set_line_width(7);c.set_source_rgb(*INK)
    for i in range(1,6): c.move_to(-190+i*66,-210);c.line_to(-140+i*52,-50)
    c.move_to(-165,-130);c.line_to(190,-130);c.stroke();c.set_line_width(16);c.set_line_cap(1);c.move_to(-190,-210);c.line_to(-260,-270);c.stroke()
    for a in(-90,120): c.arc(a,-14,30,0,7);path_fs(c,INK,0);c.arc(a,-14,11,0,7);path_fs(c,WHITE,0)
    c.restore()
def carne(c,x,y,s,a=0):
    c.save();c.translate(x,y);c.rotate(a);c.scale(s,s);rr(c,-260,-160,520,320,34);path_fs(c,WHITE,14)
    c.save();rr(c,-253,-153,506,306,28);c.clip();c.rectangle(-260,-160,520,92);c.set_source_rgb(*AZ);c.fill();c.restore()
    txt(c,"MEMBER",0,-92,62,WHITE);c.arc(-160,45,62,0,7);path_fs(c,hx("D9CDB8"),10);c.arc(-180,35,8,0,7);path_fs(c,INK,0);c.arc(-142,35,8,0,7);path_fs(c,INK,0);c.set_line_width(8);c.set_source_rgb(*INK);c.arc(-160,55,22,.3,2.8);c.stroke()
    txt(c,"$65",70,55,104,INK);txt(c,"a year",70,112,46,hx("5B6285"));c.restore()
def estantes(c):
    for j in range(3):
        y=690+j*230
        for i in range(8):
            k=(i*7+j*5)%5;rr(c,30+i*132,y-120+(i*j%3)*14,108,120-(i*j%3)*14,10);path_fs(c,(CORAL,BUT,SKY,VER,UVA)[k],9)
        c.rectangle(0,y,W,24);c.set_source_rgb(*hx("454C70"));c.fill()
@es_("perrito")
def _(c,p,t):
    bg(c,RED,t);k=pop((p.t+.12)/.3);perrito(c,540,800,1.35*k,t)
    if p.t>p.get("precio",.8): k=pop((p.t-p.get("precio",.8))/.25);c.save();c.translate(800,590);c.rotate(.12);c.scale(k,k);c.arc(0,0,160,0,7);path_fs(c,BUT,14);txt(c,"$1.50",0,34,104,INK);c.restore()
    k=ez((p.t-p.get("anio",1.9))/.5)
    if k>0: txt(c,f"{int(1985+(2026-1985)*ez((p.t-p.get('anio',1.9)-.2)/1.1))}",540,1130,170*k+1,WHITE,24,INK)
    coin(c,"N",250,1500,.72,t,(.4,-.9),"happy",(-190,-140+math.sin(t*9)*14),(190,-140-math.sin(t*9)*14));coin(c,"D",790,1500,.95,t,(-.4,-.9),"smug")
@es_("tonto")
def _(c,p,t):
    bg(c,CREMA,t);perrito(c,760,1420,.62,t);coin(c,"N",400,1500,1.5,t,(p.v("mx",.6),-.1),"happy" if p.boca("K")<.05 else "flat",(-260,-120+math.sin(t*8)*20),(270,40),talk=p.boca("K"))
@es_("lluvia")
def _(c,p,t):
    bg(c,SKY,t)
    for i in range(46):
        x=60+(i*211)%970;y=-150+((p.t+.6)*(520+(i*97)%260)+(i*173)%1500)%1900
        if y<1480: perrito(c,x,y,.24,t+i)
    coin(c,"D",540,1500,1.7,t,(0,-.3),"smug",(-170,-20),(170,-90),talk=p.boca("D"))
@es_("cien")
def _(c,p,t):
    if p.get("cerca"):
        bg(c,MINT,t);c.save();c.translate(835,1040);c.rotate(.08+math.sin(t*3)*.04);rr(c,-190,-120,380,240,30);path_fs(c,WHITE,14);txt(c,f"${Q100:.2f}",0,10,120,VER);txt(c,"kept",0,80,52,INK);c.restore()
        coin(c,"N",330,1500,1.4,t,(.6,-.3),"panic",(-230,-60),(215,-120),talk=p.boca("K"));return
    bg(c,MINT,t);k=[ez((p.t-a)/.6) for a in p.get("ks",[.1,.6,1.1])];x0,w0=110,860;y=760
    rr(c,x0,y,w0,250,30);path_fs(c,WHITE,14)
    c.save();rr(c,x0+7,y+7,w0-14,236,24);c.clip();x=x0
    for v,col,q in((C100,CORAL,k[0]),(G100,BUT,k[1]),(Q100,VER,k[2])):
        w=w0*v/100;c.rectangle(x,y,w*q,250);c.set_source_rgb(*col);c.fill()
        if q>.98: c.rectangle(x+w-4,y,8,250);c.set_source_rgb(*INK);c.fill()
        x+=w
    c.restore();rr(c,x0,y,w0,250,30);path_fs(c,None,14)
    txt(c,"$100 in sales",540,680,72,INK)
    if k[0]>.5: txt(c,f"${C100:.0f}",470,895,130,WHITE,18,INK);txt(c,"the stuff",470,970,54,INK)
    if k[1]>.5: txt(c,f"${G100:.0f}",800,1120,96,INK);txt(c,"the stores",730,1180,48,INK);c.set_source_rgb(*INK);c.set_line_width(9);c.move_to(890,1015);c.line_to(850,1050);c.stroke()
    if k[2]>.5: kk=pop((p.t-p.get("ks",[0,0,1.1])[2]-.3)/.25);txt(c,f"${Q100:.2f}",830,1330,130*max(.05,kk),VER,20,INK);txt(c,"kept",830,1395,56,INK)
    coin(c,"N",300,1500,.98,t,(.7,-.7),"panic" if k[2]>.5 else "flat",(-190,-20),(210,-110),talk=p.boca("K"))
@es_("cartera")
def _(c,p,t):
    bg(c,UVA,t);q=p.v("sale",0)
    carne(c,730,1010-q*240,.9,.08*math.sin(t*3));rr(c,520,980,430,270,36);path_fs(c,hx("8A5A3C"),14);rr(c,545,1005,380,220,24);path_fs(c,None,6,hx("E2A45A"))
    coin(c,"N",300,1500,1.25,t,(.8,-.5),"flat" if q<.5 else "panic",(-220,40),(300,-60),talk=p.boca("K"));coin(c,"D",850,1500,.72,t,(-.6,-.8),"smug",talk=p.boca("D"))
@es_("puerta")
def _(c,p,t):
    bg(c,hx("FF9EBB"),t);estantes(c);c.rectangle(0,1174,W,330);c.set_source_rgb(*hx("DDE3F5"));c.fill()
    for x in(250,830): rr(c,x-34,980,68,520,20);path_fs(c,hx("454C70"),12)
    a=p.v("abre",0);rr(c,284,1190,512*(1-a)+2,48,20);path_fs(c,RED,12)
    k=pop((p.t-.1)/.3);c.save();c.translate(540,760);c.scale(k,k);rr(c,-430,-150,860,300,40);path_fs(c,WHITE,16);txt(c,f"${CUOTAS/1000*ez((p.t-.3)/1.2):.1f} billion",0,25,118,AZ);txt(c,"in membership fees",0,100,58,INK);c.restore()
    for i in range(5):
        x=-300+((p.t*300+i*330)%1700);coin(c,"N" if i%2 else "D",x,1500,.5,t+i,(.8,0),"happy" if i%2 else "smug",(-150,-100) if i%2 else None)
@es_("mitad")
def _(c,p,t):
    bg(c,BUT,t);k=ez((p.t-.3)/1.0);y0=1500;h=760;x=620
    rr(c,x,y0-h,300,h,24);path_fs(c,WHITE,14);c.save();rr(c,x+7,y0-h+7,286,h-14,18);c.clip();c.rectangle(x,y0-h*PARTE*k,300,h);c.set_source_rgb(*AZ);c.fill();c.restore();rr(c,x,y0-h,300,h,24);path_fs(c,None,14)
    txt(c,"Operating profit",770,y0-h-98,50,INK);txt(c,f"${OPER/1000:.1f} billion",770,y0-h-28,58,INK)
    if k>.9: txt(c,f"${CUOTAS/1000:.1f}B",770,y0-190,92,WHITE);txt(c,"fees",770,y0-120,58,WHITE)
    coin(c,"D",300,1500,1.45,t,(.8,-.3),"smug",None,(200,-60+math.sin(t*5)*10),talk=p.boca("D"))
@es_("kayak")
def _(c,p,t):
    bg(c,hx("6FD6D0"),t);dy=abs(math.sin(t*4))*8
    c.save();c.translate(560,860+dy);c.rotate(-.12);c.move_to(-470,0);c.curve_to(-300,-120,300,-120,470,0);c.curve_to(300,110,-300,110,-470,0);path_fs(c,CORAL,16);c.save();c.scale(1,.3);c.arc(0,-60,120,0,7);c.restore();path_fs(c,INK,0);c.restore()
    carro(c,600,1500,1.55);coin(c,"N",230,1500,1.0,t,(.5,-.6),p.get("cara","flat"),(-180,40),(230,-40),talk=p.boca("K"));coin(c,"D",925,1500,.8,t,(-.7,-.5),"smug",talk=p.boca("D"))
@es_("mini")
def _(c,p,t):
    bg(c,RED,t);perrito(c,540,1120,1.55,0);coin(c,"N",330,1780,1.15,1.3,(.4,-.9),"panic",(-230,-200),(230,-200));coin(c,"D",800,1780,1.25,1.3,(-.4,-.9),"smug")
