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

G=dict(id="didwhat-3-880",serie="He Did What?",titulo="The Worst Fake Dollar Ever Worked for 10 Years",
descripcion="New York, 1938 to 1948. A retired building superintendent passed fake one-dollar bills so bad that one version spelled the president's name \"Wahsington\". The US Secret Service hunted him for about ten years. His case file was number 880, so they called him Mister 880.\n\nHe passed only a few dollars a week. After a fire, firefighters threw his junk out of a window, and some boys found his printing plates in a vacant lot. He was sentenced to a year and a day, with parole possible after four months, and fined one dollar. In 1950 Hollywood made a film about him.\n\nSources:\nSnopes (the typo, the ten years, the fire, the sentence), with material from The New Yorker, 1949: https://www.snopes.com/fact-check/mister-880/\nThe Hustle (15 dollars a week, the $1 fine): https://thehustle.co/worst-counterfeiter-in-history-mr-880\n\nCounterfeiting money is a serious crime. The dialogue is made up."+PIE,
comentario="Someone hands you a dollar. A: straight into the pocket. B: I read it first.",etiquetas=["money","truestory","history"],
voces=V,vel=VE,musica=dict(estilo="swing",semilla=27),silencios=[["l",.9,"m",.1]],
miniatura=dict(dibujo="mini",lineas=["WAHSINGTON?","IT WORKED"],resalta=0,y=200),
fin=dict(pregunta="Do you read|your dollar bills?",A="Never",B="Every time",voz="Comment A or B.",tras=.15,seg=.55),
lineas=[
 l("a","K","Look! I made a dollar!",P("billete1"),[["orquesta",.1,.5]],None,.03),
 l("b","D","You spelled Washington wrong.",P("billete1",(560,900,1.12),(560,880,1.22),d=1),[["mal",.7,.5]],None,.1),
 l("c","K","Who reads a dollar?",P("tienda"),[["pop",.1],["caja",.8]]),
 l("d","N","For ten years, almost nobody did. New York shops kept taking them.",P("calle"),[["cuenta",.2,.4],["caja",2.3]],"For 10 years, almost nobody did. New York shops kept taking them.",.1),
 l("e","N","The Secret Service gave the mystery man a file number. Eight eighty.",P("archivo"),[["teclas",.8,1.0,.2],["sello",3.2,.7]],"The Secret Service gave the mystery man a file number: 880."),
 l("f","D","They must think you're a mastermind.",P("mapa"),[["pizzi",.8,.5]]),
 l("g","K","I make fifteen dollars a week!",P("cocina"),[["moneda",.7,.6]],"I make $15 a week!",.15),
 l("h","N","Then, a fire. The firefighters threw his junk out of the window.",P("fuego"),[["sirena",.3,.35],["cristal",2.6,.6],["cae",2.8,.5]]),
 l("i","N","And some kids found the printing plates.",P("nieve"),[["bien",1.3,.5]],None,.05),
 l("j","K","Those are mine! I mean... no.",P("nieve",(420,1010,1.06),(400,1020,1.12),k=1),[["susto",.7,.5]],None,.15),
 l("k","N","The judge gave him a year and a day. Plus a fine.",P("juez"),[["mazo",.7]]),
 l("l","D","One dollar.",P("juez",(620,950,1.08),(640,940,1.16),d=1),[["caja",.3]],"$1.",.3),
 l("m","K","Do you take these?",P("paga"),[["platillo",.95,.6]],None,.1),
])

json.dump(G,open("guion.json","w"),ensure_ascii=False,indent=1)
