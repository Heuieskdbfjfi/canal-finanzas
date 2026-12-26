import json
c=lambda a,b=None:dict(de=a,a=b or a)
G=dict(id="pick-2-minimum",serie="Pick One",titulo="Same $86 Payment. 7 Years Apart.",
descripcion="Two people owe $3,000 on the same US credit card. Both start by paying $86. One is done in under 5 years. The other needs 12.\n\nHow we did the math: $3,000 at 22.36% a year, no new purchases, no fees. Nickel pays the minimum each month: 1% of the balance plus interest, never less than $35. Dime pays $85.90 every month. Nickel: 147 months and $4,084 in interest. Dime: 57 months and $1,895. Real cards use different formulas.\n\nSources:\nFederal Reserve (US), G.19, Dec 7, 2026 (22.36% on accounts assessed interest, Q3 2026): https://www.federalreserve.gov/releases/g19/current/\nBrookings (minimum payment formula in the US): https://www.brookings.edu/articles/revolving-debts-challenge-to-financial-health-and-one-way-to-help-consumers-pay-it-off\nCapital One (what the minimum payment warning shows): https://www.capitalone.com/credit-cards/calculators/payoff/\n\nEducational content. Not financial advice.\nComputer-made animation. The voices in this video are AI-generated (Supertonic 3).",
comentario="Your minimum payment gets smaller. A: pay less. B: keep paying the same.",etiquetas=["money","creditcard","math"],
voces=dict(N=5,K=6,D=3),vel=dict(N=1.1,K=1.05,D=1.1),musica=dict(semilla=47,raiz=46,bpm=112),silencios=[["g",-.15,"g",1.2]],
miniatura=dict(dibujo="mini",lineas=["$86 vs $86","SAME DEBT"],resalta=0,y=210),
fin=dict(pregunta="Your bill shrinks.|You...",A="Pay less",B="Pay the same",voz="Comment A or B.",seg=2.6,tras=.3),
lineas=[
 dict(id="a",voz="N",texto="Two people owe three thousand dollars on a credit card.",sub="Two people owe $3,000 on a credit card.",efectos=[["silbido",0,.4,.3],["pum",.28,.8]],plano=dict(dibujo="deuda",p={},**c([540,1000,1.0],[540,1010,1.05]))),
 dict(id="b",voz="N",texto="Same card. Same rate. Same first payment: eighty-six dollars.",sub="Same card. Same rate. Same first payment: $86.",efectos=[["pop",.1],["pop",1.0],["caja",2.2]],plano=dict(dibujo="iguales",p={},**c([540,1000,1.0],[540,1010,1.03]))),
 dict(id="c",voz="K",texto="I always pay the minimum. I'm responsible.",efectos=[["papel",0,.5,.15]],plano=dict(dibujo="minimo",p={},**c([540,1020,1.0],[540,1040,1.07]))),
 dict(id="d",voz="D",texto="I just keep paying eighty-six.",sub="I just keep paying $86.",efectos=[["pop",.05+i*.17,.2,400+60*i] for i in range(6)],plano=dict(dibujo="fijo",p={},**c([540,1010,1.0],[540,1020,1.06]))),
 dict(id="e",voz="N",texto="Here's the trap. As the debt shrinks, the minimum shrinks too.",despues=.4,efectos=[["silbido",1.0,2.2,.2]],plano=dict(dibujo="trampa",p=dict(t0=.9),**c([540,1000,1.0],[540,1000,1.04]))),
 dict(id="f",voz="K",texto="Great! It's getting cheaper!",efectos=[["boing",0],["papel",.2,1.0,.14]],plano=dict(dibujo="barato",p={},**c([540,1040,1.0],[540,1050,1.1]))),
 dict(id="g",voz="D",texto="It's getting longer.",despues=.35,efectos=[["pum",.05,.6]],plano=dict(dibujo="largo",p={},**c([540,1080,1.05],[540,1090,1.15]))),
 dict(id="h",voz="N",texto="Dime is done in under five years. Nickel needs twelve.",sub="Dime is done in under 5 years. Nickel needs 12.",despues=.6,efectos=[["teclas",.3,3.2,.14],["caja",1.75],["error",3.75,.12]],plano=dict(dibujo="carrera",p={},**c([540,1010,1.0],[540,1010,1.02]))),
 dict(id="i",voz="K",texto="How much did that cost me?",plano=dict(dibujo="extra",p={},**c([540,1020,1.0],[540,1020,1.03])),efectos=[["silbido",.2,.9,.25]]),
 dict(id="j",voz="D",texto="About twenty-two hundred dollars more, in interest alone.",sub="About $2,200 more, in interest alone.",efectos=[["caja",.4]],plano=dict(dibujo="extra",p=dict(_x=1),**c([540,1020,1.03],[540,1040,1.08]))),
 dict(id="k",voz="N",texto="In the US, there's a warning about it, right on the statement.",efectos=[["mensaje",.9]],plano=dict(dibujo="aviso",p={},**c([540,1000,1.0],[560,1000,1.05]))),
 dict(id="l",voz="K",texto="I thought that was decoration.",despues=.35,efectos=[["boing",.9]],plano=dict(dibujo="aviso",p={},**c([420,1080,1.25],[400,1090,1.35]))),
])
json.dump(G,open("guion.json","w"),ensure_ascii=False,indent=1)
