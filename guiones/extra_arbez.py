# «El hotel donde duermes en dos países»: hotel Arbez, La Cure
# Fuentes (25-12-2026, por el buscador): Wikipedia, Amusing Planet, Swissinfo, Atlas Obscura
#  tratado de los Dappes, 8-12-1862, respetaba los edificios ya construidos; Ponthus construyó a toda prisa; séptimo escalón; los alemanes no podían subir; Max Arbez, Justo entre las Naciones
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

CUR = [6.073, 46.464]
ARB = "max_arbez"
GUION = {
    "name": "extra_arbez",
    "cover_text": ["UN HOTEL", "EN DOS PAÍSES", "A LA VEZ"],
    "cover_cast": [{"who": ARB, "x": 310, "gest": "saluda"}, {"who": "gendarme_ma", "x": 770, "gest": "duda"}],
    "hook": {"cam": [6, 46.5, 3900], "drift": [0, 0, 1.12], "countries": ["fr", "ch"], "pins": [pin(CUR, "HOTEL ARBEZ", 0.4)],
             "media": [sc("hotel", "Hotel Arbez", foco="cama")],
             "lines": [L("En este hotel duermes con la cabeza en Suiza y los pies en Francia.", ["hotel", "cabeza", "Suiza", "pies", "Francia."])]},
    "stories": [
        story("raz", "La Cure", [6, 46.6, 4700], ["fr", "ch"], [pin(CUR, "LA CURE")],
              [sc("garita", "Francia y Suiza", a="fr", b="ch", who="marino_fr", who2="soldado_suizo", na="Francia", nb="Suiza"), sc("pergamino", "El tratado de 1862", at("raz1", "Y"), titulo="NUEVA FRONTERA", sub="Francia y Suiza, 1862", flags=["fr", "ch"], sellos=[{"text": "ACORDADO", "t": 1.4}]), sc("hotel", "La casa de Ponthus", at("raz2"), text="Construida a toda prisa")],
              [L("En mil ochocientos sesenta y dos, los dos países movieron la frontera. Y pactaron respetar los edificios que ya existían.", ["1862,", "frontera.", "edificios"], "En 1862, los dos países movieron la frontera. Y pactaron respetar los edificios que ya existían.", title("La frontera se mueve", "Fuentes: Wikipedia · Amusing Planet", "DIC 1862")),
               L("Un vecino muy listo construyó una casa a toda prisa, justo encima de la raya.", ["listo", "casa", "prisa,", "raya."])]),
        story("gue", "La Cure", [6.1, 46.4, 5200], ["fr", "ch"], [pin(CUR, "LA CURE")],
              [sc("hotel", "Planta baja: Francia", text="Hasta aquí llegaron"), sc("hotel", "La escalera del hotel", at("gue1", "Pero"), foco="escalera", text="Séptimo escalón: Suiza"), sc("hotel", "Refugio en el piso de arriba", at("gue2"), who=ARB)],
              [L("En la Segunda Guerra Mundial, los soldados alemanes ocuparon la parte francesa. Pero no podían subir la escalera, porque a la mitad ya era Suiza.", ["alemanes", "francesa.", "escalera,", "Suiza."], card=title("La escalera que no podían subir", "Fuentes: Wikipedia · Atlas Obscura", "1940-1944")),
               L("Arriba, el dueño, Max Arbez, escondió a gente que huía de los nazis.", ["Max", "Arbez,", "escondió", "nazis."])],
              [who(ARB, at("gue2", "Arbez,"), "Max Arbez", "Dueño del hotel", "der", "explica")]),
        story("hoy", "La Cure", [6.1, 46.5, 4500], ["fr", "ch"], [pin(CUR, "HOTEL ARBEZ")],
              [sc("hotel", "Una cama, dos países", foco="cama", text="Sigue abierto")],
              [L("Hoy sigue abierto. La frontera cruza el comedor, el pasillo y hasta algunas camas.", ["abierto.", "comedor,", "camas."], card=title("La frontera pasa por la cama", "Fuentes: Swissinfo · Amusing Planet", "HOY"))]),
        story("q", "La Cure", [6, 46.5, 3600], ["fr", "ch"], [pin(CUR, "HOTEL ARBEZ")],
              [sc("hotel", "Hotel Arbez", who=ARB)],
              [L("¿En qué lado pondrías la almohada? Te leo en comentarios.", ["almohada?", "comentarios."], card=title("¿Francia o Suiza?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🛏️ En este hotel duermes con la cabeza en Suiza y los pies en Francia.\n\n• En 1862, Francia y Suiza movieron la frontera y pactaron respetar los edificios que ya existían\n• Un vecino construyó una casa a toda prisa encima de la raya\n• En la Segunda Guerra Mundial, los alemanes no podían subir la escalera: a mitad ya era Suiza\n• Su dueño, Max Arbez, escondió arriba a gente que huía de los nazis\n\n¿Francia o Suiza? 👇\n\nFuentes: Swissinfo, Atlas Obscura, Amusing Planet, Wikipedia. Animaciones: G24.\n#francia #suiza #fronteras #curiosidades #g24",
}
