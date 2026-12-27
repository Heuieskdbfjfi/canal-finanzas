import json
c=lambda a,b=None:dict(de=a,a=b or a)
G=dict(id="pick-1-1000",serie="Pick One",titulo="$1,000 Now or $100 a Month?",
descripcion="A: $1,000 today. B: $100 a month for one year ($1,200 in total). Which one is worth more?\n\nHow we did the math: 12 monthly payments of $100, the first one a month from now, are worth exactly $1,000 today at about 35% a year (2.92% a month). Below that rate, B is worth more on paper. Taxes and inflation are left out.\n\nSource:\nFederal Reserve (US), G.19 Consumer Credit, Dec 7, 2026. Credit card accounts assessed interest, Q3 2026: 22.36%. https://www.federalreserve.gov/releases/g19/current/\n\nEducational content. Not financial advice.\nComputer-made animation. The voices in this video are AI-generated (Supertonic 3).",
comentario="A: $1,000 today. B: $100 a month for a year. Which one, and why?",etiquetas=["money","math","finance"],
voces=dict(N=5,K=6,D=3),vel=dict(N=1.1,K=1.05,D=1.1),musica=dict(estilo="disco",semilla=2),silencios=[["h",2.2,"i",.6]],
miniatura=dict(dibujo="mini",lineas=["$1,000 OR","$100 x 12"],resalta=1,y=250),
fin=dict(pregunta="So, final answer?",A="$1,000 today",B="$100 a month",voz="Comment A or B.",seg=2.6,tras=.3),
lineas=[
 dict(id="a",voz="N",texto="One thousand dollars today. Or, one hundred a month, for a year. Pick one.",sub="$1,000 today. Or $100 a month, for a year. Pick one.",efectos=[["pum",.05,.5],["pop",1.6],["caja",3.6]],plano=dict(dibujo="puertas",p=dict(tb=1.5),**c([540,1010,1.0],[540,1030,1.07]))),
 dict(id="b",voz="K",texto="A! Cash. Now. Next question.",efectos=[["papel",0,1.6,.16],["boing",.2]],plano=dict(dibujo="cogeA",p={},**c([540,1030,1.05],[540,1050,1.18]))),
 dict(id="c",voz="D",texto="B pays twelve hundred. That's two hundred more, for waiting.",sub="B pays $1,200. That's $200 more, for waiting.",efectos=[["pop",.2+i*.12,.15,360+30*i] for i in range(12)]+[["caja",1.7]],plano=dict(dibujo="cuentaB",p=dict(t0=.2,paso=.12),**c([540,1000,1.0],[540,1010,1.05]))),
 dict(id="d",voz="K",texto="But I can make my thousand grow.",sub="But I can make my $1,000 grow.",efectos=[["pop",0]],plano=dict(dibujo="corte",p=dict(cerca=1),**c([540,1040,1.05],[540,1050,1.12]))),
 dict(id="e",voz="D",texto="Sure. By about thirty-five percent a year. That's what it takes to match B.",sub="Sure. By about 35% a year. That's what it takes to match B.",efectos=[["silbido",.7,.9,.25],["pum",1.75,.45]],plano=dict(dibujo="corte",p=dict(t0=.7,cara="panic"),**c([540,1000,1.0],[540,1000,1.06]))),
 dict(id="f",voz="N",texto="Even the average American credit card with debt on it charges about twenty-two.",sub="Even the average US credit card with debt on it charges about 22%.",efectos=[["pop",.35],["pop",.85]],plano=dict(dibujo="tarjeta",p={},**c([540,990,1.0],[540,1000,1.05]))),
 dict(id="g",voz="K",texto="So B wins. Fine.",despues=.3,efectos=[["boing",.5]],plano=dict(dibujo="tarjeta",p=dict(cerca=1,cara="flat"),**c([400,1140,1.25],[380,1150,1.35]))),
 dict(id="h",voz="N",texto="On paper. But what if the payments stop, after month six?",sub="On paper. But what if the payments stop after month 6?",efectos=[["silbido",2.6,.7,.35]],despues=.5,plano=dict(dibujo="huye",p=dict(mes=6,corre=2.6),**c([540,1010,1.0],[540,1010,1.05]))),
 dict(id="i",voz="D",texto="B needs ten payments just to catch up with A.",sub="B needs 10 payments just to catch up with A.",efectos=[["pop",.1+i*.2,.15,360+30*i] for i in range(10)]+[["caja",2.1]],plano=dict(dibujo="empate",p=dict(vel=5),**c([540,1000,1.0],[540,1000,1.04]))),
 dict(id="j",voz="N",texto="So the real question isn't the math. It's how much you trust whoever is paying.",sub="So the real question isn't the math. It's how much you trust whoever is paying.",efectos=[["pop",1.8]],plano=dict(dibujo="puertas",p=dict(tb=-9),**c([540,1000,1.05],[640,1010,1.2]))),
])
EX={"a": [["caja", 0.5, 0.6], ["redoble", 2.7, 0.35]], "b": [["billetes", 0.1, 0.6], ["portazo", 1.6, 0.5]], "c": [["bien", 1.9, 0.5]], "d": [["crece", 0.6, 0.5]], "e": [["cuenta", 0.9, 0.5], ["susto", 3.4, 0.4]], "f": [["ding", 1.4, 0.35]], "g": [["desinfla", 0.9, 0.6]], "h": [["reloj", 1.0, 0.4], ["orquesta", 2.75, 0.7], ["cristal", 2.75, 0.5]], "i": [["bien", 2.0, 0.4]], "j": [["chan", 2.6, 0.5]]}
[l.setdefault('efectos',[]).extend(EX.get(l['id'],[])) for l in G['lineas']]
json.dump(G,open("guion.json","w"),ensure_ascii=False,indent=1)
