# «El país sin mar que tiene Armada»: Bolivia
# Fuentes (25-12-2026, por el buscador): BBC Mundo (en La Opinión), Wikipedia (Día del Mar, Bolivian Navy), eju.tv, Foreign Policy, La Gaceta
#  impuesto de 10 centavos, febrero de 1878; guerra del Pacífico 1879-1883; Día del Mar 23 de marzo; Armada en el Titicaca, 3.800 m; La Haya, 1-10-2018: Chile no está obligado a negociar
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

TIT, ANT = [-69.3, -15.9], [-70.4, -23.65]
GUION = {
    "name": "extra_bolivia",
    "cover_text": ["BOLIVIA", "UNA ARMADA", "SIN MAR"],
    "cover_cast": [{"who": "evo_morales", "x": 540, "gest": "explica"}],
    "hook": {"cam": [-66, -18, 1500], "drift": [0, 0, 1.2], "countries": ["bo"], "pins": [pin(TIT, "TITICACA", 0.5)],
             "media": [sc("lago", "La Armada de Bolivia", text="Lago Titicaca")],
             "lines": [L("Bolivia no tiene mar. Pero tiene marineros, barcos y una Armada de verdad.", ["Bolivia", "mar.", "marineros,", "Armada"])]},
    "stories": [
        story("cos", "Antofagasta", [-69.5, -22, 2200], ["bo", "cl", "pe"], [pin(ANT, "ANTOFAGASTA")],
              [sc("barcos", "Cuando Bolivia tenía costa", flag="bo", tierra="arena")],
              [L("Hace siglo y medio sí tenía costa. Allí estaba Antofagasta, que hoy es de Chile.", ["costa.", "Antofagasta,", "Chile."], card=title("Bolivia tuvo salida al mar", "Fuente: Wikipedia", "HASTA 1879"))]),
        story("imp", "La guerra", [-69, -21, 2000], ["bo", "cl", "pe"], [pin(ANT, "ANTOFAGASTA")],
              [sc("pergamino", "El impuesto de 1878", titulo="10 CENTAVOS", sub="Impuesto a una empresa chilena", flags=["bo", "cl"], sellos=[{"text": "GUERRA", "t": 3.2}]), sc("fortin", "Antofagasta, 1879", at("imp2"), who="", flag="cl", text="Costa perdida")],
              [L("Todo empezó por diez centavos. Bolivia puso ese impuesto a una empresa chilena que sacaba salitre.", ["10", "centavos.", "impuesto", "salitre."], "Todo empezó por 10 centavos. Bolivia puso ese impuesto a una empresa chilena que sacaba salitre.",
                 title("Una guerra por diez centavos", "Fuentes: eju.tv · Wikipedia", "1878 – 1883")),
               L("Hubo guerra, ganó Chile, y Bolivia se quedó sin mar.", ["guerra,", "Chile,", "Bolivia", "mar."])]),
        story("arm", "Lago Titicaca", [-69.2, -16.2, 3600], ["bo", "pe"], [pin(TIT, "TITICACA")],
              [sc("barcos", "La Armada de Bolivia", flag="bo"), sc("lago", "Lago Titicaca", at("arm1", "Titicaca,"), text="A 3.800 metros de altura"), sc("marcha", "Día del Mar, 23 de marzo", at("arm2"), flag="bo", text="Día del Mar")],
              [L("Aun así, conserva la Armada. Navega por ríos y por el lago Titicaca, a tres mil ochocientos metros de altura.", ["Armada.", "Titicaca,", "3.800", "metros"], "Aun así, conserva la Armada. Navega por ríos y por el lago Titicaca, a 3.800 metros de altura.",
                 title("Barcos a 3.800 metros de altura", "Fuentes: BBC Mundo · Foreign Policy", "HOY")),
               L("Y cada veintitrés de marzo celebra el Día del Mar.", ["23", "marzo", "Mar."], "Y cada 23 de marzo celebra el Día del Mar.")]),
        story("hay", "La Haya", [-66, -18, 1600], ["bo", "cl"], [],
              [sc("atril", "Evo Morales", who="evo_morales", fondo="bo")],
              [L("El presidente Evo Morales llevó a Chile a los tribunales. Y en dos mil dieciocho, perdió.", ["Evo", "Morales", "Chile", "2018,", "perdió."], "El presidente Evo Morales llevó a Chile a los tribunales. Y en 2018, perdió.",
                 title("La Haya da la razón a Chile", "Fuente: Wikipedia", "OCT 2018"))],
              [who("evo_morales", at("hay1", "Evo"), "Evo Morales", "Presidente de Bolivia (2006 – 2019)", "der", "explica")]),
        story("q", "Bolivia", [-66, -18, 1500], ["bo", "cl", "pe"], [],
              [sc("lago", "La Armada de Bolivia", who="evo_morales")],
              [L("¿Debería Chile darle una salida al mar? Te leo en comentarios.", ["Chile", "mar?", "comentarios."], card=title("¿Una salida al mar para Bolivia?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "⚓ Bolivia no tiene mar. Pero tiene Armada.\n\n• Hasta 1879 tenía costa en el Pacífico\n• Un impuesto de 10 centavos a una empresa chilena encendió la guerra\n• Ganó Chile y Bolivia se quedó sin mar\n• Hoy su Armada navega por ríos y por el lago Titicaca\n• En 2018, La Haya dio la razón a Chile\n\n¿Debería tener una salida al mar? 👇\n\nFuentes: BBC Mundo, Foreign Policy, eju.tv, Wikipedia. Caricaturas y animaciones: G24.\n#bolivia #chile #mar #historia #geopolitica #g24",
}
