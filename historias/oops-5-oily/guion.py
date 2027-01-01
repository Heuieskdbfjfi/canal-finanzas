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

G=dict(id="oops-5-oily",serie="Expensive Oops",titulo="He Paid a Worker in Oily Pennies. Bad Idea.",
descripcion="In March 2021, a worker in Peachtree City, Georgia (US) got his last $915 dumped on his driveway: about 91,500 pennies, covered in oil. Cleaning up took him nearly seven hours.\n\nThe US Department of Labor took the auto shop and its owner to court over the pennies and over unpaid overtime. In June 2023 a court order told them to pay $39,934 in back wages and damages to nine workers, and to take the former worker's photos off the company website. The money was for the overtime, not a price for the pennies.\n\nIn the US, most hourly workers must get at least time and a half after 40 hours in a week. Some jobs are exempt, and other countries have other rules.\n\nSources:\nUS Department of Labor, Jun 16, 2023 (the order, $39,934, nine workers, the website): https://www.dol.gov/newsroom/releases/sol/sol20230616\nUS Department of Labor, Jan 5, 2022 (the lawsuit, the seven hours): https://www.dol.gov/newsroom/releases/whd/whd20220105-1\nFox News, Apr 2, 2021 (more than 500 pounds of pennies): https://www.foxnews.com/us/coinstar-fixes-georgia-mans-oily-penny-paycheck-problem\nUS Department of Labor (overtime): https://www.dol.gov/agencies/whd/overtime\n\nThis is a true story. The dialogue is made up."+PIE,
comentario="Your last paycheck arrives in oily pennies. A: take it, money is money. B: call the Labor Department.",etiquetas=["money","work","truestory"],
voces=V,vel=VE,musica=dict(estilo="funk",semilla=52),silencios=[["h",.0,"i",.1]],
miniatura=dict(dibujo="mini",lineas=["PAID IN","OILY PENNIES"],resalta=1,y=200),
fin=dict(pregunta="Your paycheck is|oily pennies. You...",A="Take it",B="Report it",voz="Comment A or B.",bucle=1),
lineas=[
 l("a","K","Here's your last paycheck!",P("vuelca"),[["monedas",.15,.7],["monedas",.9,.6]],None,.03),
 l("b","D","Why is it dripping?",P("vuelca",(760,1040,1.1),(790,1050,1.18),d=1),[["pizzi",.2,.6]],None,.1),
 l("c","N","This boss paid a worker nine hundred fifteen dollars.",P("sueldo"),[["caja",1.5]],"This boss paid a worker $915.",.06),
 l("c2","N","In pennies.",P("barril"),[["monedas",.05,.7]],None,.06),
 l("c3","N","Covered in oil.",P("barril",(540,980,1.04),(540,990,1.1),o=1),[["desinfla",.35,.5]]),
 l("d","K","Money is money!",P("jefe"),[["platillo",.75,.45]]),
 l("e","N","Five hundred pounds of it, on the driveway. Cleaning up took almost seven hours.",P("limpia"),[["pum",.3,.7],["reloj",2.6,.4]],"500 pounds of it, on the driveway. Cleaning up took almost 7 hours."),
 l("f","K","Ha! Now we're even.",P("jefe",(520,1010,1.08),(500,1020,1.16),k=1),[["boing",.1,.5]],None,.1),
 l("g","N","Then the Labor Department took him to court. For the pennies, and for something else.",P("puerta"),[["puerta",.3,.7],["sello",2.0,.6]]),
 l("h","K","Something else? Like what?",P("sudor"),[["grillos",.9,.4]],None,.2),
 l("i","D","You never paid us extra for overtime.",P("fichar"),[["ding",.2,.4],["mal",1.5,.4]]),
 l("j","N","In the US, most hourly workers get time and a half after forty hours a week.",P("regla"),[["cuenta",2.0,.4]],"In the US, most hourly workers get time and a half after 40 hours a week."),
 l("k","N","The bill? Almost forty thousand dollars, for nine workers.",P("factura"),[["redoble",.1,.3],["mazo",.95,.8],["caja",1.6]],"The bill? Almost $40,000, for 9 workers.",.15),
 l("m","D","And how are you paying that?",P("cobro"),[["pop",0]],None,.1),
 l("n","K","Well...",P("cobro",(330,1040,1.1),(310,1050,1.18),k=1),[["pizzi",.3,.6]]),
])

json.dump(G,open("guion.json","w"),ensure_ascii=False,indent=1)
