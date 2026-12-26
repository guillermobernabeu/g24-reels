# «El campo de golf que está en dos países»
# Fuentes (26-12-2026, por el buscador): haparandatornio.com (Green Zone Golf), GolfPass, Visit Finland
#  18 hoyos; web oficial: 11 en Suecia y 7 en Finlandia; Finlandia va una hora por delante; sol de medianoche en verano
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

TOR = [24.15, 65.85]
C = "conductora"
GUION = {
    "name": "extra_golf",
    "cover_text": ["SUECIA Y FINLANDIA", "UN GOLPE DE GOLF", "QUE DURA UNA HORA"],
    "cover_cast": [{"who": C, "x": 540, "gest": "brazos"}],
    "hook": {"cam": [20, 62, 1500], "drift": [0, 0, 1.12], "countries": ["se", "fi"], "pins": [pin(TOR, "TORNIO", 0.3)],
             "media": [sc("golf61", "Un hoyo, dos países")],
             "lines": [L("Le das a la bola en un país. Y cae en otro, una hora más tarde.", ["bola", "país.", "otro,", "hora", "tarde."])]},
    "stories": [
        story("que", "Finlandia", [20, 62, 1600], ["se", "fi"], [pin(TOR, "TORNIO")],
              [sc("golf61", "El campo de Tornio", text="La frontera es el río")],
              [L("Es un campo de golf entre Suecia y Finlandia. La frontera pasa por medio.", ["golf", "Suecia", "Finlandia.", "frontera"], card=title("Golf con frontera", "Fuente: haparandatornio.com", "TORNIO Y HAPARANDA"))]),
        story("hoy", "Suecia", [20, 62, 1600], ["se", "fi"], [pin(TOR, "TORNIO")],
              [sc("lista", "El recorrido", who=C, titulo="18 HOYOS", filas=[["11 en Suecia", .6], ["7 en Finlandia", 2.0]]), sc("golf61", "Una hora de diferencia", at("hoy2"))],
              [L("Once hoyos están en Suecia, y siete en Finlandia.", ["Once", "Suecia,", "siete", "Finlandia."], card=title("Once y siete", "Fuente: haparandatornio.com", "18 HOYOS")),
               L("Como en Finlandia es una hora más, das el golpe a las doce, y la bola cae a la una.", ["hora", "golpe", "doce,", "una."])]),
        story("sol", "Finlandia", [20, 62, 1600], ["se", "fi"], [pin(TOR, "TORNIO")],
              [sc("golf61", "En verano", text="De día, también a medianoche")],
              [L("Y en verano allí casi no se hace de noche. Puedes jugar a las tres de la mañana.", ["verano", "noche.", "tres", "mañana."], card=title("Golf de madrugada", "Fuente: GolfPass", "SOL DE MEDIANOCHE"))]),
        story("q", "Finlandia", [20, 62, 1500], ["se", "fi"], [pin(TOR, "TORNIO")],
              [sc("golf61", "¿Jugarías aquí?")],
              [L("¿Con quién irías a jugar? Te leo en comentarios.", ["quién", "jugar?", "comentarios."], card=title("¿Con quién irías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "⛳ Le das a la bola en un país. Y cae en otro, una hora más tarde.\n\n• El campo de golf de Tornio y Haparanda está en Finlandia y en Suecia a la vez\n• De sus 18 hoyos, 11 están en Suecia y 7 en Finlandia, según el propio campo\n• En Finlandia es una hora más que en Suecia, así que la bola «tarda» una hora en caer\n• En verano se puede jugar de madrugada, porque casi no se hace de noche\n\n¿Con quién irías? 👇\n\nFuentes: haparandatornio.com, GolfPass, Visit Finland. Animaciones: G24.\n#golf #fronteras #finlandia #suecia #g24",
}
