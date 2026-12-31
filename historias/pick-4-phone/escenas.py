"""Pick One #4: el móvil de 1.000 $ pagado al mínimo de la tarjeta. Cuentas: 22,36 % al año, 1 % más intereses, nunca menos de 35 $."""
from atrezo import *
def cuentas(b=1000.,i=.2236/12,m=35):
    n=tot=0;h=[b]
    while b>.005: it=b*i;p=min(b+it,max(m,b*.01+it));b+=it-p;tot+=p;n+=1;h.append(b)
    return n,tot,h
MESES,TOTAL,HB=cuentas();assert MESES==42 and round(TOTAL)==1441 and round(HB[12])==782
def movil(c,x,y,s=1,a=0,m="happy",rota=0,t=0,talk=0):
    """móvil con cara. m: happy, flat, mal, muerto"""
    en(c,x,y,s,a);rr(c,-120,-230,240,460,40);path_fs(c,NOCHE,15);col=dict(happy=SKY,flat=LILA,mal=hx("C9B08A"),muerto=hx("4A4F66"))[m];rr(c,-98,-205,196,410,22);path_fs(c,col,8)
    for q in(-1,1):
        if m=="muerto": c.set_source_rgb(*WHITE);c.set_line_width(13);c.set_line_cap(1);[(c.move_to(q*42-20,-60-20*z),c.line_to(q*42+20,-60+20*z),c.stroke()) for z in(-1,1)]
        else: c.arc(q*42,-60,28,0,7);path_fs(c,WHITE,8);c.arc(q*42+5,-56,13,0,7);path_fs(c,INK,0)
        if m=="mal": c.rectangle(q*42-30,-92,60,28);path_fs(c,col,7)
    c.set_line_width(11);c.set_source_rgb(*(WHITE if m=="muerto" else INK))
    if m=="happy": c.arc(0,20,40,.1,math.pi-.1);c.close_path();path_fs(c,hx("7A1830"),8)
    else: c.move_to(-34,52);c.curve_to(-12,28,12,28,34,52);c.stroke()
    if rota:
        c.set_source_rgb(*WHITE);c.set_line_width(7);u=rota
        for pts in(((60,-205),(20,-120),(50,-40),(-10,40),(30,120),(-20,205)),((20,-120),(-50,-90),(-98,-110)),((-10,40),(-60,70),(-98,60)),((50,-40),(98,-20)),((30,120),(98,150))):
            c.move_to(*pts[0]);[c.line_to(*q) for q in pts[1:max(2,int(1+len(pts)*u))]];c.stroke()
    c.restore()
def ladrillo(c,x,y,s=1,a=0):
    en(c,x,y,s,a);rr(c,34,-330,30,120,12);path_fs(c,NOCHE,11);rr(c,-90,-230,180,460,22);path_fs(c,AZUL,15);rr(c,-62,-196,124,90,10);path_fs(c,hx("A7C080"),9);txt(c,"1999",0,-134,44)
    for i in range(12): rr(c,-62+(i%3)*44,-74+(i//3)*66,34,44,10);path_fs(c,GRIS,6)
    c.restore()
def hucha(c,x,y,s=1,q=0):
    en(c,x,y,s);[(rr(c,w,-46,44,46,10),path_fs(c,hx("F07F9E"),11)) for w in(-90,50)];c.save();c.scale(1.25,1);c.arc(0,-130,118,0,7);c.restore();path_fs(c,ROSA,14);c.arc(150,-120,42,0,7);path_fs(c,hx("F07F9E"),11);[(c.arc(w,-120,7,0,7),path_fs(c,INK,0)) for w in(138,162)];c.arc(84,-170,13,0,7);path_fs(c,INK,0);rr(c,-45,-252,90,18,8);path_fs(c,NOCHE,6)
    if 0<q<1: c.arc(0,-420+170*q,32,0,7);path_fs(c,BUT,9)
    c.restore()
def factura(c,x,y,s=1,a=0,tx="$35",t=0,cara=1):
    en(c,x,y,s,a)
    for q in(-1,1): limb(c,(q*50,150),(q*56,215),q*-4,15);limb(c,(q*112,20),(q*175,-30+math.sin(t*6+q)*14),q*10,13)
    rr(c,-120,-180,240,340,14);path_fs(c,WHITE,13);rr(c,-120,-180,240,62,14);path_fs(c,RED,10);txt(c,"BILL",0,-132,46,WHITE)
    if cara:
        for q in(-1,1): c.arc(q*40,-62,24,0,7);path_fs(c,WHITE,8);c.arc(q*40-6,-60,11,0,7);path_fs(c,INK,0)
        c.arc(0,-22,32,.1,math.pi-.1);c.close_path();path_fs(c,hx("7A1830"),8)
    txt(c,tx,0,100,84 if len(tx)<5 else 62,RED);c.restore()
def tiendaf(c,t,col=UVA):
    bg(c,col,t)
    for j in(0,1): rr(c,60,820+j*210,420,24,8);path_fs(c,WHITE,10);[movil(c,130+i*135,730+j*210,.34,0,"happy") for i in range(3)]
@es_("tiendaf")
def _(c,p,t):
    tiendaf(c,t);coin(c,"N",330,1520,1.3,t,(.7,-.2),"happy" if p.boca("K")<.05 else "flat",(-230,-60),(235,-150),talk=p.boca("K"));movil(c,330+235*1.3+30,1520-460*1.3-60,.82,.1+math.sin(t*4)*.05,"happy");letrero(c,"$35 a month",560,660,104,BUT,INK,-.03,pop((p.t-1.0)/.25) if p.t>1 else 0);coin(c,"D",880,1540,1.1,t,(-.7,-.3),"flat")
@es_("ladrillo")
def _(c,p,t):
    bg(c,MINT,t);hucha(c,270,1500,1.35,(p.t*1.2)%1);coin(c,"D",720,1520,1.75,t,(-.3,-.4),"smug" if p.boca("D")<.05 else "flat",(-170,40),(165,-60),talk=p.boca("D"));ladrillo(c,720+165*1.45,1520-280*1.75,.95,.1);letrero(c,"saving $50 a month",440,680,66,WHITE,INK,-.03,pop((p.t-.2)/.25) if p.t>.2 else 0)
@es_("selfi")
def _(c,p,t):
    bg(c,ROSA,t);coin(c,"N",430,1520,1.7,t,(.8,-.6),"smug" if p.boca("K")<.05 else "flat",(-235,60),(225,-150),talk=p.boca("K"));movil(c,430+240*1.7+20,1520-460*1.7,.75,.25,"happy");ladrillo(c,960,1420,.5,.1);coin(c,"D",880,1690,.9,t,(-.5,-.9),"flat")
    if .55<p.t<.68: c.set_source_rgba(1,1,1,.75);c.paint()
@es_("rota")
def _(c,p,t):
    k=p.get("k",0);bg(c,CORAL,t);r_=1 if k else cl((p.t-1.35)/.25);q=0 if k else cl((p.t-.6)/.75)
    movil(c,760,(870 if q<=0 else 870+260*q*q) if not k else 1130,1.25,(0 if not q else q*.5) if not k else .5,"mal" if r_ else "happy",r_)
    if not k: letrero(c,"6 months",300,680,90,BUT,INK,-.04)
    coin(c,"N",300,1540,1.3,t,(.8,-.1),"panic" if r_ and not k else ("smug" if k else "happy"),(-225,60 if not r_ or k else -170),(230,-60),talk=p.boca("K"))
@es_("paga")
def _(c,p,t):
    tiendaf(c,t,SKY2);u=ease((p.t-.3)/1.0);coin(c,"D",1250-620*u,1520,1.4,t,(-.4,-.4),"smug",(-165,-110),(165,40));n=int(cl((p.t-1.7)/.7)*5);[billete(c,250,1330-i*62,.85,(-.05,.05)[i%2],1,"$200") for i in range(n)]
    letrero(c,"year 2",820,660,84,BUT,INK,.03);letrero(c,"$1,000",350,930,120,VER,WHITE,-.05,pop((p.t-2.55)/.25) if p.t>2.55 else 0)
    if p.t>2.6: movil(c,900,1080,.8*pop((p.t-2.6)/.3),.1,"happy")
@es_("muere")
def _(c,p,t):
    c.set_source_rgb(*NOCHE);c.paint();c.rectangle(0,1500,W,420);c.set_source_rgba(0,0,0,.3);c.fill();m=p.t>1.0;q=ez((p.t-1.0)/.4);movil(c,560,1010+130*q,1.7,q*.32,"muerto" if m else "mal",1);letrero(c,"year 3",250,680,90,BUT,INK,-.04);coin(c,"N",210,1640,1.0,t,(.6,-.8),"panic",(-215,-160),(215,-160))
    if m: [(c.arc(740+i*26+math.sin(t*3+i)*12,900-((t*90+i*80)%300),24+i*8,0,7),c.set_source_rgba(.8,.83,.95,.35),c.fill()) for i in range(4)]
@es_("tumba")
def _(c,p,t):
    d=p.get("d",0);bg(c,hx("7E8FC9"),t,3000);c.rectangle(-50,1300,1200,800);path_fs(c,hx("5F9E6B"),14);en(c,500,1330,1);c.move_to(-170,0);c.line_to(-170,-300);c.arc(0,-300,170,math.pi,0);c.line_to(170,0);c.close_path();path_fs(c,GRIS,16);txt(c,"RIP",0,-300,110,AZUL);movil(c,0,-140,.44,0,"muerto",1);c.restore()
    coin(c,"N",200,1550,1.1,t,(.6,-.2) if not d else (.9,-.1),"flat" if not d else "panic",(-210,60),(210,60),talk=p.boca("K"));k=pop((p.t-.75)/.3) if p.t>.75 else 0
    if d and k: factura(c,540,1330,1.15*k,math.sin(t*5)*.05,f"${HB[36]:.0f}",t)
    coin(c,"D",880,1550,1.3,t,(-.7,-.2),"flat",(-160,60),(160,60),talk=p.boca("D"))
@es_("total")
def _(c,p,t):
    bg(c,BUT,t);n=MESES if p.get("d") else int(cl((p.t-.2)/2.3)*MESES)
    for i in range(MESES):
        x,y=126+(i%7)*138,650+(i//7)*92;rr(c,x-58,y-36,116,72,12);path_fs(c,WHITE if i>=n else hx("F9A08C"),7)
        if i<n: txt(c,"$35" if i<41 else "$6",x,y+17,46,INK)
    if p.get("d"): letrero(c,"1 phone",540,790,130,WHITE,INK,-.03);letrero(c,"paid for 1.44",580,1010,108,RED,WHITE,.03,pop((p.t-1.3)/.25) if p.t>1.3 else 0)
    elif p.t>4.9:
        k=pop((p.t-4.9)/.25);letrero(c,f"${TOTAL:,.0f}",540,900,220,RED,WHITE,-.05,k)
    elif p.t>2.9: letrero(c,"$1,000 phone",540,900,120,WHITE,INK,-.03,pop((p.t-2.9)/.25))
    coin(c,"N",240,1620,.95,t,(.4,-.9),"flat" if p.t<4.9 else "panic",(-210,-60),(210,-60));coin(c,"D",830,1620,1.2,t,(-.4,-.9),"smug",(-165,-60),None,talk=p.boca("D"))
@es_("idea")
def _(c,p,t):
    on=p.t>1.5;bg(c,SKY if not on else UVA,t);coin(c,"N",400,1530,1.6,t,(.1,.7) if not on else (.8,-.5),"flat" if not on or p.boca("K")>.05 else "happy",(-235,110 if not on else -160),(235,110 if not on else -160),talk=p.boca("K"))
    if on: k=pop((p.t-1.5)/.25);[(c.move_to(860+math.cos(a)*190*k,860+math.sin(a)*190*k),c.line_to(860+math.cos(a)*250*k,860+math.sin(a)*250*k)) for a in [i*math.pi/5+t for i in range(10)]];c.set_source_rgb(*BUT);c.set_line_width(20);c.stroke();movil(c,860,860,.62*k,.08,"happy")
    coin(c,"D",900,1620,1.0,t,(-.7,-.6),"flat")
@es_("mini")
def _(c,p,t):
    bg(c,UVA,0);movil(c,330,1220,1.25,-.12,"muerto",1);factura(c,800,1200,1.3,.08,"$35",1);coin(c,"N",280,1860,1.05,1.3,(.4,-.9),"panic",(-215,-160),(215,-160));coin(c,"D",850,1860,1.15,1.3,(-.4,-.9),"smug")
