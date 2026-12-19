# Guion G24 v5 — Las últimas 24 horas en geopolítica, 19 de diciembre de 2026
# Hilo de fondo: ¿se acerca Europa a una guerra con Rusia?
# Fuentes comprobadas (abiertas el 19-12-2026):
#  Meduza, 17-12 (17:04, cita a TASS): Putin ante el colegio ampliado del Ministerio de Defensa: el ejército crece por la ampliación de la OTAN;
#   «We're forced to ... deploy the appropriate troops in the areas where we face threats»; llama «tonterías» a que Rusia vaya a atacar a la OTAN
#  The Moscow Times (ruso), 17-12 (19:49 MSK): Putin ordena preparar a tiempo la infraestructura de acuartelamientos («военные городки») cerca de las
#   fronteras con la OTAN; «Это совсем не связано с какой-то агрессивностью Российской Федерации»; al menos 8 acuartelamientos ampliándose junto a
#   Finlandia, con capacidad para hasta 11.000 soldados (citando a Reuters); frontera con Finlandia de más de 1.000 km
#  Novaya Gazeta Europe, 17-12 (21:45 GMT): Belousov: la OTAN se prepara «a ritmo acelerado» para una guerra a gran escala con Rusia «hacia 2030»;
#   Kaliningrado, prioridad; Putin anuncia más de 560 maniobras para 2027
#  Al Jazeera, 18-12: el Ministerio de Defensa rumano frustró varios intentos de sabotaje coordinados por Rusia desde finales de noviembre: base aérea
#   Mihail Kogălniceanu (tropas de la OTAN), fábricas de drones y explosivos, energía en Bucarest y 3 condados; captación por Telegram, pagos en criptomonedas
#  ERR News, 18-12 (09:26): ministros del Interior del mar Báltico, reunidos en Tallin el 17-12: más de la mitad de los ataques híbridos rusos en Europa
#   este año fueron en la región del Báltico
#  CBS News, 18-12 (13:12 EST): Aksiónov: Ucrania ataca de nuevo el puente de Crimea, tráfico cortado, sin víctimas según Rusia; tregua 24-26 dic, Año Nuevo
#   y 6-8 ene; Zelenski: «There are now three opportunities to enter into a ceasefire and stay in it»
#  El Español, 18-12 (05:00): informe del Real Instituto Elcano: Rusia, «principal amenaza militar para Europa»; España, gasto en defensa del 2,1 % del PIB
#   (unos 35.000 M€); objetivo OTAN 5 % en 2035
#  Imágenes (Wikimedia Commons, uso libre): media/2026-12-19_24h/creditos.txt y media/clips/creditos.txt

MOSCU = [37.62, 55.75]
CARELIA = [31.5, 64.0]
MK = [28.49, 44.36]
TALLIN = [24.75, 59.44]
CRIMEA = [34.6, 45.3]
MADRID = [-3.70, 40.42]

P = lambda n, r, f, **k: dict(name=n, role=r, flag=f, **k)
PUTIN = P("Vladimir Putin", "Presidente de Rusia", "ru")
ZEL = P("Volodímir Zelenski", "Presidente de Ucrania", "ua")
RUTTE = P("Mark Rutte", "Secretario general de la OTAN", "nl")

GUION = {
    "name": "2026-12-19_24h",
    "tempo": 1.1,
    "hook": {
        "cam": [30, 57, 1250], "drift": [4, 1, 1.2],
        "countries": ["fi", "ee", "lv", "lt", "pl"], "enemy": ["ru"],
        "lines": [
            {"text": "Putin ordena preparar cuarteles para sus soldados junto a las fronteras de la OTAN.",
             "keys": ["cuarteles", "fronteras", "OTAN."]},
        ],
        "media": [
            {"clip": "media/clips/putin2.mp4", "ss": 1, "label": "Putin con la cúpula militar · archivo", "src": "KREMLIN.RU"},
            {"faces": [PUTIN]},
        ],
    },
    "stories": [
        {
            "id": "mos", "place": "Moscú · Rusia", "focus": MOSCU, "zoom": 2300,
            "countries": [], "enemy": ["ru"],
            "pins": [{"lon": 37.62, "lat": 55.75, "label": "MOSCÚ", "at": 0.6}],
            "lines": [
                {"text": "Lo dijo el jueves ante sus generales: es su respuesta a que Finlandia y Suecia entraran en la OTAN.",
                 "keys": ["generales:", "Finlandia", "Suecia"],
                 "card": {"type": "news", "outlet": "Meduza", "kind": "paper", "date": "17 DIC 2026", "translated": True,
                          "headline": "Putin: «Nos vemos obligados a desplegar tropas donde afrontamos amenazas»",
                          "keys": ["desplegar", "tropas"]}},
                {"text": "Y su ministro de Defensa va más allá: dice que la OTAN se prepara para una guerra con Rusia hacia el año dos mil treinta.",
                 "caption": "Y su ministro de Defensa va más allá: dice que la OTAN se prepara para una guerra con Rusia hacia el año 2030.",
                 "keys": ["ministro", "guerra", "2030."],
                 "card": {"type": "news", "outlet": "Novaya Gazeta Europe", "kind": "paper", "date": "17 DIC 2026", "translated": True,
                          "headline": "El ministro de Defensa ruso afirma que la OTAN se prepara para una guerra con Rusia «hacia 2030»",
                          "keys": ["guerra", "2030"]}},
            ],
            "quotes": [{"text": "No tiene nada que ver con ninguna agresividad de Rusia", "who": "Vladimir Putin, presidente de Rusia",
                        "at": {"line": "mos1", "off": 3.0}, "y": 1180}],
            "media": [
                {"clip": "media/clips/kremlin.mp4", "ss": 1, "label": "Kremlin, Moscú", "src": "KREMLIN.RU"},
                {"faces": [PUTIN]},
                {"clip": "media/clips/putin2.mp4", "ss": 8, "label": "Vladimir Putin · archivo", "src": "KREMLIN.RU"},
            ],
        },
        {
            "id": "fi", "place": "Frontera de Rusia con Finlandia", "focus": CARELIA, "zoom": 2200,
            "countries": ["fi"], "enemy": ["ru"],
            "lines": [
                {"text": "Junto a Finlandia, Rusia ya amplía al menos ocho bases, con sitio para once mil soldados.",
                 "caption": "Junto a Finlandia, Rusia ya amplía al menos 8 bases, con sitio para 11.000 soldados.",
                 "keys": ["8", "bases,", "11.000"],
                 "card": {"type": "stat", "title": "Rusia, junto a Finlandia",
                          "rows": [["8", "bases militares ampliándose"], ["11.000", "soldados de capacidad"], ["560", "maniobras anunciadas para 2027"]],
                          "note": "The Moscow Times (con datos de Reuters) y Novaya Gazeta Europe. 17 DIC 2026"}},
            ],
            "media": [
                {"faces": [P("Vladimir Putin", "Presidente de Rusia", "ru", quote="Obligados a desplegar tropas")]},
            ],
        },
        {
            "id": "ro", "place": "Rumanía", "focus": MK, "zoom": 2300, "drift": [-1.5, 0.5, 1.1],
            "countries": ["ro"],
            "pins": [{"lon": 28.49, "lat": 44.36, "label": "MIHAIL KOGĂLNICEANU", "sub": "Base con tropas de la OTAN", "at": 0.6}],
            "lines": [
                {"text": "Mientras tanto, Rumanía dice que ha frenado varios sabotajes dirigidos desde Rusia.",
                 "keys": ["Rumanía", "sabotajes", "Rusia."],
                 "card": {"type": "news", "outlet": "Al Jazeera", "kind": "tv", "date": "18 DIC 2026", "translated": True,
                          "headline": "Rumanía dice que frustró varios intentos de sabotaje vinculados a Rusia",
                          "keys": ["sabotaje", "Rusia"],
                          "image": "media/2026-12-19_24h/ro.jpg", "credit": "Base aérea Mihail Kogălniceanu. Foto: Fuerza Aérea de EE. UU., dominio público"}},
                {"text": "Uno de los objetivos, una base con tropas de la OTAN. Captaban a gente por Telegram y pagaban con criptomonedas.",
                 "keys": ["base", "OTAN.", "Telegram"],
                 "card": {"type": "stat", "title": "Los sabotajes frustrados",
                          "rows": [["1", "base aérea con tropas de la OTAN"], ["3", "condados con objetivos de energía"]],
                          "note": "Ministerio de Defensa de Rumanía, vía Al Jazeera. 18 DIC 2026"}},
            ],
            "media": [
                {"image": "media/2026-12-19_24h/ro.jpg", "label": "Base aérea Mihail Kogălniceanu", "src": "FUERZA AÉREA DE EE. UU."},
                {"clip": "media/clips/patriot.mp4", "ss": 1, "label": "Defensa aérea aliada · archivo", "src": "EJÉRCITO DE EE. UU."},
            ],
        },
        {
            "id": "ee", "place": "Tallin · Estonia", "focus": TALLIN, "zoom": 2400, "drift": [1.0, -0.6, 1.1],
            "countries": ["ee", "lv"],
            "pins": [{"lon": 24.75, "lat": 59.44, "label": "TALLIN", "at": 0.6}],
            "lines": [
                {"text": "Y los países del mar Báltico avisan: más de la mitad de los sabotajes y ataques encubiertos de Rusia en Europa este año fueron en su zona.",
                 "keys": ["Báltico", "mitad", "sabotajes"],
                 "card": {"type": "news", "outlet": "ERR News", "kind": "tv", "date": "18 DIC 2026", "translated": True,
                          "headline": "Los ministros del mar Báltico piden compartir información más rápido para frenar los sabotajes rusos",
                          "keys": ["sabotajes", "rusos"],
                          "image": "media/2026-12-19_24h/ee.jpg", "credit": "Tallin. Foto: Ivar Leidus, CC BY-SA 3.0 EE"}},
            ],
            "media": [
                {"image": "media/2026-12-19_24h/ee.jpg", "label": "Tallin, Estonia", "src": "WIKIMEDIA COMMONS"},
            ],
        },
        {
            "id": "cr", "place": "Puente de Crimea", "focus": CRIMEA, "zoom": 2300, "drift": [-1.0, 0.5, 1.1],
            "countries": ["ua"], "enemy": ["ru"],
            "pins": [{"lon": 36.5, "lat": 45.3, "label": "PUENTE DE CRIMEA", "at": 0.6}],
            "lines": [
                {"text": "En la guerra, Ucrania vuelve a atacar el puente que une Rusia con Crimea. El tráfico se corta durante horas.",
                 "keys": ["Ucrania", "puente", "Crimea."],
                 "card": {"type": "news", "outlet": "CBS News", "kind": "tv", "date": "18 DIC 2026", "translated": True,
                          "headline": "Ucrania vuelve a atacar el puente que une Rusia con Crimea, según el gobernador puesto por Moscú",
                          "keys": ["puente", "Crimea"]}},
                {"text": "Aun así, habrá tregua: del veinticuatro al veintiséis de diciembre, en Año Nuevo y en la Navidad ortodoxa.",
                 "caption": "Aun así, habrá tregua: del 24 al 26 de diciembre, en Año Nuevo y en la Navidad ortodoxa.",
                 "keys": ["tregua:", "24", "26"],
                 "card": {"type": "stat", "title": "Las treguas de las fiestas",
                          "rows": [["24-26 DIC", "Navidad"], ["1 ENE", "Año Nuevo"], ["6-8 ENE", "Navidad ortodoxa"]],
                          "note": "CBS News. 18 DIC 2026"}},
            ],
            "quotes": [{"text": "Hay tres oportunidades de entrar en un alto el fuego y quedarse en él", "who": "Volodímir Zelenski, presidente de Ucrania",
                        "at": {"line": "cr2", "off": 3.2}, "y": 1180}],
            "tail": 1.2,
            "media": [
                {"clip": "media/clips/kerch.mp4", "ss": 0, "label": "Puente de Crimea · archivo", "src": "KREMLIN.RU"},
                {"faces": [ZEL, PUTIN]},
                {"clip": "media/clips/zel.mp4", "ss": 2, "label": "Volodímir Zelenski · archivo", "src": "PRESIDENCIA DE UCRANIA"},
            ],
        },
        {
            "id": "es", "place": "¿Y España?", "focus": MADRID, "zoom": 1900,
            "countries": ["es"],
            "pins": [{"lon": -3.70, "lat": 40.42, "label": "MADRID", "at": 0.6}],
            "lines": [
                {"text": "¿Y España? Un informe del Real Instituto Elcano señala a Rusia como la principal amenaza militar para Europa.",
                 "keys": ["España?", "Rusia", "amenaza"],
                 "card": {"type": "news", "outlet": "El Español", "kind": "paper", "date": "18 DIC 2026",
                          "headline": "España afronta 2027 entre la presión de la OTAN, el desafío ruso y el avance del eje Washington-Jerusalén-Rabat",
                          "keys": ["OTAN", "ruso"]}},
                {"text": "España gasta en defensa el dos coma uno por ciento de su economía. La OTAN pide el cinco para dos mil treinta y cinco.",
                 "caption": "España gasta en defensa el 2,1 % de su economía. La OTAN pide el 5 % para 2035.",
                 "keys": ["2,1", "5", "2035."],
                 "card": {"type": "stat", "title": "España y el gasto en defensa",
                          "rows": [["2,1 %", "del PIB, unos 35.000 M€"], ["5 %", "objetivo de la OTAN en 2035"]],
                          "note": "Real Instituto Elcano, vía El Español. 18 DIC 2026"}},
            ],
            "media": [
                {"faces": [RUTTE]},
                {"clip": "media/clips/brussels.mp4", "ss": 2, "label": "Bruselas · archivo", "src": "COMISIÓN EUROPEA"},
            ],
        },
        {
            "id": "q", "place": "¿Y tú qué crees?", "cam": [25, 55, 1300], "drift": [5, 1, 0.9],
            "lines": [
                {"text": "¿Se prepara Rusia para defenderse, o para algo más? Te leo en comentarios.",
                 "keys": ["defenderse,", "más?", "comentarios."]},
            ],
            "media": [{"faces": [PUTIN, RUTTE]}],
        },
    ],
    "post": """Las últimas 24 horas en geopolítica, en 1 minuto 🌍
🇷🇺 Putin ordena preparar cuarteles para sus tropas junto a las fronteras de la OTAN. Su ministro de Defensa dice que la OTAN se prepara para una guerra con Rusia «hacia 2030»
🇫🇮 Junto a Finlandia, Rusia amplía al menos 8 bases con sitio para 11.000 soldados, y anuncia más de 560 maniobras para 2027
🇷🇴 Rumanía dice que frenó varios sabotajes dirigidos desde Rusia, uno contra una base con tropas de la OTAN
🇪🇪 Los países del Báltico: más de la mitad de los ataques encubiertos rusos en Europa este año fueron en su región
🇺🇦 Ucrania vuelve a atacar el puente de Crimea. Aun así, habrá treguas: 24-26 de diciembre, Año Nuevo y 6-8 de enero
🇪🇸 El Real Instituto Elcano señala a Rusia como la principal amenaza militar para Europa. España gasta el 2,1 % del PIB en defensa; la OTAN pide el 5 % en 2035
¿Se prepara Rusia para defenderse, o para algo más? 👇
Fuentes: Meduza, The Moscow Times, Novaya Gazeta Europe, Al Jazeera, ERR News, CBS News, El Español. Imágenes: Wikimedia Commons (créditos en el vídeo).
#geopolitica #noticias #rusia #otan #europa #finlandia #ucrania #españa""",
}
