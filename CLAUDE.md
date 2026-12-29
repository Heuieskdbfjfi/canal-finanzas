# Nickel vs Dime — manual del canal (26-12-2026)
Canal de YouTube Shorts en inglés: https://www.youtube.com/@NickelVsDime. Finanzas para gente normal, contadas como comedia. Dueño: Artur (Madrid). Háblale en español de España, claro, corto y sin tecnicismos.

## La base de todo (Artur, 26-12-2026)
**El vídeo `historias/oops-1-typo` es el modelo del canal.** Todos los vídeos siguen su estilo:
- **Siempre Nickel y Dime.** Nickel: moneda grande, corbata roja, seguro y casi siempre equivocado, defiende la A. Dime: pequeña, gafas rojas, lista y seca, defiende la B. En el futuro se pueden añadir personajes; estos dos no se quitan ni se rediseñan.
- **Siempre música de fondo y efectos de sonido, y variados** (Artur, 27-12-2026: la música de antes se hacía repetitiva y quiere vídeos más fáciles de ver, más entretenidos y con más ritmo). Un estilo de música distinto en cada vídeo, sin repetir el de los dos anteriores; silencios cortos para los golpes de humor. Ver «Sonido y ritmo».
- Mismo dibujo: colores planos y vivos, contorno azul noche, letras Poppins, subtítulos grandes arriba, con la palabra que suena dentro de una ficha del color del personaje, bocas que siguen la voz.
- Voces fijas: ver `datos/voces.md`.
- **Lo que sí cambia en cada vídeo:** historia, escenarios (`escenas.py` propio), estructura, chistes y música (estilo y semilla). YouTube no paga vídeos hechos en serie con la misma plantilla.

## Plan viral (29-12-2026): leer `datos/plan-viral.md` antes de cada guion
Manda en guion y final sobre este manual, `kit/GUION.md` y el texto de las tareas automáticas. Lo demás (Nickel y Dime, voces, dibujo, música, efectos y normas de contenido) no cambia. Solo para Shorts nuevos; lo programado no se toca.
- **Nickel y Dime en pantalla y en desacuerdo antes del segundo 3.** El desastre, primero; empresa, año y país, escritos y no dichos; una cifra cada vez. 28-40 s.
- **Prueba de finales** (Artur aprobó el 29-12-2026 quitar la pregunta en la mitad de los Shorts nuevos): una mitad sin tarjeta A o B (`bucle=1` en `fin`); la otra la mantiene, pero en 2 segundos (`tras=.15, seg=.55`). Apuntarlo en `publicados.json`, campo `final`: `bucle` o `corto`.

## Reglas que no se saltan
- Enseñamos, no aconsejamos. Nada de «compra» o «invierte», ganancias prometidas, señales, apuestas ni criptomonedas de moda. Los personajes no fingen ser expertos.
- Cada cifra, ley o historia real con fuente fiable y fecha, en la descripción. Si no se comprueba, no se usa. Decir de qué país es cada norma. Los números de pantalla se calculan con código.
- Empresas y personas reales: solo hechos comprobados, sin logotipos ni caricaturas.
- Gancho en 2 segundos, una idea, frases cortas, final con pregunta A/B y «Comment A or B», salvo en los de la prueba de finales; el primer comentario repite las opciones si se puede.
- Toda descripción acaba con: «Educational content. Not financial advice.» y «Computer-made animation. The voices in this video are AI-generated (Supertonic 3).» Marcar siempre como generado por IA y no hecho para niños.
- No escribir «Claude» ni «Anthropic» en el canal. Títulos sin engaño, nada copiado, sin bots ni visitas compradas.
- No gastar dinero sin permiso. Contraseñas y códigos, siempre él. No inventar datos ni prometer visitas o dinero.
- No tocar nada de Las Tres y Diez. Comprobar el nombre del canal antes de programar.
- **Artur ya dio el «sí» (26-12-2026):** publicar sin preguntar, dentro de estas normas.

## Hacer un vídeo
`bash instalar.sh` → leer `datos/plan-viral.md` → escribir `historias/<id>/guion.py` y `escenas.py` (copiar la forma de oops-1-typo) → `python3 kit/historia.py <id> todo` → mirar `hoja` y miniatura, pasar `asr2.py`, volumen cerca de -14 LUFS. De uno en uno.
Series, ideas y fuentes: `datos/investigacion-y-plan.md`. Series distintas cada día.

## Sonido y ritmo (27-12-2026)
- Música: `kit/musica.py`, instrumentos reales (GeneralUser GS, permite uso comercial) y composición propia. En el guion: `musica=dict(estilo="funk",semilla=5)`. Estilos: atraco, funk, disco, swing, western, trap, bossa, mision, mambo. El pulso se ajusta solo a los cortes y la pieza cambia de parte con la historia. En el largo, un estilo por capítulo.
- Efectos: `kit/efectos/` (grabaciones de dominio público CC0 y golpes musicales). En el guion: `["caja",segundo,volumen]`. Nombres en `kit/efectos/indice.json`; los de comedia: trombon, platillo, chan, pizzi, orquesta, redoble, grillos, susto, bocina, frenazo, cristal, portazo. Un remate por chiste, no todos a la vez, y nunca un efecto largo encima de una palabra clave.
- Imagen: `kit/ritmo.py` lo hace solo: saltos de encuadre con cada frase, golpe de cámara y chispas con caja/pum, barridos entre escenas y palabra resaltada. Un plano con `suave=1` no se mueve.
- `python3 kit/historia.py <id> audio` cambia solo el sonido. Voz unos 10 dB por encima de la música. El asistente no oye: comprobar con el reconocedor que se entiende cada frase sobre el vídeo acabado.
- Voces: Artur probó otras gratis (Kokoro) y prefiere las de siempre. No volver a proponerlo.
- Sustituir un vídeo ya programado: en Studio hay que subirlo otra vez, programarlo y dejar el antiguo en privado.

## Vídeo largo (6-8 minutos, horizontal)
Modelo: `historias/largo-1-hoover`. Una sola historia real que va a más, contada como comedia; Nickel hace de quien mete la pata. `python3 kit/largo.py <id> voces | subs | hoja planos 0:24 | todo | cap`. Piezas de dibujo en `kit/atrezo.py`. En el guion, "@linea+0.3" coloca un cartel justo cuando se dice. Sale un escenario nuevo cada 3-6 segundos, música distinta en cada capítulo, subtítulos abajo y 9-15 segundos finales con la pregunta A/B y huecos para la pantalla final de YouTube.
Se sube en YouTube Studio como vídeo normal, con capítulos y fuentes en la descripción y con la miniatura antes de que salga. Pantalla final: plantilla «2 vídeos», inicio 6:00 o cuando empiece la pregunta, arrastrarlos a los huecos; YouTube solo permite enlaces entre y=140 y y=915. GitHub tarda unos minutos en servir un archivo cambiado: bajar con el enlace del commit y comprobar el tamaño.

## Cuando Artur escriba «haz vídeos» o «vídeos finanzas»
1. **Estadísticas:** Buffer `list_posts` con `includeMetrics` del canal; completar con YouTube Studio en el navegador de la app si hace falta. Una fila por vídeo en `datos/estadisticas.csv` y lo aprendido en `datos/aprendizajes.md`. Con menos de 10 vídeos o menos de 48 h publicados, no sacar conclusiones.
2. **Aprender de los datos** (encargo de Artur, 26-12-2026): elegir temas, ganchos y series según lo que mejor funcionó antes; repetir lo que retiene, no la misma historia, y dejar uno de cada cuatro vídeos para probar algo nuevo. Decir siempre en qué dato se basa.
   **Ideas nuevas** que no repitan historia, giro ni estructura (`datos/publicados.json`). Comprobar los datos antes de escribir.
3. **Hacer los vídeos que falten para cubrir los dos o tres días siguientes a dos por día**, de series distintas, y revisarlos.
4. `bash kit/subir.sh <id>` y programarlos en YouTube Studio (`kit/studio.js`), con su miniatura. Cuando hayan salido, escribir el primer comentario con las opciones A y B (campo `comentario` del guion) desde youtube.com, con la cuenta Nickel vs Dime. Al empezar cada encargo, hacerlo con los que ya hayan salido y no lo tengan.
5. Guardar: `publicados.json`, `git add -A`, commit y push a main. Contar en pocas líneas qué sale, a qué hora y qué cambia. Los lunes, añadir un resumen corto de la semana.
«estadísticas» = solo el paso 1. «para» = no publicar más: quitar lo programado y no publicado de este canal en YouTube Studio (dejarlo en privado), apagar las dos tareas programadas del canal («Vídeos de Nickel vs Dime» y «Subida a YouTube de Nickel vs Dime»), quitarlo del «Vigilante de los tres canales», y decirlo.

## Automático (Artur, 28-12-2026: «tú sigues con los 2 vídeos diarios, de vez en cuando vídeo largo… no me preocupo de nada»)
Tres tareas programadas llevan el canal solas (Artur, 29-12-2026: «que no pase esto nunca más, no quiero fallos»):
- **Producción** (días impares, por la mañana, sin su ordenador): cubre los cuatro días siguientes. Deja cada vídeo, el de las 17:00 y el de las 22:00, en la rama `subidas` y en `publicados.json` con el estado «LISTO PARA STUDIO fecha hora».
- **Subida** (cada día, necesita su ordenador encendido con la app abierta): programa en Studio todo lo que esté «LISTO PARA STUDIO», no solo lo de hoy, para que un día sin ordenador no deje un hueco, y pone miniaturas y primeros comentarios.
- **Vigilante de los tres canales** (cada noche a las 22:47, sin su ordenador; aprobado por Artur el 29-12-2026): comprueba que han salido los vídeos del día y que mañana está cubierto, y avisa si hay que encender el ordenador y antes de qué hora.
- Vídeo largo: uno por semana como mucho, desde que haya diez Shorts publicados.
- Dos sesiones pueden tocar el repositorio: `git pull --rebase` antes de guardar y nunca forzar el push de main.

## Publicar
- **Dos Shorts al día, de series distintas, a las 17:00 y a las 22:00 de Madrid (11:00 y 16:00 en Nueva York), sin pagar. Los dos por YouTube Studio,** gratis y sin límite diario, desde el navegador de la app (`kit/studio.js`, pasos dentro; ventana 1300x1000). Artur pidió 13:00 y 20:30 y luego dejó la hora en manos del asistente (27-12-2026). Se cambian solo si lo piden los datos, y se le dice.
- **Comprobar siempre el nombre del canal antes de subir:** ese navegador tiene abiertas las cuentas de los tres canales. Se cambia en el menú del avatar > «Cambiar de cuenta» (entrar por la dirección da «No tienes permiso»). Al acabar, dejar la que estaba.
- **Buffer, cerrado desde el 29-12-2026:** el plan gratis ya no publica en YouTube (límite 0 al día), y antes hizo fallar el vídeo del 28 a las 22:00. Solo sirve para mirar qué ha salido y sus cifras: organización 6b2ed68683bf5bf96a63a941, canal 6b2f916301be4a856c057b96. Sus borradores son copias de vídeos ya subidos: no publicarlos.
- Para cambiar la hora de un vídeo ya programado en Studio: Contenido > Shorts > clic en «Programado», elegir la hora en la lista y Programar. Pasar el ratón por encima enseña la hora guardada.
- YouTube limita las miniaturas por día sin verificación del canal (el 26-12-2026 entraron 4 y a las 2:10 del 27 seguía bloqueado: esperar 24 h). Repartirlas; la verificación solo la hace Artur y no hace falta de momento.
- **La configuración del canal la lleva el asistente (Artur, 26-12-2026); él solo pide vídeos.** Avisarle solo si hace falta su contraseña, un gasto o algo que no se pueda deshacer. País de residencia: España (puesto el 26-12-2026). No cambiarlo a EE. UU.: según la ayuda de YouTube no influye en las recomendaciones y sí cuenta para el programa de ingresos.
- Canal en YouTube: UCCIS883xcYd4ED3S0w2NL8Q. Metricool está ocupado por el otro canal.
- Foto y banner: `marca/`. Los vídeos se dejan en la rama `subidas` hasta que estén publicados.

## Dinero (ayuda de YouTube, 25-12-2026)
Desde el 1-2-2027: 1.000 suscriptores y además 8.000 horas en 365 días o 20 millones de visitas de Shorts en 90 días; y para cobrar por Shorts cada mes, 10 millones en los últimos 90 días. Después de los diez primeros Shorts, proponer un vídeo largo por semana.
