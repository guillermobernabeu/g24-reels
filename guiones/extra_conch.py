# «La ciudad que declaró la guerra a Estados Unidos y se rindió en un minuto»
# Fuentes (26-12-2026, por el buscador): Wikipedia, CBS News, Washington Times (AP), WorldAtlas
#  Key West, 23-4-1982: control de la Patrulla Fronteriza en la única carretera; el alcalde Dennis Wardlow declara la República de la Concha; pan duro a un marinero; rendición al minuto; pide mil millones de dólares; el control se quitó
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

KW = [-81.78, 24.56]
A = "alcalde_kw"
GUION = {
    "name": "extra_conch",
    "cover_text": ["CAYO HUESO, 1982", "LE DECLARÓ LA GUERRA", "A ESTADOS UNIDOS"],
    "cover_cast": [{"who": A, "x": 540, "gest": "brazos"}],
    "hook": {"cam": [-81, 28, 1500], "drift": [0, 0, 1.12], "countries": ["us"], "pins": [pin(KW, "CAYO HUESO", 0.3)],
             "media": [sc("pan86", "El ataque")],
             "lines": [L("Esta ciudad le declaró la guerra a Estados Unidos. Y se rindió un minuto después.", ["ciudad", "guerra", "Estados", "Unidos.", "rindió", "minuto"])]},
    "stories": [
        story("que", "Estados Unidos", [-81, 28, 1700], ["us"], [pin(KW, "CAYO HUESO")],
              [sc("cayos86", "La única carretera", text="Kilómetros de atasco")],
              [L("Es Cayo Hueso, en Florida. En mil novecientos ochenta y dos la policía puso un control en su única carretera, como si fuera otro país.", ["Cayo", "Hueso,", "1982", "control", "única", "país."], "Es Cayo Hueso, en Florida. En 1982 la policía puso un control en su única carretera, como si fuera otro país.", card=title("Un control en su propio país", "Fuente: CBS News", "FLORIDA, 1982"))]),
        story("gue", "Estados Unidos", [-81, 28, 1700], ["us"], [pin(KW, "CAYO HUESO")],
              [sc("atril", "El alcalde", who=A, fondo="us"), sc("pan86", "Una guerra de un minuto", at("gue2"), text="Con pan duro")],
              [L("Y el alcalde dijo: pues lo seremos. Declaró la independencia.", ["alcalde", "seremos.", "independencia."], card=title("Pues nos vamos", "Fuente: AP", "23 DE ABRIL")),
               L("Atacó a un marinero con una barra de pan duro. Y al minuto se rindió.", ["marinero", "pan", "duro.", "minuto", "rindió."])]),
        story("fin", "Estados Unidos", [-81, 28, 1700], ["us"], [pin(KW, "CAYO HUESO")],
              [sc("cayos86", "Carretera libre", libre=True, text="Ganaron")],
              [L("Luego pidió mil millones de dólares de ayuda. No se los dieron, pero quitaron el control.", ["mil", "millones", "dólares", "quitaron", "control."], card=title("Y al final, ganaron", "Fuente: Wikipedia", "SIN CONTROL"))]),
        story("q", "Estados Unidos", [-81, 28, 1500], ["us"], [pin(KW, "CAYO HUESO")],
              [sc("pan86", "¿Tu pueblo se atrevería?")],
              [L("¿A quién le declararía la guerra tu pueblo? Te leo en comentarios.", ["guerra", "pueblo?", "comentarios."], card=title("¿Y tu pueblo?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🥖 Esta ciudad le declaró la guerra a Estados Unidos. Y se rindió un minuto después.\n\n• Cayo Hueso (Key West), en Florida, el 23 de abril de 1982\n• La Patrulla Fronteriza había puesto un control en la única carretera de los Cayos\n• El alcalde, Dennis Wardlow, proclamó en broma la República de la Concha\n• «Atacó» a un hombre vestido de marinero con pan cubano duro, se rindió y pidió mil millones de dólares de ayuda\n• El control se quitó, y la «independencia» se celebra cada año\n\n¿A quién le declararía la guerra tu pueblo? 👇\n\nFuentes: CBS News, AP, Wikipedia, WorldAtlas. Caricaturas y animaciones: G24.\n#keywest #florida #curiosidades #fronteras #g24",
}
