# «La isla española donde solo viven militares»: Alborán
# Fuentes (25-12-2026, por el buscador): Revista General de Marina (Armada), Revista Electrónica de Estudios Internacionales, El Independiente (5-4-2024), Wikipedia
#  unos 600 m de largo; de Almería; intentos de asentamiento de pescadores soviéticos en los sesenta y destacamento de Infantería de Marina; permanente desde 1997; unos once militares
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

ALB, ALM = [-3.03, 35.94], [-2.46, 36.84]
S_ = "soldado_es"
GUION = {
    "name": "extra_alboran",
    "cover_text": ["ALBORÁN", "LA ISLA ESPAÑOLA", "DONDE SOLO HAY MILITARES"],
    "cover_cast": [{"who": S_, "x": 540, "gest": "saluda"}],
    "hook": {"cam": [-3.4, 38, 2500], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(ALB, "ALBORÁN", 0.3)],
             "media": [sc("alboran", "Isla de Alborán", guardia=True)],
             "lines": [L("En esta isla española no hay vecinos. Solo viven unos militares.", ["isla", "española", "vecinos.", "militares."])]},
    "stories": [
        story("don", "Mar de Alborán", [-3.4, 37.9, 3300], ["es", "ma"], [pin(ALB, "ALBORÁN"), pin(ALM, "ALMERÍA", .5)],
              [sc("alboran", "Un trozo de Almería", text="600 metros de largo")],
              [L("Es Alborán, y está a medio camino entre Almería y Marruecos. Mide unos seiscientos metros.", ["Alborán,", "Almería", "Marruecos.", "600"], "Es Alborán, y está a medio camino entre Almería y Marruecos. Mide unos 600 metros.", card=title("Un trozo de Almería", "Fuente: Armada", "600 METROS"))]),
        story("sov", "Mar de Alborán", [-3.4, 37.9, 2900], ["es"], [pin(ALB, "ALBORÁN")],
              [sc("alboran", "Años sesenta", barco="su"), sc("atril", "Francisco Franco", at("sov2"), who="franco_mayor")],
              [L("En los años sesenta, unos pescadores soviéticos intentaron instalarse allí, más de una vez.", ["60,", "pescadores", "soviéticos", "instalarse"], "En los años 60, unos pescadores soviéticos intentaron instalarse allí, más de una vez.", card=title("Llegan los soviéticos", "Fuente: REEI", "AÑOS 60")),
               L("Y la España de Franco mandó soldados a vigilar la isla.", ["Franco", "soldados", "isla."])]),
        story("hoy", "Alborán", [-3.4, 37.9, 3200], ["es"], [pin(ALB, "ALBORÁN")],
              [sc("lista", "La vida en la isla", who=S_, titulo="ALBORÁN", filas=[["Un faro", .4], ["Un puerto", .9], ["Un cementerio", 1.4], ["Once militares", 2.6]])],
              [L("Hoy hay un faro, un puerto, un cementerio pequeño, y unos once militares, que se turnan.", ["faro,", "cementerio", "11", "turnan."], "Hoy hay un faro, un puerto, un cementerio pequeño, y unos 11 militares, que se turnan.", card=title("Un faro y once militares", "Fuente: El Independiente", "HOY"))]),
        story("q", "Alborán", [-3.4, 38, 2500], ["es"], [pin(ALB, "ALBORÁN")],
              [sc("alboran", "¿Aguantarías?", guardia=True)],
              [L("¿Aguantarías un mes allí? Te leo en comentarios.", ["mes", "allí?", "comentarios."], card=title("¿Aguantarías un mes?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🏝️ En esta isla española no hay vecinos. Solo viven unos militares.\n\n• Alborán es de Almería y mide unos 600 metros de largo\n• En los años 60, pescadores soviéticos intentaron instalarse allí, y España envió un destacamento\n• Hoy hay un faro, un puerto, un cementerio pequeño y unos once militares que se turnan\n\n¿Aguantarías un mes allí? 👇\n\nFuentes: Armada, REEI, El Independiente. Caricaturas y animaciones: G24.\n#alboran #almeria #islas #armada #g24",
}
