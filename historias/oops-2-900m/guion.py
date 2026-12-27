import json
c=lambda a,b=None:dict(de=a,a=b or a)
G=dict(id="oops-2-900m",serie="Expensive Oops",titulo="The Bank That Sent $900 Million by Mistake",
descripcion="In August 2020, Citibank meant to send a $7.8 million interest payment to Revlon's lenders. It sent about $894 million instead. Some lenders kept about $500 million, and a US judge first said they could. In September 2022, a US appeals court said they could not.\n\nSources:\nCNBC, Sep 8, 2022: https://www.cnbc.com/2022/09/08/citigroup-wins-appeal-over-mistaken-revlon-wire-transfer.html\nInsurance Journal, Sep 12, 2022: https://www.insurancejournal.com/news/national/2022/09/12/684628.htm\nCourthouse News: https://www.courthousenews.com/compassion-for-citibank-after-billion-dollar-payment-blunder-panel-weighs-refund-plea/\n\nEducational content. Not financial or legal advice. Not affiliated with any company mentioned.\nEducational content. Not financial advice.\nComputer-made animation. The voices in this video are AI-generated (Supertonic 3).".replace("Educational content. Not financial or legal advice. Not affiliated with any company mentioned.\n","Not affiliated with any company mentioned.\n"),
comentario="$10,000 lands in your account by mistake. A: vacation. B: call the bank.",etiquetas=["money","banks","history"],
voces=dict(N=5,K=6,D=3),vel=dict(N=1.1,K=1.05,D=1.1),musica=dict(estilo="atraco",semilla=3),silencios=[["a",2.3,"b",.9],["h",1.6,"i",.8]],
miniatura=dict(dibujo="mini",lineas=["$900M","OOPS"],resalta=0,y=170),
fin=dict(pregunta="$10,000 lands in your|account by mistake.",A="Vacation",B="Call the bank",voz="Comment A or B.",seg=2.6,tras=.3),
lineas=[
 dict(id="a",voz="N",texto="A bank wanted to send eight million dollars. It sent almost nine hundred million.",sub="A bank wanted to send $8 million. It sent almost $900 million.",despues=.35,efectos=[["click",1.9],["silbido",2.5,.6,.35],["caja",3.1]],plano=dict(dibujo="envio",p=dict(t0=2.55),**c([540,1000,1.0],[540,1010,1.06]))),
 dict(id="b",voz="K",texto="Rounding error.",despues=.3,plano=dict(dibujo="redondeo",p=dict(mx=[[.8,.5],[1.0,0]]),**c([540,1060,1.0],[540,1070,1.1]))),
 dict(id="c",voz="N",texto="Citibank was paying interest on a loan for the makeup company Revlon. Instead, it paid off the whole loan. Three years early.",sub="Citibank was paying interest on a loan for the makeup company Revlon. Instead, it paid off the whole loan. 3 years early.",efectos=[["papel",.4,1.8,.12],["pum",4.2,.7]],plano=dict(dibujo="prestamo",p=dict(t1=4.2),**c([540,1000,1.0],[540,1010,1.05]))),
 dict(id="d",voz="D",texto="Some lenders sent it back. Others kept about five hundred million.",sub="Some lenders sent it back. Others kept about $500 million.",efectos=[["pop",.3],["silbido",1.6,.6,.25]],plano=dict(dibujo="reparto",p=dict(t1=1.6),**c([540,1000,1.0],[540,1010,1.05]))),
 dict(id="e",voz="K",texto="Finders keepers!",efectos=[["papel",0,.9,.18],["boing",.1]],plano=dict(dibujo="mio",p={},**c([540,1040,1.0],[540,1040,1.1]))),
 dict(id="f",voz="N",texto="They went to court. And the judge said: keep it.",despues=.3,efectos=[["mazo",.2],["mazo",2.35]],plano=dict(dibujo="juicio1",p=dict(t0=1.9),**c([540,1000,1.0],[560,960,1.08]))),
 dict(id="g",voz="K",texto="I love this judge.",efectos=[["pop",0],["pop",.2,.3,560]],plano=dict(dibujo="amo",p={},**c([540,1050,1.0],[540,1060,1.1]))),
 dict(id="h",voz="N",texto="Then, a year and a half later, three more judges looked at it.",efectos=[["pum",.3,.4],["pum",.5,.4],["pum",.7,.5]],despues=.4,plano=dict(dibujo="juicio3",p={},**c([540,1010,1.0],[540,1020,1.08]))),
 dict(id="i",voz="D",texto="Give it back.",despues=.35,efectos=[["mazo",.05],["pum",.05,.8]],plano=dict(dibujo="devuelve",p={},**c([540,1000,1.0],[540,1000,1.05]))),
 dict(id="j",voz="K",texto="So, about that one dollar TV...",sub="So, about that $1 TV...",efectos=[["pop",0]],plano=dict(dibujo="tele",p={},**c([480,1040,1.05],[460,1040,1.12]))),
 dict(id="k",voz="D",texto="Put it down.",despues=.3,efectos=[["boing",.5]],plano=dict(dibujo="tele",p=dict(cara="panic"),**c([620,1080,1.15],[660,1090,1.25]))),
])
EX={"a": [["teclas", 0.2, 1.5], ["sube", 1.45], ["monedas", 3.2, 0.6]], "b": [["pizzi", 0.95]], "c": [["ding", 1.2, 0.4], ["orquesta", 4.2], ["reloj", 5.7, 0.45]], "d": [["cuenta", 1.7, 0.5]], "e": [["chispa", 0.1, 0.6]], "f": [["bien", 2.5, 0.5]], "g": [["arpa", 0.05, 0.6]], "h": [["redoble", 2.2, 0.45]], "i": [["trombon", 0.75, 0.7]], "j": [["crece", 0.1, 0.4]], "k": [["golpe", 0.45], ["platillo", 0.75, 0.6]]}
[l.setdefault('efectos',[]).extend(EX.get(l['id'],[])) for l in G['lineas']]
json.dump(G,open("guion.json","w"),ensure_ascii=False,indent=1)
