# Guion G24 — Tanda España · «¿Qué es estar aforado?» (pieza extra, se publica el 13-12-2026 a las 13:00)
# Fuentes (consultadas el 12-12-2026):
#  Libertad Digital Canarias, 11-12: Ángel Víctor Torres elige ser senador autonómico y seguirá aforado ante el Supremo para el caso mascarillas Canarias
#  Constitución Española, art. 71.3: en las causas contra diputados y senadores es competente la Sala de lo Penal del Tribunal Supremo
#  Poder Judicial (CGPJ), 22-06-2026: el Supremo condena a Ábalos a 24 años y a Koldo García a 19 (caso mascarillas)
#  Imágenes (Wikimedia Commons, uso libre): media/2026-12-13_es_aforados/creditos.txt
MADRID = [-3.70, 40.42]
CANARIAS = [-15.6, 28.3]

GUION = {
    "name": "2026-12-13_es_aforados",
    "hora": "13:00",
    "cover_text": ["¿QUÉ ES ESTAR", "AFORADO?", "EN 1 MINUTO"],
    "tempo": 1.1,
    "hook": {
        "cam": [-8, 36, 1500], "drift": [-4, 1, 1.2], "countries": ["es"],
        "arcs": [{"from": CANARIAS, "to": MADRID, "at": 0.3, "dur": 1.4}],
        "lines": [
            {"text": "Un exministro elige ser senador, y así sigue aforado. ¿Qué significa eso?",
             "keys": ["senador,", "aforado."]},
        ],
    },
    "stories": [
        {
            "id": "tor", "place": "Canarias", "cam": [-15.6, 28.3, 900], "countries": ["es"],
            "pins": [{"lon": -15.43, "lat": 28.1, "label": "CANARIAS", "at": 0.5}],
            "lines": [
                {"text": "Ángel Víctor Torres, exministro de Sánchez, será senador por Canarias.",
                 "keys": ["Torres,", "senador"],
                 "card": {"type": "news", "outlet": "Libertad Digital", "kind": "paper", "date": "11 DIC 2026",
                          "headline": "Ángel Víctor Torres elige ser senador autonómico y seguirá aforado ante el Supremo",
                          "keys": ["senador", "aforado"],
                          "image": "media/2026-12-13_es_aforados/senado.jpg", "credit": "Senado de España. Foto: Wikimedia Commons"}},
                {"text": "Con ese cargo sigue aforado ante el Supremo, con la causa de las mascarillas de Canarias abierta.",
                 "keys": ["aforado", "Supremo,", "mascarillas"],
                 "card": {"type": "stat", "title": "Ángel Víctor Torres", "rows": [["ANTES", "Ministro"], ["AHORA", "Senador por Canarias"]], "note": "Fuente: Libertad Digital, 11 DIC 2026"}},
            ],
        },
        {
            "id": "que", "place": "¿Qué es un aforado?", "cam": [-3.7, 40.42, 700], "countries": ["es"],
            "pins": [{"lon": -3.70, "lat": 40.42, "label": "TRIBUNAL SUPREMO", "sub": "Madrid", "at": 0.5}],
            "lines": [
                {"text": "Ser aforado significa que no te juzga un juzgado normal, sino un tribunal superior.",
                 "keys": ["normal,", "superior."],
                 "card": {"type": "photo", "image": "media/2026-12-13_es_aforados/supremo.jpg",
                          "credit": "Tribunal Supremo, Madrid. Foto: Wikimedia Commons", "label": "TRIBUNAL SUPREMO"}},
                {"text": "Para diputados y senadores lo dice la Constitución: los juzga el Supremo.",
                 "keys": ["Constitución:", "Supremo."],
                 "card": {"type": "stat", "title": "Constitución, artículo 71.3",
                          "rows": [["DIPUTADOS", "los juzga el Supremo"], ["SENADORES", "los juzga el Supremo"]],
                          "note": "Sala de lo Penal del Tribunal Supremo"}},
            ],
        },
        {
            "id": "pq", "place": "¿Privilegio o protección?", "cam": [-3.7, 40.0, 1700], "countries": ["es"],
            "lines": [
                {"text": "La idea es protegerlos de denuncias falsas para presionarlos.",
                 "keys": ["protegerlos", "presionarlos."],
                 "card": {"type": "stat", "title": "El aforamiento", "rows": [["A FAVOR", "Frena denuncias para presionar"], ["EN CONTRA", "Privilegio frente al resto"]]}},
                {"text": "Pero muchos lo ven como un privilegio que el resto de ciudadanos no tiene.",
                 "keys": ["privilegio", "ciudadanos"]},
            ],
        },
        {
            "id": "ab", "place": "Caso mascarillas", "cam": [-3.7, 40.42, 1100], "countries": ["es"],
            "lines": [
                {"text": "Ojo: ser aforado no te libra de nada. Ábalos lo era, y el Supremo le condenó a veinticuatro años.",
                 "caption": "Ojo: ser aforado no te libra de nada. Ábalos lo era, y el Supremo le condenó a 24 años.",
                 "keys": ["nada.", "Ábalos", "24"],
                 "card": {"type": "news", "outlet": "Poder Judicial", "kind": "data", "date": "22 JUN 2026",
                          "headline": "El Tribunal Supremo condena al exministro José Luis Ábalos a 24 años de prisión",
                          "keys": ["24", "años"]}},
            ],
        },
        {
            "id": "q", "place": "¿Y tú qué crees?", "cam": [-3.7, 40.0, 2200], "drift": [3, 1, 0.9],
            "lines": [
                {"text": "¿Quitarías los aforamientos a los políticos? Te leo en comentarios.",
                 "keys": ["aforamientos", "comentarios."]},
            ],
        },
    ],
    "post": """¿Qué es estar aforado? Te lo explico en 1 minuto ⚖️
🇪🇸 Ángel Víctor Torres será senador por Canarias y seguirá aforado ante el Supremo
📜 Constitución, art. 71.3: a diputados y senadores los juzga el Tribunal Supremo
🔒 ¿Protección o privilegio?
👉 Ojo: ser aforado no libra de nada. Ábalos lo era y el Supremo le condenó a 24 años
¿Quitarías los aforamientos a los políticos? 👇
Fuentes: Libertad Digital, Constitución Española, Poder Judicial. Fotos: Wikimedia Commons.
#españa #politica #aforados #noticias #actualidad #explicado""",
}
