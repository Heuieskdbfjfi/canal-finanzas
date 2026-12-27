"""Prepara kit/efectos/*.flac a partir de bibliotecas de dominio público (CC0) y de instrumentos (GeneralUser GS). Solo hace falta una vez."""
import subprocess,json,numpy as np,soundfile as sf,os,glob,mido,sys
O="/home/claude/canal/kit/efectos/";os.makedirs(O,exist_ok=True);A="/tmp/ex/n_fastmotion_sfx/package/sounds/";W="/tmp/ex/nmedia-cut-workbench-sounds-sfx/package/audio/";G="/tmp/ex/ngame-sound-effects/package/public/sounds/"
L=dict(
 corte=[A+f"whooshes/whoosh-{x}.flac" for x in("fast-medium","fast-soft","medium-soft","fast-hard")]+[A+"swishes-and-zips/swish-medium.flac",A+"swishes-and-zips/swish-soft.flac",W+"001-whoosh-fast.wav",W+"008-swish.wav"],
 vuelo=[A+"whooshes/whoosh-medium-medium.flac",A+"whooshes/whoosh-slow-medium.flac",A+"whooshes/whoosh-medium-hard.flac",W+"005-whoosh-slow.wav"],
 pop=[A+f"pops/pop-{x}.flac" for x in("medium-in","small-in","medium-bubble","large-in","small-bubble")]+[G+"opengameart/pop-1.mp3",G+"opengameart/pop-3.mp3"],
 caja=[A+"money/money-register.flac",W+"100-cash-register.wav",W+"101-cash-register.wav",W+"102-cash-register.wav"],
 monedas=[A+"money/money-coins-pour.flac",W+"107-coins-pour.wav",A+"money/money-coin-stack.flac"],moneda=[A+"money/money-coin-drop.flac",A+"money/money-coin-spin.flac",W+"103-coin.wav",W+"104-coin.wav"],billetes=[A+"money/money-notes.flac"],
 pum=[A+f"impacts/impact-{x}.flac" for x in("deep-hard","heavy-hard","heavy-firm","deep-firm")]+[W+"020-hit-low.wav",W+"021-hit-low.wav"],
 bum=[A+f"cinematic-hits/cinematic-{x}.flac" for x in("drum-big","slam-big","drum-massive")]+[A+"booms-and-bass/boom-hit-strong.flac"],grave=[A+"booms-and-bass/bass-sub-drop-medium.flac",A+"booms-and-bass/bass-808-medium.flac"],
 golpe=[A+f"impacts/impact-{x}.flac" for x in("light-firm","medium-firm","light-hard")]+[W+"099-bonk.wav",W+"098-bonk.wav"],sello=[W+"029-stamp.wav",W+"030-stamp.wav"],
 boing=[W+"087-boing.wav",W+"088-boing.wav",W+"089-boing.wav",W+"090-boing.wav",G+"opengameart/spring-1.mp3",G+"opengameart/spring-3.mp3"],
 pito_sube=[W+"091-slide-whistle.wav",W+"093-slide-whistle.wav"],pito_baja=[W+"092-slide-whistle.wav",W+"094-slide-whistle.wav"],
 mal=[W+"045-wrong.wav",W+"046-wrong.wav",W+"047-wrong.wav",A+"notifications/notification-failure-wobble.flac",A+"digital/digital-denied.flac"],bien=[W+"041-correct.wav",W+"043-correct.wav",A+"notifications/notification-success-ding-ding.flac",A+"notifications/notification-success-sparkle.flac"],ding=[W+"036-ding.wav",A+"tones/tone-ding-high.flac",W+"038-ding.wav"],
 teclas=[A+"keyboard/keyboard-typing-quick-medium.flac",A+"keyboard/keyboard-typing-quick-long.flac",A+"keyboard/keyboard-typing-steady-medium.flac"],tecla=[A+"keyboard/keyboard-return-firm.flac",A+"keyboard/keyboard-letter-firm.flac"],click=[A+"interface/click-mouse-firm.flac",A+"interface/click-button-firm.flac",A+"interface/click-button-medium.flac"],
 papel=[A+"everyday-props/props-page-turn.flac",A+"foley/foley-paper-slide.flac",W+"013-page-turn.wav",W+"015-page-turn.wav"],rasga=[W+"163-paper-tear.wav",W+"164-paper-tear.wav"],
 mazo=[G+"freesound/gavel-1.mp3"],puerta=[W+"158-knock.wav",W+"159-knock.wav"],portazo=[W+"150-door-close.wav",W+"152-door-close.wav"],
 mensaje=[A+"notifications/notification-message-in-clear.flac",W+"062-message.wav",W+"063-message.wav"],telefono=[A+"phone/phone-ring-classic.flac"],movil=[A+"phone/phone-vibrate-table.flac"],
 sube=[A+"risers-and-fallers/riser-1s-strong.flac",A+"risers-and-fallers/riser-2s-soft.flac",A+"reverse-whooshes/reverse-whoosh-medium-strong.flac"],cae=[A+"risers-and-fallers/faller-1s-strong.flac",W+"116-fall-tone.wav",W+"118-fall-tone.wav"],
 chispa=[A+"shimmers/shimmer-medium-sparkle.flac",A+"shimmers/shimmer-short-bright.flac",W+"144-sparkle.wav"],confeti=[A+"celebration/celebration-popper.flac",A+"celebration/celebration-confetti.flac"],aplauso=[A+"celebration/celebration-applause-small.flac",A+"celebration/celebration-applause-big.flac"],
 cuenta=[A+"data/data-countup-short.flac",A+"data/data-countup-medium.flac",W+"110-counter.wav"],baja_cuenta=[A+"data/data-decrease-short.flac",A+"data/data-decrease-medium.flac"],reloj=[A+"time/time-clock-fast.flac",A+"time/time-clock.flac"],alarma=[A+"time/time-alarm.flac"],
 cristal=[W+"031-glass-break.wav",W+"032-glass-break.wav"],frenazo=[W+"174-tire-screech.wav"],explota=[W+"034-explosion.wav"],foto=[W+"081-camera-shutter.wav"],desinfla=[A+"shape-changes/transform-deflate.flac",A+"notifications/notification-failure-deflate.flac"],crece=[A+"shape-changes/transform-inflate.flac",A+"shape-changes/transform-grow.flac"],aparece=[A+"appear-and-vanish/appear-poof.flac",A+"appear-and-vanish/appear-burst.flac"],
 grillos=[G+"opengameart/crickets-1.mp3",G+"opengameart/crickets-2.mp3"],susto=[G+"freesound/gasp-1.mp3",G+"freesound/gasp-2.mp3"],redoble=[G+"opengameart/drumroll-1.mp3"],sirena=[G+"opengameart/siren-1.mp3"],oveja=[G+"opengameart/sheep-1.mp3"],gente=[G+"opengameart/crowd-1.mp3"],bocina=[G+"opengameart/bicycle_horn-1.mp3"],risa=[G+"opengameart/laugh-1.mp3"],aspirador=[A+"mechanical/mechanical-switch-heavy.flac"],pasos=[W+"153-footsteps.wav",W+"155-footsteps.wav"],bofeton=[G+"opengameart/slap-1.mp3"],lee=[A+"digital/digital-glitch-clear.flac"])
MX=dict(aplauso=3,gente=3,sirena=2.5,grillos=2.4,telefono=2.2,alarma=1.8,reloj=3,teclas=2.5,redoble=2.2,pasos=2,risa=2)
sr=48000;IX={};falta=[]
REC=dict(golpe=.8,moneda=.8,papel=.6,boing=1.1,mazo=.95,caja=1.2,portazo=.6,puerta=.5,monedas=1.2,teclas=2.5,pito_sube=.9,pito_baja=1.2,cae=.8,grillos=2.4)   # empieza en el primer golpe y no pasa de estos segundos
def guarda(n,k,x):
    if n in REC:
        e=np.sqrt(np.convolve(x**2,np.ones(480)/480,'same'));i=int(np.argmax(e>.22*e.max()));x=x[max(0,i-300):].copy();x[:200]*=np.linspace(0,1,200)
    x=x-x.mean();i=np.where(np.abs(x)>.004*np.abs(x).max())[0];x=x[i[0]:i[-1]+1];d=REC.get(n,MX.get(n,2.6));f=int(.12*sr)
    if len(x)>d*sr:x=x[:int(d*sr)].copy();x[-f*2:]*=np.linspace(1,0,f*2)
    e=np.sqrt(np.convolve(x**2,np.ones(960)/960,"same"));x=x*min(.22/e.max(),.95/np.abs(x).max());sf.write(f"{O}{n}_{k}.flac",x,sr);IX[n].append([round(float(np.argmax(e)/sr),3),round(len(x)/sr,2)])
for n,F in L.items():
    IX[n]=[]
    for f in F:
        if not os.path.exists(f):falta.append(f);continue
        p=subprocess.run(["ffmpeg","-loglevel","error","-i",f,"-ac","1","-ar",str(sr),"-f","f32le","-"],capture_output=True).stdout;guarda(n,len(IX[n]),np.frombuffer(p,np.float32).astype(float))
# golpes musicales de comedia
def toca(ev,pr,d):
    mf=mido.MidiFile(ticks_per_beat=960);t=mido.MidiTrack();mf.tracks.append(t)
    for c,p in pr.items():t.append(mido.Message("program_change",channel=c,program=p))
    q=[]
    for a,c,no,du,v,*b in ev:
        q+=[(a,mido.Message("note_on",channel=c,note=no,velocity=v)),(a+du,mido.Message("note_off",channel=c,note=no))]
        if b:q+=[(a+du*i/20,mido.Message("pitchwheel",channel=c,pitch=int(max(-8191,min(8191,b[0]*4096*i/20))))) for i in range(21)]+[(a+du+.02,mido.Message("pitchwheel",channel=c,pitch=0))]
    u=0
    for a,x in sorted(q,key=lambda z:z[0]):k=int(a*1920);t.append(x.copy(time=max(0,k-u)));u=max(u,k)
    mf.save("/tmp/ex/s.mid");subprocess.run(["fluidsynth","-ni","-q","-F","/tmp/ex/s.wav","-r",str(sr),"-g",".6","/home/claude/canal/voces/sf/GeneralUser-GS.sf2","/tmp/ex/s.mid"],stdout=subprocess.DEVNULL);x,_=sf.read("/tmp/ex/s.wav");return x.mean(1)[:int(d*sr)]
def mus(n,*F):IX[n]=[];[guarda(n,i,toca(*f)) for i,f in enumerate(F)]
mus("trombon",([(0,0,58,.3,100),(.34,0,57,.3,100),(.68,0,56,.3,100),(1.02,0,55,1.1,110,-1.2)],{0:57},2.4),([(0,0,63,.22,100),(.25,0,62,.22,100),(.5,0,61,.9,110,-1.5)],{0:59},1.7))
mus("platillo",([(0,9,38,.1,105),(.14,9,45,.1,105),(.32,9,36,.1,110),(.32,9,49,1,105)],{9:0},1.5),([(0,9,38,.1,95),(.12,9,38,.1,105),(.3,9,43,.1,110),(.3,9,55,1,110)],{9:0},1.4))
mus("arpa",([(i*.035,0,[60,62,64,67,69][i%5]+12*(i//5),.6,70+i*2) for i in range(16)],{0:46},1.6),([(i*.035,0,[60,62,64,67,69][(15-i)%5]+12*((15-i)//5),.6,95-i) for i in range(16)],{0:46},1.6))
mus("orquesta",([(0,0,n_,.5,115) for n_ in(48,51,55,60)],{0:55},1.2),([(0,0,n_,.5,115) for n_ in(43,48,50,55)],{0:55},1.2))
mus("metales",([(0,0,n_,.14,115) for n_ in(58,62,65,70)]+[(.2,0,n_,.7,120) for n_ in(60,64,67,72)],{0:61},1.3),([(0,0,n_,.6,120,-1.5) for n_ in(58,62,65)],{0:61},1.0))
mus("pizzi",([(i*.13,0,x,.2,100) for i,x in enumerate((60,63,66))]+[(.52,0,48,.3,115)],{0:45},1.1),([(0,0,55,.15,95),(.13,0,54,.2,105)],{0:45},.6))
mus("chan",([(0,0,n_,.25,115) for n_ in(48,54,60)]+[(.35,0,n_,.25,115) for n_ in(48,54,60)]+[(.75,0,n_,1.1,125) for n_ in(45,51,57)],{0:48},2.2))
json.dump(IX,open(O+"indice.json","w"));print(len(IX),sum(map(len,IX.values())),"faltan",falta)
