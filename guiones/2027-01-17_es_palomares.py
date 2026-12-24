# Guion G24 — «Palomares: cuatro bombas nucleares sobre Almería» (pieza extra con muñecos; publicar el 17 de enero, aniversario)
# Fuentes (consultadas el 24-12-2026 a través del buscador): Wikipedia «Incidente de Palomares», Brookings, COPE, CIEMAT vía prensa
#  17-01-1966: choque de un B-52 y un KC-135; 7 militares muertos; 4 bombas de hidrógeno (3 en tierra, 1 en el mar, hallada 80 días después)
#  Estalló el explosivo convencional de dos: plutonio, sin explosión nuclear. EE. UU. se llevó unas 1.400 t de tierra; quedan unos 50.000 m3 y ~40 ha valladas


def title(h, note, date=""):
    return {"type": "news", "outlet": "G24 explica", "date": date, "headline": h, "note5": note}


PAL = [-1.80, 37.25]
GUION = {
    "name": "2027-01-17_es_palomares",
    "cover_text": ["ALMERÍA, 17 ENERO 1966", "4 BOMBAS", "NUCLEARES SOBRE UN PUEBLO"],
    "cover_cast": [{"who": "pescador", "x": 540, "gest": "brazos", "mouth": "o"}],
    "hook": {"cam": [-2.4, 37.7, 3400], "drift": [0, 0, 1.2], "countries": ["es"],
             "pins": [{"lon": PAL[0], "lat": PAL[1], "label": "PALOMARES", "at": 0.5}],
             "media": [{"clip": "media/clips/b52_repostaje.mp4", "ss": 4.6, "label": "Bombardero B-52", "src": "FUERZA AÉREA DE EE. UU."}],
             "lines": [{"text": "Hace sesenta y un años cayeron cuatro bombas nucleares sobre un pueblo de Almería.", "caption": "Hace 61 años cayeron 4 bombas nucleares sobre un pueblo de Almería.",
                        "keys": ["4", "bombas", "nucleares"]}]},
    "stories": [
        {"id": "avi", "place": "Palomares", "cam": [-2.0, 37.5, 4200], "drift": [0, 0, 1.08], "countries": ["es"],
         "pins": [{"lon": PAL[0], "lat": PAL[1], "label": "PALOMARES", "at": 0.1}],
         "media": [{"clip": "media/clips/b52_repostaje.mp4", "ss": 0, "label": "Así reposta un B-52 (hoy)", "src": "FUERZA AÉREA DE EE. UU."}, {"clip": "media/clips/b52_repostaje.mp4", "ss": 7.4, "label": "B-52 (imagen actual)", "src": "FUERZA AÉREA DE EE. UU."}],
         "lines": [
             {"text": "Dos aviones militares de Estados Unidos chocaron cuando uno le daba combustible al otro en pleno vuelo.", "keys": ["chocaron", "vuelo."],
              "card": title("Dos aviones chocan en el aire", "Fuentes: Brookings · archivo", "17 ENE 1966")},
             {"text": "Murieron siete militares. En el pueblo, ningún vecino.", "caption": "Murieron 7 militares. En el pueblo, ningún vecino.", "keys": ["7", "ningún"]}]},
        {"id": "bom", "place": "Palomares", "cam": [-1.9, 37.4, 5200], "drift": [0, 0, 1.06], "countries": ["es"],
         "pins": [{"lon": PAL[0], "lat": PAL[1], "label": "PALOMARES", "at": 0.1}],
         "media": [{"scene": "bombas", "nube": 5.9, "label": "Dónde cayeron", "src": "ANIMACIÓN G24"}],
         "lines": [
             {"text": "Tres bombas cayeron en tierra y una en el mar. Ninguna hizo explosión nuclear.", "caption": "3 bombas cayeron en tierra y 1 en el mar. Ninguna hizo explosión nuclear.",
              "keys": ["3", "1", "Ninguna"], "card": title("Tres en tierra y una en el mar", "Fuentes: Brookings · archivo")},
             {"text": "Pero dos se rompieron y soltaron plutonio, que es radiactivo.", "caption": "Pero 2 se rompieron y soltaron plutonio, que es radiactivo.", "keys": ["plutonio,", "radiactivo."]}]},
        {"id": "pes", "place": "Mar de Almería", "cam": [-1.95, 37.35, 5000], "drift": [0, 0, 1.06], "countries": ["es"],
         "pins": [{"lon": PAL[0], "lat": PAL[1], "label": "PALOMARES", "at": 0.1}],
         "media": [{"scene": "barco", "label": "Francisco Simó, pescador", "src": "ANIMACIÓN G24"}, {"image": "media/extra/palomares_bomba2.jpg", "label": "La bomba, sacada del mar", "src": "MARINA DE EE. UU."}],
         "lines": [
             {"text": "La del mar tardó casi tres meses en aparecer.", "caption": "La del mar tardó casi 3 meses en aparecer.", "keys": ["3", "meses"], "card": title("El pescador que vio caer la bomba", "Fuentes: Brookings · archivo", "1966")},
             {"text": "La encontraron gracias a un pescador que la vio caer. Desde entonces, todos lo llaman Paco el de la Bomba.", "keys": ["pescador", "Paco", "Bomba."]}]},
        {"id": "ban", "place": "Playa de Palomares", "cam": [-1.9, 37.4, 4600], "drift": [0, 0, 1.06], "countries": ["es"],
         "pins": [{"lon": PAL[0], "lat": PAL[1], "label": "PALOMARES", "at": 0.1}],
         "media": [{"scene": "playa", "a": "manuel_fraga", "b": "embajador_duke", "na": "Manuel Fraga", "nb": "Embajador Duke", "label": "Marzo de 1966", "src": "ANIMACIÓN G24"}],
         "lines": [
             {"text": "Para demostrar que el agua era segura, el ministro Manuel Fraga se bañó allí delante de las cámaras.", "keys": ["Fraga", "bañó"],
              "card": title("El baño más famoso de España", "Fuente: COPE · archivo", "MAR 1966")},
             {"text": "Y con él, el embajador de Estados Unidos.", "keys": ["embajador"]}]},
        {"id": "hoy", "place": "Palomares hoy", "cam": [-1.95, 37.4, 5200], "drift": [0, 0, 1.06], "countries": ["es"],
         "pins": [{"lon": PAL[0], "lat": PAL[1], "label": "PALOMARES", "at": 0.1}],
         "media": [{"scene": "valla", "label": "Palomares hoy", "src": "ANIMACIÓN G24"}],
         "lines": [
             {"text": "Estados Unidos se llevó parte de la tierra. Pero la otra sigue ahí, contaminada y vallada.", "keys": ["sigue", "ahí,", "vallada."],
              "card": title("La tierra contaminada sigue allí", "Cifras aproximadas · Fuente: prensa", "HOY")},
             {"text": "¿Quién debería pagar la limpieza, España o Estados Unidos? Te leo en comentarios.", "keys": ["pagar", "comentarios."],
              "card": {"type": "stat", "title": "Lo que queda por limpiar", "rows": [["TIERRA", "unos 50.000 m³"], ["VALLADO", "unas 40 hectáreas"]], "note": "Cifras aproximadas"}}]},
    ],
    "post": "☢️ 17 de enero de 1966: cuatro bombas nucleares caen sobre Palomares, un pueblo de Almería.\n\n• Tres en tierra y una en el mar. No hubo explosión nuclear\n• Dos soltaron plutonio\n"
            "• La del mar apareció casi 3 meses después, gracias a un pescador\n• Fraga se bañó allí para decir que era seguro\n• Parte de la tierra sigue contaminada y vallada\n\n¿Quién debería pagar la limpieza? 👇\n\n"
            "Fuentes: Brookings, COPE, prensa. Caricaturas y animaciones: G24. Fotos (Wikimedia Commons): U.S. Navy, Courtesy of the Natural Resources Defense Council.\n#palomares #almeria #historia #españa #fraga #g24",
}
