# «Los dos países más encerrados del mundo»
# Fuentes (26-12-2026, por el buscador): WorldAtlas, Guinness World Records, Billiken
#  Liechtenstein (Suiza, Austria) y Uzbekistán (Kazajistán, Kirguistán, Tayikistán, Afganistán, Turkmenistán): los dos únicos doblemente sin litoral
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

LIE, UZB = [9.52, 47.14], [69.24, 41.3]
C = "conductora"
GUION = {
    "name": "extra_encerrados",
    "cover_text": ["SOLO HAY DOS", "PAÍSES ENCERRADOS", "DOS VECES"],
    "cover_cast": [{"who": C, "x": 540, "gest": "duda"}],
    "hook": {"cam": [42, 45, 1000], "drift": [0, 0, 1.12], "countries": ["li", "uz"], "pins": [pin(LIE, "LIECHTENSTEIN", 0.3), pin(UZB, "UZBEKISTÁN", 0.6)],
             "media": [sc("muros62", "Doble encierro", flag="uz", nombre="UZBEKISTÁN", vecinos=["kz", "kg", "tj", "af", "tm"])],
             "lines": [L("Desde este país, para ver el mar, tienes que cruzar al menos otros dos.", ["mar,", "cruzar", "otros", "dos."])]},
    "stories": [
        story("que", "Uzbekistán", [62, 42, 1400], ["uz"], [pin(UZB, "UZBEKISTÁN")],
              [sc("muros62", "Uzbekistán", flag="uz", nombre="UZBEKISTÁN", vecinos=["kz", "kg", "tj", "af", "tm"], text="Cinco vecinos, ninguno con mar")],
              [L("Es Uzbekistán. No tiene costa. Y sus cinco vecinos, tampoco.", ["Uzbekistán.", "costa.", "cinco", "tampoco."], card=title("Cinco vecinos sin mar", "Fuente: WorldAtlas", "UZBEKISTÁN")),]),
        story("dos", "Liechtenstein", [10, 47, 2600], ["li", "ch", "at"], [pin(LIE, "LIECHTENSTEIN")],
              [sc("muros62", "Liechtenstein", flag="li", nombre="LIECHTENSTEIN", vecinos=["at", "ch"], text="Solo dos vecinos"), sc("lista", "Los sin mar", at("dos2"), who=C, titulo="PAÍSES SIN MAR", filas=[["Hay más de 40", .4], ["Doble encierro: 2", 1.6]])],
              [L("Solo hay otro igual en el mundo: Liechtenstein, metido entre Suiza y Austria.", ["otro", "igual", "Liechtenstein,", "Suiza", "Austria."], card=title("Entre Suiza y Austria", "Fuente: Guinness", "LIECHTENSTEIN")),
               L("Más de cuarenta países no tienen mar. Pero con doble encierro, solo estos dos.", ["cuarenta", "mar.", "doble", "encierro,", "dos."], "Más de 40 países no tienen mar. Pero con doble encierro, solo estos dos.")]),
        story("cur", "Uzbekistán", [42, 45, 1000], ["li", "uz"], [pin(LIE, "LIECHTENSTEIN"), pin(UZB, "UZBEKISTÁN")],
              [sc("muros62", "La diferencia", flag="li", nombre="LIECHTENSTEIN", vecinos=["at", "ch"], text="160 km²")],
              [L("Uno es más grande que Alemania. El otro lo cruzas andando en un día.", ["grande", "Alemania.", "andando", "día."], card=title("El grande y el enano", "Fuente: WorldAtlas", "MISMO PROBLEMA"))]),
        story("q", "Uzbekistán", [42, 45, 1000], ["li", "uz"], [pin(LIE, "LIECHTENSTEIN"), pin(UZB, "UZBEKISTÁN")],
              [sc("muros62", "¿Podrías?", flag="uz", nombre="UZBEKISTÁN", vecinos=["kz", "kg", "tj", "af", "tm"])],
              [L("¿Podrías vivir tan lejos del mar? Te leo en comentarios.", ["vivir", "mar?", "comentarios."], card=title("¿Podrías sin mar?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🌊 Desde este país, para ver el mar, tienes que cruzar al menos otros dos.\n\n• Uzbekistán no tiene costa, y ninguno de sus cinco vecinos tampoco\n• Solo hay otro caso igual: Liechtenstein, entre Suiza y Austria\n• Países sin mar hay más de 40. Con «doble encierro», solo dos\n\n¿Podrías vivir tan lejos del mar? 👇\n\nFuentes: WorldAtlas, Guinness World Records. Animaciones: G24.\n#uzbekistan #liechtenstein #geografia #mapas #g24",
}
