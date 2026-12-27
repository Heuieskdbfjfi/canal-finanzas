"""Sonido del canal. from sonido import *; empieza(END); ...eventos...; termina(X,T,OP)"""
import numpy as np,soundfile as sf,scipy.signal as S
sr=48000;rng=np.random.default_rng(8);N=0;F=V=None
def empieza(END):
    global N,F,V;N=int(END*sr);F=np.zeros(N);V=np.zeros(N)
def add(b,x,t,g=1):
    b={"F":F,"V":V}.get(b,b) if isinstance(b,str) else b
    i=int(t*sr)
    if i<0 or i>=N:return
    x=x[:N-i];b[i:i+len(x)]+=g*x
tt=lambda d:np.arange(int(d*sr))/sr
bp=lambda x,a,b,o=2:S.sosfilt(S.butter(o,[a,b],'band',fs=sr,output='sos'),x);lp=lambda x,f,o=4:S.sosfilt(S.butter(o,f,fs=sr,output='sos'),x);hp=lambda x,f:S.sosfilt(S.butter(2,f,'high',fs=sr,output='sos'),x)
def rev(d,s=1):x=tt(d);return rng.standard_normal(len(x))*np.exp(-x*6.9/d)*s
IR=lp(rev(2.2),3200)[:];IR/=np.sqrt(np.sum(IR**2));wet=lambda x,g:np.r_[x,np.zeros(len(IR)-1)]+g*S.fftconvolve(x,IR)
def buzz(t,d=.42,g=.33):x=tt(d);y=(np.sign(np.sin(2*np.pi*158*x))*.5+np.sin(2*np.pi*79*x)+.4*rng.standard_normal(len(x)));add("F",lp(y,900)*np.minimum(1,x*50)*np.minimum(1,(d-x)*30),t,g)
def msg(t,g=.16):
    for i,f in enumerate((740,988)):x=tt(.5);add("F",wet(np.sin(2*np.pi*f*x)*np.exp(-x*13),.25)[:sr],t+i*.085,g)
def tick(t,g=.10):x=tt(.03);add("F",bp(rng.standard_normal(len(x)),1500,5000)*np.exp(-x*190),t,g)
def sub(t,g=.75,f0=62,d=2.2):x=tt(d);add("F",np.sin(2*np.pi*np.cumsum(f0*np.exp(-x*.7))/sr)*np.exp(-x*2.1)*np.minimum(1,x*90),t,g)
def riser(t1,d=1.6,g=.2):x=tt(d);y=bp(rng.standard_normal(len(x)),180,1600);add("F",y*(x/d)**3,t1-d,g);y=sum(np.sin(2*np.pi*f*(1+.03*x/d)*x) for f in(311,329.6,466,494));add("F",y*(x/d)**3,t1-d,g*.13)
def creak(t,d,g=.16):
    x=tt(d);f=np.cumsum(np.interp(x,[0,d*.3,d*.7,d],[38,74,52,30])*(1+.25*lp(rng.standard_normal(len(x)),6)*8)/sr);p=(np.diff(np.floor(f),prepend=0)>0).astype(float);y=sum(bp(p,a,a*1.12)*w for a,w in((520,1),(890,.8),(1430,.6),(2300,.35)));y/=np.abs(y).max()+1e-9;add("F",wet(y*np.sin(np.pi*x/d)**.6,.35)[:len(x)+sr],t,g)
def linea(a,b):add("F",bp(rng.standard_normal(int((b-a)*sr)),400,3000)*.007,a)
def click(t,g=.35):x=tt(.05);add("F",hp(rng.standard_normal(len(x))*np.exp(-x*160),900)+np.sin(2*np.pi*210*x)*np.exp(-x*90)*.8,t,g)
def llaves(t,g=.12):
    for i in range(16):
        f=rng.uniform(2300,6800);x=tt(.4);add("F",(np.sin(2*np.pi*f*x)+.5*np.sin(2*np.pi*f*1.51*x))*np.exp(-x*rng.uniform(14,34)),t+rng.uniform(0,.75),g*rng.uniform(.3,1))
def golpes(t,g=.55):
    for i in range(3):x=tt(.3);add("F",wet(np.sin(2*np.pi*np.cumsum(95*np.exp(-x*9))/sr)*np.exp(-x*22)+.25*lp(rng.standard_normal(len(x)),900)*np.exp(-x*60),.3)[:sr],t+i*.27,g)
def latido(a,b,g0=.2,g1=.42,bpm=62):
    t=a
    while t<b:
        g=g0+(g1-g0)*(t-a)/(b-a)
        for o,q in((0,1),(.24,.65)):x=tt(.22);add("F",np.sin(2*np.pi*np.cumsum(58*np.exp(-x*5))/sr)*np.exp(-x*17),t+o,g*q)
        bpm=min(104,bpm*1.028);t+=60/bpm
def termina(X,T,OP,corte=None,pts=((0,.7),(1,1.3)),out="mix.wav"):
    for k,x in X.items():
        a=T[k][0]
        if k in OP:
            y=bp(x,330,3300,4);y=np.tanh(y/np.abs(y).max()*2.2)*.42;add("V",y,a)
        else:
            y=hp(x,70);y=y+.35*lp(y,220);y/=np.abs(y).max();y=np.tanh(y*1.5)*.5;add("V",wet(y,.045)[:len(y)+sr],a)
    x=np.arange(N)/sr;dr=sum(S.sawtooth(2*np.pi*f*x+p)*(.6+.4*np.sin(2*np.pi*r*x+p)) for f,p,r in((41.2,0,.07),(41.5,1,.05),(61.9,2,.09),(82.7,3,.04),(87.3,1.5,.06)));dr=lp(dr,190);dr/=np.abs(dr).max();ai=lp(hp(rng.standard_normal(N),90),700);ai/=np.abs(ai).max();cut=np.ones(N)
    if corte:cut[int(corte*sr):]=.05
    iv=np.interp(x/x[-1],[p[0] for p in pts],[p[1] for p in pts]);B=(dr*.13*iv+ai*.05)*cut;f=int(.08*sr);B[:f]*=np.linspace(0,1,f);Y=V+F*.62+B;Y[-2400:]*=np.linspace(1,0,2400);sf.write(out,np.tanh(Y*1.05),sr)
# ---------- Nickel vs Dime: música ligera y efectos de comedia ----------
def pluck(f,d=.5,b=.5):
    n=int(sr/f);y=np.zeros(int(d*sr));buf=lp(rng.uniform(-1,1,n),4200,2)
    a=np.zeros(n+2);a[0]=1;a[n]=-.5*.994;a[n+1]=-.5*.994;e=np.zeros(len(y));e[:n]=buf;y=S.lfilter([1],a,e);return y/np.abs(y).max()*np.exp(-tt(d)*b*6)[:len(y)]
def nota(m):return 440*2**((m-69)/12)
def musica(B,a,b,bpm=116,g=.12,raiz=48,prog=((0,4,7),(9,12,16),(5,9,12),(7,11,14)),semilla=3):
    """bajo saltarín, punteo y palmas suaves entre los segundos a y b"""
    r=np.random.default_rng(semilla);T=60/bpm;t=a;k=0;c={}
    pl=lambda m,d,q:c.setdefault((m,d),pluck(nota(m),d,q))
    while t<b-.05:
        ac=prog[(k//8)%len(prog)];sw=.04 if k%2 else 0
        if k%2==0:add(B,pl(raiz-12+ac[0 if k%4==0 else 2]%12+(0 if k%4==0 else 0),.45,.7),t,g*1.5)
        if k%8 in(1,3,4,6,7):add(B,pl(raiz+12+ac[int(r.integers(3))],.4,.8),t+sw,g*.75)
        x=tt(.05);add(B,hp(rng.standard_normal(len(x)),6000)*np.exp(-x*90),t+sw,g*(.22 if k%2 else .12))
        if k%4==2:x=tt(.12);add(B,bp(rng.standard_normal(len(x)),900,3200)*np.exp(-x*38),t,g*.55)
        t+=T/2;k+=1
def pop_(t,g=.35,f=420):x=tt(.09);add("F",np.sin(2*np.pi*np.cumsum(f*(1+x*14))/sr)*np.exp(-x*32),t,g)
def silbido(t,d=.35,g=.22):x=tt(d);y=rng.standard_normal(len(x));y=bp(y,500,5200)*np.sin(np.pi*x/d)**2;add("F",y,t,g)
def boing(t,g=.3):x=tt(.55);add("F",np.sin(2*np.pi*np.cumsum(170*(1+.55*np.sin(2*np.pi*11*x)*np.exp(-x*5)))/sr)*np.exp(-x*6),t,g)
def caja_reg(t,g=.22):
    for i,f in enumerate((2093,2637)):x=tt(.7);add("F",(np.sin(2*np.pi*f*x)+.4*np.sin(2*np.pi*f*2.7*x))*np.exp(-x*7),t+.07+i*.06,g)
    tick(t,.4)
def pum(t,g=.95):x=tt(.7);add("F",np.sin(2*np.pi*np.cumsum(120*np.exp(-x*7)+38)/sr)*np.exp(-x*6)+.5*lp(rng.standard_normal(len(x)),1400)*np.exp(-x*22),t,g)
def error(t,g=.2):
    for o in(0,.2):x=tt(.16);add("F",lp(S.square(2*np.pi*155*x)+S.square(2*np.pi*164*x),2400)*np.minimum(1,(.16-x)*60),t+o,g*.6)
def teclas(t,d=.8,g=.22):
    u=0
    while u<d:tick(t+u,g*rng.uniform(.6,1.1));u+=rng.uniform(.06,.12)
def papel(t,d=1.2,g=.10):x=tt(d);y=hp(rng.standard_normal(len(x)),2500)*(.4+.6*np.abs(lp(rng.standard_normal(len(x)),18)*9).clip(0,1))*np.sin(np.pi*x/d);add("F",y,t,g)
def mazo(t,g=.5):
    for o in(0,.2):x=tt(.2);add("F",wet(np.sin(2*np.pi*240*x)*np.exp(-x*30)+.4*bp(rng.standard_normal(len(x)),700,2500)*np.exp(-x*70),.12)[:sr//2],t+o,g)
def cierra(X,T,END,cortes=(),fin=None,out="mix.wav",semilla=3,raiz=48,bpm=116):
    """voces limpias + efectos + música que baja cuando hablan. cortes: [(desde,hasta)] en silencio, para los golpes de humor"""
    global V
    M=np.zeros(N);musica(M,.0,END-.25,bpm=bpm,raiz=raiz,semilla=semilla);d=np.ones(N)
    for a,b in cortes:d[int(a*sr):int(b*sr)]=0
    k=int(.03*sr);d=np.convolve(d,np.ones(k)/k,"same")
    for q,x in X.items():
        y=hp(x,75);y/=np.abs(y).max();y=np.tanh(y*1.4)*.55;add("V",y,T[q][0])
    e=np.sqrt(np.convolve(V**2,np.ones(4800)/4800,"same"));du=1-.45*np.clip(e/.06,0,1);Y=V+F*.6+M*d*du;Y[-4800:]*=np.linspace(1,0,4800);sf.write(out,np.tanh(Y*1.05),sr)
EFX=dict(pop=pop_,silbido=silbido,boing=boing,caja=caja_reg,pum=pum,error=error,teclas=teclas,papel=papel,mazo=mazo,click=click,golpes=golpes,tecla=lambda t:tick(t,.16),mensaje=msg)
