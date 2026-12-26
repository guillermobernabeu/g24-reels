# «La película española que España escondió»
# Fuentes (26-12-2026, por el buscador): MoMA, Wexner Center, Diário de Notícias, FilmAffinity
#  Viridiana, Buñuel; Palma de Oro de 1961 (compartida); condenada por L'Osservatore Romano; prohibida; Franco quiso destruir las copias; pasó por mexicana; estreno en España en 1977
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

CAN, MAD = [7.02, 43.55], [-3.7, 40.42]
B, C = "luis_bunuel", "censor"
GUION = {
    "name": "extra_viridiana",
    "cover_text": ["BUÑUEL Y FRANCO, 1961", "GANÓ EN CANNES", "Y ESPAÑA LA PROHIBIÓ"],
    "cover_cast": [{"who": B, "x": 540, "gest": "duda"}],
    "hook": {"cam": [1, 43, 2000], "drift": [0, 0, 1.12], "countries": ["es", "fr"], "pins": [pin(CAN, "CANNES", 0.3)],
             "media": [sc("cine", "Cannes, 1961", titulo="VIRIDIANA", sub="Palma de Oro")],
             "lines": [L("Una película española ganó Cannes. Y Franco la prohibió.", ["española", "Cannes.", "Franco", "prohibió."])]},
    "stories": [
        story("que", "Francia", [1, 43, 2300], ["es", "fr"], [pin(CAN, "CANNES")],
              [sc("atril", "Luis Buñuel", who=B, fondo="liso")],
              [L("Era Viridiana, de Luis Buñuel. En mil novecientos sesenta y uno se llevó la Palma de Oro.", ["Viridiana,", "Buñuel.", "1961", "Palma", "Oro."], "Era Viridiana, de Luis Buñuel. En 1961 se llevó la Palma de Oro.", card=title("La Palma de Oro", "Fuente: Diário de Notícias", "CANNES, 1961"))]),
        story("pro", "España", [-1, 41, 2700], ["es"], [pin(MAD, "MADRID")],
              [sc("periodico", "Condenada", titulo="«ES UNA BLASFEMIA»", sello="CONDENADA", tachar=0), sc("lista", "La orden", at("pro2"), who=C, titulo="VIRIDIANA", filas=[["Prohibida", .2], ["Destruir copias", .9]])],
              [L("Pero el periódico del Vaticano dijo que era una blasfemia.", ["Vaticano", "blasfemia."], card=title("De premio a pecado", "Fuentes: DN · Wexner Center", "LA PROHIBICIÓN")),
               L("La prohibieron. Y Franco intentó destruir todas las copias.", ["prohibieron.", "Franco", "destruir", "copias."])]),
        story("mex", "España", [-1, 41, 2700], ["es"], [pin(MAD, "MADRID")],
              [sc("lata85", "Cambio de país", cambia=1.6, text="De España a México")],
              [L("Durante años la hicieron pasar por mexicana. Como si España no tuviera nada que ver.", ["mexicana.", "España"], card=title("Ya no era española", "Fuente: FilmAffinity", "DURANTE AÑOS"))]),
        story("fin", "España", [-1, 41, 2700], ["es"], [pin(MAD, "MADRID")],
              [sc("cine", "Por fin", titulo="VIRIDIANA", sub="Estreno: 1977", text="16 años después")],
              [L("Aquí no se estrenó hasta mil novecientos setenta y siete. Franco ya había muerto.", ["1977.", "Franco", "muerto."], "Aquí no se estrenó hasta 1977. Franco ya había muerto.", card=title("Dieciséis años tarde", "Fuente: MoMA", "1977"))]),
        story("q", "España", [-1, 41, 2200], ["es"], [pin(MAD, "MADRID")],
              [sc("cine", "¿La has visto?", titulo="¿LA HAS VISTO?", sub="Viridiana, 1961")],
              [L("¿La has visto? Te leo en comentarios.", ["visto?", "comentarios."], card=title("¿La has visto?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🎬 Una película española ganó Cannes. Y Franco la prohibió.\n\n• «Viridiana», de Luis Buñuel, compartió la Palma de Oro de 1961\n• L'Osservatore Romano, el periódico del Vaticano, la condenó por blasfema\n• El régimen la prohibió y quiso destruir las copias\n• Durante años se hizo pasar por mexicana (era una coproducción)\n• En España no se estrenó hasta 1977\n\n¿La has visto? 👇\n\nFuentes: MoMA, Wexner Center, Diário de Notícias, FilmAffinity. Caricaturas y animaciones: G24.\n#buñuel #viridiana #cineespañol #censura #g24",
}
