# «Franco prohibió el carnaval y Cádiz le cambió el nombre»
# Fuentes (25-12-2026, por el buscador): Xataka, andalucia.com, Diario Bahía de Cádiz
#  orden circular del 3-2-1937; 1948: coros sin la palabra carnaval; Fiestas Típicas Gaditanas; 1977: vuelve
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

CAD = [-6.29, 36.53]
CHI, FRA = "chirigotero", "franco_1940"
GUION = {
    "name": "extra_carnaval",
    "cover_text": ["FRANCO PROHIBIÓ", "EL CARNAVAL", "Y CÁDIZ SE LA COLÓ"],
    "cover_cast": [{"who": CHI, "x": 310, "gest": "brazos"}, {"who": FRA, "x": 770, "gest": "duda"}],
    "hook": {"cam": [-5, 39.5, 3200], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(CAD, "CÁDIZ", 0.3)],
             "media": [sc("coplas", "El carnaval", sello="PROHIBIDO", sello_t=1.0)],
             "lines": [L("Franco prohibió el carnaval cuarenta años. Pero en Cádiz le buscaron la vuelta.", ["Franco", "prohibió", "carnaval", "40", "Cádiz"], "Franco prohibió el carnaval 40 años. Pero en Cádiz le buscaron la vuelta.")]},
    "stories": [
        story("pro", "España", [-4, 40, 3300], ["es"], [pin(CAD, "CÁDIZ")],
              [sc("pergamino", "La orden de 1937", titulo="SIN CARNAVAL", sub="3 de febrero de 1937", flags=["es"], sellos=[{"text": "PROHIBIDO", "t": 1.6}]), sc("atril", "Francisco Franco", at("pro2"), who=FRA, fondo="es")],
              [L("En plena Guerra Civil, en mil novecientos treinta y siete, el bando de Franco suspendió el carnaval.", ["Guerra", "1937,", "Franco", "carnaval."], "En plena Guerra Civil, en 1937, el bando de Franco suspendió el carnaval.", title("Una orden acaba con la fiesta", "Fuente: Xataka", "3 FEB 1937")),
               L("Máscaras, coplas y burlas al que manda no le hacían ninguna gracia.", ["Máscaras,", "burlas", "gracia."])],
              [who(FRA, at("pro1", "Franco"), "Francisco Franco", "Dictador de España", "der", "explica", at("pro2"))]),
        story("cad", "Cádiz", [-5.8, 37.8, 4300], ["es"], [pin(CAD, "CÁDIZ")],
              [sc("coplas", "A escondidas", solo=True, text="A puerta cerrada"), sc("coplas", "Las coplas vuelven a la calle", at("cad2"), text="1948"), sc("periodico", "El nombre permitido", at("cad3"), titulo="FIESTAS TÍPICAS", sello="GADITANAS", sello_t=1.2, tachar=False)],
              [L("En Cádiz siguieron cantando a puerta cerrada.", ["Cádiz", "cantando", "cerrada."], card=title("Todo menos llamarlo carnaval", "Fuente: andalucia.com", "CÁDIZ")),
               L("En mil novecientos cuarenta y ocho les dejaron salir a la calle, con una condición. No podían decir la palabra carnaval.", ["1948", "calle,", "condición.", "carnaval."], "En 1948 les dejaron salir a la calle, con una condición. No podían decir la palabra carnaval."),
               L("Así que lo llamaron Fiestas Típicas Gaditanas. Y colaban las burlas entre líneas.", ["Fiestas", "Típicas", "burlas"])],
              [who(CHI, at("cad1", "cantando"), "Los copleros", "Cádiz", "der", "brazos", at("cad2"))]),
        story("vue", "Cádiz", [-5.5, 38, 3900], ["es"], [pin(CAD, "CÁDIZ")],
              [sc("coplas", "Vuelve el carnaval", text="1977")],
              [L("El carnaval volvió con su nombre en mil novecientos setenta y siete.", ["carnaval", "nombre", "1977."], "El carnaval volvió con su nombre en 1977.", title("Vuelve con su nombre", "Fuente: andalucia.com", "1977"))]),
        story("q", "Cádiz", [-5, 39.5, 3200], ["es"], [pin(CAD, "CÁDIZ")],
              [sc("coplas", "El carnaval de Cádiz")],
              [L("¿Cádiz o Tenerife? Te leo en comentarios.", ["Cádiz", "Tenerife?", "comentarios."], card=title("¿Cádiz o Tenerife?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🎭 Franco prohibió el carnaval 40 años. En Cádiz le buscaron la vuelta.\n\n• En febrero de 1937, el bando de Franco suspendió el carnaval\n• En Cádiz siguieron cantando a puerta cerrada\n• En 1948 volvieron a la calle, sin poder usar la palabra «carnaval»: se llamaron Fiestas Típicas Gaditanas\n• En 1977 recuperó su nombre\n\n¿Cádiz o Tenerife? 👇\n\nFuentes: Xataka, andalucia.com. Caricaturas y animaciones: G24.\n#carnaval #cadiz #franco #historia #g24",
}
