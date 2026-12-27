import json
c=lambda a,b=None:dict(de=a,a=b or a)
G=dict(id="nudge-1-dress",serie="The Nudge",titulo="They Raised the Price. Sales Went Up.",
descripcion="A US clothing catalog sold the same dress at different prices. Going from $34 to $39 raised demand by a third. Two researchers, from Northwestern and MIT, ran the test.\n\nThe authors say price endings in 9 work as a cue, and that the effect is weaker next to a \"Sale\" sign. It was one retailer, so results elsewhere can be different.\n\nSources:\nAnderson & Simester, Harvard Business Review, Sep 2003 (summary): https://pubmed.ncbi.nlm.nih.gov/12964397/\nAnderson & Simester, Quantitative Marketing and Economics, 2003: https://link.springer.com/content/pdf/10.1023/A:1023581927405.pdf\n\nEducational content. Not financial advice.\nComputer-made animation. The voices in this video are AI-generated (Supertonic 3).",
comentario="Which one feels cheaper? A: $20. B: $19.99. Be honest.",etiquetas=["money","shopping","psychology"],
voces=dict(N=5,K=6,D=3),vel=dict(N=1.1,K=1.05,D=1.1),musica=dict(estilo="bossa",semilla=7),silencios=[["f",0,"f",2.4],["j",1.3,"k",.4]],
miniatura=dict(dibujo="mini",lineas=["PRICE UP","SALES UP"],resalta=1,y=150),
fin=dict(pregunta="Be honest.|Which feels cheaper?",A="$20",B="$19.99",voz="Comment A or B.",seg=2.6,tras=.3),
lineas=[
 dict(id="a",voz="N",texto="A store raised the price of a dress, and more people bought it.",efectos=[["silbido",.7,.5,.28]]+[["pop",1.75+i*.13,.2,380+40*i] for i in range(8)],plano=dict(dibujo="sube",p={},**c([540,1000,1.0],[540,1010,1.05]))),
 dict(id="b",voz="K",texto="That is not how math works.",efectos=[["tecla",.3],["tecla",.7]],plano=dict(dibujo="mate",p={},**c([540,1020,1.0],[540,1030,1.07]))),
 dict(id="c",voz="N",texto="It was a real test, in an American catalog. Same dress. Thirty-four dollars, or thirty-nine.",sub="It was a real test, in an American catalog. Same dress. $34, or $39.",efectos=[["papel",0,.7,.16],["pop",3.3],["pop",4.6]],plano=dict(dibujo="catalogo",p=dict(t1=3.3,t2=4.5),**c([540,1000,1.0],[540,1000,1.04]))),
 dict(id="d",voz="D",texto="At thirty-nine, demand went up by a third.",sub="At $39, demand went up by a third.",efectos=[["silbido",.6,.8,.22],["caja",1.45]],plano=dict(dibujo="tercio",p={},**c([540,1010,1.0],[540,1020,1.05]))),
 dict(id="e",voz="K",texto="So charge forty-four! We'll be rich!",sub="So charge $44! We'll be rich!",efectos=[["boing",.2],["caja",1.2]],plano=dict(dibujo="codicia",p={},**c([540,1010,1.0],[540,1020,1.08]))),
 dict(id="f",voz="D",texto="They tried. The magic was gone.",despues=.3,efectos=[["silbido",.8,1.4,.1]],plano=dict(dibujo="nada",p={},**c([540,1010,1.0],[540,1020,1.05]))),
 dict(id="g",voz="N",texto="It wasn't the price. It was the nine. We read it as a signal: good deal.",sub="It wasn't the price. It was the 9. We read it as a signal: good deal.",efectos=[["pum",1.35,.5],["mensaje",3.6]],plano=dict(dibujo="nueve",p=dict(t0=1.35,t1=3.6),**c([540,1000,1.0],[540,1000,1.05]))),
 dict(id="h",voz="K",texto="That would never work on me.",efectos=[["pop",0]],plano=dict(dibujo="corbata",p={},**c([500,1080,1.05],[480,1080,1.12]))),
 dict(id="i",voz="D",texto="Nice tie. How much?",plano=dict(dibujo="corbata",p=dict(mx=.7,my=.1),**c([600,1080,1.05],[620,1080,1.1]))),
 dict(id="j",voz="K",texto="Nineteen ninety-nine.",sub="$19.99.",despues=.75,efectos=[["caja",.1]],plano=dict(dibujo="corbata",p=dict(mx=[[1.4,.7],[1.6,.1]],my=[[1.4,0],[1.6,.8]],precio=.1),**c([480,1100,1.08],[480,1100,1.15]))),
 dict(id="k",voz="K",texto="Oh, no.",despues=.3,efectos=[["boing",0]],plano=dict(dibujo="corbata",p=dict(cara="panic",precio=-9),**c([480,1100,1.18],[480,1110,1.25]))),
])
EX={"a": [["sube", 0.6], ["gente", 1.7, 0.35]], "b": [["pizzi", 1.4, 0.6]], "c": [["ding", 0.9, 0.4]], "d": [["cuenta", 1.0, 0.5], ["confeti", 1.6, 0.6]], "e": [["monedas", 1.25, 0.6]], "f": [["trombon", 1.65, 0.65]], "g": [["orquesta", 1.35, 0.6], ["bien", 3.75, 0.5]], "h": [["chispa", 0.6, 0.45]], "i": [["pizzi", 0.95, 0.6]], "j": [["chan", 1.0, 0.6]], "k": [["platillo", 0.6, 0.6]]}
[l.setdefault('efectos',[]).extend(EX.get(l['id'],[])) for l in G['lineas']]
json.dump(G,open("guion.json","w"),ensure_ascii=False,indent=1)
