"""Piezas para vídeos largos (1920x1080, suelo en y=880). Origen de cada pieza: centro de su base."""
from dibujo import *
import dibujo as dib
UVA,LILA,VER,ROSA,NOCHE,CREMA,AGUA,NAR,GRIS,AZUL,MAD,MAD2=map(hx,("6A5AE0","B79CFF","35B27F","FF9EBB","2B2F5C","FFE9B0","6FD6D0","FFB35C","DDE3F5","5B6285","8A5A3C","70452D"))
SKY2=hx("7FA8FF");COL=dict(CORAL=CORAL,MINT=MINT,SKY=SKY,BUT=BUT,LILA=LILA,ROSA=ROSA,SKY2=SKY2,NAR=NAR,UVA=UVA)
S0=880
def es_(n): return lambda f:ES.setdefault(n,f)
def fondo(c,col,t,suelo=S0,rayos=1):
    c.set_source_rgb(*col);c.paint();c.set_source_rgba(1,1,1,.13)
    if rayos:
        for i in range(14):
            a=i*math.pi/7+t*.06;c.move_to(960,520);c.arc(960,520,1500,a,a+math.pi/14);c.close_path()
        c.fill()
    c.rectangle(0,suelo,1920,1080);c.set_source_rgba(*INK,.14);c.fill()
def en(c,x,y,s=1,a=0,sx=1): c.save();c.translate(x,y);c.rotate(a);c.scale(s*sx,s)
def letrero(c,s,x,y,sz,col=RED,tc=WHITE,a=0,k=1,alto=1.5):
    if k<=0:return
    en(c,x,y,k,a);c.select_font_face("Poppins",0,1);c.set_font_size(sz);w=c.text_extents(s)[4]+sz*.9;h=sz*alto;rr(c,-w/2,-h/2,w,h,sz*.28);path_fs(c,col,max(8,sz*.13));txt(c,s,0,sz*.36,sz,tc);c.restore()
def aspira(c,x,y,s=1,col=CORAL,a=0,ojo=0):
    en(c,x,y,s,a);c.set_line_cap(1);c.set_source_rgb(*INK);c.set_line_width(64);c.move_to(-20,-110);c.line_to(12,-220);c.stroke();c.set_source_rgb(*AZUL);c.set_line_width(38);c.move_to(-20,-110);c.line_to(12,-220);c.stroke();c.set_source_rgb(*INK);c.set_line_width(44);c.move_to(20,-250);c.line_to(95,-560);c.stroke();c.set_source_rgb(*GRIS);c.set_line_width(20);c.move_to(20,-250);c.line_to(95,-560);c.stroke()
    c.arc(105,-590,38,0,7);path_fs(c,None,18)
    en(c,38,-300,1,.24);rr(c,-75,-170,150,300,60);path_fs(c,col,13);rr(c,-45,-130,90,120,26);path_fs(c,tuple(min(1,q+.18) for q in col),0);rr(c,-52,40,104,46,14);path_fs(c,WHITE,8);c.restore()
    c.move_to(-190,-20);c.line_to(-160,-95);c.curve_to(-100,-150,60,-150,110,-95);c.line_to(130,-20);c.close_path();path_fs(c,col,13);rr(c,-150,-78,120,30,12);path_fs(c,BUT,8)
    for q in(-130,80): c.arc(q,-14,26,0,7);path_fs(c,NOCHE,9)
    c.restore()
def lavadora(c,x,y,s=1,t=0,rota=0,col=WHITE):
    q=math.sin(t*45)*9*rota;en(c,x+q,y,s,q*.006);rr(c,-160,-400,320,390,26);path_fs(c,col,14);c.move_to(-160,-318);c.line_to(160,-318);c.set_source_rgb(*INK);c.set_line_width(9);c.stroke();c.arc(100,-358,20,0,7);path_fs(c,RED if rota else VER,8);rr(c,-130,-378,110,38,10);path_fs(c,NOCHE,7)
    c.arc(0,-165,112,0,7);path_fs(c,GRIS,13);c.arc(0,-165,78,0,7);path_fs(c,SKY,10);c.save();c.arc(0,-165,73,0,7);c.clip();c.rectangle(-90,-165+math.sin(t*3)*8,180,120);c.set_source_rgb(*SKY2);c.fill();c.restore();c.restore()
def nubes(c,t,n=6,v=26,y0=150,al=.85):
    for i in range(n):
        x=(i*377-t*v*(1+i%3*.4))%2300-190;y=y0+(i*173)%420;s=.7+(i%3)*.28;en(c,x,y,s);c.set_source_rgba(1,1,1,al)
        for a,b,r in((0,0,58),(62,12,44),(-62,14,42),(18,-32,46)): c.arc(a,b,r,0,7);c.fill()
        c.restore()
def avion(c,x,y,s=1,a=0,col=WHITE,tx="",dirn=1,cola=CORAL,cara=0,t=0):
    en(c,x,y,s,a,dirn);c.move_to(-300,-20);c.line_to(-385,-170);c.line_to(-300,-170);c.line_to(-190,-40);c.close_path();path_fs(c,cola,13)
    c.move_to(-330,-20);c.curve_to(-300,-85,-200,-92,0,-92);c.curve_to(230,-92,330,-50,350,5);c.curve_to(330,62,200,78,0,78);c.curve_to(-160,78,-290,50,-330,-20);c.close_path();path_fs(c,col,14)
    for i in range(6): rr(c,-190+i*66,-52,38,46,16);path_fs(c,SKY,8)
    c.move_to(230,-60);c.line_to(302,-34);c.line_to(318,-12);c.line_to(230,-12);c.close_path();path_fs(c,SKY,8)
    c.move_to(40,30);c.line_to(-130,190);c.line_to(-40,190);c.line_to(150,30);c.close_path();path_fs(c,cola,13);c.restore()
    if tx: en(c,x,y,s,a);txt(c,tx,-20*dirn,54,44);c.restore()
def ticket(c,x,y,s=1,a=0,tx="FREE FLIGHT",col=BUT,k=1):
    if k<=0:return
    en(c,x,y,s*k,a);rr(c,-220,-95,440,190,26);path_fs(c,col,13)
    for q in(-95,95): c.arc(105,q,24,0,7);path_fs(c,INK,0)
    c.set_source_rgb(*INK);c.set_line_width(7);c.set_dash([14,14]);c.move_to(105,-68);c.line_to(105,68);c.stroke();c.set_dash([])
    txt(c,tx,-55,18,46 if len(tx)<12 else 38);en(c,162,4,.13,-.35);avion(c,0,0,1.0,0,WHITE);c.restore();c.restore()
def hoja_(c,x,y,s=1,a=0,tit="FORM",n=5,sello=None,k=1,ks=1,col=WHITE):
    if k<=0:return
    en(c,x,y,s*k,a);rr(c,-130,-175,260,350,16);path_fs(c,col,12);txt(c,tit,0,-108,46 if len(tit)<8 else 36);c.set_source_rgb(*hx("9AA3CC"));c.set_line_width(10);c.set_line_cap(1)
    for i in range(n): c.move_to(-92,-62+i*44);c.line_to(92-(i*37)%70,-62+i*44)
    c.stroke()
    if sello and ks>0: en(c,10,62,ks,-.25);rr(c,-118,-48,236,96,16);c.set_source_rgba(*RED,1);c.set_line_width(13);c.stroke();txt(c,sello,0,25,62 if len(sello)<5 else 40,RED);c.restore()
    c.restore()
def gente(c,x,y,s,t,i=0,m="happy",look=(0,0),talk=0,brazos=0,gorro=None,col=None):
    P_=[("E9A074","C7733F"),("F5D77F","D3A63A"),("CFE3C4","93B77F"),("E8C4DE","BD86AE"),("D5CDEB","9D8CCB"),("F3E3C8","C9A877")];a,b=map(hx,P_[i%6]) if not col else col;j=math.sin(t*(5+i%3)+i*1.7)*(6 if m!="flat" else 2)
    en(c,x,y+min(0,j)*1.2,s)
    for sx in(-1,1): limb(c,(sx*28,-70),(sx*32,-6),sx*4,15)
    for sx in(-1,1): limb(c,(sx*76,-120),(sx*(118),-190-j*3) if brazos else (sx*112,-90),sx*10,14)
    c.arc(8,-126,92,0,7);path_fs(c,b,9);c.arc(0,-130,92,0,7);path_fs(c,a,10)
    for sx in(-1,1):
        c.arc(sx*30,-150,21,0,7);path_fs(c,WHITE,7);c.arc(sx*30+look[0]*8,-150+look[1]*8,10,0,7);path_fs(c,INK,0)
        if m=="mad": c.set_source_rgb(*INK);c.set_line_width(10);c.move_to(sx*10,-170);c.line_to(sx*52,-188);c.stroke()
    if talk>.1: c.save();c.translate(0,-98);c.scale(1,.4+talk*.6);c.arc(0,0,22,0,7);c.restore();path_fs(c,hx("7A1830"),7)
    elif m=="happy": c.arc(0,-112,30,.15,math.pi-.15);c.close_path();path_fs(c,hx("7A1830"),7)
    else: c.set_source_rgb(*INK);c.set_line_width(9);c.move_to(-22,-96+(5 if m=="mad" else 0));c.curve_to(-8,-104 if m=="mad" else -96,8,-104 if m=="mad" else -96,22,-96+(5 if m=="mad" else 0));c.stroke()
    if gorro=="boina": c.save();c.translate(0,-212);c.scale(1,.42);c.arc(0,0,92,0,7);c.restore();path_fs(c,hx("7A8A5A"),9);rr(c,20,-214,92,20,10);path_fs(c,hx("5C6B40"),8)
    if gorro=="gorra": c.arc(0,-196,70,math.pi,0);c.close_path();path_fs(c,RED,9);rr(c,30,-206,92,20,10);path_fs(c,RED,8)
    if gorro=="corbata": c.move_to(-12,-52);c.line_to(12,-52);c.line_to(20,-8);c.line_to(0,8);c.line_to(-20,-8);c.close_path();path_fs(c,UVA,7)
    c.restore()
def furgo(c,x,y,s=1,tx="HOOVER",col=RED,d=1,cuerda=0):
    en(c,x,y,s,0,d);rr(c,-330,-330,430,270,28);path_fs(c,col,14);c.move_to(90,-270);c.line_to(200,-270);c.line_to(285,-160);c.line_to(310,-60);c.line_to(90,-60);c.close_path();path_fs(c,col,14);c.move_to(125,-240);c.line_to(190,-240);c.line_to(250,-160);c.line_to(125,-160);c.close_path();path_fs(c,SKY,10)
    for q in(-215,185): c.arc(q,-52,58,0,7);path_fs(c,NOCHE,13);c.arc(q,-52,24,0,7);path_fs(c,GRIS,8)
    c.arc(296,-100,16,0,7);path_fs(c,BUT,7);c.restore();en(c,x,y,s);txt(c,tx,-115*d,-175,76 if len(tx)<8 else 56,WHITE);c.restore()
def camion(c,x,y,s=1,d=1,t=0):
    en(c,x,y,s,0,d);rr(c,-420,-400,560,330,26);path_fs(c,hx("7FB069"),14);c.rectangle(-350,-345,220,130);path_fs(c,NOCHE,11)
    en(c,-240,-225,1,math.sin(t*2)*.05);c.move_to(-46,30);c.curve_to(-60,-70,-30,-110,10,-112);c.line_to(26,-140);c.line_to(42,-104);c.curve_to(80,-80,120,-30,118,-4);c.curve_to(100,20,70,10,44,-14);c.line_to(50,30);c.close_path();path_fs(c,hx("A0673F"),10);c.arc(42,-70,8,0,7);path_fs(c,INK,0);c.restore()
    c.rectangle(-356,-215,232,24);path_fs(c,hx("5F8A4C"),9);c.move_to(130,-300);c.line_to(270,-300);c.line_to(350,-170);c.line_to(380,-70);c.line_to(130,-70);c.close_path();path_fs(c,hx("7FB069"),14);c.move_to(170,-265);c.line_to(255,-265);c.line_to(310,-170);c.line_to(170,-170);c.close_path();path_fs(c,SKY,10)
    for q in(-290,-160,250): c.arc(q,-60,64,0,7);path_fs(c,NOCHE,13);c.arc(q,-60,26,0,7);path_fs(c,GRIS,8)
    c.restore()
def casa(c,x,y,s=1,col=CREMA,tej=CORAL):
    en(c,x,y,s);c.rectangle(-300,-360,600,360);path_fs(c,col,15);c.move_to(-360,-350);c.line_to(0,-600);c.line_to(360,-350);c.close_path();path_fs(c,tej,15);rr(c,-60,-210,130,210,10);path_fs(c,MAD,12);c.arc(44,-105,10,0,7);path_fs(c,BUT,6)
    for q in(-190,190): rr(c,q-62,-260,124,110,10);path_fs(c,SKY,11);c.set_source_rgb(*INK);c.set_line_width(8);c.move_to(q,-260);c.line_to(q,-150);c.stroke()
    c.restore()
def nave(c,x,y,s=1,tx="FACTORY",col=GRIS):
    en(c,x,y,s);c.rectangle(-420,-300,840,300);path_fs(c,col,15)
    for i in range(4): c.move_to(-420+i*210,-300);c.line_to(-420+i*210,-420);c.line_to(-210+i*210,-300);c.close_path();path_fs(c,col,13)
    for i in range(5): rr(c,-370+i*155,-130,110,80,8);path_fs(c,BUT,10)
    txt(c,tx,0,-190,84,INK);c.restore()
def mesa(c,x,y,w,h=210): rr(c,x-w/2,y-h,w,44,14);path_fs(c,MAD,12);c.rectangle(x-w/2+36,y-h+44,w-72,h-44);path_fs(c,MAD2,12)
def puesto(c,x,y,s,cartel=None,k=1,cara="happy",t=0,talk=0):
    en(c,x,y,s);rr(c,-290,-560,34,560,8);path_fs(c,MAD,10);rr(c,256,-560,34,560,8);path_fs(c,MAD,10);coin(c,"N",0,30,.88,t,(.5,-.1),cara,(-250,-60),(250,-60+math.sin(t*9)*14),talk=talk)
    for i in range(6): c.rectangle(-330+i*110,-640,110,110);path_fs(c,BUT if i%2 else WHITE,10)
    rr(c,-320,-215,640,215,16);path_fs(c,BUT,14);txt(c,"LEMONADE  $1",0,-88,76)
    if cartel and k>0: letrero(c,cartel,0,-590,92,RED,WHITE,-.05,k)
    c.restore()
def corona(c,x,y,s=1,a=0):
    en(c,x,y,s,a);c.move_to(-110,0);c.line_to(-130,-120);c.line_to(-60,-60);c.line_to(0,-150);c.line_to(60,-60);c.line_to(130,-120);c.line_to(110,0);c.close_path();path_fs(c,BUT,13)
    for q,w in((-130,-125),(0,-158),(130,-125)): c.arc(q,w,17,0,7);path_fs(c,RED,8)
    c.restore()
def K(p,k,d=.25): t0=p.get(k,-9);return pop((p.t-t0)/d) if p.t>t0 else 0
