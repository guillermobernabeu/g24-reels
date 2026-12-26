# «El cupón que nació en plena guerra»: el origen de la ONCE
# Fuentes (26-12-2026, por el buscador): ONCE (La historia), Grupo Social ONCE, Estrategias de Inversión, Muy Interesante
#  Decreto 13-12-1938 (Santa Lucía), Burgos; primer sorteo 8-5-1939, número 922; tres cifras, sorteos por provincias; antes ya había rifas de ciegos en la calle
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

BU, MA = [-3.7, 42.34], [-3.7, 40.42]
F = "franco_1940"
GUION = {
    "name": "extra_once",
    "cover_text": ["ESPAÑA, 1938", "LA ONCE NACIÓ", "EN PLENA GUERRA"],
    "cover_cast": [{"who": F, "x": 540, "gest": "quieto"}],
    "hook": {"cam": [-3.7, 40, 2100], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(BU, "BURGOS", 0.3)],
             "media": [sc("cupon102", "Los primeros cupones")],
             "lines": [L("El cupón de los ciegos nació en plena Guerra Civil. Y lo firmó Franco.", ["cupón", "ciegos", "Guerra", "Civil.", "Franco."])]},
    "stories": [
        story("que", "Burgos", [-3.7, 40, 2300], ["es"], [pin(BU, "BURGOS")],
              [sc("cine", "Las rifas de la calle", titulo="LA RIFA", sub="Antes de la guerra"), sc("atril", "Diciembre de 1938", at("que2"), who=F, fondo="liso")],
              [L("Antes, muchos ciegos vivían de rifas en la calle.", ["ciegos", "rifas", "calle."], card=title("Nace la ONCE", "Fuente: ONCE", "13 DE DICIEMBRE DE 1938")),
               L("En mil novecientos treinta y ocho se unieron todos en una sola organización: la ONCE.", ["1938", "todos", "ONCE."], "En 1938 se unieron todos en una sola organización: la ONCE.")]),
        story("cup", "Madrid", [-3.7, 40, 2300], ["es"], [pin(MA, "MADRID")],
              [sc("cupon102", "8 de mayo de 1939", num="922", text="Tres cifras")],
              [L("El primer sorteo fue en mayo del treinta y nueve, un mes después de la guerra. Salió el número novecientos veintidós.", ["primer", "sorteo", "39,", "guerra.", "922."], "El primer sorteo fue en mayo del 39, un mes después de la guerra. Salió el número 922.", card=title("El primer número: 922", "Fuente: Grupo Social ONCE", "MAYO DE 1939"))]),
        story("fin", "España", [-3.7, 40, 2300], ["es"], [pin(MA, "MADRID")],
              [sc("linea78", "Más de 85 años", hitos=[["1938", "Nace|la ONCE", .3], ["1939", "Primer|sorteo", .9], ["Hoy", "Sigue en|la calle", 1.8]], marca=2)],
              [L("Más de ochenta y cinco años después, el cupón sigue en la calle.", ["85", "años", "cupón", "calle."], "Más de 85 años después, el cupón sigue en la calle.", card=title("Y ahí sigue", "Fuente: ONCE", "HOY"))]),
        story("q", "España", [-3.7, 40, 2100], ["es"], [pin(MA, "MADRID")],
              [sc("cupon102", "¿Te ha tocado?", num="???")],
              [L("¿Te ha tocado alguna vez? Te leo en comentarios.", ["tocado", "comentarios."], card=title("¿Te ha tocado?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🎟️ El cupón de los ciegos nació en plena Guerra Civil.\n\n• Antes ya había rifas callejeras de asociaciones de ciegos en varias regiones\n• El decreto que creó la ONCE se firmó en Burgos el 13 de diciembre de 1938, día de Santa Lucía\n• El primer sorteo fue el 8 de mayo de 1939 y salió el 922. Los cupones tenían tres cifras\n\n¿Te ha tocado alguna vez? 👇\n\nFuentes: ONCE, Grupo Social ONCE. Caricaturas y animaciones: G24.\n#once #cupon #guerracivil #historiadeespaña #g24",
}
