# Guion G24 v4 — Las últimas 24 horas en geopolítica, 12 de diciembre de 2026
# Hilo de fondo: ¿se acerca Europa a una guerra con Rusia?
# Fuentes comprobadas (abiertas el 11-12-2026):
#  Moncloa.com, 10-12: Zelenski: Moscú planea desplegar 50.000 norcoreanos más; «Ya no hay líneas rojas»; drones rusos en Rumanía, Moldavia, Alemania, Dinamarca
#  Forbes Ucrania (vía Forbes, 11-12): dos ataques rusos contra autobuses en Zaporiyia, al menos 25 muertos (cifras provisionales de las autoridades locales)
#  ONU Ucrania, 09-12: 2.087 civiles muertos y 12.390 heridos entre junio y noviembre de 2026, +76 % frente a 2025
#  TASS, 10-12: Taganrog declara el 11-12 día de luto tras el ataque ucraniano con misiles del 9-12
#  Imágenes (Wikimedia Commons, uso libre): media/2026-12-12_24h/creditos.txt
#  Infobae, 10-12: Alemania, Países Bajos e Irlanda critican el aplazamiento a enero del presupuesto de la UE pedido por Sánchez; el préstamo de 45.000 M€ a Ucrania queda pendiente; Merz: «Confío en que llegaremos a una conclusión satisfactoria el próximo año»

MOSCU = [37.62, 55.75]
PIONGYANG = [125.75, 39.02]
BRUSELAS = [4.35, 50.85]
MADRID = [-3.70, 40.42]
KIEV = [30.52, 50.45]

GUION = {
    "name": "2026-12-12_24h",
    "tempo": 1.1,
    "hook": {
        "cam": [80, 48, 900], "drift": [-8, 2, 1.3],
        "countries": ["kp"], "enemy": ["ru"],
        "arcs": [{"from": PIONGYANG, "to": MOSCU, "at": 0.3, "dur": 1.6}],
        "lines": [
            {"text": "Zelenski avisa: Rusia prepara cincuenta mil soldados norcoreanos más para su guerra.",
             "caption": "Zelenski avisa: Rusia prepara 50.000 soldados norcoreanos más para su guerra.",
             "keys": ["50.000", "norcoreanos"]},
        ],
    },
    "stories": [
        {
            "id": "nk", "place": "Corea del Norte · Rusia", "cam": [95, 50, 1000],
            "countries": ["kp", "ua"], "enemy": ["ru"],
            "arcs": [{"from": PIONGYANG, "to": KIEV, "at": 0.5, "dur": 1.6}],
            "lines": [
                {"text": "Se sumarían a los miles que Corea del Norte ya ha enviado para luchar junto a Rusia.",
                 "keys": ["miles", "Corea", "Norte"],
                 "card": {"type": "news", "outlet": "Moncloa.com", "kind": "paper", "date": "10 DIC 2026",
                          "headline": "Zelenski: Moscú planea desplegar 50.000 norcoreanos más en Ucrania",
                          "keys": ["50.000", "norcoreanos"],
                          "image": "media/2026-12-12_24h/nk.jpg", "credit": "Foto: B. Trembath / EE. UU. (dominio público)"}},
                {"text": "Y lanza un aviso a Europa: ya no hay líneas rojas.",
                 "keys": ["Europa", "líneas", "rojas."]},
            ],
            "quotes": [{"text": "Ya no hay líneas rojas. Todo eso es pasado", "who": "Volodímir Zelenski, presidente de Ucrania",
                        "at": {"line": "nk2", "off": 0.2}, "y": 1180}],
        },
        {
            "id": "dr", "place": "Drones en Europa", "cam": [16, 51, 2300],
            "countries": ["ro", "md", "de", "dk"], "enemy": ["ru"],
            "lines": [
                {"text": "Drones rusos ya han entrado en Rumanía, Moldavia, Alemania y Dinamarca.",
                 "keys": ["Rumanía,", "Moldavia,", "Alemania", "Dinamarca."],
                 "card": {"type": "stat", "title": "Drones rusos, según Zelenski",
                          "rows": [["RO", "Rumanía"], ["MD", "Moldavia"], ["DE", "Alemania"], ["DK", "Dinamarca"]],
                          "note": "Declaraciones del 10 DIC 2026"}},
            ],
        },
        {
            "id": "zap", "place": "Zaporiyia · Ucrania", "cam": [35.2, 47.7, 3400],
            "countries": ["ua"], "enemy": ["ru"],
            "pins": [{"lon": 35.14, "lat": 47.84, "label": "ZAPORIYIA", "at": 0.6}],
            "lines": [
                {"text": "Mientras tanto, dos ataques rusos contra autobuses en Zaporiyia dejan al menos veinticinco muertos.",
                 "caption": "Mientras tanto, dos ataques rusos contra autobuses en Zaporiyia dejan al menos 25 muertos.",
                 "keys": ["autobuses", "25", "muertos."],
                 "card": {"type": "news", "outlet": "Forbes Ucrania", "kind": "paper", "date": "11 DIC 2026", "translated": True,
                          "headline": "Al menos 25 muertos en dos ataques rusos contra autobuses en Zaporiyia",
                          "keys": ["25", "autobuses"],
                          "image": "media/2026-12-12_24h/zap.jpg", "credit": "Zaporiyia. Foto: Alexey Tolmachov, CC BY-SA 4.0"}},
                {"text": "Y la ONU avisa: nunca habían muerto tantos civiles desde dos mil veintidós.",
                 "caption": "Y la ONU avisa: nunca habían muerto tantos civiles desde 2022.",
                 "keys": ["ONU", "civiles", "2022."],
                 "card": {"type": "stat", "title": "Civiles muertos en Ucrania (jun-nov)",
                          "rows": [["2.087", "en 2026"], ["+76 %", "que en 2025"]],
                          "note": "Fuente: ONU, 9 DIC 2026. Zona controlada por Ucrania."}},
            ],
        },
        {
            "id": "tag", "place": "Taganrog · Rusia", "cam": [38.5, 47.6, 3600],
            "countries": ["ua"], "enemy": ["ru"],
            "pins": [{"lon": 38.90, "lat": 47.22, "label": "TAGANROG", "sub": "Rusia", "at": 0.6}],
            "lines": [
                {"text": "Y la guerra también llega a Rusia: tras un ataque ucraniano con misiles, Taganrog declara un día de luto.",
                 "keys": ["Rusia:", "misiles,", "luto."],
                 "card": {"type": "news", "outlet": "TASS (medio estatal ruso)", "kind": "agency", "date": "10 DIC 2026", "translated": True,
                          "headline": "Taganrog declara el 11 de diciembre día de luto tras el ataque ucraniano",
                          "keys": ["luto"],
                          "image": "media/2026-12-12_24h/tag.jpg", "credit": "Taganrog. Foto: ISasha (dominio público)"}},
            ],
        },
        {
            "id": "es", "place": "¿Y España?", "cam": [2, 46, 1700],
            "countries": ["es", "be"],
            "arcs": [{"from": MADRID, "to": BRUSELAS, "at": 0.5, "dur": 1.2}],
            "lines": [
                {"text": "¿Y España? Sánchez ha pedido retrasar hasta enero la negociación del presupuesto europeo.",
                 "keys": ["España?", "enero"],
                 "card": {"type": "news", "outlet": "Infobae", "kind": "paper", "date": "10 DIC 2026",
                          "headline": "Alemania, Países Bajos e Irlanda critican el aplazamiento del presupuesto de la UE tras la petición de Sánchez",
                          "keys": ["aplazamiento", "Sánchez"],
                          "image": "media/2026-12-12_24h/es.jpg", "credit": "Comisión Europea. Foto: KenSwe72, CC BY 4.0"}},
                {"text": "Y con él se retrasa el préstamo de cuarenta y cinco mil millones de euros para Ucrania.",
                 "caption": "Y con él se retrasa el préstamo de 45.000 millones de euros para Ucrania.",
                 "keys": ["45.000", "millones", "Ucrania."]},
            ],
            "quotes": [{"text": "Confío en que llegaremos a una conclusión satisfactoria el próximo año",
                        "who": "Friedrich Merz, canciller de Alemania", "at": {"line": "es2", "off": 0.3}, "y": 1180}],
        },
        {
            "id": "q", "place": "¿Y tú qué crees?", "cam": [14, 52, 1100], "drift": [6, 1, 0.9],
            "lines": [
                {"text": "¿Debe Europa seguir pagando la defensa de Ucrania? Te leo en comentarios.",
                 "keys": ["Europa", "Ucrania?", "comentarios."]},
            ],
        },
    ],
    "post": """Las últimas 24 horas en geopolítica, en 1 minuto 🌍
🇰🇵 Zelenski: Rusia prepara 50.000 soldados norcoreanos más. «Ya no hay líneas rojas»
🇪🇺 Drones rusos ya han entrado en Rumanía, Moldavia, Alemania y Dinamarca
🇺🇦 Dos ataques rusos contra autobuses en Zaporiyia: al menos 25 muertos. La ONU: récord de civiles muertos desde 2022
🇷🇺 Taganrog declara día de luto tras un ataque ucraniano con misiles
🇪🇸 Sánchez retrasa a enero el presupuesto europeo y, con él, el préstamo de 45.000 millones a Ucrania
¿Debe Europa seguir pagando la defensa de Ucrania? 👇
Fuentes: Moncloa.com, Forbes Ucrania, ONU, TASS, Infobae. Fotos: Wikimedia Commons (créditos en el vídeo).
#geopolitica #noticias #rusia #ucrania #europa #españa #coreadelnorte""",
}
