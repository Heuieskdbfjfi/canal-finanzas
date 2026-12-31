import json
c=lambda a,b=None:dict(de=a,a=b or a)
def P(d,a=(540,1000,1.0),b=(540,1020,1.06),/,**p): return dict(dibujo=d,p=p,**c(list(a),list(b)))
PIE="\n\nEducational content. Not financial advice.\nComputer-made animation. The voices in this video are AI-generated (Supertonic 3)."
V=dict(N=5,K=6,D=3);VE=dict(N=1.1,K=1.05,D=1.1)
def l(i,v,t,pl,ef=(),sub=None,des=None):
    d=dict(id=i,voz=v,texto=t,efectos=[list(e) for e in ef])
    if sub: d["sub"]=sub
    if des is not None: d["despues"]=des
    if isinstance(pl,list): d["planos"]=pl
    elif pl: d["plano"]=pl
    return d

G=dict(id="didwhat-1-dollar",serie="He Did What?",titulo="He Robbed a Bank for $1. Then He Sat Down.",
descripcion="In June 2011, a 59-year-old man in Gastonia, North Carolina (US) handed a bank teller a note asking for one dollar. Then he sat down and waited for the police.\n\nHe had no job, no health insurance and a growth on his chest, and he said he wanted to be treated in prison. He hoped for three years. The charge was larceny from a person, not bank robbery. After about a year in jail he pleaded guilty to misdemeanor larceny and was released with time served. In jail he learned that he did not have the cancer he feared.\n\nSources:\nNPR, Jun 21, 2011 (the note, the wait, the charge): https://www.npr.org/sections/thetwo-way/2011/06/21/137316604/man-says-he-tried-to-rob-bank-of-1-to-get-health-care-in-prison\nABC11 (no insurance, the growth on his chest): https://abc11.com/archive/8203913\nWBTV, Jul 6, 2012 (the plea, the release, no cancer): https://www.wbtv.com/story/18967542/man-who-robbed-bank-for-free-helalthcare-released\n\nThis is a true story, not an idea. The dialogue is made up."+PIE,
comentario="One dollar and a chair. A: a robbery. B: a cry for help.",etiquetas=["money","truestory","history"],
voces=V,vel=VE,musica=dict(estilo="atraco",semilla=21),silencios=[["f",.0,"g",.1],["l",.2,"l",3.2]],
miniatura=dict(dibujo="mini",lineas=["BANK ROBBERY","FOR $1"],resalta=1,y=200),
fin=dict(pregunta="One dollar|and a chair.",A="A robbery",B="A cry for help",voz="Comment A or B.",tras=.15,seg=.55),
lineas=[
 l("a","K","This is a robbery! Give me one dollar!",P("atraco"),[["susto",.05,.5],["pizzi",1.9,.6]],"This is a robbery! Give me $1!",.03),
 l("b","D","One? The pen costs more.",P("boli"),[["pop",.1]],None,.1),
 l("c","N","This really happened. The note said: please only give me one dollar.",P("nota"),[["papel",.2,.6,.15],["ding",3.1,.4]],"This really happened. The note said: please only give me one dollar.",.12),
 l("d","K","Now I'll sit here and wait for the police.",P("silla"),[["golpe",.9,.6],["reloj",1.3,.35]]),
 l("e","D","That's not how robberies work.",P("silla",(700,1010,1.08),(740,1020,1.16),d=1),[["platillo",1.5,.4]],None,.2),
 l("f","N","But he had no job, no health insurance, and a growth on his chest.",P("motivo"),[["pop",.8],["pop",1.7,.35,360],["pop",3.0,.35,300]],None,.1),
 l("g","N","In prison, a doctor would see him.",P("plan"),[["puerta",.4,.6]]),
 l("h","K","I'd like three years, please.",P("plan",(500,1010,1.06),(480,1020,1.12),k=1),[["mensaje",.3]],"I'd like 3 years, please."),
 l("i","D","For one dollar? That's not even bank robbery.",P("cargo"),[["sello",1.9,.7]],"For $1? That's not even bank robbery.",.1),
 l("j","N","The charge was larceny. He spent about a year in jail.",P("celda"),[["portazo",.9,.6]],None,.1),
 l("k","N","And in there, he found out it wasn't cancer.",P("medico"),[["arpa",1.5,.5]],None,.25),
 l("l","D","So the checkup cost one dollar. And one year.",P("cuenta"),[["caja",1.3],["grave",2.0,.5]],"So the checkup cost $1. And 1 year.",.2),
])

json.dump(G,open("guion.json","w"),ensure_ascii=False,indent=1)
