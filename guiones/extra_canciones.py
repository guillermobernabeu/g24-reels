# «4.343 canciones prohibidas en la radio»
# Fuentes (26-12-2026, por el buscador): Dialnet (reseña del libro de X. Valiño), El País, La Voz de Galicia, Público
#  Xavier Valiño, «Veneno en dosis camufladas»: 4.343 canciones no radiables, 564 amnistiadas; Sticky Fingers (1971) no salió con su portada; ley de prensa de 1966
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD = [-3.7, 40.4]
C, J = "censor", "archivero"
GUION = {
    "name": "extra_canciones",
    "cover_text": ["LA ESPAÑA DE FRANCO", "4.343 CANCIONES", "PROHIBIDAS EN LA RADIO"],
    "cover_cast": [{"who": C, "x": 540, "gest": "senala"}],
    "hook": {"cam": [-3.7, 40, 2000], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "MADRID", 0.3)],
             "media": [sc("disco71", "Censurado", nombre="POP", sello="NO RADIABLE", sello_t=1.6)],
             "lines": [L("Con Franco, más de cuatro mil canciones no podían sonar en la radio.", ["Franco,", "cuatro", "mil", "canciones", "radio."], "Con Franco, más de 4.000 canciones no podían sonar en la radio.")]},
    "stories": [
        story("que", "España", [-3.7, 40, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("atril", "El censor", who=C, fondo="es"), sc("lista", "¿Qué buscaba?", at("que2"), who=C, titulo="NO SE TOCA", filas=[["Nada de sexo", .3], ["Nada de política", 1.0], ["Ni la Iglesia", 1.8]])],
              [L("Un censor escuchaba los discos y leía las letras, una por una.", ["censor", "discos", "letras,"], card=title("El oído del censor", "Fuente: Público", "NO RADIABLE")),
               L("Si hablaban de sexo, de política o de la Iglesia, fuera.", ["sexo,", "política", "Iglesia,", "fuera."])]),
        story("por", "España", [-3.7, 40, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("disco71", "Rolling Stones, 1971", nombre="ROCK", sello="FUERA", sello_t=1.6, text="También las portadas")],
              [L("También miraban las portadas. La de la cremallera de los Rolling Stones, por ejemplo, no pasó.", ["portadas.", "cremallera", "Rolling", "Stones,"], card=title("Una cremallera peligrosa", "Fuente: El País", "«STICKY FINGERS», 1971"))]),
        story("num", "España", [-3.7, 40, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("lista", "Lo contó un investigador", who=J, titulo="LAS CUENTAS", filas=[["Vetadas: 4.343", .4], ["Perdonadas: 564", 2.0]])],
              [L("Un investigador las contó: cuatro mil trescientas cuarenta y tres. Algunas las perdonaron después.", ["investigador", "contó:", "4.343.", "perdonaron"], "Un investigador las contó: 4.343. Algunas las perdonaron después.", card=title("Una a una", "Fuente: Xavier Valiño", "4.343"))]),
        story("q", "España", [-3.7, 40, 2200], ["es"], [pin(MAD, "MADRID")],
              [sc("disco71", "¿Qué canción sería?", nombre="¿?", sello="¿PROHIBIDA?", sello_t=.8)],
              [L("¿Qué canción de hoy no habría pasado? Te leo en comentarios.", ["canción", "pasado?", "comentarios."], card=title("¿Cuál prohibirían?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🎵 Con Franco, más de 4.000 canciones no podían sonar en la radio.\n\n• La censura revisaba discos, letras y portadas\n• El investigador Xavier Valiño contó 4.343 canciones declaradas «no radiables»; 564 fueron perdonadas después\n• La portada original de «Sticky Fingers», de los Rolling Stones (1971), no se publicó en España\n\n¿Qué canción de hoy no habría pasado? 👇\n\nFuentes: Xavier Valiño («Veneno en dosis camufladas»), El País, Público. Caricaturas y animaciones: G24.\n#musica #censura #franco #historiadeespaña #g24",
}
