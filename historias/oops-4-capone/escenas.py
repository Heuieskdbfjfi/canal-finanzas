"""Expensive Oops #4: la condena por impuestos de Al Capone (Chicago, 1931). Sin caricatura: Nickel hace de «gánster» genérico."""
from atrezo import *
ANOS=tuple(range(1924,1930));PENA,ATRASO=11,215000
assert len(ANOS)==6
def fedora(c,x,y,s=1,a=0):
    en(c,x,y,s,a);c.move_to(-115,0);c.curve_to(-130,-120,-80,-170,-20,-140);c.curve_to(0,-128,0,-128,20,-140);c.curve_to(80,-170,130,-120,115,0);c.close_path();path_fs(c,hx("454C70"),13);c.rectangle(-116,-44,232,40);path_fs(c,NOCHE,8);en(c,0,4,1);c.scale(1,.2);c.arc(0,0,190,0,7);c.restore();path_fs(c,hx("454C70"),13);c.restore()
def mafia(c,x,y,s,t,look=(0,0),m="flat",hl=None,hr=None,talk=0,h=1):
    coin(c,"N",x,y,s,t,look,m,hl,hr,talk=talk)
    if h: fedora(c,x,y-(120+190+148)*s+math.sin(t*3.1)*5*s,s,-.05)
def noche(c,t):
    c.set_source_rgb(*hx("33406E"));c.paint();c.arc(860,690,90,0,7);path_fs(c,hx("FFF1C2"),11)
    for i,(x,h) in enumerate(((0,760),(210,620),(420,820),(640,560),(850,700))):
        c.rectangle(x,1500-h,215,h);path_fs(c,hx("26305A"),12)
        for a in range(2):
            for b in range(int(h//150)): rr(c,x+34+a*88,1500-h+40+b*140,54,74,6);path_fs(c,BUT if (i*3+a+b*2)%4==0 else NOCHE,6)
    c.rectangle(0,1500,W,420);path_fs(c,hx("454C70"),12)
def carpeta(c,x,y,tx,s=1,a=0):
    en(c,x,y,s,a);c.move_to(-130,-90);c.line_to(-130,-120);c.line_to(-40,-120);c.line_to(-20,-90);c.close_path();path_fs(c,hx("E2A45A"),10);rr(c,-130,-95,260,190,14);path_fs(c,hx("F2C078"),12);txt(c,tx,0,2,72);txt(c,"EMPTY",0,66,48,RED);c.restore()
def rejas(c,b,x0=40,w=1000):
    for i in range(8): rr(c,x0+i*w/8+20,-1100*(1-b)+570,34,960,14);path_fs(c,hx("8C97B5"),11)
    c.rectangle(x0,-1100*(1-b)+570,w,42);path_fs(c,hx("8C97B5"),11)
@es_("callejon")
def _(c,p,t):
    noche(c,t);r=int(t*6)%2;c.set_source_rgba(*(RED if r else SKY2),.16);c.paint();mafia(c,360,1500,1.35,t,(.5,-.1),"smug",(-240,-40),(245,-130+math.sin(t*8)*14),p.boca("K"));coin(c,"D",860,1500,1.2,t,(-.7,-.3),"flat");rr(c,900,1330,150,110,14);path_fs(c,MAD,11);rr(c,945,1300,60,34,12);path_fs(c,None,11)
@es_("maletin")
def _(c,p,t):
    bg(c,AGUA,t);coin(c,"D",400,1500,1.85,t,(.2,-.2),"smug",None,(195,-60),talk=p.boca("D"));k=pop((p.t-1.35)/.25) if p.t>1.35 else 0
    if k: en(c,790,930,k,.06);rr(c,-190,-250,380,500,24);path_fs(c,WHITE,14);txt(c,"TAX",0,-60,170,RED);txt(c,"OFFICE",0,50,92);c.set_source_rgb(*GRIS);c.set_line_width(16);[(c.move_to(-130,110+i*50),c.line_to(130-i*50,110+i*50)) for i in range(2)];c.stroke();c.restore()
@es_("botin")
def _(c,p,t):
    bg(c,VER,t);[billete(c,120+(i*197)%880,1480-(i//5)*85-(i%3)*18,.62,(i*.7)%1-.5) for i in range(20)];mafia(c,540,1440,1.4,t,(0,-.3),"happy" if p.boca("K")<.05 else "flat",(-250,-150),(250,-150),p.boca("K"));letrero(c,"SECRET",850,700,72,RED,WHITE,.1)
@es_("ley")
def _(c,p,t):
    bg(c,BUT,t);en(c,720,900,1,.05);rr(c,-240,-280,480,560,20);path_fs(c,WHITE,15);txt(c,"TAX FORM",0,-190,74);[ (rr(c,-190,-130+i*100,56,56,10),path_fs(c,WHITE,9),txt(c,q,-115,-84+i*100,48,al=0)) for i,q in enumerate(("Salary","Business","Crimes"))]
    if p.t>.85: c.set_source_rgb(*RED);c.set_line_width(20);c.set_line_cap(1);c.move_to(-186,95);c.line_to(-160,122);c.line_to(-110,52);c.stroke()
    c.restore();coin(c,"D",250,1500,1.35,t,(.7,-.4),"smug",None,(165,-150),talk=p.boca("D"));mafia(c,850,1560,.6,t,(-.2,-.9),"panic")
@es_("archivo")
def _(c,p,t):
    bg(c,CORAL,t);letrero(c,"Chicago, 1931",540,610,60,WHITE,INK)
    for i,a in enumerate(ANOS):
        q=p.t-1.75-i*.22
        if q>0: carpeta(c,220+(i%3)*320,765+(i//3)*218-(1-ez(q/.15))*200,str(a),1.05,(-.04,.04)[i%2])
    mafia(c,280,1580,.8,t,(.3,-.9),"panic" if p.t>1.9 else "smug",(-200,-60),(200,-60));coin(c,"D",800,1580,1.05,t,(-.3,-.9),"smug",(-160,-110),None)
@es_("carta")
def _(c,p,t):
    bg(c,LILA,t);k=p.get("k",0);en(c,745,930,.95,.04);rr(c,-270,-300,540,600,16);path_fs(c,WHITE,15);txt(c,"Dear tax office,",-225,-215,54,al=0);c.set_source_rgb(*hx("9AA3CC"));c.set_line_width(12);c.set_line_cap(1);n=9 if k else int(cl((p.t-.3)/1.4)*4)
    for i in range(min(4,n)): c.move_to(-225,-150+i*55);c.line_to(215-(i*67)%150,-150+i*55)
    c.stroke()
    if k or p.t>1.9: rr(c,-235,60,470,100,16);path_fs(c,BUT,9);txt(c,"my client had income",0,126,44)
    txt(c,"Your lawyer",-225,250,48,UVA,al=0);c.restore()
    mafia(c,225,1540,.92,t,(.7,-.7),"panic" if k else "flat",(-220,-60) if not k else (-220,-190),(215,-40) if not k else (220,-190),p.boca("K"));coin(c,"D",870,1540,.95,t,(-.6,-.7),"smug")
@es_("juicio")
def _(c,p,t):
    if p.t<.75:
        bg(c,MAD,t);a=-.9+.9*ez(p.t/.1);en(c,560,1180,1.4,a);rr(c,-330,-22,330,44,16);path_fs(c,hx("D9A066"),12);rr(c,-60,-130,150,260,24);path_fs(c,MAD2,14);c.restore();rr(c,300,1330,520,70,20);path_fs(c,MAD2,14);letrero(c,"GUILTY",540,760,190,RED,WHITE,-.05,pop((p.t-.05)/.2));return
    bg(c,GRIS,t);mafia(c,470,1500,1.3,t,(0,-.3),"panic",(-150,-40),(150,-40),h=0);rejas(c,ez((p.t-1.35)/.16));letrero(c,f"{PENA} years",540,760,150,BUT,INK,-.04,pop((p.t-.8)/.25))
@es_("factura")
def _(c,p,t):
    bg(c,SKY,t);u=ez((p.t-.2)/1.4);h=250+460*u;rr(c,470,600,520,h,10);path_fs(c,WHITE,14);txt(c,"BACK TAXES",730,690,68);c.set_source_rgb(*hx("9AA3CC"));c.set_line_width(12)
    for i in range(int((h-330)/60)+1): c.move_to(520,760+i*60);c.line_to(900-(i*83)%200,760+i*60)
    c.stroke();letrero(c,f"${ATRASO*ez((p.t-.3)/1.3):,.0f}",725,600+h-70,104,RED,WHITE,-.02);coin(c,"D",250,1500,1.35,t,(.7,-.5),"smug",None,(205,-120),talk=p.boca("D"))
@es_("celda")
def _(c,p,t):
    bg(c,hx("9AA3C4"),t);rr(c,140,680,230,170,12);path_fs(c,NOCHE,13);c.arc(270,750,40,0,7);path_fs(c,hx("FFF1C2"),0);coin(c,"N",350,1500,1.25,t,(.6,-.1),"flat" if not p.get("d") else "panic",(-190,-20),(190,-20),talk=p.boca("K"));rejas(c,1,40,640);coin(c,"D",880,1500,1.3,t,(-.7,-.2),"flat",(-160,60),None,talk=p.boca("D"))
@es_("guia")
def _(c,p,t):
    bg(c,ROSA,t);en(c,540,900,1.05,-.03);rr(c,-290,-300,600,600,20);path_fs(c,MAD2,15);rr(c,-310,-310,600,600,20);path_fs(c,AZUL,15);txt(c,"US TAX GUIDE",-10,-205,72,WHITE);rr(c,-260,-150,500,310,16);path_fs(c,WHITE,11);[txt(c,q,-10,-85+i*62,46,RED if i==1 else INK) for i,q in enumerate(("Income from","illegal activities","must be included","in your income"))];txt(c,"IRS, Publication 17",-10,235,48,BUT);c.restore()
    coin(c,"N",240,1560,.78,t,(.5,-.9),"panic");coin(c,"D",830,1560,1.0,t,(-.5,-.9),"smug",(-160,-110),None)
@es_("fila")
def _(c,p,t):
    bg(c,MINT,t);rr(c,560,1080,440,50,14);path_fs(c,MAD,13);c.rectangle(590,1130,380,370);path_fs(c,MAD2,13);letrero(c,"CRIME INCOME",780,760,58,UVA,WHITE);coin(c,"D",780,1080+92*1.1,1.1,t,(-.7,-.1),"smug",(-160,-20),None,talk=p.boca("D"));rr(c,560,1080,440,50,14);path_fs(c,MAD,13);c.rectangle(590,1130,380,370);path_fs(c,MAD2,13);txt(c,"NEXT!",780,1340,96,BUT)
    coin(c,"N",290,1500,1.2,t,(.7,-.3) if not p.get("d") else (0,.6),"flat",(-215,70),(215,40),talk=p.boca("K"))
@es_("mini")
def _(c,p,t):
    noche(c,0);mafia(c,400,1780,1.4,1.3,(.5,-.4),"panic",(-230,-170),(230,-170));coin(c,"D",880,1780,1.3,1.3,(-.7,-.4),"smug");en(c,860,1130,1,.08);rr(c,-150,-140,300,250,20);path_fs(c,WHITE,14);txt(c,"TAX",0,30,130,RED);c.restore()
