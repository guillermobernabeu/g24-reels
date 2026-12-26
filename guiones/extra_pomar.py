# «El niño que empató con el campeón del mundo»: Arturito Pomar, Gijón, 1944
# Fuentes (26-12-2026, por el buscador): Chess.com, Edward Winter (chesshistory.com), Wikipedia, Periódico de Ibiza
#  12 años; tablas con Alekhine en Gijón, julio de 1944; recibido por Franco, NO-DO; el régimen pagó a Alekhine para entrenarlo; gran maestro en 1962; 7 campeonatos de España; muere en 2016
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

GJ = [-5.66, 43.54]
P, K, F = "arturito_pomar", "alexander_alekhine", "franco_1940"
GUION = {
    "name": "extra_pomar",
    "cover_text": ["GIJÓN, 1944", "UN NIÑO CONTRA", "EL CAMPEÓN"],
    "cover_cast": [{"who": P, "x": 540, "gest": "saluda"}],
    "hook": {"cam": [-3.7, 40, 2100], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(GJ, "GIJÓN", 0.3)],
             "media": [sc("ajedrez106", "Gijón, julio de 1944", sello="Tablas")],
             "lines": [L("Un niño español de doce años empató con el campeón del mundo de ajedrez.", ["niño", "12", "empató", "campeón", "ajedrez."], "Un niño español de 12 años empató con el campeón del mundo de ajedrez.")]},
    "stories": [
        story("que", "Gijón", [-3.7, 40, 2300], ["es"], [pin(GJ, "GIJÓN")],
              [sc("duo", "La partida", a=P, b=K, na="Pomar", nb="Alekhine")],
              [L("Era Arturito Pomar, y fue en Gijón, en mil novecientos cuarenta y cuatro. El otro era Alekhine, el mejor del mundo.", ["Arturito", "Pomar,", "Gijón,", "1944.", "Alekhine,"], "Era Arturito Pomar, y fue en Gijón, en 1944. El otro era Alekhine, el mejor del mundo.", card=title("Arturito Pomar", "Fuente: Chess.com", "TORNEO DE GIJÓN, 1944"))]),
        story("fam", "Madrid", [-3.7, 40, 2300], ["es"], [pin([-3.7, 40.42], "MADRID")],
              [sc("lista", "Una estrella", who=P, titulo="FAMOSO", filas=[["En el NO-DO", .8], ["En la radio", 1.6], ["Lo recibe Franco", 2.6]]), sc("duo", "Profesor particular", at("fam2"), a=F, b=K, na="Franco", nb="Alekhine")],
              [L("Lo sacaron en los periódicos, en la radio y en el cine. Y lo recibió Franco.", ["periódicos,", "radio", "cine.", "Franco."], card=title("El niño del régimen", "Fuente: Wikipedia", "AÑOS CUARENTA")),
               L("El régimen hasta le pagó a Alekhine para que le diera clases.", ["pagó", "Alekhine", "clases."])]),
        story("fin", "España", [-3.7, 40, 2300], ["es"], [pin([-3.7, 40.42], "MADRID")],
              [sc("linea78", "Y no fue un farol", hitos=[["1944", "Empata con|Alekhine", .3], ["1962", "Gran|maestro", 1.2], ["2016", "Muere en|Barcelona", 2.4]], marca=1)],
              [L("De mayor fue gran maestro, y siete veces campeón de España.", ["gran", "maestro,", "siete", "España."], card=title("Siete veces campeón", "Fuente: Wikipedia", "GRAN MAESTRO EN 1962"))]),
        story("q", "España", [-3.7, 40, 2100], ["es"], [pin(GJ, "GIJÓN")],
              [sc("ajedrez106", "¿Lo conocías?")],
              [L("¿Habías oído hablar de él? Te leo en comentarios.", ["oído", "comentarios."], card=title("¿Lo conocías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "♟️ Un niño español de 12 años empató con el campeón del mundo de ajedrez.\n\n• Arturito Pomar hizo tablas con Alexander Alekhine en el torneo de Gijón de 1944\n• Salió en prensa, radio y noticiarios, y Franco lo recibió. El régimen pagó a Alekhine para entrenarlo\n• Sigue siendo el más joven en empatar con un campeón del mundo en activo a ritmo clásico, según Wikipedia\n• Fue gran maestro en 1962 y ganó siete campeonatos de España\n\n¿Lo conocías? 👇\n\nFuentes: Chess.com, Edward Winter, Wikipedia. Caricaturas y animaciones: G24.\n#ajedrez #arturopomar #historiadeespaña #curiosidades #g24",
}
