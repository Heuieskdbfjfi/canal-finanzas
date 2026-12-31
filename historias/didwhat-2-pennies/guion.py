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

G=dict(id="didwhat-2-pennies",serie="He Did What?",titulo="He Paid a $2,987 Bill in Pennies",
descripcion="Lebanon, Virginia (US), January 2017. A man owed $2,987.14 in sales tax on two cars. He was angry with the motor vehicle office (DMV) over a phone call and some phone numbers he couldn't get, so he paid with five wheelbarrows of coins: 298,745 pennies, about 1,600 pounds.\n\nHe paid 11 people $440 to break open the rolls with hammers, and $400 for the wheelbarrows. The counting machines jammed, so the staff counted by hand. It took about seven hours.\n\nSources:\nAssociated Press via Fox News, Jan 13, 2017: https://www.foxnews.com/us/not-pocket-change-man-delivers-298745-pennies-to-dmv\nGlobal News, Jan 16, 2017 (seven hours, the jammed machines, the phone call): https://globalnews.ca/news/3184293/virginia-man-pays-3000-dmv-tax-bill-with-pennies/amp\nCBS News Pittsburgh, Jan 13, 2017 (the weight): https://www.cbsnews.com/pittsburgh/news/man-delivers-300000-pennies-as-payment-to-dmv\n\nThe dialogue is made up."+PIE,
comentario="A bill you hate. A: pay it in pennies. B: just pay it.",etiquetas=["money","truestory","funny"],
voces=V,vel=VE,musica=dict(estilo="western",semilla=17),silencios=[["b",.0,"c",.1],["n",-.1,"n",.5]],
miniatura=dict(dibujo="mini",lineas=["PAID $2,987","IN PENNIES"],resalta=1,y=200),
fin=dict(pregunta="A bill you hate.|You pay it...",A="In pennies",B="By card",voz="Comment A or B.",tras=.15,seg=.55),
lineas=[
 l("a","K","I'm here to pay my taxes. In pennies!",P("ventanilla"),[["monedas",.9,.7],["monedas",1.5,.6]],None,.03),
 l("b","D","Please tell me it's a small bill.",P("ventanilla",(740,1000,1.08),(770,1010,1.15),d=1),[["pop",0]],None,.12),
 l("c","N","It was not. Two thousand, nine hundred eighty-seven dollars.",P("monton"),[["cuenta",.9,.5],["pum",2.6,.7]],"It was not. $2,987.",.1),
 l("d","N","Almost three hundred thousand pennies. In five wheelbarrows.",P("carretillas"),[["monedas",.6,.6]]+[["golpe",2.1+i*.17,.4] for i in range(5)],"Almost 300,000 pennies. In 5 wheelbarrows."),
 l("e","D","Why?",P("porque"),[["pizzi",.1,.6]],None,.1),
 l("f","K","I called your office, and spent an hour on hold!",P("espera"),[["telefono",.1,.35],["reloj",1.5,.4]],"I called your office, and spent an hour on hold!"),
 l("g","N","But pennies come in rolls. So he hired eleven people, with hammers.",P("martillos"),[["golpe",2.0,.6],["golpe",2.35,.6],["golpe",2.7,.6],["golpe",3.05,.6]],"But pennies come in rolls. So he hired 11 people, with hammers."),
 l("h","D","How much was that?",P("recibo"),[["papel",.1,.5,.15]]),
 l("i","K","Four hundred forty dollars. Plus four hundred for the wheelbarrows.",P("recibo",(540,980,1.05),(540,990,1.12),k=1),[["caja",.9],["caja",2.9]],"$440. Plus $400 for the wheelbarrows."),
 l("j","N","At the office, the counting machines jammed. So they counted by hand. For seven hours.",P("maquina"),[["alarma",1.1,.3],["explota",1.7,.35],["reloj",4.1,.4]],"At the office, the counting machines jammed. So they counted by hand. For 7 hours.",.1),
 l("k","D","You spent eight hundred forty dollars to annoy me.",P("cuentas"),[["sello",1.6,.5]],"You spent $840 to annoy me.",.25),
 l("n","K","Worth every penny.",P("cuentas",(400,1020,1.08),(380,1030,1.16),k=1),[["platillo",1.0,.6]],None,.1),
])

json.dump(G,open("guion.json","w"),ensure_ascii=False,indent=1)
