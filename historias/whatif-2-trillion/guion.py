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

G=dict(id="whatif-2-trillion",serie="What If",titulo="What If You Had $100 Trillion?",
descripcion="A real $100,000,000,000,000 bill, and it couldn't cover a week of bus fares.\n\nZimbabwe issued the 100 trillion dollar note in January 2009, near the end of one of the worst inflations on record. The currency was dropped a few months later. In June 2015 the central bank offered US$1 for every 250 trillion in cash, so this bill was worth 40 US cents.\n\nThe $129 on screen is one dealer's asking price for one new note on Nov 16, 2026. It is not an official value, prices change, and there are many fakes.\n\nSources:\nFortune, Jun 12, 2015 (bus fares): https://fortune.com/2015/06/12/zimbabwe-hyperinflation/\nSBS News, Jun 13, 2015 (40 US cents): https://www.sbs.com.au/news/article/zimbabwe-backs-100-trillion-note-exchange/eb7eopyoh\nReuters via Lincoln Daily News, Jun 13, 2015 (collectors paid more than the bank): https://archives.lincolndailynews.com/2015/Jun/13/News/news_L.shtml\nPlanet Banknote, 2026 price list: https://learn.planetbanknote.com/zimbabwe-100-trillion-price-index/"+PIE,
comentario="You find a 100 trillion dollar bill in a drawer. A: frame it. B: sell it.",etiquetas=["money","history","inflation"],
voces=V,vel=VE,musica=dict(estilo="bossa",semilla=11),silencios=[["g",.0,"h",.3]],
miniatura=dict(dibujo="mini",lineas=["$100 TRILLION","NO BUS FOR YOU"],resalta=0,y=210),
fin=dict(pregunta="You find one|in a drawer.",A="Frame it",B="Sell it",voz="Comment A or B.",tras=.15,seg=.55),
lineas=[
 l("a","K","I have a hundred trillion dollars!",P("rico"),[["orquesta",0,.5],["confeti",.2,.5]],"I have $100 trillion!",.05),
 l("b","D","That won't pay your bus this week.",P("bus"),[["frenazo",0,.5],["bocina",1.2,.4]]),
 l("c","N","The bill was real. Prices grew so fast, the government kept adding zeros.",P("ceros"),[["sello",.4,.6]]+[["tecla",2.9+i*.12] for i in range(12)],None,.15),
 l("c2","D","Fourteen of them.",P("ceros",(540,960,1.0),(540,960,1.05),n=1),[["cuenta",.1,.45]],"14 of them."),
 l("d","K","So I just need a bigger wallet?",P("cartera"),[["crece",.6,.5]]),
 l("e","D","Later, the central bank offered real dollars for it.",P("ventanilla"),[["papel",.2,.5,.15],["ding",1.2,.5]]),
 l("f","K","Finally! How much?",P("ventanilla",(500,1000,1.03),(490,1000,1.07),ansia=1),[["redoble",.5,.5]]),
 l("g","D","Forty cents.",P("centavos"),[["moneda",.35,.8]],"40 cents.",.5),
 l("h","K","I was a trillionaire for ten seconds.",P("triste"),[["trombon",.5,.55]],"I was a trillionaire for 10 seconds.",.2),
 l("i","D","Don't throw it away. It's a collectible.",P("lupa"),[["rasga",.0,.3],["chispa",1.4,.5]]),
 l("j","N","In late twenty twenty-six, one shop was asking a hundred and twenty-nine dollars.",P("escaparate"),[["caja",2.4]],"In late 2026, one shop was asking $129."),
 l("k","K","So now that it's worthless, it's worth something?",P("museo"),[["susto",1.0,.4]]),
 l("l","D","The money died. The paper got famous.",P("museo",(540,1000,1.0),(580,1020,1.05),fama=1),[["foto",1.2,.7],["foto",1.45,.7],["platillo",1.75,.5]],None,.2),
])

json.dump(G,open("guion.json","w"),ensure_ascii=False,indent=1)
