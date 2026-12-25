# «Los Juegos a los que España no fue»: Melbourne, 1956
# Fuentes (25-12-2026, por el buscador): Wikipedia (España en 1956), Nació Digital, Claro Sports, Diario Libre
#  boicot por la invasión soviética de Hungría, con Países Bajos y Suiza; las pruebas de hípica fueron en Estocolmo en junio y allí sí hubo seis jinetes españoles; Nació Digital sostiene que ya se había renunciado antes por la distancia y las fechas
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MEL, MAD, BUD, EST = [144.96, -37.81], [-3.7, 40.42], [19.04, 47.5], [18.07, 59.33]
F = "franco_mayor"
GUION = {
    "name": "extra_melbourne",
    "cover_text": ["1956: LOS JUEGOS", "ESPAÑA NO FUE", "POR LA URSS"],
    "cover_cast": [{"who": F, "x": 540, "gest": "brazos"}],
    "hook": {"cam": [134, -28, 1500], "drift": [0, 0, 1.12], "countries": ["au"], "pins": [pin(MEL, "MELBOURNE", 0.3)],
             "media": [sc("desfile", "Melbourne, 1956", falta=True)],
             "lines": [L("En estos Juegos Olímpicos faltaba España. Franco no quiso ir.", ["Juegos", "faltaba", "España.", "Franco"])]},
    "stories": [
        story("hun", "Hungría", [14, 45.6, 2100], ["hu", "es"], [pin(BUD, "BUDAPEST")],
              [sc("periodico", "Noviembre de 1956", titulo="TANQUES EN HUNGRÍA", sello="URSS", sello_t=1.6, tachar=False), sc("atril", "Francisco Franco", at("hun2"), who=F)],
              [L("Unas semanas antes, la Unión Soviética había metido los tanques en Hungría.", ["Soviética", "tanques", "Hungría."], card=title("Tanques en Budapest", "Fuente: Claro Sports", "NOVIEMBRE 1956")),
               L("Y Franco dijo que con los soviéticos no competía.", ["Franco", "soviéticos", "no"])]),
        story("otr", "Europa", [4, 44, 1800], ["es", "nl", "ch"], [pin(MAD, "MADRID")],
              [sc("lista", "Los que no fueron", who="conductora", titulo="TAMPOCO FUERON", filas=[["Países Bajos", .4], ["Suiza", 1.2]])],
              [L("No fue el único. Países Bajos y Suiza tampoco fueron, por lo mismo.", ["único.", "Países", "Bajos", "Suiza"], card=title("No fueron los únicos", "Fuentes: Wikipedia · Diario Libre", "EL BOICOT"))]),
        story("dud", "España", [-3.7, 39.4, 2800], ["es"], [pin(MAD, "MADRID")],
              [sc("pergamino", "Un año antes", titulo="¿IR A AUSTRALIA?", sub="Lejos y en malas fechas", flags=["es"], sellos=[{"text": "1955", "t": 1.4}])],
              [L("Pero hay quien lo discute. Un año antes, el régimen ya decía que Australia quedaba muy lejos.", ["discute.", "año", "antes,", "lejos."], card=title("¿O era la distancia?", "Fuente: Nació Digital", "1955"))]),
        story("cab", "Suecia", [12, 54, 1700], ["se", "es"], [pin(EST, "ESTOCOLMO")],
              [sc("desfile", "Estocolmo, junio de 1956", text="Seis jinetes españoles")],
              [L("Y un detalle: España sí compitió, a caballo. Esas pruebas se hicieron en Suecia, por la cuarentena de los animales.", ["sí", "caballo.", "Suecia,", "cuarentena"], card=title("Seis jinetes, en Suecia", "Fuente: Wikipedia", "ESTOCOLMO"))]),
        story("q", "Australia", [134, -28, 1500], ["au"], [pin(MEL, "MELBOURNE")],
              [sc("desfile", "¿Deporte y política?", falta=True)],
              [L("¿Hay que mezclar deporte y política? Te leo en comentarios.", ["deporte", "política?", "comentarios."], card=title("¿Deporte y política?", "G24"))], drift=(0, 0, .95)),
    ],
    "post": "🏅 En estos Juegos Olímpicos faltaba España. Franco no quiso ir.\n\n• Melbourne, 1956: España renunció tras la invasión soviética de Hungría, como Países Bajos y Suiza\n• Hay quien lo discute: en 1955 el régimen ya hablaba de la distancia y las fechas\n• Y sí hubo españoles: seis jinetes compitieron en Estocolmo, donde se hizo la hípica por la cuarentena de los caballos\n\n¿Hay que mezclar deporte y política? 👇\n\nFuentes: Wikipedia, Nació Digital, Claro Sports. Caricaturas y animaciones: G24.\n#juegosolimpicos #melbourne1956 #franco #historia #g24",
}
