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

G=dict(id="nudge-2-coins",serie="The Nudge",titulo="Why Game Coins Never Add Up",
descripcion="The hat costs 1,000 coins. The store sells packs of 800. Why do game coins never add up?\n\nHow we did the math (made-up game, made-up prices): a pack is 800 coins for $7.99 and every hat costs 1,000 coins. Two packs buy one hat and leave 600 coins. The balance only reaches zero after 4 hats and 5 packs: $39.95.\n\nIn March 2025, consumer authorities in the European Union published principles for in-game currencies: show the price in real money, and don't design games in ways that force people to buy more currency than they need. The principles are guidance, not a new law.\n\nSources:\nReed Smith, Mar 27, 2025 (the principles, one by one): https://www.reedsmith.com/articles/qas-on-the-eu-consumer-protection-authorities-joint-guidance-paper/\nDecrypt, Oct 1, 2026 (new EU action on game currencies): https://decrypt.co/379813"+PIE,
comentario="You have 600 coins left over. A: buy one more pack. B: walk away.",etiquetas=["money","gaming","psychology"],
voces=V,vel=VE,musica=dict(estilo="trap",semilla=4),silencios=[["f",.75,"g",0]],
miniatura=dict(dibujo="mini",lineas=["1,000 COINS","PACKS OF 800"],resalta=0,y=210),
fin=dict(pregunta="600 coins|left over. You...",A="Buy one more pack",B="Walk away",voz="Comment A or B.",bucle=1),
lineas=[
 l("a","K","This hat costs a thousand coins. Mine!",P("tienda"),[["silbido",0,.4,.3],["ding",1.2,.5]],"This hat costs 1,000 coins. Mine!",.05),
 l("b","D","They only sell packs of eight hundred.",P("packs"),[["golpe",.1],["golpe",.4],["golpe",.7],["mal",1.7,.4]],"They only sell packs of 800."),
 l("c","K","Then I want two packs.",P("compra"),[["caja",.5],["caja",.95]]),
 l("c2","D","Sixteen dollars, for one hat.",P("compra",(560,1020,1.08),(580,1030,1.13),d=1),[["cuenta",.1,.45]],"$16, for one hat."),
 l("d","D","And now you have six hundred coins left over.",P("sobra"),[["monedas",.9,.6]],"And now you have 600 coins left over."),
 l("e","K","Free money!",P("sobra",(400,1080,1.15),(400,1090,1.25),cerca=1),[["pito_sube",.1,.5]]),
 l("f","D","That's not money. That's bait.",P("cebo"),[["chan",1.0,.6]],None,.35),
 l("g","K","One more pack, one more hat!",P("torre",a=1,b=2),[["caja",.4],["boing",1.1]]),
 l("h","D","Four hundred left.",P("torre",(540,1000,1.0),(540,1010,1.04),a=2,b=2),[["mal",.5,.4]],"400 left."),
 l("i","K","One more pack, one more hat!",P("torre",(540,1000,1.0),(540,1010,1.05),a=2,b=3),[["caja",.4],["boing",1.1]]),
 l("j","D","To reach zero, you need four hats. That's almost forty dollars.",P("cuenta"),[["redoble",.2,.35],["pum",1.75,.6],["caja",3.0]],"To reach zero, you need 4 hats. That's almost $40.",.2),
 l("j2","K","Forty dollars for a hat?",P("cuenta",(540,1010,1.02),(520,1020,1.06),k=1),[["susto",.5,.45]],"$40 for a hat?"),
 l("j3","D","For four hats.",P("cabeza",d=1),[["pop",.3]],"For 4 hats."),
 l("k","K","I have one head!",P("cabeza"),[["pizzi",.8,.6]],None,.25),
 l("l","N","In Europe, regulators told game makers: don't force people to buy coins they don't need.",P("europa"),[["papel",.2,.6,.15],["sello",2.2,.6]],None,.15),
 l("m","K","Good! Ooh. New hat.",P("nuevo"),[["ding",.75,.6],["silbido",.6,.4,.3]]),
])

json.dump(G,open("guion.json","w"),ensure_ascii=False,indent=1)
