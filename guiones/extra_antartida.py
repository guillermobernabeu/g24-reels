# «El primer bebé de la Antártida»: Emilio Palma, base Esperanza, 1978
# Fuentes (26-12-2026, por el buscador): Cancillería argentina, Guinness World Records, New Internationalist, Wikipedia
#  Nace el 7-1-1978; su madre, Silvia Morella, viaja embarazada de siete meses a finales de 1977; Chile responde con Juan Pablo Camacho, 21-11-1984, base Frei
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

BE = [-57.0, -63.4]
V, P = "jorge_videla", "augusto_pinochet"
GUION = {
    "name": "extra_antartida",
    "cover_text": ["ANTÁRTIDA, 1978", "UN BEBÉ PARA", "GANAR TERRITORIO"],
    "hook": {"cam": [-59, -56, 1150], "drift": [0, 0, 1.12], "countries": ["ar", "cl"], "pins": [pin(BE, "BASE ESPERANZA", 0.3)],
             "media": [sc("polo107", "7 de enero de 1978")],
             "lines": [L("Argentina mandó a una mujer embarazada a dar a luz a la Antártida.", ["Argentina", "embarazada", "luz", "Antártida."])]},
    "stories": [
        story("que", "Antártida", [-59, -57, 1250], ["ar"], [pin(BE, "BASE ESPERANZA")],
              [sc("polo107", "Base Esperanza", text="Emilio Palma")],
              [L("Allí nació Emilio Palma, en mil novecientos setenta y ocho. Es el primer bebé de la Antártida.", ["Emilio", "Palma,", "1978.", "primer"], "Allí nació Emilio Palma, en 1978. Es el primer bebé de la Antártida.", card=title("Emilio Palma", "Fuente: Guinness World Records", "BASE ESPERANZA, 1978"))]),
        story("por", "Argentina y Chile", [-62, -50, 950], ["ar", "cl"], [pin(BE, "BASE ESPERANZA")],
              [sc("duo", "La misma zona", a=V, b=P, na="Videla", nb="Pinochet")],
              [L("¿Y por qué tan lejos? Porque Argentina y Chile reclaman el mismo trozo de hielo.", ["lejos?", "Argentina", "Chile", "hielo."], card=title("Dos países, un mismo hielo", "Fuente: New Internationalist", "DOS DICTADURAS")),
               L("Un niño nacido allí servía para decir: esto es nuestro.", ["niño", "esto", "nuestro."])]),
        story("chi", "Chile", [-62, -52, 1000], ["cl"], [pin([-58.96, -62.2], "BASE FREI")],
              [sc("polo107", "La respuesta", flag="cl", text="Chile, 1984")],
              [L("Chile respondió con otro bebé, en mil novecientos ochenta y cuatro.", ["Chile", "otro", "bebé,", "1984."], "Chile respondió con otro bebé, en 1984.", card=title("Chile hizo lo mismo", "Fuente: Wikipedia", "BASE FREI, 1984"))]),
        story("fin", "Antártida", [-59, -56, 1150], ["ar", "cl"], [pin(BE, "BASE ESPERANZA")],
              [sc("lista", "¿Y quién ganó?", who="militar_dk", titulo="LA ANTÁRTIDA", filas=[["Tratado de 1959", .3], ["Nadie gana nada", 1.3], ["Todo congelado", 2.3]])],
              [L("No sirvió de nada: un tratado tiene congeladas todas las reclamaciones.", ["nada:", "tratado", "congeladas"], card=title("Nadie ganó territorio", "Fuente: Tratado Antártico", "TRATADO ANTÁRTICO, 1959"))]),
        story("q", "Antártida", [-59, -56, 1100], ["ar", "cl"], [pin(BE, "BASE ESPERANZA")],
              [sc("polo107", "¿Nacer aquí?")],
              [L("¿Tú habrías ido? Te leo en comentarios.", ["ido?", "comentarios."], card=title("¿Tú habrías ido?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🐧 Argentina mandó a una mujer embarazada a dar a luz a la Antártida.\n\n• Emilio Palma nació el 7 de enero de 1978 en la base argentina Esperanza. Es la primera persona nacida en la Antártida de la que hay constancia\n• Su madre, Silvia Morella, viajó allí embarazada de siete meses. Su padre mandaba el destacamento militar\n• Argentina y Chile reclaman zonas que se solapan. Chile respondió en 1984 con Juan Pablo Camacho, nacido en la base Frei\n• El Tratado Antártico, firmado en 1959, mantiene congeladas las reclamaciones\n\n¿Tú habrías ido? 👇\n\nFuentes: Guinness World Records, Cancillería argentina, New Internationalist, Wikipedia. Caricaturas y animaciones: G24.\n#antartida #argentina #chile #fronteras #curiosidades #g24",
}
