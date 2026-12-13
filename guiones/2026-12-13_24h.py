# Guion G24 v4 — Las últimas 24 horas en geopolítica, 13 de diciembre de 2026
# Hilo de fondo: ¿se acerca Europa a una guerra con Rusia?
# Fuentes comprobadas (abiertas el 13-12-2026):
#  Estrella Digital, 12-12: tregua navideña; Putin acepta pausas del 31-12 al 2-1 y del 6 al 8-1; canje de 3.404 presos (1.702 por bando)
#  La Opinión, 12-12: Ushakov (Kremlin) confirma las dos pausas y sitúa el canje el 15 y 16 de diciembre; Witkoff: el mayor de la guerra
#  The Defense Post (citando a Reuters y Financial Times), 13-12: Trump pidió a Zelenski ir a Moscú a negociar con Putin; Zelenski pidió Patriot
#  PBS NewsHour (AP), 11-12: coche bomba en Kiev mata a cuatro militares, entre ellos el general de brigada Serhii Sirchenko; el SBU culpa a Rusia
#  TASS, 12-12: Sobianin, alcalde de Moscú: más de 600 drones hacia la región de Moscú en 17 horas, 191 derribados cerca de la capital
#  El Horizonte, 12-12: Costa respalda la tregua («una ocasión para dar una oportunidad a la diplomacia») e invita a Zelenski a Bruselas el jueves 17
#  Euronews ES, 12-12: Bart De Wever dimite; el rey Felipe le encarga un Gobierno en funciones (fracaso del presupuesto)
#  Contexto: Euroclear (Bruselas) guarda la mayor parte de los activos rusos congelados en la UE (TASS 12-12, Kallas vía UNN)
#  El Debate, 12-12: Carlos Cuerpo viaja el domingo 13 a Miami para representar a Sánchez en el G20 (14-15 dic)
#  Euronews ES y Meduza, 08-12: Trump solo invitará a Zelenski al G20 si pone fin a la guerra («será el primero en ser invitado»)
#  Imágenes (Wikimedia Commons, uso libre): media/2026-12-13_24h/creditos.txt

MOSCU = [37.62, 55.75]
KIEV = [30.52, 50.45]
WASHINGTON = [-77.04, 38.90]
BRUSELAS = [4.35, 50.85]
MADRID = [-3.70, 40.42]
MIAMI = [-80.19, 25.76]
FRENTE = [37.0, 48.0]

GUION = {
    "name": "2026-12-13_24h",
    "tempo": 1.1,
    "hook": {
        "cam": [34, 50, 1500], "drift": [-4, 1, 1.2],
        "countries": ["ua"], "enemy": ["ru"],
        "lines": [
            {"text": "Putin acepta dos treguas por Navidad, y llega el mayor canje de prisioneros de toda la guerra.",
             "keys": ["treguas", "Navidad,", "prisioneros"]},
        ],
    },
    "stories": [
        {
            "id": "tre", "place": "Tregua · Ucrania y Rusia", "cam": [34, 49, 1800],
            "countries": ["ua"], "enemy": ["ru"],
            "lines": [
                {"text": "Serán dos pausas de dos días en todo el frente: en Nochevieja y en la Navidad ortodoxa.",
                 "keys": ["dos", "Nochevieja", "ortodoxa."],
                 "card": {"type": "news", "outlet": "Estrella Digital", "kind": "paper", "date": "12 DIC 2026",
                          "headline": "Tregua navideña en Ucrania: Putin acepta las pausas, Zelenski las apoya y habrá canje de 3.404 presos",
                          "keys": ["tregua", "3.404"],
                          "image": "media/2026-12-13_24h/tre.jpg", "credit": "Canje de 2024. Foto: Presidencia de Ucrania (CC0)"}},
                {"text": "Y el quince y dieciséis de diciembre, mil setecientos dos presos de cada bando volverán a casa.",
                 "caption": "Y el 15 y 16 de diciembre, 1.702 presos de cada bando volverán a casa.",
                 "keys": ["1.702", "casa."],
                 "card": {"type": "stat", "title": "Lo que ha aceptado Putin",
                          "rows": [["31 DIC-2 ENE", "primera tregua"], ["6-8 ENE", "segunda tregua"], ["3.404", "presos canjeados"]],
                          "note": "Anuncio de Trump, confirmado por el Kremlin. 12 DIC 2026"}},
            ],
        },
        {
            "id": "tru", "place": "Washington · EE. UU.", "focus": WASHINGTON, "zoom": 1500, "drift": [-3, 0.6, 1.12],
            "countries": ["us"],
            "pins": [{"lon": -77.04, "lat": 38.90, "label": "WASHINGTON", "sub": "Casa Blanca", "at": 0.6}],
            "lines": [
                {"text": "Pero la llamada entre Trump y Zelenski fue tensa: según el Financial Times, Trump le pidió que vaya a Moscú a negociar con Putin.",
                 "keys": ["tensa:", "Moscú", "Putin."],
                 "card": {"type": "news", "outlet": "Defense Post (vía FT)", "kind": "paper", "date": "13 DIC 2026", "translated": True,
                          "headline": "Trump pidió a Zelenski ir a Moscú para negociar con Putin",
                          "keys": ["Moscú", "Putin"],
                          "image": "media/2026-12-13_24h/trump.jpg", "credit": "Casa Blanca. Foto: Harrison Keely, CC BY 4.0"}},
            ],
            "quotes": [{"text": "Hay que cerrar el acuerdo, firmarlo y terminarlo", "who": "Donald Trump, presidente de EE. UU.",
                        "at": {"line": "tru1", "off": 3.6}, "y": 1180}],
        },
        {
            "id": "pat", "place": "Kiev · Ucrania", "focus": "ua",
            "countries": ["ua"], "enemy": ["ru"],
            "lines": [
                {"text": "Zelenski, en cambio, le volvió a pedir misiles Patriot, los que derriban misiles en el aire.",
                 "keys": ["Patriot,", "derriban"],
                 "card": {"type": "stat", "title": "Lo que pidió cada uno",
                          "rows": [["TRUMP", "que Zelenski vaya a Moscú"], ["ZELENSKI", "misiles Patriot"]],
                          "note": "Llamada de más de 50 minutos. Fuentes: Financial Times, Reuters"}},
            ],
        },
        {
            "id": "kyi", "place": "Kiev · Ucrania", "cam": [30.5, 50.4, 2600],
            "countries": ["ua"], "enemy": ["ru"],
            "pins": [{"lon": 30.52, "lat": 50.45, "label": "KIEV", "at": 0.6}],
            "lines": [
                {"text": "Y esto llega justo después de un coche bomba en pleno Kiev que mató a un general ucraniano. Ucrania culpa a Rusia.",
                 "keys": ["coche", "bomba", "general", "Rusia."],
                 "card": {"type": "news", "outlet": "PBS NewsHour", "kind": "tv", "date": "11 DIC 2026", "translated": True,
                          "headline": "Un coche bomba en Kiev mata a cuatro personas, entre ellas un alto mando militar",
                          "keys": ["coche", "bomba"],
                          "image": "media/2026-12-13_24h/kyiv.jpg", "credit": "Kiev. Foto: Ayuntamiento de Kiev, CC BY 4.0"}},
            ],
        },
        {
            "id": "mos", "place": "Moscú · Rusia", "focus": MOSCU, "zoom": 2600,
            "countries": ["ua"], "enemy": ["ru"],
            "drones": [{"from": [33.0, 51.5], "to": MOSCU, "at": 0.3}],
            "pins": [{"lon": 37.62, "lat": 55.75, "label": "MOSCÚ", "at": 0.8}],
            "lines": [
                {"text": "Mientras tanto, más de seiscientos drones ucranianos volaron hacia Moscú en una sola noche, según su alcalde.",
                 "caption": "Mientras tanto, más de 600 drones ucranianos volaron hacia Moscú en una sola noche, según su alcalde.",
                 "keys": ["600", "drones", "Moscú"],
                 "card": {"type": "news", "outlet": "TASS (medio estatal ruso)", "kind": "agency", "date": "12 DIC 2026", "translated": True,
                          "headline": "Más de 600 drones detectados volando hacia la región de Moscú desde el viernes",
                          "keys": ["600", "drones"],
                          "image": "media/2026-12-13_24h/mos.jpg", "credit": "Moscú. Foto: Quintin Soloviev, CC BY 4.0"}},
            ],
        },
        {
            "id": "eu", "place": "Bruselas · UE", "cam": [12, 50, 2000],
            "countries": ["be", "ua"],
            "arcs": [{"from": KIEV, "to": BRUSELAS, "at": 0.5, "dur": 1.3}],
            "lines": [
                {"text": "Europa apoya la tregua, y António Costa, el presidente del Consejo Europeo, invita a Zelenski a Bruselas este jueves.",
                 "keys": ["tregua,", "Bruselas", "jueves."],
                 "card": {"type": "news", "outlet": "El Horizonte", "kind": "paper", "date": "12 DIC 2026",
                          "headline": "Europa respalda posible tregua navideña entre Rusia y Ucrania",
                          "keys": ["tregua"],
                          "image": "media/2026-12-13_24h/eu.jpg", "credit": "Consejo Europeo. Foto: Cbliu, CC BY-SA 4.0"}},
            ],
            "quotes": [{"text": "Esta es una ocasión para dar una oportunidad a la diplomacia",
                        "who": "António Costa, presidente del Consejo Europeo", "at": {"line": "eu1", "off": 3.4}, "y": 1180}],
        },
        {
            "id": "bel", "place": "Bélgica", "cam": [4.4, 50.6, 1300],
            "countries": ["be"],
            "pins": [{"lon": 4.35, "lat": 50.85, "label": "BRUSELAS", "sub": "Euroclear", "at": 0.6}],
            "lines": [
                {"text": "Y en Bélgica, el país que guarda la mayor parte del dinero ruso congelado en Europa, cae el Gobierno.",
                 "keys": ["Bélgica,", "dinero", "ruso", "Gobierno."],
                 "card": {"type": "news", "outlet": "Euronews", "kind": "tv", "date": "12 DIC 2026",
                          "headline": "Bart De Wever dimite y el rey Felipe de Bélgica encarga un Gobierno en funciones",
                          "keys": ["dimite"],
                          "image": "media/2026-12-13_24h/bel.jpg", "credit": "Sede del primer ministro. Foto: Henxter, CC BY-SA 4.0"}},
            ],
        },
        {
            "id": "es", "place": "¿Y España?", "focus": [-82.0, 30.5], "zoom": 1700, "drift": [-1.5, 1.2, 1.12],
            "countries": ["es", "us"],
            "pins": [{"lon": -80.19, "lat": 25.76, "label": "MIAMI", "sub": "Cumbre del G20", "at": 0.6}],
            "lines": [
                {"text": "¿Y España? Carlos Cuerpo viaja hoy a Miami para representar a Sánchez en el ge veinte, la cumbre de las grandes economías, donde Zelenski no está invitado.",
                 "caption": "¿Y España? Carlos Cuerpo viaja hoy a Miami para representar a Sánchez en el G20, la cumbre de las grandes economías, donde Zelenski no está invitado.",
                 "keys": ["España?", "Miami", "G20,", "Zelenski"],
                 "card": {"type": "news", "outlet": "El Debate", "kind": "paper", "date": "12 DIC 2026",
                          "headline": "Cuerpo viaja a Miami para representar a Sánchez en la Cumbre de Líderes del G20",
                          "keys": ["Miami", "G20"],
                          "image": "media/2026-12-13_24h/es.jpg", "credit": "Miami. Foto: Wilfredo Rodríguez (CC0)"}},
            ],
            "quotes": [{"text": "Si termina la guerra, será el primero en ser invitado",
                        "who": "Donald Trump, sobre Zelenski y el G20", "at": {"line": "es1", "off": 4.0}, "y": 1180}],
        },
        {
            "id": "q", "place": "¿Y tú qué crees?", "cam": [20, 50, 1300], "drift": [6, 1, 0.9],
            "lines": [
                {"text": "¿Esta tregua es el principio de la paz o solo una pausa? Te leo en comentarios.",
                 "keys": ["paz", "pausa?", "comentarios."]},
            ],
        },
    ],
    "post": """Las últimas 24 horas en geopolítica, en 1 minuto 🌍
🕊️ Putin acepta dos treguas: del 31 de diciembre al 2 de enero y del 6 al 8 de enero
🔁 El 15 y 16 de diciembre, el mayor canje de presos de la guerra: 3.404 (1.702 por bando)
🇺🇸 Según el Financial Times, Trump pidió a Zelenski ir a Moscú a negociar con Putin. Zelenski pide misiles Patriot
🇺🇦 Un coche bomba en Kiev mata a un general ucraniano. Kiev culpa a Rusia
🇷🇺 Más de 600 drones ucranianos hacia Moscú en una sola noche, según su alcalde
🇪🇺 Costa apoya la tregua e invita a Zelenski a Bruselas el jueves
🇧🇪 Cae el Gobierno de Bélgica, el país que guarda la mayor parte del dinero ruso congelado en Europa
🇪🇸 Carlos Cuerpo representa a España en el G20 de Miami, sin Zelenski
¿Esta tregua es el principio de la paz o solo una pausa? 👇
Fuentes: Estrella Digital, La Opinión, Financial Times (vía The Defense Post), PBS NewsHour, TASS, El Horizonte, Euronews, El Debate. Fotos: Wikimedia Commons (créditos en el vídeo).
#geopolitica #noticias #rusia #ucrania #europa #españa #tregua""",
}
