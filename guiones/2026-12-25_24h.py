# Guion G24 v5 — Las últimas 24 horas en geopolítica, 25 de diciembre de 2026
# Hilo de fondo: ¿se acerca Europa a una guerra con Rusia?
# Fuentes comprobadas (abiertas el 25-12-2026):
#  Euronews, 25-12 (12:35 CET): Stubb: el objeto derribado el 23-12 era «highly likely a Russian KH-101 cruise missile and it contained explosives»;
#   «we have no reason to believe that this was a deliberate directed act against Finland»; frontera de 1.340 km, en la OTAN desde 2023
#  AFP vía Kyiv Post, 25-12 (13:45 Kiev): la violación del espacio aéreo duró unos 35 minutos; Peskov no comenta hasta que haya una investigación
#  Kyiv Post (con The Moscow Times), 25-12 (15:45 Kiev), e Infobae, 25-12 (13:17 UTC): decreto de Putin: 286.000 reclutas de 18 a 30 años en 2027,
#   25.000 más que en 2026 (≈10 %); Andréi Kartapólov (comité de Defensa de la Duma) había atribuido la subida a unidades nuevas para cubrir
#   la frontera con Finlandia
#  Euronews, 25-12 (act. 12:36 CET): segundo día de tregua; sin ataques de largo alcance; 2 muertos y 6 heridos en Donetsk; Rusia denuncia 3.210
#   violaciones en 24 h; Kyiv Post, 25-12 (14:06 Kiev): Ucrania denuncia más de 100; la tregua acaba a las 23:01 de Kiev (21:01 UTC, 22:01 en Madrid);
#   próximas: Año Nuevo y Navidad ortodoxa
#  Kyiv Post (con L'Echo y Belga), 25-12 (12:40 Kiev): la inteligencia belga avisa a cuatro empresas de defensa (FN Herstal, Aerial Solutions, BATS y otra)
#   de un riesgo «inminente» de incendios provocados o ataques con drones; OCAM sube el nivel de amenaza; no detalla el origen
#  Bloomberg vía Kyiv Independent, 25-12 (12:52 UTC): Trump: «We're going to help get them some Patriot missiles. They need them desperately»;
#   sin cantidades ni fechas
#  Infobae España, 24-12 (20:17 UTC): mensaje de Navidad de Felipe VI: «incertidumbre, tensiones, amenazas híbridas»
#  Imágenes (Wikimedia Commons, uso libre): media/2026-12-25_24h/creditos.txt, media/clips/creditos.txt, media/people/creditos.txt

PIHTI = [25.90, 63.45]
MOSCU = [37.62, 55.75]
KIEV = [30.52, 50.45]
SLOV = [37.60, 48.85]
HERSTAL = [5.63, 50.67]
MADRID = [-3.70, 40.42]

P = lambda n, r, f, **k: dict(name=n, role=r, flag=f, **k)
PUTIN = P("Vladimir Putin", "Presidente de Rusia", "ru")
ZEL = P("Volodímir Zelenski", "Presidente de Ucrania", "ua", photo="media/people/volodimir_zelenski.jpg")
RUTTE = P("Mark Rutte", "Jefe de la OTAN", "nl")
STUBB = P("Alexander Stubb", "Presidente de Finlandia", "fi")
TRUMP = P("Donald Trump", "Presidente de EE. UU.", "us")
REY = P("Felipe VI", "Rey de España", "es")

GUION = {
    "name": "2026-12-25_24h",
    "hook": {
        "cam": [28, 61, 1500], "drift": [-2, 1, 1.2],
        "countries": ["fi"], "enemy": ["ru"],
        "lines": [
            {"text": "Lo que derribó Finlandia era, muy probablemente, un misil ruso. Y llevaba explosivos.",
             "caption": "Lo que derribó Finlandia era, muy probablemente, un misil ruso. Y llevaba explosivos.",
             "keys": ["Finlandia", "misil", "explosivos."]},
        ],
        "media": [
            {"image": "media/2026-12-24_24h/hornet.jpg", "label": "Caza F/A-18 finlandés · archivo", "src": "WIKIMEDIA"},
            {"faces": [STUBB, PUTIN]},
        ],
    },
    "stories": [
        {
            "id": "fin", "place": "Finlandia", "focus": PIHTI, "zoom": 2100, "drift": [1.0, -0.5, 1.1],
            "countries": ["fi"], "enemy": ["ru"],
            "pins": [{"lon": 25.90, "lat": 63.45, "label": "PIHTIPUDAS", "sub": "Aquí lo derribaron", "at": 0.6}],
            "lines": [
                {"text": "Lo ha dicho hoy su presidente. El misil pasó unos treinta y cinco minutos dentro de un país de la OTAN.",
                 "caption": "Lo ha dicho hoy su presidente. El misil pasó unos 35 minutos dentro de un país de la OTAN.",
                 "keys": ["presidente.", "35", "OTAN."],
                 "card": {"type": "news", "outlet": "Euronews", "kind": "tv", "date": "25 DIC 2026", "translated": True,
                          "headline": "Finlandia dice que el objeto no tripulado que derribó era probablemente un misil ruso",
                          "keys": ["probablemente", "misil ruso"]}},
                {"text": "Pero no cree que fuera un ataque a propósito. El Kremlin no comenta hasta que se investigue.",
                 "keys": ["no", "propósito.", "Kremlin"]},
            ],
            "media": [
                {"faces": [STUBB]},
                {"clip": "media/clips/tu95.mp4", "ss": 4, "label": "Bombardero ruso Tu-95, 2021", "src": "MIL.RU"},
                {"image": "media/2026-12-16_24h/fi.jpg", "label": "Frontera Finlandia-Rusia", "src": "WIKIMEDIA COMMONS"},
                {"faces": [STUBB, RUTTE]},
            ],
        },
        {
            "id": "mos", "place": "Moscú · Rusia", "focus": MOSCU, "zoom": 2100,
            "countries": [], "enemy": ["ru"],
            "pins": [{"lon": 37.62, "lat": 55.75, "label": "MOSCÚ", "at": 0.6}],
            "lines": [
                {"text": "Y hoy mismo, Putin firma la orden para llamar al servicio militar a doscientos ochenta y seis mil jóvenes en dos mil veintisiete.",
                 "caption": "Y hoy mismo, Putin firma la orden para llamar al servicio militar a 286.000 jóvenes en 2027.",
                 "keys": ["Putin", "militar", "286.000"],
                 "card": {"type": "stat", "title": "Servicio militar obligatorio en Rusia",
                          "rows": [["286.000", "reclutas en 2027"], ["+10 %", "respecto a 2026"], ["18-30", "años de edad"]],
                          "note": "Kyiv Post e Infobae. 25 DIC 2026"}},
                {"text": "Un alto cargo del Parlamento ruso ya explicó que hacen falta soldados para cubrir la frontera con Finlandia.",
                 "keys": ["Parlamento", "soldados", "Finlandia."]},
            ],
            "media": [
                {"clip": "media/clips/putin_mil.mp4", "ss": 2, "label": "Vladimir Putin, 3 jul 2026", "src": "KREMLIN.RU"},
                {"faces": [PUTIN]},
                {"clip": "media/clips/kremlin.mp4", "ss": 1, "label": "Kremlin, Moscú", "src": "KREMLIN.RU"},
            ],
        },
        {
            "id": "ucr", "place": "Donetsk · Ucrania", "focus": SLOV, "zoom": 2300,
            "countries": ["ua"], "enemy": ["ru"],
            "pins": [{"lon": 37.60, "lat": 48.85, "label": "REGIÓN DE DONETSK", "sub": "Este de Ucrania", "at": 0.6}],
            "lines": [
                {"text": "Mientras tanto, la tregua de Navidad en Ucrania acaba esta noche, a las diez. No ha habido grandes bombardeos, pero sí ataques en el frente y al menos dos muertos.",
                 "caption": "Mientras tanto, la tregua de Navidad en Ucrania acaba esta noche, a las 22:00. No ha habido grandes bombardeos, pero sí ataques en el frente y al menos 2 muertos.",
                 "keys": ["tregua", "noche,", "ataques"],
                 "card": {"type": "news", "outlet": "Euronews", "kind": "tv", "date": "25 DIC 2026", "translated": True,
                          "headline": "Un ataque ruso mata a 2 personas mientras Moscú y Kiev se acusan de violar la tregua de Navidad",
                          "keys": ["violar la tregua"]}},
                {"text": "Putin dice que, en general, se respeta. Zelenski le acusa de romperla.",
                 "keys": ["Putin", "respeta.", "romperla."]},
            ],
            "media": [
                {"clip": "media/clips/kyiv.mp4", "ss": 6, "label": "Kiev, 1 dic 2026", "src": "ARCHIVO"},
                {"clip": "media/clips/drone.mp4", "ss": 8, "label": "Jersón, 2023", "src": "ARCHIVO"},
                {"faces": [PUTIN, ZEL]},
                {"clip": "media/clips/putin2.mp4", "ss": 2, "label": "Vladimir Putin · archivo", "src": "KREMLIN.RU"},
                {"clip": "media/clips/zel.mp4", "ss": 2, "label": "Volodímir Zelenski · archivo", "src": "PRESIDENCIA DE UCRANIA"},
            ],
        },
        {
            "id": "us", "place": "Estados Unidos", "focus": "us", "zoom": 1000,
            "countries": ["us"], "enemy": ["ru"],
            "lines": [
                {"text": "Trump promete ayudar a Ucrania a conseguir misiles Patriot, los que derriban misiles rusos. Pero no dice cuántos ni cuándo.",
                 "keys": ["Trump", "Patriot,", "cuándo."],
                 "card": {"type": "news", "outlet": "Kyiv Independent", "kind": "paper", "date": "25 DIC 2026", "translated": True,
                          "headline": "Trump dice que Ucrania necesita «desesperadamente» misiles Patriot",
                          "keys": ["desesperadamente"]}},
            ],
            "media": [
                {"faces": [TRUMP]},
                {"clip": "media/clips/patriot.mp4", "ss": 1, "label": "Misil Patriot · archivo", "src": "EJÉRCITO DE EE. UU."},
            ],
        },
        {
            "id": "bel", "place": "Herstal · Bélgica", "focus": HERSTAL, "zoom": 3600,
            "countries": ["be"], "enemy": [],
            "pins": [{"lon": 5.63, "lat": 50.67, "label": "HERSTAL", "sub": "Fábrica de armas FN", "at": 0.6}],
            "lines": [
                {"text": "Y en Bélgica, los servicios secretos avisan a cuatro empresas de defensa: peligro inminente de incendios provocados o ataques con drones. No han dicho quién estaría detrás.",
                 "caption": "Y en Bélgica, los servicios secretos avisan a 4 empresas de defensa: peligro inminente de incendios provocados o ataques con drones. No han dicho quién estaría detrás.",
                 "keys": ["Bélgica,", "inminente", "drones."],
                 "card": {"type": "news", "outlet": "Kyiv Post", "kind": "paper", "date": "25 DIC 2026", "translated": True,
                          "headline": "Bélgica avisa a sus empresas de defensa de una amenaza inminente de incendios y drones",
                          "keys": ["amenaza inminente"]}},
            ],
            "media": [
                {"image": "media/2026-12-25_24h/fn.jpg", "label": "Fábrica FN, Herstal", "src": "WIKIMEDIA COMMONS"},
                {"clip": "media/clips/brussels.mp4", "ss": 1, "label": "Bruselas · archivo", "src": "COMISIÓN EUROPEA"},
            ],
        },
        {
            "id": "es", "place": "¿Y España?", "focus": MADRID, "zoom": 2000,
            "countries": ["es"], "enemy": [],
            "lines": [
                {"text": "¿Y España? En su mensaje de Navidad, el rey habló de tensiones y de amenazas híbridas, como los sabotajes o los ciberataques.",
                 "keys": ["España?", "rey", "híbridas,"]},
            ],
            "quotes": [{"text": "Incertidumbre, tensiones, amenazas híbridas", "who": "Felipe VI, mensaje de Navidad (24 DIC 2026)",
                        "at": {"line": "es1", "off": 2.6}, "y": 1180}],
            "media": [
                {"faces": [REY]},
            ],
        },
        {
            "id": "q", "place": "¿Y tú qué crees?", "cam": [28, 58, 1300], "drift": [5, 1, 0.9],
            "lines": [
                {"text": "¿Crees que el misil entró en Finlandia por error? Te leo en comentarios.",
                 "keys": ["misil", "error?", "comentarios."]},
            ],
            "media": [{"faces": [dict(STUBB, role="Finlandia"), dict(PUTIN, role="Rusia"), dict(RUTTE, role="Jefe de la OTAN")]}],
        },
    ],
    "post": """Las últimas 24 horas en geopolítica, en 1 minuto 🌍
🇫🇮 Finlandia dice que el objeto que derribó el 23 de diciembre era, muy probablemente, un misil de crucero ruso con explosivos. No cree que fuera un ataque deliberado
🇷🇺 Putin firma el decreto para llamar al servicio militar a 286.000 jóvenes en 2027, un 10 % más que este año
🕊️ La tregua de Navidad en Ucrania acaba esta noche, a las 22:00 en España: sin grandes bombardeos, pero con ataques en el frente y al menos 2 muertos
🇺🇸 Trump promete ayudar a Ucrania a conseguir misiles Patriot, sin decir cuántos ni cuándo
🇧🇪 Bélgica avisa a 4 empresas de defensa de un peligro inminente de incendios provocados o drones
🇪🇸 El rey habla de «amenazas híbridas» en su mensaje de Navidad
¿Crees que el misil entró por error? 👇
Fuentes: Euronews, AFP, Kyiv Post, Kyiv Independent, Bloomberg, Infobae. Imágenes: Wikimedia Commons (créditos en el vídeo). Voz generada con IA.
#geopolitica #noticias #finlandia #rusia #ucrania #otan #europa #españa""",
}
