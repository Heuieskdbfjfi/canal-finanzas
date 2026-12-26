"""Las 10 voces de Supertonic 3 en inglés (número = sid). 0-4 mujer, 5-9 hombre.
graba([(id,texto,voz[,velocidad]),...],carpeta) -> graba, comprueba con el reconocedor y guarda en caché."""
import sys,os,re,json,hashlib,difflib;os.environ.setdefault("IDIOMA","en");sys.path.insert(0,"/home/claude/canal")
import numpy as np,soundfile as sf
from num2words import num2words
VOCES={i:dict(sid=i,g="m" if i<5 else "h") for i in range(10)}
CACHE="/home/claude/canal/kit/cache/";os.makedirs(CACHE,exist_ok=True)
def nz(s):
    s=s.lower().replace("’","'").replace(",000","000");s=re.sub(r"(\d),(\d{3})",r"\1\2",s);s=re.sub(r"\$\s*([\d.]+)( million| billion)?",r"\1\2 dollars",s);s=re.sub(r"¥\s*([\d.]+)",r"\1 yen",s)
    s=re.sub(r"\d+(\.\d+)?",lambda m:" "+num2words(float(m[0]) if "." in m[0] else int(m[0]))+" ",s);return [w for w in re.sub(r"[^a-z' ]"," ",s).split() if w!="and"]
def toma(t,v,vel=1.05,tomas=4):
    h=CACHE+hashlib.md5(f"{t}|{v}|{vel}".encode()).hexdigest()
    if os.path.exists(h+".wav"):return *sf.read(h+".wav"),json.load(open(h+".json"))
    from st import say,asr
    b=None
    for k in range(tomas):
        x,sr=say(t,VOCES[v]["sid"],vel,24);i=np.where(np.abs(x)>.012*np.abs(x).max())[0];x=x[max(0,i[0]-900):i[-1]+3000]
        P=np.r_[np.zeros(sr//2),x,np.zeros(sr//2)].astype(np.float32);a=asr(P,sr)
        if difflib.SequenceMatcher(None,nz(t),nz(a)).ratio()<.97:
            from asr2 import asr as fino;a=fino(P,sr)
        r=difflib.SequenceMatcher(None,nz(t),nz(a)).ratio()
        if b is None or r>b[0]:b=(r,x,a)
        if r>.97:break
    x=b[1]/np.abs(b[1]).max()*.85;sf.write(h+".wav",x,sr);m=dict(ok=round(b[0],2),oido=b[2]);json.dump(m,open(h+".json","w"),ensure_ascii=False);return x,sr,m
def graba(L,out,vel=1.05):
    os.makedirs(out,exist_ok=True);D={}
    for k,t,v,*r in L:
        x,sr,m=toma(t,v,r[0] if r and r[0] else vel);sf.write(f"{out}/{k}.wav",x,sr);D[k]=round(len(x)/sr,2);print(k,v,D[k],m["ok"],m["oido"] if m["ok"]<.97 else "",flush=True)
    json.dump(D,open(out+"/dur.json","w"));return D
