# «El pueblo donde cruzas la calle y cambia la hora»: Rihonor de Castilla y Rio de Onor
# Fuentes (25-12-2026, por el buscador): Euronews, El Español, The Objective, Wikipedia, Escapada Rural
#  Zamora / Braganza; en conjunto no llegan a 50 vecinos; dialecto propio; dos horas; en la pandemia les cerraron la frontera
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

RIH, MAD, LIS = [-6.61, 41.94], [-3.7, 40.42], [-9.14, 38.72]
C = "conductora"
GUION = {
    "name": "extra_rihonor",
    "cover_text": ["ZAMORA Y PORTUGAL", "CRUZAS LA CALLE", "Y CAMBIA LA HORA"],
    "cover_cast": [{"who": C, "x": 540, "gest": "duda"}],
    "hook": {"cam": [-6, 39.6, 2500], "drift": [0, 0, 1.12], "countries": ["es", "pt"], "pins": [pin(RIH, "RIHONOR", 0.3)],
             "media": [sc("dospaises", "Rihonor de Castilla", relojes=True)],
             "lines": [L("En este pueblo cruzas la calle, y es una hora menos.", ["pueblo", "calle,", "hora", "menos."])]},
    "stories": [
        story("pue", "Rihonor", [-6, 40, 3300], ["es", "pt"], [pin(RIH, "RIHONOR"), pin(MAD, "MADRID", 0.5)],
              [sc("dospaises", "Medio pueblo, cada uno", who=C), sc("lista", "Todo doble", at("pue2"), who=C, titulo="TODO POR DOS", filas=[["2 países", .4], ["2 nombres", 1.1], ["2 horas", 1.8]])],
              [L("Medio pueblo es de Zamora, y el otro medio de Portugal. La frontera pasa por en medio.", ["Zamora,", "Portugal.", "frontera"], card=title("Medio pueblo en cada país", "Fuente: Wikipedia", "RIHONOR")),
               L("Entre los dos lados no llegan a cincuenta vecinos. Para quedar a comer, tienen que decir en qué hora.", ["50", "vecinos.", "comer,", "hora."], "Entre los 2 lados no llegan a 50 vecinos. Para quedar a comer, tienen que decir en qué hora.", card=title("¿En tu hora o en la mía?", "Fuentes: The Objective · Escapada Rural", "MENOS DE 50"))]),
        story("vid", "Rihonor", [-6, 40, 3500], ["es", "pt"], [pin(RIH, "RIHONOR")],
              [sc("dospaises", "Arriba y abajo", who=C, text="Pueblo de arriba, pueblo de abajo"), sc("duo", "Su propia forma de hablar", at("vid2"), a=C, b="pescador", na="Una vecina", nb="Un vecino")],
              [L("Ellos ni lo llaman frontera. Dicen pueblo de arriba y pueblo de abajo.", ["frontera.", "arriba", "abajo."], card=title("Arriba y abajo", "Fuente: Wikipedia", "UN SOLO PUEBLO")),
               L("Y hasta tenían su propia forma de hablar, mezcla de los dos lados.", ["hablar,", "2", "lados."], "Y hasta tenían su propia forma de hablar, mezcla de los 2 lados.")]),
        story("pan", "Rihonor", [-6, 40, 3200], ["es", "pt"], [pin(RIH, "RIHONOR")],
              [sc("periodico", "La pandemia", titulo="CIERRAN LA CALLE", sello="FRONTERA", sello_t=2, tachar=False)],
              [L("En la pandemia les cerraron la frontera, y el pueblo se quedó partido en dos.", ["pandemia", "frontera,", "partido", "2."], "En la pandemia les cerraron la frontera, y el pueblo se quedó partido en 2.", card=title("El cierre partió el pueblo", "Fuente: Euronews", "2020 – 2021"))]),
        story("q", "Rihonor", [-6, 39.6, 2500], ["es", "pt"], [pin(RIH, "RIHONOR")],
              [sc("dospaises", "¿En qué lado vivirías?", relojes=True)],
              [L("¿En qué lado vivirías tú? Te leo en comentarios.", ["lado", "comentarios."], card=title("¿En qué lado vivirías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🕐 En este pueblo cruzas la calle, y es una hora menos.\n\n• Rihonor de Castilla es de Zamora, y su otra mitad, Rio de Onor, es de Portugal\n• Entre los dos lados no llegan a 50 vecinos\n• Ellos hablan de «pueblo de arriba» y «pueblo de abajo», y tenían su propio dialecto\n• En la pandemia les cerraron la frontera y se quedaron partidos en dos\n\n¿En qué lado vivirías? 👇\n\nFuentes: Euronews, The Objective, Escapada Rural, Wikipedia. Caricaturas y animaciones: G24.\n#zamora #portugal #fronteras #pueblos #g24",
}
