"""Who's Paying? #3: Boston, 1920. Fichas y caras inventadas: a la persona real solo se la nombra."""
from atrezo import *
CUPONES,GENTE,DINERO=61,40000,15e6
SEP,VERD=hx("E9D3A6"),hx("4E8F6B")
def sello_(c,x,y,s=1,a=0,col=CORAL,tx="5c"):
    en(c,x,y,s,a);c.new_path();n=7
    c.rectangle(-70,-88,140,176);path_fs(c,WHITE,9)
    for i in range(n):
        for q in(-88,88): c.arc(-60+i*20,q,6,0,7);path_fs(c,INK,0)
    rr(c,-52,-68,104,136,8);path_fs(c,col,7);c.arc(0,-14,30,0,7);path_fs(c,WHITE,6);txt(c,tx,0,52,38,WHITE);c.restore()
def calle(c,t,col=SEP):
    bg(c,col,t)
    for i,(x,h,q) in enumerate(((0,520,"C98A5B"),(190,640,"B5694B"),(400,560,"D9A066"),(640,680,"A85C44"),(870,580,"C98A5B"))):
        c.rectangle(x,1500-h-260,215,h+260);path_fs(c,hx(q),12)
        for a in range(2):
            for b in range(3): rr(c,x+34+a*88,1500-h-210+b*150,56,86,8);path_fs(c,BUT if (i+a+b)%3 else NOCHE,8)
def bolsa(c,x,y,s,tx="$"):
    en(c,x,y,s);c.move_to(-60,-190);c.curve_to(-190,-110,-180,0,-110,0);c.line_to(110,0);c.curve_to(180,0,190,-110,60,-190);c.close_path();path_fs(c,hx("D9A066"),13);rr(c,-72,-215,144,34,14);path_fs(c,MAD,10);txt(c,tx,0,-40,100);c.restore()
def mostrador(c,x,y,w,tx):
    rr(c,x-w/2,y-240,w,46,14);path_fs(c,MAD,13);c.rectangle(x-w/2+30,y-194,w-60,194);path_fs(c,MAD2,13);txt(c,tx,x,y-70,74,BUT)
@es_("puesto1")
def _(c,p,t):
    calle(c,t);coin(c,"N",350,1420,1.2,t,(.5,-.1),"happy" if p.boca("K")<.05 else "flat",(-240,-130+math.sin(t*9)*18),(250,-150-math.sin(t*9)*18),talk=p.boca("K"));mostrador(c,350,1520,620,"45 DAYS!")
    k=pop((p.t-.6)/.25);
    if p.t>.6: billete(c,230,700,1.15*k,-.08,1,"$100")
    if p.t>1.9: k=pop((p.t-1.9)/.3);billete(c,765,700,1.3*k,.08,1,"$150");letrero(c,"→".replace("→",">"),480,700,90,RED,WHITE)
    coin(c,"D",860,1500,1.1,t,(-.7,-.4),"flat");letrero(c,"Boston, 1920",540,1580,60,WHITE,INK)
@es_("duda")
def _(c,p,t):
    bg(c,SKY,t);billete(c,790,820,1.2,.1+math.sin(t*3)*.05,1,"+$50")
    if p.t>.5:
        for i in range(3): txt(c,"?",600+i*170,1120-(i%2)*70,150,WHITE,22,INK)
    coin(c,"D",360,1500,1.75,t,(.7,-.5),"flat",None,(230,-120),talk=p.boca("D"))
@es_("sellos")
def _(c,p,t):
    bg(c,RED,t)
    for i in range(16): sello_(c,90+(i*263)%930,600+((i*197+p.t*260)%880),.95,math.sin(t*2+i)*.3,(CORAL,VER,UVA,SKY2)[i%4],("5c","2c","1c")[i%3])
    coin(c,"N",540,1500,1.6,t,(0,-.6),"happy" if p.boca("K")<.05 else "flat",(-250,-200),(250,-200),talk=p.boca("K"));sello_(c,540-250*1.6,1500-310*1.6-200*1.6+20,1.2,-.2,BUT);sello_(c,540+250*1.6-20,1500-310*1.6-200*1.6+20,1.2,.2,VER)
@es_("mapa")
def _(c,p,t):
    c.set_source_rgb(*hx("7FC4E8"));c.paint();c.set_source_rgba(1,1,1,.35);c.set_line_width(9)
    for i in range(16): y=600+i*62;x=(i*137+t*30)%900;c.move_to(x,y);c.curve_to(x+30,y-18,x+50,y-18,x+80,y);c.stroke()
    for pts,l,lx,ly in((((0,640),(260,600),(330,760),(250,900),(300,1080),(150,1260),(0,1300)),"AMERICA",0,0),(((1080,600),(860,640),(760,800),(850,930),(780,1080),(900,1260),(1080,1300)),"EUROPE",0,0)):
        c.move_to(*pts[0]);[c.line_to(*q) for q in pts[1:]];c.close_path();path_fs(c,hx("8FCB8A"),14)
    letrero(c,"AMERICA",205,700,52,WHITE,INK);letrero(c,"EUROPE",890,700,52,WHITE,INK)
    letrero(c,"cheap",880,1050,64,BUT,INK,.05,K(dict(p,k=1.7),"k") if 0 else (pop((p.t-1.9)/.25) if p.t>1.9 else 0));letrero(c,"worth more",225,1050,60,VER,WHITE,-.05,pop((p.t-3.5)/.25) if p.t>3.5 else 0)
    u=ease((p.t-1.9)/1.9);x=850-620*u;y=940-math.sin(u*math.pi)*190;en(c,x,y,1);[sello_(c,i*22,i*-14,.85,-.12+i*.1,(CORAL,VER,UVA)[i]) for i in range(3)];c.restore()
    coin(c,"N",330,1560,.72,t,(.6,-.8),"happy",(-210,-120),(210,-120));coin(c,"D",760,1560,.85,t,(-.3,-.8),"flat");letrero(c,"The pitch, 1920",540,1150,56,CORAL,WHITE)
@es_("cara")
def _(c,p,t):
    bg(c,LILA,t);coin(c,"N",380,1500,1.3,t,(.0+math.sin(t*6)*.8,-.2),"panic",(-240,60),(240,60));coin(c,"D",830,1500,1.5,t,(-.8,-.4),"smug",(-190,-60),None,talk=p.boca("D"))
    globo(c,330,700,420,190,"uh...",96,pico=-1)
@es_("cola")
def _(c,p,t):
    calle(c,t,MINT);n=p.get("n",0)
    for f in(2,1,0):
        for i in range(9): x=-120+((i*150+f*70+t*70)%1350);gente(c,x,1500-f*95,.95-.08*f,t+i*.7,i+f,"happy",(-.6,0),0,(i+f)%2,("boina","gorra",None)[(i+f)%3])
    if n: letrero(c,f"{GENTE*ez(p.t/.8):,.0f} people",540,720,112,BUT,INK,-.03)
    else: coin(c,"N",250,1190,1.0,t,(.8,.2),"happy",(-220,-150),(250,-120),talk=p.boca("K"))
@es_("cadena")
def _(c,p,t):
    k=p["k"];bg(c,(BUT,CORAL,UVA)[k-1] if not p.get("q") else ROSA,t);n=k
    X=(200,540,880)
    for i in range(3):
        on=i<k;y=1010
        if on:
            gente(c,X[i],y,1.25,t+i,i*2+1,"happy" if i<k-1 or k==1 else "flat",(-.6,0),0,i<k-1);letrero(c,("1st","2nd","3rd")[i],X[i],1060,62,WHITE,INK,0,pop(p.t/.25) if i==k-1 else 1)
        else: rr(c,X[i]-95,y-250,190,250,40);c.set_source_rgba(*INK,.18);c.fill();txt(c,"?",X[i],y-75,150,WHITE)
        if 0<i<k: 
            u=((p.t*1.3+i*.3)%1);billete(c,X[i]-340*u,740-math.sin(u*math.pi)*110,.55,-.2+u*.3)
    coin(c,"N",310,1560,.85,t,(.2,-.9),"happy",(-220,-140),(220,-140),talk=p.boca("K"));coin(c,"D",790,1560,1.15,t,(-.2,-.9),"smug" if k>1 else "flat",talk=p.boca("D"))
@es_("auditoria")
def _(c,p,t):
    bg(c,AGUA,t);rr(c,150,1060,780,50,14);path_fs(c,MAD,13);c.rectangle(200,1110,680,390);path_fs(c,MAD2,13)
    rr(c,260,640,560,360,30);path_fs(c,hx("454C70"),14);rr(c,300,680,480,280,16);path_fs(c,NOCHE,9);c.arc(540,1010,26,0,7);path_fs(c,BUT,8)
    if p.t>2.1: k=pop((p.t-2.2)/.3) if p.t>2.2 else 0;letrero(c,f"${CUPONES}",540,820,190,WHITE,RED,-.04,k)
    else: [sello_(c,540+math.sin(i*2.1+t*5)*120,820+math.cos(i*1.7+t*4)*60,.8,i+t,(CORAL,VER,UVA)[i]) for i in range(3)]
    for i in range(4): sello_(c,240+i*62,1010-i%2*8,.5,-.1+.07*i,(CORAL,VER,UVA,SKY2)[i])
    coin(c,"N",240,1560,.75,t,(.5,-.9),"panic",(-200,-40),(200,-40));coin(c,"D",850,1560,1.0,t,(-.5,-.9),"smug",(-160,-120),None)
    if p.t>3.1: letrero(c,"he took in $15 million",540,1180,56,BUT,INK,.02,pop((p.t-3.1)/.25))
@es_("carcel")
def _(c,p,t):
    bg(c,GRIS,t);nb=p.get("nombre");
    for i in range(10): rr(c,30+(i*230)%950,640+(i*173)%700,150,60,8);c.set_source_rgba(*INK,.08);c.fill()
    coin(c,"N",430,1500,1.3,t,(.2,-.4),"flat" if not nb else "panic",(-190,-60),(190,-60),talk=p.boca("K"));sello_(c,430+190*1.3,1500-310*1.3-60*1.3,1.0,.1,CORAL)
    b=1 if not nb else ez((p.t-.25)/.18)
    if nb:
        for i in range(7): rr(c,60+i*128,-1000*(1-b)+590,34,930,14);path_fs(c,hx("5B6285"),11)
        c.rectangle(30,-1000*(1-b)+590,840,40);path_fs(c,hx("5B6285"),11)
        letrero(c,"PONZI SCHEME",530,770,96,RED,WHITE,-.05,pop((p.t-2.6)/.25) if p.t>2.6 else 0)
    coin(c,"D",900,1500,.95,t,(-.7,-.3),"smug")
@es_("mini")
def _(c,p,t):
    bg(c,RED,0);[sello_(c,x,y,1.25,a,q) for x,y,a,q in((190,960,-.25,VER),(890,960,.25,UVA),(540,900,.05,BUT))];coin(c,"N",380,1780,1.4,1.3,(.3,-.9),"happy",(-230,-190),(230,-190));coin(c,"D",860,1780,1.25,1.3,(-.5,-.7),"smug")
