"""Motor de vídeo del canal: cámara, grano, móvil, subtítulos y exportación en dos mitades."""
import cv2,numpy as np,sys,json,subprocess,os
import soundfile as sf,scipy.signal as S
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H,SR=1080,1920,48000;rng=np.random.default_rng(2)
def I(f):
    x=cv2.imread(f);assert x is not None,f
    return x if x.shape[:2]==(H,W) else cv2.resize(x,(W,H),interpolation=cv2.INTER_CUBIC)
def tiempos(V,SEQ,cola,t=0):
    T={};X={}
    for k,p,g in SEQ:
        x,r=sf.read(V+k+".wav");q=np.gcd(SR,r);x=S.resample_poly(x,SR//q,r//q);h=480;e=np.array([np.sqrt(np.mean(x[i:i+h]**2)) for i in range(0,len(x),h)]);o=[];run=0
        for i,s in enumerate(e<.02*e.max()):
            run=run+1 if s else 0
            if run<=38:o.append(x[i*h:(i+1)*h])
        x=np.concatenate(o);t+=p;T[k]=[round(t,3),round(t+len(x)/SR,3)];X[k]=x;t+=len(x)/SR+g
    return T,X,t+cola
es=lambda u:(lambda u:u*u*(3-2*u))(min(1,max(0,u)));p01=lambda t,a,b:min(1,max(0,(t-a)/(b-a)));L=lambda a,b,u:a+(b-a)*u
def onda(T,X,END,quien=None):
    A=np.zeros(int(END*SR)+SR)
    for k,x in X.items():i=int(T[k][0]*SR);A[i:i+len(x)]=x
    E=np.array([np.sqrt(np.mean(A[i:i+800]**2)) for i in range(0,len(A)-800,800)]);return E/E.max()
def barras(AE,t):q=int(t*60);return [round(float(min(1,AE[max(0,q-(39-z)*2)])),2) for z in range(40)]
def hand(t,s=1):return (s*(3.2*np.sin(t*1.1)+1.7*np.sin(t*2.3+1)+.7*np.sin(t*5.1)),s*(2.8*np.sin(t*.9+2)+1.5*np.sin(t*2.7)+.6*np.sin(t*6.3)),.0012*s*np.sin(t*.8))
def view(im,t,cx,cy,z,s=1):
    a,b,r=hand(t,s);z=max(z,1.03);c,sn=np.cos(r)*z,np.sin(r)*z
    hw,hh=W/2/z,H/2/z;cx=min(max(cx,hw+8),W-hw-8);cy=min(max(cy,hh+8),H-hh-8)
    M=np.array([[c,-sn,W/2-c*(cx+a/z)+sn*(cy+b/z)],[sn,c,H/2-sn*(cx+a/z)-c*(cy+b/z)]]);return cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_CUBIC if z>1.3 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
G=[cv2.resize(rng.normal(0,1,(H//2,W//2)).astype(np.float32),(W,H)) for _ in range(6)]
yy,xx=np.mgrid[0:H,0:W];VG=(1-.62*np.clip(np.hypot((xx-W/2)/W*1.15,(yy-H/2)/H*1.15)-.18,0,1)**1.3)[...,None].astype(np.float32)
def grade(im,i,g=8,gain=1.0,vg=True):
    f=im.astype(np.float32)*gain;
    if vg:f*=VG
    k=np.roll(G[i%6],(i*37%97,i*53%89),(0,1))[...,None];lum=f.mean(2,keepdims=True)/255;f+=k*g*(.55+.6*np.sqrt(np.clip(lum,0,1)));return np.clip(f,0,255).astype(np.uint8)
# --- móvil
_c={};PG=BR=PW=None
def _abre():
    global PW,BR,PG
    from playwright.sync_api import sync_playwright
    PW=sync_playwright().start();BR=PW.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--allow-file-access-from-files"]);PG=BR.new_page(viewport={"width":W,"height":H});PG.goto("file:///home/claude/canal/kit/ui.html");PG.wait_for_timeout(400)
def ui(o):
    k=json.dumps(o,ensure_ascii=False)
    if k not in _c:
        if PG is None:_abre()
        if len(_c)>40:_c.clear()
        PG.evaluate("o=>set(o)",o);_c[k]=cv2.imdecode(np.frombuffer(PG.screenshot(type="jpeg",quality=94),np.uint8),1)
    return _c[k]
def phone(im,t,z0=1.0,z1=1.05,u=0,s=.7):return view(im,t,W/2,H/2,1.035+L(z0,z1,es(u))-1,s)
F=lambda n,z:ImageFont.truetype(n,z)
FB=[f for f in subprocess.run("fc-list | grep -iE 'Poppins-Bold.ttf' | cut -d: -f1",shell=True,capture_output=True,text=True).stdout.split("\n") if f and 'Italic' not in f]
def font(z):
    f=F(FB[0],z)
    try:f.set_variation_by_axes([800])
    except Exception:pass
    return f
def pausas(x):
    h=480;e=np.array([np.sqrt(np.mean(x[i:i+h]**2)) for i in range(0,len(x)-h,h)]);q=e<.05*e.max();o=[];a=None
    for i,v in enumerate(list(q)+[False]):
        if v and a is None:a=i
        if not v and a is not None:
            if i-a>=7 and a>3:o.append((a*h/SR,i*h/SR))
            a=None
    return o
def trozos(TX,T,OP,X=None):
    """parte cada frase en subtítulos cortos; los signos de puntuación se ajustan a las pausas reales de la voz"""
    from voces import nz
    CH=[]
    for k,s in TX.items():
        c=[];g=[]
        for q in s.split():
            c.append(q)
            if len(" ".join(c))>=15 or q[-1] in ".,:?!":g.append(" ".join(c));c=[]
        if c:g.append(" ".join(c))
        a,b=T[k];wt=[max(3,len(" ".join(nz(q)))) for q in g];ac=np.cumsum([0]+wt)/sum(wt)*(b-a);an={0:0.,len(g):b-a};P=[p for p in pausas(X[k]) if p[1]<b-a-.22] if X else [];ini=dict()
        for n in range(1,len(g)):
            if g[n-1][-1] in ".,:?!" and P:
                z=min(P,key=lambda p:abs(p[1]-ac[n]))
                if abs(z[1]-ac[n])<.9:an[n]=z[1];P=[p for p in P if p[0]>z[0]]
        ks=sorted(an);t=np.interp(ac,[ac[n] for n in ks],[an[n] for n in ks])
        for n,q in enumerate(g):CH.append((a+t[n],a+t[n+1],q,OP[k]))
    return CH
_s={}
SUBC={"N":(255,255,255),"K":(255,211,92),"D":(150,214,255)}   # narrador, Nickel, Dime
def sub(q,op):
    if (q,op) not in _s:
        im=Image.new("RGBA",(W,260),(0,0,0,0));z=100;d=ImageDraw.Draw(im);f=font(z)
        while d.textlength(q,font=f)>900:z-=3;f=font(z)
        d.text((W/2,130),q,font=f,fill=SUBC.get(op,(255,255,255))+(255,),anchor="mm",stroke_width=15,stroke_fill=(26,28,56,255));_s[(q,op)]=np.array(im)
    return _s[(q,op)]
def over(fr,im,y):
    a=im[...,3:4].astype(np.float32)/255;r=fr[y:y+260].astype(np.float32);fr[y:y+260]=(r*(1-a)+im[...,2::-1].astype(np.float32)*a).astype(np.uint8)
def salir():
    if BR:BR.close();PW.stop()
def exporta(frame,END):
    N=int(END*30)
    if sys.argv[1]=="hoja":
        r=[cv2.resize(frame(int(float(t)*30)),(270,480),interpolation=cv2.INTER_AREA) for t in sys.argv[2].split(",")]
        while len(r)%8:r.append(np.zeros_like(r[0]))
        cv2.imwrite("hoja.png",np.vstack([np.hstack(r[q:q+8]) for q in range(0,len(r),8)]))
    else:
        a,b=[int(float(q)*N) for q in sys.argv[2:4]];o=sys.argv[4]
        ff=subprocess.Popen(f"ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - -c:v libx264 -crf 18 -maxrate 11000k -bufsize 15000k -preset veryfast -tune animation -pix_fmt yuv420p -threads 2 {o}.tmp.mp4".split(),stdin=subprocess.PIPE)
        for i in range(a,b):ff.stdin.write(cv2.cvtColor(frame(i),cv2.COLOR_BGR2RGB).tobytes())
        ff.stdin.close();assert ff.wait()==0;os.replace(o+".tmp.mp4",o+".mp4");print("OK",a,b)
    salir()
