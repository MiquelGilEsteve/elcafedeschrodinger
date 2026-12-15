# Instrucciones para Claude — repositorio del publicador de @elcafedeschrodinger

Este repositorio publica **automáticamente** en Instagram (sin revisión de Miquel: lo decidió el 2026-11-09). Lo que se suba a `main` en `posts/` sale publicado a su hora. Máximo cuidado con datos, ortografía y licencias de las fotos.

Las reglas de contenido (estilo IMPACTO, rigor, titulares, horarios, registro) están en la guía del proyecto de claude.ai «Cuenta Instagram tecnología»: `claude/guia.md` y `claude/fuentes.md`.

## Estilo pedido por Miquel (2026-11-09) — manda sobre la guía
- **Todos los posts sensacionalistas, pero verdaderos.** Ya no «1 de cada 3»: SIEMPRE titular de máximo impacto en la portada.
  Técnicas: la cifra más llamativa primero (62 %, 481 m, 4.100 millones de años), «por primera vez», récords, contrastes, consecuencias concretas.
  Ejemplo: mejor «Los expertos dan un *62 %* de probabilidad a un desastre causado por la IA antes de 2050» que «Dicen que la IA podría acabar con la humanidad. Esto es lo que dicen los datos».
  Límites que no cambian: cada cifra verificada en la fuente original; si un dato tiene letra pequeña (definiciones, condiciones), se cuenta en la diapositiva 2 o 3; nada falso ni engañoso; en salud, nada alarmista (Meta lo penaliza).
- **Portada SIEMPRE con foto real** si existe alguna con licencia libre que muestre el tema o algo directamente relacionado (lugar, objeto, nave, animal, máquina). Para temas abstractos (IA, matemáticas…), una foto real relacionada (p. ej. un superordenador de la NASA). Nunca fotos de personas famosas, de películas o de medios.
- Truco Wikimedia: `https://commons.wikimedia.org/wiki/Special:FilePath/<Nombre_del_archivo.jpg>` redirige al archivo original (GitHub sigue la redirección). Comprobar antes la licencia en la página del archivo.

## Reels con voz (desde el 2026-11-29; formato pedido por Miquel)
- Cada post genera un Reel con **voz en off** (`img/reel.mp4`, 1080×1920, 50-85 s) y su portada `img/reel_portada.jpg`. Lo hace `scripts/preparar.py` con `render/reel_voz.py` + `render/reel_voz.html`; lo publica `scripts/publicar.py` justo después del carrusel como Reel normal (también en el feed).
- Voz: **Brian** (`en-US-BrianMultilingualNeural`, velocidad `+8%`), elegida por Miquel. Es la voz gratuita de Microsoft (paquete `edge-tts`). Subtítulos palabra a palabra arriba, escenas animadas sincronizadas con la voz y, al final, la llamada (móvil dibujado con la pregunta como comentario y «Seguir»).
- Si la voz falla, se hace el Reel antiguo sin voz (frases fijas) y se avisa en el log. `"reel_voz": false` fuerza el Reel antiguo; `"reel": false`, sin Reel.
- **Escribe siempre un guion `reel_voz` en post.json** (si falta, la voz lee las 5 diapositivas tal cual, que queda peor). Estructura (estudiada de un Reel viral, ver la guía del proyecto `claude/formato_reels_explicativo.md`):
  1. **Gancho (0-6 s)**: comparación o cifra sorprendente + algo que no se resuelve hasta el final («Pero hay un detalle…»).
  2. **Contexto**: qué es y dónde, con UN dato grande.
  3. **Mecanismo**: problema → solución → matiz honesto («Ojo: …»).
  4. **Historia / giro** y **presente** (si algo es un proyecto o no está confirmado, decirlo).
  5. **Cierre circular**: vuelve al gancho y lo resuelve.
  6. La llamada se añade sola con `pregunta` (o la última pregunta del pie): «<pregunta> Te leo en los comentarios.»
  Unas 150-190 palabras (60-80 s). Frases cortas, para ser dichas en voz alta: números como se dicen, sin siglas raras, sin paréntesis. Mismas reglas de rigor que los carruseles.
- Formato:
  ```json
  "reel_voz": {"pregunta": "¿…?", "bloques": [
    {"texto": "Este problema lleva *167* años sin resolverse…",
     "visuales": [{"tipo": "cifra", "valor": "167", "texto": "años sin resolver"},
                  {"tipo": "cifra", "al": "millón", "valor": "1.000.000 $", "contar": false, "texto": "premio"}]},
    {"texto": "…", "visual": {"tipo": "imagen", "diapositiva": 1, "titulo": "Riemann, 1859"}}]}
  ```
  - `*palabra*` en `texto` = palabra clave en recuadro amarillo en los subtítulos (1-2 por frase).
  - Un bloque lleva `visual` o varios `visuales`; cada uno empieza cuando se dice su palabra `al` (si no, se reparten). Los `items` también aceptan `al`.
  - Tipos: `imagen` (`diapositiva`: N usa su foto descargada o su dibujo; o `foto` local), `svg` (dibujo propio 1080×900, mismo estilo que las diapositivas), `cifra` (`valor` cuenta hacia arriba si es número; `texto`, `sub`, `color` verde/rojo), `barras` (`items` con `etiqueta` y `valor`), `lista` (`items`), `sellos` (`items`, `estilo` "ok"/"no"), `contraste` (2 `items`, verde y rojo). Comunes: `titulo`, `fuente` (sale en pequeño), `zoom`.
  - Cambia de escena cada 3-6 s: algo tiene que moverse en pantalla casi cada segundo.
- Probar en local: `python scripts/preparar.py` (necesita ffmpeg, Playwright y `pip install edge-tts`; la sesión necesita acceso al dominio `speech.platform.bing.com`). Revisar fotogramas con `ffmpeg -ss 5 -i posts/<id>/img/reel.mp4 -frames:v 1 f.png`. Después **borrar** `img/` y `pie.txt` antes de subir.
- El resultado de la publicación queda en `publicado.json` (`reel_id` o `reel_error`).

## Añadir una publicación
**Antes de buscar temas, mira la sección «Temas pedidos por Miquel» de `docs/guia.md`: si hay un tema asignado a hoy, ese tiene prioridad.**
0. **La carpeta `posts/` es también el registro de lo ya publicado** (los que tienen `publicado.json`): no repitas tema ni categoría del día anterior mirando ahí y en el registro de la guía. Primera publicación real: 2026-11-09, «La IA y el fin de la humanidad: los datos» (categoría IA).
   **Antes de nada, mira la cola** (`posts/*/post.json` sin `publicado.json`): si ya hay un post para la franja de hoy (España o LATAM), no prepares otro para esa franja; prepara solo la que falte. Ejemplo: el martes 2026-11-10 la franja de España (14:00) ya la ocupa la Voyager, así que ese día solo se prepara el post de LATAM.
1. Carpeta `posts/AAAA-MM-DD_<es|latam>_<tema>/` con un `post.json` (formato en README.md). Campos clave:
   - `publicar`: fecha y hora ISO **con desfase**. España: `+01:00` en horario de invierno, `+02:00` en verano. LATAM: 20:00 de Ciudad de México = `T20:00:00-06:00`.
   - `audiencia`: `ES` o `LATAM`.
   - `diapositivas` (5) con `texto`, y `svg` en todas (ilustración de reserva). Donde haya foto real: `foto_url`, `credito` y, si hace falta, `foto_pos` (p. ej. `"center 8%"`).
   - `story` y `pie` (≤ 2200 caracteres, ≤ 30 hashtags, siempre `#elcafedeschrodinger`).
   - La story usa sola la foto de la portada (con su `foto_pos`); se puede cambiar con `foto_url`/`foto_pos` propios dentro de `story`. Si falta `img/story.jpg`, GitHub rehace solo la story.
   - `story_auto`: `false` mientras la cuenta sea de creador (la API solo publica stories en cuentas de empresa).
2. **Fotos reales (`foto_url`)**: desde la sesión de Claude no se pueden descargar, pero GitHub Actions sí. Hay que dar la URL directa del archivo:
   - NASA Photojournal: abrir con WebFetch `https://science.nasa.gov/photojournal/<titulo>/` y usar el JPG de resolución completa: `https://assets.science.nasa.gov/content/dam/science/psd/photojournal/pia/piaNN/piaNNNNN/PIANNNNN.jpg`. (La antigua `photojournal.jpl.nasa.gov/jpeg/...` ya no funciona.)
   - Wikimedia Commons: la URL `https://upload.wikimedia.org/...` del archivo original, comprobando la licencia en la página del archivo (dominio público, CC BY o CC BY-SA; nunca NC).
   - Si la descarga falla, GitHub usa el `svg` y no muestra el crédito.
3. Probar el render en local antes de subir (con `svg`): `python scripts/preparar.py` y revisar `posts/*/img/*.jpg`; después **borrar** `img/` y `pie.txt` para que GitHub lo renderice con las fotos.
4. `git add`, commit y `git push origin main`. El workflow arranca solo.
5. Comprobar que el run terminó bien: `curl -s https://api.github.com/repos/MiquelGilEsteve/elcafedeschrodinger/actions/runs?per_page=1`; luego `git pull` y revisar visualmente `posts/<id>/img/01.jpg` (¿salió la foto?, ¿encuadre?, ¿texto legible?). Si algo está mal: corregir, borrar `img/` y volver a subir.

## Borradores
- Un `post.json` con `"borrador": true` se renderiza (con fotos) pero NO se publica. Sirve para enseñarle la imagen a Miquel antes. Al aprobarlo: quitar `borrador` y ajustar `publicar`. Cuenta como franja ocupada.

## Rehacer o anular un post
- Rehacer imágenes: borrar `posts/<id>/img/` y subir.
- Anular: borrar la carpeta del post antes de su hora.
- Un post ya publicado tiene `publicado.json`: no tocarlo.
- Puntualidad (desde el 15-dic-2026): el cron de GitHub se retrasa horas, así que tres tareas programadas de Claude lanzan el workflow (`gh workflow run publicar.yml`) a las horas de publicación: España a las 12:01, 14:01, 19:01 y 21:01 (y jueves 20:46) de Madrid, y LATAM a las 20:01 de Ciudad de México. Si cambian los horarios de la guía, hay que cambiar también esas tareas.
- Si la hora de un post pasó hace más de 24 h, no se publica solo (cambiar `publicar`). El margen era de 6 h; se amplió el 12-dic-2026 porque GitHub retrasaba el cron varias horas y se perdían posts.

## Commits
Autor: Miquel Albert <MiquelGilEsteve@users.noreply.github.com>. Terminar el mensaje con las líneas de atribución de Claude que indique la sesión.
