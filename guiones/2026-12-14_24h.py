# Guion G24 v4 — Las últimas 24 horas en geopolítica, 14 de diciembre de 2026
# Hilo de fondo: ¿se acerca Europa a una guerra con Rusia?
# Fuentes comprobadas (abiertas el 14-12-2026):
#  The Moscow Times, 14-12: el Ministerio de Defensa ruso amplía la tregua a 24-26 dic; quedan 24-26 dic, 31 dic-2 ene y 6-8 ene;
#   «se detendrán por completo» artillería, misiles, ataques aéreos y drones; las tropas darán «una respuesta adecuada» si Ucrania la viola
#  Euronews, 14-12: noche del 13 al 14: Rusia lanza 123 drones; ataque a un tren de cercanías en la región de Dnipropetrovsk (1 muerta, 2 heridos);
#   drones ucranianos contra la fábrica de aviones Beriev (Rostec), un aeródromo y un depósito en Taganrog; incendio en Vorónezh
#  AP (vía KSAT), 14-12: evaluación desclasificada de la inteligencia británica: Rusia «casi seguro» no quiere guerra con la OTAN, pero
#   intensificará la guerra y los ataques híbridos en Europa en 2027; Knighton: 120 misiles Zircon en 2026, +42 % misiles balísticos de corto alcance
#  Infobae (Europa Press), 13-12: Putin: Rusia preparada para repeler un ataque europeo «incluidas las fuerzas estratégicas»; «¿Estáis completamente locos?»
#  ANSA, 14-12: los 27 aprueban políticamente el 22.º paquete de sanciones; sanciones sectoriales prorrogadas tres años por primera vez;
#   veto de entrada a combatientes y excombatientes rusos; Dinamarca pide limitar visados turísticos; Italia, Francia y España, reticentes
#  Imágenes (Wikimedia Commons, uso libre): media/2026-12-14_24h/creditos.txt

MOSCU = [37.62, 55.75]
DNIPRO = [35.05, 48.46]
TAGANROG = [38.90, 47.25]
LONDRES = [-0.13, 51.50]
BRUSELAS = [4.35, 50.85]
MADRID = [-3.70, 40.42]

GUION = {
    "name": "2026-12-14_24h",
    "tempo": 1.1,
    "hook": {
        "cam": [34, 50, 1500], "drift": [-4, 1, 1.2],
        "countries": ["ua"], "enemy": ["ru"],
        "lines": [
            {"text": "Rusia amplía la tregua: también parará la guerra en Navidad. Pero avisa: si Ucrania dispara, responderá.",
             "keys": ["tregua:", "Navidad.", "responderá."]},
        ],
    },
    "stories": [
        {
            "id": "tre", "place": "Tregua · Ucrania y Rusia", "focus": "ua",
            "countries": ["ua"], "enemy": ["ru"],
            "lines": [
                {"text": "Serán tres pausas: en Navidad, en Nochevieja y en la Navidad ortodoxa, a principios de enero.",
                 "keys": ["tres", "Navidad,", "Nochevieja"],
                 "card": {"type": "news", "outlet": "The Moscow Times", "kind": "paper", "date": "14 DIC 2026", "translated": True,
                          "headline": "Rusia amplía su tregua navideña en Ucrania para incluir el 25 de diciembre",
                          "keys": ["tregua", "25"]}},
                {"text": "Ni misiles, ni drones, ni cañonazos en todo el frente. Lo ha ordenado Putin.",
                 "keys": ["misiles,", "drones,", "Putin."],
                 "card": {"type": "stat", "title": "Las tres treguas",
                          "rows": [["24-26 DIC", "Navidad"], ["31 DIC-2 ENE", "Año Nuevo"], ["6-8 ENE", "Navidad ortodoxa"]],
                          "note": "Ministerio de Defensa de Rusia. 14 DIC 2026"}},
            ],
            "quotes": [{"text": "Si Ucrania la rompe, daremos una respuesta adecuada", "who": "Ministerio de Defensa de Rusia",
                        "at": {"line": "tre2", "off": 2.5}, "y": 1180}],
            "tail": 0.6,
        },
        {
            "id": "dni", "place": "Dnipro · Ucrania", "focus": DNIPRO, "zoom": 2600,
            "countries": ["ua"], "enemy": ["ru"],
            "drones": [{"from": [39.5, 49.0], "to": DNIPRO, "at": 0.3}],
            "pins": [{"lon": 35.05, "lat": 48.46, "label": "DNIPRO", "at": 0.8}],
            "lines": [
                {"text": "Y esto llega justo después de otra noche de ataques: ciento veintitrés drones rusos, y un ataque alcanzó un tren de cercanías cerca de Dnipro.",
                 "caption": "Y esto llega justo después de otra noche de ataques: 123 drones rusos, y un ataque alcanzó un tren de cercanías cerca de Dnipro.",
                 "keys": ["123", "tren", "Dnipro."],
                 "card": {"type": "news", "outlet": "Euronews", "kind": "tv", "date": "14 DIC 2026", "translated": True,
                          "headline": "Rusia ataca trenes y hospitales en Ucrania; Ucrania golpea depósitos en Taganrog y Vorónezh",
                          "keys": ["trenes", "Taganrog"],
                          "image": "media/2026-12-14_24h/dni.jpg", "credit": "Estación de Dnipro. Foto: Toss12, CC BY 4.0"}},
            ],
            "quotes": [{"text": "El enemigo ataca el transporte a propósito", "who": "Oleksandr Pertsovski, jefe de los ferrocarriles de Ucrania",
                        "at": {"line": "dni1", "off": 4.4}, "y": 1180}],
        },
        {
            "id": "tag", "place": "Taganrog · Rusia", "focus": TAGANROG, "zoom": 2600, "drift": [-1.0, 1.2, 1.12],
            "countries": ["ua"], "enemy": ["ru"],
            "drones": [{"from": [36.8, 48.6], "to": TAGANROG, "at": 0.3}],
            "pins": [{"lon": 38.90, "lat": 47.22, "label": "TAGANROG", "sub": "Fábrica de aviones", "at": 0.8}],
            "lines": [
                {"text": "Ucrania respondió con drones contra una fábrica de aviones militares en Taganrog, en el sur de Rusia.",
                 "keys": ["drones", "aviones", "Taganrog,"],
                 "card": {"type": "photo", "image": "media/2026-12-14_24h/tag.jpg",
                          "credit": "Puerto de Taganrog. Foto: Alexxx1979, CC BY-SA 4.0",
                          "label": "TAGANROG · Ataque con drones a la fábrica Beriev (Euronews, 14 DIC)"}},
            ],
        },
        {
            "id": "uk", "place": "Londres · Reino Unido", "focus": LONDRES, "zoom": 2600,
            "countries": ["gb"], "enemy": ["ru"],
            "pins": [{"lon": -0.13, "lat": 51.50, "label": "LONDRES", "at": 0.6}],
            "lines": [
                {"text": "Mientras tanto, los espías británicos creen que Rusia no quiere una guerra con la OTAN, pero que el año que viene atacará más a Europa a escondidas: sabotajes y ciberataques.",
                 "keys": ["no", "OTAN,", "sabotajes", "ciberataques."],
                 "card": {"type": "news", "outlet": "AP", "kind": "agency", "date": "14 DIC 2026", "translated": True,
                          "headline": "Rusia probablemente intensificará sus ataques a Ucrania y evitará la guerra con la OTAN, según la inteligencia británica",
                          "keys": ["intensificará", "OTAN"]}},
                {"text": "Y este año Rusia ya ha lanzado ciento veinte misiles hipersónicos, de los que vuelan a más de cinco veces la velocidad del sonido.",
                 "caption": "Y este año Rusia ya ha lanzado 120 misiles hipersónicos, de los que vuelan a más de 5 veces la velocidad del sonido.",
                 "keys": ["120", "hipersónicos,"],
                 "card": {"type": "stat", "title": "Rusia en 2026, según Londres",
                          "rows": [["120", "misiles hipersónicos Zircon"], ["+42 %", "misiles balísticos de corto alcance"]],
                          "note": "Richard Knighton, jefe del Estado Mayor británico. 14 DIC 2026"}},
            ],
            "quotes": [{"text": "Rusia casi seguro no quiere una guerra con la OTAN", "who": "Richard Knighton, jefe del Estado Mayor británico",
                        "at": {"line": "uk1", "off": 4.6}, "y": 1180},
                       {"text": "Putin está intensificando la guerra", "who": "Richard Knighton, jefe del Estado Mayor británico",
                        "at": {"line": "uk2", "off": 3.8}, "y": 1180}],
        },
        {
            "id": "mos", "place": "Moscú · Rusia", "focus": MOSCU, "zoom": 2600,
            "enemy": ["ru"],
            "pins": [{"lon": 37.62, "lat": 55.75, "label": "MOSCÚ", "at": 0.6}],
            "lines": [
                {"text": "Y Putin dice que está listo para defenderse de Europa incluso con armas nucleares, pero que atacar a la OTAN sería de locos.",
                 "keys": ["nucleares,", "OTAN", "locos."],
                 "card": {"type": "news", "outlet": "Infobae", "kind": "paper", "date": "13 DIC 2026",
                          "headline": "Putin asegura que Rusia está preparada para repeler un posible ataque europeo incluso utilizando armas nucleares",
                          "keys": ["armas", "nucleares"]}},
            ],
            "quotes": [{"text": "¿Estáis completamente locos?", "who": "Vladímir Putin, sobre la idea de que Rusia ataque a la OTAN",
                        "at": {"line": "mos1", "off": 3.6}, "y": 1180}],
        },
        {
            "id": "eu", "place": "Bruselas · UE", "focus": BRUSELAS, "zoom": 2200,
            "countries": ["be"], "enemy": ["ru"],
            "pins": [{"lon": 4.35, "lat": 50.85, "label": "BRUSELAS", "sub": "Consejo de la UE", "at": 0.6}],
            "lines": [
                {"text": "En Bruselas, la Unión Europea aprueba nuevas sanciones contra Rusia, y por primera vez durarán tres años.",
                 "keys": ["sanciones", "tres", "años."],
                 "card": {"type": "news", "outlet": "ANSA", "kind": "agency", "date": "14 DIC 2026",
                          "headline": "La UE aprueba nuevas sanciones a Rusia, por tres años",
                          "keys": ["sanciones", "tres"],
                          "image": "media/2026-12-14_24h/eu.jpg", "credit": "Edificio Justus Lipsius. Foto: Szilas, CC BY-SA 4.0"}},
                {"text": "Y los rusos que han luchado en Ucrania ya no podrán entrar en Europa.",
                 "keys": ["luchado", "Europa."],
                 "card": {"type": "stat", "title": "Paquete de sanciones número 22",
                          "rows": [["3 AÑOS", "de duración, por primera vez"], ["PROHIBIDO", "entrar a excombatientes rusos"]],
                          "note": "Ministros de Exteriores de la UE. 14 DIC 2026"}},
            ],
        },
        {
            "id": "es", "place": "¿Y España?", "focus": MADRID, "zoom": 2000, "drift": [-1.0, 0.6, 1.1],
            "countries": ["es", "it", "fr"],
            "pins": [{"lon": -3.70, "lat": 40.42, "label": "MADRID", "at": 0.6}],
            "lines": [
                {"text": "¿Y España? Junto a Italia y Francia, frena la idea de prohibir los visados de turista a los rusos.",
                 "keys": ["España?", "Italia", "Francia,", "visados"],
                 "card": {"type": "photo", "image": "media/2026-12-14_24h/es.jpg",
                          "credit": "Ministerio de Asuntos Exteriores. Foto: Luis García (Zaqarbal), CC BY-SA 3.0",
                          "label": "España, Italia y Francia, reticentes a vetar los visados turísticos rusos (ANSA, 14 DIC)"}},
            ],
        },
        {
            "id": "q", "place": "¿Y tú qué crees?", "cam": [20, 50, 1300], "drift": [6, 1, 0.9],
            "lines": [
                {"text": "¿Crees que Rusia respetará la tregua? Te leo en comentarios.",
                 "keys": ["respetará", "tregua?", "comentarios."]},
            ],
        },
    ],
    "post": """Las últimas 24 horas en geopolítica, en 1 minuto 🌍
🕊️ Rusia amplía la tregua: 24-26 de diciembre, 31 de diciembre-2 de enero y 6-8 de enero. Avisa de que responderá si Ucrania la rompe
🚆 Otra noche de ataques: 123 drones rusos y un tren de cercanías alcanzado cerca de Dnipro
🇷🇺 Drones ucranianos contra una fábrica de aviones militares en Taganrog
🇬🇧 Inteligencia británica: Rusia no quiere guerra con la OTAN, pero en 2027 habrá más sabotajes y ciberataques en Europa. 120 misiles hipersónicos en 2026
☢️ Putin: listo para defenderse de Europa «incluidas las fuerzas estratégicas». «¿Estáis completamente locos?»
🇪🇺 La UE aprueba el paquete de sanciones número 22, por tres años, y veta la entrada a excombatientes rusos
🇪🇸 España, con Italia y Francia, frena el veto a los visados de turista rusos
¿Crees que Rusia respetará la tregua? 👇
Fuentes: The Moscow Times, Euronews, AP, Infobae, ANSA. Fotos: Wikimedia Commons (créditos en el vídeo).
#geopolitica #noticias #rusia #ucrania #europa #españa #tregua""",
}
