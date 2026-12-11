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
6. Render: `python3 engine4.py specs/<nombre>.json part 0 2 & python3 engine4.py specs/<nombre>.json part 1 2 & wait`,
   luego `G24_CRF=24 python3 engine4.py specs/<nombre>.json final 2` (deja el MP4 por debajo de 40 MB).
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

## Si algo falla
Para en el paso que falle, no gastes más créditos y cuenta al usuario qué ha pasado y qué falta.
