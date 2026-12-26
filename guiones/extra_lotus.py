# «El puente que te cambia de carril»
# Fuentes (26-12-2026, por el buscador): Now I Know, Wikipedia, New Atlas, Penang Travel Tips
#  puente del Loto (Macao-China, 1999-2000); Macao conduce por la izquierda desde los portugueses, China por la derecha desde 1946; los carriles se cruzan con rampas en lazo
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAC = [113.55, 22.14]
P = "chofer"
GUION = {
    "name": "extra_lotus",
    "cover_text": ["MACAO Y CHINA", "EL PUENTE", "QUE TE CAMBIA DE CARRIL"],
    "cover_cast": [{"who": P, "x": 540, "gest": "brazos"}],
    "hook": {"cam": [111, 25, 1300], "drift": [0, 0, 1.12], "countries": ["cn"], "pins": [pin(MAC, "MACAO", 0.3)],
             "media": [sc("nudo84", "El puente del Loto")],
             "lines": [L("Entras en este puente conduciendo por la izquierda. Y sales por la derecha.", ["puente", "izquierda.", "derecha."])]},
    "stories": [
        story("que", "China", [111, 25, 1500], ["cn"], [pin(MAC, "MACAO")],
              [sc("nudo84", "Entre Macao y China", text="Los carriles se cruzan")],
              [L("Une Macao con el resto de China. Es el mismo país, pero no conducen por el mismo lado.", ["Macao", "China.", "mismo", "lado."], card=title("Un país, dos lados", "Fuente: Now I Know", "MACAO"))]),
        story("por", "China", [111, 25, 1500], ["cn"], [pin(MAC, "MACAO")],
              [sc("pergamino", "Macao vuelve a China", titulo="AÑO 1999", sub="De Portugal a China", flags=["pt", "cn"], sello="DEVUELTA", sello_t=2.2), sc("lista", "Cada uno por su lado", at("por2"), who="burgues", titulo="CONDUCEN", filas=[["Macao: izquierda", .2], ["China: derecha", .9]])],
              [L("Macao fue de Portugal hasta mil novecientos noventa y nueve, y se quedó con la izquierda.", ["Portugal", "1999,", "izquierda."], "Macao fue de Portugal hasta 1999, y se quedó con la izquierda.", card=title("Culpa de los portugueses", "Fuente: Now I Know", "HASTA 1999")),
               L("El resto de China va por la derecha desde mil novecientos cuarenta y seis.", ["China", "derecha", "1946."], "El resto de China va por la derecha desde 1946.")]),
        story("sol", "China", [111, 25, 1500], ["cn"], [pin(MAC, "MACAO")],
              [sc("nudo84", "Uno pasa por debajo", text="Sin semáforos")],
              [L("La solución es un lazo de carretera. Un carril pasa por debajo del otro, y cambias de lado casi sin enterarte.", ["lazo", "debajo", "cambias", "lado"], card=title("Un lazo de asfalto", "Fuente: Wikipedia", "PUENTE DEL LOTO"))]),
        story("q", "China", [111, 25, 1300], ["cn"], [pin(MAC, "MACAO")],
              [sc("nudo84", "¿Te atreverías?")],
              [L("¿Has conducido alguna vez por la izquierda? Te leo en comentarios.", ["conducido", "izquierda?", "comentarios."], card=title("¿Te has atrevido?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🌉 Entras en este puente conduciendo por la izquierda. Y sales por la derecha.\n\n• Es el puente del Loto, entre Macao y el resto de China\n• En Macao se conduce por la izquierda, herencia de los portugueses, que estuvieron hasta 1999\n• En el resto de China, por la derecha desde 1946\n• Unas rampas en forma de lazo cruzan los carriles sin semáforos\n\n¿Has conducido alguna vez por la izquierda? 👇\n\nFuentes: Now I Know, New Atlas, Wikipedia. Caricaturas y animaciones: G24.\n#macao #china #curiosidades #fronteras #g24",
}
