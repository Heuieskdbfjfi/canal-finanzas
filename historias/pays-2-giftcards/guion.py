import json
c=lambda a,b=None:dict(de=a,a=b or a)
G=dict(id="pays-2-giftcards",serie="Who's Paying?",titulo="$222 Million of Coffee Nobody Drank",
descripcion="Some gift card money never gets spent. Companies call the part they expect nobody to use \"breakage\", and they can count it as revenue.\n\nOn screen: Starbucks, fiscal year 2025 (ended Sep 28, 2025). Breakage revenue: $200.4 million in company-operated stores plus $22.0 million in licensed stores. Stored value cards and the loyalty program: $1,751.7 million waiting to be used. The $25 card is an example.\n\nSource:\nStarbucks, Form 10-K, fiscal 2025: https://s203.q4cdn.com/326826266/files/doc_financials/2025/q4/SBUX-9-28-2025-10-K-FINAL.pdf\n\nNot affiliated with Starbucks.\nEducational content. Not financial advice.\nComputer-made animation. The voices in this video are AI-generated (Supertonic 3).",
comentario="You find an old gift card. A: save it for later. B: spend it today.",etiquetas=["money","business","coffee"],
voces=dict(N=5,K=6,D=3),vel=dict(N=1.1,K=1.05,D=1.1),musica=dict(estilo="swing",semilla=5),silencios=[["h",.7,"h",3.3]],
miniatura=dict(dibujo="mini",lineas=["$222M","NO COFFEE"],resalta=0,y=170),
fin=dict(pregunta="You find an old|gift card.",A="Save it for later",B="Spend it today",voz="Comment A or B.",seg=2.6,tras=.3),
lineas=[
 dict(id="a",voz="N",texto="In one year, Starbucks counted two hundred twenty-two million dollars for coffee nobody drank.",sub="In one year, Starbucks counted $222 million for coffee nobody drank.",efectos=[["caja",.5]]+[["pop",1.6+i*.085,.15,700-30*i] for i in range(12)],plano=dict(dibujo="nadie",p={},**c([540,1000,1.0],[540,1000,1.05]))),
 dict(id="b",voz="K",texto="How do you sell nothing?",efectos=[["boing",.3]],plano=dict(dibujo="comosevende",p={},**c([540,1040,1.0],[520,1050,1.08]))),
 dict(id="c",voz="D",texto="Gift cards.",despues=.25,efectos=[["pop",0]],plano=dict(dibujo="regalo",p={},**c([540,1000,1.0],[540,1010,1.06]))),
 dict(id="d",voz="N",texto="You load twenty-five dollars. You spend twenty-one. The last four sit in a drawer.",sub="You load $25. You spend $21. The last $4 sit in a drawer.",despues=.3,efectos=[["caja",.2],["silbido",1.8,.5,.2],["pum",3.6,.6]],plano=dict(dibujo="cuatro",p=dict(t1=1.75,t2=3.05),**c([540,1000,1.0],[540,1010,1.05]))),
 dict(id="e",voz="N",texto="Add up everyone's cards and rewards, and about one point eight billion dollars is just waiting.",sub="Add up everyone's cards and rewards, and about $1.8 billion is just waiting.",efectos=[["papel",0,2.3,.18],["pum",2.4,.4]],plano=dict(dibujo="monton",p={},**c([540,1000,1.0],[540,1010,1.05]))),
 dict(id="f",voz="K",texto="So I'm lending money to a coffee shop?",efectos=[["pop",0]],plano=dict(dibujo="prestamo",p={},**c([540,1010,1.0],[500,1030,1.07]))),
 dict(id="g",voz="D",texto="At zero percent.",sub="At 0%.",despues=.3,efectos=[["caja",.5]],plano=dict(dibujo="prestamo",p=dict(d=1,cara="panic"),**c([540,1000,1.0],[540,1000,1.05]))),
 dict(id="h",voz="N",texto="And the part they expect nobody will ever use has a name: breakage.",despues=.4,efectos=[["mazo",2.95]],plano=dict(dibujo="palabra",p=dict(t0=2.9),**c([540,1000,1.0],[540,1000,1.06]))),
 dict(id="i",voz="K",texto="I have a whole drawer of breakage.",efectos=[["papel",0,.8,.16]],plano=dict(dibujo="cajonN",p={},**c([540,1040,1.0],[540,1050,1.08]))),
 dict(id="j",voz="D",texto="No. You have a drawer full of lattes.",despues=.4,efectos=[["mensaje",1.5]],plano=dict(dibujo="cajonN",p=dict(cara="happy",mx=.6,my=.2),**c([580,1050,1.05],[600,1060,1.12]))),
])
EX={"a": [["monedas", 0.7, 0.6], ["desinfla", 3.6, 0.5]], "b": [["pizzi", 1.0, 0.6]], "c": [["orquesta", 0, 0.6], ["ding", 0.2, 0.5]], "d": [["moneda", 3.5, 0.7], ["portazo", 4.4, 0.6]], "e": [["cuenta", 1.7, 0.5], ["monedas", 2.7, 0.6]], "f": [["susto", 1.35, 0.5]], "g": [["trombon", 0.85, 0.6]], "h": [["redoble", 1.3, 0.45], ["chan", 3.1, 0.6]], "i": [["moneda", 1.45, 0.4]], "j": [["platillo", 1.75, 0.6]]}
[l.setdefault('efectos',[]).extend(EX.get(l['id'],[])) for l in G['lineas']]
json.dump(G,open("guion.json","w"),ensure_ascii=False,indent=1)
