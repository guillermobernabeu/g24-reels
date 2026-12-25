# «El dinero que nunca llegó»: España y el Plan Marshall, 1948
# Fuentes (25-12-2026, por el buscador): The Globalist, Universidad de Barcelona (FilmHistoria), Marcial Pons (Ayer)
#  España fuera por la dictadura; Truman; Bienvenido, Mister Marshall (Berlanga)
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD, WAS = [-3.70, 40.42], [-77.04, 38.91]
TRU, FRA = "harry_truman", "franco_1940"
GUION = {
    "name": "extra_marshall",
    "cover_text": ["DINERO PARA", "MEDIA EUROPA", "Y ESPAÑA, NADA"],
    "cover_cast": [{"who": TRU, "x": 310, "gest": "explica"}, {"who": FRA, "x": 770, "gest": "duda"}],
    "hook": {"cam": [4, 46, 2000], "drift": [0, 0, 1.12], "countries": ["es", "fr", "it", "gb", "de"], "pins": [pin(MAD, "ESPAÑA", 0.6)],
             "media": [sc("reparto", "El reparto")],
             "lines": [L("Estados Unidos repartió millones para levantar Europa. A España no le tocó nada.", ["Unidos", "millones", "Europa.", "España", "nada."])]},
    "stories": [
        story("pla", "Washington", [-35, 46, 1200], ["us", "fr", "it", "gb", "de"], [pin(WAS, "WASHINGTON")],
              [sc("atril", "Harry Truman, 1948", who=TRU, fondo="us"), sc("reparto", "El Plan Marshall", at("pla2"), text="Plan Marshall")],
              [L("Después de la Segunda Guerra Mundial, Europa estaba en ruinas.", ["Guerra", "Europa", "ruinas."], card=title("Dinero para levantar Europa", "Fuente: The Globalist", "1948")),
               L("El presidente Truman puso en marcha una ayuda enorme. Se llamó Plan Marshall.", ["Truman", "ayuda", "Plan", "Marshall."])],
              [who(TRU, at("pla2", "Truman"), "Harry Truman", "Presidente de EE. UU.", "der", "explica")]),
        story("no", "Madrid", [-3.7, 41.2, 3200], ["es"], [pin(MAD, "MADRID")],
              [sc("atril", "Francisco Franco", who=FRA, fondo="es"), sc("puerta", "España, fuera", at("no2"), who=FRA)],
              [L("Pero España era una dictadura, y Franco había sido amigo de Hitler y Mussolini.", ["dictadura,", "Franco", "Hitler", "Mussolini."], card=title("Una dictadura, fuera del reparto", "Fuentes: The Globalist · Univ. de Barcelona", "MADRID")),
               L("Así que se quedó fuera. Y tardó mucho más en recuperarse.", ["fuera.", "tardó", "recuperarse."])],
              [who(FRA, at("no1", "Franco"), "Francisco Franco", "Dictador de España", "der", "duda", at("no2"))]),
        story("pel", "España", [-3.5, 40.8, 3600], ["es"], [pin(MAD, "MADRID")],
              [sc("pleno", "Un pueblo de fiesta", titulo="¡BIENVENIDOS!", sub="Todo el pueblo espera"), sc("pasan", "Y pasan de largo", at("pel2"))],
              [L("Berlanga lo convirtió en película. Un pueblo entero se disfraza de andaluz para recibir a los americanos.", ["Berlanga", "película.", "pueblo", "andaluz", "americanos."], card=title("Bienvenido, Mister Marshall", "Película de Luis García Berlanga", "CINE")),
               L("Y los coches pasan de largo.", ["coches", "largo."])]),
        story("q", "España", [4, 46, 2000], ["es", "fr", "it"], [],
              [sc("reparto", "El reparto", text="Plan Marshall")],
              [L("¿Has visto la película? Te leo en comentarios.", ["película?", "comentarios."], card=title("¿La has visto?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "💵 Estados Unidos repartió millones para levantar Europa. A España no le tocó nada.\n\n• Tras la Segunda Guerra Mundial, el presidente Truman impulsó el Plan Marshall\n• España era una dictadura y Franco había sido cercano a Hitler y Mussolini: se quedó fuera\n• Berlanga lo contó en «Bienvenido, Mister Marshall»: un pueblo entero se prepara para los americanos y los coches pasan de largo\n\n¿Has visto la película? 👇\n\nFuentes: The Globalist, Universidad de Barcelona. Caricaturas y animaciones: G24.\n#franco #planmarshall #cineespañol #historia #g24",
}
