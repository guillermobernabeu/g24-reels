# Guion G24 v4 — Las últimas 24 horas en geopolítica, 14 de diciembre de 2026
# Hilo de fondo: ¿se acerca Europa a una guerra con Rusia?
# Fuentes comprobadas por búsqueda el 14-12-2026 (WebFetch no llega a los medios desde este entorno):
#  TIME, 14-12: Putin interviene por videoenlace en el G20 de Miami, ataca las sanciones («desindustrialización de Europa») y niega la invasión de Ucrania
#  Infobae, 14-12: von der Leyen a Putin en el G20: «Presidente Putin, usted eligió iniciar esta guerra»; Macron: si quiere que se levanten las sanciones, que ponga fin a la guerra; Burnham pide acabarla «ahora»
#  La Nación, 14-12: Zelenski, no invitado, pide al G20 que no olvide que Rusia es el agresor
#  US News (Reuters), 14-12: el Ministerio de Defensa ruso observará un alto el fuego del 24 al 26 de diciembre (00:01 hora de Moscú) por la Navidad occidental, a petición de EE. UU.; se suma al del 31-12 al 2-1 y al del 6 al 8-1
#  Brussels Signal y LaPresse, 13-12: Putin, en la televisión estatal (Vesti), dice que Rusia puede repeler un ataque europeo incluso con sus fuerzas estratégicas (nucleares); el misil Sarmat ya está en servicio
#  Diario Crítico / Wikipedia (G20 Miami), 14-12: España, invitada permanente, representada por el vicepresidente en funciones Carlos Cuerpo
#  Imágenes (Wikimedia Commons, uso libre): media/2026-12-14_g20/creditos.txt

MOSCU = [37.62, 55.75]
KIEV = [30.52, 50.45]
MIAMI = [-80.19, 25.76]

GUION = {
    "name": "2026-12-14_g20",
    "tempo": 1.1,
    "hook": {
        "cam": [34, 52, 1500], "drift": [-4, 1, 1.2],
        "enemy": ["ru"],
        "lines": [
            {"text": "Putin entra por vídeo en el ge veinte, niega haber invadido Ucrania, y Europa le contesta a la cara.",
             "caption": "Putin entra por vídeo en el G20, niega haber invadido Ucrania, y Europa le contesta a la cara.",
             "keys": ["Putin", "invadido", "cara."]},
        ],
    },
    "stories": [
        {
            "id": "put", "place": "Moscú · Rusia", "focus": MOSCU, "zoom": 2600,
            "enemy": ["ru"],
            "pins": [{"lon": 37.62, "lat": 55.75, "label": "MOSCÚ", "sub": "Kremlin", "at": 0.6}],
            "lines": [
                {"text": "Desde Moscú, Putin dijo que las sanciones contra Rusia están hundiendo la industria de Europa.",
                 "keys": ["sanciones", "hundiendo", "Europa."],
                 "card": {"type": "news", "outlet": "TIME", "kind": "paper", "date": "14 DIC 2026", "translated": True,
                          "headline": "Putin critica las sanciones europeas y niega la invasión de Ucrania en el G20",
                          "keys": ["sanciones", "niega"],
                          "image": "media/2026-12-14_g20/mos.jpg", "credit": "Moscú. Foto: Quintin Soloviev, CC BY 4.0"}},
            ],
        },
        {
            "id": "vdl", "place": "Miami · Cumbre del G20", "focus": MIAMI, "zoom": 1700, "drift": [-1.5, 1.2, 1.12],
            "countries": ["us"],
            "pins": [{"lon": -80.19, "lat": 25.76, "label": "MIAMI", "sub": "Cumbre del G20", "at": 0.6}],
            "lines": [
                {"text": "Ursula von der Leyen, la presidenta de la Comisión Europea, le respondió sin rodeos.",
                 "keys": ["von", "der", "Leyen,", "rodeos."],
                 "card": {"type": "news", "outlet": "Infobae", "kind": "paper", "date": "14 DIC 2026",
                          "headline": "Líderes occidentales responsabilizan a Putin en el G20 de bloquear la paz en Ucrania",
                          "keys": ["Putin", "paz"],
                          "image": "media/2026-12-14_g20/es.jpg", "credit": "Miami. Foto: Wilfredo Rodríguez (CC0)"}},
                {"text": "Y Macron fue claro: si quiere que le quiten las sanciones, que acabe la guerra.",
                 "keys": ["Macron", "sanciones,", "guerra."],
                 "card": {"type": "stat", "title": "Lo que le dijeron a Putin",
                          "rows": [["VON DER LEYEN", "eligió esta guerra"], ["MACRON", "sin paz, sanciones"], ["BURNHAM", "acabe la guerra ahora"]],
                          "note": "Cumbre del G20 en Miami, 14 DIC 2026"}},
            ],
            "quotes": [{"text": "Presidente Putin, usted eligió iniciar esta guerra", "who": "Ursula von der Leyen, presidenta de la Comisión Europea",
                        "at": {"line": "vdl1", "off": 2.5}, "y": 1180}],
        },
        {
            "id": "zel", "place": "Kiev · Ucrania", "focus": "ua",
            "countries": ["ua"], "enemy": ["ru"],
            "pins": [{"lon": 30.52, "lat": 50.45, "label": "KIEV", "at": 0.6}],
            "lines": [
                {"text": "Zelenski, que no estaba invitado, pidió al ge veinte que no olvide quién es el agresor.",
                 "caption": "Zelenski, que no estaba invitado, pidió al G20 que no olvide quién es el agresor.",
                 "keys": ["invitado,", "agresor."],
                 "card": {"type": "news", "outlet": "La Nación", "kind": "paper", "date": "14 DIC 2026",
                          "headline": "El gran ausente del G20 se robó el protagonismo: los reclamos a Putin marcan el primer día de la cumbre",
                          "keys": ["Putin"]}},
            ],
        },
        {
            "id": "tre", "place": "Tregua · Ucrania y Rusia", "cam": [34, 49, 1800],
            "countries": ["ua"], "enemy": ["ru"],
            "lines": [
                {"text": "Y esto llega justo cuando Rusia acepta una tercera tregua: parará los ataques en Nochebuena y Navidad.",
                 "keys": ["tercera", "tregua:", "Navidad."],
                 "card": {"type": "news", "outlet": "Reuters (US News)", "kind": "agency", "date": "14 DIC 2026", "translated": True,
                          "headline": "Rusia dice que respetará un alto el fuego en Ucrania por la Navidad occidental, el 24 y 25 de diciembre",
                          "keys": ["alto", "fuego"]}},
                {"text": "Con esta, ya son tres pausas hasta el ocho de enero.",
                 "caption": "Con esta, ya son tres pausas hasta el 8 de enero.",
                 "keys": ["tres", "pausas"],
                 "card": {"type": "stat", "title": "Las treguas de Navidad",
                          "rows": [["24-25 DIC", "Nochebuena y Navidad"], ["31 DIC-2 ENE", "Año Nuevo"], ["6-8 ENE", "Navidad ortodoxa"]],
                          "note": "Anunciadas por Trump, confirmadas por Rusia. 14 DIC 2026"}},
            ],
        },
        {
            "id": "nuc", "place": "Rusia", "focus": "ru",
            "enemy": ["ru"],
            "lines": [
                {"text": "Pero un día antes, Putin avisó en la tele rusa de que puede frenar un ataque de Europa incluso con armas nucleares.",
                 "keys": ["Europa", "nucleares."],
                 "card": {"type": "news", "outlet": "Brussels Signal", "kind": "paper", "date": "13 DIC 2026", "translated": True,
                          "headline": "Rusia está lista para repeler un ataque europeo con sus fuerzas estratégicas, dice Putin",
                          "keys": ["ataque", "europeo"]}},
                {"text": "Y presumió de su nuevo misil Sarmat, capaz de llevar cabezas nucleares.",
                 "keys": ["Sarmat,", "nucleares."],
                 "card": {"type": "stat", "title": "Lo que dijo Putin en la tele rusa",
                          "rows": [["EUROPA", "podemos repeler un ataque"], ["ARMAS", "incluidas las nucleares"], ["SARMAT", "misil ya en servicio"]],
                          "note": "Entrevista en Vesti, 13 DIC 2026"}},
            ],
        },
        {
            "id": "es", "place": "¿Y España?", "focus": MIAMI, "zoom": 1700, "drift": [-1.5, 1.2, 1.12],
            "countries": ["es", "us"],
            "lines": [
                {"text": "¿Y España? Carlos Cuerpo, en nombre de Sánchez, estaba en la sala de Miami mientras Putin hablaba.",
                 "keys": ["España?", "Cuerpo,", "Miami"],
                 "card": {"type": "news", "outlet": "Diario Crítico", "kind": "paper", "date": "14 DIC 2026",
                          "headline": "Trump reúne al G-20 en Miami entre tensiones comerciales y divisiones por la guerra en Ucrania",
                          "keys": ["Miami", "Ucrania"]}},
            ],
        },
        {
            "id": "q", "place": "¿Y tú qué crees?", "cam": [20, 50, 1300], "drift": [6, 1, 0.9],
            "lines": [
                {"text": "¿Crees que Putin respetará estas treguas? Te leo en comentarios.",
                 "keys": ["treguas?", "comentarios."]},
            ],
        },
    ],
    "post": """Las últimas 24 horas en geopolítica, en 1 minuto 🌍
🇷🇺 Putin interviene por vídeo en el G20 de Miami, carga contra las sanciones y niega haber invadido Ucrania
🇪🇺 Von der Leyen le responde: «Presidente Putin, usted eligió iniciar esta guerra». Macron: sin fin de la guerra, no hay fin de sanciones
🇺🇦 Zelenski, sin invitación, pide al G20 que no olvide quién es el agresor
🕊️ Rusia acepta una tercera tregua: 24 y 25 de diciembre. Ya son tres pausas hasta el 8 de enero
☢️ Un día antes, Putin dijo que puede frenar un ataque europeo incluso con armas nucleares
🇪🇸 Carlos Cuerpo representó a España en la sala del G20
¿Crees que Putin respetará estas treguas? 👇
Fuentes: TIME, Infobae, La Nación, Reuters, Brussels Signal, Diario Crítico. Fotos: Wikimedia Commons (créditos en el vídeo).
#geopolitica #noticias #rusia #ucrania #europa #españa #g20""",
}
