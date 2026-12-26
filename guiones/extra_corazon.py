# «El yerno de Franco y el primer trasplante de corazón de España»
# Fuentes (26-12-2026, por el buscador): Cirugía Cardiovascular (Elsevier), Wikipedia (Martínez-Bordiú), ThinkSpain, Ministerio de Sanidad
#  18-9-1968, La Paz; el paciente vivió unas horas; primer trasplante del mundo en diciembre de 1967; primer éxito en España, mayo de 1984, Barcelona; más de 8.000 después
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD, BCN = [-3.7, 40.4], [2.17, 41.39]
M, F, D = "martinez_bordiu", "franco_mayor", "cirujana_84"
GUION = {
    "name": "extra_corazon",
    "cover_text": ["MADRID, 1968", "EL YERNO DE FRANCO", "CAMBIA UN CORAZÓN"],
    "cover_cast": [{"who": M, "x": 540, "gest": "explica"}],
    "hook": {"cam": [-3.7, 40, 2000], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "MADRID", 0.3)],
             "media": [sc("quirofano", "Hospital La Paz, Madrid", who=M)],
             "lines": [L("El primer trasplante de corazón de España lo hizo el yerno de Franco.", ["trasplante", "corazón", "España", "yerno", "Franco."])]},
    "stories": [
        story("que", "España", [-3.7, 40, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("duo", "Suegro y yerno", a=M, b=F, na="El yerno", nb="Franco"), sc("quirofano", "18 de septiembre de 1968", at("que2"), who=M)],
              [L("Era el marqués de Villaverde, casado con la única hija de Franco. Y cirujano.", ["marqués", "Villaverde,", "hija", "cirujano."], card=title("El marqués cirujano", "Fuente: Wikipedia", "MARTÍNEZ-BORDIÚ")),
               L("Lo intentó en mil novecientos sesenta y ocho, menos de un año después del primero del mundo.", ["1968,", "año", "primero", "mundo."], "Lo intentó en 1968, menos de un año después del primero del mundo.")]),
        story("pas", "España", [-3.7, 40, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("periodico", "Septiembre de 1968", titulo="PRIMER TRASPLANTE", tachar=0, sello="LA PAZ", sello_t=1)],
              [L("El paciente murió a las pocas horas. En aquellos años pasaba en casi todas partes.", ["paciente", "horas.", "años", "partes."], card=title("No salió bien", "Fuente: Cirugía Cardiovascular", "LOS PRIMEROS INTENTOS"))]),
        story("fin", "España", [-1, 40.5, 2800], ["es"], [pin(BCN, "BARCELONA")],
              [sc("quirofano", "Barcelona, 1984", who=D, text="El primero que salió bien"), sc("lista", "Hoy", at("fin2"), who=D, titulo="EN ESPAÑA", filas=[["Más de 8.000", .5], ["trasplantes de corazón", 1.3]])],
              [L("España esperó dieciséis años más. En mil novecientos ochenta y cuatro, en Barcelona, salió bien.", ["16", "años", "1984,", "Barcelona,", "bien."], "España esperó 16 años más. En 1984, en Barcelona, salió bien.", card=title("El primero con éxito", "Fuente: ThinkSpain", "BARCELONA, 1984")),
               L("Desde entonces se han hecho más de ocho mil.", ["8.000."], "Desde entonces se han hecho más de 8.000.")]),
        story("q", "España", [-3.7, 40, 2200], ["es"], [pin(MAD, "MADRID")],
              [sc("quirofano", "¿Eres donante?")],
              [L("¿Tú eres donante de órganos? Te leo en comentarios.", ["donante", "órganos?", "comentarios."], card=title("¿Eres donante?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🫀 El primer trasplante de corazón de España lo hizo el yerno de Franco.\n\n• Cristóbal Martínez-Bordiú, marqués de Villaverde, era cirujano y estaba casado con Carmen Franco\n• Operó el 18 de septiembre de 1968 en el hospital La Paz de Madrid. El paciente murió a las pocas horas, algo frecuente en los primeros trasplantes de todo el mundo\n• El primero que salió bien en España fue en Barcelona, en mayo de 1984\n• Desde entonces se han hecho más de 8.000\n\n¿Eres donante? 👇\n\nFuentes: revista Cirugía Cardiovascular, Ministerio de Sanidad, ThinkSpain, Wikipedia. Caricaturas y animaciones: G24.\n#trasplante #medicina #franco #historiadeespaña #g24",
}
