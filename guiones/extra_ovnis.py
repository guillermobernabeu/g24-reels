# «Los ovnis eran secreto de Estado con Franco»
# Fuentes (26-12-2026, por el buscador): Diario de Avisos, El Debate, RT, Diari de Tarragona, escepticos.es
#  1968, avistamientos (14-3-1968, Canarias) investigados por el Ejército del Aire y clasificados; septiembre de 1992, primer expediente desclasificado; unos 80 informes y 1.900 páginas, casos de 1962 a 1995; en internet desde 2016; ninguno prueba extraterrestres
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD, CAN = [-3.7, 40.42], [-15.5, 28.1]
F = "franco_mayor"
GUION = {
    "name": "extra_ovnis",
    "cover_text": ["ESPAÑA, 1968", "OVNIS EN SECRETO", "LO INVESTIGÓ EL EJÉRCITO"],
    "cover_cast": [{"who": F, "x": 540, "gest": "duda"}],
    "hook": {"cam": [-5, 38, 1900], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "MADRID", 0.3)],
             "media": [sc("ovni", "España, años 60", avion=1)],
             "lines": [L("En la España de Franco, los ovnis eran secreto oficial. Lo llevaba el ejército.", ["Franco,", "ovnis", "secreto", "ejército."])]},
    "stories": [
        story("ver", "España", [-8, 35, 2000], ["es"], [pin(MAD, "MADRID"), pin(CAN, "CANARIAS", 0.4)],
              [sc("ovni", "Marzo de 1968", text="Avisos por toda España"), sc("ovni", "Todo, a una carpeta", at("ver2"), carpeta="RESERVADO")],
              [L("En mil novecientos sesenta y ocho hubo una oleada de avisos. Gente que veía luces raras en el cielo.", ["1968", "avisos.", "luces", "cielo."], "En 1968 hubo una oleada de avisos. Gente que veía luces raras en el cielo.", card=title("Luces en el cielo", "Fuente: Diario de Avisos", "1968")),
               L("El Ejército del Aire lo investigaba. Y luego lo guardaba bajo llave.", ["Ejército", "Aire", "investigaba.", "llave."])]),
        story("abr", "España", [-5, 38, 2300], ["es"], [pin(MAD, "MADRID")],
              [sc("ovni", "Septiembre de 1992", carpeta="PÚBLICO"), sc("lista", "Lo que hay dentro", at("abr2"), who="conductora", titulo="LOS PAPELES", filas=[["80 casos", .4], ["1.900 páginas", 1.2], ["Marcianos: 0", 2.6]])],
              [L("Los papeles empezaron a salir en mil novecientos noventa y dos. Hoy los puedes leer en internet.", ["papeles", "1992.", "leer", "internet."], "Los papeles empezaron a salir en 1992. Hoy los puedes leer en internet.", card=title("Ya no es secreto", "Fuente: El Debate", "DESDE 1992")),
               L("Son unos ochenta casos y mil novecientas páginas. ¿Y marcianos? Ninguno.", ["80", "casos", "1.900", "páginas.", "Ninguno."], "Son unos 80 casos y 1.900 páginas. ¿Y marcianos? Ninguno.")]),
        story("q", "España", [-5, 38, 1900], ["es"], [pin(MAD, "ESPAÑA")],
              [sc("ovni", "¿Tú has visto algo?")],
              [L("¿Tú has visto alguno? Te leo en comentarios.", ["visto", "alguno?", "comentarios."], card=title("¿Tú has visto alguno?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🛸 En la España de Franco, los ovnis eran secreto oficial. Lo llevaba el ejército.\n\n• El Ejército del Aire investigaba los avisos y los clasificaba como materia reservada. Uno de los casos conocidos es de marzo de 1968, en Canarias\n• En septiembre de 1992 se desclasificó el primer expediente\n• Hoy se pueden consultar en internet unos 80 expedientes, cerca de 1.900 páginas, en la web del Ministerio de Defensa\n• Ninguno demuestra que hubiera extraterrestres\n\n¿Tú has visto algo raro? 👇\n\nFuentes: Diario de Avisos, El Debate, Diari de Tarragona. Caricaturas y animaciones: G24.\n#ovnis #franco #historiadeespaña #misterio #g24",
}
