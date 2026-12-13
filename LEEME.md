# Kit de reels de geopolítica

Motor que genera reels verticales (1080x1920, 30 fps) con globo de satélite, vuelo de cámara continuo, países resaltados con bandera, tarjetas de titular con subrayado al leer, banda de cita, tarjetas de datos, chinchetas, misiles, drones, petroleros, líneas de frente y ficha de líder con hueco para foto.

## Montaje (una vez por chat)

```bash
mkdir -p ~/video && cd ~/video && unzip -q /ruta/kit_reels.zip
pip install --break-system-packages numpy pillow soundfile kokoro-onnx cairosvg
# Modelo de voz Kokoro (no va en el kit por tamaño):
curl -L -o assets/kokoro.onnx https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
curl -L -o assets/voices.bin  https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
```
Necesita ffmpeg y la fuente Inter en `/usr/share/fonts/opentype/inter/` (si falta: `apt-get install -y fonts-inter`, o cambia la ruta en la línea `F = ...` de engine3.py).

## Archivos
- `engine3.py`: el motor. Úsalo tal cual salvo para arreglar fallos.
- `specs.py`: genera `specs/*.json`. Contiene los 5 guiones del 30-11-2026 como ejemplo del formato (historias, líneas, elementos). Copia el estilo para guiones nuevos.
- `specs/*.json`: los 5 guiones ya generados.
- `assets/countries.json`: fronteras de 235 países (códigos ISO de 2 letras en mayúsculas: "ES", "IL", "EE"…).
- `assets/flag_xx.png`: banderas (código en minúsculas: "il", "ee"…).
- `assets/bm_global.jpg` + `europe.jpg`, `reg_me.jpg`, `reg_ea.jpg`: texturas NASA (Europa/Mediterráneo/Israel, Golfo Pérsico, Corea-China-Japón en alta resolución).
- `media/`: imágenes de dominio público (NASA) para tarjetas.

## Uso
```bash
python3 specs.py                               # escribe specs/*.json
python3 engine3.py specs/X.json lines          # textos a locutar (id + texto)
# -> genera cada línea con ElevenLabs y guárdala en v3/<name>/voz/<id>.mp3 (ver «Voz»)
python3 engine3.py specs/X.json audio          # usa voz/*.mp3 (o Kokoro si falta alguno) + música, saca la duración
python3 engine3.py specs/X.json still 3 9 15   # fotogramas de prueba -> v3/X/contact.jpg (mirarlo)
python3 engine3.py specs/X.json part 0 2 & python3 engine3.py specs/X.json part 1 2 & wait
python3 engine3.py specs/X.json final 2        # -> v3/X.mp4
```
Render de un vídeo de 40 s: unos 10 minutos con 2 núcleos.

## Reglas del formato (lo que funciona)
- Duración 30-45 s. Portada en el segundo 0 con gancho en mayúsculas, la palabra clave en rojo.
- 3-4 noticias por vídeo, cada una: vuelo al país → titular real de un medio fiable con fecha → cita o dato → frase de impacto.
- Titulares reales y comprobados (traducidos si hace falta, indicándolo). Nunca inventar citas ni cifras.
- Subtítulos de 3 palabras con palabras clave en rojo; números escritos en cifras en el subtítulo y en letras en el texto hablado.
- Sin logotipos de medios: el motor pone un icono por tipo (agencia, periódico, tele, redes, datos).
- Fotos de líderes: el motor deja un círculo con iniciales; el usuario pasa las fotos después.
- Cierre corto («Sígueme para no perderte nada»).

## Voces alternativas (probadas el 6-12-2026)
Por defecto: Kokoro `em_alex`, velocidad 1.2 (función `Video.tts()` de engine3.py). Si el usuario elige otra, cambia solo `Video.tts()` para que genere cada línea con ella (mantén el recorte de silencios y `timing.json`):
- **Chatterbox multilingüe** (voz B):
  `python3 -m venv v_cb && v_cb/bin/pip install chatterbox-tts`; antes de importar, `import perth; perth.PerthImplicitWatermarker = perth.DummyWatermarker`; luego `ChatterboxMultilingualTTS.from_pretrained(device="cpu").generate(texto, language_id="es")`. Unos 30 s por frase en CPU.
- **Qwen3-TTS** (voz C): `v_qw/bin/pip install qwen-tts`; `Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice", device_map="cpu").generate_custom_voice(text=..., language="Spanish", speaker="ryan")`. Es lenta en CPU y habla despacio: subir el ritmo con `atempo` de ffmpeg.
Ejecuta la voz en su venv como subproceso que escribe los .wav, y deja el motor en el Python del sistema.

## Voz: ElevenLabs, Rodrigo (la elegida por el usuario)
Conector ElevenLabs de Claude. Voz **Rodrigo – Spanish Entertainment Host**, voice_id `Ol36Ik3IUXEnXKMyM7Sr`, modelo `eleven_v4`.
1. `engine3.py spec lines` da los textos (campo `say` si existe; números en letras).
2. Para cada línea: `creative_generate_speech(prompt=texto, voice_id=..., model_id="eleven_v4", generations_count=1)`. Lanza todas las líneas en el mismo turno (llamadas en paralelo) y reutiliza el mismo flow_id. Nunca repitas una llamada para reintentar: cobra otra vez.
3. `creative_get_generations(flow_id, ids)` (hasta 4 por llamada) hasta que estén `completed`; descarga `preview_url` con curl a `v3/<name>/voz/<id>.mp3` (desde el entorno funciona).
4. `engine3.py spec audio`. Si el ritmo es lento, pon `"tempo": 1.08` en el spec (aplica atempo).
Gasto: unos 500 caracteres por vídeo.

## Reglas del usuario (7-12-2026)
- **Lenguaje sencillo**: frases cortas que entienda cualquiera de 15 años. Nada de tecnicismos ni siglas sin explicar (no «JMIC», «Kh-101», «propulsión nuclear» sin más: «un misil de crucero ruso», «un submarino que no necesita salir a repostar»). Si un término es imprescindible, explícalo en 3-4 palabras.
- **Imágenes reales de la noticia** en cada tarjeta siempre que se pueda, con su crédito. Solo imágenes de uso libre: fotos de gobiernos de EE. UU. (dominio público: defense.gov, state.gov, navy.mil, NASA), webs oficiales con licencia CC BY (citar autor) o imágenes que pase el usuario. Nada de fotos de agencias o periódicos (AP, Reuters, EFE…), y no descargues fotos de líderes: van en la ficha con hueco para foto y las pone el usuario. Si no hay imagen libre, usa la animación del mapa.
- **Nombre del canal**: en el spec, `"brand": "<nombre>"` (por defecto G24, el nombre del canal).
- **Logo**: G24, opción A (la G es el globo rojo + «24» blanco, en pastilla oscura). Sale solo arriba a la izquierda en todos los fotogramas (`assets/logo_g24.png`). Foto de perfil: `assets/logo_icono.png`. No lo cambies.
- **Cuenta**: @geo24.news en TikTok (con punto). Desde la v4 no hay cierre de «Sígueme»: el @ va fijo bajo el logo.
- **Cajón rojo y tarjetas, nunca juntos** (13-12-2026): la banda roja de cita y las tarjetas de noticia/dato no pueden
  superponerse jamás; se ve una cosa o la otra. `engine4.py` (función `overlays`) hace que cada pieza termine cuando empieza
  la siguiente y `check` avisa si una queda menos de 2 s. No cambies esto.
- **El globo enseña el sitio del que se habla, nunca el mar** (13-12-2026): cada noticia lleva `"focus"` (país o `[lon, lat]`);
  `g24v4.py` (`focus_cam`) calcula la cámara y deja el sitio en la zona libre sobre las tarjetas, y `engine4.py check`
  (`land_share`) da error si se ve sobre todo mar o si el sitio no sale. Una noticia = un sitio; si hay dos lejanos, se separa.

## Plantilla v4 (11-12-2026): «Las últimas 24 horas», estilo Motion Media
Formato base del canal desde el 11-12-2026. Lo fijo lo pone el motor; cada día solo cambia el guion.
- `engine4.py`: motor v4 (usa las piezas de engine3). Globo oscuro con viñeta, países con su bandera y el bando contrario en rojo,
  subtítulos en caja negra (frase entera, clave en rojo), portada fija «LAS ÚLTIMAS 24 HORAS EN GEOPOLÍTICA» (0-2,4 s),
  tarjetas de 4,2 s como máximo, arcos rojos, @geo24.news fijo bajo el logo, sin cierre de «Sígueme».
- `g24v4.py`: convierte un guion corto (`guiones/AAAA-MM-DD_24h.py`) en spec. Ver el guion del 11-12-2026 como ejemplo.
- Estructura del guion: gancho (1 frase, la noticia más fuerte) → 5-6 noticias del mismo hilo con frase puente → «¿Y España?» → pregunta final.
- Flujo diario:
```bash
python3 g24v4.py guiones/X.py                 # -> specs/X.json
python3 engine4.py specs/X.json lines         # textos para ElevenLabs (Rodrigo, eleven_v4, 1 toma)
# mp3 en v3/X/voz/<id>.mp3 (el plan gratuito limita las generaciones por minuto: ir en tandas de ~12)
python3 engine4.py specs/X.json audio
python3 engine4.py specs/X.json check         # avisos: titulares largos, huecos sin tarjeta, imágenes repetidas
python3 engine4.py specs/X.json sheet 12      # v3/X/sheet.jpg para revisar
python3 engine4.py specs/X.json part 0 2 & python3 engine4.py specs/X.json part 1 2 & wait
python3 engine4.py specs/X.json final 2       # v3/X.mp4
python3 engine4.py specs/X.json post          # texto del post
```
- La cuenta es **@geo24.news** (con punto).
