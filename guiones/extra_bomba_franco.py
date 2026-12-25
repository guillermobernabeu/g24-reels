# «La bomba atómica de Franco»: Proyecto Islero, 1963-1987
# Fuentes (25-12-2026, por el buscador): Asclepio (CSIC), Ministerio de Defensa (memorias de Velarde), Valencia Plaza, Diari de Tarragona, BOE 31-12-1987 (TNP)
#  1963 encargo a Velarde; 1966 Palomares y aplazamiento de Franco (sanciones); reactivado en los 70; presión de EE. UU.; adhesión al TNP el 13-10-1987
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, clip, im, pin, sc, story, title, who

MAD, PAL = [-3.70, 40.42], [-1.80, 37.25]
GUION = {
    "name": "extra_bomba_franco",
    "cover_text": ["EL PLAN SECRETO", "LA BOMBA ATÓMICA", "DE FRANCO"],
    "cover_cast": [{"who": "franco_mayor", "x": 330, "gest": "quieto"}, {"who": "guillermo_velarde", "x": 770, "gest": "explica"}],
    "hook": {"cam": [-3.7, 40.2, 2600], "drift": [0, 0, 1.2], "countries": ["es"], "pins": [],
             "media": [sc("pizarra", "Proyecto secreto", who="guillermo_velarde")],
             "lines": [L("Franco tuvo un plan secreto para que España fabricara su propia bomba atómica.", ["secreto", "bomba", "atómica."])]},
    "stories": [
        story("pro", "Madrid", [-3.7, 40.4, 3000], ["es"], [pin(MAD, "MADRID")],
              [sc("pergamino", "El plan de 1963", titulo="PROYECTO ISLERO", sub="España, 1963", flags=["es"], sellos=[{"text": "SECRETO", "t": 1.6}]),
               sc("pizarra", "Velarde, físico y militar", at("pro2"), who="guillermo_velarde")],
              [L("Se llamaba Proyecto Islero, como el toro que mató a Manolete. Empezó en mil novecientos sesenta y tres.", ["Islero,", "toro", "1963."],
                 "Se llamaba Proyecto Islero, como el toro que mató a Manolete. Empezó en 1963.", title("Proyecto Islero, el plan secreto", "Fuentes: Asclepio (CSIC) · Defensa", "1963")),
               L("Se lo encargaron a un físico militar: Guillermo Velarde.", ["físico", "Guillermo", "Velarde."])],
              [who("guillermo_velarde", at("pro2", "Guillermo"), "Guillermo Velarde", "Físico y militar")]),
        story("pal", "Palomares, Almería", [-2.2, 38.0, 3600], ["es"], [pin(PAL, "PALOMARES")],
              [sc("bombas", "Palomares, 1966", nube=30), im("palomares_bomba2.jpg", "Una de aquellas bombas", "MARINA DE EE. UU.", at("pal2"))],
              [L("En mil novecientos sesenta y seis, a Estados Unidos se le cayeron cuatro bombas nucleares en Palomares.", ["1966,", "4", "Palomares."],
                 "En 1966, a Estados Unidos se le cayeron 4 bombas nucleares en Palomares.", title("La pista cayó del cielo", "Fuentes: Asclepio (CSIC) · Defensa", "1966")),
               L("Velarde estudió los restos. Según él, ahí encontró la clave de la bomba de hidrógeno.", ["restos.", "clave", "hidrógeno."])],
              [who("guillermo_velarde", at("pal2"), "Guillermo Velarde", "Físico y militar", "izq", "senala")]),
        story("fre", "Madrid", [-3.7, 40.4, 3200], ["es"], [pin(MAD, "MADRID")],
              [sc("pergamino", "La orden de Franco", titulo="PROYECTO ISLERO", sub="1966", flags=["es"], sellos=[{"text": "SECRETO", "t": -1}, {"text": "APLAZADO", "t": 1.3}])],
              [L("Pero Franco aplazó el plan. Temía que otro castigo económico hundiera a España.", ["Franco", "aplazó", "castigo"],
                 card=title("Franco lo frena por miedo al castigo", "Según las memorias de Velarde", "1966"))],
              [who("franco_mayor", at("fre1", "Franco"), "Francisco Franco", "Dictador de España", "der", "duda")]),
        story("fin", "Tarragona", [0.2, 41.0, 3400], ["es"], [pin([0.87, 40.95], "VANDELLÓS")],
              [sc("central", "El plutonio saldría de Vandellós"), sc("periodico", "Estados Unidos dice no", at("fin2"), titulo="EE. UU. PRESIONA", sello="SIN BOMBA", tachar=False, sello_t=.9), sc("pergamino", "El final del plan", at("fin3"), titulo="NO PROLIFERACIÓN", sub="Tratado nuclear", flags=["es"], sellos=[{"text": "SÍ, SIN BOMBA", "t": 2.2, "color": "verde"}])],
              [L("La idea volvió en los setenta. El plutonio saldría de una central nuclear de Tarragona.", ["volvió", "plutonio", "Tarragona."],
                 "La idea volvió en los 70. El plutonio saldría de una central nuclear de Tarragona.", title("La bomba que nunca se fabricó", "Fuentes: Valencia Plaza · BOE", "1987")),
               L("Pero Estados Unidos presionó para pararla.", ["Estados", "Unidos", "pararla."]),
               L("Y en mil novecientos ochenta y siete, España se sumó al tratado que le prohíbe tener armas nucleares.", ["1987,", "prohíbe"],
                 "Y en 1987, España se sumó al tratado que le prohíbe tener armas nucleares.")]),
        story("q", "España", [-3.7, 40.2, 2700], ["es"], [],
              [sc("duo", "¿Bomba sí o no?", a="franco_mayor", b="guillermo_velarde", na="Franco", nb="Velarde", obj="bomba")],
              [L("¿Debería España tener la bomba atómica? Te leo en comentarios.", ["España", "bomba", "comentarios."], card=title("¿España con bomba atómica?", "G24"))], drift=(0, 0, .94)),
    ],
    "post": "☢️ Franco tuvo un plan secreto para que España fabricara su propia bomba atómica.\n\n• Proyecto Islero, 1963\n• Lo dirigió Guillermo Velarde, físico y militar\n• Estudió los restos de las bombas de Palomares\n• Franco lo aplazó en 1966 por miedo a las sanciones\n• En 1987, España se sumó al tratado de no proliferación\n\n¿Debería España tener la bomba? 👇\n\nFuentes: Asclepio (CSIC), Ministerio de Defensa, Valencia Plaza, BOE. Caricaturas y animaciones: G24. Foto (Wikimedia Commons): U.S. Navy.\n#franco #historia #españa #bombaatomica #palomares #g24",
}
