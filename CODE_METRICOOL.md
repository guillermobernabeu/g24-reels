# G24 — Instrucciones para Claude Code: programar la cola en Metricool

Claude (en el proyecto de claude.ai) genera los vídeos y deja en esta rama (`plantilla-v4`) un manifiesto por reel en
`cola/AAAA-MM-DD_24h.json`. Tu trabajo, en el ordenador del usuario, es **programar en Metricool las piezas pendientes**.
No generas vídeos ni gastas créditos de voz.

## Pasos
1. `git pull` de la rama `plantilla-v4`.
2. Para cada `cola/*.json`, recorre `piezas` con `"estado": "pendiente"`:
   - Comprueba que cada URL de `media` responde 200 (`curl -sI`). Si no, sáltala y avisa.
   - Si `fecha` ya ha pasado, no la programes: muévela al siguiente hueco libre del calendario (ver abajo) y anótalo.
   - Comprueba en `getScheduledPosts` que no hay ya un post con el mismo vídeo (evita duplicados).
3. Programa con el conector de Metricool: marca `geo24news`, `blogId` 8661202, zona `Europe/Madrid`.
   - `createScheduledPost` con `"autoPublish": true` y `"draft": false`: **se publica solo**, sin borrador ni revisión
     (lo decidió el usuario el 15-12-2026). Si encuentras en el planificador una pieza G24 en borrador, pásala a autoPublish.
   - Si Metricool responde «You have reached your Metricool account limit» (plan gratuito: 20 publicaciones al mes),
     para, no reintentes y avisa al usuario.
   - `publicationDate` = {`dateTime`: `fecha`, `timezone`: `Europe/Madrid`}; `text` = `texto`; `media` = `media`.
   - Según `tipo`:
     - `reel` y `clip`: `providers` = tiktok + instagram; `tiktokData` = {"title": `titulo_tiktok`, "isAigc": true};
       `instagramData` = {"type": "REEL", "showReelOnFeed": true, "isAiGenerated": false}.
     - `carrusel`: `providers` = instagram; `instagramData` = {"type": "POST"}; `media` = todas las imágenes en orden.
4. Escribe en la pieza `"estado": "programado"`, `"plannerUrl"` y la fecha final. Commit («cola: programado AAAA-MM-DD») y push.
5. Resume al usuario: qué se ha programado y cuándo sale (no tiene que aprobar nada).

## Calendario (Madrid)
- Horas punta (Metricool, dic-2026): 10:00 en laborables es la mejor hora en Instagram y TikTok; antes de programar
  consulta `getBestTimeToPostByNetwork` y usa la hora punta libre más próxima.
- Reel «Las últimas 24 horas»: 20:30 del día D (si ya ha pasado, la siguiente hora punta libre).
- Clips de una noticia: D+1 09:00, D+1 14:00, D+2 09:00, D+2 14:00, D+3 09:00.
- Carrusel: D+1 18:00.
- Como mucho 4 publicaciones al día por red. Si un hueco está ocupado, el siguiente libre de esta lista: 09:00, 14:00, 18:00, 20:30, 22:30.

## Si algo falla
Para, no reintentes en bucle, deja la pieza en `pendiente` y avisa al usuario de qué falló.

## Piezas extra (tandas «es_»)
Los manifiestos `cola/AAAA-MM-DD_es_*.json` son reels sueltos de las tandas que pide el usuario (sin clips ni carrusel).
Se programan igual que un `reel`, a la `fecha` que traen (13:00 de Madrid), para no pisar el reel diario de las 20:30.
