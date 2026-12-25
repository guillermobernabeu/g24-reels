# «El piloto que bombardeó Berlín con caramelos»: Gail Halvorsen
# Fuentes (25-12-2026, por el buscador): NPR, Military Times, OnCuba, Cleveland.com
#  bloqueo de Berlín Occidental, junio de 1948 a 1949; más de 2 millones de toneladas; pañuelos como paracaídas; avisaba moviendo las alas; murió en 2022 con 101 años
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

BER = [13.4, 52.52]
H, ST = "gail_halvorsen", "iosif_stalin"
GUION = {
    "name": "extra_caramelos",
    "cover_text": ["BERLÍN, 1948", "BOMBARDEO", "DE CARAMELOS"],
    "cover_cast": [{"who": H, "x": 540, "gest": "brazos"}],
    "hook": {"cam": [12, 49.5, 2300], "drift": [0, 0, 1.12], "countries": ["de"], "pins": [pin(BER, "BERLÍN", 0.3)],
             "media": [sc("caramelos", "Berlín, 1948")],
             "lines": [L("Este piloto bombardeó Berlín. Pero con chocolate y caramelos.", ["piloto", "Berlín.", "chocolate", "caramelos."])]},
    "stories": [
        story("blo", "Berlín", [12, 50, 2900], ["de"], [pin(BER, "BERLÍN")],
              [sc("duo", "La pelea por Berlín", a=ST, b="harry_truman", na="Stalin", nb="Truman"), sc("caramelos", "Todo por el aire", at("blo2"), text="Más de un año")],
              [L("En mil novecientos cuarenta y ocho, Stalin cerró las carreteras y los trenes a la mitad oeste de Berlín.", ["1948,", "Stalin", "cerró", "Berlín."], "En 1948, Stalin cerró las carreteras y los trenes a la mitad oeste de Berlín.", card=title("Berlín se queda aislada", "Fuentes: NPR · OnCuba", "JUN 1948")),
               L("Durante más de un año, la comida y el carbón llegaron en avión.", ["año,", "comida", "carbón", "avión."])]),
        story("pil", "Berlín", [12.4, 50.4, 3300], ["de"], [pin(BER, "BERLÍN")],
              [sc("caramelos", "Paracaídas de pañuelo", cerca=True), sc("lista", "La señal", at("pil2"), who=H, titulo="PARA AVISAR", filas=[["Mueve las alas", .8], ["Caen pañuelos", 2.0], ["¡Chocolate!", 3.0]])],
              [L("Un piloto estadounidense, Gail Halvorsen, vio a los niños junto a la valla y les prometió dulces.", ["piloto", "Halvorsen,", "niños", "dulces."], card=title("El piloto de los caramelos", "Fuentes: Military Times · NPR", "GAIL HALVORSEN")),
               L("Los ataba a un pañuelo, como un paracaídas. Y para avisar, movía las alas del avión.", ["pañuelo,", "paracaídas.", "alas"])],
              [who(H, at("pil1", "Gail"), "Gail Halvorsen", "Piloto de Estados Unidos", "der", "brazos", until=at("pil2"))]),
        story("fin", "Berlín", [12, 50, 2800], ["de"], [pin(BER, "BERLÍN")],
              [sc("periodico", "El final", titulo="BERLÍN, ABIERTA", sello="1949", tachar=False), sc("caramelos", "Otros pilotos se sumaron", at("fin2"), cerca=True, who=H)],
              [L("Otros pilotos le copiaron. Y en mil novecientos cuarenta y nueve, Stalin abrió el paso.", ["copiaron.", "1949,", "Stalin", "abrió"], "Otros pilotos le copiaron. Y en 1949, Stalin abrió el paso.", card=title("Se acaba el bloqueo", "Fuentes: OnCuba · NPR", "1949")),
               L("Halvorsen volvió a Berlín ya de abuelo. Murió en dos mil veintidós, con ciento un años.", ["volvió", "Berlín", "2022,", "101"], "Halvorsen volvió a Berlín ya de abuelo. Murió en 2022, con 101 años.")]),
        story("q", "Berlín", [12, 49.5, 2300], ["de"], [pin(BER, "BERLÍN")],
              [sc("caramelos", "El piloto de los caramelos")],
              [L("¿Conocías esta historia? Te leo en comentarios.", ["historia?", "comentarios."], card=title("¿La conocías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🍫 Este piloto bombardeó Berlín. Pero con chocolate y caramelos.\n\n• En 1948, Stalin cerró carreteras y trenes a la mitad oeste de Berlín, y todo tuvo que llegar en avión\n• Gail Halvorsen ataba dulces a pañuelos y los soltaba para los niños\n• Para avisar, movía las alas del avión\n• Murió en 2022, con 101 años\n\n¿Conocías esta historia? 👇\n\nFuentes: NPR, Military Times, OnCuba. Caricaturas y animaciones: G24.\n#berlin #guerrafria #historia #curiosidades #g24",
}
