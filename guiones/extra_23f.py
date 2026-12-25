# «23-F: los tres que no se tiraron al suelo»
# Fuentes (25-12-2026, por el buscador): Ara, Diario de León, Google Arts/EFE, The Objective
#  18:23 entrada de Tejero; tanques en Valencia (Milans del Bosch); mensaje del rey emitido a la 1:12/1:14; salida pasadas las 12:00 del día 24; Tejero murió en febrero de 2026
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, clip, im, pin, sc, story, title, who

MAD, VAL = [-3.70, 40.42], [-0.38, 39.47]
GUION = {
    "name": "extra_23f",
    "cover_text": ["23 DE FEBRERO DE 1981", "LOS 3 QUE NO", "SE TIRARON AL SUELO"],
    "cover_cast": [{"who": "adolfo_suarez", "x": 200, "gest": "quieto", "h": 640}, {"who": "gutierrez_mellado", "x": 540, "gest": "quieto", "h": 640}, {"who": "santiago_carrillo", "x": 880, "gest": "quieto", "h": 640}],
    "hook": {"cam": [-3.7, 40.2, 2300], "drift": [0, 0, 1.2], "countries": ["es"], "pins": [pin(MAD, "CONGRESO", 0.4)],
             "media": [sc("hemiciclo", "Congreso de los Diputados", sit=["adolfo_suarez", "gutierrez_mellado", "santiago_carrillo"])],
             "lines": [L("Hubo tiros en el Congreso y todos se tiraron al suelo. Todos menos tres.", ["Congreso", "suelo.", "3."], "Hubo tiros en el Congreso y todos se tiraron al suelo. Todos menos 3.")]},
    "stories": [
        story("tej", "Madrid", [-3.7, 40.3, 3400], ["es"], [pin(MAD, "MADRID")],
              [sc("hemiciclo", "El Congreso, 23 de febrero de 1981", sit=["adolfo_suarez", "felipe_gonzalez", "santiago_carrillo"], nn=["Suárez", "González", "Carrillo"]), sc("hemiciclo", "18:23 horas", at("tej1", "Antonio"), who="antonio_tejero", text="18:23")],
              [L("Era el veintitrés de febrero de mil novecientos ochenta y uno. El teniente coronel Antonio Tejero entró con más de doscientos guardias civiles.", ["23", "1981.", "Tejero", "200"],
                 "Era el 23 de febrero de 1981. El teniente coronel Antonio Tejero entró con más de 200 guardias civiles.", title("Un golpe de Estado en directo", "Fuentes: Ara · EFE", "23 FEB 1981"))],
              [who("antonio_tejero", at("tej1", "Antonio"), "Antonio Tejero", "Teniente coronel", "der", "senala")]),
        story("tre", "El Congreso", [-3.7, 40.2, 2800], ["es"], [pin(MAD, "MADRID")],
              [sc("hemiciclo", "Los tres que no se agacharon", sit=["adolfo_suarez", "gutierrez_mellado", "santiago_carrillo"], nn=["Suárez", "Gutiérrez Mellado", "Carrillo"])],
              [L("No se escondieron el presidente Adolfo Suárez, el general Gutiérrez Mellado y el comunista Santiago Carrillo.", ["Suárez,", "Mellado", "Carrillo."], card=title("Tres hombres que no se agacharon", "Fuente: Ara", "18:23"))]),
        story("val", "Valencia", [-0.8, 39.5, 4200], ["es"], [pin(VAL, "VALENCIA")],
              [sc("tanques", "Valencia, esa noche", text="Valencia")],
              [L("A la vez, en Valencia, el general Milans del Bosch sacó los tanques a la calle.", ["Valencia,", "Milans", "tanques"], card=title("Tanques por las calles", "Fuentes: Ara · EFE", "23 FEB 1981"))]),
        story("rey", "Madrid", [-3.7, 40.3, 3200], ["es"], [pin(MAD, "MADRID")],
              [sc("atril", "Mensaje en televisión", who="juan_carlos", fondo="es")],
              [L("De madrugada, el rey Juan Carlos salió en televisión y se puso del lado de la Constitución.", ["Juan", "Carlos", "Constitución."], card=title("El rey habla de madrugada", "Fuentes: Diario de León · Ara", "24 FEB 1981"))],
              [who("juan_carlos", at("rey1", "Juan"), "Juan Carlos I", "Rey de España", "der", "explica")]),
        story("fin", "Madrid", [-3.7, 40.2, 2700], ["es"], [pin(MAD, "MADRID")],
              [sc("hemiciclo", "Mediodía del 24 de febrero", sit=["santiago_carrillo", "adolfo_suarez", "gutierrez_mellado"])],
              [L("El golpe fracasó. Al mediodía siguiente, los diputados salieron libres.", ["fracasó.", "libres."], card=title("El golpe fracasa", "Fuente: Ara", "24 FEB 1981"))]),
        story("q", "España", [-3.7, 40.2, 2500], ["es"], [],
              [sc("tanques", "23 de febrero de 1981", text="23-F")],
              [L("¿Dónde estabas tú, o tus padres, aquella noche? Te leo en comentarios.", ["padres,", "noche?", "comentarios."], card=title("¿Dónde estabas esa noche?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🏛️ 23 de febrero de 1981: hubo tiros en el Congreso y todos se tiraron al suelo. Todos menos tres.\n\n• Adolfo Suárez, Gutiérrez Mellado y Santiago Carrillo no se agacharon\n• Los tanques salieron a la calle en Valencia\n• De madrugada, el rey habló en televisión\n• Al mediodía siguiente, los diputados salieron libres\n\n¿Dónde estabas tú, o tus padres? 👇\n\nFuentes: Ara, Agencia EFE, Diario de León. Caricaturas y animaciones: G24.\n#23f #historia #españa #transicion #suarez #g24",
}
