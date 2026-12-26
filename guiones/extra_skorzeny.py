# «Uno de los nazis que rescataron a Mussolini acabó viviendo en Madrid»
# Fuentes (26-12-2026, por el buscador): Público, Time, The Diplomat in Spain, The Olive Press, Wikipedia
#  Rescate en planeador, sep-1943; escapó de un campo de internamiento en 1948; España desde ~1950-51, protegido por el régimen; murió en Madrid el 5-7-1975
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MA, GS = [-3.7, 40.42], [13.56, 42.44]
O = "otto_skorzeny"
GUION = {
    "name": "extra_skorzeny",
    "cover_text": ["MADRID, AÑOS 50", "EL NAZI QUE VIVÍA", "EN LA GRAN VÍA"],
    "cover_cast": [{"who": O, "x": 540, "gest": "quieto"}],
    "hook": {"cam": [3, 42, 1900], "drift": [0, 0, 1.12], "countries": ["es", "it"], "pins": [pin(MA, "MADRID", 0.3)],
             "media": [sc("maleta96", "Un viaje sin vuelta")],
             "lines": [L("Uno de los nazis que rescataron a Mussolini acabó viviendo en Madrid. Tan tranquilo.", ["rescataron", "Mussolini", "Madrid.", "tranquilo."])]},
    "stories": [
        story("que", "Italia", [11, 42, 2200], ["it"], [pin(GS, "GRAN SASSO")],
              [sc("duo", "Italia, 1943", a=O, b="benito_mussolini", na="Skorzeny", nb="Mussolini")],
              [L("Era Otto Skorzeny, oficial nazi. En mil novecientos cuarenta y tres sacó a Mussolini de un hotel de montaña. Llegaron en planeador.", ["Otto", "Skorzeny,", "1943", "hotel", "planeador."], "Era Otto Skorzeny, oficial nazi. En 1943 sacó a Mussolini de un hotel de montaña. Llegaron en planeador.", card=title("El rescate de Mussolini", "Fuente: Time", "SEPTIEMBRE DE 1943"))]),
        story("hui", "Madrid", [1, 44, 1800], ["es", "de"], [pin(MA, "MADRID", 2.0), pin([8.65, 49.87], "DARMSTADT")],
              [sc("maleta96", "La huida", text="1948 – 1950"), sc("atril", "Otto Skorzeny", at("hui1", "España,"), who=O, fondo="liso")],
              [L("Lo juzgaron, y salió absuelto. Luego se escapó de un campo de prisioneros. Y acabó en España, protegido por el régimen.", ["absuelto.", "escapó", "prisioneros.", "España,", "protegido"], card=title("Refugio en España", "Fuente: The Diplomat in Spain", "PROTEGIDO POR EL RÉGIMEN"))]),
        story("mad", "Madrid", [-3.7, 40, 2400], ["es"], [pin(MA, "MADRID")],
              [sc("lista", "Su nueva vida", who=O, titulo="EN MADRID", filas=[["Casa en Gran Vía", .8], ["Negocios", 2.0], ["Muere en 1975", 3.4]])],
              [L("Vivió en la Gran Vía, haciendo negocios. Y murió en Madrid en mil novecientos setenta y cinco.", ["Gran", "Vía,", "negocios.", "1975."], "Vivió en la Gran Vía, haciendo negocios. Y murió en Madrid en 1975.", card=title("Una vida tranquila", "Fuentes: Público · Wikipedia", "HASTA 1975"))]),
        story("q", "Madrid", [-3.7, 40, 2100], ["es"], [pin(MA, "MADRID")],
              [sc("maleta96", "¿Lo sabías?")],
              [L("¿Conocías esta historia? Te leo en comentarios.", ["historia?", "comentarios."], card=title("¿La conocías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🧳 Uno de los nazis que rescataron a Mussolini acabó viviendo en Madrid.\n\n• Otto Skorzeny, oficial de las SS, participó en 1943 en el rescate de Mussolini en el Gran Sasso\n• Un tribunal militar lo absolvió en 1947. En 1948 se fugó de un campo de internamiento\n• Hacia 1950 se instaló en España, con la protección del régimen, y se dedicó a los negocios\n• Murió en Madrid en julio de 1975\n\n¿Conocías esta historia? 👇\n\nFuentes: Público, Time, The Diplomat in Spain, Wikipedia. Caricaturas y animaciones: G24.\n#madrid #franco #segundaguerramundial #historia #g24",
}
