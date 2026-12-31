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

G=dict(id="pick-4-phone",serie="Pick One",titulo="His Phone Died. The Debt Didn't.",
descripcion="Two people want the same $1,000 phone. One puts it on a credit card and pays the minimum. The other saves $50 a month and pays once, after 20 months.\n\nHow we did the math (US example): $1,000 at 22.36% a year, no other purchases, no fees. The minimum is 1% of the balance plus interest, never less than $35, so it stays at $35 a month until a smaller last payment. After 12 payments ($420), $782 is still owed. It takes 42 months and $1,441 in total. Real cards use different formulas. The phone's bad luck is made up.\n\nSources:\nFederal Reserve (US), G.19, Dec 7, 2026 (22.36% on accounts assessed interest, Q3 2026): https://www.federalreserve.gov/releases/g19/current/\nBrookings (minimum payment formula in the US): https://www.brookings.edu/articles/revolving-debts-challenge-to-financial-health-and-one-way-to-help-consumers-pay-it-off"+PIE,
comentario="New phone, $1,000. A: now, $35 a month. B: later, all at once.",etiquetas=["money","creditcard","math"],
voces=V,vel=VE,musica=dict(estilo="trap",semilla=11),silencios=[["g",.0,"h",.15]],
miniatura=dict(dibujo="mini",lineas=["PHONE: DEAD","DEBT: ALIVE"],resalta=1,y=200),
fin=dict(pregunta="A new $1,000 phone.|You pay...",A="$35 a month",B="Later, all at once",voz="Comment A or B.",bucle=1),
lineas=[
 l("a","K","New phone! Only thirty-five dollars a month!",P("tiendaf"),[["movil",.0,.4],["caja",1.5]],"New phone! Only $35 a month!",.03),
 l("b","D","I'm saving up. I'll keep the brick.",P("ladrillo"),[["golpe",1.6,.7]],"I'm saving up. I'll keep the brick."),
 l("c","K","Enjoy the past!",P("selfi"),[["foto",.6,.8]],None,.05),
 l("d","N","Six months later, his screen cracks.",P("rota"),[["cristal",1.5,.8]],"6 months later, his screen cracks."),
 l("e","K","It still works. If I squint.",P("rota",(480,1010,1.08),(460,1020,1.16),k=1),[["pop",0]]),
 l("f","N","Year two: Dime walks in and pays once. One thousand dollars.",P("paga"),[["puerta",.9,.5],["caja",2.6]],"Year 2: Dime walks in and pays once. $1,000.",.05),
 l("g","N","Year three: the phone dies.",P("muere"),[["desinfla",1.1,.6]],"Year 3: the phone dies.",.35),
 l("h","K","At least I'm done paying.",P("tumba"),[["pop",0]],None,.1),
 l("i","D","The phone died. The debt didn't.",P("tumba",(720,1000,1.08),(760,1010,1.16),d=1),[["chan",1.0,.6]],None,.15),
 l("j","N","Paying the card's minimum took forty-two months. The one thousand dollar phone cost fourteen hundred forty-one.",P("total"),[["cuenta",1.2,.5],["pum",5.0,.8]],"Paying the card's minimum took 42 months. The $1,000 phone cost $1,441."),
 l("j2","D","You bought one phone, and paid for almost one and a half.",P("total",(560,1000,1.02),(600,1010,1.07),d=1),[["mal",1.5,.4]],"You bought 1 phone, and paid for almost one and a half.",.1),
 l("k","K","I'm so sad. You know what would help?",P("idea"),[["trombon",.7,.35],["ding",1.9,.5]]),
])

json.dump(G,open("guion.json","w"),ensure_ascii=False,indent=1)
