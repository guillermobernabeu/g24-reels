# Guion G24 v5 — Las últimas 24 horas en geopolítica, 21 de diciembre de 2026
# Hilo de fondo: ¿se acerca Europa a una guerra con Rusia?
# Fuentes comprobadas (abiertas el 21-12-2026):
#  Euronews (Nathan Rennolds), 20-12 (10:30, act. 15:32 CET): Ucrania ataca de nuevo el puente de Crimea el domingo 20-12; Aksiónov: más de 200 drones
#   y misiles, tráfico suspendido, «The enemy has once again attacked the Crimean Bridge»; Estado Mayor ucraniano: tramo ferroviario y arco
#   «unusable for transport», más de 20 impactos; ataque previo el viernes 18-12. Zelenski: 4 muertos y 65 heridos en 24 h; más de 40.000 familias
#   sin luz en la región de Zaporiyia por el impacto en una subestación; en una semana, unos 2.200 drones de ataque, más de 1.000 bombas aéreas y
#   25 misiles; pide acelerar los misiles antiaéreos
#  La Razón (México), 21-12 (07:00): segundo ataque en tres días, trenes a Crimea parados; Zelenski: «Zaporiyia sufre ataques rusos tan brutales todos los días»
#  Kyiv Independent (Tania Myronyshena), 21-12 (12:28 Kiev): el general Andrii Biletskyi: el Tercer Cuerpo recupera unos 100 km² en Donetsk y Lugansk
#   (5.ª fase de la operación Vivaldi; unos 400 km² en total); tomar todo el Donbás es uno de los grandes objetivos de Moscú
#  Infobae, 21-12 (05:11 UTC, con AP): la OTAN se prepara para un 2027 de más tensión con Rusia: refuerzo del flanco este y más ejercicios (Estonia, mar
#   Negro, Alemania, Mediterráneo); Rutte: «No estamos en guerra, pero tampoco estamos en paz»; alto mando OTAN (AP): «No hemos detectado indicios de
#   que las fuerzas militares rusas estén a punto de atacar a la OTAN»
#  Estrella Digital, 18-12 (10:31): la fragata Santa María aborda el 16-12 en el golfo de Adén el petrolero sin bandera MD Miranda (sancionado por la UE,
#   flota fantasma rusa), segundo abordaje tras el del Soufia 1 (1-12); sin daños, el buque siguió su ruta
#  Imágenes (Wikimedia Commons, uso libre): media/2026-12-21_24h/creditos.txt, media/clips/creditos.txt, media/people/creditos.txt

KERCH = [36.51, 45.31]
ZAP = [35.14, 47.84]
KIEV = [30.52, 50.45]
LYMAN = [37.81, 48.99]
BRUSELAS = [4.35, 50.85]
ADEN = [45.03, 12.80]
MADRID = [-3.70, 40.42]

P = lambda n, r, f, **k: dict(name=n, role=r, flag=f, **k)
PUTIN = P("Vladimir Putin", "Presidente de Rusia", "ru")
ZEL = P("Volodímir Zelenski", "Presidente de Ucrania", "ua", photo="media/people/volodimir_zelenski.jpg")
RUTTE = P("Mark Rutte", "Secretario general de la OTAN", "nl")

GUION = {
    "name": "2026-12-21_24h",
    "tempo": 1.0,
    "hook": {
        "cam": [36, 46, 1500], "drift": [-2, 1, 1.2],
        "countries": ["ua"], "enemy": ["ru"],
        "lines": [
            {"text": "Más de doscientos drones y misiles contra el puente que une Rusia con Crimea. Segundo ataque en tres días.",
             "caption": "Más de 200 drones y misiles contra el puente que une Rusia con Crimea. Segundo ataque en 3 días.",
             "keys": ["200", "puente", "Crimea."]},
        ],
        "media": [
            {"clip": "media/clips/kerch.mp4", "ss": 0, "label": "Puente de Crimea · archivo", "src": "KREMLIN.RU"},
            {"faces": [ZEL, PUTIN]},
        ],
    },
    "stories": [
        {
            "id": "ker", "place": "Puente de Crimea", "focus": KERCH, "zoom": 2300, "drift": [-1.0, 0.5, 1.1],
            "countries": ["ua"], "enemy": ["ru"],
            "pins": [{"lon": 36.51, "lat": 45.31, "label": "PUENTE DE CRIMEA", "sub": "19 km entre Rusia y Crimea", "at": 0.6}],
            "lines": [
                {"text": "Ucrania dice que la vía del tren ha quedado inservible. Los trenes a Crimea, parados.",
                 "keys": ["tren", "inservible.", "parados."],
                 "card": {"type": "news", "outlet": "Euronews", "kind": "tv", "date": "20 DIC 2026", "translated": True,
                          "headline": "Ucrania lanza un nuevo ataque contra el puente de Crimea, según Rusia",
                          "keys": ["nuevo ataque", "Crimea"]}},
                {"text": "En noviembre, otro ataque ya derrumbó parte del puente.",
                 "keys": ["noviembre,", "derrumbó", "puente."]},
            ],
            "quotes": [{"text": "El enemigo ha vuelto a atacar el puente", "who": "Serguéi Aksiónov, jefe de Crimea nombrado por Moscú",
                        "at": {"line": "ker1", "off": 3.2}, "y": 1180}],
            "media": [
                {"clip": "media/clips/kerch.mp4", "ss": 8, "label": "Puente de Crimea · archivo", "src": "KREMLIN.RU"},
                {"faces": [PUTIN]},
            ],
        },
        {
            "id": "zap", "place": "Zaporiyia · Ucrania", "focus": ZAP, "zoom": 2300, "drift": [-1.0, 0.5, 1.1],
            "countries": ["ua"], "enemy": ["ru"],
            "pins": [{"lon": 35.14, "lat": 47.84, "label": "ZAPORIYIA", "at": 0.6}],
            "lines": [
                {"text": "Rusia sigue golpeando Ucrania. En Zaporiyia, más de cuarenta mil familias se quedan sin luz.",
                 "caption": "Rusia sigue golpeando Ucrania. En Zaporiyia, más de 40.000 familias se quedan sin luz.",
                 "keys": ["Zaporiyia,", "40.000", "luz."],
                 "card": {"type": "stat", "title": "Un día de ataques rusos",
                          "rows": [["4", "muertos"], ["65", "heridos"], ["40.000+", "familias sin luz en Zaporiyia"]],
                          "note": "Zelenski, vía Euronews. 20 DIC 2026"}},
            ],
            "quotes": [{"text": "Zaporiyia sufre ataques así todos los días", "who": "Volodímir Zelenski, presidente de Ucrania",
                        "at": {"line": "zap1", "off": 3.6}, "y": 1180}],
            "media": [
                {"image": "media/2026-12-21_24h/zap.jpg", "label": "Zaporiyia · archivo", "src": "ALEXEY TOLMACHOV · CC BY-SA"},
                {"faces": [ZEL]},
            ],
        },
        {
            "id": "kie", "place": "Kiev · Ucrania", "focus": KIEV, "zoom": 2300,
            "countries": ["ua"], "enemy": ["ru"],
            "pins": [{"lon": 30.52, "lat": 50.45, "label": "KIEV", "at": 0.6}],
            "lines": [
                {"text": "En solo una semana, unos dos mil doscientos drones. Zelenski pide a sus aliados más defensas antiaéreas.",
                 "caption": "En solo una semana, unos 2.200 drones. Zelenski pide a sus aliados más defensas antiaéreas.",
                 "keys": ["semana,", "2.200", "antiaéreas."],
                 "card": {"type": "stat", "title": "Una semana de ataques rusos",
                          "rows": [["2.200", "drones de ataque"], ["1.000+", "bombas lanzadas desde aviones"], ["25", "misiles"]],
                          "note": "Zelenski, vía Euronews. 20 DIC 2026"}},
            ],
            "media": [
                {"clip": "media/clips/kyiv.mp4", "ss": 0, "label": "Kiev tras un ataque ruso, 1 dic 2026", "src": "ARCHIVO"},
                {"clip": "media/clips/patriot.mp4", "ss": 1, "label": "Defensa antiaérea · archivo", "src": "EJÉRCITO DE EE. UU."},
            ],
        },
        {
            "id": "don", "place": "Donbás · Ucrania", "focus": LYMAN, "zoom": 2300,
            "countries": ["ua"], "enemy": ["ru"],
            "pins": [{"lon": 37.81, "lat": 48.99, "label": "LYMAN", "sub": "Frente del Donbás", "at": 0.6}],
            "lines": [
                {"text": "Mientras tanto, Ucrania dice haber recuperado cien kilómetros cuadrados en el Donbás, la región que Putin más quiere.",
                 "caption": "Mientras tanto, Ucrania dice haber recuperado 100 km² en el Donbás, la región que Putin más quiere.",
                 "keys": ["recuperado", "Donbás,", "Putin"],
                 "card": {"type": "news", "outlet": "Kyiv Independent", "kind": "paper", "date": "21 DIC 2026", "translated": True,
                          "headline": "Ucrania recupera otros 100 km² en el Donbás, según su ejército",
                          "keys": ["recupera", "Donbás"]}},
                {"text": "Así frena el avance ruso hacia ciudades como Kramatorsk.",
                 "keys": ["frena", "ruso", "Kramatorsk."],
                 "card": {"type": "stat", "title": "La contraofensiva en el Donbás",
                          "rows": [["100 km²", "recuperados en la última fase"], ["400 km²", "en toda la operación"]],
                          "note": "Kyiv Independent. 21 DIC 2026"}},
            ],
            "media": [
                {"faces": [PUTIN]},
                {"clip": "media/clips/zel.mp4", "ss": 2, "label": "Volodímir Zelenski · archivo", "src": "PRESIDENCIA DE UCRANIA"},
            ],
        },
        {
            "id": "ota", "place": "Bruselas · OTAN", "focus": BRUSELAS, "zoom": 2300,
            "countries": ["be"], "enemy": ["ru"],
            "pins": [{"lon": 4.35, "lat": 50.85, "label": "BRUSELAS", "sub": "Sede de la OTAN", "at": 0.6}],
            "lines": [
                {"text": "Y la OTAN se prepara para un dos mil veintisiete más tenso, con más maniobras cerca de Rusia.",
                 "caption": "Y la OTAN se prepara para un 2027 más tenso, con más maniobras cerca de Rusia.",
                 "keys": ["OTAN", "2027", "maniobras"],
                 "card": {"type": "news", "outlet": "Infobae (con AP)", "kind": "paper", "date": "21 DIC 2026",
                          "headline": "La OTAN se prepara para un 2027 de mayor tensión con Rusia",
                          "keys": ["2027", "tensión"]}},
                {"text": "Aunque un alto mando de la OTAN dice que no ve señales de que Rusia vaya a atacar.",
                 "keys": ["OTAN", "señales", "atacar."],
                 "card": {"type": "news", "outlet": "AP (vía Infobae)", "kind": "agency", "date": "21 DIC 2026",
                          "headline": "Un alto mando de la OTAN: «No hemos detectado indicios de que Rusia esté a punto de atacar»",
                          "keys": ["indicios", "atacar"]}},
            ],
            "quotes": [{"text": "No estamos en guerra, pero tampoco en paz", "who": "Mark Rutte, secretario general de la OTAN",
                        "at": {"line": "ota1", "off": 3.4}, "y": 1180}],
            "media": [
                {"faces": [RUTTE]},
                {"clip": "media/clips/brussels.mp4", "ss": 2, "label": "Bruselas · archivo", "src": "COMISIÓN EUROPEA"},
            ],
        },
        {
            "id": "es", "place": "¿Y España?", "focus": ADEN, "zoom": 2000, "drift": [-1.0, 0.8, 1.1],
            "countries": ["es"],
            "pins": [{"lon": 45.03, "lat": 12.80, "label": "GOLFO DE ADÉN", "at": 0.6}],
            "lines": [
                {"text": "¿Y España? Una fragata española aborda en el golfo de Adén un petrolero sin bandera de la flota fantasma, los barcos con los que Rusia esquiva las sanciones. Es el segundo en quince días.",
                 "caption": "¿Y España? Una fragata española aborda en el golfo de Adén un petrolero sin bandera de la flota fantasma, los barcos con los que Rusia esquiva las sanciones. Es el segundo en 15 días.",
                 "keys": ["España?", "petrolero", "segundo"],
                 "card": {"type": "news", "outlet": "Estrella Digital", "kind": "paper", "date": "18 DIC 2026",
                          "headline": "La Armada estrecha el cerco a la flota fantasma rusa con un segundo abordaje a un petrolero en 15 días",
                          "keys": ["flota fantasma", "segundo abordaje"],
                          "image": "media/2026-12-21_24h/fragata.jpg", "credit": "Fragata Santa María. Foto: Marina de EE. UU., dominio público"}},
            ],
            "media": [
                {"image": "media/2026-12-21_24h/fragata.jpg", "label": "Fragata Santa María (F-81) · archivo", "src": "MARINA DE EE. UU."},
            ],
        },
        {
            "id": "q", "place": "¿Y tú qué crees?", "cam": [25, 50, 1300], "drift": [5, 1, 0.9],
            "lines": [
                {"text": "¿Será dos mil veintisiete el año más tenso entre Europa y Rusia? Te leo en comentarios.",
                 "caption": "¿Será 2027 el año más tenso entre Europa y Rusia? Te leo en comentarios.",
                 "keys": ["2027", "Rusia?", "comentarios."]},
            ],
            "media": [{"faces": [PUTIN, RUTTE]}],
        },
    ],
    "post": """Las últimas 24 horas en geopolítica, en 1 minuto 🌍
🌉 Ucrania vuelve a atacar el puente de Crimea con más de 200 drones y misiles (según Rusia): segundo ataque en tres días. Kiev dice que la vía del tren ha quedado inservible
🇺🇦 Rusia sigue golpeando Ucrania: 4 muertos, 65 heridos y más de 40.000 familias sin luz en Zaporiyia. En una semana, unos 2.200 drones de ataque, más de 1.000 bombas aéreas y 25 misiles
🇺🇦 Ucrania dice haber recuperado otros 100 km² en el Donbás, la región que Moscú quiere conquistar entera
🇧🇪 La OTAN se prepara para un 2027 de más tensión con Rusia. Rutte: «No estamos en guerra, pero tampoco estamos en paz»
🇪🇸 La fragata Santa María aborda en el golfo de Adén un petrolero sin bandera de la «flota fantasma» rusa, el segundo en 15 días
¿Será 2027 el año más tenso entre Europa y Rusia? 👇
Fuentes: Euronews, La Razón, Kyiv Independent, Infobae (con AP), Estrella Digital. Imágenes: Wikimedia Commons (créditos en el vídeo).
#geopolitica #noticias #rusia #ucrania #otan #crimea #europa #españa""",
}
