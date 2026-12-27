"""Dibujo de Nickel vs Dime: monedas con cara, colores planos y contorno azul noche. Todo por código.
Cada vídeo trae sus escenarios en historias/<id>/escenas.py: funciones f(c,p,t) apuntadas en ES.
p.v("x",0) admite un número o [[segundo,valor],...] medido desde que empieza el plano (p.t).
p.boca("K") = cuánto abre la boca el personaje con esa letra de voz (sigue el audio)."""
import cairocffi as C, math, numpy as np
W,H,F=1080,1920,30
INK=(.10,.11,.22)
def hx(s): return tuple(int(s[i:i+2],16)/255 for i in (0,2,4))
CORAL,MINT,SKY,BUT=map(hx,("FF7A5C","8FE0BF","8CC8FF","FFD35C")); WHITE=(1,1,1); RED=hx("F0344B")
cl=lambda v,a=0,b=1:max(a,min(b,v))
def ez(t): t=cl(t); return 1-(1-t)**3
def pop(t):
    t=cl(t); return 1+2.7*(t-1)**3+1.7*(t-1)**2
def path_fs(c,fill,lw=12,st=INK):
    if fill: c.set_source_rgb(*fill); c.fill_preserve()
    if lw: c.set_source_rgb(*st); c.set_line_width(lw); c.stroke()
    else: c.new_path()
def rr(c,x,y,w,h,r):
    c.new_sub_path()
    for cx,cy,a in((x+w-r,y+r,-90),(x+w-r,y+h-r,0),(x+r,y+h-r,90),(x+r,y+r,180)): c.arc(cx,cy,r,math.radians(a),math.radians(a+90))
    c.close_path()
def txt(c,s,x,y,sz,col=INK,out=0,oc=WHITE,face="Poppins",al=.5):
    c.select_font_face(face,C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD); c.set_font_size(sz)
    e=c.text_extents(s); c.move_to(x-e[4]*al,y); c.text_path(s)
    if out: c.set_line_join(C.LINE_JOIN_ROUND); c.set_source_rgb(*oc); c.set_line_width(out); c.stroke_preserve()
    c.set_source_rgb(*col); c.fill(); return e[4]
def limb(c,p,q,bend,lw):
    mx,my=(p[0]+q[0])/2,(p[1]+q[1])/2; dx,dy=q[0]-p[0],q[1]-p[1]; L=math.hypot(dx,dy) or 1
    m=(mx-dy/L*bend,my+dx/L*bend); c.set_line_cap(C.LINE_CAP_ROUND); c.set_source_rgb(*INK); c.set_line_width(lw)
    c.move_to(*p); c.curve_to(*m,*m,*q); c.stroke()
def hand(c,p,r,col): c.arc(*p,r,0,7); path_fs(c,col,9)
def coin(c,kind,x,y,s=1,t=0,look=(0,0),mood="flat",hl=None,hr=None,talk=0,sq=0,tilt=0):
    """y = suelo. hl/hr: manos relativas al centro."""
    N=kind=="N"; r=190 if N else 128
    base,rim,sh=((hx("D9CDB8"),hx("B9A98D"),hx("8C7C63")) if N else (hx("DCEBFA"),hx("A9C6E4"),hx("7195BD")))
    leg=120 if N else 92; br=math.sin(t*3.1+(0 if N else 1))*5
    c.save(); c.translate(x,y); c.scale(s,s)
    c.save(); c.scale(1,.16); c.arc(0,0,r*1.05,0,7); c.restore(); c.set_source_rgba(*INK,.18); c.fill()
    cy=-(leg+r)+br+sq*40
    for sx in(-1,1):
        limb(c,(sx*r*.36,cy+r*.8),(sx*r*.42,-14),sx*-6,20)
        c.save(); c.translate(sx*r*.42+sx*18,-12); c.scale(1,.55); c.arc(0,0,40 if N else 32,0,7); c.restore(); path_fs(c,INK,0)
    hl=hl or(-r*1.28,70); hr=hr or(r*1.28,70)
    limb(c,(-r*.9,cy+20),(hl[0],cy+hl[1]),18,20); limb(c,(r*.9,cy+20),(hr[0],cy+hr[1]),-18,20)
    c.save(); c.translate(0,cy); c.rotate(tilt); c.scale(1+sq*.12,1-sq*.12)
    c.arc(16,8,r,0,7); path_fs(c,sh,12)
    c.arc(0,0,r,0,7); path_fs(c,rim,12)
    c.arc(0,0,r*.84,0,7); path_fs(c,base,6,sh)
    c.save(); c.arc(0,0,r*.81,0,7); c.clip(); c.set_source_rgba(1,1,1,.45); c.rotate(.5); c.rectangle(-r*.75,-r,r*.2,2*r); c.rectangle(-r*.45,-r,r*.08,2*r); c.fill(); c.restore()
    ex,ey,er=r*.31,-r*.2,r*(.2 if N else .24)
    wide={"panic":1.25,"smug":.9,"happy":1.05}.get(mood,1); blink=(t*.37+(0 if N else .4))%1>.965
    for sx in(-1,1):
        c.arc(sx*ex,ey,er*wide,0,7); path_fs(c,WHITE,9)
        if blink: c.arc(sx*ex,ey,er*wide,0,7); path_fs(c,base,9)
        else:
            c.arc(sx*ex+look[0]*er*.45,ey+look[1]*er*.45,er*(.34 if mood=="panic" else .5),0,7); path_fs(c,INK,0)
            if mood in("smug","flat"):
                c.save(); c.arc(sx*ex,ey,er*wide,0,7); c.clip(); c.rectangle(sx*ex-er*1.3,ey-er*1.4,er*2.6,er*(.95 if mood=="smug" else .75)); c.set_source_rgb(*rim); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke(); c.restore()
        b={"panic":(-.34,.0),"smug":(.0,-.16),"flat":(.02,.02),"mad":(.2,-.1),"happy":(-.12,-.12)}[mood]
        c.set_line_width(20 if N else 12); c.set_line_cap(1); c.set_source_rgb(*INK)
        yb=ey-er*(1.55 if mood=="panic" else 1.3)
        c.move_to(sx*(ex-er*.8),yb+b[0]*r*.5+(sx*0)); c.line_to(sx*(ex+er*.85),yb+b[1]*r*.5-(r*.0)); c.stroke()
    if not N:
        for sx in(-1,1): c.arc(sx*ex,ey,er*1.38,0,7); path_fs(c,None,11,hx("E0452F"))
        c.move_to(-ex+er*1.38,ey); c.line_to(ex-er*1.38,ey); c.set_source_rgb(*hx("E0452F")); c.set_line_width(11); c.stroke()
    my=r*.36; o=cl(talk*1.25)
    if mood=="panic": h_=r*(.2+.2*o); rr(c,-r*.32,my-r*.12,r*.64,h_,r*.1); path_fs(c,hx("7A1830"),9); rr(c,-r*.26,my-r*.10,r*.52,r*.08,r*.03); path_fs(c,WHITE,0)
    elif o>.12: c.save(); c.translate(0,my); c.scale(1,.35+o*.6); c.arc(0,0,r*.2,0,7); c.restore(); path_fs(c,hx("7A1830"),9)
    elif mood=="happy": c.move_to(-r*.34,my-r*.08); c.curve_to(-r*.3,my+r*.34,r*.3,my+r*.34,r*.34,my-r*.08); c.close_path(); path_fs(c,hx("7A1830"),9)
    else:
        c.set_line_width(12); c.set_source_rgb(*INK); c.move_to(-r*.22,my+(0 if mood!="smug" else 4)); c.curve_to(-r*.05,my+r*(.02 if mood!="smug" else .1),r*.1,my+r*.05,r*.26,my-r*(.0 if mood!="smug" else .1)); c.stroke()
    if N:
        c.move_to(-24,r*.66); c.line_to(24,r*.66); c.line_to(14,r*.8); c.line_to(34,r*1.18); c.line_to(0,r*1.34); c.line_to(-34,r*1.18); c.line_to(-14,r*.8); c.close_path(); path_fs(c,RED,9)
    if mood=="panic":
        for i in range(3):
            a=-2.5+i*.85; d=r*(1.12+.12*((t*2+i*.3)%1)); c.arc(math.cos(a)*d,math.sin(a)*d,13,0,7); path_fs(c,SKY,6)
    c.restore()
    hc=base; hand(c,(hl[0],cy+hl[1]),30 if N else 23,hc); hand(c,(hr[0],cy+hr[1]),30 if N else 23,hc)
    c.restore()
def bg(c,col,t,floor=1500):
    c.set_source_rgb(*col); c.paint(); c.set_source_rgba(1,1,1,.13)
    for i in range(12):
        a=i*math.pi/6+t*.08; c.move_to(W/2,900); c.arc(W/2,900,1500,a,a+math.pi/12); c.close_path()
    c.fill(); c.rectangle(0,floor,W,H); c.set_source_rgba(*INK,.13); c.fill()
def paper(c,x,y,a,s=1):
    c.save(); c.translate(x,y); c.rotate(a); c.scale(s,s); rr(c,-62,-44,124,88,8); path_fs(c,WHITE,8)
    c.set_source_rgb(*hx("35B27F")); c.set_line_width(8); c.move_to(-36,-14); c.line_to(36,-14); c.move_to(-36,12); c.line_to(10,12); c.stroke(); c.restore()

def ease(u): u=cl(u); return u*u*(3-2*u)
class P(dict):
    t=property(lambda s:s["_t"])
    def boca(s,k): return s.get("_boca",0) if s.get("_quien")==k else 0
    def v(s,k,d=0):
        q=s.get(k,d)
        if not isinstance(q,list): return q
        t=s["_t"]
        if t<=q[0][0]: return q[0][1]
        for (a,x),(b,y) in zip(q,q[1:]):
            if t<b: return x+(y-x)*ease((t-a)/max(1e-6,b-a))
        return q[-1][1]
ES={}
def monitor(c,x,y,w,h,rows,col,sz=74,lab=40,paso=130,pie=230):
    if pie: c.rectangle(x+w/2-45,y+h-10,90,pie+10); path_fs(c,hx("5B6285"),12)
    rr(c,x,y,w,h,40); path_fs(c,hx("454C70"),14); rr(c,x+32,y+32,w-64,h-64,20); path_fs(c,hx("12182F"),8)
    for i,(a,b) in enumerate(rows):
        yy=y+145+i*paso; txt(c,a,x+60,yy,lab,hx("8C97C9"),al=0); txt(c,b,x+w-55,yy,sz,col,al=1)
def desk(c,x=40,w=1000,y=1330):
    rr(c,x,y,w,46,14); path_fs(c,hx("8A5A3C"),12); c.rectangle(x+45,y+46,w-90,1500-y-46); path_fs(c,hx("70452D"),12)
def keyb(c,x=90,y=1296): rr(c,x,y,270,34,10); path_fs(c,hx("454C70"),10)
def ventana(c,x,y,w,h):
    c.save(); rr(c,x,y,w,h,18); path_fs(c,hx("FFE9B0"),12); rr(c,x,y,w,h,18); c.clip()
    c.arc(x+w*.72,y+h*.34,w*.13,0,7); c.set_source_rgb(*hx("FF7A5C")); c.fill()
    for i,(a,b) in enumerate(((.02,.45),(.2,.7),(.36,.5),(.52,.85),(.68,.42),(.82,.6))):
        c.rectangle(x+w*a,y+h*(1-b*.75),w*.16,h); c.set_source_rgb(*hx("5B6285" if i%2 else "454C70")); c.fill()
        c.set_source_rgb(*BUT)
        for k in range(6):
            if (i*5+k*3)%4: c.rectangle(x+w*(a+.03+.06*(k%2)),y+h*(1-b*.75+.08+.12*(k//2)),w*.03,h*.05); c.fill()
    c.restore(); rr(c,x,y,w,h,18); path_fs(c,None,12)
def billete(c,x,y,s,a=0,vivo=1,tx="$"):
    c.save();c.translate(x,y);c.rotate(a);c.scale(s,s);rr(c,-150,-78,300,156,16)
    if vivo:
        path_fs(c,hx("8FE0BF"),14)
        if tx=="$": c.arc(0,0,48,0,7);path_fs(c,WHITE,9)
        txt(c,tx,0,24,66,hx("35B27F") if tx=="$" else INK)
    else: c.set_source_rgba(*INK,.16);c.fill_preserve();c.set_source_rgba(*INK,.4);c.set_line_width(9);c.set_dash([24,20]);c.stroke();c.set_dash([])
    c.restore()
def banco(c,x,y,s,cartel=None,k=1,nombre="BANK",col=None):
    c.save();c.translate(x,y);c.scale(s,s);p=col or hx("DDE3F5");c.rectangle(-300,-60,600,60);path_fs(c,p,13);c.rectangle(-260,-400,520,340);path_fs(c,WHITE,13)
    for i in(-205,-95,95,205): c.rectangle(i-26,-392,52,332);path_fs(c,p,10)
    c.rectangle(-62,-290,124,230);path_fs(c,hx("8A5A3C"),11);c.move_to(-330,-400);c.line_to(0,-590);c.line_to(330,-400);c.close_path();path_fs(c,p,14);txt(c,nombre,0,-428,82 if len(nombre)<5 else 62)
    if cartel and k>0: c.translate(0,-215);c.rotate(-.1);c.scale(k,k);rr(c,-270,-80,540,160,24);path_fs(c,RED,16);txt(c,cartel,0,42,min(118,900/len(cartel)),WHITE)
    c.restore()
def tarjeta(c,x,y,s,a=0,col=None,l="CREDIT",num="5 10 25"):
    c.save();c.translate(x,y);c.rotate(a);c.scale(s,s);rr(c,-250,-158,500,316,34);path_fs(c,col or hx("6A5AE0"),14);txt(c,l,-215,-90,56,WHITE,al=0);rr(c,-215,-45,92,70,12);path_fs(c,BUT,9);txt(c,num,-215,110,62,WHITE,al=0);c.restore()
def globo(c,x,y,w,h,s,sz=60,col=WHITE,tc=INK,pico=1):
    c.move_to(x+pico*20,y+h/2-6);c.line_to(x+pico*70,y+h/2+56);c.line_to(x+pico*90,y+h/2-6);c.close_path();path_fs(c,col,12);rr(c,x-w/2,y-h/2,w,h,38);path_fs(c,col,12)
    L=s.split("|");[txt(c,q,x,y+sz*.36+(i-(len(L)-1)/2)*sz*1.12,sz,tc) for i,q in enumerate(L)]
def chispas(c,x,y,q,sem=0,n=14,modo="estrella",r=520):
    """explosión corta de monedas, estrellas o confeti; q = segundos desde el golpe"""
    if not 0<=q<.75:return
    k=ez(q/.6);a=cl((.75-q)/.25)
    for i in range(n):
        g=i*2.399+sem;d=r*(.45+.55*((i*7+sem*3)%10)/10)*k;px=x+math.cos(g)*d;py=y+math.sin(g)*d*.8+520*q*q;z=(16+(i*5)%16)*(.4+.6*a)
        c.save();c.translate(px,py);c.rotate(g+q*7)
        if modo=="moneda":c.scale(max(.2,abs(math.cos(q*9+i))),1);c.arc(0,0,z*1.35,0,7);path_fs(c,BUT,7);
        elif modo=="confeti":c.rectangle(-z,-z*.5,z*2,z);path_fs(c,(RED,SKY,BUT,MINT,CORAL)[i%5],5)
        else:
            for j in range(10):R=z*1.5 if j%2==0 else z*.65;c.line_to(R*math.cos(j*math.pi/5),R*math.sin(j*math.pi/5))
            c.close_path();path_fs(c,(WHITE,BUT)[i%2],6)
        c.restore()
def rayas(c,x,y,q,w,h):
    """líneas de velocidad desde los bordes hacia (x,y)"""
    if not 0<=q<.28:return
    k=1-q/.28;c.set_source_rgba(1,1,1,.75*k)
    for i in range(30):
        g=i*2*math.pi/30+.13*(i%3);R=math.hypot(w,h);r0=(.36+.09*(i%4)+.2*(1-k))*R;b=.012+.010*(i%3)
        c.move_to(x+math.cos(g)*r0,y+math.sin(g)*r0);c.line_to(x+math.cos(g-b)*R,y+math.sin(g-b)*R);c.line_to(x+math.cos(g+b)*R,y+math.sin(g+b)*R);c.close_path()
    c.fill()
def escena(n,p,t,cam=(540,960,1),tl=0,quien=None,boca=0,capa=None):
    s=C.ImageSurface(C.FORMAT_RGB24,W,H); c=C.Context(s); x,y,z=cam
    c.translate(W/2,H/2); c.scale(z,z); c.translate(-min(max(x,W/2/z),W-W/2/z),-min(max(y,H/2/z),H-H/2/z))
    ES[n](c,P(p,_t=tl,_quien=quien,_boca=boca),t)
    if capa: c.identity_matrix();capa(c)
    return np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[...,:3].copy()
def parte(c,s,sz,an):
    c.select_font_face("Poppins",0,1); c.set_font_size(sz); o=[]; q=""
    for w in s.split():
        if q and c.text_extents(q+" "+w)[4]>an: o.append(q); q=w
        else: q=(q+" "+w).strip()
    return o+[q]
def final(t,preg,A,B,cta="Comment A or B"):
    """A arriba con Nickel, B abajo con Dime."""
    s=C.ImageSurface(C.FORMAT_RGB24,W,H); c=C.Context(s); c.set_source_rgb(*INK); c.paint()
    zq=84;L_=[x for q in preg.split("|") for x in parte(c,q,zq,930)]
    while len(L_)>2 and zq>58: zq-=3;L_=[x for q in preg.split("|") for x in parte(c,q,zq,930)]
    for i,q in enumerate(L_): txt(c,q,540,330-(len(L_)-1)*48+i*98,zq,WHITE)
    for i,(k,tx,col,who) in enumerate((("A",A,CORAL,"N"),("B",B,SKY,"D"))):
        u=pop((t-.15-.35*i)/.3)
        if t<.15+.35*i: continue
        y=430+i*475; c.save(); c.translate((1-u)*(-1 if i==0 else 1)*900,0)
        rr(c,50,y,980,440,46); path_fs(c,col,14)
        c.save(); rr(c,57,y+7,966,426,40); c.clip()
        cx=250 if i==0 else 830; hop=abs(math.sin(t*5+i*1.5))*16
        coin(c,who,cx,y+432-hop,.86 if who=="N" else 1.12,t,(.6 if i==0 else -.6,-.2),"happy" if who=="N" else "smug",(-200,-60) if who=="N" else (-150,10),(200,-60) if who=="N" else (150,10))
        c.restore(); tcx=690 if i==0 else 390
        c.arc(tcx,y+120,76,0,7); path_fs(c,WHITE,12); txt(c,k,tcx,y+155,100)
        M=parte(c,tx,76,540)
        for j,q in enumerate(M): txt(c,q,tcx,y+290+j*84-(len(M)-1)*20,76,INK)
        c.restore()
    if t>1: k=pop((t-1)/.25); c.save(); c.translate(540,1462); c.scale(k,k); txt(c,cta,0,20,80,BUT); c.restore()
    return np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[...,:3].copy()
