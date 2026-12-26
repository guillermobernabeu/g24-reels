# «La otra Olimpiada de 1936»
# Fuentes (26-12-2026, por el buscador): Ara, Enciclopèdia Catalana, El Salto, revista Historia Contemporánea (UPV/EHU)
#  Olimpiada Popular de Barcelona, 19-26 de julio de 1936, protesta contra los Juegos de Berlín; suspendida por el golpe del 18-19 de julio; atletas despertados por los disparos; algunos acabaron luchando contra Franco
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

BCN = [2.17, 41.38]
A, F = "jugador_es", "franco_1940"
GUION = {
    "name": "extra_olimpiada",
    "cover_text": ["BARCELONA, 1936", "LA OLIMPIADA", "QUE NUNCA EMPEZÓ"],
    "cover_cast": [{"who": A, "x": 540, "gest": "brazos"}],
    "hook": {"cam": [0, 41, 2000], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(BCN, "BARCELONA", 0.3)],
             "media": [sc("pista80", "Barcelona, 1936", para=3.2)],
             "lines": [L("Barcelona iba a tener su Olimpiada en mil novecientos treinta y seis. Y la guerra llegó a la ciudad justo ese día.", ["Barcelona", "Olimpiada", "1936.", "guerra", "ciudad", "día."], "Barcelona iba a tener su Olimpiada en 1936. Y la guerra llegó a la ciudad justo ese día.")]},
    "stories": [
        story("que", "España", [0, 41, 2900], ["es"], [pin(BCN, "BARCELONA")],
              [sc("pista80", "La Olimpiada Popular", text="Del 19 al 26 de julio")],
              [L("Los Juegos de verdad eran en Berlín, con Hitler. Esta era la protesta. La llamaron Olimpiada Popular.", ["Berlín,", "Hitler.", "protesta.", "Popular."], card=title("Contra los Juegos de Hitler", "Fuente: Enciclopèdia Catalana", "OLIMPIADA POPULAR"))]),
        story("dia", "España", [0, 41, 2900], ["es"], [pin(BCN, "BARCELONA")],
              [sc("linea78", "Julio de 1936", hitos=[["18", "Golpe en|España", .3], ["19", "Llega a|Barcelona", 1.2]], marca=1, text="Julio de 1936"), sc("pista80", "El día de la inauguración", at("dia2"), para=.9)],
              [L("Se inauguraba el diecinueve de julio. De madrugada, a los atletas los despertaron los disparos.", ["19", "julio.", "atletas", "disparos."], "Se inauguraba el 19 de julio. De madrugada, a los atletas los despertaron los disparos.", card=title("Los despertaron los tiros", "Fuente: El Salto", "19 DE JULIO DE 1936")),
               L("El golpe había llegado a Barcelona. No se corrió ni una carrera.", ["golpe", "Barcelona.", "carrera."])]),
        story("des", "España", [0, 41, 2900], ["es"], [pin(BCN, "BARCELONA")],
              [sc("maletas", "Vuelta a casa", destino="FRANCIA")],
              [L("Muchos se volvieron a su país. Pero otros se quedaron, a luchar contra Franco.", ["país.", "quedaron,", "luchar", "Franco."], card=title("Algunos se quedaron", "Fuente: Ara", "DE ATLETAS A SOLDADOS"))]),
        story("q", "España", [0, 41, 2200], ["es"], [pin(BCN, "BARCELONA")],
              [sc("pista80", "¿Lo sabías?")],
              [L("¿Conocías esta otra Olimpiada? Te leo en comentarios.", ["otra", "Olimpiada?", "comentarios."], card=title("¿La conocías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🏃 Barcelona iba a tener su Olimpiada en 1936. Y la guerra llegó a la ciudad justo ese día.\n\n• Se llamaba Olimpiada Popular, y era una protesta contra los Juegos de Berlín\n• Estaba prevista del 19 al 26 de julio\n• A los atletas los despertaron los disparos la madrugada del 19\n• Se suspendió, y algunos acabaron luchando contra Franco\n\n¿Conocías esta otra Olimpiada? 👇\n\nFuentes: Enciclopèdia Catalana, Ara, El Salto. Caricaturas y animaciones: G24.\n#barcelona #olimpiadas #guerracivil #historiadeespaña #g24",
}
