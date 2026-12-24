# Guion G24 — «Olivenza: el pueblo de Badajoz que Portugal reclama» (pieza extra con muñecos)
# Fuentes (consultadas el 24-12-2026 a través del buscador):
#  Tratado de Alcañices (1297), Tratado de Badajoz (1801), Congreso de Viena (1815, art. 105), firma de España en 1817 (Wikipedia, Dialnet)
#  Anécdota de las naranjas de Godoy a la reina María Luisa (Wikipedia, «Guerra de las Naranjas»): se cuenta como leyenda
#  Nuno Melo, 13-09-2024, Estremoz: «Olivenza es portuguesa, naturalmente»; luego aclaró que hablaba como líder del CDS-PP
#  Más de mil vecinos han pedido la nacionalidad portuguesa (EscapadaRural)


def title(h, note, date=""):
    return {"type": "news", "outlet": "G24 explica", "date": date, "headline": h, "note5": note}


OLI = [-7.1, 38.69]
GUION = {
    "name": "2027-01-12_es_olivenza",
    "cover_text": ["PORTUGAL DICE QUE ES SUYA", "OLIVENZA", "¿ESPAÑA O PORTUGAL?"],
    "cover_cast": [{"who": "nuno_melo", "x": 330, "gest": "explica", "talk": True}, {"who": "manuel_godoy", "x": 750, "gest": "duda"}],
    "hook": {"cam": [-7.1, 38.9, 3400], "drift": [0, 0, 1.2], "countries": ["es", "pt"],
             "pins": [{"lon": OLI[0], "lat": OLI[1], "label": "OLIVENZA", "at": 0.5}],
             "media": [{"image": "media/extra/olivenza1.jpg", "label": "Olivenza, Badajoz", "src": "WIKIMEDIA COMMONS"}],
             "lines": [{"text": "Hay un pueblo de Badajoz que Portugal lleva más de doscientos años reclamando.", "caption": "Hay un pueblo de Badajoz que Portugal lleva más de 200 años reclamando.",
                        "keys": ["Portugal", "200", "reclamando."]}]},
    "stories": [
        {"id": "por", "place": "Olivenza", "cam": [-7.1, 38.8, 5000], "drift": [0, 0, 1.08], "countries": ["es", "pt"],
         "pins": [{"lon": OLI[0], "lat": OLI[1], "label": "OLIVENZA", "at": 0.1}],
         "media": [{"image": "media/extra/olivenza2.jpg", "label": "Olivenza", "src": "WIKIMEDIA COMMONS"}, {"scene": "iglesia", "at": {"line": "por2", "off": 0}, "label": "Su iglesia, a la portuguesa", "src": "ANIMACIÓN G24"}],
         "lines": [
             {"text": "Se llama Olivenza, y fue portuguesa durante cinco siglos.", "caption": "Se llama Olivenza, y fue portuguesa durante 5 siglos.", "keys": ["Olivenza,", "5", "siglos."],
              "card": title("Olivenza fue de Portugal cinco siglos", "Fuente: Tratado de Alcañices, 1297", "1297-1801")},
             {"text": "Por eso su iglesia es de estilo portugués.", "keys": ["portugués."]}]},
        {"id": "gue", "place": "Guerra de las Naranjas", "cam": [-7.0, 39.1, 3600], "drift": [0, 0, 1.08], "countries": ["es", "pt"],
         "arcs": [{"from": [-6.4, 39.0], "to": [-7.6, 39.1], "at": {"line": "gue1", "off": 0.8}, "lift": 0.18}],
         "cast": [{"who": "manuel_godoy", "at": {"line": "gue1", "word": "Manuel"}, "side": "der", "gest": "saluda", "hold": "naranja", "name": "Manuel Godoy", "role": "Mandaba el ejército español"}],
         "media": [{"image": "media/extra/ajuda.jpg", "label": "Puente de Ajuda, en la frontera", "src": "WIKIMEDIA COMMONS"},
                   {"scene": "naranjas", "at": {"line": "gue2", "off": 0}, "label": "1801", "src": "ANIMACIÓN G24"}],
         "lines": [
             {"text": "En mil ochocientos uno, España invadió Portugal. Mandaba el ejército Manuel Godoy.", "caption": "En 1801, España invadió Portugal. Mandaba el ejército Manuel Godoy.",
              "keys": ["1801,", "invadió", "Godoy."], "card": title("1801: la Guerra de las Naranjas", "Fuente: Tratado de Badajoz, 1801", "1801")},
             {"text": "Cuentan que le mandó unas naranjas a la reina, y por eso se llama la Guerra de las Naranjas.", "keys": ["naranjas", "Naranjas."]},
             {"text": "Ganó España y se quedó con Olivenza.", "keys": ["Ganó", "Olivenza."]}]},
        {"id": "vie", "place": "Viena", "focus": [16.37, 48.2], "zoom": 1800, "drift": [0, 0, 1.08], "countries": ["at"],
         "pins": [{"lon": 16.37, "lat": 48.2, "label": "VIENA", "at": 0.5}],
         "media": [{"scene": "pergamino", "titulo": "CONGRESO DE VIENA", "sub": "Artículo 105 · 1815", "sellos": [{"text": "FIRMADO", "t": 5.6, "color": "verde"}, {"text": "SIN DEVOLVER", "t": 7.1}], "label": "El acuerdo de 1815", "src": "ANIMACIÓN G24"}],
         "lines": [
             {"text": "Años después, en el Congreso de Viena, las potencias de Europa pidieron que la devolviera.", "keys": ["Viena,", "devolviera."],
              "card": title("Europa pidió devolverla", "Fuente: Congreso de Viena, artículo 105", "1815")},
             {"text": "España firmó. Pero nunca la devolvió.", "keys": ["firmó.", "nunca"]}]},
        {"id": "mel", "place": "Portugal", "cam": [-7.6, 38.9, 3300], "drift": [0, 0, 1.08], "countries": ["pt"],
         "pins": [{"lon": OLI[0], "lat": OLI[1], "label": "OLIVENZA", "at": 0.1}],
         "cast": [{"who": "nuno_melo", "at": {"line": "mel1", "word": "Nuno"}, "side": "der", "gest": "explica", "name": "Nuno Melo", "role": "Ministro de Defensa de Portugal", "talk": {"line": "mel2"},
                   "bubble": {"text": "Olivenza es portuguesa, naturalmente", "at": {"line": "mel2", "off": 0.0}, "dur": 3.4}}],
         "media": [{"image": "media/extra/olivenza4.jpg", "label": "Olivenza", "src": "WIKIMEDIA COMMONS"}, {"image": "media/extra/olivenza2.jpg", "label": "Olivenza", "src": "WIKIMEDIA COMMONS", "at": {"line": "mel3", "off": 0}}],
         "lines": [
             {"text": "En dos mil veinticuatro, el ministro de Defensa portugués, Nuno Melo, soltó esto:", "caption": "En 2024, el ministro de Defensa portugués, Nuno Melo, soltó esto:",
              "keys": ["2024,", "Nuno", "Melo,"], "card": title("Un ministro portugués reabre el lío", "Fuentes: prensa portuguesa y española", "SEP 2024")},
             {"text": "Olivenza es portuguesa, naturalmente.", "keys": ["portuguesa,"]},
             {"text": "Luego aclaró que hablaba como jefe de su partido, no por el Gobierno.", "keys": ["partido,", "no"]}]},
        {"id": "q", "place": "Olivenza", "cam": [-7.1, 38.85, 4200], "drift": [0, 0, 0.94], "countries": ["es", "pt"],
         "pins": [{"lon": OLI[0], "lat": OLI[1], "label": "OLIVENZA", "at": 0.1}],
         "cast": [{"who": "nuno_melo", "at": {"line": "q2", "off": -0.2}, "side": "izq", "gest": "senala"}, {"who": "manuel_godoy", "at": {"line": "q2", "off": 0.1}, "side": "der", "gest": "senala_izq"}],
         "media": [{"image": "media/extra/olivenza1.jpg", "label": "Olivenza, Badajoz", "src": "WIKIMEDIA COMMONS"}, {"image": "media/extra/olivenza4.jpg", "label": "Olivenza", "src": "WIKIMEDIA COMMONS", "at": {"line": "q2", "off": 0}}],
         "lines": [{"text": "Hoy allí se vive tranquilo, y más de mil vecinos han pedido también el pasaporte portugués.", "caption": "Hoy allí se vive tranquilo, y más de 1.000 vecinos han pedido también el pasaporte portugués.", "keys": ["1.000", "pasaporte"],
                    "card": title("¿La dejamos como está?", "Fuente: EscapadaRural")},
                   {"text": "¿Tú la dejarías como está o preguntarías a los vecinos? Te leo en comentarios.", "keys": ["dejarías", "preguntarías", "comentarios."]}]},
    ],
    "post": "🇪🇸🇵🇹 Olivenza está en Badajoz… y Portugal lleva más de 200 años diciendo que es suya.\n\n• Fue portuguesa de 1297 a 1801\n• España la ganó en la Guerra de las Naranjas\n"
            "• En 1815, el Congreso de Viena pidió devolverla\n• En 2024 lo resucitó el ministro Nuno Melo, que luego aclaró que hablaba por su partido\n\n¿La dejarías como está? 👇\n\n"
            "Fuentes: Tratado de Badajoz, Congreso de Viena (art. 105), prensa. Caricaturas y animaciones: G24. Fotos (Wikimedia Commons): Arturo López Gallego (CC BY-SA 3.0 es), Axel Cotón Gutiérrez (CC BY-SA 4.0), João Coutinho (CC BY-SA 4.0).\n#olivenza #portugal #españa #historia #badajoz #g24",
}
