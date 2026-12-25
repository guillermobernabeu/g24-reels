# «El árbol que casi empieza una guerra»: Panmunjom, agosto de 1976
# Fuentes (25-12-2026, por el buscador): Wikipedia, Ford Library Museum, Fox News, Neatorama
#  18-8-1976: mueren dos oficiales de EE. UU.; 21-8: operación Paul Bunyan, menos de una hora, sin un disparo; el álamo tapaba la vista entre dos puestos del mando de la ONU
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

PAN = [126.68, 37.96]
GUION = {
    "name": "extra_arbol",
    "cover_text": ["COREA, 1976", "CASI UNA GUERRA", "POR UN ÁRBOL"],
    "cover_cast": [{"who": "soldado_azul", "x": 540, "gest": "duda"}],
    "hook": {"cam": [126, 37.2, 2600], "drift": [0, 0, 1.12], "countries": ["kr", "kp"], "pins": [pin(PAN, "PANMUNJOM", 0.3)],
             "media": [sc("fuerza", "Corea, agosto de 1976")],
             "lines": [L("Para cortar este árbol, Estados Unidos mandó helicópteros y bombarderos.", ["árbol,", "helicópteros", "bombarderos."])]},
    "stories": [
        story("arb", "Corea", [126, 37.2, 3200], ["kr", "kp"], [pin(PAN, "PANMUNJOM")],
              [sc("arbol", "La frontera de las dos Coreas", text="Dos puestos que no se veían")],
              [L("Estaba en la frontera de las dos Coreas, y tapaba la vista entre dos puestos de vigilancia.", ["frontera", "Coreas,", "tapaba", "vigilancia."], "Estaba en la frontera de las 2 Coreas, y tapaba la vista entre 2 puestos de vigilancia.", card=title("Un árbol en medio", "Fuente: Wikipedia", "AGOSTO 1976")),
               L("Así que un grupo fue a podarlo.", ["grupo", "podarlo."])]),
        story("ata", "Corea", [126, 37.2, 3400], ["kr", "kp"], [pin(PAN, "PANMUNJOM")],
              [sc("periodico", "18 de agosto de 1976", titulo="ATAQUE EN LA FRONTERA", sello="COREA", sello_t=1.6, tachar=False)],
              [L("Soldados de Corea del Norte los atacaron, y mataron a dos oficiales de Estados Unidos.", ["Norte", "atacaron,", "2", "oficiales"], "Soldados de Corea del Norte los atacaron, y mataron a 2 oficiales de Estados Unidos.", card=title("Mueren dos oficiales", "Fuente: Wikipedia", "18 AGO 1976"))]),
        story("vue", "Corea", [126, 37.2, 3200], ["kr", "kp"], [pin(PAN, "PANMUNJOM")],
              [sc("fuerza", "Tres días después", text="Operación Paul Bunyan"), sc("arbol", "Menos de una hora", at("vue2"), cae=True, text="Sin un solo disparo")],
              [L("Tres días después volvieron a por el árbol. Con soldados, helicópteros y aviones que podían llevar bombas nucleares.", ["3", "árbol.", "aviones", "nucleares."], "3 días después volvieron a por el árbol. Con soldados, helicópteros y aviones que podían llevar bombas nucleares.", card=title("Todo por un árbol", "Fuentes: Wikipedia · Ford Library", "21 AGO 1976")),
               L("Lo cortaron en menos de una hora, y nadie disparó.", ["cortaron", "hora,", "nadie"])]),
        story("fin", "Corea", [126, 37.2, 3000], ["kr", "kp"], [pin(PAN, "PANMUNJOM")],
              [sc("pergamino", "El mensaje del norte", titulo="COREA DEL NORTE", sub="Mensaje de Kim Il Sung", flags=["kp"], sellos=[{"text": "SIN GUERRA", "t": 1.6}])],
              [L("El líder de Corea del Norte mandó un mensaje para calmar las cosas. Y ahí se quedó.", ["Norte", "mensaje", "calmar"], card=title("Un mensaje para calmar", "Fuente: Wikipedia", "KIM IL SUNG"))]),
        story("q", "Corea", [126, 37.2, 2600], ["kr", "kp"], [pin(PAN, "PANMUNJOM")],
              [sc("arbol", "Panmunjom, 1976")],
              [L("¿Conocías la historia de este árbol? Te leo en comentarios.", ["historia", "árbol?", "comentarios."], card=title("¿La conocías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🌳 Para cortar este árbol, Estados Unidos mandó helicópteros y bombarderos.\n\n• Estaba en la frontera de las dos Coreas y tapaba la vista entre dos puestos de vigilancia\n• El 18 de agosto de 1976, soldados norcoreanos atacaron al grupo que iba a podarlo: murieron dos oficiales estadounidenses\n• Tres días después volvieron con soldados, helicópteros y aviones, y lo cortaron en menos de una hora, sin un disparo\n\n¿Conocías esta historia? 👇\n\nFuentes: Wikipedia, Ford Library Museum. Animaciones: G24.\n#corea #fronteras #guerrafria #historia #g24",
}
