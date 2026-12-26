# «El día en que solo se podía comer un plato»
# Fuentes (26-12-2026, por el buscador): Colecciones Militares (orden de 30-10-1936), Wikipedia (Menú del día / Combination meal)
#  Zona sublevada; modelo: el Eintopf alemán; días 1 y 15 de cada mes; desde agosto de 1937, todos los viernes; trampa de los restaurantes caros
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

BU = [-3.7, 42.34]
F = "franco_1940"
GUION = {
    "name": "extra_platounico",
    "cover_text": ["ESPAÑA, 1936", "UN SOLO PLATO", "POR ORDEN DE FRANCO"],
    "cover_cast": [{"who": F, "x": 540, "gest": "explica"}],
    "hook": {"cam": [-3.7, 40, 2100], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(BU, "BURGOS", 0.3)],
             "media": [sc("plato92", "Un plato y ya")],
             "lines": [L("Con Franco hubo días en los que solo podías comer un plato. Por orden del Gobierno.", ["Franco", "días", "un", "plato.", "orden"])]},
    "stories": [
        story("que", "España", [-3.7, 40, 2300], ["es"], [pin(BU, "BURGOS")],
              [sc("lista", "El plato único", who=F, titulo="LA NORMA", filas=[["El 1 y el 15", 1.6], ["Luego, los viernes", 3.6]])],
              [L("Era el Día del Plato Único. Empezó en plena guerra, dos veces al mes. Y luego fue cada viernes.", ["Plato", "Único.", "guerra,", "dos", "viernes."], card=title("El Día del Plato Único", "Fuente: orden de octubre de 1936", "ZONA DE FRANCO"))]),
        story("din", "España", [-3.7, 42, 1700], ["es", "de"], [pin(BU, "BURGOS"), pin([13.4, 52.5], "BERLÍN", 2.6)],
              [sc("plato92", "Lo que no te comías", text="Para la beneficencia")],
              [L("Lo que te ahorrabas era para la beneficencia. La idea la copiaron de la Alemania nazi.", ["ahorrabas", "beneficencia.", "copiaron", "Alemania"], card=title("Una idea alemana", "Fuente: Colecciones Militares", "EL EINTOPF"))]),
        story("tra", "España", [-3.7, 40, 2300], ["es"], [pin(BU, "BURGOS")],
              [sc("plato92", "La trampa", trampa=True, text="Un plato, sí")],
              [L("Pero en los restaurantes caros había truco. Ponían un solo plato, sí. Hasta arriba, y con marisco.", ["caros", "truco.", "solo", "arriba,", "marisco."], card=title("Un plato… y qué plato", "Fuente: Wikipedia", "HECHA LA LEY"))]),
        story("q", "España", [-3.7, 40, 2100], ["es"], [pin(BU, "BURGOS")],
              [sc("plato92", "¿Cuál pedirías?")],
              [L("Si solo pudieras comer uno, ¿cuál sería? Te leo en comentarios.", ["uno,", "cuál", "comentarios."], card=title("¿Cuál sería el tuyo?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🍽️ Con Franco hubo días en los que solo podías comer un plato. Por orden del Gobierno.\n\n• El Día del Plato Único se creó en la zona sublevada por una orden de octubre de 1936\n• Primero fue los días 1 y 15 de cada mes. Desde agosto de 1937, todos los viernes\n• Lo recaudado iba a un fondo de beneficencia. El modelo era el Eintopf de la Alemania nazi\n• Los restaurantes caros lo esquivaban con raciones enormes y marisco\n\n¿Cuál sería tu plato? 👇\n\nFuentes: Colecciones Militares, Wikipedia. Caricaturas y animaciones: G24.\n#franco #historiadeespaña #guerracivil #comida #g24",
}
