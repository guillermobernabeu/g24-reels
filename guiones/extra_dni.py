# «El DNI número 1 de España»
# Fuentes (25-12-2026, por el buscador): Wikipedia (National Identity Card, Spain), Vozpópuli, Tododisca
#  decreto de 1944, primer carné en marzo de 1951; 1 Franco, 2 Carmen Polo, 3 su hija; 4-9 libres; 10-99 familia real (10 Juan Carlos, 11 Sofía, 15 Felipe VI); 13 sin asignar por superstición; los números no se heredan
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD = [-3.7, 40.42]
F, CP, FE = "franco_mayor", "carmen_polo", "felipe_vi"
N3 = {"1": "FRANCO", "2": "SU MUJER", "3": "SU HIJA"}
N = {**N3, "10": "J. CARLOS", "11": "SOFÍA", "15": "FELIPE VI"}
GUION = {
    "name": "extra_dni",
    "cover_text": ["¿QUIÉN TIENE EL", "DNI NÚMERO 1", "DE ESPAÑA?"],
    "cover_cast": [{"who": F, "x": 300, "gest": "explica"}, {"who": FE, "x": 780, "gest": "brazos"}],
    "hook": {"cam": [-3.7, 39.6, 2400], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "MADRID", 0.3)],
             "media": [sc("carne", "El primer carné", who=F, num=1, nombre="FRANCISCO FRANCO")],
             "lines": [L("El DNI número uno de España fue para Franco. Y hay un número que no quiso nadie.", ["DNI", "1", "Franco.", "nadie."], "El DNI número 1 de España fue para Franco. Y hay un número que no quiso nadie.")]},
    "stories": [
        story("pri", "Madrid", [-3.7, 39.4, 3300], ["es"], [pin(MAD, "MADRID")],
              [sc("pergamino", "El decreto", titulo="CARNÉ PARA TODOS", sub="Decreto de 1944", flags=["es", "es"], sellos=[{"text": "1951", "t": 2.6}]), sc("carne", "El número 2", at("pri2"), who=CP, num=2, nombre="CARMEN POLO"), sc("numeros", "Los primeros números", at("pri2", "tres"), de=N3)],
              [L("El carné se aprobó en mil novecientos cuarenta y cuatro, pero el primero no se hizo hasta mil novecientos cincuenta y uno.", ["1944,", "primero", "1951."], "El carné se aprobó en 1944, pero el primero no se hizo hasta 1951.", card=title("El primer carné tardó siete años", "Fuentes: Wikipedia · Vozpópuli", "1944 – 1951")),
               L("El dos fue para su mujer, Carmen Polo. Y el tres, para su hija.", ["2", "Carmen", "Polo.", "3,", "hija."], "El 2 fue para su mujer, Carmen Polo. Y el 3, para su hija.")]),
        story("rey", "Madrid", [-3.7, 39.4, 3000], ["es"], [pin(MAD, "MADRID")],
              [sc("numeros", "Reservados", de=N), sc("carne", "El del rey", at("rey2"), who=FE, num=15, nombre="FELIPE VI")],
              [L("Del diez al noventa y nueve se guardaron para la familia real.", ["10", "99", "familia", "real."], "Del 10 al 99 se guardaron para la familia real.", card=title("Los números de la familia real", "Fuentes: Vozpópuli · Wikipedia", "DEL 10 AL 99")),
               L("Juan Carlos tiene el diez. Y Felipe Sexto, el quince.", ["Juan", "Carlos", "10.", "Felipe", "15."], "Juan Carlos tiene el 10. Y Felipe VI, el 15.")]),
        story("tre", "España", [-3.7, 39.4, 2800], ["es"], [pin(MAD, "MADRID")],
              [sc("numeros", "El que no quiso nadie", de=N, tacha={"13": .7}), sc("numeros", "Los que siguen libres", at("tre2"), de=N, tacha={"13": 0}, text="Del 4 al 9, sin dueño")],
              [L("El trece se lo saltaron, por superstición.", ["13", "superstición."], "El 13 se lo saltaron, por superstición.", card=title("El 13 no lo quiso nadie", "Fuente: Wikipedia", "SUPERSTICIÓN")),
               L("Y del cuatro al nueve siguen sin dueño.", ["4", "9", "dueño."], "Y del 4 al 9 siguen sin dueño.")]),
        story("mit", "España", [-3.7, 39.4, 2600], ["es"], [pin(MAD, "MADRID")],
              [sc("periodico", "Un bulo muy viejo", titulo="TU DNI ERA DE UN MUERTO", sello="FALSO", sello_t=1.4, tachar=False)],
              [L("Y una cosa más. Es mentira que te den el número de alguien que ha muerto. Cada número es para siempre.", ["mentira", "número", "muerto.", "siempre."], card=title("Los números no se heredan", "Fuente: Wikipedia", "FALSO"))]),
        story("q", "España", [-3.7, 39.6, 2400], ["es"], [pin(MAD, "MADRID")],
              [sc("numeros", "¿Lo querrías?", de=N, tacha={"13": .8})],
              [L("¿Tú te quedarías con el trece? Te leo en comentarios.", ["13?", "comentarios."], "¿Tú te quedarías con el 13? Te leo en comentarios.", card=title("¿Te quedarías con el 13?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🪪 El DNI número 1 de España fue para Franco. Y hay un número que no quiso nadie.\n\n• El 2 fue para su mujer, Carmen Polo, y el 3 para su hija\n• Del 10 al 99 se guardaron para la familia real: Juan Carlos tiene el 10 y Felipe VI, el 15\n• El 13 se lo saltaron por superstición\n• Es falso que te den el número de alguien que ha muerto\n\n¿Tú te quedarías con el 13? 👇\n\nFuentes: Wikipedia, Vozpópuli. Caricaturas y animaciones: G24.\n#dni #franco #curiosidades #historiadeespaña #g24",
}
