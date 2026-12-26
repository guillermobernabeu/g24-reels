# «La guerra de los stops»
# Fuentes (26-12-2026, por el buscador): Wikipedia (War of the stop signs), Revue Conflits
#  Llívia-Puigcerdà; camino libre por el tratado de 1866; stop en el cruce con la N20 en los setenta; los arrancaban de noche; Francia cede, puente a principios de los ochenta
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

LLI = [1.98, 42.46]
G, V = "gendarme_ma", "pescador"
GUION = {
    "name": "extra_stops",
    "cover_text": ["LLÍVIA, AÑOS 70", "UNA GUERRA", "CONTRA UN STOP"],
    "cover_cast": [{"who": V, "x": 540, "gest": "brazos"}],
    "hook": {"cam": [1, 43, 2000], "drift": [0, 0, 1.12], "countries": ["es", "fr"], "pins": [pin(LLI, "LLÍVIA", 0.3)],
             "media": [sc("stops69", "Cada noche", noche=1)],
             "lines": [L("Francia ponía un stop, y cada noche los vecinos de un pueblo español lo arrancaban.", ["Francia", "stop,", "noche", "español", "arrancaban."])]},
    "stories": [
        story("que", "España y Francia", [1, 43, 2400], ["es", "fr"], [pin(LLI, "LLÍVIA")],
              [sc("pergamino", "Un pueblo rodeado", titulo="CAMINO LIBRE", sub="Tratado de 1866", flags=["es", "fr"], sello="SIN PARAR", sello_t=2.2)],
              [L("Llívia es un pueblo español rodeado de Francia. Un tratado les daba una carretera libre hasta España.", ["Llívia", "rodeado", "tratado", "carretera", "libre"], card=title("Una carretera libre", "Fuente: Wikipedia", "TRATADO DE 1866"))]),
        story("sto", "España y Francia", [1, 43, 2400], ["es", "fr"], [pin(LLI, "LLÍVIA")],
              [sc("stops69", "Principios de los 70", text="Un cruce peligroso"), sc("stops69", "Por la noche", at("sto2"), noche=1)],
              [L("Pero se cruzaba con una carretera francesa, y Francia puso un stop.", ["cruzaba", "francesa,", "stop."], card=title("El stop francés", "Fuente: Revue Conflits", "AÑOS SETENTA")),
               L("Para los vecinos, libre es libre. Así que de noche, fuera el stop.", ["libre", "noche,", "fuera"])]),
        story("dia", "España y Francia", [1, 43, 2400], ["es", "fr"], [pin(LLI, "LLÍVIA")],
              [sc("lista", "Una y otra vez", who=V, titulo="CADA DÍA", filas=[["Francia lo pone", .3], ["Lo arrancan", 1.4], ["Y vuelta a empezar", 2.4]]), sc("stops69", "La solución", at("dia2"), puente=1, text="Un puente")],
              [L("Francia lo volvía a poner, y ellos lo volvían a quitar.", ["poner,", "quitar."], card=title("La guerra de los stops", "Fuente: Revue Conflits", "UNA Y OTRA VEZ")),
               L("Se arregló en los años ochenta, con un puente por encima.", ["ochenta,", "puente"])]),
        story("q", "España y Francia", [1, 43, 2000], ["es", "fr"], [pin(LLI, "LLÍVIA")],
              [sc("stops69", "¿Tenían razón?", who=V)],
              [L("¿Tenían razón los vecinos? Te leo en comentarios.", ["razón", "vecinos?", "comentarios."], card=title("¿Tenían razón?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🛑 Francia ponía un stop, y cada noche los vecinos de un pueblo español lo arrancaban.\n\n• Llívia (Girona) está rodeada de Francia desde 1660\n• Un tratado de 1866 garantizó un camino de libre circulación hasta Puigcerdà\n• En los años setenta Francia puso señales de stop en un cruce peligroso, y los vecinos las quitaban una y otra vez\n• El conflicto terminó en los ochenta, con un puente y un cambio de prioridad\n\n¿Tenían razón? 👇\n\nFuentes: Wikipedia, Revue Conflits. Caricaturas y animaciones: G24.\n#llivia #girona #francia #fronteras #g24",
}
