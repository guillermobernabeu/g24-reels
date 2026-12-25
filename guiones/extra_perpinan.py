# «Cruzar la frontera para ir al cine»: los viajes a Perpiñán
# Fuentes (25-12-2026, por el buscador): Público, Espinof, El Independiente, Filmoteca de Catalunya (barcelona.cat)
#  películas prohibidas en España a comienzos de los setenta; salas llenas de españoles; «El último tango en París», prohibida hasta 1978 y proyectada en Francia con subtítulos en español
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

PER, BCN = [2.9, 42.7], [2.17, 41.39]
C, V, F = "censor", "pensionista", "franco_mayor"
GUION = {
    "name": "extra_perpinan",
    "cover_text": ["AÑOS SETENTA", "AL CINE, A FRANCIA", "PORQUE AQUÍ ESTABA PROHIBIDO"],
    "cover_cast": [{"who": C, "x": 540, "gest": "senala"}],
    "hook": {"cam": [1, 41.2, 2500], "drift": [0, 0, 1.12], "countries": ["es", "fr"], "pins": [pin(PER, "PERPIÑÁN", 0.3)],
             "media": [sc("colacine", "Perpiñán, Francia")],
             "lines": [L("Hubo un tiempo en que los españoles cruzaban la frontera solo para ir al cine.", ["españoles", "cruzaban", "frontera", "cine."])]},
    "stories": [
        story("cen", "España", [-2.6, 39.8, 2900], ["es"], [pin([-3.7, 40.42], "MADRID")],
              [sc("atril", "La España de Franco", who=F), sc("lista", "El trabajo del censor", at("cen2"), who=C, titulo="CENSURA", filas=[["Cortar escenas", .4], ["Cambiar diálogos", 1.1], ["Prohibir películas", 1.9]])],
              [L("Con Franco, muchas películas no se podían ver en España.", ["Franco,", "películas", "España."], card=title("Películas prohibidas", "Fuente: Público", "LA CENSURA")),
               L("Un censor las cortaba, les cambiaba el diálogo, o las prohibía enteras.", ["censor", "cortaba,", "diálogo,", "prohibía"])]),
        story("via", "Perpiñán", [1, 41.2, 3300], ["es", "fr"], [pin(PER, "PERPIÑÁN"), pin(BCN, "BARCELONA", .5)],
              [sc("seiscientos", "Camino de Francia"), sc("colacine", "Todo el cine, español", at("via2"), sub="Con subtítulos en español")],
              [L("Así que la gente cogía el coche y se iba a Perpiñán, en Francia, justo al otro lado.", ["coche", "Perpiñán,", "Francia,"], card=title("Fin de semana en Perpiñán", "Fuente: Filmoteca de Catalunya", "AÑOS SETENTA")),
               L("Eran tantos, que los franceses les ponían los subtítulos en español.", ["tantos,", "franceses", "subtítulos", "español."])]),
        story("fin", "España", [-2.6, 39.8, 3000], ["es"], [pin([-3.7, 40.42], "MADRID")],
              [sc("cine", "España, 1978", titulo="YA SE PUEDE", sub="Estreno: 1978")],
              [L("La más famosa fue El último tango en París. Aquí no se estrenó hasta mil novecientos setenta y ocho.", ["famosa", "tango", "París.", "1978."], "La más famosa fue El último tango en París. Aquí no se estrenó hasta 1978.", card=title("Seis años tarde", "Fuente: El Independiente", "1978"))]),
        story("q", "Perpiñán", [1, 41.2, 2500], ["es", "fr"], [pin(PER, "PERPIÑÁN")],
              [sc("colacine", "¿Alguien de tu familia fue?")],
              [L("¿Alguien de tu familia hizo ese viaje? Te leo en comentarios.", ["familia", "viaje?", "comentarios."], card=title("¿Quién fue?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🎬 Hubo un tiempo en que los españoles cruzaban la frontera solo para ir al cine.\n\n• Con Franco, la censura cortaba escenas, cambiaba diálogos o prohibía películas enteras\n• A comienzos de los 70, mucha gente iba a Perpiñán a verlas\n• Allí llegaron a proyectarlas con subtítulos en español\n• «El último tango en París», de 1972, no se estrenó en España hasta 1978\n\n¿Alguien de tu familia hizo ese viaje? 👇\n\nFuentes: Público, Espinof, El Independiente, Filmoteca de Catalunya. Caricaturas y animaciones: G24.\n#cine #censura #franco #perpiñan #g24",
}
