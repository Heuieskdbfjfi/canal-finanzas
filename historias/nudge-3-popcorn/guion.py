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

V["M"]=7;VE["M"]=1.0
G=dict(id="nudge-3-popcorn",serie="The Nudge",titulo="Nobody Is Supposed to Buy the Medium",
descripcion="Small popcorn, $4. Large, $8. Then a medium shows up at $7.50, and suddenly the large looks like a bargain.\n\nIt's called the decoy effect (or asymmetric dominance): adding an option that is clearly worse than another one can push people toward the one next to it. Three US researchers described it in 1982, in tests with choices such as beer, cars and TV sets. It doesn't always work: it is weaker when people already know what they want.\n\nThe movie theater and its prices are made up.\n\nSources:\nHuber, Payne and Puto, Journal of Consumer Research, 1982: https://econpapers.repec.org/RePEc:oup:jconrs:v:9:y:1982:i:1:p:90-98\nHuber, Payne and Puto, 2014 (when it works and when it doesn't): https://people.duke.edu/~jch8/bio/Papers/HuberPaynePutoJMR%202014.pdf\nThe Decision Lab (the products tested, popcorn example): https://thedecisionlab.com/biases/decoy-effect"+PIE,
comentario="Small $4, medium $7.50, large $8. A: large, obviously. B: small, and I'm fine.",etiquetas=["money","psychology","movies"],
voces=V,vel=VE,musica=dict(estilo="disco",semilla=14),silencios=[["k",.0,"l",.1]],
miniatura=dict(dibujo="mini",lineas=["THE MEDIUM","IS A TRAP"],resalta=1,y=200),
fin=dict(pregunta="$4, $7.50 or $8?|You buy...",A="The large, obviously",B="The small",voz="Comment A or B.",bucle=1),
lineas=[
 l("a","K","I'll take the medium popcorn!",P("cine"),[["bocina",0,.3],["pop",.9]],None,.03),
 l("b","D","Nobody buys the medium.",P("cine",(720,1010,1.08),(760,1020,1.14),d=1),[["frenazo",.1,.35]]),
 l("c","K","Then why is it on the menu?",P("menu3"),[["silbido",.1,.4,.3]]),
 l("d","D","To sell you the large.",P("menu3",(760,960,1.12),(800,950,1.2),g=1),[["chan",.7,.5]],None,.15),
 l("d2","K","That makes no sense.",P("menu3",(400,1010,1.08),(380,1020,1.14),k=1),[["pop",0]],None,.1),
 l("e","N","Watch. Take the medium away.",P("menu2",m=1),[["corte",1.0,.7],["cae",1.1,.6]]),
 l("f","K","Eight dollars for popcorn? Small, please.",P("menu2",(540,1000,1.0),(480,1010,1.06),k=1),[["mal",.6,.4],["ding",1.9,.4]],"$8 for popcorn? Small, please."),
 l("g","N","Now bring it back. Seven fifty.",P("vuelve"),[["sube",.5,.5],["golpe",1.3,.7]],"Now bring it back. $7.50."),
 l("h","K","The large is only fifty cents more? I'm a genius!",P("genio"),[["caja",1.3],["metales",2.0,.5]],"The large is only 50¢ more? I'm a genius!"),
 l("i","D","You came in for the small. You just spent double.",P("doble"),[["pum",2.0,.7]],None,.1),
 l("i2","K","But I saved money!",P("doble",(360,1010,1.08),(340,1020,1.16),k=1),[["pop",0]]),
 l("i3","D","You spent four dollars to save fifty cents.",P("doble",(540,1010,1.0),(560,1020,1.03),k=2),[["caja",.4],["trombon",1.6,.4]],"You spent $4 to save 50¢.",.15),
 l("j","N","It's called a decoy. In nineteen eighty-two, researchers saw it work with beer, cars, and TVs.",P("prueba"),[["pop",2.9],["pop",3.4,.35,500],["pop",3.9,.35,580]],"It's called a decoy. In 1982, researchers saw it work with beer, cars and TVs."),
 l("k","M","So nobody ever wanted me?",P("triste"),[["grillos",.9,.45]],None,.35),
 l("l","K","Come here, buddy.",P("abrazo"),[["arpa",.4,.5]]),
])

json.dump(G,open("guion.json","w"),ensure_ascii=False,indent=1)
