# Guion G24 v4 — Las últimas 24 horas en geopolítica, 16 de diciembre de 2026
# Hilo de fondo: ¿se acerca Europa a una guerra con Rusia?
# Fuentes comprobadas (abiertas el 16-12-2026):
#  The Moscow Times, 15-12, DutchNews.nl, 15-12, y Euromaidan Press, 16-12 (todos citan la investigación de De Volkskrant del 15-12):
#   red secreta europea «Legoland»; hackers de la inteligencia militar holandesa sabotean, a petición de Ucrania, sistemas que Rusia usa en la guerra;
#   solo un grupo reducido de ministros lo sabía; Defensa holandesa: no está en guerra con Rusia ni realiza actos de guerra
#  Euronews, 16-12 (12:21): la Guardia de Fronteras finlandesa compra un sistema antidrones para la frontera este (1.340 km) y la costa;
#   primera fase, 76 millones de euros (fondos nacionales y de la UE); red completa en 2027-2028
#  Kyiv Post, 16-12 (11:15): ataque balístico a Kiev la noche del 15: 7 muertos y 20 heridos; 140 drones en la noche, 116 neutralizados
#  Reuters (vía Yahoo News UK), 16-12 (11:54 UTC): segundo día del mayor canje de presos de la guerra, en Novaya Guta (Bielorrusia);
#   Kushner: 3.404 presos vuelven a casa; 1.000 intercambiados el martes; «Today's a great breakthrough». No consta aún que haya terminado
#  RBC-Ukraine, 15-12 (23:59): Zelenski dejará el cargo si Putin para la guerra: «If the price is me, I'm ready yesterday»;
#   Putin (G20, 14-12) exige aclarar antes la legitimidad del presidente ucraniano
#  Estrella Digital, 15-12 (21:01), y Autonoción, 16-12: el Consejo de Ministros da luz verde a la compra de emergencia de dos sistemas para
#   detectar drones (590.000 €) para los buques de la Operación Atalanta (Índico)
#  El Español, 02-12: la fragata Santa María abordó un petrolero de la flota fantasma rusa (anunciado el 1-12)
#  Imágenes (Wikimedia Commons, uso libre): media/2026-12-16_24h/creditos.txt

LAHAYA = [4.31, 52.08]
FRONTERA_FI = [29.0, 65.5]
KIEV = [30.52, 50.45]
NOVAYA_GUTA = [31.0, 52.1]
CUERNO = [46.0, 11.5]

GUION = {
    "name": "2026-12-16_24h",
    "tempo": 1.1,
    "hook": {
        "cam": [18, 49, 1250], "drift": [6, 2, 1.2],
        "countries": ["nl"], "enemy": ["ru"],
        "lines": [
            {"text": "Espías europeos sabotean a Rusia en secreto para ayudar a Ucrania, según un diario holandés.",
             "keys": ["Espías", "sabotean", "secreto"]},
        ],
    },
    "stories": [
        {
            "id": "nl", "place": "La Haya · Países Bajos", "focus": LAHAYA, "zoom": 2600, "drift": [1.5, -0.5, 1.1],
            "countries": ["nl"],
            "pins": [{"lon": 4.31, "lat": 52.08, "label": "LA HAYA", "at": 0.6}],
            "lines": [
                {"text": "La red se llama Legoland. Sus hackers atacan los sistemas que Rusia usa en la guerra.",
                 "keys": ["Legoland.", "hackers", "guerra."],
                 "card": {"type": "news", "outlet": "The Moscow Times", "kind": "paper", "date": "15 DIC 2026", "translated": True,
                          "headline": "Agencias de espionaje europeas lanzan ciberataques encubiertos contra Rusia, según De Volkskrant",
                          "keys": ["ciberataques", "encubiertos"],
                          "image": "media/2026-12-16_24h/nl.jpg", "credit": "La Haya. Foto: Txllxt TxllxT, CC BY-SA 4.0"}},
                {"text": "La mayoría de los ministros holandeses ni lo sabía. Y su Gobierno responde: no estamos en guerra con Rusia.",
                 "keys": ["ministros", "no", "guerra"],
                 "card": {"type": "stat", "title": "La red secreta «Legoland»",
                          "rows": [["2024", "nace de un grupo liderado por Londres"], ["2.º", "puesto probable de Países Bajos"]],
                          "note": "De Volkskrant, vía DutchNews.nl. 15 DIC 2026"}},
            ],
        },
        {
            "id": "fi", "place": "Frontera de Finlandia con Rusia", "focus": FRONTERA_FI, "zoom": 2300,
            "countries": ["fi"], "enemy": ["ru"],
            "lines": [
                {"text": "Y los vecinos de Rusia se protegen: Finlandia pondrá un sistema contra drones en su frontera.",
                 "keys": ["Finlandia", "drones", "frontera."],
                 "card": {"type": "news", "outlet": "Euronews", "kind": "tv", "date": "16 DIC 2026", "translated": True,
                          "headline": "Finlandia reforzará su defensa contra drones con un nuevo sistema en la frontera con Rusia",
                          "keys": ["drones", "frontera"],
                          "image": "media/2026-12-16_24h/fi.jpg", "credit": "Frontera entre Finlandia y Rusia. Foto: Fanny Schertzer, CC BY-SA 3.0"}},
                {"text": "Son mil trescientos cuarenta kilómetros. Solo la primera fase cuesta setenta y seis millones de euros.",
                 "caption": "Son 1.340 kilómetros. Solo la primera fase cuesta 76 millones de euros.",
                 "keys": ["1.340", "76", "millones"],
                 "card": {"type": "stat", "title": "La frontera de Finlandia con Rusia",
                          "rows": [["1.340", "kilómetros"], ["76 M€", "primera fase del sistema"]],
                          "note": "Guardia de Fronteras de Finlandia, vía Euronews. 16 DIC 2026"}},
            ],
        },
        {
            "id": "kie", "place": "Kiev · Ucrania", "focus": KIEV, "zoom": 2300,
            "countries": ["ua"], "enemy": ["ru"],
            "pins": [{"lon": 30.52, "lat": 50.45, "label": "KIEV", "at": 0.6}],
            "lines": [
                {"text": "Mientras tanto, misiles rusos matan a siete personas en Kiev.",
                 "caption": "Mientras tanto, misiles rusos matan a 7 personas en Kiev.",
                 "keys": ["misiles", "7", "Kiev."],
                 "card": {"type": "stat", "title": "El ataque a Kiev",
                          "rows": [["7", "muertos"], ["20", "heridos, 4 de ellos niños"]],
                          "note": "Administración militar de Kiev, vía Kyiv Post. 16 DIC 2026"}},
                {"text": "Y Zelenski hace una oferta: dejará de ser presidente si Putin para la guerra.",
                 "keys": ["Zelenski", "dejará", "Putin"],
                 "card": {"type": "news", "outlet": "RBC-Ukraine", "kind": "agency", "date": "15 DIC 2026", "translated": True,
                          "headline": "Zelenski dice que dejará el cargo si Putin pone fin a la guerra contra Ucrania",
                          "keys": ["dejará", "cargo"],
                          "image": "media/2026-12-16_24h/kie.jpg", "credit": "Kiev. Foto: spoilt.exile, CC BY-SA 2.0"}},
            ],
            "quotes": [{"text": "Si el precio soy yo, estoy listo desde ayer", "who": "Volodímir Zelenski, presidente de Ucrania",
                        "at": {"line": "kie2", "off": 2.6}, "y": 1180}],
            "tail": 1.2,
        },
        {
            "id": "gut", "place": "Frontera de Bielorrusia", "focus": NOVAYA_GUTA, "zoom": 2600,
            "countries": ["by", "ua"], "enemy": ["ru"],
            "pins": [{"lon": 31.0, "lat": 52.1, "label": "NOVAYA GUTA", "sub": "Canje de presos", "at": 0.6}],
            "lines": [
                {"text": "Aun así, hoy sigue el mayor canje de presos de la guerra: tres mil cuatrocientos cuatro vuelven a casa, según Estados Unidos.",
                 "caption": "Aun así, hoy sigue el mayor canje de presos de la guerra: 3.404 vuelven a casa, según Estados Unidos.",
                 "keys": ["canje", "3.404", "casa,"],
                 "card": {"type": "news", "outlet": "Reuters (vía Yahoo)", "kind": "agency", "date": "16 DIC 2026", "translated": True,
                          "headline": "Ucrania y Rusia comienzan el segundo día del mayor canje de prisioneros",
                          "keys": ["mayor", "canje"]}},
            ],
            "quotes": [{"text": "Hoy es un gran avance", "who": "Jared Kushner, enviado de Estados Unidos",
                        "at": {"line": "gut1", "off": 4.2}, "y": 1180}],
        },
        {
            "id": "es", "place": "¿Y España?", "focus": CUERNO, "zoom": 1900, "drift": [-1.5, -1.0, 1.1],
            "countries": ["es", "so"],
            "pins": [{"lon": 47.0, "lat": 11.6, "label": "GOLFO DE ADÉN", "sub": "Barcos españoles", "at": 0.6}],
            "lines": [
                {"text": "¿Y España? Compra de urgencia sistemas para detectar drones, para sus barcos militares en el Índico.",
                 "keys": ["España?", "urgencia", "drones,"],
                 "card": {"type": "news", "outlet": "Estrella Digital", "kind": "paper", "date": "15 DIC 2026",
                          "headline": "Defensa recurre a la vía de emergencia para proteger de los drones a los buques de la Armada desplegados en Atalanta",
                          "keys": ["emergencia", "drones"],
                          "image": "media/2026-12-16_24h/es.jpg", "credit": "Fragata Santa María. Foto de archivo: Marina de EE. UU."}},
                {"text": "Allí, hace dos semanas, una fragata española abordó un petrolero sospechoso de ayudar a Rusia a esquivar las sanciones.",
                 "keys": ["fragata", "petrolero", "sanciones."],
                 "card": {"type": "stat", "off": 0.5, "title": "La Armada en el Índico",
                          "rows": [["590.000 €", "dos detectores de drones"], ["1 DIC", "aborda un petrolero sospechoso"]],
                          "note": "Estrella Digital, 15 DIC, y El Español, 2 DIC 2026"}},
            ],
        },
        {
            "id": "q", "place": "¿Y tú qué crees?", "cam": [20, 50, 1300], "drift": [6, 1, 0.9],
            "lines": [
                {"text": "¿Debe Europa atacar a Rusia por internet? Te leo en comentarios.",
                 "keys": ["Europa", "internet?", "comentarios."]},
            ],
        },
    ],
    "post": """Las últimas 24 horas en geopolítica, en 1 minuto 🌍
🇳🇱 Una red secreta de espías europeos, «Legoland», sabotea sistemas que Rusia usa en la guerra, a petición de Ucrania, según De Volkskrant. Países Bajos dice que no está en guerra con Rusia
🇫🇮 Finlandia pondrá un sistema antidrones en su frontera con Rusia: 1.340 km y 76 millones de euros solo en la primera fase
🇺🇦 Misiles rusos matan a 7 personas en Kiev. Zelenski ofrece dejar el cargo si Putin para la guerra
🔁 Segundo día del mayor canje de presos de la guerra: 3.404 vuelven a casa, según EE. UU.
🇪🇸 España compra de urgencia detectores de drones para sus buques en el Índico, donde el 1 de diciembre abordó un petrolero sospechoso de pertenecer a la «flota fantasma» rusa
¿Debe Europa atacar a Rusia por internet? 👇
Fuentes: De Volkskrant (vía The Moscow Times y DutchNews), Euronews, Kyiv Post, RBC-Ukraine, Reuters, Estrella Digital, El Español. Fotos: Wikimedia Commons (créditos en el vídeo).
#geopolitica #noticias #rusia #ucrania #europa #finlandia #españa""",
}
