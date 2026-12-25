# Versión 3 de «Tregua de Navidad» (extra_tregua) para probar otro arranque, titular, texto y duración. Mismas fuentes que extra_tregua.
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

YPR = [2.89, 50.85]
UK, DE = "soldado_uk14", "soldado_de14"
IP = [pin(YPR, "IPRÉS")]
SRC = "Fuentes: Deutsche Welle · El Orden Mundial"
GUION = {
    "name": "extra_tregua_v3",
    "cover_text": ["SIN ÓRDENES", "100.000 SOLDADOS", "DEJARON DE DISPARAR"],
    "cover_cast": [{"who": DE, "x": 310, "gest": "explica"}, {"who": UK, "x": 770, "gest": "saluda"}],
    "hook": {"cam": [3.5, 50.5, 3600], "drift": [0, 0, 1.15], "countries": ["be", "gb", "de"], "pins": [pin(YPR, "FRENTE OCCIDENTAL", 0.3)],
             "media": [sc("tregua", "Navidad de 1914", fase="regalos")],
             "lines": [L("Unos cien mil soldados dejaron de disparar por Navidad. Y nadie se lo había ordenado.", ["100.000", "soldados", "nadie", "ordenado."], "Unos 100.000 soldados dejaron de disparar por Navidad. Y nadie se lo había ordenado.")]},
    "stories": [
        story("can", "Iprés, Bélgica", [4.5, 50.5, 3800], ["be", "gb", "de"], IP,
              [sc("tregua", "Los dos bandos cantan", fase="canto", text="Nochebuena de 1914")],
              [L("Nochebuena de mil novecientos catorce. Unos empezaron a cantar villancicos, y los de enfrente contestaron.", ["Nochebuena", "1914.", "villancicos,", "contestaron."], "Nochebuena de 1914. Unos empezaron a cantar villancicos, y los de enfrente contestaron.", title("La tregua que nadie ordenó", SRC, "24 DIC 1914"))]),
        story("q", "Iprés, Bélgica", [4, 50.5, 2900], ["gb", "de"], IP,
              [sc("tregua", "Los regalos", fase="regalos")],
              [L("La guerra duró casi cuatro años más. ¿Podría pasar hoy?", ["4", "años", "hoy?"], "La guerra duró casi 4 años más. ¿Podría pasar hoy?", title("¿Podría pasar hoy?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "Unos 100.000 soldados dejaron de disparar por Navidad, y nadie se lo había ordenado 🕊️\n\nFue en 1914. ¿Podría pasar hoy? 👇\n\n(La cifra es una estimación.) Fuentes: Deutsche Welle, El Orden Mundial. Animaciones: G24.\n#historia #paz #navidad #sabiasque #g24",
}
