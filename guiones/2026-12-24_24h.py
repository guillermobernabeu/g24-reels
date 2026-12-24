# Guion G24 v5 — Las últimas 24 horas en geopolítica, 24 de diciembre de 2026
# Hilo de fondo: ¿se acerca Europa a una guerra con Rusia?
# Fuentes comprobadas (abiertas el 24-12-2026):
#  Euronews, 23-12 (13:52, act. 16:08): cazas F/A-18 finlandeses derriban a las 11:55 un objeto no tripulado que cruzó la frontera este con Rusia,
#   20 km al noreste de Pihtipudas; «I cannot confirm whether it was a drone or a missile» (Timo Herranen, jefe de la Fuerza Aérea);
#   frontera de 1.340 km; en la OTAN desde 2023
#  Kyiv Independent, 23-12 (22:48): no se sabe qué era, quién lo lanzó ni desde dónde; Herranen (vía AP): se cree que es la primera vez desde la
#   Segunda Guerra Mundial que Finlandia abre fuego contra un objetivo hostil en su territorio; Stubb: «War is being waged close to our borders,
#   and we are feeling the effects»
#  AP vía PBS, 23-12 (13:11 EST): 17 muertos en Ucrania en el ataque previo a la tregua; Zelenski: 36 misiles balísticos, 40 de crucero y lanzados desde
#   aviones, más de 240 drones; Rusia dice que atacó objetivos militares e interceptó 852 drones ucranianos
#  CBS/AP, 24-12 (08:07 EST): tregua de 48 h desde las 23:01 del 23-12, con mediación de EE. UU.; otras dos: 31 dic-2 ene y 6-8 ene; parece aguantar
#   con acusaciones de violaciones; Kremlin: tres treguas pactadas, ninguna otra decisión; Francia, Alemania, Italia, Polonia, Reino Unido y la UE
#   piden un alto el fuego continuo hasta el 8 de enero
#  Kyiv Independent, 24-12 (15:59): Zelenski: calma en la mayoría del frente, pero hay violaciones, con muertos y heridos; Kramatorsk sin luz
#  Infobae, 24-12 (06:33 EST): Rusia denuncia 346 violaciones ucranianas; Honcharenko: «Ahora la ciudad está completamente sin electricidad»
#  dpa vía Yahoo News, 23-12 (14:48 UTC), y Kyiv Post: Rutte: «Let us not fall into Putin's trap»; no espera un choque militar directo con Rusia
#  Europa Press vía Infobae, 24-12 (04:46 EST): Sánchez, en funciones, se despide de las tropas en el exterior: cerca de 3.000 militares;
#   presencia en Letonia, Rumanía y Eslovaquia
#  Imágenes (Wikimedia Commons, uso libre): media/2026-12-24_24h/creditos.txt, media/clips/creditos.txt, media/people/creditos.txt

PIHTI = [25.90, 63.45]
KIEV = [30.52, 50.45]
KRAMA = [37.56, 48.74]
MOSCU = [37.62, 55.75]
BRUSELAS = [4.35, 50.85]
RIGA = [24.60, 56.90]

P = lambda n, r, f, **k: dict(name=n, role=r, flag=f, **k)
PUTIN = P("Vladimir Putin", "Presidente de Rusia", "ru")
ZEL = P("Volodímir Zelenski", "Presidente de Ucrania", "ua", photo="media/people/volodimir_zelenski.jpg")
RUTTE = P("Mark Rutte", "Jefe de la OTAN", "nl")
STUBB = P("Alexander Stubb", "Presidente de Finlandia", "fi")
TRUMP = P("Donald Trump", "Presidente de EE. UU.", "us")
SANCHEZ = P("Pedro Sánchez", "Presidente en funciones", "es", photo="media/people/pedro_sanchez.jpg")

GUION = {
    "name": "2026-12-24_24h",
    "hook": {
        "cam": [28, 61, 1500], "drift": [-2, 1, 1.2],
        "countries": ["fi"], "enemy": ["ru"],
        "lines": [
            {"text": "Finlandia derriba un objeto volador que venía de Rusia. Algo así no pasaba desde la Segunda Guerra Mundial.",
             "caption": "Finlandia derriba un objeto volador que venía de Rusia. Algo así no pasaba desde la Segunda Guerra Mundial.",
             "keys": ["Finlandia", "Rusia.", "Guerra"]},
        ],
        "media": [
            {"image": "media/2026-12-24_24h/hornet.jpg", "label": "Caza F/A-18 finlandés · archivo", "src": "GUARDIA NACIONAL DE EE. UU."},
            {"faces": [STUBB, PUTIN]},
        ],
    },
    "stories": [
        {
            "id": "fin", "place": "Pihtipudas · Finlandia", "focus": PIHTI, "zoom": 2100, "drift": [1.0, -0.5, 1.1],
            "countries": ["fi"], "enemy": ["ru"],
            "pins": [{"lon": 25.90, "lat": 63.45, "label": "PIHTIPUDAS", "sub": "Centro de Finlandia", "at": 0.6}],
            "lines": [
                {"text": "Lo derribaron cazas en el centro del país. Aún no se sabe si era un dron o un misil, ni quién lo lanzó.",
                 "keys": ["cazas", "dron", "misil,"],
                 "card": {"type": "news", "outlet": "Euronews", "kind": "tv", "date": "23 DIC 2026", "translated": True,
                          "headline": "El ejército de Finlandia dice que el objeto que derribó en el centro del país venía de Rusia",
                          "keys": ["derribó", "Rusia"]}},
                {"text": "Finlandia está en la OTAN y tiene más de mil trescientos kilómetros de frontera con Rusia.",
                 "caption": "Finlandia está en la OTAN y tiene más de 1.300 km de frontera con Rusia.",
                 "keys": ["OTAN", "1.300", "frontera"]},
            ],
            "quotes": [{"text": "La guerra está cerca de nuestras fronteras y sentimos sus efectos", "who": "Alexander Stubb, presidente de Finlandia",
                        "at": {"line": "fin2", "off": 0.6}, "y": 1180}],
            "media": [
                {"image": "media/2026-12-24_24h/hornet2.jpg", "label": "Cazas finlandeses · archivo", "src": "FUERZA AÉREA DE EE. UU."},
                {"faces": [STUBB]},
                {"image": "media/2026-12-16_24h/fi.jpg", "label": "Frontera Finlandia-Rusia", "src": "WIKIMEDIA COMMONS"},
            ],
        },
        {
            "id": "kie", "place": "Kiev · Ucrania", "focus": KIEV, "zoom": 2300,
            "countries": ["ua"], "enemy": ["ru"],
            "lines": [
                {"text": "Ese mismo día, Rusia bombardeó Ucrania durante horas. Murieron al menos diecisiete personas.",
                 "caption": "Ese mismo día, Rusia bombardeó Ucrania durante horas. Murieron al menos 17 personas.",
                 "keys": ["Rusia", "horas.", "17"],
                 "card": {"type": "stat", "title": "El ataque ruso antes de la tregua",
                          "rows": [["36", "misiles balísticos"], ["40", "misiles de crucero y lanzados desde aviones"], ["240+", "drones de ataque"]],
                          "note": "Zelenski, vía AP. 23 DIC 2026"}},
                {"text": "Y esa noche empezó la tregua de Navidad: cuarenta y ocho horas sin ataques, pactadas con ayuda de Trump.",
                 "caption": "Y esa noche empezó la tregua de Navidad: 48 horas sin ataques, pactadas con ayuda de Trump.",
                 "keys": ["tregua", "48", "Trump."],
                 "card": {"type": "news", "outlet": "CBS News", "kind": "tv", "date": "24 DIC 2026", "translated": True,
                          "headline": "Empieza la tregua navideña entre Ucrania y Rusia mediada por EE. UU.",
                          "keys": ["tregua navideña"]}},
            ],
            "media": [
                {"clip": "media/clips/kyiv.mp4", "ss": 6, "label": "Kiev, 1 dic 2026", "src": "ARCHIVO"},
                {"faces": [TRUMP]},
            ],
        },
        {
            "id": "kra", "place": "Kramatorsk · Ucrania", "focus": KRAMA, "zoom": 2300,
            "countries": ["ua"], "enemy": ["ru"],
            "pins": [{"lon": 37.56, "lat": 48.74, "label": "KRAMATORSK", "at": 0.6}],
            "lines": [
                {"text": "Pero Ucrania ya denuncia un ataque que deja sin luz a la ciudad de Kramatorsk.",
                 "keys": ["denuncia", "luz", "Kramatorsk."],
                 "card": {"type": "news", "outlet": "Infobae", "kind": "paper", "date": "24 DIC 2026",
                          "headline": "Ucrania denunció que Rusia violó la tregua navideña",
                          "keys": ["violó la tregua"]}},
                {"text": "Rusia responde que es Ucrania quien la ha roto, más de trescientas veces.",
                 "caption": "Rusia responde que es Ucrania quien la ha roto, más de 300 veces.",
                 "keys": ["Ucrania", "roto,", "300"]},
            ],
            "media": [
                {"clip": "media/clips/drone.mp4", "ss": 3, "label": "Jersón, 2023", "src": "ARCHIVO"},
                {"clip": "media/clips/putin2.mp4", "ss": 2, "label": "Vladimir Putin · archivo", "src": "KREMLIN.RU"},
            ],
        },
        {
            "id": "mos", "place": "Moscú · Rusia", "focus": MOSCU, "zoom": 2100,
            "countries": [], "enemy": ["ru"],
            "pins": [{"lon": 37.62, "lat": 55.75, "label": "MOSCÚ", "at": 0.6}],
            "lines": [
                {"text": "Zelenski y los líderes europeos piden alargar la tregua, sin pausas, hasta el ocho de enero. El Kremlin no se compromete.",
                 "caption": "Zelenski y los líderes europeos piden alargar la tregua, sin pausas, hasta el 8 de enero. El Kremlin no se compromete.",
                 "keys": ["alargar", "8", "Kremlin"],
                 "card": {"type": "stat", "title": "Las tres treguas pactadas",
                          "rows": [["Navidad", "24 y 25 de diciembre"], ["Año Nuevo", "31 dic al 2 ene"], ["Navidad ortodoxa", "6-8 de enero"]],
                          "note": "CBS News / AP. 24 DIC 2026"}},
            ],
            "media": [
                {"faces": [ZEL]},
                {"clip": "media/clips/kremlin.mp4", "ss": 1, "label": "Kremlin, Moscú", "src": "KREMLIN.RU"},
                {"faces": [PUTIN]},
            ],
        },
        {
            "id": "ota", "place": "Bruselas · OTAN", "focus": BRUSELAS, "zoom": 2300,
            "countries": [], "enemy": ["ru"],
            "pins": [{"lon": 4.35, "lat": 50.85, "label": "BRUSELAS", "sub": "Sede de la OTAN", "at": 0.6}],
            "lines": [
                {"text": "Mientras tanto, el jefe de la OTAN avisa: Rusia usa sabotajes e incendios para que Europa deje de ayudar a Ucrania.",
                 "keys": ["OTAN", "sabotajes", "Europa"],
                 "card": {"type": "news", "outlet": "dpa (vía Yahoo News)", "kind": "agency", "date": "23 DIC 2026", "translated": True,
                          "headline": "El jefe de la OTAN pide a Europa no «caer en la trampa de Putin»",
                          "keys": ["trampa de Putin"]}},
                {"text": "Aun así, no cree que vaya a haber una guerra directa con Rusia.",
                 "keys": ["no", "guerra", "directa"]},
            ],
            "quotes": [{"text": "Somos mucho más fuertes, y Putin lo sabe", "who": "Mark Rutte, secretario general de la OTAN",
                        "at": {"line": "ota2", "off": 0.3}, "y": 1180}],
            "media": [
                {"faces": [RUTTE]},
                {"clip": "media/clips/brussels.mp4", "ss": 2, "label": "Bruselas · archivo", "src": "COMISIÓN EUROPEA"},
                {"faces": [RUTTE, PUTIN]},
            ],
        },
        {
            "id": "es", "place": "¿Y España?", "focus": RIGA, "zoom": 2000,
            "countries": ["es"], "enemy": ["ru"],
            "pins": [{"lon": 24.60, "lat": 56.90, "label": "LETONIA", "sub": "Con tropas españolas", "at": 0.6}],
            "lines": [
                {"text": "¿Y España? Pedro Sánchez se despide de las tropas en el extranjero: cerca de tres mil militares, también en Letonia y Rumanía.",
                 "caption": "¿Y España? Pedro Sánchez se despide de las tropas en el extranjero: cerca de 3.000 militares, también en Letonia y Rumanía.",
                 "keys": ["España?", "3.000", "Letonia,"],
                 "card": {"type": "news", "outlet": "Europa Press (vía Infobae)", "kind": "agency", "date": "24 DIC 2026",
                          "headline": "Sánchez se despide de las tropas militares en el extranjero en su último mensaje navideño",
                          "keys": ["se despide", "último mensaje"]}},
            ],
            "media": [
                {"faces": [SANCHEZ]},
                {"image": "media/2026-12-21_24h/fragata.jpg", "label": "Fragata Santa María · archivo", "src": "MARINA DE EE. UU."},
            ],
        },
        {
            "id": "q", "place": "¿Y tú qué crees?", "cam": [28, 58, 1300], "drift": [5, 1, 0.9],
            "lines": [
                {"text": "¿Aguantará la tregua hasta el final de la Navidad? Te leo en comentarios.",
                 "keys": ["tregua", "Navidad?", "comentarios."]},
            ],
            "media": [{"faces": [PUTIN, ZEL, TRUMP]}],
        },
    ],
    "post": """Las últimas 24 horas en geopolítica, en 1 minuto 🌍
🇫🇮 Cazas finlandeses derriban un objeto volador que entró desde Rusia. Aún no se sabe si era un dron o un misil, ni quién lo lanzó. Se cree que es la primera vez desde la Segunda Guerra Mundial que Finlandia abre fuego así en su territorio
🇺🇦 Rusia bombardea Ucrania horas antes de la tregua: al menos 17 muertos
🕊️ Empieza la tregua de Navidad de 48 horas, con acusaciones de los dos lados. Zelenski y los líderes europeos piden alargarla hasta el 8 de enero; el Kremlin no se compromete
🇧🇪 Rutte pide no «caer en la trampa de Putin», aunque no espera una guerra directa entre Rusia y la OTAN
🇪🇸 Sánchez se despide de los cerca de 3.000 militares españoles en el extranjero
¿Aguantará la tregua hasta el final de la Navidad? 👇
Fuentes: Euronews, Kyiv Independent, AP, CBS News, Infobae, dpa, Europa Press. Imágenes: Wikimedia Commons (créditos en el vídeo). Voz generada con IA.
#geopolitica #noticias #finlandia #rusia #ucrania #otan #europa #españa""",
}
