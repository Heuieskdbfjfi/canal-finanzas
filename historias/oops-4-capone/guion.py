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

G=dict(id="oops-4-capone",serie="Expensive Oops",titulo="The Gangster Who Forgot His Taxes",
descripcion="In 1931, Al Capone was convicted in Chicago. Not for the gangster part. For his taxes.\n\nA tax official testified that he filed no returns from 1924 to 1929. In a letter meant to settle the case, his own lawyer admitted he had an income. He was sentenced to 11 years in federal prison, fined $50,000 and told to pay $215,000 in back taxes, plus interest.\n\nThe US tax guide still says it: income from illegal activities must be included in your income.\n\nSources:\nFBI, famous cases (sentence, fine and back taxes): https://www.fbi.gov/history/famous-cases/al-capone\nThe Mob Museum (no returns 1924-1929, the lawyer's letter): https://themobmuseum.org/blog/capone-tax-evasion-trial-90-years-ago-the-t-men-had-the-goods-on-mob-chief/\nSnopes (IRS Publication 17 on illegal income): https://www.snopes.com/fact-check/irs-taxpayers-stolen-items-illegal-income/"+PIE,
comentario="You find $100 on the street. A: finders keepers. B: tell the taxman.",etiquetas=["money","taxes","history"],
voces=V,vel=VE,musica=dict(estilo="swing",semilla=12),silencios=[["h",.0,"i",.2]],
miniatura=dict(dibujo="mini",lineas=["11 YEARS","FOR TAXES"],resalta=0,y=200),
fin=dict(pregunta="You find $100|on the street.",A="Finders keepers",B="Tell the taxman",voz="Comment A or B.",tras=.15,seg=.55),
lineas=[
 l("a","K","I'm a gangster. The police can't touch me!",P("callejon"),[["metales",0,.5],["sirena",.9,.3]],None,.05),
 l("b","D","I'm not the police. I'm the tax office.",P("maletin"),[["pasos",.1,.6],["chan",1.5,.6]],None,.2),
 l("c","K","But my money is illegal!",P("botin"),[["billetes",.2,.6]]),
 l("d","D","Illegal money pays taxes too.",P("ley"),[["sello",.9,.7]],None,.2),
 l("e","N","That's how they got Al Capone. Six years, and not one tax return.",P("archivo"),[["portazo",1.5,.5]]+[["golpe",2.0+i*.22,.5] for i in range(6)],"That's how they got Al Capone. 6 years, and not one tax return.",.15),
 l("f","N","His own lawyer wrote a letter, admitting he had an income.",P("carta"),[["teclas",.4,1.4,.2],["mensaje",2.2]]),
 l("g","K","He wrote it down?",P("carta",(520,1010,1.02),(480,1020,1.07),k=1),[["susto",.5,.5]]),
 l("h","N","Guilty. Eleven years in prison.",P("juicio"),[["mazo",.1],["portazo",1.5,.8]],"Guilty. 11 years in prison.",.35),
 l("i","D","Plus two hundred fifteen thousand dollars in back taxes.",P("factura"),[["cuenta",.3,.5],["caja",1.7]],"Plus $215,000 in back taxes."),
 l("j","K","Can I deduct the lawyer?",P("celda"),[["pop",0]]),
 l("k","D","No.",P("celda",(620,1010,1.06),(660,1020,1.12),d=1),[["golpe",.05,.9],["trombon",.2,.45]],None,.3),
 l("l","N","The US tax guide still says it: report your illegal income.",P("guia"),[["papel",.2,.6,.15],["ding",1.6,.5]]),
 l("m","K","Who does that?",P("fila"),[["grillos",.7,.4]]),
 l("n","D","Not you, apparently.",P("fila",(540,1000,1.0),(580,1010,1.06),d=1),[["platillo",.95,.55]],None,.2),
])

json.dump(G,open("guion.json","w"),ensure_ascii=False,indent=1)
