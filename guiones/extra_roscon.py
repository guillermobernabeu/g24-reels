# «El roscón de Reyes lleva siglos escondiendo algo». Para el 5 o el 6 de enero
# Fuentes (25-12-2026, por el buscador): Euronews, El Debate, elDiario.es, El Comercio
#  Saturnales romanas; Navarra, 1361: «Rey de la Faba»; Felipe V populariza en España la moda francesa (s. XVIII); moneda en Francia; quien encuentra el haba paga
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

ROM, PAM, PAR, MAD = [12.5, 41.9], [-1.64, 42.81], [2.35, 48.86], [-3.7, 40.42]
FV = "felipe_v"
GUION = {
    "name": "extra_roscon",
    "cover_text": ["ROSCÓN DE REYES", "POR QUÉ HAY", "UN HABA DENTRO"],
    "cover_cast": [{"who": FV, "x": 540, "gest": "brazos"}],
    "hook": {"cam": [2, 41, 2100], "drift": [0, 0, 1.12], "countries": ["es", "fr", "it"], "pins": [pin(MAD, "ESPAÑA", 0.3)],
             "media": [sc("roscon", "Roscón de Reyes", dentro="haba", corta=2.0)],
             "lines": [L("El que encuentra el haba del roscón, paga. Pero durante siglos, el que la encontraba era el rey.", ["haba", "roscón,", "paga.", "rey."])]},
    "stories": [
        story("rom", "Roma", [10, 40.6, 2600], ["it"], [pin(ROM, "ROMA")],
              [sc("roscon", "En la antigua Roma", corta=99, text="Hace 2.000 años"), sc("pergamino", "Navarra, siglo XIV", at("rom2"), titulo="REY DEL HABA", sub="Navarra, 1361", flags=["es"], sellos=[{"text": "POR UN DÍA", "t": 2.6}])],
              [L("Se cree que viene de la antigua Roma, que en diciembre hacía tortas con higos, dátiles y miel.", ["Roma,", "diciembre", "higos,", "miel."], card=title("Una torta de los romanos", "Fuentes: Euronews · El Debate", "SATURNALES")),
               L("Y en Navarra, ya en mil trescientos sesenta y uno, nombraban rey por un día al niño que encontraba el haba.", ["Navarra,", "1361,", "rey", "niño", "haba."], "Y en Navarra, ya en 1361, nombraban rey por un día al niño que encontraba el haba.")]),
        story("fra", "Francia", [1, 44, 2300], ["fr", "es"], [pin(PAR, "PARÍS"), pin(MAD, "MADRID", 0.5)],
              [sc("roscon", "En Francia", dentro="moneda", corta=1.0), sc("atril", "Felipe V", at("fra2"), who=FV, fondo="liso")],
              [L("En Francia cambiaron el haba por una moneda.", ["Francia", "haba", "moneda."], card=title("De Francia a España", "Fuentes: El Debate · El Comercio", "SIGLO XVIII")),
               L("Y Felipe Quinto, un rey nacido en Versalles, puso de moda el roscón en España.", ["Felipe", "Versalles,", "moda", "España."], "Y Felipe V, un rey nacido en Versalles, puso de moda el roscón en España.")],
              [who(FV, at("fra2"), "Felipe V", "Rey de España", "der", "explica")]),
        story("hoy", "España", [-3.5, 39.6, 2800], ["es"], [pin(MAD, "MADRID")],
              [sc("roscon", "La figura", dentro="rey", corta=.8, text="Premio"), sc("roscon", "El haba", at("hoy2"), dentro="haba", corta=.6, who="chulapo", gest="explica", text="Te toca pagar")],
              [L("Hoy lleva las dos cosas. Si te toca la figura, corona.", ["2", "figura,", "corona."], "Hoy lleva las 2 cosas. Si te toca la figura, corona.", card=title("Corona o cuenta", "Fuente: elDiario.es", "6 DE ENERO")),
               L("Y si te toca el haba, pagas tú el roscón.", ["haba,", "pagas", "roscón."])]),
        story("q", "España", [-3.5, 40, 2300], ["es"], [pin(MAD, "ESPAÑA")],
              [sc("roscon", "¿Cómo lo quieres?", dentro="rey", corta=1.0)],
              [L("¿Con nata o sin nada? Te leo en comentarios.", ["nata", "nada?", "comentarios."], card=title("¿Con nata o sin nada?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "👑 El que encuentra el haba del roscón, paga. Pero durante siglos, el que la encontraba era el rey.\n\n• Se cree que viene de las tortas de diciembre de la antigua Roma\n• En Navarra, en 1361, nombraban rey por un día al niño que encontraba el haba\n• En Francia la cambiaron por una moneda\n• Felipe V puso de moda el roscón en España\n\n¿Con nata o sin nada? 👇\n\nFuentes: Euronews, El Debate, elDiario.es, El Comercio. Caricaturas y animaciones: G24.\n#roscondereyes #reyesmagos #navidad #curiosidades #g24",
}
