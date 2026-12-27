"""Música del canal: instrumentos reales (GeneralUser GS, permite uso comercial) y composición propia. Nueve estilos.
pista(estilo,dur,cortes=[seg de cambio de escena],semilla) -> estéreo 48 kHz. Cambia de parte con la historia y encaja el pulso con los cortes.
Prueba: python3 kit/musica.py <estilo> <segundos> salida.wav"""
import mido,numpy as np,soundfile as sf,subprocess,os,sys,tempfile
SF="/home/claude/canal/voces/sf/GeneralUser-GS.sf2";SR=48000
m,M,m7,d7,M7,sus,dim=(0,3,7),(0,4,7),(0,3,7,10),(0,4,7,10),(0,4,7,11),(0,5,7),(0,3,6)
K,S,C,H,O,R,X,RIM,TB,COW,SH,CH,CL,TL,TM,TH,PED=36,38,39,42,46,51,49,37,54,56,70,63,64,45,47,50,44
# melodías: "paso:semitono[:duración]" en semicorcheas, 4 compases = 64 pasos, relativas a la tónica
E_={
"atraco":dict(bpm=(118,132),key=45,sw=.33,kit=32,bajo=(32,"r...3...5...a...","r.....r.5...a..."),
  A=([(0,m7),(0,m7),(5,m7),(7,d7)],"0:12:2 3:15:1 4:19:3 8:18:2 10:19:4 16:22:2 18:19:2 20:18:2 22:17:2 24:15:2 26:12:4 32:17:2 35:20:1 36:24:3 40:22:2 42:20:4 48:19:2 50:23:2 52:26:4 58:23:1 60:19:3"),
  B=([(8,M7),(7,d7),(0,m7),(7,d7)],"0:20:4 6:19:2 8:24:4 14:22:2 16:23:6 24:19:4 32:15:3 36:19:3 40:22:3 44:19:3 48:17:4 52:14:4 56:11:6"),
  lead=(11,59),acomp=[(0,"..x...x...x..x..",58,60,.7),(26,"x...x...x...x...",40,55,.5)],golpe=61,
  bat=[{H:"x...x.x.x...x.x."},{R:"x...x.x.x...x.x.",PED:"....x.......x...",K:"x.........x.....",C:"....x.......x..."},{R:"X...x.x.X...x.x.",PED:"....x.......x...",K:"x.....x...x.....",S:"....X..g....X..g"}]),
"funk":dict(bpm=(102,112),key=40,sw=.12,kit=0,bajo=(36,"r..r..o.r..5.7o.","r.r...o...r.7.o."),
  A=([(0,m7),(0,m7),(5,d7),(0,m7)],"0:12:1 2:12:1 3:15:2 6:17:1 8:19:3 14:22:1 15:19:1 16:17:2 19:15:1 20:12:4 32:17:1 34:17:1 35:21:2 38:24:1 40:21:3 46:19:1 47:17:1 48:15:2 51:12:1 52:10:2 54:12:5"),
  B=([(8,M7),(10,M),(8,M7),(7,d7)],"0:24:3 4:20:3 8:19:4 16:22:3 20:26:3 24:22:4 32:20:2 34:24:2 36:27:4 42:24:3 48:23:3 52:26:3 56:19:5"),
  lead=(61,56),acomp=[(7,"x.xx..x.x.x..xx.",56,60,.35),(28,"..x...x...x...x.",48,64,.25)],golpe=61,
  bat=[{H:"x.x.x.x.x.x.x.x.",K:"x..............."},{H:"xxxxxxxxxxxxxxxx",K:"X..x..x...x.....",S:"....X..g.g..X..g"},{H:"xxxxxxOxxxxxxxOx",K:"X..x..x...xx....",S:"....X..g.g..X.gg",TB:"..x...x...x...x."}]),
"disco":dict(bpm=(116,124),key=45,sw=0,kit=0,bajo=(38,"r.o.r.o.r.o.r.o.","r.o.r.o.5.o.7.o."),
  A=([(0,m7),(5,m7),(10,d7),(3,M7)],"0:19:3 4:24:3 8:22:2 10:19:2 12:22:4 16:20:3 20:24:3 24:27:2 26:24:2 28:20:4 32:17:3 36:22:3 40:26:2 42:22:2 44:20:4 48:19:6 56:22:2 58:19:2 60:15:4"),
  B=([(8,M7),(10,M),(0,m7),(0,m7)],"0:24:6 6:27:2 8:31:6 16:29:6 22:26:2 24:22:6 32:24:4 36:27:4 40:31:8 52:29:2 54:27:2 56:24:6"),
  lead=(48,81),acomp=[(28,"x.xxx.xxx.xxx.xx",44,64,.2),(4,"..x...x...x...x.",46,60,.4)],golpe=55,
  bat=[{K:"X...X...X...X..."},{K:"X...X...X...X...",O:"..x...x...x...x.",C:"....X.......X..."},{K:"X...X...X...X...",O:"..X...X...X...X.",H:"xx.xxx.xxx.xxx.x",S:"....X.......X...",TB:"x.x.x.x.x.x.x.x."}]),
"swing":dict(bpm=(118,128),key=50,sw=.33,kit=0,bajo=(32,"r.....r.5.....5.","r...5...r...a..."),
  A=([(0,m),(0,m),(7,d7),(0,m)],"0:12:1 2:15:1 4:19:2 6:15:1 8:22:2 10:19:4 16:12:1 18:15:1 20:19:2 22:24:1 24:22:1 26:19:4 32:23:1 34:22:1 36:19:2 38:17:1 40:14:2 42:17:3 48:15:2 51:14:1 52:12:4 58:7:1 60:12:3"),
  B=([(5,m),(0,m),(2,d7),(7,d7)],"0:20:3 4:24:3 8:29:2 10:27:2 12:24:3 16:27:3 20:24:3 24:19:5 32:18:3 36:21:3 40:26:2 42:24:2 44:21:3 48:23:2 50:26:2 52:29:4 58:26:1 60:23:3"),
  lead=(71,56),acomp=[(3,"....x.......x...",60,60,.35),(24,"x...x...x...x...",40,57,.25)],golpe=61,
  bat=[{K:"x.......x.......",RIM:"....x.......x..."},{K:"X...X...X...X...",S:"....x.......x...",H:"..x...x...x...x."},{K:"X...X...X...X...",S:"....X..g....X.gg",O:"..x...x...x...x.",R:"x...x...x...x..."}]),
"western":dict(bpm=(128,144),key=40,sw=0,kit=0,bajo=(33,"r...5...r...5...","r...5...r.r.5.a."),
  A=([(0,m),(0,m),(3,M),(10,M)],"0:12:1 1:17:1 2:12:1 3:17:1 4:12:7 16:12:1 17:17:1 18:12:1 19:17:1 20:15:3 24:17:3 28:19:4 32:19:3 36:22:3 40:27:5 48:26:3 52:22:3 56:17:6"),
  B=([(8,M),(3,M),(10,M),(0,m)],"0:24:6 6:20:2 8:15:6 16:19:6 22:22:2 24:27:6 32:26:6 38:22:2 40:17:6 48:19:10"),
  lead=(78,26),acomp=[(25,"x..xx..xx..xx.xx",46,64,.25),(48,"X...............",34,60,3.6)],golpe=14,
  bat=[{TB:"....x.......x..."},{K:"x...x...x...x...",S:"..gx..gx..gx..gx",TB:"....x.......x..."},{K:"X...X...X...X...",S:"..xX..xX..xX..xX",TB:"..x...x...x...x."}]),
"trap":dict(bpm=(136,148),key=36,sw=0,kit=25,bajo=(39,"r.......--r.....","r.....r...o...r."),
  A=([(0,m),(8,M),(5,m),(7,M)],"0:24:2 4:27:2 6:31:2 10:30:2 12:31:3 16:32:2 20:31:2 22:27:2 26:24:4 32:29:2 36:32:2 38:36:2 42:32:2 44:29:3 48:31:2 52:35:2 54:31:2 58:26:4"),
  B=([(0,m),(0,m),(8,M),(7,M)],"0:36:3 6:34:2 8:31:4 16:34:3 22:31:2 24:27:4 32:32:3 38:31:2 40:27:4 48:26:3 54:31:2 56:35:6"),
  lead=(45,9),acomp=[(48,"X...............",30,60,3.6),(45,"x...x...x.x.x...",42,60,.3)],golpe=55,
  bat=[{H:"x.x.x.x.x.x.x.x."},{K:"X.........x.....",C:"........X.......",H:"x.x.x.x.x.xxx.x."},{K:"X.....x...x...x.",C:"........X.......",S:"........x.....g.",H:"x.xxx.x.xxxxx.xx",O:"..............x."}]),
"bossa":dict(bpm=(122,134),key=41,sw=0,kit=40,bajo=(32,"r.....5.5.....r.","r.....5.5.....a."),
  A=([(0,M7),(9,m7),(2,m7),(7,d7)],"0:16:3 3:19:3 6:23:6 16:24:3 19:23:3 22:19:6 32:17:3 35:21:3 38:24:6 48:23:3 51:21:3 54:17:5"),
  B=([(5,M7),(5,m7),(4,m7),(7,d7)],"0:21:4 4:24:4 8:28:6 16:27:4 20:24:4 24:20:6 32:19:4 36:23:4 40:26:6 48:26:3 51:23:3 54:19:6"),
  lead=(73,11),acomp=[(24,"x..x..x...x..x..",54,60,.45)],golpe=11,
  bat=[{SH:"x.x.x.x.x.x.x.x."},{SH:"xgxgxgxgxgxgxgxg",RIM:"x..x..x...x..x..",K:"x.....x.x.....x."},{SH:"xgxgxgxgxgxgxgxg",RIM:"x..x..x...x..x..",K:"x.....x.x.....x.",H:"..x...x...x...x."}]),
"mision":dict(bpm=(122,138),key=43,sw=0,kit=48,bajo=(43,"r.r.r.r.r.r.r.r.","r..r..r.r..r..o."),
  A=([(0,m),(8,M),(5,m),(7,M)],"0:12:1 2:15:1 4:19:1 6:15:1 8:24:3 12:22:1 14:19:1 16:20:1 18:15:1 20:20:1 22:24:1 24:27:3 28:24:1 30:20:1 32:17:1 34:20:1 36:24:1 38:20:1 40:29:3 44:27:1 46:24:1 48:23:2 52:26:2 56:31:5"),
  B=([(0,m),(3,M),(10,M),(7,M)],"0:24:4 4:27:4 8:31:6 16:31:4 20:27:4 24:22:6 32:29:4 36:26:4 40:22:6 48:23:4 52:26:4 56:31:7"),
  lead=(45,60),acomp=[(45,"x.x.x.x.x.x.x.x.",48,55,.25),(49,"X...............",32,55,3.6)],golpe=61,
  bat=[{H:"x...x...x...x..."},{K:"X.......x.......",S:"g.ggx.g.g.ggx.gg",H:"x.x.x.x.x.x.x.x."},{K:"X..x..x.X..x..x.",S:"x.ggX.g.x.ggX.gg",H:"x.x.x.x.x.x.x.x.",TB:"....x.......x..."}]),
"mambo":dict(bpm=(100,112),key=43,sw=0,kit=0,bajo=(33,"...r..5.....o...","r..5..o...r.5..."),
  A=([(0,m7),(5,m7),(7,d7),(0,m7)],"0:19:2 3:19:1 4:24:2 7:22:1 8:19:4 16:20:2 19:20:1 20:24:2 23:20:1 24:17:4 32:23:2 35:23:1 36:26:2 39:23:1 40:19:4 48:24:2 51:22:1 52:19:2 55:15:1 56:12:5"),
  B=([(8,M7),(7,d7),(8,M7),(7,d7)],"0:24:1 2:24:1 4:27:3 8:24:3 16:23:1 18:23:1 20:26:3 24:23:3 32:27:1 34:27:1 36:31:3 40:27:3 48:26:2 50:23:2 52:19:2 54:17:2 56:14:5"),
  lead=(56,66),acomp=[(0,"x.xx.xx.x.xx.xx.",54,60,.3)],golpe=61,
  bat=[{SH:"x.xxx.xxx.xxx.xx",CL:"......xx......xx"},{SH:"x.xxx.xxx.xxx.xx",CH:"x.......x..x....",CL:"......xx......xx",COW:"x...x...x...x...",K:"x.....x...x....."},{SH:"x.xxx.xxx.xxx.xx",CH:"x..x....x..x....",CL:"......xx......xx",COW:"x.x.x.x.x.x.x.x.",K:"X.....x...x.....",S:"....X..g....X.g."}]),
}
ESTILOS=list(E_)
def _mel(s):return [(int(q[0]),int(q[1]),int(q[2]) if len(q)>2 else 2) for q in (z.split(":") for z in s.split())]
def revisa():
    """avisa si una nota larga o en parte fuerte choca con el acorde"""
    for n,e in E_.items():
        for p in "AB":
            ac,me=e[p]
            for s,x,d in _mel(me):
                r,t=ac[s//16];tn={(r+q)%12 for q in t};c=x%12
                if (s%8==0 or d>=4) and c not in tn and any((c-q)%12==1 for q in tn):print("choque",n,p,s,x)
def pulso(lo,hi,cortes):
    b=None
    for bpm in np.arange(lo,hi+.1,.25):
        T=60/bpm;e=sum(abs((c/T+.5)%1-.5)*T for c in cortes)
        if b is None or e<b[0]:b=(e,bpm)
    return float(b[1]) if cortes else (lo+hi)/2
def pista(estilo,dur,cortes=(),semilla=1,final=None,tono=0):
    e=E_[estilo];r=np.random.default_rng(semilla);bpm=pulso(*e["bpm"],[c for c in cortes if c>1]);st=60/bpm/4;key=e["key"]+tono;ev=[];nb=int(np.ceil(dur/(16*st)))+1
    def t(b,s):return (b*16+s+(e["sw"]*(1 if s%4==2 else .5) if (s%4==2 or s%4==3) and e["sw"]>.2 else e["sw"]*(s%2)))*st
    def n(ch,x,v,a,d):
        if a<dur-.02:ev.append((max(0,a+r.uniform(-.004,.006)),1,ch,int(x),int(np.clip(v+r.integers(-6,7),1,127))));ev.append((a+max(.05,d),0,ch,int(x),0))
    # partes: una nueva cerca de un corte de escena, cada 3-5 compases
    bar=16*st;P=[0];ini=[round(c/bar) for c in cortes]
    while P[-1]<nb:
        op=[b for b in ini if P[-1]+3<=b<=P[-1]+5];P.append(op[0] if op else P[-1]+4)
    fb=int(final/bar) if final else 10**6
    OR=[("A",1,0,0),("A",2,0,1),("B",2,1,1),("A",0,None,0),("B",2,1,0),("A",2,0,1)];OR=OR if semilla%2 else [("A",2,0,0),("B",1,1,1),("A",2,1,0),("B",0,None,1),("A",2,0,1),("B",2,1,0)]
    for i,(a,b) in enumerate(zip(P,P[1:])):
        p,niv,ld,var=OR[i%len(OR)];ac,me=e[p]
        for q in range(a,b):
            if q>=nb:break
            z=q-a;niv_=2 if q>=fb else niv;ro,ty=ac[z%4];nx=ac[(z+1)%4][0]
            # batería
            for ins,pa in e["bat"][niv_].items():
                for s,ch in enumerate(pa):
                    if ch!=".":n(9,O if ch=="O" else ins,{"X":108,"x":84,"g":42,"O":84}[ch]*(.8 if ins in(H,SH,R,TB) else 1),t(q,s),.1)
            if z==0:n(9,X if e["kit"]!=48 else 57,92,t(q,0),1.5)
            if q==b-1 and niv_:
                for s,ins in((12,TH),(13,TH),(14,TM),(15,TL)) if r.random()<.6 else ((12,S),(14,S),(15,S)):n(9,ins,88+s,t(q,s),.1)
            # bajo
            pr,p1,p2=e["bajo"];pa=(p1 if (z+var)%2==0 else p2) if niv_ or e["sw"]>.2 else "r.......5......."
            for s,ch in enumerate(pa):
                if ch in ".-":continue
                x={"r":0,"o":12,"3":ty[1],"5":7 if dim!=ty else 6,"7":10,"a":None}[ch];y=key+ro+x if x is not None else key+nx+(-1 if r.random()<.5 else 1)
                while y>key+14:y-=12
                l=1
                while s+l<16 and pa[s+l] in ".-" and l<(8 if estilo=="trap" else 3):l+=1
                n(1,y-(12 if y-12>=28 and ro>7 else 0),96,t(q,s),l*st*.85)
            # acordes
            for j,(pg,pa,v,ce,du) in enumerate(e["acomp"]):
                if niv_==0 and j>0:continue
                for s,ch in enumerate(pa):
                    if ch==".":continue
                    for k_ in ty:
                        y=key+ro+k_
                        while y<ce-5:y+=12
                        while y>=ce+7:y-=12
                        n(2+j,y,v+(8 if s%8==0 else 0),t(q,s),du*4*st if du<3 else du*4*st)
            # melodía: la frase entera, con respuesta y variaciones
            if ld is not None:
                for s,x,d in _mel(me):
                    if s//16!=z%4:continue
                    y=key+x
                    while y<62:y+=12
                    while y>86:y-=12
                    if z>=4 and r.random()<.25 and d<3:continue
                    n(6+ld,y,92 if s%4==0 else 80,t(q,s%16),d*st*.92)
                    if niv_==2 and var and e["lead"][ld] not in(78,):n(8,y-12 if y-12>54 else y,46,t(q,s%16),d*st*.9)
            if z==0 and i and e["golpe"]:
                for k_ in ty:n(10,key+ro+k_+(12 if key+ro+k_<50 else 0),84,t(q,0),2*st)
    mf=mido.MidiFile(ticks_per_beat=960);tr=mido.MidiTrack();mf.tracks.append(tr);tr.append(mido.MetaMessage("set_tempo",tempo=500000));PG={1:e["bajo"][0],6:e["lead"][0],7:e["lead"][1],8:e["lead"][1],10:e["golpe"],9:e["kit"],**{2+j:a[0] for j,a in enumerate(e["acomp"])}}
    PAN={1:64,2:34,3:96,6:74,7:54,8:104,9:64,10:64};VOL={1:104,2:74,3:66,6:88,7:88,8:56,9:98,10:72};REV={1:5,2:35,3:45,6:50,7:50,8:60,9:18,10:55}
    for ch,pg in PG.items():
        tr.append(mido.Message("program_change",channel=ch,program=pg));[tr.append(mido.Message("control_change",channel=ch,control=c,value=v[ch])) for c,v in((7,VOL),(10,PAN),(91,REV))]
    ev.sort(key=lambda x:(x[0],x[1]));u=0
    for a,on,ch,x,v in ev:
        k=int(round(a*1920));tr.append(mido.Message("note_on" if on else "note_off",channel=ch,note=max(0,min(127,x)),velocity=v,time=max(0,k-u)));u=max(u,k)
    d=tempfile.mkdtemp();mf.save(d+"/a.mid");subprocess.run(["fluidsynth","-ni","-q","-F",d+"/a.wav","-r",str(SR),"-g",".5",SF,d+"/a.mid"],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    y,_=sf.read(d+"/a.wav",always_2d=True);N=int(dur*SR);y=y[:N];y=np.vstack([y,np.zeros((N-len(y),2))]);y/=np.sqrt((y**2).mean())+1e-9;y*=.1;y=np.tanh(y*1.6)/1.6
    return y,bpm
if __name__=="__main__":
    revisa()
    if len(sys.argv)>3:y,b=pista(sys.argv[1],float(sys.argv[2]),[4,8,12,16]);sf.write(sys.argv[3],y,SR);print(b,np.abs(y).max())
