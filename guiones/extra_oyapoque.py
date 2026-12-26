# «La frontera más larga de Francia está en Brasil»
# Fuentes (26-12-2026, por el buscador): Billiken, Wikipedia, Senado de Francia
#  Guayana Francesa: 730 km de frontera con Brasil, más que con España o Bélgica (unos 620-650 km); usa el euro; puente del Oyapock terminado en 2011 y abierto en marzo de 2017
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

GUY, PTE, PAR = [-52.8, 4.4], [-51.80, 3.86], [2.35, 48.85]
C = "conductora"
GUION = {
    "name": "extra_oyapoque",
    "cover_text": ["GUAYANA FRANCESA", "FRANCIA LIMITA", "CON BRASIL"],
    "cover_cast": [{"who": C, "x": 540, "gest": "brazos"}],
    "hook": {"cam": [-55, -2, 700], "drift": [0, 0, 1.15], "countries": ["br", "fr"], "pins": [pin(GUY, "GUAYANA FRANCESA", 0.3)],
             "media": [sc("oyapoque", "Francia y Brasil")],
             "lines": [L("La frontera más larga de Francia no es con España. Es con Brasil.", ["frontera", "Francia", "España.", "Brasil."])]},
    "stories": [
        story("guy", "Guayana Francesa", [-56, -2, 1000], ["br", "fr"], [pin(GUY, "GUAYANA FRANCESA")],
              [sc("oyapoque", "El río Oyapoque", text="730 km de frontera"), sc("lista", "Francia, en Sudamérica", at("guy2"), who=C, titulo="ES FRANCIA", filas=[["Pagan en euros", .3], ["Votan en Francia", 1.1], ["Son de la UE", 1.9]])],
              [L("Francia tiene un trozo en Sudamérica: la Guayana Francesa. Setecientos treinta kilómetros de frontera.", ["Sudamérica:", "Guayana", "730", "kilómetros"], "Francia tiene un trozo en Sudamérica: la Guayana Francesa. 730 kilómetros de frontera.", card=title("Francia, en la selva", "Fuente: Billiken", "SUDAMÉRICA")),
               L("Allí pagan en euros. Es Unión Europea, en plena selva.", ["euros.", "Unión", "Europea,", "selva."])]),
        story("pte", "Brasil", [-56, -2, 1000], ["br", "fr"], [pin(PTE, "EL PUENTE")],
              [sc("oyapoque", "El puente, 2011", cerrado=True, text="Cerrado de 2011 a 2017")],
              [L("Para unirlos hicieron un puente. Lo acabaron en dos mil once, y no lo abrieron hasta dos mil diecisiete.", ["puente.", "2011,", "abrieron", "2017."], "Para unirlos hicieron un puente. Lo acabaron en 2011, y no lo abrieron hasta 2017.", card=title("Seis años cerrado", "Fuente: Senado francés", "2011 – 2017"))]),
        story("adu", "Brasil", [-56, -2, 1000], ["br", "fr"], [pin(PTE, "EL PUENTE")],
              [sc("oyapoque", "Marzo de 2017", coche=True, text="Abierto, por fin")],
              [L("Faltaba el puesto de control del lado de Brasil. Seis años con un puente que nadie podía cruzar.", ["control", "Brasil.", "Seis", "años", "nadie", "cruzar."], card=title("Faltaba la aduana", "Fuente: Wikipedia", "18 MARZO 2017"))]),
        story("q", "Guayana Francesa", [-55, -2, 800], ["br", "fr"], [pin(GUY, "GUAYANA FRANCESA")],
              [sc("oyapoque", "¿Lo sabías?")],
              [L("¿Sabías que Francia limita con Brasil? Te leo en comentarios.", ["Francia", "Brasil?", "comentarios."], card=title("¿Lo sabías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🌴 La frontera más larga de Francia no es con España. Es con Brasil.\n\n• La Guayana Francesa es territorio francés en Sudamérica, usa el euro y forma parte de la Unión Europea\n• Comparte unos 730 kilómetros de frontera con Brasil\n• El puente sobre el río Oyapoque se terminó en 2011, pero no se abrió hasta marzo de 2017 porque faltaban las instalaciones de control del lado brasileño\n\n¿Lo sabías? 👇\n\nFuentes: Billiken, Senado de Francia, Wikipedia. Animaciones: G24.\n#francia #brasil #guayanafrancesa #geografia #g24",
}
