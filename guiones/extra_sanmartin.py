# «La isla que se repartió andando»: San Martín / Sint Maarten
# Fuentes (25-12-2026, por el buscador): Wikipedia (Saint Martin, Treaty of Concordia, frontera), Wikiwand
#  tratado del 23-3-1648; reparto aproximado 60:40; frontera de 16 km; cambió 16 veces entre 1648 y 1816; hoy se cruza libremente; la carrera es una leyenda
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

SM = [-63.06, 18.07]
A, B = "frances_1648", "holandes_1648"
GUION = {
    "name": "extra_sanmartin",
    "cover_text": ["UNA ISLA, DOS PAÍSES", "SE LA JUGARON", "ANDANDO"],
    "cover_cast": [{"who": A, "x": 300, "gest": "brazos"}, {"who": B, "x": 780, "gest": "duda"}],
    "hook": {"cam": [-64, 11, 1800], "drift": [0, 0, 1.12], "countries": ["mf", "sx"], "pins": [pin(SM, "SAN MARTÍN", 0.3)],
             "media": [sc("reparto", "Isla de San Martín", anda=True)],
             "lines": [L("Cuentan que esta isla se la repartieron dos países, con una caminata.", ["isla", "2", "países,", "caminata."], "Cuentan que esta isla se la repartieron 2 países, con una caminata.")]},
    "stories": [
        story("ley", "Caribe", [-64, 11, 1900], ["mf", "sx"], [pin(SM, "SAN MARTÍN")],
              [sc("duo", "La leyenda", a=A, b=B, na="Francia", nb="Holanda", fondo="mar"), sc("reparto", "Donde se encuentren", at("ley2"), anda=True)],
              [L("Dice la leyenda que un francés y un holandés salieron andando por la playa, cada uno por un lado.", ["leyenda", "francés", "holandés", "lado."], card=title("Un francés y un holandés", "Fuente: Wikipedia", "LA LEYENDA")),
               L("Donde se encontraran, ahí iría la frontera.", ["encontraran,", "frontera."])]),
        story("tra", "Caribe", [-64, 11, 2000], ["mf", "sx"], [pin(SM, "SAN MARTÍN")],
              [sc("reparto", "Seis partes de cada diez", text="Francia se quedó con más"), sc("siesta", "Versión francesa", at("tra2"), who=B, text="El holandés, según los franceses")],
              [L("Francia se llevó el trozo más grande. Los holandeses dicen que el francés hizo trampa y corrió.", ["Francia", "grande.", "trampa", "corrió."], card=title("Uno hizo trampa", "Fuente: Wikipedia", "¿QUIÉN?")),
               L("Y los franceses, que el otro bebió ginebra y se echó una siesta.", ["franceses,", "ginebra", "siesta."])]),
        story("ver", "Caribe", [-64, 11, 1900], ["mf", "sx"], [pin(SM, "SAN MARTÍN")],
              [sc("pergamino", "Lo que pasó de verdad", titulo="TRATADO", sub="23 de marzo de 1648", flags=["fr", "nl"], sellos=[{"text": "FIRMADO", "t": 1.6}]), sc("reparto", "La frontera se mueve", at("ver2"), text="Cambió 16 veces")],
              [L("La verdad es más aburrida. Firmaron un tratado en mil seiscientos cuarenta y ocho.", ["verdad", "tratado", "1648."], "La verdad es más aburrida. Firmaron un tratado en 1648.", card=title("En realidad, un tratado", "Fuente: Wikipedia", "1648")),
               L("Y luego la frontera cambió dieciséis veces, a base de peleas.", ["frontera", "16", "peleas."], "Y luego la frontera cambió 16 veces, a base de peleas.")]),
        story("hoy", "Caribe", [-64, 11, 2100], ["mf", "sx"], [pin(SM, "SAN MARTÍN")],
              [sc("reparto", "Hoy", text="16 kilómetros de frontera")],
              [L("Hoy la isla sigue partida, y cruzas de un país a otro sin que nadie te pare.", ["hoy", "partida,", "país", "pare."], card=title("Se cruza sin parar", "Fuente: Wikipedia", "HOY"))]),
        story("q", "Caribe", [-64, 11, 1800], ["mf", "sx"], [pin(SM, "SAN MARTÍN")],
              [sc("duo", "¿A quién crees?", a=A, b=B, na="Corrió", nb="Se durmió", fondo="mar")],
              [L("¿Tú a quién crees? Te leo en comentarios.", ["quién", "comentarios."], card=title("¿A quién crees?", "G24"))], drift=(0, 0, .95)),
    ],
    "post": "🏝️ Cuentan que esta isla se la repartieron dos países, con una caminata.\n\n• La leyenda: un francés y un holandés salieron andando por la costa en sentidos opuestos, y donde se encontraron pusieron la frontera\n• Francia se quedó con el trozo más grande, y cada lado acusa al otro\n• La realidad: un tratado firmado el 23 de marzo de 1648, y una frontera que cambió 16 veces\n• Hoy se cruza sin controles\n\n¿Tú a quién crees? 👇\n\nFuente: Wikipedia. Caricaturas y animaciones: G24.\n#sanmartin #caribe #fronteras #curiosidades #g24",
}
