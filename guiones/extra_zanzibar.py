# «La guerra más corta de la historia»: Zanzíbar, 27 de agosto de 1896
# Fuentes (26-12-2026, por el buscador): Wikipedia, WorldAtlas
#  El sultán Hamad muere el 25-8-1896; su primo Khalid ocupa el palacio sin permiso británico; ultimátum hasta las 9:00 del 27; entre 38 y 45 minutos; Khalid huye al consulado alemán. Unas 500 bajas (solo en el texto)
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

ZA = [39.2, -6.16]
K, B = "sultan_khalid", "marino_uk"
GUION = {
    "name": "extra_zanzibar",
    "cover_text": ["ZANZÍBAR, 1896", "UNA GUERRA DE", "38 MINUTOS"],
    "cover_cast": [{"who": K, "x": 540, "gest": "duda"}],
    "hook": {"cam": [38, -3, 1250], "drift": [0, 0, 1.12], "countries": ["tz"], "pins": [pin(ZA, "ZANZÍBAR", 0.3)],
             "media": [sc("palacio107", "27 de agosto de 1896", min=38)],
             "lines": [L("La guerra más corta de la historia duró treinta y ocho minutos.", ["guerra", "corta", "38", "minutos."], "La guerra más corta de la historia duró 38 minutos.")]},
    "stories": [
        story("que", "Zanzíbar", [38, -3, 1400], ["tz"], [pin(ZA, "ZANZÍBAR")],
              [sc("atril", "Khalid, el nuevo sultán", who=K, fondo="liso")],
              [L("Fue en Zanzíbar, una isla de África. Murió el sultán, y su primo ocupó el palacio sin pedir permiso.", ["Zanzíbar,", "sultán,", "primo", "permiso."], card=title("Un sultán sin permiso", "Fuente: WorldAtlas", "AGOSTO DE 1896"))]),
        story("uk", "Reino Unido", [24, 20, 480], ["gb", "tz"], [pin([-0.12, 51.5], "LONDRES"), pin(ZA, "ZANZÍBAR")],
              [sc("duo", "El pulso", a=K, b=B, na="Khalid", nb="Reino Unido")],
              [L("¿Permiso de quién? De los británicos, que mandaban allí. Le dieron hasta las nueve de la mañana.", ["quién?", "británicos,", "nueve"], card=title("Hasta las nueve", "Fuente: Wikipedia", "EL ULTIMÁTUM"))]),
        story("gue", "Zanzíbar", [38, -3, 1400], ["tz"], [pin(ZA, "ZANZÍBAR")],
              [sc("palacio107", "A las nueve en punto", text="Contra el palacio")],
              [L("No se fue. A las nueve y dos, los barcos empezaron a disparar. Y antes de las diez, todo había acabado.", ["fue.", "barcos", "disparar.", "diez,"], card=title("Una guerra antes del café", "Fuente: Wikipedia", "27 DE AGOSTO DE 1896"))]),
        story("fin", "Zanzíbar", [38, -3, 1400], ["tz"], [pin(ZA, "ZANZÍBAR")],
              [sc("lista", "¿Y el sultán?", who=K, titulo="KHALID", filas=[["Huye del palacio", .3], ["Con los alemanes", 1.2], ["Y al exilio", 2.4]])],
              [L("Khalid se refugió en el consulado alemán. Le había durado dos días el trono.", ["Khalid", "consulado", "alemán.", "dos"], card=title("Dos días de sultán", "Fuente: Wikipedia", "EL FINAL"))]),
        story("q", "Zanzíbar", [38, -3, 1250], ["tz"], [pin(ZA, "ZANZÍBAR")],
              [sc("palacio107", "La más corta", min=38)],
              [L("¿Lo sabías? Te leo en comentarios.", ["sabías?", "comentarios."], card=title("¿Lo sabías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "⏱️ La guerra más corta de la historia duró 38 minutos.\n\n• Fue en Zanzíbar, el 27 de agosto de 1896. Las fuentes calculan entre 38 y 45 minutos\n• El sultán murió dos días antes y su primo Khalid ocupó el palacio sin la aprobación británica\n• Le dieron de plazo hasta las 9:00. Después, los barcos británicos bombardearon el palacio\n• Fue corta, pero no inofensiva: hubo unas 500 bajas en el bando del sultán\n\n¿Lo sabías? 👇\n\nFuentes: Wikipedia, WorldAtlas. Caricaturas y animaciones: G24.\n#zanzibar #historia #africa #guerra #curiosidades #g24",
}
