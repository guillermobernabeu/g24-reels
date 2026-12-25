# «Evita y los barcos de trigo»: España, 1947
# Fuentes (25-12-2026, por el buscador): Canal 26, LM Neuquén, ABC Color (EFE), cronología de Aguttes
#  convenio de octubre de 1946: 400.000 t de trigo en 1947 y 300.000 en 1948; Perón invitado, va Evita; llega en junio de 1947; Orden de Isabel la Católica
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD, BUE = [-3.70, 40.42], [-58.38, -34.6]
EVA, FRA = "eva_peron", "franco_1940"
GUION = {
    "name": "extra_evita",
    "cover_text": ["ESPAÑA, 1947", "EVITA TRAJO EL PAN", "A LA ESPAÑA DE FRANCO"],
    "cover_cast": [{"who": EVA, "x": 310, "gest": "saluda"}, {"who": FRA, "x": 770, "gest": "explica"}],
    "hook": {"cam": [-28, 8, 1000], "drift": [0, 0, 1.12], "countries": ["es", "ar"], "pins": [pin(MAD, "MADRID", 0.3), pin(BUE, "BUENOS AIRES", 0.9)],
             "media": [sc("sacos", "Los barcos argentinos", text="Trigo argentino")],
             "lines": [L("Cuando España pasaba hambre, el pan llegó en barco. Desde Argentina, y con Evita.", ["España", "hambre,", "pan", "Argentina,", "Evita."])]},
    "stories": [
        story("sol", "Madrid", [-3.7, 41, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("puerta", "Los embajadores se van", who=FRA), sc("duo", "El acuerdo", at("sol2"), a=FRA, b="juan_peron", na="Franco", nb="Perón", fondo="congreso")],
              [L("Después de la guerra mundial, casi nadie quería tratos con Franco. Los embajadores se habían ido.", ["guerra", "nadie", "Franco.", "embajadores"], card=title("España se queda sola", "Fuentes: Canal 26 · ABC Color", "1946")),
               L("Pero Argentina sí. Su presidente, Perón, prometió cuatrocientas mil toneladas de trigo en un año.", ["Argentina", "Perón,", "400.000", "trigo"], "Pero Argentina sí. Su presidente, Perón, prometió 400.000 toneladas de trigo en un año.")]),
        story("vis", "Madrid", [-3.7, 40.8, 3460], ["es"], [pin(MAD, "MADRID")],
              [sc("atril", "Eva Perón, 1947", who=EVA, fondo="ar"), sc("marcha", "Las calles llenas", at("vis2"), flag="ar", fondo="ciudad", text="Junio de 1947")],
              [L("Franco invitó a Perón, pero vino su mujer. Eva Perón tenía veintiocho años.", ["Franco", "Perón,", "Eva", "28"], "Franco invitó a Perón, pero vino su mujer. Eva Perón tenía 28 años.", title("Viene Evita", "Fuentes: LM Neuquén · ABC Color", "JUN 1947")),
               L("La gente llenó las calles para verla. Franco le puso una de las medallas más altas del país.", ["calles", "Franco", "medallas"])],
              [who(EVA, at("vis1", "Eva"), "Eva Perón", "Primera dama de Argentina", "der", "saluda", at("vis2")), who(FRA, at("vis2", "Franco"), "Francisco Franco", "Dictador de España", "der", "explica")]),
        story("fin", "Madrid", [-20, 15, 1200], ["es", "ar"], [pin(MAD, "MADRID"), pin(BUE, "BUENOS AIRES")],
              [sc("sacos", "El trigo", text="Comida para España")],
              [L("Aquel trigo quitó mucha hambre. Y también ayudó a Franco a seguir en el poder.", ["trigo", "hambre.", "Franco", "poder."], card=title("Pan para la gente, aire para Franco", "Fuente: ABC Color", "1947-1948"))]),
        story("q", "Madrid", [-28, 8, 1050], ["es", "ar"], [],
              [sc("duo", "Evita y Franco", a=EVA, b=FRA, na="Evita", nb="Franco", fondo="congreso")],
              [L("¿Te lo contaron en casa? Te leo en comentarios.", ["casa?", "comentarios."], card=title("¿Te contaron esta historia?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🌾 Cuando España pasaba hambre, el pan llegó en barco desde Argentina.\n\n• Tras la guerra mundial, casi nadie quería tratos con Franco\n• Perón prometió 400.000 toneladas de trigo para 1947\n• Franco invitó a Perón, pero vino su mujer, Eva Perón, en junio de 1947\n• El trigo alivió el hambre y también ayudó a Franco a seguir en el poder\n\n¿Te lo contaron en casa? 👇\n\nFuentes: Canal 26, LM Neuquén, ABC Color. Caricaturas y animaciones: G24.\n#evita #franco #argentina #historia #g24",
}
