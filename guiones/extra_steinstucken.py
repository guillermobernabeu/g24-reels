# «La aldea a la que solo se llegaba en helicóptero»: Steinstücken, Berlín
# Fuentes (25-12-2026, por el buscador): Wikipedia, Berliner Zeitung, Big Think, Bundesstiftung Aufarbeitung
#  200-300 vecinos según la fuente; Clay voló el 21-9-1961; más de 20 guardias escaparon por allí; en 1971-72, franja de 1 km × 20 m con muro a los dos lados y el autobús 18
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

STE, BER = [13.13, 52.39], [13.4, 52.52]
C, D = "lucius_clay", "guardia_ddr"
GUION = {
    "name": "extra_steinstucken",
    "cover_text": ["BERLÍN, 1961", "LA ALDEA ISLA", "RODEADA DE MURO"],
    "cover_cast": [{"who": C, "x": 300, "gest": "explica"}, {"who": D, "x": 780, "gest": "duda"}],
    "hook": {"cam": [12, 50.4, 2500], "drift": [0, 0, 1.12], "countries": ["de"], "pins": [pin(STE, "STEINSTÜCKEN", 0.3)],
             "media": [sc("aldea_muro", "Steinstücken, 1961", heli=True)],
             "lines": [L("Esta aldea estaba tan encerrada, que los soldados llegaban en helicóptero.", ["aldea", "encerrada,", "helicóptero."])]},
    "stories": [
        story("don", "Berlín", [12, 50.8, 3400], ["de"], [pin(STE, "STEINSTÜCKEN")],
              [sc("aldea_muro", "Una isla en tierra", text="Berlín Oeste, por fuera de Berlín Oeste"), sc("lista", "De quién era", at("don2"), who="conductora", titulo="STEINSTÜCKEN", filas=[["Unos 200 vecinos", .4], ["Eran de Berlín Oeste", 1.2], ["Fuera, la otra Alemania", 2]])],
              [L("Se llama Steinstücken. Era de Berlín Oeste, pero quedaba fuera, metida en la Alemania comunista.", ["Steinstücken.", "Oeste,", "comunista."], card=title("Una isla en tierra firme", "Fuentes: Wikipedia · Big Think", "BERLÍN")),
               L("Para ir a comprar a su propia ciudad, los vecinos pasaban controles de otro país.", ["comprar", "ciudad,", "controles", "país."])]),
        story("mur", "Berlín", [12, 50.8, 3600], ["de"], [pin(STE, "STEINSTÜCKEN"), pin(BER, "BERLÍN", .4)],
              [sc("aldea_muro", "Septiembre de 1961", heli=True, text="21 de septiembre de 1961"), sc("aldea_muro", "Los relevos, por el aire", at("mur2"), heli=True, text="Soldados en helicóptero")],
              [L("En mil novecientos sesenta y uno llegó el Muro. Y un general de Estados Unidos fue a verlos en helicóptero.", ["1961", "Muro.", "general", "helicóptero."], "En 1961 llegó el Muro. Y un general de Estados Unidos fue a verlos en helicóptero.", card=title("El general que llegó volando", "Fuente: Wikipedia", "21 SEP 1961")),
               L("Dejó allí unos pocos soldados, y desde entonces los relevaban por el aire.", ["soldados,", "relevaban", "aire."])],
              [who(C, at("mur1") , "Lucius Clay", "General de EE. UU.", "der", "explica", until=at("mur2"))]),
        story("gua", "Berlín", [12, 50.8, 3400], ["de"], [pin(STE, "STEINSTÜCKEN")],
              [sc("atril", "Los que vigilaban", who=D, fondo="ddr")],
              [L("Lo mejor: más de veinte guardias que vigilaban el muro, se escaparon por allí.", ["20", "guardias", "escaparon"], "Lo mejor: más de 20 guardias que vigilaban el muro, se escaparon por allí.", card=title("Se fugaban los guardias", "Fuente: Wikipedia", "MÁS DE 20"))]),
        story("car", "Berlín", [12, 50.8, 3700], ["de"], [pin(STE, "STEINSTÜCKEN"), pin(BER, "BERLÍN", .4)],
              [sc("pasillo", "La carretera", text="1 kilómetro de largo, 20 metros de ancho")],
              [L("Diez años después les hicieron una carretera de un kilómetro, con muro a los dos lados.", ["10", "carretera", "kilómetro,", "muro"], "10 años después les hicieron una carretera de 1 kilómetro, con muro a los 2 lados.", card=title("Un pasillo entre dos muros", "Fuentes: Wikipedia · Berliner Zeitung", "1971 – 1972")),
               L("Y por fin llegó el autobús.", ["fin", "autobús."])]),
        story("q", "Berlín", [12, 50.4, 2500], ["de"], [pin(STE, "STEINSTÜCKEN")],
              [sc("aldea_muro", "¿Te habrías quedado?")],
              [L("¿Tú te habrías quedado a vivir? Te leo en comentarios.", ["quedado", "comentarios."], card=title("¿Te habrías quedado?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🚁 Esta aldea estaba tan encerrada, que los soldados llegaban en helicóptero.\n\n• Steinstücken era de Berlín Oeste, pero quedaba fuera, dentro de la Alemania comunista\n• En septiembre de 1961, el general Clay llegó volando y dejó allí un puesto militar\n• Más de 20 guardias que vigilaban el muro se escaparon por la aldea\n• En 1971-72 les hicieron una carretera de 1 km con muro a los dos lados\n\n¿Te habrías quedado a vivir? 👇\n\nFuentes: Wikipedia, Berliner Zeitung, Big Think. Caricaturas y animaciones: G24.\n#berlin #muro #fronteras #guerrafria #g24",
}
