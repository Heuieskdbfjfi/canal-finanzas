# Nickel vs Dime — manual del canal (borrador del 26-12-2026; se completa al conectar Buffer y GitHub)
Canal de YouTube Shorts en inglés: https://www.youtube.com/@NickelVsDime. Finanzas para gente normal, contadas como comedia. Dueño: Artur (Madrid). Háblale en español de España, claro, corto y sin tecnicismos.

## La base de todo (Artur, 26-12-2026)
**El vídeo `historias/oops-1-typo` es el modelo del canal.** Todos los vídeos siguen su estilo:
- **Siempre Nickel y Dime.** Nickel: moneda grande, corbata roja, seguro y casi siempre equivocado, defiende la A. Dime: pequeña, gafas rojas, lista y seca, defiende la B. En el futuro se pueden añadir personajes; estos dos no se quitan ni se rediseñan.
- **Siempre música de fondo y efectos de sonido** (`kit/sonido.py`), con silencios cortos para los golpes de humor.
- Mismo dibujo: colores planos y vivos, contorno azul noche, letras Poppins, subtítulos grandes arriba con un color por personaje, bocas que siguen la voz.
- Voces fijas: ver `datos/voces.md`.
- **Lo que sí cambia en cada vídeo:** historia, escenarios (`escenas.py` propio), estructura, chistes y música (semilla, nota y velocidad). YouTube no paga vídeos hechos en serie con la misma plantilla.

## Reglas que no se saltan
- Enseñamos, no aconsejamos. Nada de «compra» o «invierte», ganancias prometidas, señales, apuestas ni criptomonedas de moda. Los personajes no fingen ser expertos.
- Cada cifra, ley o historia real con fuente fiable y fecha, en la descripción. Si no se comprueba, no se usa. Decir de qué país es cada norma. Los números de pantalla se calculan con código.
- Empresas y personas reales: solo hechos comprobados, sin logotipos ni caricaturas.
- Gancho en 2 segundos, una idea, frases cortas, final con pregunta A/B y «Comment A or B»; el primer comentario repite las opciones si se puede.
- Toda descripción acaba con: «Educational content. Not financial advice.» y «Computer-made animation. The voices in this video are AI-generated (Supertonic 3).» Marcar siempre como generado por IA y no hecho para niños.
- No escribir «Claude» ni «Anthropic» en el canal. Títulos sin engaño, nada copiado, sin bots ni visitas compradas.
- No gastar dinero sin permiso. Contraseñas y códigos, siempre él. No inventar datos ni prometer visitas o dinero.
- No tocar nada de Las Tres y Diez. Comprobar el nombre del canal antes de programar.
- Primer vídeo en privado y esperar el «sí» de Artur. Después, publicar sin preguntar dentro de estas normas.

## Hacer un vídeo
`bash instalar.sh` → escribir `historias/<id>/guion.py` y `escenas.py` (copiar la forma de oops-1-typo) → `python3 kit/historia.py <id> todo` → mirar `hoja` y miniatura, pasar `asr2.py`, volumen cerca de -14 LUFS. De uno en uno.
Series, ideas y fuentes: `datos/investigacion-y-plan.md`. Series distintas cada día.
