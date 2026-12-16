# G24 — Vídeo diario automático (motor v5, estilo Motion Media)

Instrucciones para la tarea programada que crea cada día el vídeo «Las últimas 24 horas en geopolítica»
y **lo publica Claude a las 20:30 en TikTok desde Chrome** (decidido por el usuario el 16-12-2026: nada de Metricool,
publicación automática, sin enseñárselo antes). Léelas enteras antes de empezar.

**Desde el 16-12-2026 el vídeo diario se hace con el motor v5** (`engine5.py` + `g24v5.py`), copiando el estilo de
@motionmedialabs: globo con bandos (OTAN azul, Rusia rojo), titular fijo por noticia con subrayado rosa, ventana de clips
y caras bajo el titular, subtítulo palabra a palabra arriba y tarjeta final «Seguir». Mucha presencia de caras conocidas
y montaje dinámico. Donde abajo pone `engine4.py`/`g24v4.py`, usa `engine5.py`/`g24v5.py` (mismos comandos).
Ejemplo completo: `guiones/2026-12-16_24h_v5.py`.

## Datos fijos
- Repositorio: `guillermobernabeu/g24-reels`, rama `plantilla-v4`. Motor: `engine4.py` + `g24v4.py` (ver LEEME.md, sección v4).
- Zona horaria: Europe/Madrid. Nombre del vídeo: `AAAA-MM-DD_24h` (fecha del día de publicación).
- Voz: ElevenLabs, Rodrigo, voice_id `Ol36Ik3IUXEnXKMyM7Sr`, modelo `eleven_v4`, `generations_count=1`.
- Redes: TikTok (@geo24.news) e Instagram (@geo24news). **Nada de Metricool** (plan gratuito agotado; decidido 15-16 dic).
- Publicación: 20:30 hora de Madrid del mismo día, en TikTok desde el Chrome del usuario (ver «Publicar en TikTok»).

## Reglas editoriales (no negociables)
- Hilo de fondo: «¿Se acerca Europa a una guerra con Rusia?». Cada vídeo es un capítulo nuevo. Si hay algo más fuerte
  (Ormuz, China-Taiwán), entra como «mientras tanto» dentro del mismo vídeo.
- Estructura: gancho (1 frase, la noticia más fuerte, sin presentación) → 5-6 noticias del mismo hilo unidas con frases
  puente («Y esto llega justo después de…», «Mientras tanto…») → «¿Y España?» (una frase concreta, sin opinar) → pregunta final.
- 60-75 s. Lenguaje que entienda alguien de 15 años; nada de siglas o tecnicismos sin explicar. Números en letras en `text`
  (y en cifras en `caption`).
- Solo noticias de las últimas 24-48 h, comprobadas en la página original (abre la página, no te fíes del resumen del buscador).
  Cita el medio en la tarjeta. Nada de violencia explícita. Ninguna noticia ni vídeo repetido: revisa `guiones/` y `specs/` de días anteriores.
- Puedes inspirarte en los temas de @motionmedialabs, pero el texto es propio y sale de las fuentes originales.
- Una tarjeta o cita cada 3-4 s (que `check` no avise de huecos de más de 6,5 s salvo en el gancho).
- **Cajón rojo (cita) y tarjeta de noticia NUNCA a la vez** (regla del usuario, 13-12-2026). En pantalla hay una cosa o la otra.
  El motor lo garantiza (cada pieza sale antes de que entre la siguiente), pero coloca las citas para que la tarjeta
  anterior y la cita se vean al menos 2 s cada una (`off` de la cita ≥ 2,5 s después de la tarjeta). `check` avisa si no.
  Antes de renderizar, mira en `sheet`/`still` los momentos en que entra cada cita: si ves cajón rojo y tarjeta juntos, no se publica.
- **El globo enseña siempre el sitio del que se habla, nunca el mar** (regla del usuario, 13-12-2026). En cada noticia usa
  `"focus"` (código de país, `"us"`, o `[lon, lat]` de la ciudad) en vez de `cam`: el motor centra y encuadra ese lugar por
  encima de las tarjetas. Si una noticia habla de dos sitios lejanos (Washington y Kiev), sepárala en dos noticias, una por sitio.
  `check` da error si la zona visible del globo es casi toda mar o si el sitio enfocado no se ve. Si el centro cae en el mar
  (ciudades de costa), ajusta `drift` para que el movimiento vaya hacia tierra.
- **Ventana de clips y caras (v5)**: en el gancho y en cada noticia, campo `"media"` (ver docstring de `g24v5.py`): 2-4 piezas
  por noticia que cambian cada ~3 s. Caras de las personas que se nombran (`faces`, foto en `media/people/<nombre>.jpg`),
  clips de vídeo de fuentes oficiales/libres (`media/clips/`, reutiliza los que ya hay) e imágenes de la noticia.
  Clips y caras nuevos con `tools/media5.py` (`clip <nombre> "File:X.webm" <seg>` y `face <slug> "File:X.jpg"`).
  La API de Commons da 429 desde la nube: busca los títulos con WebSearch («site:commons.wikimedia.org …») o en el Chrome
  del usuario, y descarga desde upload.wikimedia.org (eso sí funciona). Si falta algo, `g24v5.py` lo omite y avisa: el
  vídeo no se retrasa por una foto.

## Pasos
1. Clona la rama, instala `pip install --break-system-packages soundfile`. Mira los guiones de los 5 días anteriores.
2. Busca y comprueba las noticias. Escribe `guiones/<nombre>.py` copiando la forma de `guiones/2026-12-11_24h.py`
   (cabecera con las fuentes y su fecha).
3. `python3 g24v4.py guiones/<nombre>.py` → `python3 engine4.py specs/<nombre>.json check` hasta que no haya avisos importantes.
4. Voz: `python3 engine4.py specs/<nombre>.json lines`. Crea un flow de ElevenLabs (`creative_create_flow`) y genera cada línea
   una sola vez, **en tandas de 12 como máximo por minuto** (el plan gratuito corta a partir de ~14 por minuto).
   Si una llamada falla por límite, espera 60 s y lanza solo las que fallaron. Nunca repitas una que funcionó.
   Descarga cada `preview_url` con curl a `v3/<nombre>/voz/<id>.mp3`. Si ElevenLabs dice que no quedan créditos, para y avisa.
5. `python3 engine4.py specs/<nombre>.json audio` → `sheet 12` → mira `v3/<nombre>/sheet.jpg` (textos sin cortar, nada tapado).
6. Render: `export G24_CRF=24` (la compresión se aplica al renderizar las partes, no en `final`), luego
   `python3 engine4.py specs/<nombre>.json part 0 2 & python3 engine4.py specs/<nombre>.json part 1 2 & wait` y
   `python3 engine4.py specs/<nombre>.json final 2` (el MP4 tiene que quedar por debajo de 40 MB; con CRF 24 ≈ 20 MB).
7. Copia el MP4 a `videos/<nombre>.mp4`, haz commit del guion, el spec y el vídeo en `plantilla-v4` y push.
   URL pública: `https://raw.githubusercontent.com/guillermobernabeu/g24-reels/plantilla-v4/videos/<nombre>.mp4`.
8. Publicación: ver «Publicar en TikTok» abajo (la hace la tarea de las 20:25). Nada de Metricool.
9. Avisa al usuario: titular del día, duración y que sale a las 20:30. Envía también el MP4.

## Publicar en TikTok (20:30, desde el Chrome del usuario)
1. `select_browser` → el Chrome del Mac («Browser 1»). `tabs_context_mcp`, abre una pestaña nueva en
   `https://www.tiktok.com/tiktokstudio/upload`.
2. Sube el vídeo con `javascript_tool` (el MP4 se baja de GitHub, que permite CORS):
   ```js
   const r = await fetch('https://raw.githubusercontent.com/guillermobernabeu/g24-reels/plantilla-v4/videos/<nombre>.mp4');
   const f = new File([await r.blob()], '<nombre>.mp4', {type: 'video/mp4'});
   const inp = document.querySelector('input[type=file]'); const dt = new DataTransfer(); dt.items.add(f);
   inp.files = dt.files; inp.dispatchEvent(new Event('change', {bubbles: true}));
   ```
3. Espera a que termine de subir. Descripción = `python3 engine5.py specs/<nombre>.json post` (TikTok admite 4.000
   caracteres). Marca «contenido generado por IA» si aparece la opción. Pulsa «Publicar».
4. Comprueba en `https://www.tiktok.com/tiktokstudio/content` que aparece y apunta el enlace.
5. Si TikTok pide iniciar sesión, un captcha o cualquier verificación, para y avisa al usuario (no lo hagas tú).
Instagram: aún sin vía automática (no hay conector y Chrome no sube vídeos a instagram.com de forma fiable). El usuario lo
sube a mano si quiere.

## Sistema de producción (desde el 11-12-2026): una locución, muchas piezas
Sustituye a los pasos 7-9 de arriba. La voz (ElevenLabs, plan gratuito: 10.000 caracteres al mes) es lo único que gasta
créditos; el render es gratis. Cada locución tiene que dar el máximo de publicaciones.

Ahorro de voz:
- Guion de ~60 s (unos 1.100 caracteres). Antes de locutar, cuenta los caracteres de `lines` y compáralos con lo que queda
  (`account_get_usage`). Si no llega, para y avisa.
- Nunca relocutes una frase que ya existe: los mp3 de cada día se guardan en `voz/<nombre>/`.

Paso de imágenes (entre el guion y el render):
- Para cada tarjeta, busca una imagen real de la noticia solo de uso libre (gobierno de EE. UU., Wikimedia Commons, CC BY con
  autor). Guárdala en `media/<nombre>/` con su `credit` (campos `image` y `credit` de la tarjeta `news`) y apunta origen y licencia
  en `media/<nombre>/creditos.txt`. Descarga con la API de Commons y `upload.wikimedia.org/.../thumb/.../1280px-<archivo>`
  (thumb.wikimedia.org está bloqueado; si da 429, espera 30-60 s). Las tarjetas `stat` no llevan foto. Nada de agencias, periódicos ni fotos de líderes.
- Las que no consigas, pídeselas al usuario en un solo mensaje: noticia, qué imagen, nombre de archivo y carpeta.
  Si no llegan a tiempo, la tarjeta va sin foto (animación del mapa) y el vídeo no se retrasa.

Piezas extra (0 caracteres de voz):
```bash
python3 g24extra.py specs/<nombre>.json clips kal est ger      # 3 noticias más fuertes -> specs/<nombre>_clip_<id>.json
python3 g24extra.py specs/<nombre>_clip_kal.json render        # -> v3/<nombre>_clip_kal.mp4 (15-25 s); igual con los demás
python3 engine4.py specs/<nombre>_clip_kal.json sheet 6        # revisar
python3 g24extra.py specs/<nombre>.json carousel               # -> v3/<nombre>/carrusel/*.jpg (revisar _sheet.jpg)
python3 g24extra.py specs/<nombre>.json publish kal est ger    # videos/, carruseles/, voz/ y cola/<nombre>.json
```
Después: commit de guion, specs, `videos/`, `carruseles/`, `voz/` y `cola/` en `plantilla-v4` y push.
Las piezas extra ya no van a Metricool (16-12-2026). Se publican en TikTok desde Chrome igual que el reel, en horas punta
(10:00 de Madrid en laborables), solo si el usuario lo pide.

Red: los audios se descargan de `elevenlabsusercontent.com` y las imágenes de Wikimedia. Hace falta el entorno
cloud «g24-reels» (permite esos dominios). Las URLs firmadas caducan: si caducan, pide otras con
`creative_get_flow_run_status` (gratis), nunca regeneres la voz.

## Si algo falla
Para en el paso que falle, no gastes más créditos y cuenta al usuario qué ha pasado y qué falta.
