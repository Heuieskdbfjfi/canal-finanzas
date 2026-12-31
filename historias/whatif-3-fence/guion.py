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

G=dict(id="whatif-3-fence",serie="What If",titulo="They Fixed a Fence and Found Tudor Gold",
descripcion="What if there was gold under your fence? In April 2020, a couple in the New Forest area (Hampshire, England) were working on a garden fence when they found Tudor coins. The hoard ended up at 70 coins, from the 1420s to 1537. Face value at the time: about £26.\n\nIn England, treasure must be reported to the coroner within 14 days. Not reporting it can mean an unlimited fine or up to 3 months in prison. Museums get the first chance to buy it. This time no museum buyer was found, so the owners could sell it. In November 2025 it sold in Zurich for 403,100 Swiss francs, about $504,000. Rules are different in other countries.\n\nSources:\nSmithsonian Magazine, 2025 (the fence, the coins, their old value): https://www.smithsonianmag.com/smart-news/a-family-found-these-rare-tudor-coins-buried-in-their-backyard-now-the-trove-is-heading-to-the-auction-block-180987561/\nJustCollecting, Nov 2025 (70 coins, no museum buyer, sale price): https://news.justcollecting.com/flowerbed-find-of-tudor-coins-the-new-forest-hoard-sells-for-nearly-400000/\nUK government (14 days, penalties): https://www.gov.uk/treasure\nTreasure Act 1996, section 8 (the coroner): https://www.legislation.gov.uk/ukpga/1996/24/section/8"+PIE,
comentario="You find old gold in your garden. A: tell nobody. B: call the coroner.",etiquetas=["money","treasure","history"],
voces=V,vel=VE,musica=dict(estilo="mision",semilla=31),silencios=[["c",.75,"d",.1]],
miniatura=dict(dibujo="mini",lineas=["GOLD UNDER","THE FENCE"],resalta=0,y=200),
fin=dict(pregunta="Gold in your garden.|You...",A="Tell nobody",B="Call the coroner",voz="Comment A or B.",bucle=1),
lineas=[
 l("a","K","Gold! Under the fence! Don't tell anyone!",P("hoyo"),[["monedas",.05,.6],["chispa",.2,.5]],None,.03),
 l("b","D","We have to call the coroner.",P("hoyo",(740,1030,1.08),(770,1040,1.15),d=1),[["telefono",.9,.35]],None,.05),
 l("c","K","Why? Nobody died!",P("nadie"),[["susto",.8,.5]],None,.3),
 l("d","N","In England, buried treasure goes to the coroner. You get fourteen days.",P("ley"),[["sello",2.1,.6],["reloj",2.9,.4]],"In England, buried treasure goes to the coroner. You get 14 days."),
 l("e","K","And if I forget?",P("olvido"),[["silbido",.2,.7,.25]]),
 l("f","D","Up to three months in prison.",P("reja"),[["portazo",.25,.8]],"Up to 3 months in prison."),
 l("g","K","Hello, is this the coroner?",P("llama"),[["teclas",0,.4,.2]],None,.15),
 l("h","N","A real couple reported theirs. Seventy coins, hidden in the time of Henry the Eighth.",P("tudor"),[["monedas",2.3,.6]],"A real couple reported theirs. 70 coins, hidden in the time of Henry VIII."),
 l("i","N","Buried almost five hundred years ago. Back then, worth twenty-six pounds.",P("epoca"),[["vuelo",.1,.4],["moneda",2.9,.6]],"Buried almost 500 years ago. Back then, worth £26."),
 l("j","K","That's it?",P("epoca",(420,1050,1.12),(400,1060,1.2),k=1),[["trombon",.3,.4]],None,.1),
 l("k","N","Museums get the first chance to buy. None did. So the couple sold it, for half a million dollars.",P("subasta"),[["grillos",2.4,.35],["redoble",3.4,.35],["mazo",4.85],["caja",5.05]],"Museums get the first chance to buy. None did. So the couple sold it, for half a million dollars."),
 l("l","D","Our fence isn't broken.",P("valla"),[["pop",0]]),
 l("m","K","It is now.",P("valla",(420,1020,1.06),(400,1030,1.12),k=1),[["golpe",.0,.9],["cristal",.35,.5]]),
])

json.dump(G,open("guion.json","w"),ensure_ascii=False,indent=1)
