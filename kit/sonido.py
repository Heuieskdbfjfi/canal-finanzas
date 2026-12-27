"""Sonido del canal: efectos grabados (dominio público, kit/efectos) + música con instrumentos reales (kit/musica.py), en estéreo.
empieza(END,semilla); EFX["caja"](t,volumen); cierra(...) mezcla y guarda mix.wav. Nombres de efectos: kit/efectos/indice.json"""
import numpy as np,soundfile as sf,scipy.signal as S,json
import musica as mus
sr=48000;K="/home/claude/canal/kit/efectos/";IX=json.load(open(K+"indice.json"));N=0;F=V=None;OC=[];_c={};_n={};rng=np.random.default_rng(1)
hp=lambda x,f:S.sosfilt(S.butter(2,f,'high',fs=sr,output='sos'),x,axis=0);bp=lambda x,a,b:S.sosfilt(S.butter(1,[a,b],'band',fs=sr,output='sos'),x,axis=0)
def empieza(END,semilla=1):
    global N,F,V,rng;N=int(END*sr);F=np.zeros((N,2));V=np.zeros(N);OC.clear();_n.clear();rng=np.random.default_rng(semilla)
def suena(n,t,g=.5,pan=None,pico=False,vel=1.,dur=None):
    """pico=True: el punto más fuerte cae justo en t. Cada vez usa una grabación distinta."""
    k=_n.get(n,int(rng.integers(len(IX[n]))));_n[n]=k+1;k%=len(IX[n])
    if (n,k) not in _c:_c[n,k]=sf.read(f"{K}{n}_{k}.flac")[0]
    x=_c[n,k];p=IX[n][k][0]
    if vel!=1.:x=np.interp(np.arange(0,len(x)-1,vel),np.arange(len(x)),x);p/=vel
    if dur and len(x)>dur*sr:x=x[:int(dur*sr)].copy();f=int(min(.15,dur/2)*sr);x[-f:]*=np.linspace(1,0,f)
    if pico:t-=p
    i=int(t*sr)
    if i<0:x=x[-i:];i=0
    if i>=N:return
    x=x[:N-i];pan=float(rng.uniform(-.25,.25)) if pan is None else pan
    F[i:i+len(x)]+=(x*g)[:,None]*np.array([min(1,1-pan),min(1,1+pan)]);OC.append((n,t+(p if pico else 0)))
v_=lambda:float(rng.uniform(.94,1.07))
def _pum(t,g=.95):
    if g<.55:suena("golpe",t,.75,vel=v_())
    else:
        suena("pum",t,.9)
        if g>=.75:suena("bum",t,.6);suena("grave",t,.5,0)
def _papel(t,d=1.2,g=.1):
    u=0
    while u<max(.1,d-.2):suena("papel",t+u,.55,vel=v_());u+=.42
EFX={n:(lambda n:lambda t,g=.6,*a:suena(n,t,g,vel=v_() if n not in("trombon","orquesta","arpa","metales","platillo","pizzi","chan") else 1.))(n) for n in IX}
EFX.update(pop=lambda t,g=.35,f=420:suena("pop",t,.5*g/.35,vel=v_()*(f/420)**.35),silbido=lambda t,d=.35,g=.22:suena("corte" if d<.45 else "vuelo",t+d*.45,.45*(g/.22)**.5,pico=True),
 boing=lambda t,g=.3:suena("boing",t,.6),caja=lambda t,g=.22:suena("caja",t,.7),pum=_pum,error=lambda t,g=.2:suena("mal",t,.55),teclas=lambda t,d=.8,g=.22:suena("teclas",t,.6,dur=d),papel=_papel,
 mazo=lambda t,g=.5:suena("mazo",t,.95),click=lambda t,g=.35:suena("click",t,.6),golpes=lambda t,g=.55:suena("puerta",t,.9),tecla=lambda t,g=.1:suena("tecla",t,.6),mensaje=lambda t,g=.16:suena("mensaje",t,.55))
def cortes_auto(ts,g=.3):
    """un paso de aire suave en cada cambio de escena, si no hay ya otro efecto encima"""
    for i,t in enumerate(ts):
        if t>.3 and not any(abs(t-u)<.16 for _,u in OC):suena("corte",t+.03,g,pan=.35*(-1)**i,pico=True,vel=v_())
def ajusta(y):
    """quita graves que un móvil no reproduce y da brillo"""
    y=hp(y,45);return y-.35*bp(y,45,140)+.45*bp(y,1500,6000)
def musica_en(M,a,b,estilo,cortes,semilla,final=None,tono=0,g=1.):
    y,bpm=mus.pista(estilo,b-a,[c-a for c in cortes if a+.5<c<b-.5],semilla,final-a if final else None,tono);y=ajusta(y);y*=.1/np.sqrt((y**2).mean());i=int(a*sr);y=y[:N-i];f=int(.35*sr);y[-f:]*=np.linspace(1,0,f)[:,None]
    if a>0:y[:480]*=np.linspace(0,1,480)[:,None]
    M[i:i+len(y)]+=y*g;return bpm
def cierra(X,T,END,cortes=(),musicas=(),planos=(),semilla=1,final=None,out="mix.wav",bajo=.30,alto=.75):
    """cortes: silencios de humor [(desde,hasta)]. musicas: [(desde,hasta,estilo,tono)]"""
    cortes_auto(planos);M=np.zeros((N,2))
    for i,(a,b,e,to) in enumerate(musicas):print("música",e,round(musica_en(M,a,b,e,planos,semilla+i,final if final and final>a else None,to),1),"por minuto",round(a,1),round(b,1))
    d=np.ones(N)
    for a,b in cortes:d[int(a*sr):int(b*sr)]=0
    k=int(.025*sr);d=np.convolve(d,np.ones(k)/k,"same")
    for q,x in X.items():
        if np.abs(x).max()<1e-6:continue
        y=hp(x,75);y/=np.abs(y).max();y=np.tanh(y*1.4)*.55;i=int(T[q][0]*sr);y=y[:max(0,N-i)];V[i:i+len(y)]+=y
    e=np.zeros(N)
    for q,x in X.items():
        if np.abs(x).max()>1e-6:e[max(0,int((T[q][0]-.05)*sr)):int((T[q][1]+.05)*sr)]=1
    k=int(.16*sr);e=np.convolve(e,np.hanning(k)/np.hanning(k).sum(),"same");M*=(d*(alto+(bajo-alto)*e))[:,None]
    fx=F*(1-.4*e)[:,None];Y=V[:,None]+fx+M;f=int(.12*sr);Y[-f:]*=np.linspace(1,0,f)[:,None];sf.write(out,np.tanh(Y*1.02),sr)
    q=e>.9;db=lambda z:20*np.log10(np.sqrt((z**2).mean())+1e-9);print("voz %.1f  música bajo la voz %.1f  música sola %.1f  efectos %d"%(db(V[q]),db(M[q]),db(M[(e<.1)&(d>.9)]) if ((e<.1)&(d>.9)).any() else -99,len(OC)))
