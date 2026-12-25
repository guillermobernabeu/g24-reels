# Versión 5 de «Tregua de Navidad» (extra_tregua) para probar otro arranque, titular, texto y duración. Mismas fuentes que extra_tregua.
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

YPR = [2.89, 50.85]
UK, DE = "soldado_uk14", "soldado_de14"
IP = [pin(YPR, "IPRÉS")]
SRC = "Fuentes: Deutsche Welle · El Orden Mundial"
GUION = {
    "name": "extra_tregua_v5",
    "cover_text": ["ESTÁS EN LA GUERRA", "Y EL ENEMIGO CANTA", "¿QUÉ HACES?"],
    "cover_cast": [{"who": DE, "x": 540, "gest": "brazos", "mouth": "o"}],
    "hook": {"cam": [2.89, 50.85, 4200], "drift": [0, 0, 1.18], "countries": ["be", "de"], "pins": [pin(YPR, "TÚ ESTÁS AQUÍ", 0.3)],
             "media": [sc("tregua", "Enfrente, el enemigo", fase="canto", a="")],
             "lines": [L("Imagina que estás en una trinchera, de noche, con frío. Y de repente oyes cantar al enemigo.", ["trinchera,", "noche,", "frío.", "cantar", "enemigo."])]},
    "stories": [
        story("bri", "Iprés, Bélgica", [4.5, 50.5, 3600], ["be", "gb", "de"], IP,
              [sc("tregua", "Un británico escucha", fase="canto", b="", text="Nochebuena de 1914"), sc("tregua", "Las trincheras alemanas", at("bri1", "alemanes"), fase="canto", a=""), sc("tregua", "Los dos bandos cantan", at("bri2"), fase="canto", text="Noche de paz")],
              [L("Eso les pasó a los británicos en la Nochebuena de mil novecientos catorce. Enfrente, los alemanes habían puesto arbolitos y cantaban villancicos.", ["británicos", "Nochebuena", "1914.", "alemanes", "arbolitos"], "Eso les pasó a los británicos en la Nochebuena de 1914. Enfrente, los alemanes habían puesto arbolitos y cantaban villancicos.", title("Villancicos en la trinchera de enfrente", SRC, "24 DIC 1914")),
               L("¿Y qué hicieron? Contestar con otro villancico.", ["hicieron?", "Contestar", "villancico."])],
              [who(UK, at("bri1", "británicos"), "Los británicos", "Frente occidental", "der", "duda", at("bri1", "alemanes")), who(UK, at("bri2", "Contestar"), "Los británicos", "Frente occidental", "der", "brazos")]),
        story("sal", "Iprés, Bélgica", [3.5, 50.6, 4300], ["be", "gb", "de"], IP,
              [sc("tregua", "Los regalos", fase="regalos", text="Tierra de nadie"), sc("tregua", "El balón", at("sal2"), fase="balon")],
              [L("Y luego empezaron a salir sin armas, de los dos lados.", ["salir", "armas,", "dos", "lados."], card=title("Salieron sin armas", SRC, "25 DIC 1914")),
               L("Se dieron la mano, se hicieron regalos y algunos hasta jugaron al fútbol.", ["mano,", "regalos", "fútbol."])]),
        story("fin", "Frente occidental", [5, 49.5, 2800], ["be", "gb", "de", "fr"], IP,
              [sc("tregua", "La tregua de Navidad", fase="regalos", a=UK, b=DE)],
              [L("Se calcula que participaron unos cien mil soldados. A los pocos días volvieron los disparos.", ["100.000", "soldados.", "disparos."], "Se calcula que participaron unos 100.000 soldados. A los pocos días volvieron los disparos.", title("Unos 100.000 soldados", SRC, "NAVIDAD DE 1914"))]),
        story("q", "Iprés, Bélgica", [4, 50.5, 2700], ["gb", "de"], IP,
              [sc("tregua", "Navidad de 1914", fase="canto")],
              [L("Y tú, ¿habrías salido el primero?", ["tú,", "salido", "primero?"], card=title("¿Habrías salido el primero?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "Estás en una trinchera, de noche, y oyes cantar al enemigo. ¿Qué haces? 🎶\n\nLes pasó a los soldados británicos en la Nochebuena de 1914. Contestaron con otro villancico y acabaron saliendo sin armas a darse la mano.\n\n¿Habrías salido el primero? 👇\n\nFuentes: Deutsche Welle, El Orden Mundial. Animaciones: G24.\n#historia #nochebuena #navidad #primeraguerramundial #g24",
}
