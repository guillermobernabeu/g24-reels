# «El trozo de Kentucky que no toca Kentucky»
# Fuentes (26-12-2026, por el buscador): Wikipedia (Kentucky Bend), Kentucky Tourism, Big Think
#  Kentucky Bend; un meandro del Misisipi lo rodea por tres lados y Tennessee por el sur; la frontera se trazó sin saber bien por dónde iba el río; 303 vecinos en 1880, 9 en 2020; por carretera solo por Tennessee
#  no se menciona el terremoto de 1811-12: las fuentes no coinciden
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

KEN = [-89.5, 36.55]
C = "granjero_au"
GUION = {
    "name": "extra_kentucky",
    "cover_text": ["ESTADOS UNIDOS", "9 VECINOS", "EN UN TROZO SUELTO"],
    "cover_cast": [{"who": C, "x": 540, "gest": "duda"}],
    "hook": {"cam": [-92, 37, 900], "drift": [0, 0, 1.15], "countries": ["us"], "pins": [pin(KEN, "KENTUCKY BEND", 0.3)],
             "media": [sc("meandro", "Kentucky Bend")],
             "lines": [L("Nueve personas viven en un trozo de Kentucky que no toca Kentucky.", ["Nueve", "personas", "trozo", "Kentucky."])]},
    "stories": [
        story("que", "Estados Unidos", [-92, 37, 1000], ["us"], [pin(KEN, "KENTUCKY BEND")],
              [sc("meandro", "La curva del Misisipi", text="Agua por tres lados")],
              [L("El río Misisipi da una curva enorme, y rodea este sitio por tres lados.", ["Misisipi", "curva", "rodea", "tres", "lados."], card=title("Dentro de una curva", "Fuente: Kentucky Tourism", "RÍO MISISIPI"))]),
        story("err", "Estados Unidos", [-92, 37, 1000], ["us"], [pin(KEN, "KENTUCKY BEND")],
              [sc("meandro", "La línea recta", raya=1.6)],
              [L("Cuando pintaron la frontera, nadie sabía bien por dónde iba el río. Tiraron una línea recta, y se quedó suelto.", ["frontera,", "nadie", "río.", "recta,", "suelto."], card=title("Una frontera a ciegas", "Fuente: Wikipedia", "SIGLO XIX"))]),
        story("via", "Estados Unidos", [-92, 37, 1000], ["us"], [pin(KEN, "KENTUCKY BEND")],
              [sc("meandro", "Por el estado de al lado", coche=1, text="Por Tennessee")],
              [L("Para ir en coche al resto de Kentucky, tienen que pasar por otro estado: Tennessee.", ["coche", "resto", "otro", "estado:", "Tennessee."], card=title("Siempre por Tennessee", "Fuente: Wikipedia", "LA ÚNICA CARRETERA"))]),
        story("pob", "Estados Unidos", [-92, 37, 1000], ["us"], [pin(KEN, "KENTUCKY BEND")],
              [sc("lista", "Cada vez menos", who=C, titulo="VECINOS", filas=[["1880: 303", .6], ["2020: 9", 2.0]])],
              [L("En mil ochocientos ochenta vivían trescientas personas. En dos mil veinte quedaban nueve.", ["1880", "trescientas", "2020", "nueve."], "En 1880 vivían trescientas personas. En 2020 quedaban nueve.", card=title("De 303 a 9", "Fuente: Wikipedia", "CENSO DE 2020"))]),
        story("q", "Estados Unidos", [-92, 37, 900], ["us"], [pin(KEN, "KENTUCKY BEND")],
              [sc("meandro", "¿Te quedarías?")],
              [L("¿Tú te quedarías a vivir? Te leo en comentarios.", ["vivir?", "comentarios."], card=title("¿Te quedarías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🌾 Nueve personas viven en un trozo de Kentucky que no toca Kentucky.\n\n• Se llama Kentucky Bend. El Misisipi lo rodea por tres lados y, por el sur, limita con Tennessee\n• La frontera se trazó cuando aún no se sabía bien por dónde iba el río, y este trozo quedó separado\n• Por carretera solo se llega pasando por Tennessee\n• En 1880 tenía 303 vecinos. En el censo de 2020, nueve\n\n¿Te quedarías a vivir? 👇\n\nFuentes: Wikipedia, Kentucky Tourism. Caricaturas y animaciones: G24.\n#estadosunidos #kentucky #fronteras #mapas #g24",
}
