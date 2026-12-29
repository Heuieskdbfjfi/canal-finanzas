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

G=dict(id="pays-3-ponzi",serie="Who's Paying?",titulo="He Promised 50% in 45 Days. With Stamps.",
descripcion="Boston, 1920. Charles Ponzi promised 50% profit in 45 days, thanks to postal coupons bought cheaply in Europe. So who was really paying?\n\nAbout 40,000 people joined and he took in an estimated $15 million in eight months. A final audit found $61 worth of the coupons. He pleaded guilty to mail fraud and was sentenced to five years in prison. Later, Massachusetts gave him seven to nine more.\n\nSources:\nSmithsonian Magazine (40,000 people, $15 million, $61 in coupons): https://www.smithsonianmag.com/history/in-ponzi-we-trust-64016168/\nSmithsonian National Postal Museum (50% in 45 days, early investors paid with new money, sentences): https://postalmuseum.si.edu/exhibition/behind-the-badge-case-histories-scams-and-schemes/ponzi-scheme\nUS National Archives, 2010: https://www.archives.gov/publications/prologue/2010/summer/ponzi-inmate-case-file"+PIE,
comentario="Someone offers you 50% in 45 days. A: where do I sign? B: who's paying?",etiquetas=["money","history","scams"],
voces=V,vel=VE,musica=dict(estilo="mambo",semilla=6),silencios=[["l",2.1,"m",.3]],
miniatura=dict(dibujo="mini",lineas=["50% PROFIT","WITH STAMPS?"],resalta=0,y=200),
fin=dict(pregunta="50% in 45 days.|You ask...",A="Where do I sign?",B="Who's paying?",voz="Comment A or B.",tras=.15,seg=.55),
lineas=[
 l("a","K","Give me a hundred dollars, and I'll give you back a hundred and fifty!",P("puesto1"),[["bocina",0,.35],["billetes",.8,.6],["caja",2.2]],"Give me $100, and I'll give you back $150!",.05),
 l("b","D","Where does the extra fifty come from?",P("duda"),[["pop",.1]],"Where does the extra $50 come from?"),
 l("c","K","Stamps!",P("sellos"),[["orquesta",.05,.6],["confeti",.1,.5]],None,.25),
 l("d","N","That was the real pitch. Buy postal coupons cheap in Europe, swap them for more in America.",P("mapa"),[["vuelo",1.7,.4],["monedas",4.0,.5]],None,.15),
 l("e","D","How many coupons did you buy?",P("cara"),[["reloj",.8,.35]]),
 l("f","K","Look! A line!",P("cola"),[["silbido",0,.5,.3],["gente",.5,.4]]),
 l("g","N","Forty thousand people joined.",P("cola",(540,1000,1.0),(620,1040,1.12),n=1),[["cuenta",.1,.5]],"40,000 people joined."),
 l("h","D","And who paid the first ones?",P("cadena",k=1),[["pop",.8]]),
 l("i","K","The second ones!",P("cadena",k=2),[["pop",.3,.4,520],["moneda",.6]]),
 l("j","D","And the second ones?",P("cadena",k=2,q=1),[["pop",.3]]),
 l("k","K","The third ones, of course!",P("cadena",k=3),[["pop",.3,.4,620],["moneda",.6],["arpa",1.0,.4]]),
 l("l","N","Then the auditors counted the coupons. He had sixty-one dollars' worth.",P("auditoria"),[["redoble",.3,.4],["golpe",2.7]],"Then the auditors counted the coupons. He had $61 worth.",.5),
 l("m","K","They're very nice stamps.",P("carcel",(540,1040,1.05),(540,1050,1.12)),[["trombon",.9,.5]],None,.2),
 l("n","N","He went to prison. And the trick got his name: a Ponzi scheme.",P("carcel",nombre=1),[["portazo",.4,.8],["sello",2.6,.7]]),
])

json.dump(G,open("guion.json","w"),ensure_ascii=False,indent=1)
