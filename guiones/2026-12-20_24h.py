# Guion G24 v5 — Las últimas 24 horas en geopolítica, 20 de diciembre de 2026
# Hilo de fondo: ¿se acerca Europa a una guerra con Rusia?
# Fuentes comprobadas (abiertas el 20-12-2026):
#  Kyiv Post, 19-12 (13:55): drones alcanzan el viernes 18-12 tres mercantes cerca de Sulina (Oris Sophie, GMA Sultan, Queen B II);
#   capitán del Oris Sophie desaparecido; Rumanía convoca reunión de seguridad; F-16 rumanos y turcos despegan
#  UNN, 19-12 (15:18, citando a Reuters): el presidente Nicușor Dan dice que Rusia está «sin duda» detrás; drones lanzados desde Crimea;
#   dos barcos en aguas rumanas; 18 barcos atacados frente a Rumanía y Bulgaria desde octubre
#  Kyiv Post, 20-12 (10:45): F-16 rumanos derriban el sábado 19-12 un dron que entró en el espacio aéreo rumano; portavoz de la OTAN
#   Allison Hart: «NATO will continue to stand by Romania and our allies in the region»
#  AP (Stephanie Liechtenstein) vía KSAT, 18-12: en Berlín, ocho países (Reino Unido, Alemania, Francia, Italia, Egipto, Pakistán,
#   Arabia Saudí y Turquía) piden un alto el fuego inmediato en el mar Negro para exportar grano
#  The Eastern Herald, 20-12 (citando a RIA Novosti): Zajárova: «First of all, he should demand this from Britain» (respuesta a Miliband)
#  AFP vía Arab News, 19-12 (20:58 UTC): según The New York Times, la inteligencia de EE. UU. cree que el GRU ruso estuvo detrás de la
#   explosión del 12-12 en la fábrica de explosivos Prva Iskra (Barič, Serbia); Serbia pide internacionalizar la investigación; Zajárova lo niega
#  The Independent vía Yahoo, 20-12: 14 muertos (AFP da 16): se usa «al menos catorce»
#  Kyiv Independent, 18-12 (13:33 UTC): Putin amplía por decreto el ejército, 5.ª vez en 2026: 1.552.700 militares
#  EFE vía Infobae, 18-12: Renfe Viajeros confirma un ciberataque (desde el 11-12) con robo de datos de clientes; anterior, 25-09
#  Imágenes (Wikimedia Commons, uso libre): media/2026-12-20_24h/creditos.txt, media/clips/creditos.txt, media/people/creditos.txt

SULINA = [29.55, 45.16]
CONSTANTA = [28.2, 44.4]
BERLIN = [13.40, 52.52]
BARIC = [20.26, 44.65]
MOSCU = [37.62, 55.75]
MADRID = [-3.70, 40.42]

P = lambda n, r, f, **k: dict(name=n, role=r, flag=f, **k)
PUTIN = P("Vladimir Putin", "Presidente de Rusia", "ru")
DAN = P("Nicușor Dan", "Presidente de Rumanía", "ro", photo="media/people/nicusor_dan.jpg")
ZAJ = P("María Zajárova", "Portavoz de Exteriores de Rusia", "ru", photo="media/people/maria_zajarova.jpg")
RUTTE = P("Mark Rutte", "Secretario general de la OTAN", "nl")

GUION = {
    "name": "2026-12-20_24h",
    "tempo": 1.0,
    "hook": {
        "cam": [28, 47, 1500], "drift": [-2, 1, 1.2],
        "countries": ["ro", "ua"], "enemy": ["ru"],
        "lines": [
            {"text": "Drones lanzados desde Crimea atacan tres barcos frente a Rumanía, un país de la OTAN.",
             "keys": ["Drones", "barcos", "OTAN."]},
        ],
        "media": [
            {"clip": "media/clips/drone.mp4", "ss": 1, "label": "Jersón tras un ataque con drones, 2023 · archivo", "src": "WIKIMEDIA COMMONS"},
            {"faces": [DAN]},
        ],
    },
    "stories": [
        {
            "id": "sul", "place": "Sulina · Rumanía", "focus": SULINA, "zoom": 2400, "drift": [-1.5, 0.3, 1.1],
            "countries": ["ro"], "enemy": ["ru"],
            "pins": [{"lon": 29.65, "lat": 45.16, "label": "SULINA", "sub": "Entrada del Danubio al mar Negro", "at": 0.6}],
            "lines": [
                {"text": "Fue el viernes, junto a Sulina, la puerta del río Danubio al mar Negro. Un capitán sigue desaparecido.",
                 "keys": ["Sulina,", "Danubio", "desaparecido."],
                 "card": {"type": "news", "outlet": "Kyiv Post", "kind": "paper", "date": "19 DIC 2026", "translated": True,
                          "headline": "Rumanía convoca una reunión de seguridad tras el ataque con drones a tres barcos cerca de Sulina",
                          "keys": ["drones", "Sulina"]}},
                {"text": "El presidente rumano lo tiene claro: detrás está Rusia, sin duda.",
                 "keys": ["presidente", "Rusia,", "duda."],
                 "card": {"type": "news", "outlet": "UNN (con Reuters)", "kind": "agency", "date": "19 DIC 2026", "translated": True,
                          "headline": "El presidente de Rumanía: Rusia está «sin duda» detrás del ataque a tres barcos",
                          "keys": ["Rusia", "sin duda"]}},
            ],
            "media": [
                {"faces": [DAN]},
                {"clip": "media/clips/drone.mp4", "ss": 6, "label": "Jersón tras un ataque con drones, 2023 · archivo", "src": "WIKIMEDIA COMMONS"},
            ],
        },
        {
            "id": "f16", "place": "Rumanía", "focus": CONSTANTA, "zoom": 2300, "drift": [-1.5, 0.5, 1.1],
            "countries": ["ro"],
            "lines": [
                {"text": "Y al día siguiente, cazas rumanos derriban un dron que se había metido en su cielo.",
                 "keys": ["cazas", "derriban", "dron"],
                 "card": {"type": "news", "outlet": "Kyiv Post", "kind": "paper", "date": "20 DIC 2026", "translated": True,
                          "headline": "Cazas F-16 rumanos derriban un dron sobre el mar Negro",
                          "keys": ["derriban", "dron"],
                          "image": "media/2026-12-20_24h/f16.jpg", "credit": "F-16 rumano. Foto: Fuerza Aérea de EE. UU., dominio público"}},
                {"text": "Desde octubre ya son dieciocho los barcos atacados frente a Rumanía y Bulgaria.",
                 "caption": "Desde octubre ya son 18 los barcos atacados frente a Rumanía y Bulgaria.",
                 "keys": ["octubre", "18", "barcos"],
                 "card": {"type": "stat", "title": "La guerra llega a la costa de la OTAN",
                          "rows": [["3", "barcos atacados el 18 de diciembre"], ["18", "barcos atacados desde octubre"], ["1", "dron derribado el 19 de diciembre"]],
                          "note": "Reuters, vía UNN y Kyiv Post. 19-20 DIC 2026"}},
            ],
            "quotes": [{"text": "La OTAN seguirá al lado de Rumanía", "who": "Allison Hart, portavoz de la OTAN",
                        "at": {"line": "f161", "off": 1.0}, "y": 1180}],
            "media": [
                {"image": "media/2026-12-20_24h/f16.jpg", "label": "F-16 de la Fuerza Aérea rumana", "src": "FUERZA AÉREA DE EE. UU."},
                {"clip": "media/clips/patriot.mp4", "ss": 1, "label": "Defensa aérea aliada · archivo", "src": "EJÉRCITO DE EE. UU."},
                {"faces": [RUTTE]},
            ],
        },
        {
            "id": "ber", "place": "Berlín · Alemania", "focus": BERLIN, "zoom": 2300,
            "countries": ["de"],
            "pins": [{"lon": 13.40, "lat": 52.52, "label": "BERLÍN", "at": 0.6}],
            "lines": [
                {"text": "Mientras tanto, ocho países, entre ellos Alemania y Reino Unido, piden parar los ataques en el mar Negro para que salga el grano.",
                 "keys": ["ocho", "mar Negro", "grano."],
                 "card": {"type": "news", "outlet": "AP", "kind": "agency", "date": "18 DIC 2026", "translated": True,
                          "headline": "Ocho países piden un alto el fuego inmediato en el mar Negro para exportar grano",
                          "keys": ["alto el fuego", "grano"]}},
            ],
            "quotes": [{"text": "Primero, que se lo exija a Gran Bretaña", "who": "María Zajárova, portavoz de Exteriores de Rusia",
                        "at": {"line": "ber1", "off": 4.6}, "y": 1180}],
            "media": [
                {"clip": "media/clips/brussels.mp4", "ss": 2, "label": "Diplomacia europea · archivo", "src": "COMISIÓN EUROPEA"},
                {"faces": [ZAJ]},
            ],
        },
        {
            "id": "rs", "place": "Barič · Serbia", "focus": BARIC, "zoom": 2400,
            "countries": ["rs"], "enemy": ["ru"],
            "pins": [{"lon": 20.26, "lat": 44.65, "label": "BARIČ", "sub": "Fábrica de explosivos Prva Iskra", "at": 0.6}],
            "lines": [
                {"text": "Y en Serbia, Estados Unidos cree que el espionaje militar ruso está detrás de la explosión de una fábrica de explosivos que mató al menos a catorce personas.",
                 "caption": "Y en Serbia, Estados Unidos cree que el espionaje militar ruso está detrás de la explosión de una fábrica de explosivos que mató al menos a 14 personas.",
                 "keys": ["Serbia,", "ruso", "fábrica"],
                 "card": {"type": "news", "outlet": "AFP", "kind": "agency", "date": "19 DIC 2026", "translated": True,
                          "headline": "EE. UU. cree que Rusia estuvo detrás de la explosión en una fábrica de explosivos de Serbia, según The New York Times",
                          "keys": ["Rusia", "explosión"]}},
                {"text": "Rusia lo niega. Serbia pide una investigación internacional.",
                 "keys": ["niega.", "investigación", "internacional."],
                 "card": {"type": "stat", "title": "La explosión de Barič",
                          "rows": [["12 DIC", "explota la fábrica Prva Iskra"], ["14+", "muertos"], ["GRU", "espionaje militar ruso, según EE. UU."]],
                          "note": "AFP y The Independent, con datos de The New York Times. 19-20 DIC 2026"}},
            ],
            "media": [
                {"faces": [ZAJ, PUTIN]},
                {"clip": "media/clips/kremlin.mp4", "ss": 3, "label": "Kremlin, Moscú · archivo", "src": "KREMLIN.RU"},
            ],
        },
        {
            "id": "mos", "place": "Moscú · Rusia", "focus": MOSCU, "zoom": 2300,
            "countries": [], "enemy": ["ru"],
            "pins": [{"lon": 37.62, "lat": 55.75, "label": "MOSCÚ", "at": 0.6}],
            "lines": [
                {"text": "Y Putin vuelve a hacer más grande su ejército. Es la quinta vez este año.",
                 "caption": "Y Putin vuelve a hacer más grande su ejército. Es la 5.ª vez este año.",
                 "keys": ["Putin", "ejército.", "5.ª"],
                 "card": {"type": "stat", "title": "El ejército de Putin",
                          "rows": [["1.552.700", "militares en plantilla"], ["5", "ampliaciones por decreto en 2026"]],
                          "note": "Kyiv Independent. 18 DIC 2026"}},
            ],
            "media": [
                {"clip": "media/clips/putin2.mp4", "ss": 4, "label": "Putin con la cúpula militar · archivo", "src": "KREMLIN.RU"},
                {"faces": [PUTIN]},
            ],
        },
        {
            "id": "es", "place": "¿Y España?", "focus": MADRID, "zoom": 1900,
            "countries": ["es"],
            "pins": [{"lon": -3.70, "lat": 40.42, "label": "MADRID", "at": 0.6}],
            "lines": [
                {"text": "¿Y España? Renfe confirma un ciberataque con robo de datos de sus clientes, el segundo desde septiembre. No se sabe quién está detrás.",
                 "keys": ["España?", "ciberataque", "segundo"],
                 "card": {"type": "news", "outlet": "EFE", "kind": "agency", "date": "18 DIC 2026",
                          "headline": "Renfe sufrió un ciberataque y confirma el robo de datos de usuarios",
                          "keys": ["ciberataque", "datos"]}},
            ],
            "media": [],
        },
        {
            "id": "q", "place": "¿Y tú qué crees?", "cam": [25, 50, 1300], "drift": [5, 1, 0.9],
            "lines": [
                {"text": "¿Está Rusia probando hasta dónde aguanta la OTAN? Te leo en comentarios.",
                 "keys": ["Rusia", "OTAN?", "comentarios."]},
            ],
            "media": [{"faces": [PUTIN, RUTTE]}],
        },
    ],
    "post": """Las últimas 24 horas en geopolítica, en 1 minuto 🌍
🇷🇴 Drones lanzados desde Crimea atacan tres barcos junto a Sulina, frente a Rumanía. Un capitán sigue desaparecido. El presidente rumano: Rusia está «sin duda» detrás
🇷🇴 Al día siguiente, cazas F-16 rumanos derriban un dron que entró en su espacio aéreo. Ya son 18 barcos atacados frente a Rumanía y Bulgaria desde octubre
🇩🇪 Ocho países, entre ellos Alemania y Reino Unido, piden un alto el fuego en el mar Negro para exportar grano. Moscú responde que Londres se lo exija a sí mismo
🇷🇸 EE. UU. cree que el espionaje militar ruso está detrás de la explosión que mató al menos a 14 personas en una fábrica de explosivos de Serbia (según The New York Times). Rusia lo niega
🇷🇺 Putin amplía por quinta vez este año el tamaño de su ejército: 1.552.700 militares
🇪🇸 Renfe confirma un ciberataque con robo de datos de clientes, el segundo desde septiembre. No se sabe quién está detrás
¿Está Rusia probando hasta dónde aguanta la OTAN? 👇
Fuentes: Kyiv Post, Reuters (vía UNN), AP, AFP, The Independent, Kyiv Independent, EFE. Imágenes: Wikimedia Commons (créditos en el vídeo).
#geopolitica #noticias #rusia #otan #rumania #serbia #europa #españa""",
}
