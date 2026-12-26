# «El país partido por 9 kilómetros de playa»
# Fuentes (26-12-2026, por el buscador): Wikipedia, Brilliant Maps, Hrčak
#  Neum: salida al mar de Bosnia; Ragusa (Dubrovnik) cedió dos franjas a los otomanos (paz de Karlowitz, 1699) para no tener frontera terrestre con Venecia; ~9 km por carretera; dos controles; puente de Pelješac, 26-7-2022, 2.404 m
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

NEU, DUB = [17.61, 42.92], [18.09, 42.65]
P = "chofer"
GUION = {
    "name": "extra_neum",
    "cover_text": ["CROACIA Y BOSNIA", "UN PAÍS PARTIDO", "POR 9 KM DE PLAYA"],
    "cover_cast": [{"who": P, "x": 540, "gest": "duda"}],
    "hook": {"cam": [17, 43.5, 2300], "drift": [0, 0, 1.12], "countries": ["hr", "ba"], "pins": [pin(NEU, "NEUM", 0.3)],
             "media": [sc("neum85", "Nueve kilómetros")],
             "lines": [L("Croacia está partida en dos. Por nueve kilómetros de playa que son de Bosnia.", ["Croacia", "dos.", "nueve", "playa", "Bosnia."])]},
    "stories": [
        story("que", "Croacia", [17, 43.5, 2600], ["hr", "ba"], [pin(NEU, "NEUM")],
              [sc("neum85", "La única playa de Bosnia", text="Dos fronteras para ir a Dubrovnik")],
              [L("Es Neum, la única salida al mar de Bosnia. Para ir a Dubrovnik por la costa había que cruzar dos fronteras.", ["Neum,", "única", "mar", "Bosnia.", "Dubrovnik", "dos", "fronteras."], card=title("La única salida al mar", "Fuente: Wikipedia", "NEUM"))]),
        story("por", "Croacia", [17, 43.5, 2600], ["hr", "ba"], [pin(DUB, "DUBROVNIK")],
              [sc("pergamino", "Paz de Karlowitz", titulo="AÑO 1699", sub="Una franja para los turcos", sello="CEDIDA", sello_t=1.8), sc("lista", "El plan de Dubrovnik", at("por2"), who="burgues", titulo="LOS VECINOS", filas=[["Venecia: lejos", .3], ["Turcos: en medio", 1.0]])],
              [L("La culpa es del miedo. Dubrovnik era una república, y su gran enemiga era Venecia.", ["miedo.", "Dubrovnik", "república,", "Venecia."], card=title("Un muro de turcos", "Fuente: Brilliant Maps", "AÑO 1699")),
               L("Así que en mil seiscientos noventa y nueve regaló una franja a los turcos, para tenerlos en medio.", ["1699", "regaló", "franja", "turcos,", "medio."], "Así que en 1699 regaló una franja a los turcos, para tenerlos en medio.")]),
        story("hoy", "Croacia", [17, 43.5, 2600], ["hr", "ba"], [pin(NEU, "NEUM")],
              [sc("neum85", "Julio de 2022", puente=.8, text="Más de dos kilómetros")],
              [L("Croacia lo arregló en dos mil veintidós. Hizo un puente de más de dos kilómetros para saltarse a su vecino.", ["Croacia", "2022.", "puente", "vecino."], "Croacia lo arregló en 2022. Hizo un puente de más de dos kilómetros para saltarse a su vecino.", card=title("Un puente para esquivarla", "Fuente: Wikipedia", "PUENTE DE PELJESAC"))]),
        story("q", "Croacia", [17, 43.5, 2300], ["hr", "ba"], [pin(NEU, "NEUM")],
              [sc("neum85", "¿Has pasado por ahí?")],
              [L("¿Has estado en Dubrovnik? Te leo en comentarios.", ["Dubrovnik?", "comentarios."], card=title("¿Has estado allí?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🏖️ Croacia está partida en dos. Por nueve kilómetros de playa que son de Bosnia.\n\n• Es Neum, la única salida al mar de Bosnia y Herzegovina\n• En 1699 la república de Ragusa, hoy Dubrovnik, cedió esa franja al Imperio otomano para no tener a Venecia de vecina por tierra\n• Tres siglos después, ir por la costa a Dubrovnik obligaba a pasar dos controles\n• El puente de Pelješac, de 2.404 metros, la esquiva desde julio de 2022\n\n¿Has estado en Dubrovnik? 👇\n\nFuentes: Wikipedia, Brilliant Maps. Caricaturas y animaciones: G24.\n#croacia #bosnia #dubrovnik #fronteras #g24",
}
