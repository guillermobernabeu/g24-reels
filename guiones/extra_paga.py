# «De dónde viene la paga extra»
# Fuentes (26-12-2026, por el buscador): Maldita.es, BOE, Real Academia de la Historia, The Local
#  Navidad: orden publicada en el BOE del 9-12-1945, una semana de sueldo; julio: orden del 15-7-1947, «gratificación de 18 de julio», una semana; Girón de Velasco, ministro de Trabajo 1941-1957; Estatuto de los Trabajadores de 1980: dos al año
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD = [-3.7, 40.4]
G, F = "giron_velasco", "franco_1940"
GUION = {
    "name": "extra_paga",
    "cover_text": ["TU PAGA EXTRA", "DE JULIO", "¿DE DÓNDE VIENE?"],
    "cover_cast": [{"who": F, "x": 540, "gest": "explica"}],
    "hook": {"cam": [-3.7, 40, 2000], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "MADRID", 0.3)],
             "media": [sc("sobre78", "El sobre de julio", extra=1, mes="JULIO")],
             "lines": [L("Tu paga extra de julio nació para celebrar el golpe de Franco.", ["paga", "extra", "julio", "golpe", "Franco."])]},
    "stories": [
        story("que", "España", [-3.7, 40, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("sobre78", "Julio de 1947", extra=1, mes="18 DE JULIO")],
              [L("En mil novecientos cuarenta y siete la llamaron paga del dieciocho de julio. Era la fecha del golpe de mil novecientos treinta y seis.", ["1947", "18", "julio.", "golpe", "1936."], "En 1947 la llamaron paga del 18 de julio. Era la fecha del golpe de 1936.", card=title("Paga del 18 de julio", "Fuente: Maldita.es", "1947"))]),
        story("cua", "España", [-3.7, 40, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("atril", "Girón, ministro de Trabajo", who=G, fondo="es"), sc("lista", "Poca cosa", at("cua2"), who=G, titulo="LAS EXTRAS", filas=[["Navidad: 1 semana", .3], ["Julio: 1 semana", 1.1]])],
              [L("La firmó el ministro Girón. La de Navidad había llegado un poco antes.", ["ministro", "Girón.", "Navidad", "antes."], card=title("Lo firmó Girón", "Fuentes: BOE · RAH", "MINISTERIO DE TRABAJO")),
               L("Pero no era un mes de sueldo. Era solo una semana.", ["mes", "sueldo.", "semana."])]),
        story("dem", "España", [-3.7, 40, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("linea78", "Cómo ha cambiado", hitos=[[1945, "Extra de|Navidad", .3], [1947, "Extra de|julio", 1.0], [1980, "Dos al año,|por ley", 2.0]], marca=2)],
              [L("Con la democracia cambió el nombre y se quedó en la ley. Desde mil novecientos ochenta, dos pagas extra al año.", ["democracia", "ley.", "1980,", "dos", "año."], "Con la democracia cambió el nombre y se quedó en la ley. Desde 1980, dos pagas extra al año.", card=title("Dos al año, por ley", "Fuente: The Local", "ESTATUTO DE LOS TRABAJADORES"))]),
        story("q", "España", [-3.7, 40, 2200], ["es"], [pin(MAD, "MADRID")],
              [sc("sobre78", "¿Juntas o aparte?", extra=1, mes="JULIO")],
              [L("¿Tú la prefieres aparte, o repartida en doce meses? Te leo en comentarios.", ["aparte,", "doce", "meses?", "comentarios."], card=title("¿Aparte o repartida?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "💶 Tu paga extra de julio nació para celebrar el golpe de Franco.\n\n• Una orden de julio de 1947 creó la «gratificación de 18 de julio», la fecha del golpe de 1936\n• Era el equivalente a una semana de sueldo\n• La de Navidad se generalizó un poco antes, con una orden publicada en diciembre de 1945\n• El ministro de Trabajo era José Antonio Girón de Velasco\n• El Estatuto de los Trabajadores de 1980 fijó dos pagas extra al año\n\n¿Aparte o repartida en doce meses? 👇\n\nFuentes: Maldita.es, BOE, The Local. Caricaturas y animaciones: G24.\n#pagaextra #trabajo #franco #historiadeespaña #g24",
}
