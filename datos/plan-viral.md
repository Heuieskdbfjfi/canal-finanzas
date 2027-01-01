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

## Temas: lo que la gente está viendo (medido el 29-12-2026)
Se buscó cada tema en YouTube (solo Shorts del último mes) y se miraron las visitas de los que salen. **Media = la visita del que queda en el centro de la lista.**

| Tema | Media | Los que despegan |
|---|---|---|
| Alguien atraca un banco por un dólar | 1.500 | 7 de 25 pasan de 10.000 (183.000, 171.000, 41.000) |
| Pagar algo con miles de monedas de un centavo | 790 | 3 de 25 (32.000, 29.000) |
| Encontrar monedas de oro o un tesoro | 100-860 | 3-4 de 25 (905.000, 136.000) |
| Billetes falsos de un dólar | 250-380 | 1 por búsqueda (22.000, 11.000) |
| El perrito de Costco | 440 | ninguno pasa de 20.000; el nuestro lleva 1.263 |
| Trucos de precios en tiendas, palomitas del cine, «cómo gana dinero X», tarjeta de crédito, inflación | 10-45 | ninguno |
| Errores de empresas y de bancos | 8-96 | ninguno |

- **Explicar un truco de precios casi no lo ve nadie. Una persona haciendo algo raro con dinero, sí.** Lo que enseña el vídeo va dentro de la historia, no en el título.
- Los nuestros ya superan la media de su tema. Con un tema que la gente sí busca, la misma fórmula tiene más recorrido. Es una pista, no una garantía.
- Trampas en casinos también tira (media de 820), pero no se hace: el canal no habla de apuestas.
- **Serie nueva, «He Did What?»:** historias reales de alguien que hace algo raro con dinero. Mientras los datos no digan otra cosa, uno de los dos Shorts de cada día. El otro, de las series de siempre.

## Próximas historias
En todas, Nickel elige una cosa y Dime la otra antes del segundo 3. La fuente de la tabla es solo la primera. Personas que no son famosas: contar el hecho sin decir su nombre.

| Primera frase | Tema | Para empezar, y cuidado |
|---|---|---|
| He's robbing this bank. For one dollar. | Gastonia (Carolina del Norte), 9-6-2011: pide un dólar y se sienta a esperar a la policía, para que lo curen en la cárcel. No lo acusan de atraco, sino de hurto: pasa un año preso y sale con la pena cumplida | https://www.npr.org/sections/thetwo-way/2011/06/21/137316604/man-says-he-tried-to-rob-bank-of-1-to-get-health-care-in-prison y https://www.wbtv.com/story/18967542/man-who-robbed-bank-for-free-helalthcare-released · Con respeto: estaba enfermo. Sin opinar de política |
| He owes $2,987. He's paying it in pennies. | Lebanon (Virginia), 11-1-2017: 298.745 monedas en cinco carretillas. Se gastó 440 $ en gente para sacarlas de los rollos y 400 $ en las carretillas | https://www.foxnews.com/us/not-pocket-change-man-delivers-298745-pennies-to-dmv · Una fuente da otra fecha: comprobarla |
| This dollar says «Wahsington». It worked for ten years. | «Mister 880», Nueva York, 1938-1948: billetes falsos de un dólar tan malos que nadie los miraba. Un año y un día, y un dólar de multa | https://numismatics.org/kings-of-counterfeiting/ y https://www.snopes.com/fact-check/mister-880/ · No explicar cómo se falsifica |
| They're fixing a fence. They're standing on half a million dollars. | New Forest (Inglaterra), 2020: 70 monedas de los Tudor en un jardín; vendidas el 5-11-2025 por 403.100 francos suizos. ¿Decirlo o callarse? | https://www.smithsonianmag.com/smart-news/a-family-found-these-rare-tudor-coins-buried-in-their-backyard-now-the-trove-is-heading-to-the-auction-block-180987561/ y https://news.justcollecting.com/flowerbed-find-of-tudor-coins-the-new-forest-hoard-sells-for-nearly-400000/ · Falta comprobar la ley inglesa de tesoros |

**Hechas el 31-12-2026 las seis de estas dos tablas** (didwhat-1-dollar, didwhat-2-pennies, didwhat-3-880, whatif-3-fence, pick-4-phone, nudge-3-popcorn; salen del 2 al 4-1-2027). **No quedan ideas medidas: medir otras antes del siguiente encargo.** El 31-12-2026 la producción no pudo abrir YouTube: la red de la nube lo tiene cerrado (error 403 del permiso de red, no de YouTube).

**1-1-2027:** YouTube sigue cerrado desde la nube. Hechas dos historias nuevas dentro de temas ya medidos: oops-5-oily (pagar con monedas) y didwhat-4-wall (encontrar dinero). Medir ideas nuevas desde el ordenador de Artur, o abrir www.youtube.com en los permisos de red. El próximo largo, a partir del 5-1-2027.

Las de antes. Hechas: monedas de los juegos, Ponzi, cien billones, Monopoly, préstamos rápidos y Capone.

| Primera frase | Tema | Para empezar, y cuidado |
|---|---|---|
| Same $1,000 phone. One of them pays $1,441. | Pagar solo el mínimo de la tarjeta | Cálculo con la regla de pick-2-minimum: 22,36 % al año, 1 % más intereses, nunca menos de 35 $: 42 meses y 1.441 $ |
| Nobody is supposed to buy the medium popcorn. | La opción trampa de los precios | Sin comprobar. Huber, Payne y Puto, 1982. La última: las palomitas tienen una media de 45 visitas |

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
**Medir la idea en YouTube.** Se puede sin el ordenador de Artur, con el navegador en la nube y sin entrar en ninguna cuenta: abrir `https://www.youtube.com/results?search_query=…&sp=EgIQCQ%253D%253D` (solo Shorts) o `&sp=EgQIBBAJ` (solo Shorts del último mes) y apuntar las visitas de los 25 primeros. Si la media no llega a 500 y ninguno pasa de 10.000, otra idea. Si hay muchas casi iguales, otro choque entre Nickel y Dime que nadie haya usado. Si el navegador no va, usar solo las ideas ya medidas de la tabla.
