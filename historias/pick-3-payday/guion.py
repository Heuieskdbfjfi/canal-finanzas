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

G=dict(id="pick-3-payday",serie="Pick One",titulo="He Paid $315. He Still Owes $300.",
descripcion="Two people need $300 today. One takes a payday loan. The other sells a guitar.\n\nHow we did the math (US example): a common payday fee is $15 per $100, so a $300 two-week loan costs $45. If you only pay the fee and roll the loan over, you get two more weeks and still owe the $300. Seven fees of $45 are $315, over 14 weeks. Rules change by state: some limit or ban rollovers, or these loans.\n\nSources:\nCFPB (US), reviewed Nov 25, 2024 ($15 per $100, $300 becomes $345, almost 400% APR, rollovers): https://consumerfinance.gov/ask-cfpb/what-are-the-costs-and-fees-for-a-payday-loan-en-1589/\nFederal Reserve (US), G.19, Dec 7, 2026 (credit card average on screen, 22.36% on accounts assessed interest, Q3 2026): https://www.federalreserve.gov/releases/g19/current/\nCFPB (US), Mar 25, 2014 (over 60% of loans were in sequences of seven or more in a row): https://www.consumerfinance.gov/about-us/newsroom/cfpb-finds-four-out-of-five-payday-loans-are-rolled-over-or-renewed"+PIE,
comentario="You need $300 today. A: borrow it. B: sell something.",etiquetas=["money","loans","math"],
voces=V,vel=VE,musica=dict(estilo="funk",semilla=9),silencios=[["j",.0,"k",.2],["n",.2,"o",.1]],
miniatura=dict(dibujo="mini",lineas=["PAID $315","OWES $300"],resalta=0,y=200),
fin=dict(pregunta="You need $300|today. You...",A="Borrow it",B="Sell something",voz="Comment A or B.",bucle=1),
lineas=[
 l("a","K","I need three hundred dollars today. Payday loan!",P("dos"),[["silbido",0,.4,.3],["caja",1.6]],"I need $300 today. Payday loan!",.05),
 l("b","D","Me too. I'm selling a guitar.",P("dos",(540,1000,1.0),(580,1010,1.05),g=1),[["arpa",.7,.4]]),
 l("c","N","Two weeks later, Nickel owes three hundred forty-five.",P("calendario"),[["papel",.1,.7,.2],["pum",1.9,.6]],"Two weeks later, Nickel owes $345."),
 l("d","K","Forty-five bucks? That's nothing!",P("nada"),[["pop",.1]],"$45? That's nothing!"),
 l("e","D","That's almost four hundred percent a year.",P("tasa"),[["sube",.3,.5],["alarma",1.3,.3]],"That's almost 400% a year.",.2),
 l("f","N","He can't pay it all. So he pays the forty-five, and gets two more weeks.",P("rueda",a=0,b=1),[["mal",.8,.4],["caja",2.3]],"He can't pay it all. So he pays the $45 and gets two more weeks."),
 l("g","K","And again!",P("rueda",(540,1000,1.04),(540,1010,1.08),a=1,b=2),[["caja",.35]],None,.03),
 l("h","K","And again!",P("rueda",(540,1000,1.08),(540,1010,1.16),a=2,b=3),[["caja",.35]]),
 l("i","D","Seven times. You've paid three hundred fifteen dollars.",P("total"),[["cuenta",.1,.5],["pum",1.6,.6]],"Seven times. You've paid $315."),
 l("j","K","So I'm done?",P("hecho"),[["grillos",.7,.5]],None,.45),
 l("k","D","You still owe three hundred.",P("debes"),[["bum",.9,.7],["trombon",1.3,.5]],"You still owe $300.",.3),
 l("l","N","In the US, a study found most of these loans came in chains of seven or more.",P("cadena"),[["golpe",.3+i*.33,.6] for i in range(7)],"In the US, a study found most of these loans came in chains of 7 or more.",.15),
 l("m","K","I should have sold my guitar.",P("guitarra"),[["desinfla",.9,.5]]),
 l("n","D","I sold your guitar.",P("guitarra",(700,1070,1.12),(740,1080,1.24),d=1),[["susto",.95,.6]],None,.45),
 l("o","K","Then I need a new guitar!",P("dos",(500,1010,1.05),(540,1000,1.0),h=1),[["orquesta",.1,.5]]),
])

json.dump(G,open("guion.json","w"),ensure_ascii=False,indent=1)
