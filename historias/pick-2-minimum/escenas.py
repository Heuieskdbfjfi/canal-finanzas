"""Pick One #2: 3.000 $ al 22,36 % (media de tarjetas con deuda en EE. UU., G.19). Mínimo = 1 % + intereses, nunca menos de 35 $."""
from dibujo import *
B0,TAE,SUELO=3000,22.36,35
def corre(fijo=None):
    b,L,q=B0,[],[]
    while b>.005:
        i=b*TAE/1200;p=min(fijo or max(SUELO,b*.01+i),b+i);b=b+i-p;L.append(b);q.append(p)
    return L,q
LN_,PN=corre();LD_,PD=corre(round(PN[0],2));AN,AD=len(LN_)/12,len(LD_)/12;IN,ID=sum(PN)-B0,sum(PD)-B0
assert round(PN[0])==86 and AD<5 and 12<AN<12.5 and round(IN-ID,-2)==2200
UVA,NOCHE,AGUA,VER=map(hx,("6A5AE0","2B2F5C","6FD6D0","35B27F"))
def es_(n): return lambda f:ES.setdefault(n,f)
def bola(c,x,y,r,tx):
    c.arc(x,y,r,0,7);path_fs(c,hx("454C70"),14);c.arc(x-r*.35,y-r*.4,r*.16,0,7);path_fs(c,hx("8C97C9"),0);txt(c,tx,x,y+r*.14,r*.42,WHITE)
def mitades(c,t,a=CORAL,b=SKY):
    c.rectangle(0,0,540,H);c.set_source_rgb(*a);c.fill();c.rectangle(540,0,540,H);c.set_source_rgb(*b);c.fill();c.rectangle(0,1500,W,420);c.set_source_rgba(*INK,.14);c.fill();c.rectangle(532,0,16,H);c.set_source_rgb(*INK);c.fill()
@es_("deuda")
def _(c,p,t):
    mitades(c,t);
    for x,k,s in((270,"N",.92),(810,"D",1.2)):
        q=min(1,max(0,(p.t+.1)/.35));y=820-(1-q*q)*700;bola(c,x,y,170,"$3,000");coin(c,k,x,1500,s,t,(0,-.9),"panic" if k=="N" else "flat",(-190 if k=="N" else -130,-190 if k=="N" else -140),(190 if k=="N" else 130,-190 if k=="N" else -140))
@es_("iguales")
def _(c,p,t):
    mitades(c,t);F=(("same card",.1),("same rate",1.0),(f"${PN[0]:.0f}",2.2))
    for x,k,s in((270,"N",.8),(810,"D",1.05)):
        for i,(l,a) in enumerate(F):
            u=pop((p.t-a)/.25)
            if p.t>a: c.save();c.translate(x,660+i*165);c.scale(u,u);rr(c,-220,-64,440,128,30);path_fs(c,BUT if i==2 else WHITE,12);txt(c,l,0,26 if i<2 else 34,62 if i<2 else 96);c.restore()
        coin(c,k,x,1500,s,t,(.4 if k=="N" else -.4,-.7),"flat" if k=="N" else "smug")
@es_("minimo")
def _(c,p,t):
    bg(c,CORAL,t);rr(c,560,640,420,560,26);path_fs(c,WHITE,14);txt(c,"STATEMENT",770,725,56);c.rectangle(600,760,340,8);c.set_source_rgb(*INK);c.fill()
    for i in range(3): rr(c,610,800+i*52,300-i*50,20,10);path_fs(c,hx("DDE3F5"),0)
    rr(c,600,980,340,180,20);path_fs(c,BUT,10);txt(c,"MINIMUM",770,1040,50);txt(c,f"${PN[0]:.0f}",770,1130,84)
    coin(c,"N",280,1500,1.22,t,(.8,-.3),"happy" if p.boca("K")<.05 else "flat",(-215,40),(260,-40),talk=p.boca("K"))
@es_("fijo")
def _(c,p,t):
    bg(c,SKY,t);k=int(cl(p.t*6,0,6))
    for i in range(6):
        if i<k+1: tx=f"${PN[0]:.0f}";billete(c,650+(i%2)*260,690+(i//2)*170,.78,.04*(-1)**i,1,tx)
    coin(c,"D",310,1500,1.45,t,(.8,-.3),"smug",None,(200,-70),talk=p.boca("D"))
@es_("trampa")
def _(c,p,t):
    bg(c,NOCHE,t);u=ez((p.t-p.get("t0",1.0))/2.6);m=int(u*96);x0,w0=120,840
    for j,(l,v,mx,col) in enumerate((("DEBT",LN_[m] if m else B0,B0,RED),("MINIMUM",PN[m],PN[0],BUT))):
        y=690+j*250;txt(c,l,x0,y-24,56,WHITE,al=0);txt(c,f"${v:,.0f}",x0+w0,y-24,72,WHITE,al=1);rr(c,x0,y,w0,110,26);path_fs(c,hx("454C70"),12);rr(c,x0,y,max(60,w0*v/mx),110,26);path_fs(c,col,12)
    txt(c,f"Year {1+m//12}",540,1190,84,hx("B9C2F0"));coin(c,"N",290,1500,.62,t,(.3,-.8),"happy");coin(c,"D",800,1500,.7,t,(-.3,-.8),"flat")
@es_("barato")
def _(c,p,t):
    bg(c,BUT,t)
    for i in range(8): billete(c,540+math.cos(i*.8+t)*400,960+math.sin(i*.8+t)*330,.55,i+t)
    coin(c,"N",540,1500,1.6,t,(0,-.4),"happy" if p.boca("K")<.05 else "flat",(-230,-160+math.sin(t*14)*25),(230,-160-math.sin(t*14)*25),talk=p.boca("K"))
@es_("largo")
def _(c,p,t):
    bg(c,SKY,t);coin(c,"D",540,1500,2.0,t,(p.v("mx",0),0),"smug",talk=p.boca("D"))
@es_("carrera")
def _(c,p,t):
    bg(c,MINT,t);a=cl((p.t-.4)/3.3)*AN;x0,x1=130,960
    for j,(k,fin,s,col) in enumerate((("D",AD,.62,SKY),("N",AN,.5,CORAL))):
        y=940+j*420;f=min(1,a/fin);c.rectangle(0,y,W,40);path_fs(c,hx("454C70"),10)
        for i in range(9): c.rectangle(i*130+20,y+16,70,8);c.set_source_rgb(*WHITE);c.fill()
        c.rectangle(x1,y-290,10,290);path_fs(c,INK,0);[ (c.rectangle(x1+10+(i%3)*28,y-290+(i//3)*28,28,28),c.set_source_rgb(*(INK if i%2 else WHITE)),c.fill()) for i in range(9)]
        coin(c,k,x0+(x1-x0-60)*f,y-abs(math.sin(t*14))*22*(f<1),s,t,(.8,0),("smug" if f>=1 else "flat") if k=="D" else "panic" if a>AD else "flat",(-170,50) if f<1 else (-170,-150),(170,20) if f<1 else (170,-150))
        txt(c,f"{min(a,fin):.1f} years",70,y-285,74,INK if f<1 else WHITE,0 if f<1 else 20,INK,al=0)
@es_("extra")
def _(c,p,t):
    bg(c,hx("FF9EBB"),t);u=ez((p.t-.3)/.9)
    for x,l,v,col in((330,"NICKEL",IN,CORAL),(740,"DIME",ID,SKY)):
        h=v/IN*560*u;c.rectangle(x-110,1270-h,220,h+1);path_fs(c,col,13);txt(c,f"${v*u:,.0f}",x,1270-h-28,76,WHITE,20,INK);txt(c,l,x,1330,52)
    txt(c,"interest paid",540,1395,54);coin(c,"N",130,1560,.45,t,(.5,-.8),"panic",talk=p.boca("K"));coin(c,"D",950,1560,.6,t,(-.5,-.8),"smug",talk=p.boca("D"))
@es_("aviso")
def _(c,p,t):
    bg(c,AGUA,t);c.save();c.translate(705,960);c.rotate(.03);rr(c,-320,-350,640,700,28);path_fs(c,WHITE,14);txt(c,"STATEMENT",0,-255,66)
    for i in range(5): rr(c,-260,-200+i*48,520-(i*67)%170,20,10);path_fs(c,hx("DDE3F5"),0)
    k=1+.04*math.sin(t*8);c.scale(k,k);rr(c,-280,70,560,220,22);path_fs(c,hx("FFF1C2"),14,RED);txt(c,"MINIMUM PAYMENT",0,150,50,RED);txt(c,"WARNING",0,235,84,RED);c.restore()
    coin(c,"N",205,1500,.98,t,(.8,-.6),"flat",(-190,60),(170,110),talk=p.boca("K"))
@es_("mini")
def _(c,p,t):
    mitades(c,0);bola(c,270,1010,150,"12 yrs");bola(c,810,1010,150,"5 yrs");coin(c,"N",270,1680,1.05,1.3,(.3,-.9),"panic",(-200,-180),(200,-180));coin(c,"D",810,1680,1.4,1.3,(-.3,-.8),"smug")
