# «Los 33 títulos nobiliarios que borró una ley»
# Fuentes (25-12-2026, por el buscador): Hola (24-10-2022), El Debate (19-7-2022), Wikipedia (Duke of Franco), El Independiente (21-7-2022), Ley 20/2022
#  33 títulos concedidos entre 1948 y 1978; ducados de Mola, Primo de Rivera, Calvo Sotelo; el de Franco lo creó Juan Carlos I en 1975 para Carmen Franco; suprimidos en octubre de 2022
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD = [-3.7, 40.42]
F, J, V = "franco_mayor", "juan_carlos", "conductora"
GUION = {
    "name": "extra_titulos",
    "cover_text": ["ESPAÑA, 2022", "33 DUQUES Y CONDES", "BORRADOS POR LEY"],
    "cover_cast": [{"who": F, "x": 540, "gest": "duda"}],
    "hook": {"cam": [-3.7, 39.6, 2400], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "MADRID", 0.3)],
             "media": [sc("titulos", "33 títulos menos", lista=["Ducado\nde Franco", "Señorío\nde Meirás", "Ducado\nde Mola"], tacha=1.4)],
             "lines": [L("Había un ducado de Franco. Existió hasta hace cuatro años.", ["ducado", "Franco.", "4", "años."], "Había un ducado de Franco. Existió hasta hace 4 años.")]},
    "stories": [
        story("dic", "España", [-3.7, 39.4, 3000], ["es"], [pin(MAD, "MADRID")],
              [sc("atril", "Francisco Franco", who=F), sc("titulos", "Premios de la dictadura", at("dic2"), lista=["Ducado\nde Mola", "Ducado de\nCalvo Sotelo"])],
              [L("Franco no era rey, pero repartía títulos de duque y de conde, como si lo fuera.", ["rey,", "duque", "conde,"], card=title("Títulos de un dictador", "Fuente: El Debate", "DESDE 1948")),
               L("Se los daba a su gente, o a las familias de sus generales.", ["gente,", "familias", "generales."])]),
        story("rey", "España", [-3.7, 39.4, 3300], ["es"], [pin(MAD, "MADRID")],
              [sc("duo", "Noviembre de 1975", a=F, b=J, na="Franco", nb="Juan Carlos I"), sc("titulos", "Para su hija Carmen", at("rey2"), lista=["Ducado\nde Franco"])],
              [L("Pero el ducado de Franco no se lo puso él. Lo creó el rey Juan Carlos.", ["ducado", "él.", "rey", "Carlos."], card=title("Lo creó el rey", "Fuente: Wikipedia", "1975")),
               L("Fue en mil novecientos setenta y cinco, para la hija del dictador.", ["1975,", "hija", "dictador."], "Fue en 1975, para la hija del dictador.")]),
        story("ley", "España", [-3.7, 39.4, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("pergamino", "La ley de 2022", titulo="MEMORIA DEMOCRÁTICA", sub="Ley 20/2022", flags=["es"], sellos=[{"text": "33 SUPRIMIDOS", "t": 2}])],
              [L("En dos mil veintidós, la Ley de Memoria Democrática borró treinta y tres títulos de golpe.", ["2022,", "ley", "borró", "33"], "En 2022, la Ley de Memoria Democrática borró 33 títulos de golpe.", card=title("Treinta y tres de golpe", "Fuente: Hola", "OCTUBRE 2022"))]),
        story("q", "España", [-3.7, 39.6, 2400], ["es"], [pin(MAD, "ESPAÑA")],
              [sc("titulos", "¿Bien o mal hecho?", lista=["Ducado\nde Franco", "Señorío\nde Meirás", "Ducado\nde Mola"], tacha=1.4)],
              [L("¿Hicieron bien en quitarlos? Te leo en comentarios.", ["bien", "quitarlos?", "comentarios."], card=title("¿Hicieron bien?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "👑 Había un ducado de Franco. Existió hasta hace cuatro años.\n\n• La dictadura repartió títulos nobiliarios entre su gente y las familias de sus generales\n• El ducado de Franco lo creó el rey Juan Carlos en 1975, para Carmen Franco, la hija del dictador\n• En octubre de 2022, la Ley de Memoria Democrática suprimió 33 títulos concedidos entre 1948 y 1978\n\n¿Hicieron bien en quitarlos? 👇\n\nFuentes: Hola, El Debate, Wikipedia, Ley 20/2022. Caricaturas y animaciones: G24.\n#titulos #nobleza #franco #historia #g24",
}
