# G24 — Vídeo diario automático (plantilla v4)

Instrucciones para la tarea programada que crea cada día el vídeo «Las últimas 24 horas en geopolítica»
y lo deja en Metricool **pendiente de revisión del usuario**. Léelas enteras antes de empezar.

## Datos fijos
- Repositorio: `guillermobernabeu/g24-reels`, rama `plantilla-v4`. Motor: `engine4.py` + `g24v4.py` (ver LEEME.md, sección v4).
- Zona horaria: Europe/Madrid. Nombre del vídeo: `AAAA-MM-DD_24h` (fecha del día de publicación).
- Voz: ElevenLabs, Rodrigo, voice_id `Ol36Ik3IUXEnXKMyM7Sr`, modelo `eleven_v4`, `generations_count=1`.
- Metricool: marca `geo24news`, blogId `8661202`, timezone `Europe/Madrid`. Redes: TikTok (@geo24.news) e Instagram (@geo24news).
- Publicación: 20:30 hora de Madrid del mismo día.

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
- Sin fotos salvo que el usuario haya dejado imágenes en `media/<nombre>/`.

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
8. Metricool, para las 20:30 de hoy (Madrid):
   - Primero `createScheduledPostForReview` con `reviewers="guillermobernab15@gmail.com"`, `approvalSystem="any"`.
   - Si responde que el plan no permite revisión: `createScheduledPost` con `"draft": true` (queda en borrador en el
     planificador y el usuario lo programa al revisarlo). No lo publiques sin revisión.
   - `info`: `text` = `python3 engine4.py specs/<nombre>.json post`; `media` = [URL pública];
     `providers` = tiktok e instagram; `tiktokData` = {"title": primera línea del post, "isAigc": true};
     `instagramData` = {"type": "REEL", "showReelOnFeed": true, "isAiGenerated": false}.
9. Avisa al usuario con `SendUserMessage`: titular del día, duración, enlace al planificador de Metricool y lo que tiene que
   hacer (aprobar o programar). Envía también el MP4 con `SendUserFile` para que lo vea en el móvil.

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
**No programes en Metricool desde aquí**: lo hace Claude Code en el ordenador del usuario leyendo `cola/` (ver
`CODE_METRICOOL.md`). Avisa al usuario con el titular, las piezas generadas y que Code ya puede programarlas.

Red: los audios se descargan de `elevenlabsusercontent.com` y las imágenes de Wikimedia. Hace falta el entorno
cloud «g24-reels» (permite esos dominios). Las URLs firmadas caducan: si caducan, pide otras con
`creative_get_flow_run_status` (gratis), nunca regeneres la voz.

## Si algo falla
Para en el paso que falle, no gastes más créditos y cuenta al usuario qué ha pasado y qué falta.
