# Cómo se escribe un vídeo de Nickel vs Dime
Cada vídeo es una carpeta `historias/<id>/` con dos archivos. Modelo: `historias/oops-1-typo`.

## guion.py (genera guion.json; ejecutarlo dentro de su carpeta)
- `voces` y `vel`: N narrador, K Nickel, D Dime, más las letras de los secundarios (número de `datos/voces.md`). Color del subtítulo por letra: `SUBC` en `kit/motor.py`.
- `lineas`: `id`, `voz`, `texto` (lo que se dice, números en letra), `sub` (lo que se lee, números en cifra), `despues` (pausa), `efectos` [[nombre, segundo, ...]] y `plano` (dibujo + `p` + cámara `de`/`a` = [x, y, zoom]).
- `p` admite números o curvas [[segundo, valor], ...] contadas desde el inicio del plano.
- Efectos: pop, silbido, boing, caja, pum, error, teclas, papel, mazo, click, tecla, mensaje (`EFX` en `kit/sonido.py`).
- `musica`: dict(estilo=…, semilla=…, tono=0): un estilo distinto en cada vídeo (lista en CLAUDE.md). Efectos: nombres en `kit/efectos/indice.json`. `silencios`: [[línea, segundo, línea, segundo]] para cortar la música antes de un golpe.
- `fin`: pregunta (`|` = salto de línea), A (Nickel), B (Dime), voz y segundos.
- `miniatura`: dibujo y dos líneas de una o dos palabras.

## escenas.py
Funciones `f(c, p, t)` apuntadas en `ES`, con las piezas de `kit/dibujo.py`: `coin` (N o D; caras flat, smug, panic, mad, happy), `bg`, `monitor`, `desk`, `txt`, `rr`, `paper`. `p.boca("K")` mueve la boca con la voz. Las cifras se calculan aquí.
Zona libre: subtítulos arriba (y 270-530). Nada importante por debajo de y 1550 ni pegado al borde derecho.

## Receta
45-55 segundos. Gancho en 2 s, situación, el error o truco, un giro cada 8-10 s, remate con dato y pregunta A/B. Nickel se equivoca, Dime corrige; de vez en cuando al revés. Cambiar de escenario en casi cada línea.

## Órdenes
`voces` graba y comprueba · `tiempos` da los segundos de cada frase · `hoja 1,5,9` saca fotogramas · `todo` monta el vídeo.
