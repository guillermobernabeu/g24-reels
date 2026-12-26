# «La isla argentina rodeada de Uruguay»
# Fuentes (26-12-2026, por el buscador): Diario UNO, Presidencia de Uruguay, Wikipedia
#  Martín García: a 37,5 km de la costa argentina y 3,5 de la uruguaya; acuerdo de 1973: argentina, solo reserva natural; Timoteo Domínguez emerge en los 60 y se une en los 80: única frontera seca entre los dos países
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAR = [-58.25, -34.18]
C = "conductora"
GUION = {
    "name": "extra_martingarcia",
    "cover_text": ["ARGENTINA Y URUGUAY", "UNA FRONTERA", "QUE NACIÓ SOLA"],
    "cover_cast": [{"who": C, "x": 540, "gest": "brazos"}],
    "hook": {"cam": [-60, -34, 1300], "drift": [0, 0, 1.15], "countries": ["ar", "uy"], "pins": [pin(MAR, "MARTÍN GARCÍA", 0.3)],
             "media": [sc("martin", "Río de la Plata", junta=.8)],
             "lines": [L("Argentina y Uruguay no se tocaban por tierra. Hasta que creció una isla.", ["Argentina", "Uruguay", "tierra.", "creció", "isla."])]},
    "stories": [
        story("mar", "Argentina", [-60, -34, 1500], ["ar", "uy"], [pin(MAR, "MARTÍN GARCÍA")],
              [sc("lista", "Isla Martín García", who=C, titulo="LA DISTANCIA", filas=[["A Argentina: 37 km", .6], ["A Uruguay: 3,5 km", 2.0]])],
              [L("La isla Martín García es de Argentina. Pero está pegada a la costa de Uruguay.", ["Martín", "García", "Argentina.", "pegada", "Uruguay."], card=title("Lejos de su país", "Fuente: Diario UNO", "RÍO DE LA PLATA"))]),
        story("acu", "Argentina", [-60, -34, 1500], ["ar", "uy"], [pin(MAR, "MARTÍN GARCÍA")],
              [sc("pergamino", "El acuerdo", titulo="TRATADO DE 1973", sub="Argentina y Uruguay", flags=["ar", "uy"], sello="PARQUE NATURAL", sello_t=2.4)],
              [L("Discutieron por ella muchos años. En mil novecientos setenta y tres la dejaron para Argentina, pero solo como parque natural.", ["Discutieron", "1973", "Argentina,", "parque", "natural."], "Discutieron por ella muchos años. En 1973 la dejaron para Argentina, pero solo como parque natural.", card=title("Argentina, con condición", "Fuente: Diario UNO", "1973"))]),
        story("tim", "Uruguay", [-60, -34, 1500], ["ar", "uy"], [pin(MAR, "MARTÍN GARCÍA")],
              [sc("martin", "La isla nueva", junta=1.8), sc("martin", "La frontera", at("tim2"), raya=1, text="Unos metros de frontera")],
              [L("Y entonces, el barro del río formó otra isla al lado. Esa era de Uruguay. Y creció tanto que se juntaron.", ["barro", "río", "otra", "Uruguay.", "juntaron."], card=title("Una isla de barro", "Fuente: Wikipedia", "AÑOS 60 – 80")),
               L("Ahí está ahora la única frontera de tierra entre los dos países.", ["única", "frontera", "tierra", "países."])]),
        story("q", "Argentina", [-60, -34, 1300], ["ar", "uy"], [pin(MAR, "MARTÍN GARCÍA")],
              [sc("martin", "¿Lo sabías?", raya=1)],
              [L("¿Conocías esta frontera? Te leo en comentarios.", ["frontera?", "comentarios."], card=title("¿La conocías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🏝️ Argentina y Uruguay no se tocaban por tierra. Hasta que creció una isla.\n\n• Martín García es una isla argentina en el Río de la Plata, a unos 3,5 kilómetros de Uruguay y a más de 37 de la costa argentina\n• En 1973 los dos países acordaron que era argentina, solo como reserva natural\n• Los sedimentos del río formaron al lado otra isla, Timoteo Domínguez, que es uruguaya\n• En los años ochenta se unieron. Es la única frontera de tierra entre los dos países\n\n¿La conocías? 👇\n\nFuentes: Diario UNO, Presidencia de Uruguay, Wikipedia. Animaciones: G24.\n#argentina #uruguay #fronteras #mapas #g24",
}
