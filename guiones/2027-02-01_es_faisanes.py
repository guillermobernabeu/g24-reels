# Guion G24 — «La isla que cambia de país cada seis meses» (pieza extra con muñecos; publicar el 1 de febrero, día del cambio)
# Fuentes (consultadas el 24-12-2026 a través del buscador): El Orden Mundial, Muy Interesante, 3Cat, Wikipedia
#  Paz de los Pirineos, 07-11-1659 (guerra de 1635 a 1659). Encuentro de Felipe IV y Luis XIV en la isla, junio de 1660 (boda con María Teresa)
#  Condominio (Tratado de Bayona, 1856): España del 1-feb al 31-jul; Francia del 1-ago al 31-ene. Unos 6.800 m2 (hay otras cifras). Sin habitantes


def title(h, note, date=""):
    return {"type": "news", "outlet": "G24 explica", "date": date, "headline": h, "note5": note}


ISL = [-1.7655, 43.3427]
GUION = {
    "name": "2027-02-01_es_faisanes",
    "cover_text": ["ESTA ISLA CAMBIA DE PAÍS", "CADA 6 MESES", "ESPAÑA Y FRANCIA"],
    "cover_cast": [{"who": "marino_es", "x": 310, "gest": "explica"}, {"who": "marino_fr", "x": 770, "gest": "saluda"}],
    "hook": {"cam": [-1.2, 43.4, 3000], "drift": [0, 0, 1.2], "countries": ["es", "fr"],
             "pins": [{"lon": ISL[0], "lat": ISL[1], "label": "ISLA DE LOS FAISANES", "at": 0.4}],
             "media": [{"scene": "pase", "a": "marino_fr", "b": "marino_es", "na": "Francia", "nb": "España", "obj": "isla", "fondo": "rio", "label": "1 de febrero", "src": "ANIMACIÓN G24"}],
             "lines": [{"text": "Hoy, una isla pasa de manos francesas a españolas. Y en agosto volverá a ser de Francia.", "keys": ["isla", "españolas.", "agosto"]}]},
    "stories": [
        {"id": "don", "place": "Irún y Hendaya", "cam": [-1.75, 43.35, 6000], "drift": [0, 0, 1.08], "countries": ["es", "fr"],
         "pins": [{"lon": ISL[0], "lat": ISL[1], "label": "ISLA DE LOS FAISANES", "at": 0.1}],
         "media": [{"image": "media/extra/faisanes1.jpg", "label": "Isla de los Faisanes", "src": "WIKIMEDIA COMMONS"}, {"scene": "campo", "at": {"line": "don1", "word": "más"}, "label": "Comparada con un campo", "src": "ANIMACIÓN G24"}],
         "lines": [
             {"text": "Es la isla de los Faisanes. Está en un río, entre Irún y Hendaya, y es más pequeña que un campo de fútbol.", "keys": ["Faisanes.", "campo", "fútbol."],
              "card": title("Una isla mínima entre dos países", "Fuentes: El Orden Mundial · 3Cat")}]},
        {"id": "paz", "place": "1659", "cam": [-1.4, 43.6, 2800], "drift": [0, 0, 1.08], "countries": ["es", "fr"],
         "pins": [{"lon": ISL[0], "lat": ISL[1], "label": "ISLA DE LOS FAISANES", "at": 0.1}],
         "media": [{"scene": "pergamino", "titulo": "PAZ DE LOS PIRINEOS", "sub": "7 de noviembre de 1659", "flags": ["es", "fr"], "sellos": [{"text": "PAZ", "t": 2.6, "color": "verde"}], "label": "La paz de 1659", "src": "ANIMACIÓN G24"},
                   {"scene": "reyes", "a": "felipe_iv", "b": "luis_xiv", "na": "Felipe IV", "nb": "Luis XIV", "boda": "María Teresa", "at": {"line": "paz2", "off": 0}, "label": "Junio de 1660", "src": "ANIMACIÓN G24"}],
         "lines": [
             {"text": "En mil seiscientos cincuenta y nueve, España y Francia firmaron aquí la paz, después de veinticuatro años de guerra.",
              "caption": "En 1659, España y Francia firmaron aquí la paz, después de 24 años de guerra.", "keys": ["1659,", "paz,", "24"], "card": title("Aquí se firmó la paz con Francia", "Fuente: Paz de los Pirineos", "1659")},
             {"text": "Un año después, el rey Felipe Cuarto entregó aquí a su hija para casarla con Luis Catorce, el rey de Francia.",
              "caption": "Un año después, el rey Felipe IV entregó aquí a su hija para casarla con Luis XIV, el rey de Francia.", "keys": ["Felipe", "IV", "Luis", "XIV,"]}]},
        {"id": "tur", "place": "Seis meses cada uno", "cam": [-1.75, 43.35, 5200], "drift": [0, 0, 1.08], "countries": ["es", "fr"],
         "pins": [{"lon": ISL[0], "lat": ISL[1], "label": "ISLA DE LOS FAISANES", "at": 0.1}],
         "media": [{"image": "media/extra/faisanes1.jpg", "label": "Isla de los Faisanes", "src": "WIKIMEDIA COMMONS"}, {"scene": "pase", "at": {"line": "tur2", "off": 0}, "a": "marino_fr", "b": "marino_es", "na": "Francia", "nb": "España", "obj": "isla", "fondo": "rio", "label": "El traspaso", "src": "ANIMACIÓN G24"}],
         "lines": [
             {"text": "La isla es de los dos países a la vez, y se turnan para cuidarla.", "keys": ["dos", "turnan"], "card": title("Seis meses tú, seis meses yo", "Fuente: Tratado de Bayona, 1856")},
             {"text": "España, de febrero a julio. Francia, de agosto a enero. Y el relevo lo hacen marinos de los dos países.", "keys": ["febrero", "julio.", "agosto", "enero."]}]},
        {"id": "q", "place": "Isla de los Faisanes", "cam": [-1.6, 43.4, 4200], "drift": [0, 0, 0.94], "countries": ["es", "fr"],
         "pins": [{"lon": ISL[0], "lat": ISL[1], "label": "ISLA DE LOS FAISANES", "at": 0.1}],
         "cast": [{"who": "marino_es", "at": {"line": "q2", "off": -0.1}, "side": "der", "gest": "saluda"}, {"who": "marino_fr", "at": {"line": "q2", "off": 0.2}, "side": "izq", "gest": "explica"}],
         "media": [{"scene": "desierta", "label": "Isla de los Faisanes", "src": "ANIMACIÓN G24"}],
         "lines": [
             {"text": "Allí no vive nadie. Solo hay árboles y un monumento que recuerda la paz.", "keys": ["nadie.", "monumento"], "card": title("¿Quién vive en la isla? Nadie", "Fuente: Muy Interesante")},
             {"text": "¿Qué otro sitio compartirías así? Te leo en comentarios.", "keys": ["compartirías", "comentarios."]}]},
    ],
    "post": "🏝️ Hoy, 1 de febrero, esta isla pasa de Francia a España. En agosto volverá a Francia.\n\n• Isla de los Faisanes, entre Irún y Hendaya\n• Aquí se firmó la Paz de los Pirineos en 1659\n"
            "• España la cuida de febrero a julio; Francia, de agosto a enero\n• No vive nadie\n\n¿Qué otro sitio compartirías así? 👇\n\nFuentes: El Orden Mundial, 3Cat, Muy Interesante. Caricaturas y animaciones: G24. Fotos (Wikimedia Commons): Zarateman (CC0).\n"
            "#isladelosfaisanes #irun #hendaya #curiosidades #españa #francia #g24",
}
