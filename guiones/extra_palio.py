# «Franco elegía a los obispos»
# Fuentes (26-12-2026, por el buscador): Estudios Eclesiásticos (Comillas), Universidad Complutense, Razón y Fe
#  bajo palio en las catedrales; acuerdo de 1941 y Concordato de 1953: elige de una terna; privilegio de los reyes; Pablo VI le pide que renuncie y no quiere; Juan Carlos renuncia en 1976
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD, ROM = [-3.7, 40.4], [12.45, 41.9]
F, J = "franco_1940", "juan_carlos"
GUION = {
    "name": "extra_palio",
    "cover_text": ["FRANCO Y LA IGLESIA", "ENTRABA BAJO PALIO", "Y ELEGÍA OBISPOS"],
    "cover_cast": [{"who": F, "x": 540, "gest": "saluda"}],
    "hook": {"cam": [-3.7, 40, 2000], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "MADRID", 0.3)],
             "media": [sc("palio76", "En la catedral", who=F)],
             "lines": [L("Franco entraba en las catedrales bajo palio, como los reyes. Y encima, elegía a los obispos.", ["Franco", "palio,", "reyes.", "elegía", "obispos."])]},
    "stories": [
        story("que", "España", [-3.7, 40, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("palio76", "Un honor muy especial", who=F, text="El palio")],
              [L("El palio es ese techo de tela con varas. En la iglesia se usa para lo más sagrado.", ["palio", "techo", "tela", "sagrado."], card=title("¿Qué es el palio?", "Fuente: Estudios Eclesiásticos", "EN LA CATEDRAL"))]),
        story("obi", "España", [-3.7, 40, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("lista", "Un obispo nuevo", who=F, titulo="ELIJA UNO", filas=[["Candidato 1", .4], ["Candidato 2", 1.1], ["Candidato 3", 1.8]])],
              [L("Cuando faltaba un obispo, Roma le daba tres nombres. Y él elegía uno.", ["obispo,", "Roma", "tres", "nombres.", "uno."], card=title("Tres nombres, un dedo", "Fuente: Universidad Complutense", "CONCORDATO DE 1953"))]),
        story("pap", "España y el Vaticano", [3, 41, 2700], ["es", "va"], [pin(MAD, "MADRID"), pin(ROM, "ROMA")],
              [sc("pergamino", "Una carta del papa", titulo="RENUNCIE, POR FAVOR", sub="Pablo VI", flags=["va", "es"], sello="NO", sello_t=1.8), sc("atril", "Juan Carlos, 1976", at("pap2"), who=J, fondo="es")],
              [L("El papa Pablo Sexto le pidió que renunciara a ese poder. Franco dijo que no.", ["papa", "Pablo", "VI", "renunciara", "no."], "El papa Pablo VI le pidió que renunciara a ese poder. Franco dijo que no.", card=title("El papa se lo pide", "Fuente: Universidad Complutense", "AÑOS SESENTA")),
               L("Al final renunció Juan Carlos, ya muerto Franco.", ["renunció", "Juan", "Carlos,"])]),
        story("q", "España", [-3.7, 40, 2200], ["es"], [pin(MAD, "MADRID")],
              [sc("palio76", "¿Lo sabías?", who=F)],
              [L("¿Sabías que elegía a los obispos? Te leo en comentarios.", ["elegía", "obispos?", "comentarios."], card=title("¿Lo sabías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "⛪ Franco entraba en las catedrales bajo palio, como los reyes. Y encima, elegía a los obispos.\n\n• El palio es un dosel de tela con varas, reservado en la Iglesia para lo más sagrado\n• Un acuerdo de 1941, recogido en el Concordato de 1953, le dejaba elegir obispo entre tres candidatos de Roma\n• Era un viejo privilegio de los reyes de España\n• Pablo VI le pidió que renunciara tras el Concilio Vaticano II, y no quiso sin revisar todo el Concordato\n• Juan Carlos I renunció en 1976\n\n¿Lo sabías? 👇\n\nFuentes: Universidad Complutense, Estudios Eclesiásticos (Comillas). Caricaturas y animaciones: G24.\n#franco #iglesia #historiadeespaña #g24",
}
