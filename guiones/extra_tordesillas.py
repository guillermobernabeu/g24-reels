# «Por qué en Brasil hablan portugués»: Tordesillas, 1494
# Fuentes (25-12-2026, por el buscador): World History Encyclopedia, Memoria Chilena, BBC Mundo (en Prensa Libre), Wikipedia
#  bula de 1493 (100 leguas); Juan II protesta; 7-6-1494, 370 leguas al oeste de Cabo Verde; Cabral llega a Brasil en 1500
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

TOR = [-5.0, 41.5]
GUION = {
    "name": "extra_tordesillas",
    "cover_text": ["1494", "UNA RAYA", "PARTIÓ EL MUNDO"],
    "cover_cast": [{"who": "isabel_catolica", "x": 310, "gest": "explica"}, {"who": "juan_ii_portugal", "x": 770, "gest": "duda"}],
    "hook": {"cam": [-45, -5, 1100], "drift": [0, 0, 1.2], "countries": ["br", "pt", "es"], "pins": [],
             "media": [sc("meridiano", "La raya de Tordesillas (croquis)", mueve=True)],
             "lines": [L("¿Por qué en Brasil hablan portugués y no español? Por una raya pintada en un pueblo de Valladolid.", ["Brasil", "portugués", "raya", "Valladolid."])]},
    "stories": [
        story("col", "Castilla y Portugal", [-5, 40, 2200], ["es", "pt"], [],
              [sc("duo", "El enfado", a="isabel_catolica", b="juan_ii_portugal", na="Isabel de Castilla", nb="Juan II", fondo="mar")],
              [L("Tras el viaje de Colón, Isabel y Fernando querían las tierras nuevas. Y Juan Segundo de Portugal, también.", ["Colón,", "Isabel", "Fernando", "Juan", "Portugal,"], "Tras el viaje de Colón, Isabel y Fernando querían las tierras nuevas. Y Juan II de Portugal, también.",
                 title("Dos reinos quieren lo mismo", "Fuente: World History Encyclopedia", "1493"))],
              [who("fernando_catolico", at("col1", "Fernando"), "Fernando de Aragón", "Rey Católico", "der", "explica")]),
        story("tor", "Tordesillas", [-5.0, 41.3, 4200], ["es", "pt"], [pin(TOR, "TORDESILLAS")],
              [sc("pergamino", "El tratado", titulo="TORDESILLAS", sub="7 de junio de 1494", flags=["es", "pt"], sellos=[{"text": "TRATO HECHO", "t": 2.4, "color": "verde"}]), sc("meridiano", "El reparto (croquis)", at("tor2"))],
              [L("En mil cuatrocientos noventa y cuatro se sentaron en Tordesillas y se repartieron el mundo.", ["1494", "Tordesillas", "mundo."], "En 1494 se sentaron en Tordesillas y se repartieron el mundo.", title("Se reparten el mundo", "Fuentes: Memoria Chilena · Wikipedia", "JUN 1494")),
               L("Lo que quedara al oeste de la raya, para Castilla. Lo del este, para Portugal.", ["oeste", "Castilla.", "este,", "Portugal."])]),
        story("mov", "Océano Atlántico", [-35, 5, 1050], ["br", "pt", "es"], [],
              [sc("meridiano", "La raya se mueve (croquis)", mueve=True)],
              [L("Portugal pidió mover la raya más al oeste. Parecía una tontería, era solo mar.", ["Portugal", "mover", "oeste.", "mar."], card=title("Portugal mueve la raya", "Fuente: World History Encyclopedia"))],
              [who("juan_ii_portugal", at("mov1", "Portugal"), "Juan II", "Rey de Portugal", "der", "senala")]),
        story("bra", "Brasil", [-48, -10, 1500], ["br"], [],
              [sc("barcos", "Cabral llega a Brasil", flag="pt")],
              [L("Pero en mil quinientos, el portugués Cabral llegó a Brasil. Y caía en su lado.", ["1500,", "Cabral", "Brasil.", "lado."], "Pero en 1500, el portugués Cabral llegó a Brasil. Y caía en su lado.", title("Brasil cae en el lado portugués", "Fuentes: BBC Mundo · Wikipedia", "1500"))]),
        story("q", "Brasil", [-50, -5, 1100], ["br", "pt"], [],
              [sc("meridiano", "La raya de Tordesillas (croquis)")],
              [L("¿Suerte, o Portugal ya lo sabía? Te leo en comentarios.", ["Suerte,", "sabía?", "comentarios."], card=title("¿Suerte o ya lo sabían?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🗺️ ¿Por qué en Brasil hablan portugués? Por una raya pintada en Tordesillas, un pueblo de Valladolid.\n\n• 1494: Castilla y Portugal se reparten el mundo con una raya en el Atlántico\n• Portugal pidió moverla más al oeste\n• 1500: Cabral llega a Brasil, que caía en su lado\n\n¿Suerte, o ya lo sabían? 👇\n\nFuentes: World History Encyclopedia, Memoria Chilena, BBC Mundo, Wikipedia. Caricaturas y animaciones: G24. Los mapas de la raya son croquis.\n#brasil #portugal #tordesillas #historia #curiosidades #g24",
}
