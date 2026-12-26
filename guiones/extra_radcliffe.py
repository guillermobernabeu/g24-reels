# «El abogado que partió la India en cinco semanas»: la línea Radcliffe, 1947
# Fuentes (26-12-2026, por el buscador): BBC Mundo, La Nación, Wikipedia, The Quint, Scroll.in
#  Llegó el 8-7-1947; cinco semanas; entregó el mapa el 9-8; publicado el 17-8, dos días después de la independencia; 12-14 millones de desplazados; rechazó cobrar
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

DE, LA = [77.2, 28.6], [74.34, 31.55]
R = "cyril_radcliffe"
GUION = {
    "name": "extra_radcliffe",
    "cover_text": ["INDIA, 1947", "PARTIÓ UN PAÍS", "EN CINCO SEMANAS"],
    "cover_cast": [{"who": R, "x": 540, "gest": "duda"}],
    "hook": {"cam": [76, 24, 1000], "drift": [0, 0, 1.12], "countries": ["in", "pk"], "pins": [pin(DE, "NUEVA DELHI", 0.3)],
             "media": [sc("raya98", "La raya")],
             "lines": [L("Un abogado inglés partió la India en dos. Y no la había pisado nunca.", ["abogado", "inglés", "India", "nunca."])]},
    "stories": [
        story("que", "India", [76, 25, 1100], ["in"], [pin(DE, "NUEVA DELHI")],
              [sc("atril", "Cyril Radcliffe", who=R, fondo="liso")],
              [L("Se llamaba Cyril Radcliffe. En mil novecientos cuarenta y siete, el Imperio británico se iba, y le dio cinco semanas.", ["Radcliffe.", "1947,", "británico", "cinco", "semanas."], "Se llamaba Cyril Radcliffe. En 1947, el Imperio británico se iba, y le dio cinco semanas.", card=title("Cinco semanas", "Fuente: BBC Mundo", "JULIO DE 1947"))]),
        story("map", "India y Pakistán", [73, 28, 1300], ["in", "pk"], [pin(LA, "LAHORE")],
              [sc("raya98", "India y Pakistán", text="Agosto de 1947")],
              [L("Con mapas viejos dibujó la frontera entre India y Pakistán. Se enseñó dos días después de la independencia.", ["mapas", "viejos", "frontera", "dos", "días"], card=title("Una frontera a ciegas", "Fuentes: La Nación · Wikipedia", "17 DE AGOSTO DE 1947"))]),
        story("fin", "India y Pakistán", [76, 26, 1100], ["in", "pk"], [pin(DE, "NUEVA DELHI"), pin(LA, "LAHORE")],
              [sc("linea78", "Cinco semanas de 1947", hitos=[["Julio", "Llega|a la India", .3], ["Agosto", "Traza|la frontera", 1.4], ["Después", "Se va|para siempre", 4.0]], marca=1)],
              [L("Millones de personas tuvieron que cambiar de lado.", ["Millones", "cambiar", "lado."], card=title("Millones de desplazados", "Fuentes: BBC Mundo · Scroll.in", "LA PARTICIÓN")),
               L("Él no quiso cobrar, y no volvió jamás.", ["cobrar,", "jamás."])]),
        story("q", "India y Pakistán", [76, 24, 1000], ["in", "pk"], [pin(DE, "NUEVA DELHI")],
              [sc("raya98", "La línea Radcliffe")],
              [L("Esa raya sigue ahí. ¿Conocías su historia? Te leo en comentarios.", ["raya", "ahí.", "historia?", "comentarios."], card=title("¿La conocías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "✏️ Un abogado inglés partió la India en dos. Y no la había pisado nunca.\n\n• Cyril Radcliffe llegó el 8 de julio de 1947, con cinco semanas para trazar la frontera\n• Trabajó con mapas y censos anticuados, sin recorrer el terreno\n• La línea se hizo pública el 17 de agosto, dos días después de la independencia\n• Entre 12 y 14 millones de personas tuvieron que desplazarse, en medio de una violencia enorme\n\n¿Conocías esta historia? 👇\n\nFuentes: BBC Mundo, La Nación, Wikipedia, Scroll.in. Caricaturas y animaciones: G24.\n#india #pakistan #fronteras #historia #g24",
}
