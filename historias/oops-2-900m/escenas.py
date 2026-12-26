"""Expensive Oops #2: el envío de 894 millones (agosto de 2020). Cifras: CNBC, 8-9-2022."""
from dibujo import *
QUISO,ENVIO,RETUVO=7.8,894,500; VECES=int(ENVIO/QUISO); assert VECES==114
UVA,LILA,VER,ROSA,NOCHE,CREMA=map(hx,("6A5AE0","B79CFF","35B27F","FF9EBB","2B2F5C","FFE9B0"))
def es_(n): return lambda f:ES.setdefault(n,f)
def juez(c,x,y,s,t,cara="flat",look=(0,.2)):
    c.save();c.translate(x,y);c.scale(s,s);coin(c,"D",0,0,1,t,look,cara,(-120,60),(120,60))
    for a in(-1,1):
        for i in range(4): c.arc(a*(118+(i%2)*14),-292+i*52,40,0,7);path_fs(c,WHITE,9)
    for i in range(5): c.arc(-92+i*46,-352-(18 if 0<i<4 else 0),38,0,7);path_fs(c,WHITE,9)
    c.restore()
def estrado(c,x,y,w): rr(c,x-w/2,y,w,56,14);path_fs(c,hx("8A5A3C"),13);c.rectangle(x-w/2+30,y+56,w-60,1500-y-56);path_fs(c,hx("70452D"),13)
@es_("envio")
def _(c,p,t):
    bg(c,UVA,t);k=p.t>p.get("t0",2.6)
    if k:
        for i in range(26):
            q=(p.t-p.get("t0",2.6)-(i%9)*.07)*1.1
            if q>0: billete(c,540+math.cos(i*2.4)*q*700,1010+math.sin(i*1.7)*q*420-q*120,.5,i+q*3)
    rr(c,150,620,780,330,46);path_fs(c,WHITE,16);txt(c,"SEND" if not k else "SENT",540,715,64,hx("5B6285"));n=QUISO if not k else QUISO+(ENVIO-QUISO)*ez((p.t-p.get("t0",2.6))/.6)
    txt(c,f"${n:,.1f}M" if n<100 else f"${n:,.0f}M",540,880,150,RED if k else VER)
    coin(c,"N",300,1500,.98,t,(.4,-.8),"panic" if k else "happy",(-190,-150) if k else (-190,20),(200,-160));rr(c,560,1390,420,110,30);path_fs(c,hx("454C70"),12);txt(c,"SEND",770,1468,70,WHITE)
@es_("redondeo")
def _(c,p,t):
    bg(c,CREMA,t);coin(c,"N",540,1500,1.75,t,(p.v("mx",.5),-.1),"flat",(-250,-60),(260,-120+math.sin(t*10)*16),talk=p.boca("K"))
@es_("prestamo")
def _(c,p,t):
    bg(c,MINT,t);banco(c,250,1130,.72);k=ez((p.t-.6)/1.0);k2=p.t>p.get("t1",3.2)
    for i,(x,y) in enumerate(((720,700),(920,860),(720,1020))): coin(c,"DN"[i%2],x,y+130,.42 if i%2 else .52,t+i,(-.5,-.3),"panic" if k2 else "flat",(-150,-140) if k2 else None,(150,-140) if k2 else None)
    for i in range(14 if k2 else 3):
        q=(p.t*.9+i*.071*(1 if k2 else 4.6))%1;billete(c,330+q*430,960-math.sin(q*3.1)*(150+(i%4)*60),.34 if not k2 else .46,q*3+i)
    if k2: u=pop((p.t-p.get("t1",3.2))/.25);c.save();c.translate(540,1330);c.rotate(-.05);c.scale(u,u);rr(c,-430,-85,860,170,30);path_fs(c,RED,15);txt(c,"PAID IN FULL",0,42,112,WHITE);c.restore()
    else: txt(c,"interest payment",540,1330,70,INK)
@es_("reparto")
def _(c,p,t):
    bg(c,SKY,t);k=ez((p.t-.2)/.7);k2=ez((p.t-p.get("t1",1.7))/.7);a=(ENVIO-RETUVO)/ENVIO;x0,w0=120,840;y=720
    rr(c,x0,y,w0,210,34);path_fs(c,WHITE,14);c.save();rr(c,x0+7,y+7,w0-14,196,28);c.clip();c.rectangle(x0,y,w0*a*k,210);c.set_source_rgb(*VER);c.fill();c.rectangle(x0+w0*a,y,w0*(1-a)*k2,210);c.set_source_rgb(*RED);c.fill();c.restore();rr(c,x0,y,w0,210,34);path_fs(c,None,14)
    if k>.8: txt(c,"returned",x0+w0*a/2,y+128,64,WHITE)
    if k2>.8: txt(c,"KEPT",x0+w0*(1+a)/2,y+128,84,WHITE);txt(c,f"about ${RETUVO} million",x0+w0*(1+a)/2,y+290,52,INK)
    coin(c,"D",300,1500,1.3,t,(.6,-.6),"smug",None,(190,-110),talk=p.boca("D"))
@es_("mio")
def _(c,p,t):
    bg(c,CORAL,t);[billete(c,190+(i%5)*175,1450-(i//5)*70,.8,.1*(-1)**i) for i in range(15)]
    coin(c,"N",540,1290,1.35,t,(0,-.2),"happy" if p.boca("K")<.05 else "flat",(-240,-120+math.sin(t*12)*20),(240,-120-math.sin(t*12)*20),talk=p.boca("K"))
@es_("juicio1")
def _(c,p,t):
    bg(c,LILA,t);txt(c,"2021",860,690,96,WHITE,20,INK);juez(c,540,1080,1.15,t,"smug");estrado(c,540,1060,620)
    if p.t>p.get("t0",1.9): k=pop((p.t-p.get("t0",1.9))/.25);c.save();c.scale(1,1);c.translate(868,930);c.scale(k,k);globo(c,0,0,350,170,"KEEP IT",78,BUT,INK,-1);c.restore()
@es_("amo")
def _(c,p,t):
    bg(c,ROSA,t)
    for i in range(12): x=(i*173)%1080;y=1500-((p.t*330+i*140)%1050);c.save();c.translate(x,y);s=.7+(i%3)*.25;c.scale(s,s);c.move_to(0,30);c.curve_to(-70,-20,-40,-70,0,-34);c.curve_to(40,-70,70,-20,0,30);c.close_path();path_fs(c,RED,9);c.restore()
    coin(c,"N",540,1500,1.6,t,(0,-.5),"happy" if p.boca("K")<.05 else "flat",(-150,90),(150,90),talk=p.boca("K"))
@es_("juicio3")
def _(c,p,t):
    bg(c,NOCHE,t);txt(c,"2022",540,660,110,WHITE)
    for i,x in enumerate((220,540,860)):
        q=ez((p.t-.15-i*.2)/.35);juez(c,x,1180+(1-q)*500,.98,t+i,"flat",(0,.4))
    estrado(c,540,1170,1040)
@es_("devuelve")
def _(c,p,t):
    bg(c,NOCHE,t);[juez(c,x,1240,1.0,t+i,"smug",(0,.3)) for i,x in enumerate((220,860))];juez(c,540,1240,1.3,t,"smug",(0,.2));estrado(c,540,1230,1040)
    k=pop((p.t-.05)/.22);c.save();c.translate(540,700);c.scale(k,k);rr(c,-440,-110,880,220,40);path_fs(c,RED,16);txt(c,"GIVE IT BACK",0,44,118,WHITE);c.restore();coin(c,"N",130,1560,.5,t,(.5,-.9),"panic")
@es_("tele")
def _(c,p,t):
    bg(c,hx("FFB35C"),t);rr(c,300,640,560,370,32);path_fs(c,hx("454C70"),14);rr(c,332,672,496,306,16);path_fs(c,SKY,8);c.arc(810,650,120,0,7);path_fs(c,RED,14);txt(c,"$1",810,698,130,WHITE)
    coin(c,"N",330,1500,1.05,t,(.4,-.8),p.get("cara","flat"),(-200,-60),(200,-150),talk=p.boca("K"));coin(c,"D",790,1500,1.1,t,(-.5,-.3),"smug",talk=p.boca("D"))
@es_("mini")
def _(c,p,t):
    bg(c,UVA,0)
    for i in range(40): billete(c,(i*197)%1080,900+(i*131)%900,.72,math.sin(i*2)*.6)
    coin(c,"N",540,1700,1.5,1.32,(0,-.7),"panic",(-250,-190),(250,-190))
    for i in range(14): billete(c,(i*163+60)%1080,1650+(i*61)%230,.85,math.sin(i*3)*.5)
