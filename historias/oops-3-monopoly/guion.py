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

G=dict(id="oops-3-monopoly",serie="Expensive Oops",titulo="The Guard Who Stole the Winning Tickets",
descripcion="For years, many of the biggest prizes in the McDonald's Monopoly game (US) did not go to random customers. The head of security at the company that ran the game was stealing the winning pieces.\n\nHe opened the sealed packets in airport bathrooms, where the auditor couldn't follow, and closed them again with seals a supplier had sent him by mistake. He was arrested in August 2001. The scheme took more than $24 million in cash and prizes and more than 50 people were convicted. He was sentenced to 37 months in prison and ordered to pay more than $12.5 million back. McDonald's helped the FBI with the investigation.\n\nSources:\nCNBC, Feb 7, 2020: https://www.cnbc.com/2020/02/07/how-mcmillions-scam-rigged-the-mcdonalds-monopoly-game.html\nUS Department of Justice, Aug 21, 2001 (the arrests): https://www.justice.gov/archive/opa/pr/2001/August/422ag.htm\nAOL (the tip to the FBI in 2000): https://www.aol.com/mcdonalds-monopoly-game-smash-hit-195448383.html\n\nNot affiliated with any company mentioned."+PIE,
comentario="You find a winning ticket that isn't yours. A: keep quiet. B: give it back.",etiquetas=["money","truecrime","history"],
voces=V,vel=VE,musica=dict(estilo="mision",semilla=5),silencios=[["e",1.2,"f",.2]],
miniatura=dict(dibujo="mini",lineas=["$24 MILLION","INSIDE JOB"],resalta=0,y=200),
fin=dict(pregunta="A winning ticket|that isn't yours?",A="Keep quiet",B="Give it back",voz="Comment A or B.",bucle=1),
lineas=[
 l("a","N","The man guarding the winning tickets was stealing them.",P("caja"),[["silbido",0,.4,.3],["chan",1.6,.5]],None,.05),
 l("b","K","I'm keeping them safe!",P("caja",(500,1010,1.03),(480,1020,1.08),b=1),[["pop",0]]),
 l("c","D","In your pocket?",P("bolsillo"),[["pizzi",.5,.6]],None,.2),
 l("d","N","This was the McDonald's Monopoly game. Peel a sticker, win up to a million dollars.",P("pegatina"),[["rasga",1.9,.45],["caja",3.6]],"This was the McDonald's Monopoly game. Peel a sticker, win up to $1 million.",.15),
 l("e","N","An auditor watched the case. Everywhere, except here.",P("aeropuerto"),[["pasos",.3,.6],["pasos",.8,.6],["pasos",1.3,.6],["portazo",2.3,.6]],None,.35),
 l("f","K","I'll be right back.",P("bano"),[["puerta",.7,.8]]),
 l("g","N","Inside, he swapped the winners for losers, and sealed the packet again.",P("cambiazo"),[["papel",.9,.8,.2],["sello",2.8,.7]],"Inside, he swapped the winners for losers and sealed the packet again."),
 l("h","D","Where did you get the seals?",P("sellos"),[["pop",0]]),
 l("i","K","They mailed them to me. By mistake!",P("sellos",(530,1000,1.0),(520,1010,1.04),abre=1),[["mensaje",.2],["susto",1.2,.4]],None,.2),
 l("j","N","Friends of friends kept winning. More than twenty-four million dollars in prizes.",P("ganadores"),[["bien",.5,.5],["bien",1.1,.5],["confeti",1.6,.5],["caja",3.1]],"Friends of friends kept winning. More than $24 million in prizes."),
 l("k","N","Until somebody called the FBI. More than fifty people were convicted.",P("fbi"),[["telefono",.1,.35],["sirena",1.0,.3],["mazo",2.9]],"Until somebody called the FBI. More than 50 people were convicted.",.2),
 l("m","D","So who guards the tickets now?",P("vacante"),[["pop",0]]),
 l("n","K","I'm available!",P("vacante",(540,1000,1.0),(530,1010,1.05),b=1),[["platillo",.75,.5]]),
])

json.dump(G,open("guion.json","w"),ensure_ascii=False,indent=1)
