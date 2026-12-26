"""Who's Paying? #2: tarjetas regalo. Starbucks, informe anual del año fiscal 2025 (28-9-2025), millones de dólares."""
from dibujo import *
ROTO=200.4+22.0; GUARDADO=1751.7; CARGA,GASTO=25,21
assert round(ROTO)==222 and round(GUARDADO/1000,1)==1.8
VER,ROSA,LILA,CREMA,NOCHE,UVA=map(hx,("35B27F","FF9EBB","B79CFF","FFE9B0","2B2F5C","6A5AE0"))
def es_(n): return lambda f:ES.setdefault(n,f)
def vaso(c,x,y,s,vivo=1,a=0):
    c.save();c.translate(x,y);c.rotate(a);c.scale(s,s);c.move_to(-95,-250);c.line_to(95,-250);c.line_to(70,0);c.line_to(-70,0);c.close_path()
    if vivo:
        path_fs(c,WHITE,13);c.move_to(-87,-170);c.line_to(87,-170);c.line_to(77,-70);c.line_to(-77,-70);c.close_path();path_fs(c,hx("C98B53"),10);rr(c,-112,-290,224,46,16);path_fs(c,hx("8A5A3C"),12)
    else: c.set_source_rgba(1,1,1,.25);c.fill_preserve();c.set_source_rgba(*INK,.55);c.set_line_width(10);c.set_dash([26,20]);c.stroke();rr(c,-112,-290,224,46,16);c.stroke();c.set_dash([])
    c.restore()
def cajon(c,x,y,w,h,abre=1):
    rr(c,x-w/2,y,w,h,20);path_fs(c,hx("8A5A3C"),14);rr(c,x-w/2+28,y+28,w-56,h-56,12);path_fs(c,None,7,hx("70452D"));rr(c,x-70,y+h/2-16,140,32,14);path_fs(c,BUT,10)
@es_("nadie")
def _(c,p,t):
    bg(c,MINT,t)
    for i in range(12): vaso(c,170+(i%4)*247,840+(i//4)*330,.86,i>=int(cl((p.t-1.6)/1.0)*13))
    k=pop((p.t-.5)/.3)
    if p.t>.5: c.save();c.translate(540,960);c.rotate(-.05);c.scale(k,k);rr(c,-440,-130,880,260,44);path_fs(c,INK,0);txt(c,f"${ROTO:.0f} MILLION",0,42,122,BUT);c.restore()
@es_("comosevende")
def _(c,p,t):
    bg(c,CORAL,t);vaso(c,800,1500,1.5,0);coin(c,"N",350,1500,1.4,t,(.7,-.1),"flat",(-240,-40),(230,-130+math.sin(t*8)*14),talk=p.boca("K"))
@es_("regalo")
def _(c,p,t):
    bg(c,SKY,t);k=pop((p.t+.05)/.25);tarjeta(c,690,860,1.05*k,.1+math.sin(t*3)*.04,VER,"GIFT","$25");coin(c,"D",320,1500,1.4,t,(.7,-.4),"smug",None,(200,-120),talk=p.boca("D"))
@es_("cuatro")
def _(c,p,t):
    bg(c,ROSA,t);t1,t2=p.get("t1",1.6),p.get("t2",3.0);v=CARGA if p.t<t1 else CARGA-(CARGA-(CARGA-GASTO))*ez((p.t-t1)/.7);q=ez((p.t-t2)/.6)
    cajon(c,540,1150,820,350)
    c.save();c.rectangle(0,0,W,1150 if q>.2 else H);c.clip();tarjeta(c,540,800+q*300,1.25,.05*math.sin(t*3),VER,"GIFT",f"${v:.0f}");c.restore()
    if q>=1: k=pop((p.t-t2-.6)/.25);c.save();c.translate(540,730);c.scale(k,k);txt(c,f"${CARGA-GASTO} left",0,40,150,WHITE,26,INK);c.restore()
@es_("monton")
def _(c,p,t):
    bg(c,NOCHE,t);n=int(cl(p.t/2.2)*60)
    for i in range(n):
        x=90+(i*173)%900;y=1490-(i//8)*62;d=max(0,1-(p.t-i*.036)*3);tarjeta(c,x,y-d*700,.42,math.sin(i*4)*.4,(VER,CORAL,UVA,SKY)[i%4],"GIFT","")
    txt(c,f"${GUARDADO/1000*ez(p.t/2.4):.1f} billion",540,740,140,BUT,26,INK);txt(c,"waiting on cards and rewards",540,820,54,WHITE)
@es_("prestamo")
def _(c,p,t):
    bg(c,BUT,t);[billete(c,300+((p.t*.6+i*.2)%1)*480,1010-math.sin(((p.t*.6+i*.2)%1)*3.1)*190,.5,((p.t*.6+i*.2)%1)*2) for i in range(5)]
    vaso(c,850,1500,1.55);coin(c,"N",300,1500,1.25,t,(.7,-.1),p.get("cara","mad"),(-215,40),(240,-60),talk=p.boca("K"))
    if p.get("d"): 
        coin(c,"D",590,1530,.7,t,(-.4,-.3),"smug",talk=p.boca("D"));k=pop((p.t-.5)/.25)
        if p.t>.5: c.save();c.translate(540,720);c.scale(k,k);txt(c,"0% interest",0,40,150,WHITE,26,INK);c.restore()
@es_("palabra")
def _(c,p,t):
    bg(c,LILA,t);k=pop((p.t-p.get("t0",2.9))/.25) if p.t>p.get("t0",2.9) else 0
    for i in range(6): tarjeta(c,190+(i%3)*350,1080+(i//3)*230,.62,.06*(-1)**i,hx("8C97C9"),"GIFT","$?")
    if k: c.save();c.translate(540,790);c.rotate(-.04);c.scale(k,k);rr(c,-460,-120,920,240,40);path_fs(c,RED,16);txt(c,"BREAKAGE",0,56,160,WHITE);c.restore()
    if p.get("cifra"): txt(c,f"${ROTO:.0f} million",540,1010,120,WHITE,24,INK)
@es_("cajonN")
def _(c,p,t):
    bg(c,CREMA,t);coin(c,"N",560,1290,1.2,t,(p.v("mx",0),p.v("my",.8)),p.get("cara","flat"),(-190,150),(190,150),talk=p.boca("K"));[tarjeta(c,300+i*120,1170+(i%2)*20,.5,-.3+i*.12,(VER,CORAL,UVA,SKY,RED)[i],"GIFT","") for i in range(5)]
    cajon(c,540,1200,860,300);coin(c,"D",905,1580,.66,t,(-.6,-.6),"smug",talk=p.boca("D"))
@es_("mini")
def _(c,p,t):
    bg(c,MINT,0);[vaso(c,200+(i%3)*340,1130+(i//3)*340,1.0,0) for i in range(6)];coin(c,"N",540,1760,1.35,1.3,(0,-.8),"panic",(-250,-170),(250,-170))
