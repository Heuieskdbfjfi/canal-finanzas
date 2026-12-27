"""Vídeos largos (1920x1080). Igual que historia.py pero en horizontal, con varias músicas y capítulos.
  python3 kit/largo.py <id> voces | tiempos | hoja 1,5,9 | todo | portada
En los parámetros «p» de un plano, "@linea+0.3" = segundos desde que empieza el plano hasta esa línea (y "@linea$" = su final)."""
import sys,os,json,subprocess,re
B="/home/claude/canal/";sys.path.insert(0,B+"kit");ID=sys.argv[1];D=f"{B}historias/{ID}/";os.chdir(D);os.environ["IDIOMA"]="en"
GU=json.load(open("guion.json"));LN=GU["lineas"];MO=sys.argv[2];PARTES=2
if MO=="todo":
    import time;t0=time.time();r=lambda *a:subprocess.run([sys.executable,B+"kit/largo.py",ID,*a],check=True)
    r("voces");r("sonido");subprocess.run('ffmpeg -y -loglevel error -i mix.wav -af acompressor=threshold=-20dB:ratio=2:attack=8:release=160,loudnorm=I=-14:TP=-2.5:LRA=11 -ar 48000 -c:a aac -b:a 192k a.m4a'.split(),check=True)
    P=[subprocess.Popen([sys.executable,B+"kit/largo.py",ID,"parte",str(i/PARTES),str((i+1)/PARTES),f"h{i}"]) for i in range(PARTES)];assert all([p.wait()==0 for p in P])
    open("l.txt","w").write("".join(f"file h{i}.mp4\n" for i in range(PARTES)));subprocess.run("ffmpeg -y -loglevel error -f concat -safe 0 -i l.txt -i a.m4a -map 0:v -map 1:a -c copy -shortest -movflags +faststart video.mp4".split(),check=True)
    r("portada");[os.remove(f) for f in [f"h{i}.mp4" for i in range(PARTES)]+["a.m4a","mix.wav","l.txt"]];print("LISTO",round(time.time()-t0),"s");sys.exit()
if MO=="audio":
    subprocess.run([sys.executable,B+"kit/largo.py",ID,"sonido"],check=True)
    subprocess.run('ffmpeg -y -loglevel error -i video.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -af acompressor=threshold=-20dB:ratio=2:attack=8:release=160,loudnorm=I=-14:TP=-2:LRA=11 -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart v2.mp4'.split(),check=True);os.replace("v2.mp4","video.mp4");os.remove("mix.wav");sys.exit()
VZ=GU["voces"];VEL=GU.get("vel",{})
if MO=="voces":
    from voces import graba
    graba([(l["id"],l["texto"],VZ[l["voz"]],l.get("vel",VEL.get(l["voz"]))) for l in LN if l.get("texto")],"vo");sys.exit()
import numpy as np,cv2,soundfile as sf
import cairocffi as C
import dibujo as dib
W,H=1920,1080;dib.W,dib.H=W,H
import motor as mo
from motor import tiempos,onda,trozos,es,p01,L,font
import runpy;runpy.run_path(D+"escenas.py")
SR=48000
SEQ=[(l["id"],l.get("antes",.03 if i==0 else 0),l.get("despues",.2)) for i,l in enumerate(LN)]
for l in LN:                                    # líneas sin voz = silencio de «dur» segundos
    if not l.get("texto"): sf.write(f"vo/{l['id']}.wav",np.zeros(int(44100*.1)),44100)
T,X,_=(None,None,None)
def _t():
    t=0;T={};X={}
    con=[q for q in SEQ if next(l for l in LN if l["id"]==q[0]).get("texto")]
    T0,X0,_=tiempos("vo/",[(k,0,0) for k,_,_ in con],0)
    for (k,a,g),l in zip(SEQ,LN):
        t+=a;d=(T0[k][1]-T0[k][0]) if k in T0 else l["dur"];T[k]=[round(t,3),round(t+d,3)];X[k]=X0.get(k,np.zeros(10));t+=d+g
    return T,X,t
T,X,FT=_t();END=FT+GU.get("cola",0);QU={l["id"]:l["voz"] for l in LN if l.get("texto")}
s=lambda k:T[k][0];e=lambda k:T[k][1]
PL=[]
for l in LN:
    for q in l.get("planos",[[0,l["plano"]]] if "plano" in l else []):PL.append([0 if not PL else s(l["id"])+q[0]-.06,q[1]])
for i,p in enumerate(PL):p.append(PL[i+1][0] if i+1<len(PL) else END)
def res(v,a):
    if isinstance(v,str) and v.startswith("@"):
        m=re.match(r"@([\w-]+?)(\$?)([+-][\d.]+)?$",v);assert m and m[1] in T,v
        return T[m[1]][1 if m[2] else 0]+float(m[3] or 0)-a
    if isinstance(v,list):return [res(x,a) for x in v]
    if isinstance(v,dict):return {k:res(x,a) for k,x in v.items()}
    return v
for p in PL:p[1]=dict(p[1],p=res(p[1].get("p",{}),p[0]))
if MO=="sonido":
    import sonido as z
    U=GU["musica"];z.empieza(END,GU.get("semilla",7));z.EFX["orquesta"](0,.5);ms=[]
    for l in LN:
        for q in l.get("efectos",[]):z.EFX[q[0]](s(l["id"])+q[1],*q[2:])
    for i,m in enumerate(U):
        a=s(m["desde"])+m.get("mas",0) if i else 0;b=(s(U[i+1]["desde"])+U[i+1].get("mas",0)) if i+1<len(U) else END-.1
        if not m.get("calla"):ms.append((a,b,m["estilo"],m.get("tono",0)))
    z.cierra(X,T,END,[(s(k)+a,s(k2)+b) for k,a,k2,b in GU.get("silencios",[])],ms,[p[0] for p in PL],GU.get("semilla",7));print("sonido",round(END,1));sys.exit()
def escena(n,p,t,cam,tl,quien=None,boca=0,capa=None):
    q=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(q);x,y,z=cam
    c.translate(W/2,H/2);c.scale(z,z);c.translate(-min(max(x,W/2/z),W-W/2/z),-min(max(y,H/2/z),H-H/2/z))
    dib.ES[n](c,dib.P(p,_t=tl,_quien=quien,_boca=boca),t)
    if capa:c.identity_matrix();capa(c)
    return np.frombuffer(q.get_data(),np.uint8).reshape(H,W,4)[...,:3].copy()
if MO=="portada":
    p=GU["miniatura"];cv2.imwrite("miniatura.png",escena(p["dibujo"],p.get("p",{}),p.get("t",1.3),(960,540,1),p.get("tl",9)));im=cv2.imread("miniatura.png");cv2.imwrite("miniatura.jpg",cv2.resize(im,(1280,720),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_JPEG_QUALITY,93]);os.remove("miniatura.png");sys.exit()
AE=onda(T,X,END)
CH=trozos({l["id"]:l.get("sub",l["texto"]) for l in LN if l.get("texto") and not l.get("nosub")},T,QU,X)
# subtítulos: dos trozos por línea como mucho, abajo
SUBC=GU.get("colores",{"N":(1,1,1),"K":(1,.83,.36),"D":(.59,.84,1)})
def une(CH):
    o=[]
    for a,b,q,v in CH:
        if o and o[-1][3]==v and abs(o[-1][1]-a)<.02 and len(o[-1][2])+len(q)<38 and o[-1][2][-1] not in ".?!:":o[-1][1]=b;o[-1][2]+=" "+q
        else:o.append([a,b,q,v])
    return o
CH=une(CH);_s={}
def sub(q,v):
    if (q,v) not in _s:
        if len(_s)>30:_s.clear()
        z=62;S_=C.ImageSurface(C.FORMAT_ARGB32,W,120);c=C.Context(S_);dib.txt(c,q,W/2,82,z,tuple(SUBC.get(v,(1,1,1))),20,dib.INK);a=np.frombuffer(S_.get_data(),np.uint8).reshape(120,W,4).astype(np.float32);_s[(q,v)]=(a[...,:3].copy(),1-a[...,3:]/255)
    return _s[(q,v)]
ks=list(T.items())
def quien(t):
    for k,(a,b) in ks:
        if a<=t<b:return QU.get(k)
import ritmo as ri
CH=[tuple(q) for q in CH];RI=ri.Ritmo(LN,T,CH,PL,END,W,H,foco=(W/2,H*.5));PA=ri.palabras(CH)
def frame(i):
    t=i/30;a,p,b=[q for q in PL if q[0]<=t][-1];u=es(p01(t,a,b));c0=p.get("de",[960,540,1]);c1=p.get("a",c0);cam=(L(c0[0],c1[0],u),L(c0[1],c1[1],u),L(c0[2],c1[2],u))
    fr=escena(p["dibujo"],p["p"],t,cam if p.get("suave") else RI.camara(t,cam),t-a,quien(t),float(AE[min(len(AE)-1,int(t*60))]),None if p.get("suave") else RI.capa(t))
    if not p.get("suave"):fr=RI.barrido(fr,t)
    ri.pinta_sub(fr,PA,t,p.get("sub_y",945)-10,W,alto=130,z0=64,ancho=1640,col=GU.get("colores"));return fr
if MO=="tiempos":
    print("END",round(END,1),"palabras",sum(len(l.get("texto","").split()) for l in LN))
    for a,p,b in PL:print(round(a,1),round(b-a,1),p["dibujo"])
elif MO=="subs":
    for a,p,b in PL:print(f"\n{p['dibujo']} {a:.1f}: "+" | ".join(f"{x-a:.1f} {q}" for x,y,q,v in CH if a-.1<=x<b))
elif MO=="cap":
    for l in LN:
        if "cap" in l:q=int(s(l["id"]));print(f"{q//60}:{q%60:02d} {l['cap']}")
elif MO=="hoja":
    ts=sys.argv[3]
    if ts=="planos":ts=[a+min(b-a-.1,(b-a)*.75) for a,p,b in PL]
    else:ts=[float(q) for q in ts.split(",")]
    if len(sys.argv)>4:a,b=map(int,sys.argv[4].split(":"));ts=ts[a:b]
    r=[cv2.resize(frame(int(t*30)),(640,360),interpolation=cv2.INTER_AREA) for t in ts]
    while len(r)%3:r.append(np.zeros_like(r[0]))
    cv2.imwrite("hoja.png",np.vstack([np.hstack(r[q:q+3]) for q in range(0,len(r),3)]));print([round(t,1) for t in ts])
elif MO=="parte":
    N=int(END*30);a,b=[int(float(q)*N) for q in sys.argv[3:5]];o=sys.argv[5]
    ff=subprocess.Popen(f"ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - -c:v libx264 -crf 20 -maxrate 8000k -bufsize 14000k -preset veryfast -tune animation -pix_fmt yuv420p -threads 2 {o}.tmp.mp4".split(),stdin=subprocess.PIPE)
    for i in range(a,b):ff.stdin.write(cv2.cvtColor(frame(i),cv2.COLOR_BGR2RGB).tobytes())
    ff.stdin.close();assert ff.wait()==0;os.replace(o+".tmp.mp4",o+".mp4");print("OK",a,b)
