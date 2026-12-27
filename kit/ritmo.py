"""Ritmo de imagen común a todos los vídeos: encuadres que cambian con la frase, golpes de cámara, chispas, barridos y subtítulos con la palabra que suena."""
import math,numpy as np,cv2
import dibujo as dib
import cairocffi as C
FUERTE={"pum":1.,"bum":1.,"mazo":.7,"sello":.8,"caja":.55,"golpe":.5,"orquesta":.9,"chan":.8,"metales":.6,"cristal":.8,"explota":1.,"portazo":.6,"boing":.35,"mal":.4,"error":.4}
CHIS={"caja":"moneda","monedas":"moneda","pum":"estrella","sello":"estrella","orquesta":"estrella","confeti":"confeti","metales":"confeti","explota":"estrella"}
class Ritmo:
    def __init__(s,LN,T,CH,PL,FIN,W,H,fps=30,foco=None):
        s.W,s.H,s.PL,s.FIN=W,H,PL,FIN;s.g=[];s.foco=foco or (W/2,H*.52);u=-9
        for l in LN:
            for q in l.get("efectos",[]):
                n=q[0];t=T[l["id"]][0]+q[1]
                if n=="pum" and len(q)>2 and q[2]<.55:f=.5
                else:f=FUERTE.get(n,0)
                if f or n in CHIS:s.g.append((t,f,CHIS.get(n) if not(n=="pum" and f<1) else None))
        s.g.sort(key=lambda z:z[0])
        # encuadres: dentro de cada plano, un salto suave de zoom al empezar un trozo nuevo de frase (cada 1,1 s o más)
        s.sal=[]
        for a,p,b in PL:
            k=0;u=a
            for c in CH:
                if a+.9<c[0]<b-.55 and c[0]-u>1.1:k+=1;s.sal.append((c[0]-.03,k));u=c[0]
        s.cor=[a for a,_,_ in PL][1:]
    def camara(s,t,cam):
        """devuelve la cámara con saltos, golpe y temblor"""
        x,y,z=cam;a=[p for p in s.PL if p[0]<=t][-1][0];k=0;t0=a
        for tt,kk in s.sal:
            if a<=tt<=t:k=kk;t0=tt
        d=(0,.055,.02,.075)[k%4];pr=(0,.055,.02,.075)[(k-1)%4] if k else 0;w=min(1,(t-t0)/.13);w=1-(1-w)**3;z*=1+(pr+(d-pr)*w)*(1 if s.W<s.H else .5)
        z*=1+.05*max(0,1-(t-a)/.16)
        for tt,f,_ in s.g:
            q=t-tt
            if 0<=q<.4 and f:
                e=math.exp(-q*11)*f;z*=1+.075*e;x+=math.sin(q*95)*17*e*s.W/1080*(1 if s.W<s.H else .6);y+=math.cos(q*83)*14*e
        return x,y,z
    def capa(s,t):
        o=[(t-tt,f,m,i) for i,(tt,f,m) in enumerate(s.g) if 0<=t-tt<.75]
        if not o:return None
        def dibuja(c):
            for q,f,m,i in o:
                if f>=.9:dib.rayas(c,*s.foco,q,s.W,s.H)
                if m:
                    ex=math.hypot(s.W,s.H)/2200;[dib.chispas(c,s.W*fx,s.H*.33,q,i+j*3,9,m,330*ex) for j,fx in enumerate((.03,.97))]
        return dibuja
    def barrido(s,fr,t,frame_prev=None):
        """los dos primeros fotogramas de cada plano entran con un barrido borroso"""
        for i,a in enumerate(s.cor):
            q=t-a
            if 0<=q<.1:
                k=1-q/.1;n=int(150*k*s.W/1080)|1;dx=int(s.W*.16*k*k)*(1 if i%2 else -1)
                return cv2.blur(np.roll(fr,dx,1),(n,1)) if n>3 else fr
        return fr
def palabras(CH):
    """[(ini,fin,[palabras],voz,[inicios])] repartiendo cada trozo por la longitud de las palabras"""
    from voces import nz
    o=[]
    for a,b,q,v in CH:
        w=q.split();p=np.array([max(2,len(" ".join(nz(z)))) for z in w],float);ac=np.r_[0,np.cumsum(p)]/p.sum()*(b-a);o.append((a,b,w,v,[a+z for z in ac[:-1]]))
    return o
COL={"N":(1,1,1),"K":dib.hx("FFD35C"),"D":dib.hx("96D6FF")};_s={}
def subtitulo(w,v,j,ap,W,alto=260,z0=108,ancho=960,col=None):
    """frase corta en blanco con la palabra que suena dentro de una ficha del color del personaje"""
    ap=round(ap,1);k=(tuple(w),v,j,ap)
    if k in _s:return _s[k]
    if len(_s)>60:_s.clear()
    S=C.ImageSurface(C.FORMAT_ARGB32,W,alto);c=C.Context(S);c.select_font_face("Poppins",0,1);z=z0
    while True:
        c.set_font_size(z);A=[c.text_extents(q)[4] for q in w];e=z*.40;tot=sum(A)+e*(len(w)-1)
        if tot<=ancho or z<40:break
        z-=3
    cc=(col or COL).get(v,(1,1,1));esc=.86+.14*dib.pop(ap) if ap<1 else 1;c.translate(W/2,alto/2);c.scale(esc,esc);x=-tot/2;yb=z*.36
    for i,q in enumerate(w):
        if i!=j:c.move_to(x,yb);c.text_path(q);c.set_source_rgb(*dib.INK);c.set_line_width(z*.27);c.set_line_join(1);c.stroke_preserve();c.set_source_rgb(1,1,1);c.fill()
        x+=A[i]+e
    if j is not None:
        x=-tot/2+sum(A[:j])+e*j;a=A[j];c.save();c.translate(x+a/2,0);c.scale(1.06,1.06);c.translate(-a/2,0);dib.rr(c,-z*.17,-z*.60,a+z*.34,z*1.2,z*.26);dib.path_fs(c,cc if v!="N" else dib.hx("7CF0B8"),z*.11);c.move_to(0,yb);c.set_font_size(z);c.set_source_rgb(*dib.INK);c.show_text(w[j]);c.restore()
    m=np.frombuffer(S.get_data(),np.uint8).reshape(alto,W,4).astype(np.float32);_s[k]=(m[...,:3].copy(),1-m[...,3:]/255);return _s[k]
def pon(fr,m,y):
    a,b=m;h=a.shape[0];fr[y:y+h]=np.clip(fr[y:y+h]*b+a,0,255).astype(np.uint8)
def pinta_sub(fr,PA,t,y,W,**k):
    for a,b,w,v,ini in PA:
        if a<=t<b+.04:
            j=max(i for i,q in enumerate(ini) if q<=t+.02 or i==0);pon(fr,subtitulo(w,v,j,min(1,(t-a)/.12),W,**k),y);return
