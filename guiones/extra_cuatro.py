# «El punto donde puedes estar en cuatro sitios a la vez… y está mal puesto»
# Fuentes (26-12-2026, por el buscador): NOAA (National Geodetic Survey), Deseret News, NPR, KSL
#  Four Corners: Utah, Colorado, Arizona, Nuevo México; ~1.800 pies (~550 m) de donde se pretendía (1875); legalmente vale el monumento
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

FC = [-109.045, 37.0]
G = "guia_nm"
GUION = {
    "name": "extra_cuatro",
    "cover_text": ["ESTADOS UNIDOS", "EN CUATRO ESTADOS", "A LA VEZ"],
    "cover_cast": [{"who": G, "x": 540, "gest": "brazos"}],
    "hook": {"cam": [-107, 40, 1200], "drift": [0, 0, 1.12], "countries": ["us"], "pins": [pin(FC, "CUATRO ESQUINAS", 0.3)],
             "media": [sc("cuatro90", "Cuatro estados, una postura")],
             "lines": [L("Aquí puedes estar en cuatro estados a la vez. Pero el punto está mal puesto.", ["cuatro", "estados", "vez.", "mal"])]},
    "stories": [
        story("que", "Estados Unidos", [-107, 40, 1500], ["us"], [pin(FC, "CUATRO ESQUINAS")],
              [sc("cuatro90", "Cuatro Esquinas", text="Una mano o un pie en cada uno")],
              [L("Es el único sitio de Estados Unidos donde se tocan cuatro estados. La gente hace cola para ponerse a cuatro patas.", ["único", "Estados", "Unidos", "cuatro", "cola", "patas."], card=title("Las Cuatro Esquinas", "Fuente: NPR", "UTAH, COLORADO, ARIZONA Y NUEVO MÉXICO"))]),
        story("err", "Estados Unidos", [-107, 40, 1500], ["us"], [pin(FC, "CUATRO ESQUINAS")],
              [sc("cuatro90", "Donde tenía que estar", real=.8)],
              [L("Lo midieron en mil ochocientos setenta y cinco, y se fueron medio kilómetro. No tenían GPS.", ["1875,", "medio", "kilómetro.", "GPS."], "Lo midieron en 1875, y se fueron medio kilómetro. No tenían GPS.", card=title("Medio kilómetro", "Fuente: NOAA", "AÑO 1875"))]),
        story("ley", "Estados Unidos", [-107, 40, 1500], ["us"], [pin(FC, "CUATRO ESQUINAS")],
              [sc("lista", "¿Y quién tiene razón?", who=G, titulo="LA FRONTERA", filas=[["El mapa: no", .5], ["La piedra: sí", 1.6]])],
              [L("¿Lo han movido? No hace falta. La ley dice que la frontera está donde pusieron la piedra, aunque se equivocaran.", ["ley", "frontera", "piedra,", "equivocaran."], card=title("Manda la piedra", "Fuentes: NOAA · KSL", "LO QUE VALE"))]),
        story("q", "Estados Unidos", [-107, 40, 1200], ["us"], [pin(FC, "CUATRO ESQUINAS")],
              [sc("cuatro90", "¿Harías cola?")],
              [L("¿Harías cola para esa foto? Te leo en comentarios.", ["cola", "foto?", "comentarios."], card=title("¿Harías cola?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "📍 Aquí puedes estar en cuatro estados a la vez. Pero el punto está mal puesto.\n\n• En Four Corners se tocan Utah, Colorado, Arizona y Nuevo México. Es el único punto así de Estados Unidos\n• Se midió en 1875 y quedó a unos 550 metros de donde se pretendía\n• Da igual: legalmente la frontera es la que marca el monumento, porque los estados la aceptaron\n\n¿Harías cola para esa foto? 👇\n\nFuentes: NOAA, NPR, Deseret News, KSL. Caricaturas y animaciones: G24.\n#fourcorners #estadosunidos #fronteras #curiosidades #g24",
}
