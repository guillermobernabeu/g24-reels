# «China y Nepal no se ponían de acuerdo con el Everest»
# Fuentes (26-12-2026, por el buscador): Público (EFE), La Nación, El Financiero, Lonely Planet
#  China medía la roca: 8.844,43 (2005); Nepal, con la nieve: 8.848; expediciones en 2019 (Nepal) y 2020 (China); anuncio conjunto del 8-12-2020: 8.848,86
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

EVE = [86.92, 27.99]
P = "oceanografo_mx"
GUION = {
    "name": "extra_everest",
    "cover_text": ["CHINA Y NEPAL", "¿CUÁNTO MIDE", "EL EVEREST?"],
    "cover_cast": [{"who": P, "x": 540, "gest": "duda"}],
    "hook": {"cam": [87, 28, 1700], "drift": [0, 0, 1.12], "countries": ["np", "cn"], "pins": [pin(EVE, "EVEREST", 0.3)],
             "media": [sc("everest83", "La montaña más alta")],
             "lines": [L("Durante años, el Everest medía una cosa en Nepal, y otra en China.", ["Everest", "Nepal,", "China."])]},
    "stories": [
        story("que", "Nepal", [87, 28, 2000], ["np", "cn"], [pin(EVE, "EVEREST")],
              [sc("everest83", "¿Hasta dónde se mide?", nieve=1)],
              [L("La montaña está justo en la frontera. Nepal contaba la nieve de arriba. China decía que no, que solo la roca.", ["frontera.", "Nepal", "nieve", "China", "roca."], card=title("¿Se cuenta la nieve?", "Fuente: Público", "EN LA FRONTERA"))]),
        story("pel", "China", [87, 28, 2000], ["np", "cn"], [pin(EVE, "EVEREST")],
              [sc("everest83", "Según China", cifra="8.844 m"), sc("everest83", "Según Nepal", at("pel2"), cifra="8.848 m")],
              [L("Para China, ocho mil ochocientos cuarenta y cuatro metros.", ["China,", "8.844", "metros."], "Para China, 8.844 metros.", card=title("Cuatro metros de pelea", "Fuente: La Nación", "DOS MEDIDAS")),
               L("Para Nepal, cuatro metros más.", ["Nepal,", "cuatro", "más."])]),
        story("fin", "Nepal", [87, 28, 2000], ["np", "cn"], [pin(EVE, "EVEREST")],
              [sc("everest83", "8 de diciembre de 2020", cifra="8.848,86 m", text="Con la nieve")],
              [L("En dos mil veinte dieron los dos la misma cifra. Con la nieve, y ochenta y seis centímetros más.", ["2020", "misma", "cifra.", "nieve,", "86"], "En 2020 dieron los dos la misma cifra. Con la nieve, y 86 centímetros más.", card=title("Por fin, la misma cifra", "Fuentes: Público · Lonely Planet", "DICIEMBRE DE 2020"))]),
        story("q", "Nepal", [87, 28, 1700], ["np", "cn"], [pin(EVE, "EVEREST")],
              [sc("everest83", "¿Tú contarías la nieve?", nieve=1)],
              [L("¿Tú contarías la nieve? Te leo en comentarios.", ["contarías", "nieve?", "comentarios."], card=title("¿La contarías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🏔️ Durante años, el Everest medía una cosa en Nepal, y otra en China.\n\n• La montaña está en la frontera entre los dos países\n• China contaba solo la roca: 8.844 metros\n• Nepal contaba también la nieve: 8.848\n• En diciembre de 2020 anunciaron juntos la misma cifra: 8.848,86 metros, con la nieve\n\n¿Tú contarías la nieve? 👇\n\nFuentes: Público, La Nación, Lonely Planet. Caricaturas y animaciones: G24.\n#everest #nepal #china #curiosidades #g24",
}
