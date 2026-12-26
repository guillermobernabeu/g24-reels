# «La censura le quitó la espada al Capitán Trueno»
# Fuentes (26-12-2026, por el buscador): Público, Nació Digital, Enciclopèdia Catalana, Noudiari, Wikipedia
#  tebeo desde 1956, guion de Víctor Mora; más de 170.000 ejemplares por semana; Mora encarcelado en 1957 (PSUC); las reediciones borraron las espadas y quedaban con el puño en alto; un cáliz pasó a corona
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

BCN = [2.17, 41.38]
C = "censor"
GUION = {
    "name": "extra_trueno",
    "cover_text": ["TEBEOS Y CENSURA", "AL CAPITÁN TRUENO", "LE BORRARON LA ESPADA"],
    "cover_cast": [{"who": C, "x": 540, "gest": "explica"}],
    "hook": {"cam": [-1, 40, 2000], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(BCN, "BARCELONA", 0.3)],
             "media": [sc("tebeo84", "Adiós a las espadas", borra=2.6)],
             "lines": [L("La censura de Franco le borró la espada al Capitán Trueno. Y el resultado fue ridículo.", ["censura", "Franco", "espada", "Trueno.", "ridículo."])]},
    "stories": [
        story("que", "España", [-1, 40, 2900], ["es"], [pin(BCN, "BARCELONA")],
              [sc("tebeo84", "Desde 1956", text="170.000 ejemplares por semana")],
              [L("Era el tebeo más famoso de España. Se vendían más de ciento setenta mil cada semana.", ["tebeo", "España.", "170.000", "semana."], "Era el tebeo más famoso de España. Se vendían más de 170.000 cada semana.", card=title("El tebeo del momento", "Fuente: Wikipedia", "1956"))]),
        story("esp", "España", [-1, 40, 2900], ["es"], [pin(BCN, "BARCELONA")],
              [sc("tebeo84", "Demasiada violencia", borra=.9), sc("lista", "Las tijeras del censor", at("esp2"), who=C, titulo="FUERA", filas=[["Las espadas", .2], ["Un cáliz", .9]])],
              [L("En las reediciones les borraban las espadas. Y se quedaban peleando con el puño en alto, como en un mitin.", ["borraban", "espadas.", "puño", "alto,", "mitin."], card=title("Con el puño en alto", "Fuente: Noudiari", "LAS REEDICIONES")),
               L("Hasta un cáliz lo cambiaron por una corona.", ["cáliz", "corona."])]),
        story("mor", "España", [-1, 40, 2900], ["es"], [pin(BCN, "BARCELONA")],
              [sc("atril", "Quien mandaba", who="franco_1940", fondo="liso")],
              [L("Lo que no sabían los niños es que su autor, Víctor Mora, era comunista. En mil novecientos cincuenta y siete acabó en la cárcel.", ["autor,", "Víctor", "Mora,", "comunista.", "1957", "cárcel."], "Lo que no sabían los niños es que su autor, Víctor Mora, era comunista. En 1957 acabó en la cárcel.", card=title("El autor, en la cárcel", "Fuente: Nació Digital", "VÍCTOR MORA, 1957"))]),
        story("q", "España", [-1, 40, 2200], ["es"], [pin(BCN, "BARCELONA")],
              [sc("tebeo84", "¿Lo leías?")],
              [L("¿Lo leías de pequeño? Te leo en comentarios.", ["leías", "pequeño?", "comentarios."], card=title("¿Lo leías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "⚔️ La censura de Franco le borró la espada al Capitán Trueno. Y el resultado fue ridículo.\n\n• El tebeo salió en 1956 y llegó a vender más de 170.000 ejemplares por semana\n• En las reediciones se borraron las espadas, y los personajes se quedaban con el puño en alto\n• Un cáliz se cambió por una corona\n• Su guionista, Víctor Mora, militaba en el PSUC y fue encarcelado en 1957\n\n¿Lo leías de pequeño? 👇\n\nFuentes: Público, Nació Digital, Noudiari, Wikipedia. Dibujos y animaciones propios: G24.\n#capitantrueno #tebeos #censura #historiadeespaña #g24",
}
