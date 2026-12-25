# Versión 2 de «Tregua de Navidad» (extra_tregua) para probar otro arranque, titular, texto y duración. Mismas fuentes que extra_tregua.
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

YPR = [2.89, 50.85]
UK, DE = "soldado_uk14", "soldado_de14"
IP = [pin(YPR, "IPRÉS")]
SRC = "Fuentes: Deutsche Welle · El Orden Mundial"
GUION = {
    "name": "extra_tregua_v2",
    "cover_text": ["EN PLENA GUERRA", "JUGARON AL FÚTBOL", "CON EL ENEMIGO"],
    "cover_cast": [{"who": UK, "x": 310, "gest": "brazos"}, {"who": DE, "x": 770, "gest": "saluda"}],
    "hook": {"cam": [4, 50.5, 3300], "drift": [0, 0, 1.12], "countries": ["gb", "de"], "pins": [pin(YPR, "IPRÉS", 0.4)],
             "media": [sc("tregua", "El partido de 1914", fase="balon")],
             "lines": [L("¿Jugarías al fútbol con tu enemigo en plena guerra? En mil novecientos catorce, algunos lo hicieron.", ["fútbol", "enemigo", "guerra?", "1914,"], "¿Jugarías al fútbol con tu enemigo en plena guerra? En 1914, algunos lo hicieron.")]},
    "stories": [
        story("nav", "Iprés, Bélgica", [4.5, 50.5, 3600], ["be", "gb", "de"], IP,
              [sc("tregua", "Navidad en las trincheras", fase="canto", text="Primera Guerra Mundial"), sc("tregua", "Salen de las trincheras", at("nav1", "disparar"), fase="regalos")],
              [L("Era Navidad, en la Primera Guerra Mundial. Alemanes y británicos dejaron de disparar y salieron de las trincheras.", ["Navidad,", "Alemanes", "británicos", "disparar"], card=title("Alemanes y británicos dejan de disparar", SRC, "DIC 1914"))],
              [who(DE, at("nav1", "Alemanes"), "Los alemanes", "Frente occidental", "der", "brazos")]),
        story("reg", "Iprés, Bélgica", [3.5, 50.6, 4300], ["be", "gb", "de"], IP,
              [sc("tregua", "Los regalos", fase="regalos", text="Tierra de nadie"), sc("tregua", "El balón", at("reg2"), fase="balon")],
              [L("Se dieron la mano. Se regalaron comida, tabaco y botones.", ["mano.", "comida,", "tabaco", "botones."], card=title("Regalos entre enemigos", SRC, "25 DIC 1914")),
               L("Y en algunos sitios apareció un balón. Y se pusieron a jugar, sin más, con el enemigo.", ["balón.", "jugar,", "enemigo."])]),
        story("q", "Iprés, Bélgica", [4, 50.5, 2700], ["gb", "de"], IP,
              [sc("tregua", "El partido de 1914", fase="balon")],
              [L("A los pocos días volvieron los disparos. ¿Tú habrías salido a jugar?", ["disparos.", "salido", "jugar?"], card=title("¿Habrías salido a jugar?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "⚽ En plena guerra, jugaron al fútbol con el enemigo.\n\nNavidad de 1914, cerca de Iprés, en Bélgica. Alemanes y británicos dejaron de disparar, se hicieron regalos y en algunos sitios hasta sacaron un balón.\n\n¿Tú habrías salido a jugar? 👇\n\nFuentes: Deutsche Welle, El Orden Mundial. Animaciones: G24.\n#futbol #navidad #historia #g24",
}
