# Plan viral (29-12-2026)
Sale de las cifras de YouTube Studio del 29-12-2026 a las 2:10 y de medir los Shorts hechos. Son cinco vídeos de menos de tres días: pistas, no conclusiones. Revisarlo cuando haya diez Shorts nuevos con 48 h.

## Qué sabemos
| Short | Se quedan | Visto | Visitas | Qué suena entre los segundos 5 y 9 |
|---|---|---|---|---|
| pick-2-minimum | 69,6 % | 75 % | 280 | Nickel y Dime deciden cosas distintas |
| nudge-1-dress | 58,6 % | 60 % (calculado) | 1.054 | «It was a real test, in an American catalog.» |
| oops-2-900m | 57,4 % | 60 % | 381 | «Citibank was paying interest on a loan…» |
| pays-1-costco | 57,1 % | 57 % | 1.094 | «They sold 245 million of them in one year.» |
| oops-1-typo | 56,2 % | 61 % | 641 | «The plan: sell 1 share, for 610,000 yen.» |

- **El que mejor aguanta a la gente es el único que empieza con los dos personajes en el mismo lío.** Los otros cuatro paran a explicar.
- **Entre los segundos 4 y 10**, al explicar el contexto se va el 42 % (oops-2-900m); cuando Nickel y Dime deciden cosas distintas, el 20 % (pick-2-minimum).
- **Con la tarjeta A o B se va más de la mitad** de los que quedaban. Dura 4 segundos, entre el 10 % y el 13 % del vídeo.
- pick-2-minimum tiene las mejores cifras y las peores visitas: salió el primer día. Toca repetir la fórmula con temas que interesen a más gente.
- El listón: los Shorts que se disparan suelen retener al 70-90 % en el arranque ([estudio de 5.400 Shorts](https://threadreaderapp.com/thread/1646898356419981315.html)).

## Cómo es cada Short nuevo
1. **Nickel y Dime en pantalla y en desacuerdo antes del segundo 3.** El mismo dinero, el mismo problema, dos decisiones.
2. **El desastre, primero.** oops-2-900m pasa los tres primeros segundos con $7.8M, la cifra normal, y $894M llega después. Tiene que ser al revés: «This bank just sent nine hundred million dollars. By accident.»
3. **Segunda frase: un choque entre los dos, no el contexto.** Empresa, año y país, escritos en un rótulo y no dichos.
4. **Una cifra cada vez.** pays-1-costco dice cuatro seguidas entre los segundos 8 y 14 y ahí pierde al 30 % de los que quedaban.
5. **28-40 segundos.** Los dibujos más vistos del tema duran 48-56 (`investigacion-y-plan.md`): alargar cuando la gente aguante hasta el final.
6. **Enseñar, nunca aconsejar.** YouTube no paga a canales con un falso experto humano que da consejos de finanzas ([norma de julio de 2026](https://www.tubefilter.com/2026/07/13/youtube-inauthentic-content-monetization-policy-update/)). Nickel y Dime son dos monedas que se equivocan: así se queda.
7. **Que no parezca hecho con plantilla:** estructura, escenario y final distintos a los de los dos vídeos anteriores.

## Prueba de finales
El 29-12-2026 Artur dijo que sí a probar, en la mitad de los Shorts nuevos, el arranque directo, menos duración y el final sin pregunta A/B. El arranque directo va en todos, porque es lo que más falla. Mientras dure la prueba, esto manda sobre «final A o B en todos los vídeos» del manual, de la guía, del texto de la tarea automática y de las instrucciones guardadas del canal.
- **La mitad, en bucle:** sin tarjeta A o B; la última frase enlaza con la primera imagen. En el guion, `fin=dict(pregunta=…, A=…, B=…, voz=…, bucle=1)`.
- **La otra mitad, con la pregunta en 2 segundos:** `fin=dict(pregunta=…, A=…, B=…, voz="Comment A or B.", tras=.15, seg=.55)`.
- En los dos casos, la pregunta y sus dos opciones siguen en la descripción y en `comentario`.
- Se alternan, y también de hora: que no caiga siempre el mismo tipo a las 22:00. Todo lo demás, igual en las dos mitades, para poder comparar.
- Apuntar en `publicados.json` el campo `final`: `bucle` o `corto`.
- Con cinco de cada uno y 48 h: comparar cuánta gente se queda, visto, visitas y comentarios, quedarse con el que gane y contárselo a Artur.

## Próximas historias
Temas que un público joven ya conoce: juegos, comida rápida, teléfonos y timos. En todas, Nickel elige una cosa y Dime la otra antes del segundo 3. La fuente de la tabla es solo la primera.

| Primera frase | Tema | Para empezar, y cuidado |
|---|---|---|
| Same $1,000 phone. One of them pays $1,441. | Pagar solo el mínimo de la tarjeta | Cálculo con la regla de pick-2-minimum: 22,36 % al año, 1 % más intereses, nunca menos de 35 $: 42 meses y 1.441 $ |
| The skin costs 1,000 coins. The store sells packs of 800. | Por qué las monedas de los juegos nunca cuadran | https://decrypt.co/379813 (normas europeas). Juego inventado, sin marcas |
| One man decided who won McDonald's Monopoly. For 12 years. | Fraude de 1989 a 2001, más de 24 millones de dólares | https://www.cnbc.com/2020/02/07/how-mcmillions-scam-rigged-the-mcdonalds-monopoly-game.html · Solo hechos juzgados, sin logotipos ni caricaturas |
| Give me $100. In 45 days I'll give you $150. | Charles Ponzi, Boston, 1920 | https://postalmuseum.si.edu/exhibition/behind-the-badge-case-histories-scams-and-schemes/ponzi-scheme |
| This bill says one hundred trillion dollars. It couldn't buy a bus ticket. | La inflación de Zimbabue, 2009 | https://www.weforum.org/stories/economic-growth/do-you-have-change-for-a-billion-the-mad-world-of-zimbabwe-s-currency/ · Recién salido valía más: hay que dar la fecha |
| Both need $300 today. In two weeks, one owes $345. | Préstamos rápidos, 15 $ por cada 100 | Sin comprobar. Buscar en la CFPB |
| Nobody is supposed to buy the medium popcorn. | La opción trampa de los precios | Sin comprobar. Huber, Payne y Puto, 1982 |
| The police never got Al Capone. His taxes did. | Condena por impuestos, 1931 | Sin comprobar. Buscar en el FBI |

## Qué hacer con las cifras (a las 48 h, en Studio: Estadísticas > Interacción)
| Sale | Significa | Se hace |
|---|---|---|
| Se queda menos del 60 % | Falla el arranque | Empezar por el desastre, con la cifra grande ya en pantalla |
| Más del 60 %, pero visto menos del 65 % | Se van al explicar el contexto | Pasarlo a un rótulo y meter antes el choque |
| 70 % y visto 75 % | Funciona | Tres vídeos hermanos esa semana |
| Buenas cifras y pocas visitas | El tema no llega a más gente | La misma fórmula con otro tema |

Meta: que los diez próximos aguanten como pick-2-minimum. Cuando uno despegue, ni borrarlo ni resubirlo: vídeo hermano en 24-48 h.

## Publicar (Artur, 29-12-2026: «quiero que esto se lleve a los canales de YouTube, encárgate tú»)
Todo por YouTube Studio, el de las 17:00 y el de las 22:00. Buffer gratis ya no publica en YouTube.

## Antes de escribir
Buscar la idea en YouTube con el filtro de Shorts. El 29-12-2026 se vio en el canal de terror que las primeras ideas que se le ocurren a cualquiera tienen decenas de copias con unas 1.000 visitas: aquí pasará lo mismo. Si hay varias casi iguales, otro tema u otro choque entre Nickel y Dime.
