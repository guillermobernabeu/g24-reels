# «El gol que Franco celebró como una guerra»
# Fuentes (26-12-2026, por el buscador): RFEF, RTVE, UEFA, Federación Alemana (datos del partido)
#  2-7-1950, Maracaná, Mundial de Brasil, España 1 - Inglaterra 0, Zarra min. 48; «pérfida Albión»; telegrama de Franco por la «hazaña»; Gibraltar; Matías Prats lo narró
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

RIO, MAD = [-43.23, -22.91], [-3.7, 40.42]
Z, F, I = "telmo_zarra", "franco_1940", "jugador_uk50"
GUION = {
    "name": "extra_zarra",
    "cover_text": ["RÍO DE JANEIRO, 1950", "EL GOL DE ZARRA", "Y EL TELEGRAMA DE FRANCO"],
    "cover_cast": [{"who": Z, "x": 300, "gest": "brazos"}, {"who": F, "x": 780, "gest": "saluda"}],
    "hook": {"cam": [-46, -16, 1200], "drift": [0, 0, 1.12], "countries": ["br"], "pins": [pin(RIO, "RÍO DE JANEIRO", 0.3)],
             "media": [sc("futbol", "España – Inglaterra, 1950", a=Z, b=I, na="ESPAÑA", nb="INGLATERRA", fa="es", fb="gb-eng", marcador=[[0, 0, 0], [1.6, 1, 0]])],
             "lines": [L("España le metió un gol a Inglaterra, y Franco lo celebró como si fuera una batalla.", ["gol", "Inglaterra,", "Franco", "batalla."])]},
    "stories": [
        story("mun", "Brasil", [-46, -16, 1400], ["br"], [pin(RIO, "MARACANÁ")],
              [sc("futbol", "Mundial de Brasil", a=Z, b=I, na="ESPAÑA", nb="INGLATERRA", fa="es", fb="gb-eng", marcador=[[0, 0, 0], [2.4, 1, 0]])],
              [L("Fue en el Mundial de mil novecientos cincuenta, en Brasil. Marcó Zarra, y ganó España.", ["Mundial", "1950,", "Zarra,", "España."], "Fue en el Mundial de 1950, en Brasil. Marcó Zarra, y ganó España.", card=title("España 1, Inglaterra 0", "Fuente: RFEF", "2 DE JULIO DE 1950"))]),
        story("gib", "España", [-3.7, 40, 1500], ["es", "gb"], [pin(MAD, "MADRID")],
              [sc("duo", "Algo más que fútbol", a=F, b=I, na="Franco", nb="Inglaterra"), sc("pergamino", "El telegrama", at("gib2"), titulo="TELEGRAMA", sub="De Franco, a la selección", flags=["es"], sello="HAZAÑA", sello_t=1.6)],
              [L("Era algo más que fútbol. Inglaterra tenía Gibraltar, y casi nadie quería tratos con Franco.", ["fútbol.", "Gibraltar,", "nadie", "Franco."], card=title("Más que un partido", "Fuente: RFEF", "ESPAÑA, 1950")),
               L("Él mandó un telegrama a los jugadores. Lo llamó una hazaña.", ["telegrama", "jugadores.", "hazaña."])]),
        story("alb", "España", [-3.7, 40, 1500], ["es", "gb"], [pin(MAD, "MADRID")],
              [sc("periodico", "Julio de 1950", titulo="CAE LA PÉRFIDA ALBIÓN", sello="GOL DE ZARRA", sello_t=1.6, tachar=False), sc("atril", "Telmo Zarra", at("alb2"), who=Z, fondo="liso")],
              [L("A Inglaterra la llamaban la pérfida Albión. O sea, los malos de toda la vida.", ["pérfida", "Albión.", "malos"], card=title("La pérfida Albión", "Fuente: RTVE", "ASÍ LA LLAMABAN")),
               L("Aquel Mundial España quedó cuarta. Y tardó sesenta años en mejorarlo.", ["cuarta.", "sesenta", "años", "mejorarlo."])]),
        story("q", "España", [-3.7, 39.4, 2400], ["es"], [pin(MAD, "ESPAÑA")],
              [sc("futbol", "¿Cuál es tu gol?", a=Z, b=I, na="ESPAÑA", nb="INGLATERRA", fa="es", fb="gb-eng", marcador=[[0, 1, 0]])],
              [L("¿Zarra o Iniesta? Te leo en comentarios.", ["Zarra", "Iniesta?", "comentarios."], card=title("¿Zarra o Iniesta?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "⚽ España le metió un gol a Inglaterra, y Franco lo celebró como si fuera una batalla.\n\n• El 2 de julio de 1950, en Maracaná, Telmo Zarra marcó el 1-0 a Inglaterra en el Mundial de Brasil\n• Franco felicitó al equipo con un telegrama en el que hablaba de «hazaña»\n• Inglaterra era «la pérfida Albión», y tenía Gibraltar\n• España acabó cuarta. No lo mejoró hasta ganar el Mundial de 2010\n\n¿Zarra o Iniesta? 👇\n\nFuentes: RFEF, RTVE, UEFA. Caricaturas y animaciones: G24.\n#zarra #futbol #mundial #historiadeespaña #g24",
}
