import json
c=lambda a,b=None:dict(de=a,a=b or a)
G=dict(id="pays-1-costco",serie="Who's Paying?",titulo="How Costco Survives a $1.50 Hot Dog",
descripcion="Costco (US) has sold its hot dog and soda combo for $1.50 since 1985. So where does the money come from?\n\nOn screen: fiscal year 2026 (52 weeks ended August 30, 2026). \"Kept\" is net sales minus merchandise costs and operating expenses, before membership fees.\n\nSources:\nCostco fiscal 2026 results: https://finviz.com/news/395411/costco-wholesale-corporation-reports-fourth-quarter-and-fiscal-year-2026-operating-results\nThe Spokesman-Review, Mar 19, 2026 (245 million combos in fiscal 2025): https://www.spokesman.com/stories/2026/mar/19/will-costcos-famous-hot-dog-combo-stay-at-150-ceo-/\nFortune, Jul 4, 2026 ($1.50 since 1985): https://fortune.com/article/costco-hotdog-price-always-1-50-ceo-says/\nMoney ($65 membership): https://money.com/costco-prices-unchanged-for-years/\n\nEducational content. Not financial advice. Not affiliated with Costco.\nComputer-made animation. The voices in this video are AI-generated (Supertonic 3).",
comentario="Would you pay $65 a year just to shop? A: take my money. B: no way.",etiquetas=["money","business","costco"],
voces=dict(N=5,K=6,D=3),vel=dict(N=1.1,K=1.05,D=1.1),musica=dict(semilla=11,raiz=45,bpm=124),silencios=[["e",.9,"f",.5]],
miniatura=dict(dibujo="mini",lineas=["$1.50","FOREVER?"],resalta=0,y=170),
fin=dict(pregunta="$65 a year|just to shop?",A="Take my money",B="No way",voz="Comment A or B.",seg=2.6,tras=.3),
lineas=[
 dict(id="a",voz="N",texto="This hot dog has cost one dollar fifty since nineteen eighty-five.",efectos=[["silbido",0],["caja",.65],["teclas",2.0,1.0,.18]],sub="This hot dog has cost $1.50 since 1985.",plano=dict(dibujo="perrito",p=dict(precio=.7,anio=1.9),**c([540,960,1.0],[540,940,1.08]))),
 dict(id="b",voz="K",texto="They must be terrible at math.",efectos=[["pop",0]],despues=.15,plano=dict(dibujo="tonto",p={},**c([430,1080,1.1],[430,1080,1.2]))),
 dict(id="c",voz="D",texto="They sold two hundred forty-five million of them in one year.",sub="They sold 245 million of them in one year.",efectos=[["silbido",0,.6,.25]]+[["pop",.5+i*.17,.16,380+40*(i%5)] for i in range(12)],plano=dict(dibujo="lluvia",p={},**c([540,1000,1.0],[540,1040,1.1]))),
 dict(id="d",voz="N",texto="Take a hundred dollars of sales at Costco. Eighty-nine pays for the stuff. Nine runs the stores. They keep less than two.",sub="Take $100 of sales at Costco. $89 pays for the stuff. $9 runs the stores. They keep less than $2.",efectos=[["pum",1.95,.45],["pop",4.5],["pop",5.65,.3,700]],plano=dict(dibujo="cien",p=dict(ks=[1.9,4.45,5.6]),**c([540,980,1.0],[560,1000,1.06]))),
 dict(id="e",voz="K",texto="Two bucks? How are they still open?",sub="$2? How are they still open?",efectos=[["boing",0]],despues=.35,plano=dict(dibujo="cien",p=dict(cerca=1),**c([540,1040,1.05],[540,1060,1.14]))),
 dict(id="f",voz="D",texto="Check your wallet.",efectos=[["papel",.8,.5,.18],["caja",1.0]],despues=.3,plano=dict(dibujo="cartera",p=dict(sale=[[.9,0],[1.3,1]]),**c([540,1040,1.0],[560,1000,1.1]))),
 dict(id="g",voz="N",texto="Members paid five point nine billion dollars in one year. Not for food. For permission to walk in.",sub="Members paid $5.9 billion in one year. Not for food. For permission to walk in.",efectos=[["silbido",0],["caja",1.6],["error",3.0,.1],["mensaje",4.6]],plano=dict(dibujo="puerta",p=dict(abre=[[4.6,0],[5.1,1]]),**c([540,960,1.0],[540,1000,1.06]))),
 dict(id="h",voz="D",texto="That equals about half of the company's operating profit.",efectos=[["pum",1.2,.5]],plano=dict(dibujo="mitad",p={},**c([540,980,1.0],[560,1020,1.06]))),
 dict(id="h2",voz="D",texto="The hot dog just keeps you coming back.",efectos=[["pop",0]],despues=.3,plano=dict(dibujo="lluvia",p={},**c([540,1060,1.25],[540,1100,1.4]))),
 dict(id="i",voz="K",texto="So I pay them, to let me pay them?",sub="So I pay them to let me pay them?",despues=.25,plano=dict(dibujo="kayak",p=dict(cara="mad"),**c([430,1100,1.15],[400,1120,1.25]))),
 dict(id="j",voz="D",texto="And you came for a hot dog, and left with a kayak.",sub="And you came for a hot dog and left with a kayak.",efectos=[["boing",1.4]],despues=.35,plano=dict(dibujo="kayak",p=dict(cara="happy"),**c([540,980,1.0],[540,1000,1.05]))),
])
json.dump(G,open("guion.json","w"),ensure_ascii=False,indent=1)
