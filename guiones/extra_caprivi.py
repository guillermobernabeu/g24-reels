# «Namibia tiene un brazo por culpa de un error de un alemán»
# Fuentes (26-12-2026, por el buscador): Wikipedia, Modern Ghana, Siyabona
#  1-7-1890, tratado de Heligoland-Zanzíbar; Leo von Caprivi; quería llegar al Zambeze y por él al Índico; las cataratas Victoria lo impiden, a unos 65-80 km del final de la franja (las fuentes varían: no se da cifra)
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

CAP, VIC, HEL = [22.6, -17.9], [25.86, -17.92], [7.89, 54.18]
P = "leo_caprivi"
GUION = {
    "name": "extra_caprivi",
    "cover_text": ["NAMIBIA, 1890", "UN PAÍS CON BRAZO", "POR UN ERROR"],
    "cover_cast": [{"who": P, "x": 540, "gest": "brazos"}],
    "hook": {"cam": [19, -20, 1300], "drift": [0, 0, 1.15], "countries": ["na"], "pins": [pin(CAP, "ESTE BRAZO", 0.3)],
             "media": [sc("atril", "Leo von Caprivi, 1890", who=P, fondo="liso")],
             "lines": [L("Namibia tiene un brazo rarísimo. Y es la metedura de pata de un alemán.", ["Namibia", "brazo", "rarísimo.", "metedura", "pata", "alemán."])]},
    "stories": [
        story("tra", "Namibia", [21, -20, 1500], ["na"], [pin(CAP, "FRANJA DE CAPRIVI")],
              [sc("duo", "El trato, 1890", a=P, b="percy_cox", na="Alemania", nb="Reino Unido"), sc("pergamino", "Julio de 1890", at("tra2"), titulo="TRATADO DE 1890", sub="Alemania y Reino Unido", flags=["de", "gb"], sello="FIRMADO", sello_t=1.4)],
              [L("Era mil ochocientos noventa, y los europeos se repartían África.", ["1890,", "europeos", "repartían", "África."], "Era 1890, y los europeos se repartían África.", card=title("El reparto de África", "Fuente: Wikipedia", "1890")),
               L("Alemania pidió esa tira de tierra a los ingleses, para llegar al río Zambeze.", ["Alemania", "tira", "ingleses,", "Zambeze."])]),
        story("rio", "Namibia", [26, -19, 1500], ["na"], [pin(CAP, "CAPRIVI"), pin(VIC, "CATARATAS VICTORIA", 0.5)],
              [sc("lista", "El plan", who=P, titulo="EL PLAN", filas=[["Río Zambeze", .4], ["Océano Índico", 1.5], ["Tanzania, alemana", 2.6]]), sc("cascada", "Las cataratas Victoria", at("rio2"), barco=1, text="Más de 100 metros")],
              [L("El plan era bajar en barco por el río, hasta la otra punta de África.", ["plan", "barco", "río,", "África."], card=title("El plan perfecto", "Fuente: Siyabona", "DE COSTA A COSTA")),
               L("Pero nadie miró bien el mapa. Un poco más abajo están las cataratas Victoria.", ["nadie", "mapa.", "cataratas", "Victoria."])]),
        story("nom", "Namibia", [21, -20, 1500], ["na"], [pin(CAP, "FRANJA DE CAPRIVI")],
              [sc("atril", "Le pusieron su nombre", who=P, fondo="liso")],
              [L("Para llegar al mar no sirvió. Y encima le pusieron su nombre: la franja de Caprivi.", ["mar", "nombre:", "Caprivi."], card=title("La franja de Caprivi", "Fuente: Wikipedia", "HOY, NAMIBIA"))]),
        story("q", "Namibia", [19, -20, 1300], ["na"], [pin(CAP, "ESTE BRAZO")],
              [sc("cascada", "¿Lo sabías?")],
              [L("¿Qué otro país tiene una forma rara? Te leo en comentarios.", ["país", "forma", "rara?", "comentarios."], card=title("¿Qué otro país es raro?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🗺️ Namibia tiene un brazo rarísimo. Y es la metedura de pata de un alemán.\n\n• En julio de 1890, Alemania consiguió del Reino Unido esa franja de tierra en el tratado de Heligoland-Zanzíbar\n• El canciller Leo von Caprivi quería llegar al río Zambeze y, por él, al océano Índico\n• El problema: río abajo están las cataratas Victoria, y no se puede navegar\n• La franja lleva su nombre\n\n¿Qué otro país tiene una forma rara? 👇\n\nFuentes: Wikipedia, Modern Ghana, Siyabona. Caricaturas y animaciones: G24.\n#namibia #mapas #geografia #curiosidades #g24",
}
