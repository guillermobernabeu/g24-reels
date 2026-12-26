# «De dónde viene la paga extra de Navidad»
# Fuentes (26-12-2026, por el buscador): BOE, RTVC, INESEM, The Local
#  24-12-1944: orden para industrias sin reglamentar, una semana de sueldo por Navidad; orden de 6-12-1945 (BOE del 9): para todos y para siempre; después llegó la de julio (la cuenta el vídeo 214); Estatuto de los Trabajadores de 1980: dos al año; contexto: sueldos hundidos en la posguerra
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD = [-3.7, 40.4]
G, J = "giron_velasco", "joven_50"
GUION = {
    "name": "extra_paga",
    "cover_text": ["TU PAGA EXTRA", "DE NAVIDAD", "NACIÓ EN PLENO HAMBRE"],
    "cover_cast": [{"who": J, "x": 540, "gest": "brazos"}],
    "hook": {"cam": [-3.7, 40, 2000], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "MADRID", 0.3)],
             "media": [sc("sobre78", "El sobre de Navidad", extra=1, mes="NAVIDAD")],
             "lines": [L("La paga extra de Navidad nació en plena posguerra. Y era una miseria.", ["paga", "Navidad", "posguerra.", "miseria."])]},
    "stories": [
        story("que", "España", [-3.7, 40, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("pergamino", "24 de diciembre de 1944", titulo="PAGA DE NAVIDAD", sub="Una semana de sueldo", flags=["es"], sello="SOLO ALGUNOS", sello_t=2.4)],
              [L("Salió el veinticuatro de diciembre de mil novecientos cuarenta y cuatro. El mismo día de Nochebuena, y solo para algunos.", ["24", "diciembre", "1944.", "Nochebuena,", "algunos."], "Salió el 24 de diciembre de 1944. El mismo día de Nochebuena, y solo para algunos.", card=title("En Nochebuena", "Fuentes: BOE · RTVC", "1944"))]),
        story("cua", "España", [-3.7, 40, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("sobre78", "Una semana de sueldo", extra=1, mes="1 SEMANA"), sc("atril", "Girón, ministro de Trabajo", at("cua2"), who=G, fondo="es")],
              [L("Los sueldos no daban para comer. Así que les dieron una semana más. No un mes: una semana.", ["sueldos", "comer.", "semana", "más.", "mes:"], card=title("Una semana de sueldo", "Fuente: INESEM", "POSGUERRA")),
               L("Al año siguiente ya fue para todos, y para siempre.", ["año", "todos,", "siempre."])]),
        story("dem", "España", [-3.7, 40, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("linea78", "Cómo ha cambiado", hitos=[[1944, "Solo|algunos", .2], [1945, "Para|todos", .8], [1980, "Dos al año,|por ley", 1.6]], marca=2)],
              [L("Las dos pagas al año, por ley, son de mil novecientos ochenta. Ya con la democracia.", ["dos", "pagas", "ley,", "1980.", "democracia."], "Las dos pagas al año, por ley, son de 1980. Ya con la democracia.", card=title("Dos al año, por ley", "Fuente: The Local", "ESTATUTO DE LOS TRABAJADORES"))]),
        story("q", "España", [-3.7, 40, 2200], ["es"], [pin(MAD, "MADRID")],
              [sc("sobre78", "¿Juntas o aparte?", extra=1, mes="NAVIDAD")],
              [L("¿Tú la prefieres aparte, o repartida en doce meses? Te leo en comentarios.", ["aparte,", "doce", "meses?", "comentarios."], card=title("¿Aparte o repartida?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "💶 La paga extra de Navidad nació en plena posguerra. Y era una miseria.\n\n• La primera orden salió en el BOE el 24 de diciembre de 1944, y solo valía para algunas industrias\n• En diciembre de 1945 se extendió a todos\n• Era una semana de sueldo, no un mes\n• Las dos pagas al año, por ley, llegaron con el Estatuto de los Trabajadores de 1980\n\n¿La prefieres aparte o repartida en doce meses? 👇\n\nFuentes: BOE, RTVC, INESEM, The Local. Caricaturas y animaciones: G24.\n#pagaextra #navidad #historiadeespaña #trabajo #g24",
}
