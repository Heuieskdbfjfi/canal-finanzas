"""Convierte historias/<id>/guion.json + escenas.py en vídeo y miniatura.
  python3 kit/historia.py <id> hoja 1,5,9   -> hoja.png con esos segundos
  python3 kit/historia.py <id> todo         -> voces, sonido, vídeo y miniatura
Formato: kit/GUION.md"""
import sys,os,json,subprocess,runpy
B="/home/claude/canal/";sys.path.insert(0,B+"kit");ID=sys.argv[1];D=f"{B}historias/{ID}/";os.chdir(D);os.environ["IDIOMA"]="en"
GU=json.load(open("guion.json"));LN=GU["lineas"];sys.argv=[sys.argv[0]]+sys.argv[2:];M_=sys.argv[1];FN=GU["fin"]
BU=FN.get("bucle",0)   # final en bucle: sin tarjeta A o B; el vídeo acaba en la última frase y enlaza con la primera imagen
if M_=="todo":
    import time;t0=time.time()
    def r(*a):subprocess.run([sys.executable,B+"kit/historia.py",ID,*a],check=True)
    r("voces");r("sonido");subprocess.run('ffmpeg -y -loglevel error -i mix.wav -af acompressor=threshold=-20dB:ratio=2:attack=8:release=160,loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k a.m4a'.split(),check=True)
    P=[subprocess.Popen([sys.executable,B+"kit/historia.py",ID,"parte",a,b,o]) for a,b,o in(("0",".5","h1"),(".5","1","h2"))];assert all([p.wait()==0 for p in P])
    open("l.txt","w").write("file h1.mp4\nfile h2.mp4\n");subprocess.run("ffmpeg -y -loglevel error -f concat -safe 0 -i l.txt -i a.m4a -map 0:v -map 1:a -c copy -shortest -movflags +faststart video.mp4".split(),check=True)
    r("portada");[os.remove(f) for f in("h1.mp4","h2.mp4","a.m4a","mix.wav","l.txt")];print("LISTO",round(time.time()-t0),"s");sys.exit()
if M_=="audio":   # solo cambia el sonido y deja la imagen igual
    subprocess.run([sys.executable,B+"kit/historia.py",ID,"sonido"],check=True)
    subprocess.run('ffmpeg -y -loglevel error -i video.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -af acompressor=threshold=-20dB:ratio=2:attack=8:release=160,loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart v2.mp4'.split(),check=True);os.replace("v2.mp4","video.mp4");os.remove("mix.wav");sys.exit()
VZ=GU["voces"];VEL=GU.get("vel",{})
if M_=="voces":
    from voces import graba
    graba([(l["id"],l["texto"],VZ[l["voz"]],l.get("vel",VEL.get(l["voz"]))) for l in LN]+([] if BU else [("z",FN["voz"],VZ["N"],VEL.get("N"))]),"vo");sys.exit()
from motor import *
import dibujo as dib
runpy.run_path(D+"escenas.py")
if not BU:LN=LN+[dict(id="z",voz="N",texto=FN["voz"],antes=FN.get("tras",.35)+.25,despues=0,nosub=1)]
T,X,END=tiempos("vo/",[(l["id"],l.get("antes",.03 if i==0 else 0),l.get("despues",.13)) for i,l in enumerate(LN)],FN.get("cola",.2) if BU else FN.get("seg",2.4))
s=lambda k:T[k][0];e=lambda k:T[k][1];FIN=END if BU else e(LN[-2]["id"])+FN.get("tras",.35);QU={l["id"]:l["voz"] for l in LN}
PL=[]
for l in LN:
    for q in l.get("planos",[[0,l["plano"]]] if "plano" in l else []):PL.append([0 if not PL else s(l["id"])+q[0]-.06,q[1]])
for i,p in enumerate(PL):p.append(PL[i+1][0] if i+1<len(PL) else FIN)
if M_=="sonido":
    import sonido as z
    mu=GU.get("musica",{});z.empieza(END,mu.get("semilla",3))
    z.EFX["orquesta"](0,.5)
    for l in LN:
        for q in l.get("efectos",[]):z.EFX[q[0]](s(l["id"])+q[1],*q[2:])
    if not BU:
        for i in(0,1):z.EFX["pop"](FIN+.15+.35*i,.4,380+90*i)
        z.EFX["ding"](FIN+1.0,.4)
    z.cierra(X,T,END,[(s(k)+a,(s(k2)+b)) for k,a,k2,b in GU.get("silencios",[])],[(0,END,mu["estilo"],mu.get("tono",0))],[p[0] for p in PL]+([] if BU else [FIN]),mu.get("semilla",3),None if BU else FIN);sys.exit()
if M_=="portada":
    p=GU["miniatura"];a=dib.escena(p["dibujo"],p.get("p",{}),p.get("t",1.3),tuple(p.get("cam",(540,960,1))),p.get("tl",9));x=Image.fromarray(a[...,::-1]);d=ImageDraw.Draw(x);y=p.get("y",250)
    for i,l in enumerate(p["lineas"]):
        q=300
        while d.textlength(l,font=font(q))>940:q-=4
        bb=d.textbbox((0,0),l,font=font(q));d.text((540-(bb[2]-bb[0])/2-bb[0],y-bb[1]),l,font=font(q),fill=(255,211,92) if i==p.get("resalta",0) else (255,255,255),stroke_width=26,stroke_fill=(26,28,56));y+=bb[3]-bb[1]+60
    x.convert("RGB").save("miniatura.jpg",quality=93);sys.exit()
AE=onda(T,X,END)
def quien(t):
    for k,(a,b) in T.items():
        if a<=t<b:return QU[k]
import ritmo as ri
CH=trozos({l["id"]:l.get("sub",l["texto"]) for l in LN if not l.get("nosub")},T,QU,X);YS=GU.get("sub_y",270);RI=ri.Ritmo(LN,T,CH,PL,FIN,W,H);PA=ri.palabras(CH)
def frame(i):
    t=i/30
    if t>=FIN:return dib.final(t-FIN,FN["pregunta"],FN["A"],FN["B"],FN.get("cta","Comment A or B"))
    a,p,b=[q for q in PL if q[0]<=t][-1];u=es(p01(t,a,b));c0=p.get("de",[540,960,1]);c1=p.get("a",c0)
    fr=dib.escena(p["dibujo"],p.get("p",{}),t,RI.camara(t,(L(c0[0],c1[0],u),L(c0[1],c1[1],u),L(c0[2],c1[2],u))),t-a,quien(t),float(AE[min(len(AE)-1,int(t*60))]),RI.capa(t))
    fr=RI.barrido(fr,t);ri.pinta_sub(fr,PA,t,p.get("sub_y",YS),W)
    return fr
if __name__=="__main__":
    if M_=="tiempos":print(json.dumps({"sub":[[round(a,2),round(b,2),c] for a,b,c,_ in CH],"T":T,"FIN":FIN,"END":END,"planos":[[round(p[0],2),round(p[2],2),p[1]["dibujo"]] for p in PL]}))
    else:exporta(frame,END)
