"""Expensive Oops #1: la errata de 2005 en la bolsa de Tokio. Cifras calculadas aquí, no escritas a mano."""
from dibujo import *
OFRE,HAY=610000,14500; VECES=int(OFRE/HAY); PERD,INDEM=40.7,10.7; PARTE=INDEM/PERD
LILA,ROSA,AGUA=map(hx,("B79CFF","FF9EBB","6FD6D0"))
@lambda f:ES.setdefault("papeles",f)
def _(c,p,t):
    bg(c,CORAL,t)
    for i in range(64):
        x=(i*197)%1080; v=620+(i*83)%330; st=(i*.137)%1.6-.5; y=-120+max(0,p.t-st)*v*1.15; g=1500-((i*61)%170)
        paper(c,x,min(y,g+40),math.sin(i*2.3+(t*3 if y<g else 0))*.6,1.1)
    q=math.sin(t*22); coin(c,"N",540,1500,1.45,t,(0,-.8),"panic",(-250,-150+q*26),(250,-150-q*26),talk=.4,sq=q*.12)
    for i in range(34):
        x=(i*263+90)%1080; k=cl((p.t-.1-i*.05)/.35)
        if k>0: paper(c,x,1960-k*(440-((i*71)%230))+60,math.sin(i*5.1)*.5,1.25)
    k=pop((p.t-p.get("num",1.3))/.25)
    if p.t>p.get("num",1.3): c.save(); c.translate(540,735); c.rotate(-.06); c.scale(k,k); txt(c,f"{VECES}×",0,50,260,BUT,44,INK); c.restore()
@lambda f:ES.setdefault("mesa",f)
def _(c,p,t):
    bg(c,MINT,t); ventana(c,70,560,300,330) if not p.get("cerca") else None
    mal=p.get("mal"); sh=math.sin(t*60)*12*cl(1-p.t/.35) if mal else 0; c.save(); c.translate(sh,0)
    monitor(c,400,600,620,500,[] if p.get("cerca") else [("SELL",f"{OFRE:,}"),("PRICE","¥1"),("","SENT")] if mal else [("SELL","1 share"),("PRICE",f"¥{OFRE:,}")]+([("","SENT")] if p.v("sent",0)>.5 else []),hx("FF6B7D") if mal else hx("7DF0B5"),pie=240); c.restore()
    if p.v("usd",0)>.02 and not p.get("cerca"): c.save(); c.translate(710,955); k=p.v("usd"); c.scale(k,k); txt(c,"about $5,000",0,20,58,BUT); c.restore()
    ty=math.sin(t*26)*20*p.v("teclea",0); m=p.get("cara","flat"); alto=p.get("alto")
    coin(c,"N",215,1500,.95,t,(p.v("mx",.7),p.v("my",-.7)),m,(-165,-190) if alto else (-75,78+ty),(190,-190) if alto else (95,78-ty),talk=p.boca("K"))
    desk(c); keyb(c)
@lambda f:ES.setdefault("cambio",f)
def _(c,p,t):
    bg(c,LILA,t); u=p.v("u",0); a=u*math.pi
    for y,l in((760,"SHARES"),(1130,"PRICE IN YEN")):
        rr(c,110,y,860,270,40); path_fs(c,hx("12182F"),14); txt(c,l,160,y+62,42,hx("8C97C9"),al=0)
    ya,yb=760+205,1130+205; m=(ya+yb)/2; d=(yb-ya)/2; k=1+.25*math.sin(a); col=hx("FF6B7D") if u>.5 else hx("7DF0B5")
    txt(c,"1",540-math.sin(a)*330,m-math.cos(a)*d,140*k,col); txt(c,f"{OFRE:,}",540+math.sin(a)*70,m+math.cos(a)*d,140*k,col)
    if u>.95: coin(c,"N",885,1720,.8,t,(-.5,-.9),"panic",(-230,-150),(200,-150))
@lambda f:ES.setdefault("barras",f)
def _(c,p,t):
    bg(c,SKY,t); mh=800; k=ez((p.t-.5)/1.2); hs=mh*HAY/OFRE; y0=1500
    c.rectangle(560,y0-mh*k,190,mh*k+1); path_fs(c,RED,12); c.rectangle(810,y0-hs,190,hs); path_fs(c,hx("35B27F"),12)
    txt(c,"OFFERED",655,y0+75,46); txt(c,"EXISTED",905,y0+75,46)
    if k>.95: txt(c,f"{OFRE:,}",655,y0-mh-28,58,INK,14)
    txt(c,f"{HAY:,}",905,y0-hs-30,58,INK,14)
    coin(c,"D",-200+ez(p.t/.4)*490,1500,1.5,t,(p.v("mx",.8),-.2),"smug",None,(200,-70+math.sin(t*5)*10),talk=p.boca("D"))
@lambda f:ES.setdefault("cancelar",f)
def _(c,p,t):
    bg(c,BUT,t); no=p.v("no",0)>.5; tn=p.t-p.get("tno",0); z=p.v("golpes",0); hit=abs(math.sin(t*(11+8*z)))*(1 if z else 0)
    c.save(); c.translate(math.sin(t*60)*12*cl(1-tn/.35) if no else 0,0)
    monitor(c,400,600,620,500,[] if p.get("cerca") else [("ORDER","CANCEL")]+([("ANSWER","NO.")] if no else []),hx("FF6B7D") if no else hx("7DF0B5"),pie=240)
    for i in range(int(p.v("mas",0)+.01)): rr(c,480+i*70,905+i*46,320,84,14); path_fs(c,RED,9); txt(c,"NO.",640+i*70,968+i*46,62,WHITE)
    c.restore()
    coin(c,"N",215,1500,.95,t,(.8,.1 if z else -.7),p.get("cara","panic"),(-150,90),(270,20+hit*75) if z else (190,-60),talk=p.boca("K"),sq=hit*.15)
    desk(c); q=22*(hit>.7); c.save(); c.translate(475,1296); c.scale(1,.42); c.arc(0,q*2,72,math.pi,0); c.restore(); c.close_path(); path_fs(c,RED,12)
    rr(c,385,1290,180,40,10); path_fs(c,hx("454C70"),12)
    coin(c,"D",890,1330,.78,t,(-.8,-.2),"smug",(-160,20),(160,20),talk=p.boca("D"))
@lambda f:ES.setdefault("factura",f)
def _(c,p,t):
    bg(c,ROSA,t); tc=p.get("cae",2.0); d=p.t-tc; y=1500-300-(1200*(1-cl((d+.28)/.28)**2) if d<0 else 0); s=cl(d/.05) if d>0 else 0
    sh=math.sin(t*70)*16*cl(1-d/.4) if d>0 else 0; c.save(); c.translate(0,sh)
    if d<=0: coin(c,"N",540,1500,1.35,t,(0,-.9 if p.t>tc-.9 else .2),"panic" if p.t>tc-.9 else "flat",talk=0)
    else:
        c.save(); c.translate(540,1500); c.scale(1.5,.17); coin(c,"N",0,0,1.35,t,(0,0),"panic",(-330,120),(330,120)); c.restore()
    if p.t>tc-.3:
        yy=y-60*(d>0)*0; c.move_to(330,yy-520); c.line_to(750,yy-520); c.line_to(930,yy+215); c.line_to(150,yy+215); c.close_path(); path_fs(c,hx("454C70"),16)
        c.arc(540,yy-580,70,0,7); c.set_source_rgb(*INK); c.set_line_width(34); c.stroke(); c.arc(540,yy-580,70,0,7); c.set_source_rgb(*hx("5B6285")); c.set_line_width(14); c.stroke()
        n=330*ez(d/.9)
        if d>0: txt(c,"ABOUT",540,yy-300,64,hx("B9C2F0")); txt(c,f"${n:.0f}",540,yy-70,205,BUT); txt(c,"MILLION",540,yy+90,116,WHITE)
    if 0<d<.5:
        for i in range(10):
            a=math.pi+i*math.pi/9; r=430+d*700; c.arc(540+math.cos(a)*r,1500+math.sin(a)*r*.35,46*(1-d*2),0,7); path_fs(c,WHITE,8)
    c.restore()
@lambda f:ES.setdefault("juicio",f)
def _(c,p,t):
    bg(c,AGUA,t); k=p.v("reparto",0)
    if k<.02:
        monitor(c,560,760,420,360,[],WHITE,pie=0); c.save(); c.translate(770,930)
        for sx in(-1,1): c.arc(sx*70,-20,20,0,7); c.set_source_rgb(*hx("7DF0B5")); c.fill()
        c.set_source_rgb(*hx("7DF0B5")); c.set_line_width(14); c.move_to(-60,60); c.line_to(60,60); c.stroke(); c.restore()
        c.rectangle(600,1120,340,380); path_fs(c,hx("8A5A3C"),12); rr(c,560,1085,420,60,14); path_fs(c,hx("70452D"),12); txt(c,"DEFENDANT",770,1330,46,WHITE)
        coin(c,"N",270,1500,1.15,t,(.9,-.1),"mad",(-215,60),(330,-40+math.sin(t*14)*10),talk=p.boca("K"))
    else:
        txt(c,"LOST",130,620,54,INK,al=0); txt(c,"¥40.7 billion",950,620,54,INK,al=1); rr(c,130,645,820,130,26); path_fs(c,WHITE,12)
        c.save(); rr(c,130,645,820,130,26); c.clip(); c.rectangle(130,645,820,130); c.set_source_rgb(*RED); c.fill(); c.restore(); rr(c,130,645,820,130,26); path_fs(c,None,12)
        txt(c,"COURT SAID",130,865,54,INK,al=0); txt(c,"¥10.7 billion",950,865,54,INK,al=1); rr(c,130,890,820,130,26); path_fs(c,WHITE,12)
        c.save(); rr(c,130,890,820,130,26); c.clip(); c.rectangle(130,890,820*PARTE*k,130); c.set_source_rgb(*hx("35B27F")); c.fill(); c.restore(); rr(c,130,890,820,130,26); path_fs(c,None,12)
        coin(c,"D",330,1500,1.02,t,(.3,-.8),"smug",None,(190,-90),talk=p.boca("D")); coin(c,"N",760,1500,.84,t,(-.4,-.8),"mad" if k<.9 else "flat",talk=0)
@lambda f:ES.setdefault("tienda",f)
def _(c,p,t):
    bg(c,hx("FFB35C"),t)
    for i in range(2): c.rectangle(0,1000+i*250,W,26); c.set_source_rgba(*INK,.16); c.fill()
    rr(c,230,640,620,400,34); path_fs(c,hx("454C70"),14); rr(c,262,672,556,336,18); path_fs(c,hx("8CC8FF"),8)
    c.save(); rr(c,262,672,556,336,18); c.clip(); c.arc(420,1050,190,0,7); c.set_source_rgb(*hx("35B27F")); c.fill(); c.arc(700,1080,220,0,7); c.fill(); c.arc(710,760,44,0,7); c.set_source_rgb(*BUT); c.fill(); c.restore()
    rr(c,120,1070,840,44,12); path_fs(c,hx("8A5A3C"),12)
    k=pop((p.t-p.get("precio",1.2))/.25)
    if p.t>p.get("precio",1.2): c.save(); c.translate(800,640); c.rotate(.14+math.sin(t*3)*.04); c.scale(k,k); c.arc(0,0,135,0,7); path_fs(c,RED,14); txt(c,"$1",0,52,150,WHITE); c.restore()
    coin(c,"N",290,1500,.98,t,(.4,-.9),"happy",(-190,-120),(200,-120+math.sin(t*9)*18)); coin(c,"D",800,1500,1.1,t,(-.2,-.9),"flat",(-150,20),(150,20))
@lambda f:ES.setdefault("mini",f)
def _(c,p,t):
    ES["papeles"](c,P(p,num=99,_t=9),1.32)
