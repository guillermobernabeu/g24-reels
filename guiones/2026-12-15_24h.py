# Guion G24 v4 — Las últimas 24 horas en geopolítica, 15 de diciembre de 2026
# Hilo de fondo: ¿se acerca Europa a una guerra con Rusia?
# Fuentes comprobadas (abiertas el 15-12-2026):
#  Euronews, 14-12: Reino Unido atribuye a una unidad del FSB (Centro 16) un ciberataque de junio contra su sector energético, «el primero conocido
#   de su clase»; impacto limitado, el suministro nunca corrió peligro; misma unidad señalada por el ataque a la red polaca (dic 2025); Peskov lo niega
#  Ukrinform, 15-12: confirma las sanciones británicas al Centro 16 del FSB (14-12); Burnham: «Russian aggression doesn't stop at Ukraine's borders»
#  Euronews ES, 15-12 (13:05): al menos 16 aviones Il-76 y An-124 llegaron a Kaliningrado entre el 9 y el 12 de diciembre (observadores OSINT);
#   carga desconocida; Lituania lo relaciona con un relevo de personal; máximo semanal de su registro (desde feb 2025)
#  Ukrinform, 15-12: 131 drones rusos en la noche del 14 al 15, 113 neutralizados, impactos en 12 lugares
#  Censor.net (Ministerio de Energía de Ucrania), 15-12: cortes de luz en 8 regiones por los ataques rusos
#  Euronews y Demócrata (Agencias), 15-12: el mayor canje de presos de la guerra, previsto 15 y 16 dic en Gómel (Bielorrusia); 1.702 por bando según Trump
#  Infobae (EFE), 15-12: la Guardia Revolucionaria iraní dice que 8 petroleros han chocado con minas junto a Ormuz desde el lunes (EFE no pudo verificarlo)
#  Al Arabiya, 14-12: CENTCOM niega un anuncio iraní anterior (cinco buques, domingo 13): ningún barco ha chocado con minas en las rutas internacionales
#  The Objective, 15-12: Cuerpo, fuera de la foto de familia del G20; el protocolo de EE. UU. la limitó a presidentes y primeros ministros
#  Imágenes (Wikimedia Commons, uso libre): media/2026-12-15_24h/creditos.txt

LONDRES = [-0.13, 51.50]
KALININGRADO = [20.51, 54.71]
GOMEL = [30.98, 52.43]
ORMUZ = [56.4, 27.1]

GUION = {
    "name": "2026-12-15_24h",
    "tempo": 1.1,
    "hook": {
        "cam": [10, 47, 1250], "drift": [-6, 2, 1.2],
        "countries": ["gb"], "enemy": ["ru"],
        "lines": [
            {"text": "Reino Unido acusa a Rusia de un ciberataque contra su energía. Es el primero que se conoce.",
             "keys": ["Rusia", "ciberataque", "primero"]},
        ],
    },
    "stories": [
        {
            "id": "uk", "place": "Londres · Reino Unido", "focus": LONDRES, "zoom": 2600,
            "countries": ["gb"], "enemy": ["ru"],
            "pins": [{"lon": -0.13, "lat": 51.50, "label": "LONDRES", "at": 0.6}],
            "lines": [
                {"text": "Fue en junio. Londres señala a una unidad del servicio secreto ruso, y acaba de sancionarla.",
                 "keys": ["junio.", "secreto", "sancionarla."],
                 "card": {"type": "news", "outlet": "Euronews", "kind": "tv", "date": "14 DIC 2026", "translated": True,
                          "headline": "Reino Unido culpa al FSB ruso del primer ciberataque estatal conocido contra su sector energético",
                          "keys": ["FSB", "ciberataque"],
                          "image": "media/2026-12-15_24h/uk.jpg", "credit": "Red eléctrica británica. Foto: Mick Watson, CC BY-SA 2.0"}},
                {"text": "El daño fue pequeño, pero también la culpan de atacar la red eléctrica de Polonia. Rusia lo niega.",
                 "keys": ["Polonia.", "niega."],
                 "card": {"type": "stat", "title": "Lo que Londres atribuye a esa unidad",
                          "rows": [["DIC 2025", "red eléctrica de Polonia"], ["JUN 2026", "energía británica"]],
                          "note": "Gobierno británico. Rusia: «acusaciones sin fundamento». 14 DIC 2026"}},
            ],
            "quotes": [{"text": "La agresión rusa no se detiene en las fronteras de Ucrania", "who": "Andy Burnham, primer ministro británico",
                        "at": {"line": "uk1", "off": 2.7}, "y": 1180}],
        },
        {
            "id": "kal", "place": "Kaliningrado · Rusia", "focus": KALININGRADO, "zoom": 2600, "drift": [1.0, -1.0, 1.1],
            "countries": ["pl", "lt"], "enemy": ["ru"],
            "pins": [{"lon": 20.51, "lat": 54.71, "label": "KALININGRADO", "at": 0.6}],
            "lines": [
                {"text": "Y esto llega justo cuando Rusia manda más aviones militares a Kaliningrado, su territorio junto a Polonia.",
                 "keys": ["aviones", "Kaliningrado,", "Polonia."],
                 "card": {"type": "news", "outlet": "Euronews", "kind": "tv", "date": "15 DIC 2026",
                          "headline": "Aumentan los vuelos de transporte militar rusos a Kaliningrado mientras Putin anuncia un refuerzo en la zona",
                          "keys": ["vuelos", "Kaliningrado"],
                          "image": "media/2026-12-15_24h/kal.jpg", "credit": "Kaliningrado. Foto: A.Savin, FAL"}},
                {"text": "Al menos dieciséis en cuatro días. Nadie sabe qué llevan; Lituania cree que es un relevo de soldados.",
                 "caption": "Al menos 16 en 4 días. Nadie sabe qué llevan; Lituania cree que es un relevo de soldados.",
                 "keys": ["16", "Nadie", "relevo"],
                 "card": {"type": "stat", "title": "Aviones militares a Kaliningrado",
                          "rows": [["16", "del 9 al 12 de diciembre"], ["¿?", "carga desconocida"]],
                          "note": "Observadores de vuelos, vía Euronews. 15 DIC 2026"}},
            ],
        },
        {
            "id": "ucr", "place": "Ucrania", "focus": "ua",
            "countries": ["ua"], "enemy": ["ru"],
            "drones": [{"from": [39.5, 52.0], "to": [35.0, 48.5], "at": 0.3}],
            "lines": [
                {"text": "Mientras tanto, otra noche de ataques en Ucrania: ciento treinta y un drones rusos.",
                 "caption": "Mientras tanto, otra noche de ataques en Ucrania: 131 drones rusos.",
                 "keys": ["131", "drones"],
                 "card": {"type": "stat", "title": "La noche en Ucrania",
                          "rows": [["131", "drones lanzados por Rusia"], ["113", "derribados o neutralizados"]],
                          "note": "Fuerza Aérea de Ucrania. 15 DIC 2026"}},
                {"text": "Y los ataques dejan cortes de luz en ocho regiones.",
                 "caption": "Y los ataques dejan cortes de luz en 8 regiones.",
                 "keys": ["luz", "8"],
                 "card": {"type": "news", "outlet": "Censor.net", "kind": "paper", "date": "15 DIC 2026", "translated": True,
                          "headline": "Los ataques rusos dejan sin electricidad a parte de los consumidores en 8 regiones",
                          "keys": ["electricidad", "8"]}},
            ],
        },
        {
            "id": "gom", "place": "Gómel · Bielorrusia", "focus": GOMEL, "zoom": 2600,
            "countries": ["by", "ua"], "enemy": ["ru"],
            "pins": [{"lon": 30.98, "lat": 52.43, "label": "GÓMEL", "sub": "Canje de presos", "at": 0.6}],
            "lines": [
                {"text": "Y aun así, los dos bandos preparan en Bielorrusia el mayor canje de presos de la guerra, entre hoy y mañana.",
                 "keys": ["Bielorrusia", "mayor", "canje"],
                 "card": {"type": "news", "outlet": "Demócrata", "kind": "agency", "date": "15 DIC 2026",
                          "headline": "Bielorrusia prepara en Gomel el mayor canje de prisioneros entre Kiev y Moscú de la guerra",
                          "keys": ["mayor", "canje"],
                          "image": "media/2026-12-15_24h/gom.jpg", "credit": "Gómel. Foto: Dark jupp, CC BY-SA 3.0"}},
                {"text": "Según Trump, volverán a casa mil setecientos dos de cada lado.",
                 "caption": "Según Trump, volverán a casa 1.702 de cada lado.",
                 "keys": ["casa", "1.702"],
                 "card": {"type": "stat", "title": "El canje, en cifras",
                          "rows": [["1.702", "presos por bando"], ["15-16 DIC", "en la frontera de Bielorrusia"]],
                          "note": "Cifra dada por Donald Trump. Euronews, 15 DIC 2026"}},
            ],
            "quotes": [{"text": "Este intercambio es fruto de una intensa labor conjunta", "who": "Yana Lantratova, defensora rusa de derechos humanos",
                        "at": {"line": "gom1", "off": 3.6}, "y": 1180}],
        },
        {
            "id": "orm", "place": "Estrecho de Ormuz · Irán", "focus": ORMUZ, "zoom": 2600, "drift": [-1.0, 1.0, 1.1],
            "countries": ["ir"],
            "pins": [{"lon": 56.4, "lat": 26.6, "label": "ORMUZ", "at": 0.6}],
            "lines": [
                {"text": "Lejos de Europa, tensión en Ormuz, el gran paso del petróleo.",
                 "keys": ["Ormuz,", "petróleo."],
                 "card": {"type": "photo", "image": "media/hormuz_iss.jpg", "credit": "Estrecho de Ormuz desde el espacio. Foto: NASA",
                          "label": "ESTRECHO DE ORMUZ · La salida al mar del petróleo del golfo Pérsico"}},
                {"text": "Irán dice que ocho petroleros han chocado con minas desde el lunes.",
                 "caption": "Irán dice que 8 petroleros han chocado con minas desde el lunes.",
                 "keys": ["8", "minas"],
                 "card": {"type": "news", "outlet": "EFE (vía Infobae)", "kind": "agency", "date": "15 DIC 2026",
                          "headline": "La Guardia Revolucionaria iraní afirma que otros dos buques chocaron con minas en Ormuz",
                          "keys": ["minas", "Ormuz"]}},
                {"text": "No está confirmado, y Estados Unidos ya desmintió un anuncio parecido el domingo.",
                 "keys": ["No", "desmintió"],
                 "card": {"type": "stat", "title": "Dos versiones",
                          "rows": [["IRÁN", "8 petroleros alcanzados"], ["EE. UU.", "ninguno en las rutas (domingo)"]],
                          "note": "EFE, 15 DIC, y Al Arabiya, 14 DIC 2026"}},
            ],
        },
        {
            "id": "es", "place": "¿Y España?", "focus": [-82.0, 30.5], "zoom": 1700, "drift": [-1.5, 1.2, 1.12],
            "countries": ["es", "us"],
            "pins": [{"lon": -80.19, "lat": 25.76, "label": "MIAMI", "sub": "Cumbre del G20", "at": 0.6}],
            "lines": [
                {"text": "¿Y España? Se queda fuera de la foto de líderes del ge veinte, en Miami.",
                 "caption": "¿Y España? Se queda fuera de la foto de líderes del G20, en Miami.",
                 "keys": ["España?", "foto", "G20,"],
                 "card": {"type": "news", "outlet": "The Objective", "kind": "paper", "date": "15 DIC 2026",
                          "headline": "España desaparece en el G-20 de Trump: Cuerpo se queda fuera de la foto de familia",
                          "keys": ["España", "foto"]}},
                {"text": "Sánchez no fue, y solo posaron presidentes y primeros ministros.",
                 "keys": ["Sánchez", "presidentes"],
                 "card": {"type": "stat", "title": "La foto del G20",
                          "rows": [["35", "líderes junto a Trump"], ["CUERPO", "vicepresidente: no posó"]],
                          "note": "The Objective. 15 DIC 2026"}},
            ],
        },
        {
            "id": "q", "place": "¿Y tú qué crees?", "cam": [20, 50, 1300], "drift": [6, 1, 0.9],
            "lines": [
                {"text": "¿Crees que los ciberataques son ya una forma de guerra? Te leo en comentarios.",
                 "keys": ["ciberataques", "guerra?", "comentarios."]},
            ],
        },
    ],
    "post": """Las últimas 24 horas en geopolítica, en 1 minuto 🌍
🇬🇧 Reino Unido acusa al servicio secreto ruso del primer ciberataque conocido contra su sector energético y sanciona a la unidad. Moscú lo niega
✈️ Al menos 16 aviones militares de carga rusos llegan a Kaliningrado en 4 días. Lituania cree que es un relevo de tropas
🇺🇦 Otra noche de ataques: 131 drones rusos y cortes de luz en 8 regiones de Ucrania
🔁 Bielorrusia acoge el 15 y 16 de diciembre el mayor canje de presos de la guerra: 1.702 por bando, según Trump
🛢️ Irán dice que 8 petroleros han chocado con minas junto a Ormuz desde el lunes. Sin confirmar; EE. UU. ya desmintió un anuncio parecido el domingo
🇪🇸 España, fuera de la foto de líderes del G20: Sánchez no fue y solo posaron presidentes y primeros ministros
¿Crees que los ciberataques son ya una forma de guerra? 👇
Fuentes: Euronews, Ukrinform, Censor.net, Demócrata, EFE (vía Infobae), Al Arabiya, The Objective. Fotos: Wikimedia Commons (créditos en el vídeo).
#geopolitica #noticias #rusia #reinounido #ucrania #europa #españa""",
}
