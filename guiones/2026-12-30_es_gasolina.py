# Guion G24 — «¿Cuánto más pagarás por la gasolina en enero?» (pieza extra con muñecos; publicar 30-31 dic)
# Fuentes (consultadas el 24-12-2026 a través del buscador; el entorno no abre las webs de los medios):
#  RDL 49/2026 (BOE 22-12-2026): rebaja en el impuesto de hidrocarburos hasta el 31-01-2027: gasolina 15 cént/l (antes 20), gasóleo 20
#   (Motorpasión, Roams, El Diario de Madrid, Segre)
#  Cálculo propio: 5 cént x 50 l = 2,50 €; con IVA del 21 %, 3,03 €
#  Congreso: convalidación en 30 días. Investidura de Feijóo prevista para mediados de enero (Infobae, 04-12)
#  Rebaja desde el 22-03-2026 (RDL 7/2026) por la guerra de Irán. Ormuz: cerca de la quinta parte del petróleo mundial (EIA)
G = "G24 explica"
F1 = "Fuentes: BOE, RDL 49/2026 · Motorpasión"


def title(h, note, date=""):
    return {"type": "news", "outlet": G, "date": date, "headline": h, "note5": note}


GUION = {
    "name": "2026-12-30_es_gasolina",
    "cover_text": ["DESDE EL 1 DE ENERO", "GASOLINA", "¿CUÁNTO MÁS PAGARÁS?"],
    "cover_cast": [{"who": "conductora", "x": 540, "gest": "duda", "mouth": "o"}],
    "hook": {"cam": [-3.7, 40.2, 2000], "drift": [0, 0, 1.12], "countries": ["es"],
             "media": [{"scene": "surtidor", "from": 0, "to": 50, "unit": "LITROS", "gest": "duda", "label": "Gasolina en enero", "src": "ANIMACIÓN G24"}],
             "lines": [{"text": "El uno de enero, llenar el depósito te va a costar más. ¿Cuánto? Te lo explico.",
                        "caption": "El 1 de enero, llenar el depósito te va a costar más. ¿Cuánto? Te lo explico.", "keys": ["costar", "más.", "¿Cuánto?"]}]},
    "stories": [
        {"id": "des", "place": "España", "cam": [-3.7, 40.0, 2600], "drift": [0, 0, 1.08], "countries": ["es"],
         "cast": [{"who": "pedro_sanchez", "at": {"line": "des2", "word": "Pedro"}, "side": "der", "gest": "explica", "name": "Pedro Sánchez", "role": "Presidente en funciones"}],
         "media": [{"image": "media/extra/gasolinera2.jpg", "label": "Gasolinera en España", "src": "WIKIMEDIA COMMONS"},
                   {"image": "media/2026-12-19_es_funciones_fotos/consejo.jpg", "label": "Consejo de Ministros", "src": "LA MONCLOA · ARCHIVO"}],
         "lines": [
             {"text": "Hasta ahora, el Estado te quitaba veinte céntimos de impuestos por cada litro.", "caption": "Hasta ahora, el Estado te quitaba 20 céntimos de impuestos por cada litro.",
              "keys": ["20", "céntimos"], "card": title("En enero baja la ayuda a la gasolina", F1, "ENE 2027")},
             {"text": "Pero el Gobierno en funciones de Pedro Sánchez ha recortado la ayuda a la gasolina: en enero serán quince.",
              "caption": "Pero el Gobierno en funciones de Pedro Sánchez ha recortado la ayuda a la gasolina: en enero serán 15.", "keys": ["recortado", "15."]},
             {"text": "El diésel se queda igual, con veinte.", "caption": "El diésel se queda igual, con 20.", "keys": ["diésel", "igual,"],
              "card": {"type": "stat", "title": "Rebaja por litro", "rows": [["GASOLINA", "de 20 a 15 cént."], ["DIÉSEL", "sigue en 20 cént."]], "note": "Hasta el 31 de enero de 2027"}}]},
        {"id": "dep", "place": "España", "cam": [-3.7, 40.4, 3000], "drift": [0, 0, 1.06], "countries": ["es"],
         "media": [{"scene": "surtidor", "from": 0, "to": 3, "unit": "€ MÁS POR DEPÓSITO", "gest": "brazos", "mouth": "o", "label": "Depósito de 50 litros", "src": "ANIMACIÓN G24"}],
         "lines": [
             {"text": "Haz la cuenta: en un depósito de cincuenta litros son unos tres euros más, con el IVA.", "say": "Haz la cuenta: en un depósito de cincuenta litros son unos tres euros más, con el iva.",
              "caption": "Haz la cuenta: en un depósito de 50 litros son unos 3 euros más, con el IVA.", "keys": ["50", "3", "euros"],
              "card": title("Tres euros más cada vez que llenas", "Cálculo G24: 5 cént. x 50 litros + IVA")}]},
        {"id": "orm", "place": "Estrecho de Ormuz", "focus": [55.2, 27.2], "zoom": 2600, "drift": [0.6, 0, 1.08], "countries": ["ir"],
         "pins": [{"lon": 56.4, "lat": 26.6, "label": "ORMUZ", "at": {"line": "orm2", "off": 0.4}}],
         "media": [{"clip": "media/clips/ormuz_lanchas.mp4", "ss": 2, "label": "Estrecho de Ormuz, 2021", "src": "MARINA DE EE. UU. · ARCHIVO"},
                   {"clip": "media/clips/petroleros.mp4", "ss": 7, "label": "Petroleros", "src": "GUARDIA COSTERA DE EE. UU. · ARCHIVO"}],
         "lines": [
             {"text": "¿Y por qué había una ayuda? Por la guerra de Irán, que en marzo disparó el precio del petróleo.", "keys": ["guerra", "Irán,", "petróleo."],
              "card": title("La culpa la tuvo la guerra de Irán", "Fuentes: BOE, RDL 7/2026 · EIA", "MAR 2026")},
             {"text": "Por el estrecho de Ormuz pasaba casi una quinta parte del petróleo del mundo.", "keys": ["Ormuz", "quinta", "parte"]}]},
        {"id": "fei", "place": "Madrid", "cam": [-3.7, 40.3, 2600], "drift": [0, 0, 1.1], "countries": ["es"],
         "media": [{"image": "media/2026-12-19_es_funciones_fotos/congreso.jpg", "label": "Congreso de los Diputados", "src": "WIKIMEDIA COMMONS"},
                   {"scene": "pase", "a": "pedro_sanchez", "b": "alberto_nunez_feijoo", "na": "Sánchez", "nb": "Feijóo", "obj": "bidon", "fondo": "congreso", "at": {"line": "fei2", "off": 0},
                    "label": "La patata caliente", "src": "ANIMACIÓN G24"}],
         "lines": [
             {"text": "Ojo: esta rebaja acaba el treinta y uno de enero, y el Congreso todavía tiene que votarla.", "caption": "Ojo: esta rebaja acaba el 31 de enero, y el Congreso todavía tiene que votarla.",
              "keys": ["31", "enero,", "votarla."], "card": title("La ayuda caduca el 31 de enero", "Fuentes: BOE · Infobae")},
             {"text": "Después, la patata caliente será para el próximo Gobierno, que seguramente presidirá Alberto Núñez Feijóo.", "keys": ["patata", "caliente", "Feijóo."]}]},
        {"id": "q", "place": "España", "cam": [-3.7, 40.0, 2300], "drift": [0, 0, 0.94], "countries": ["es"],
         "cast": [{"who": "conductora", "at": 0.2, "side": "der", "gest": "saluda"}],
         "media": [{"image": "media/extra/gasolinera1.jpg", "label": "¿Y tú qué harías?", "src": "WIKIMEDIA COMMONS"}],
         "lines": [{"text": "¿Tú quitarías la ayuda o la dejarías todo el año? Te leo en comentarios.", "keys": ["quitarías", "dejarías", "comentarios."],
                    "card": title("¿Quitarla o dejarla todo el año?", "Te leo en comentarios")}]},
    ],
    "post": "⛽ El 1 de enero, llenar el depósito de gasolina te costará unos 3 € más.\n\n"
            "• La rebaja de la gasolina baja de 20 a 15 céntimos por litro\n• La del diésel sigue en 20\n• Dura hasta el 31 de enero y el Congreso tiene que votarla\n\n"
            "¿Quitarías la ayuda o la dejarías todo el año? 👇\n\nFuentes: BOE (RDL 49/2026), Motorpasión, Roams. Cálculo: 50 litros, con IVA. Caricaturas y animaciones: G24. Fotos (Wikimedia Commons): Spanish Coches (CC BY 2.0), Skaja Lee (CC BY-SA 2.0).\n"
            "#gasolina #españa #diesel #economia #explicado #g24",
}
