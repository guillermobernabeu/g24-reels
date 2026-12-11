# Guion G24 v4 — Las últimas 24 horas en geopolítica, 11 de diciembre de 2026
# Hilo de fondo: ¿se acerca Europa a una guerra con Rusia?
# Fuentes comprobadas (abiertas el 11-12-2026):
#  Euronews ES, 10-12: Putin promete reforzar Kaliningrado y el arsenal nuclear
#  BioBioChile, 10-12: la OTAN tacha de infundadas las afirmaciones rusas sobre Kaliningrado
#  Euronews, 09-12: Rusia promete tomar toda Zaporiyia (Gerasimov: asalto a la ciudad)
#  The Moscow Times, 09-12: Gerasimov dice controlar más del 85 % de la región
#  WDR/tagesschau vía Interfax-Ucrania, 07-12: el BND pasará coordenadas de objetivos en Rusia desde el 1-1-2027
#  Zajárova, 09-12: especialistas militares extranjeros en Ucrania = objetivos legítimos
#  Fox News / Sky News, 09-12: ~100 ingenieros británicos cavan trincheras en Estonia; Herem: «la guerra puede llegar en 2028»
#  The Independent, 07-12: informe Policy Exchange pide un segundo disuasorio nuclear; lo respalda Lord Robertson
#  Euronews ES, 10-12: acuerdo europeo para acelerar el traslado de tropas (permisos en 5 días como máximo)

MOSCU = [37.62, 55.75]
KALI = [20.51, 54.71]
BERLIN = [13.40, 52.52]
KIEV = [30.52, 50.45]
LONDRES = [-0.13, 51.51]
TALLIN = [24.75, 59.44]
MADRID = [-3.70, 40.42]
ADAZI = [24.43, 57.08]

GUION = {
    "name": "2026-12-11_24h",
    "tempo": 1.1,
    "hook": {
        "cam": [24, 53, 1500], "drift": [-3, 1.5, 2.2],
        "enemy": ["ru"],
        "arcs": [
            {"from": MOSCU, "to": KALI, "at": 0.2, "dur": 1.0},
            {"from": MOSCU, "to": BERLIN, "at": 0.6, "dur": 1.2},
            {"from": MOSCU, "to": LONDRES, "at": 1.0, "dur": 1.4},
        ],
        "lines": [
            {"text": "Putin promete blindar Kaliningrado y presume de tener más armas nucleares de corto alcance que la OTAN.",
             "keys": ["Kaliningrado", "nucleares", "OTAN"]},
        ],
    },
    "stories": [
        {
            "id": "kal", "place": "Kaliningrado", "cam": [20.8, 54.6, 5200],
            "countries": ["pl", "lt"], "enemy": ["ru"],
            "pins": [{"lon": 20.51, "lat": 54.71, "label": "KALININGRADO", "sub": "Rusia", "at": 0.6}],
            "lines": [
                {"text": "En su rueda de prensa de fin de año, Putin anunció más defensas militares en Kaliningrado,",
                 "keys": ["Putin", "Kaliningrado"],
                 "card": {"type": "news", "outlet": "Euronews", "kind": "tv", "date": "10 DIC 2026",
                          "headline": "Putin promete reforzar Kaliningrado y el arsenal nuclear ruso",
                          "keys": ["Kaliningrado", "nuclear"]}},
                {"text": "un trozo de Rusia metido entre Polonia y Lituania.",
                 "keys": ["Rusia", "Polonia", "Lituania"]},
                {"text": "Dice que Europa planea bloquearlo. La OTAN responde que eso no tiene ningún fundamento.",
                 "keys": ["bloquearlo", "OTAN", "fundamento"],
                 "card": {"type": "news", "outlet": "BioBioChile", "kind": "paper", "date": "10 DIC 2026",
                          "headline": "La OTAN tacha de «infundadas» las afirmaciones de Rusia sobre Kaliningrado",
                          "keys": ["«infundadas»"]}},
            ],
        },
        {
            "id": "zap", "place": "Zaporiyia · Ucrania", "cam": [35.2, 47.6, 3400],
            "countries": ["ua"], "enemy": ["ru"],
            "pins": [{"lon": 35.14, "lat": 47.84, "label": "ZAPORIYIA", "at": 0.7}],
            "lines": [
                {"text": "Y no es lo único. Un día antes, Putin prometió quedarse con toda la región ucraniana de Zaporiyia.",
                 "keys": ["toda", "Zaporiyia"],
                 "card": {"type": "news", "outlet": "Euronews", "kind": "tv", "date": "9 DIC 2026", "translated": True,
                          "headline": "Rusia promete tomar toda Zaporiyia mientras EE. UU. presiona por la paz",
                          "keys": ["toda", "Zaporiyia"]}},
                {"text": "Su jefe militar dice que ya prepara el asalto a la ciudad. Ucrania lo niega.",
                 "keys": ["asalto", "niega"],
                 "card": {"type": "stat", "title": "Zaporiyia, según Moscú",
                          "rows": [["85 %", "de la región, en manos rusas"], ["800.000", "habitantes antes de la guerra"]],
                          "note": "Cifras de Rusia (Gerasimov). Ucrania las discute."}},
            ],
        },
        {
            "id": "ger", "place": "Alemania", "cam": [20.5, 51.5, 1900],
            "countries": ["de", "ua"], "enemy": ["ru"],
            "arcs": [{"from": BERLIN, "to": KIEV, "at": 0.8, "dur": 1.2}],
            "lines": [
                {"text": "Mientras tanto, Moscú apunta a Alemania.", "keys": ["Alemania"]},
                {"text": "Según la tele pública alemana, sus espías pasarán a Ucrania desde enero la ubicación de objetivos dentro de Rusia.",
                 "keys": ["espías", "objetivos", "Rusia"],
                 "card": {"type": "news", "outlet": "WDR · tagesschau", "kind": "tv", "date": "7 DIC 2026", "translated": True,
                          "headline": "El espionaje alemán pasará a Ucrania coordenadas de objetivos militares en Rusia",
                          "keys": ["coordenadas", "Rusia"]}},
                {"text": "Y Rusia avisa: cualquier especialista militar extranjero en Ucrania será un objetivo.",
                 "keys": ["objetivo"]},
            ],
            "quotes": [{"text": "Todos los especialistas militares extranjeros en Ucrania son objetivos legítimos",
                        "who": "María Zajárova, portavoz de Exteriores de Rusia", "at": {"line": "ger3", "off": 0.1}, "y": 1180}],
        },
        {
            "id": "est", "place": "Estonia", "cam": [26.0, 58.8, 4200],
            "countries": ["ee"], "enemy": ["ru"],
            "pins": [{"lon": 28.19, "lat": 59.38, "label": "NARVA", "sub": "frontera con Rusia", "at": 0.8}],
            "lines": [
                {"text": "Y en la frontera ya se preparan.", "keys": ["frontera"]},
                {"text": "Unos cien ingenieros del ejército británico cavan trincheras y búnkeres en Estonia, pegados a Rusia.",
                 "caption": "Unos 100 ingenieros del ejército británico cavan trincheras y búnkeres en Estonia, pegados a Rusia.",
                 "keys": ["100", "trincheras", "búnkeres"],
                 "card": {"type": "news", "outlet": "Fox News", "kind": "tv", "date": "9 DIC 2026", "translated": True,
                          "headline": "El ejército británico cava trincheras y túneles en la frontera de Estonia con Rusia",
                          "keys": ["trincheras", "túneles"]}},
                {"text": "Y su ministro de Defensa avisa: la guerra puede llegar en dos mil veintiocho.",
                 "caption": "Y su ministro de Defensa avisa: la guerra puede llegar en 2028.",
                 "keys": ["guerra", "2028."]},
            ],
            "quotes": [{"text": "La guerra puede llegar en 2028", "who": "Martin Herem, ministro de Defensa de Estonia",
                        "at": {"line": "est3", "off": 0.3}, "y": 1180}],
        },
        {
            "id": "uk", "place": "Reino Unido", "cam": [-2.5, 53.8, 3000],
            "countries": ["gb"],
            "lines": [
                {"text": "En Reino Unido, un informe pide tener una segunda arma nuclear, propia,",
                 "keys": ["segunda", "nuclear"],
                 "card": {"type": "news", "outlet": "The Independent", "kind": "paper", "date": "7 DIC 2026", "translated": True,
                          "headline": "Reino Unido necesita una segunda arma nuclear ante las «dudas reales» de que EE. UU. defienda a sus aliados",
                          "keys": ["segunda", "«dudas", "reales»"]}},
                {"text": "porque ya hay dudas de que Estados Unidos les vaya a defender. Lo apoya un ex jefe de la OTAN.",
                 "keys": ["dudas", "defender", "OTAN"]},
            ],
            "quotes": [{"text": "Por primera vez hay dudas reales", "who": "Lord Robertson, ex secretario general de la OTAN",
                        "at": {"line": "uk2", "off": 0.2}, "y": 1180}],
        },
        {
            "id": "es", "place": "¿Y España?", "cam": [10, 47, 1100],
            "countries": ["es", "lv"],
            "arcs": [{"from": MADRID, "to": ADAZI, "at": 0.6, "dur": 1.4}],
            "lines": [
                {"text": "¿Y España? Tiene soldados con la OTAN en Letonia, junto a la frontera rusa.",
                 "keys": ["España", "Letonia"]},
                {"text": "Y Europa acaba de acordar que sus tropas puedan cruzar fronteras con permiso en cinco días como máximo.",
                 "caption": "Y Europa acaba de acordar que sus tropas puedan cruzar fronteras con permiso en 5 días como máximo.",
                 "keys": ["tropas", "5", "días"],
                 "card": {"type": "news", "outlet": "Euronews", "kind": "tv", "date": "10 DIC 2026",
                          "headline": "Acuerdo europeo para acelerar el traslado de tropas y material militar",
                          "keys": ["tropas"]}},
            ],
        },
        {
            "id": "q", "place": "¿Y tú qué crees?", "cam": [14, 52, 1100], "drift": [6, 1, 0.9],
            "lines": [
                {"text": "¿Crees que Europa se está preparando para una guerra? Te leo en comentarios.",
                 "keys": ["Europa", "guerra?", "comentarios."]},
            ],
        },
    ],
    "post": """Las últimas 24 horas en geopolítica, en 1 minuto 🌍
🇷🇺 Putin promete reforzar Kaliningrado y presume de arsenal nuclear; la OTAN dice que sus acusaciones son infundadas
🇺🇦 Rusia promete quedarse con toda la región de Zaporiyia
🇩🇪 Los espías alemanes pasarán a Ucrania coordenadas de objetivos en Rusia; Moscú avisa a Berlín
🇪🇪 Soldados británicos cavan trincheras en Estonia: «La guerra puede llegar en 2028»
🇬🇧 Reino Unido estudia una segunda arma nuclear por las dudas sobre EE. UU.
🇪🇸 Europa acelera el paso de tropas entre países: permisos en 5 días
¿Crees que Europa se está preparando para una guerra? 👇
Fuentes: Euronews, BioBioChile, The Moscow Times, WDR, Fox News, The Independent.
#geopolitica #noticias #rusia #otan #europa #españa #ucrania""",
}
