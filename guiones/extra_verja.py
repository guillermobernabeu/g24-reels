# «Franco cerró esta puerta y separó familias 13 años»: la verja de Gibraltar
# Fuentes (25-12-2026, por el buscador): El Faro de Ceuta, El Debate, EFE (El Nuevo Día), Canal Sur, Campo de Gibraltar 24h
#  8-6-1969 cierre; más de 5.000 trabajadores españoles sin empleo; se hablaban a gritos a unos 100 m; peatones dic. 1982 (gobierno de Felipe González); vehículos 1985; controles retirados el 15-7-2026
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, clip, im, pin, sc, story, title, who

GIB = [-5.348, 36.155]
GUION = {
    "name": "extra_verja",
    "cover_text": ["FRANCO Y GIBRALTAR", "LA PUERTA CERRADA", "MÁS DE 13 AÑOS"],
    "cover_cast": [{"who": "franco_mayor", "x": 540, "gest": "duda"}],
    "hook": {"cam": [-5.0, 36.6, 2800], "drift": [0, 0, 1.2], "countries": ["es"], "pins": [pin(GIB, "GIBRALTAR", 0.4)],
             "media": [sc("verja", "La verja de Gibraltar", fase="cerrada")],
             "lines": [L("Franco cerró esta puerta y hubo familias que pasaron años hablándose a gritos.", ["Franco", "familias", "gritos."])]},
    "stories": [
        story("cie", "Gibraltar", [-5.35, 36.3, 6000], ["es"], [pin(GIB, "GIBRALTAR")],
              [sc("atril", "Francisco Franco, 1969", who="franco_mayor", fondo="es"), sc("pergamino", "La orden de Franco", at("cie1", "junio", 0.6), titulo="CIERRE DE LA VERJA", sub="8 de junio de 1969", flags=["es"], sellos=[{"text": "CERRADA", "t": 1.6}])],
              [L("Era la verja de Gibraltar. En junio de mil novecientos sesenta y nueve, Franco la cerró para presionar a los británicos.", ["verja", "1969,", "Franco", "británicos."],
                 "Era la verja de Gibraltar. En junio de 1969, Franco la cerró para presionar a los británicos.", title("Franco cierra la verja", "Fuentes: El Faro de Ceuta · EFE", "8 JUN 1969"))],
              [who("franco_mayor", at("cie1", "Franco"), "Francisco Franco", "Dictador de España", "der", "senala")]),
        story("fam", "La Línea", [-5.35, 36.22, 7500], ["es"], [pin(GIB, "GIBRALTAR")],
              [sc("periodico", "Sin trabajo", titulo="5.000 SIN TRABAJO", sello="CERRADA", tachar=False, sello_t=1.0), sc("verja", "Se hablaban a gritos", at("fam2"), fase="cerrada")],
              [L("Más de cinco mil españoles perdieron su trabajo.", ["5.000", "trabajo."], "Más de 5.000 españoles perdieron su trabajo.", title("Familias partidas por una reja", "Fuentes: EFE · El Faro de Ceuta", "1969")),
               L("Y las familias se saludaban de lejos, a unos cien metros.", ["familias", "100", "metros."], "Y las familias se saludaban de lejos, a unos 100 metros.")]),
        story("mur", "Gibraltar", [-5.6, 36.6, 3600], ["es"], [pin(GIB, "GIBRALTAR")],
              [sc("cama", "Noviembre de 1975"), sc("verja", "La verja seguía cerrada", at("mur1", "verja"), fase="cerrada")],
              [L("Franco murió en mil novecientos setenta y cinco. Pero la verja siguió cerrada siete años más.", ["1975.", "verja", "7"], "Franco murió en 1975. Pero la verja siguió cerrada 7 años más.",
                 title("Siete años más con la puerta cerrada", "Fuente: El Debate", "1975 – 1982"))]),
        story("abr", "La Línea", [-5.35, 36.25, 6500], ["es"], [pin(GIB, "GIBRALTAR")],
              [sc("atril", "Felipe González, 1982", who="felipe_gonzalez", fondo="es"), sc("verja", "Diciembre de 1982", at("abr1", "abrió"), fase="abierta", c="felipe_gonzalez")],
              [L("En diciembre de mil novecientos ochenta y dos, el gobierno de Felipe González la abrió para la gente a pie.", ["1982,", "Felipe", "González", "pie."],
                 "En diciembre de 1982, el gobierno de Felipe González la abrió para la gente a pie.", title("La puerta se abre por fin", "Fuentes: El Debate · El Faro de Ceuta", "DIC 1982")),
               L("Los coches tuvieron que esperar a mil novecientos ochenta y cinco.", ["coches", "1985."], "Los coches tuvieron que esperar a 1985.")],
              [who("felipe_gonzalez", at("abr1", "Felipe"), "Felipe González", "Presidente en 1982", "der", "explica")]),
        story("hoy", "Gibraltar", [-5.35, 36.22, 7500], ["es"], [pin(GIB, "GIBRALTAR")],
              [sc("verja", "Julio de 2026", fase="fuera")],
              [L("Y en julio de dos mil veintiséis, la verja cayó. Ahora se cruza sin enseñar el pasaporte.", ["2026,", "cayó.", "sin", "pasaporte."], "Y en julio de 2026, la verja cayó. Ahora se cruza sin enseñar el pasaporte.",
                 title("Adiós a la verja", "Fuentes: Canal Sur · El Debate", "15 JUL 2026"))]),
        story("q", "Gibraltar", [-5.3, 36.6, 3400], ["es"], [pin(GIB, "GIBRALTAR")],
              [sc("verja", "La verja de Gibraltar", fase="fuera")],
              [L("¿Conoces a alguien que lo vivió? Te leo en comentarios.", ["alguien", "vivió?", "comentarios."], card=title("¿Lo vivió alguien de tu familia?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🚪 Franco cerró la verja de Gibraltar en 1969 y hubo familias que pasaron años hablándose a gritos.\n\n• Más de 5.000 españoles perdieron su trabajo\n• Siguió cerrada 7 años después de la muerte de Franco\n• 1982: se abre para la gente a pie\n• 1985: se abre para los coches\n• Julio de 2026: la verja cae\n\n¿Conoces a alguien que lo vivió? 👇\n\nFuentes: El Faro de Ceuta, El Debate, EFE, Canal Sur. Caricaturas y animaciones: G24.\n#gibraltar #franco #lalinea #historia #españa #g24",
}
