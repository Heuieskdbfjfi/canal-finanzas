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

G=dict(id="didwhat-4-wall",serie="He Did What?",titulo="They Found $182,000 in a Wall. Then They Argued.",
descripcion="In 2006, a contractor in Ohio (US) opened a bathroom wall and found old cash. With more hidden nearby, it came to $182,000. The homeowner offered him 10%. He wanted 40%.\n\nAfter a newspaper told the story in December 2007, 21 descendants of the man who hid the money went to court. Most of it had been in envelopes with his name on them. By then only about $25,000 was left. The homeowner said she spent about $14,000 on a trip to Hawaii and that about $60,000 was stolen from a shoebox. In the end the contractor's share was about $5,400, and half of it went to his lawyer. 10% of $182,000 would have been $18,200.\n\nRules about found money change from place to place.\n\nSources:\nAssociated Press in The Daily Herald, Nov 8, 2008 (the find, the offers, Hawaii, the shoebox, 21 descendants): https://heraldnet.com/news/contractor-homeowner-share-failure-instead-of-windfall\nABA Journal (the envelopes, the money left, the split): https://www.abajournal.com/news/article/contractor_gets_little_money_in_dispute_over_cash_in_homeowners_walls\nCleveland Magazine (the final payment and the lawyer's half): https://clevelandmagazine.com/articles/found-and-lost/\n\nThis is a true story. The dialogue is made up."+PIE,
comentario="You find cash in someone else's wall. A: ask for 40%. B: take the 10%.",etiquetas=["money","truestory","treasure"],
voces=V,vel=VE,musica=dict(estilo="mambo",semilla=38),silencios=[["g",1.0,"h",.15]],
miniatura=dict(dibujo="mini",lineas=["$182,000","IN A WALL"],resalta=0,y=200),
fin=dict(pregunta="You find cash|in someone's wall.",A="Ask for 40%",B="Take the 10%",voz="Comment A or B.",tras=.15,seg=.55),
lineas=[
 l("a","K","There's cash in your wall!",P("muro"),[["golpe",.0,.9],["billetes",.35,.8]],None,.03),
 l("b","D","Nice! You get ten percent.",P("muro",(760,1030,1.1),(790,1040,1.18),d=1),[["ding",.1,.4]],"Nice! You get 10%.",.03),
 l("c","K","I want forty!",P("pide"),[["susto",.1,.5]],"I want 40!",.1),
 l("d","N","It was a hundred eighty-two thousand dollars, hidden in a bathroom for decades.",P("cajas"),[["cuenta",.3,.5],["pum",1.9,.7]],"It was $182,000, hidden in a bathroom for decades."),
 l("e","D","Ten.",P("pulso"),[["golpe",.05,.7]],"10.",.02),
 l("f","K","Forty!",P("pulso",(420,1010,1.08),(400,1020,1.14),k=1),[["golpe",.05,.9]],"40!",.05),
 l("g","N","They argued so long that it got into the newspaper.",P("diario"),[["papel",.3,.7,.15],["orquesta",1.9,.5]],None,.2),
 l("h","N","And then the old owner's family showed up. All twenty-one of them.",P("familia"),[["puerta",.4,.6],["gente",1.9,.4],["bocina",2.6,.4]],"And then the old owner's family showed up. All 21 of them."),
 l("i","K","Who says it's theirs?",P("sobre"),[["pop",0]]),
 l("j","D","His name is on the envelopes.",P("sobre",(600,1000,1.06),(620,1000,1.13),d=1),[["sello",.5,.6]],None,.1),
 l("k","N","By then, most of it was gone. She said some went on a trip to Hawaii.",P("hawai"),[["vuelo",.5,.4],["arpa",2.2,.5]]),
 l("l","D","And some got stolen. From my shoebox.",P("zapatos"),[["trombon",1.9,.35]]),
 l("m","K","You kept it in a shoebox?",P("zapatos",(330,1010,1.1),(310,1020,1.18),k=1),[["boing",.9,.5]],None,.1),
 l("n","N","He got about five thousand dollars. Half went to his lawyer.",P("reparto"),[["caja",.9],["rasga",2.2,.5]],"He got about $5,000. Half went to his lawyer.",.1),
 l("o","D","Ten percent was over eighteen thousand.",P("resta"),[["pum",1.2,.6]],"10% was over $18,000.",.25),
])

json.dump(G,open("guion.json","w"),ensure_ascii=False,indent=1)
