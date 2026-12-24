# Guion G24 — «¿Defendería la OTAN Ceuta y Melilla?» (pieza extra con muñecos)
# Fuentes (consultadas el 24-12-2026 a través del buscador):
#  Tratado del Atlántico Norte, arts. 5 y 6 (nato.int): Europa, Norteamérica, Turquía e islas al norte del Trópico de Cáncer
#  Stoltenberg, 27-06-2022 (COPE, The Objective): invocar el art. 5 es «una decisión política» de los aliados por consenso
#  The Conversation, Maldita: el Concepto Estratégico de 2022 no nombra a las dos ciudades; hay quien interpreta que sí estarían cubiertas
NOTE = "Fuente: Tratado del Atlántico Norte"


def title(h, note, date=""):
    return {"type": "news", "outlet": "G24 explica", "date": date, "headline": h, "note5": note}


GUION = {
    "name": "2027-01-08_es_ceuta_otan",
    "cover_text": ["SI ATACAN", "CEUTA", "¿NOS DEFIENDE LA OTAN?"],
    "cover_cast": [{"who": "marino_es", "x": 540, "gest": "duda", "mouth": "o"}],
    "hook": {"cam": [-4.6, 36.0, 3600], "drift": [0, 0, 1.12], "countries": ["es"],
             "pins": [{"lon": -5.32, "lat": 35.89, "label": "CEUTA", "at": 0.6}, {"lon": -2.94, "lat": 35.29, "label": "MELILLA", "at": 1.0}],
             "media": [{"image": "IMG_CEUTA", "label": "Ceuta", "src": "WIKIMEDIA COMMONS"}],
             "lines": [{"text": "Si alguien ataca Ceuta o Melilla, ¿nos defiende la OTAN? El tratado no lo garantiza.", "say": "Si alguien ataca Ceuta o Melilla, ¿nos defiende la Otan? El tratado no lo garantiza.",
                        "keys": ["OTAN?", "garantiza."]}]},
    "stories": [
        {"id": "art", "place": "OTAN", "cam": [4.4, 48.5, 1500], "drift": [0, 0, 1.1], "countries": ["es"], "bloc": True, "bloc_all": True,
         "media": [{"clip": "media/clips/brussels.mp4", "ss": 1, "label": "Bruselas, sede de la OTAN", "src": "COMISIÓN EUROPEA"},
                   {"clip": "CLIP_OTAN", "ss": 0, "label": "Maniobras de la OTAN", "src": "ARCHIVO"}],
         "lines": [
             {"text": "La regla de la OTAN es sencilla: si atacan a un país, los demás lo ayudan. Es el artículo cinco.", "say": "La regla de la Otan es sencilla: si atacan a un país, los demás lo ayudan. Es el artículo cinco.",
              "caption": "La regla de la OTAN es sencilla: si atacan a un país, los demás lo ayudan. Es el artículo 5.", "keys": ["ayudan.", "artículo", "5."],
              "card": title("Artículo 5: si atacan a uno, responden todos", NOTE, "1949")}]},
        {"id": "sei", "place": "El Estrecho", "cam": [-8.2, 33.4, 2100], "drift": [0, 0, 1.08], "countries": ["es"],
         "pins": [{"lon": -5.32, "lat": 35.89, "label": "CEUTA", "at": {"line": "sei3", "off": 0.0}}, {"lon": -2.94, "lat": 35.29, "label": "MELILLA", "at": {"line": "sei3", "off": 0.4}},
                  {"lon": -15.6, "lat": 28.1, "label": "CANARIAS", "at": {"line": "sei2", "off": 0.1}}],
         "media": [{"image": "IMG_MELILLA", "label": "Melilla", "src": "WIKIMEDIA COMMONS"}, {"image": "IMG_CEUTA2", "label": "Ceuta", "src": "WIKIMEDIA COMMONS"}],
         "lines": [
             {"text": "Pero el artículo seis pone límites: vale para Europa, Norteamérica, Turquía y las islas al norte del Trópico de Cáncer.",
              "caption": "Pero el artículo 6 pone límites: vale para Europa, Norteamérica, Turquía y las islas al norte del Trópico de Cáncer.", "keys": ["6", "límites:"],
              "card": title("La letra pequeña está en el artículo 6", NOTE)},
             {"text": "Canarias entra, porque son islas.", "keys": ["Canarias", "entra,"]},
             {"text": "Ceuta y Melilla están en África, y el tratado no las nombra.", "keys": ["África,", "nombra."],
              "card": {"type": "stat", "title": "¿Las cubre el tratado?", "rows": [["CANARIAS", "Sí: son islas"], ["CEUTA", "No la nombra"], ["MELILLA", "No la nombra"]], "note": "Artículo 6 del Tratado"}}]},
        {"id": "sto", "place": "Madrid", "cam": [-3.7, 40.3, 2200], "drift": [0, 0, 1.1], "countries": ["es"],
         "cast": [{"who": "jens_stoltenberg", "at": {"line": "sto1", "word": "Jens"}, "side": "der", "gest": "duda", "name": "Jens Stoltenberg", "role": "Jefe de la OTAN en 2022",
                   "talk": {"line": "sto2"}, "bubble": {"text": "Una decisión política", "at": {"line": "sto2", "off": 0.4}}}],
         "media": [{"image": "IMG_CUMBRE", "label": "Cumbre de Madrid, 2022", "src": "WIKIMEDIA COMMONS"}, {"image": "IMG_CUMBRE2", "label": "Cumbre de la OTAN", "src": "WIKIMEDIA COMMONS"}],
         "lines": [
             {"text": "En dos mil veintidós, en Madrid, se lo preguntaron al jefe de la OTAN, Jens Stoltenberg.", "say": "En dos mil veintidós, en Madrid, se lo preguntaron al jefe de la Otan, Yens Stóltenberg.",
              "caption": "En 2022, en Madrid, se lo preguntaron al jefe de la OTAN, Jens Stoltenberg.", "keys": ["2022,", "Stoltenberg."],
              "card": title("La respuesta que no aclaró nada", "Fuentes: COPE · The Objective", "JUN 2022")},
             {"text": "Su respuesta: ayudar o no es siempre una decisión política. O sea, ni sí ni no.", "keys": ["decisión", "política.", "ni"]}]},
        {"id": "def", "place": "Ceuta y Melilla", "cam": [-4.4, 36.2, 3800], "drift": [0, 0, 1.08], "countries": ["es"],
         "pins": [{"lon": -5.32, "lat": 35.89, "label": "CEUTA", "at": 0.3}, {"lon": -2.94, "lat": 35.29, "label": "MELILLA", "at": 0.6}],
         "cast": [{"who": "marino_es", "at": {"line": "def1", "word": "España"}, "side": "der", "gest": "explica"}],
         "media": [{"clip": "CLIP_ARM", "ss": 0, "label": "Fuerzas Armadas españolas", "src": "ARCHIVO"}, {"image": "IMG_CEUTA3", "label": "Ceuta", "src": "WIKIMEDIA COMMONS"}],
         "lines": [
             {"text": "Eso no significa que estén solas. España las defiende con su Ejército, y los aliados pueden ayudar si quieren.", "keys": ["solas.", "Ejército,", "quieren."],
              "card": title("España sí las defiende", "G24 · Tratado del Atlántico Norte")}]},
        {"id": "q", "place": "España", "cam": [-4.2, 38.2, 2500], "drift": [0, 0, 0.94], "countries": ["es"],
         "cast": [{"who": "jens_stoltenberg", "at": 0.2, "side": "izq", "gest": "duda"}, {"who": "marino_es", "at": 0.45, "side": "der", "gest": "senala_izq"}],
         "media": [{"image": "IMG_CEUTA", "label": "¿Tú qué opinas?", "src": "WIKIMEDIA COMMONS"}],
         "lines": [{"text": "¿Debería la OTAN nombrarlas por escrito? Te leo en comentarios.", "say": "¿Debería la Otan nombrarlas por escrito? Te leo en comentarios.", "keys": ["escrito?", "comentarios."],
                    "card": title("¿Deberían estar por escrito?", "Te leo en comentarios")}]},
    ],
    "post": "🇪🇸 Si atacan Ceuta o Melilla, ¿nos defiende la OTAN?\n\n• El artículo 6 del tratado no las nombra: están en África\n• Canarias sí entra, por ser islas al norte del Trópico de Cáncer\n"
            "• Stoltenberg, en 2022: es «una decisión política» de los aliados\n• Algunos expertos creen que sí estarían cubiertas\n\n¿Debería ponerlo por escrito? 👇\n\n"
            "Fuentes: Tratado del Atlántico Norte, COPE, The Objective, The Conversation. Caricaturas y animaciones: G24.\n#ceuta #melilla #otan #españa #geopolitica #g24",
}
