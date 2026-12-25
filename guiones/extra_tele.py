# «El primer día de la tele en España»: TVE, 28 de octubre de 1956
# Fuentes (25-12-2026, por el buscador): FormulaTV, Onda Vasca, elDiario.es (Vertele), Universidad Carlos III
#  chalé del Paseo de la Habana; unos 600 televisores, todos en Madrid; aparato entre 24.000 y 32.000 pesetas; discurso del ministro Arias-Salgado, NO-DO, bailes de la Sección Femenina
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD = [-3.7, 40.42]
C = "conductora"
GUION = {
    "name": "extra_tele",
    "cover_text": ["ESPAÑA, 1956", "EL PRIMER DÍA", "DE LA TELE"],
    "cover_cast": [{"who": C, "x": 540, "gest": "brazos"}],
    "hook": {"cam": [-3.4, 39.8, 2400], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "MADRID", 0.3)],
             "media": [sc("tele", "La primera emisión", who=C)],
             "lines": [L("El primer día que hubo tele en España, solo la pudieron ver seiscientos televisores.", ["tele", "España,", "600"], "El primer día que hubo tele en España, solo la pudieron ver 600 televisores.")]},
    "stories": [
        story("dia", "Madrid", [-3.4, 39.6, 3000], ["es"], [pin(MAD, "MADRID")],
              [sc("tele", "28 de octubre de 1956", text="Empieza TVE"), sc("lista", "Quién la veía", at("dia2"), who="chulapo", titulo="PRIMER DÍA", filas=[["600 televisores", .5], ["Todos en Madrid", 1.5]])],
              [L("Fue el veintiocho de octubre de mil novecientos cincuenta y seis, desde un chalé de Madrid.", ["28", "octubre", "1956,", "chalé"], "Fue el 28 de octubre de 1956, desde un chalé de Madrid.", card=title("La tele, desde un chalé", "Fuente: FormulaTV", "28 OCT 1956")),
               L("La señal no salía de la ciudad. El resto de España, ni se enteró.", ["señal", "ciudad.", "España,"], card=title("Solo se veía en Madrid", "Fuente: Onda Vasca", "1956"))]),
        story("pro", "Madrid", [-3.4, 39.6, 2800], ["es"], [pin(MAD, "MADRID")],
              [sc("lista", "La programación", who="directivo_tv", titulo="HOY EN LA TELE", filas=[["Discurso", .6], ["NO-DO", 1.4], ["Bailes regionales", 2.2]])],
              [L("¿Y qué echaron? El discurso de un ministro, noticias del régimen y bailes regionales.", ["discurso", "ministro,", "régimen", "bailes"], card=title("Discurso, NO-DO y bailes", "Fuente: Universidad Carlos III", "LA PARRILLA"))]),
        story("pre", "España", [-3, 39.8, 2700], ["es"], [pin(MAD, "MADRID")],
              [sc("nomina", "El precio", who=C, titulo="TELEVISOR", antes="Desde", de=24000, a=32000, unit="ptas", nota="Impuesto de lujo incluido", bueno=False), sc("tele", "En casa del vecino", at("pre2"), who="chulapo", text="Todos a verla")],
              [L("Un televisor costaba hasta treinta y dos mil pesetas. Pagaba hasta impuesto de lujo.", ["32.000", "pesetas.", "lujo."], "Un televisor costaba hasta 32.000 pesetas. Pagaba hasta impuesto de lujo.", card=title("La tele era un lujo", "Fuente: Universidad Carlos III", "1956")),
               L("Más que un coche Biscúter, que costaba unas veinticinco mil.", ["Biscúter,", "25.000."], "Más que un coche Biscúter, que costaba unas 25.000.", card=title("Más cara que un coche", "Fuentes: UC3M · El Debate", "32.000 PTAS"))]),
        story("q", "España", [-3.4, 39.8, 2400], ["es"], [pin(MAD, "MADRID")],
              [sc("tele", "¿Y en tu casa?")],
              [L("¿Cuándo llegó la primera tele a tu casa? Te leo en comentarios.", ["primera", "tele", "comentarios."], card=title("¿Cuándo llegó a tu casa?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "📺 El primer día que hubo tele en España, solo la pudieron ver unos 600 televisores.\n\n• Fue el 28 de octubre de 1956, desde un chalé de Madrid, y la señal no salía de la ciudad\n• Echaron el discurso de un ministro, el NO-DO y bailes regionales\n• Un televisor costaba hasta 32.000 pesetas, impuesto de lujo incluido\n\n¿Cuándo llegó la primera tele a tu casa? 👇\n\nFuentes: FormulaTV, Onda Vasca, Universidad Carlos III. Animaciones: G24.\n#television #tve #historiadeespaña #años50 #g24",
}
