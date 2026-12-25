# Versión 4 de «Tregua de Navidad» (extra_tregua) para probar otro arranque, titular, texto y duración. Mismas fuentes que extra_tregua.
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

YPR = [2.89, 50.85]
UK, DE = "soldado_uk14", "soldado_de14"
IP = [pin(YPR, "IPRÉS")]
SRC = "Fuentes: Deutsche Welle · El Orden Mundial"
GUION = {
    "name": "extra_tregua_v4",
    "cover_text": ["UN DÍA, REGALOS", "LUEGO, DISPAROS", "NAVIDAD DE 1914"],
    "cover_cast": [{"who": UK, "x": 310, "gest": "duda"}, {"who": DE, "x": 770, "gest": "duda"}],
    "hook": {"cam": [5, 49.5, 2800], "drift": [0, 0, 1.12], "countries": ["gb", "de", "fr"], "pins": [pin(YPR, "IPRÉS", 0.4)],
             "media": [sc("tregua", "Diciembre de 1914", fase="regalos")],
             "lines": [L("Estos soldados se hicieron regalos por Navidad. Días después volvieron a dispararse.", ["regalos", "Navidad.", "después", "dispararse."])]},
    "stories": [
        story("gue", "Frente occidental", [4.5, 50, 3300], ["be", "gb", "de", "fr"], IP,
              [sc("tregua", "Las trincheras", fase="canto", a="", text="Primera Guerra Mundial"), sc("tregua", "Los dos bandos cantan", at("gue2"), fase="canto", text="Noche de paz")],
              [L("Era mil novecientos catorce. La guerra llevaba cinco meses, y las trincheras estaban muy cerca.", ["1914.", "5", "meses,", "trincheras", "cerca."], "Era 1914. La guerra llevaba 5 meses, y las trincheras estaban muy cerca.", title("Cinco meses de guerra", SRC, "DIC 1914")),
               L("Tan cerca que en Nochebuena un bando oyó cantar al otro. Y le contestó cantando.", ["Nochebuena", "cantar", "contestó", "cantando."])],
              [who(DE, at("gue2", "bando"), "Los alemanes", "Frente occidental", "der", "brazos")]),
        story("reg", "Iprés, Bélgica", [3.5, 50.6, 4300], ["be", "gb", "de"], IP,
              [sc("tregua", "Los regalos", fase="regalos", text="Tierra de nadie")],
              [L("Salieron sin armas y se dieron la mano. Se regalaron comida, tabaco y botones.", ["armas", "mano.", "comida,", "tabaco"], card=title("Regalos entre enemigos", SRC, "25 DIC 1914"))]),
        story("q", "Frente occidental", [5, 49.5, 2800], ["be", "gb", "de", "fr"], IP,
              [sc("tregua", "Se acaba la tregua", fase="regalos", a=UK, b=DE)],
              [L("Después la guerra siguió casi cuatro años más. ¿Cómo disparas a alguien que te ha hecho un regalo?", ["4", "años", "disparas", "regalo?"], "Después la guerra siguió casi 4 años más. ¿Cómo disparas a alguien que te ha hecho un regalo?", title("La guerra siguió casi 4 años", SRC, "1914-1918"))], drift=(0, 0, .92)),
    ],
    "post": "Por Navidad se hicieron regalos. Días después volvieron a dispararse 💔\n\nPasó en 1914, entre soldados alemanes y británicos, cerca de Iprés (Bélgica).\n\n¿Cómo disparas a alguien que te ha hecho un regalo? 👇\n\nFuentes: Deutsche Welle, El Orden Mundial. Animaciones: G24.\n#primeraguerramundial #historia #navidad #g24",
}
