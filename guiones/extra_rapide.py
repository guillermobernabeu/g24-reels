# «El avión de falsos turistas que recogió a Franco»: Dragon Rapide, julio de 1936
# Fuentes (25-12-2026, por el buscador): Wikipedia (Cecil Bebb, Luis Bolín), The Vintage News, VSCW
#  Bolín (ABC) fleta el avión en Croydon con dinero de Juan March; piloto Bebb, con Pollard, su hija Diana y Dorothy Watson como turistas; Franco llega a Tetuán el 19-7; el avión se le regaló y está en el Museo del Aire
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

LON, LPA, TET, MAD = [-0.12, 51.37], [-15.42, 28.1], [-5.37, 35.57], [-3.8, 40.37]
GUION = {
    "name": "extra_rapide",
    "cover_text": ["JULIO DE 1936", "LOS FALSOS TURISTAS", "QUE RECOGIERON A FRANCO"],
    "cover_cast": [{"who": "cecil_bebb", "x": 310, "gest": "saluda"}, {"who": "franco_1940", "x": 770, "gest": "duda"}],
    "hook": {"cam": [-7, 40, 8500], "drift": [0, 0, 1.12], "countries": ["es", "gb"], "pins": [pin(LON, "LONDRES", 0.3), pin(LPA, "CANARIAS", 1.2)],
             "media": [sc("avion", "El Dragon Rapide", text="Julio de 1936")],
             "lines": [L("La Guerra Civil empezó con un avión lleno de falsos turistas ingleses.", ["Guerra", "Civil", "falsos", "turistas"])]},
    "stories": [
        story("pla", "Londres", [-5, 44, 8000], ["es", "gb"], [pin(LON, "LONDRES"), pin(LPA, "CANARIAS", at("pla1", "Canarias"))],
              [sc("atril", "Francisco Franco, 1936", who="franco_1940", fondo="es"), sc("duo", "El encargo", at("pla2"), a="luis_bolin", b="cecil_bebb", na="Bolín", nb="Bebb", fondo="vagon")],
              [L("Julio de mil novecientos treinta y seis. Franco está en Canarias, y los golpistas lo quieren en Marruecos.", ["1936.", "Franco", "Canarias,", "Marruecos."], "Julio de 1936. Franco está en Canarias, y los golpistas lo quieren en Marruecos.",
                 title("Hacía falta un avión discreto", "Fuentes: Wikipedia · VSCW", "JUL 1936")),
               L("El periodista Luis Bolín alquila un avión en Londres. Lo paga el banquero Juan March.", ["Bolín", "avión", "Londres.", "March."])],
              [who("franco_1940", at("pla1", "Franco"), "Francisco Franco", "General, en Canarias", "der", "duda", at("pla2")), who("luis_bolin", at("pla2", "Luis"), "Luis Bolín", "Periodista", "der", "explica")]),
        story("vue", "Océano Atlántico", [-8, 39, 8000], ["es", "gb"], [pin(LON, "LONDRES"), pin(LPA, "CANARIAS", at("vue2"))],
              [sc("avion", "De Londres a Canarias", who="cecil_bebb", text="De vacaciones"), sc("avion", "Vuelo a Canarias", at("vue2"), text="Nadie sospecha")],
              [L("Para no levantar sospechas, el piloto lleva a dos chicas y a un señor, como si fueran de vacaciones.", ["sospechas,", "2", "vacaciones."], "Para no levantar sospechas, el piloto lleva a 2 chicas y a un señor, como si fueran de vacaciones.", title("Dos chicas de vacaciones", "Fuentes: The Vintage News · Wikipedia", "11 JUL 1936")),
               L("Y funciona. El avión llega a Canarias sin que nadie pregunte mucho.", ["funciona.", "Canarias"])],
              [who("cecil_bebb", at("vue1", "piloto"), "Cecil Bebb", "Piloto británico", "der", "saluda", at("vue2"))]),
        story("tet", "Tetuán", [-9, 33.5, 6500], ["es"], [pin(LPA, "CANARIAS"), pin(TET, "TETUÁN", at("tet1", "Tetuán"))],
              [sc("avion", "De Canarias a Tetuán", fondo="noche"), sc("avion", "Llegada a Tetuán", at("tet1", "Tetuán"), fondo="arena", who="franco_1940", text="19 de julio de 1936"), sc("avion", "El avión, hoy", at("tet2"), fondo="arena", text="Museo del Aire, Madrid")],
              [L("Franco sube, y el diecinueve de julio aterriza en Tetuán para ponerse al frente del ejército de África.", ["Franco", "19", "Tetuán", "África."], "Franco sube, y el 19 de julio aterriza en Tetuán para ponerse al frente del ejército de África.",
                 title("Franco llega a Tetuán", "Fuente: Wikipedia", "19 JUL 1936")),
               L("Años después le regalaron el avión. Hoy está en un museo de Madrid.", ["regalaron", "avión.", "museo", "Madrid."])]),
        story("q", "Madrid", [-5, 39.5, 6200], ["es"], [pin(MAD, "MUSEO DEL AIRE")],
              [sc("avion", "El Dragon Rapide", text="Dragon Rapide")],
              [L("¿Lo has visto en el museo? Te leo en comentarios.", ["museo?", "comentarios."], card=title("¿Has visto este avión?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "✈️ La Guerra Civil empezó con un avión lleno de falsos turistas ingleses.\n\n• En julio de 1936 Franco estaba en Canarias y los golpistas lo querían en Marruecos\n• El periodista Luis Bolín alquiló un avión en Londres, pagado por el banquero Juan March\n• A bordo iban dos chicas y un señor, como si fueran de vacaciones\n• Franco llegó a Tetuán el 19 de julio. El avión está hoy en un museo de Madrid\n\n¿Lo has visto? 👇\n\nFuentes: Wikipedia, The Vintage News, VSCW. Caricaturas y animaciones: G24.\n#historia #guerracivil #franco #curiosidades #g24",
}
