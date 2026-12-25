# «El país que borró un viernes»: Samoa, 30 de diciembre de 2011
# Fuentes (25-12-2026, por el buscador): EarthSky, Al Jazeera, NZ Herald, Cooperativa
#  del jueves 29 al sábado 31; socios comerciales: Australia y Nueva Zelanda; cobraron el día; en 1892 lo habían hecho al revés
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

API, AKL, SYD = [-171.77, -13.83], [174.76, -36.85], [151.2, -33.87]
TUI = "tuilaepa"
GUION = {
    "name": "extra_samoa",
    "cover_text": ["EL PAÍS QUE", "BORRÓ UN DÍA", "DEL CALENDARIO"],
    "cover_cast": [{"who": TUI, "x": 540, "gest": "explica"}],
    "hook": {"cam": [163, -28, 1000], "drift": [0, 0, 1.12], "countries": ["ws", "nz", "au"], "pins": [pin(API, "SAMOA", 0.3)],
             "media": [sc("calendario", "El viernes que no existió")],
             "lines": [L("En este país, el treinta de diciembre de dos mil once no existió. Se acostaron un jueves y se despertaron un sábado.", ["30", "2011", "existió.", "jueves", "sábado."], "En este país, el 30 de diciembre de 2011 no existió. Se acostaron un jueves y se despertaron un sábado.")]},
    "stories": [
        story("pro", "Samoa", [165, -29, 1020], ["ws", "nz", "au"], [pin(API, "SAMOA"), pin(AKL, "NUEVA ZELANDA", 0.4), pin(SYD, "AUSTRALIA", 0.7)],
              [sc("atril", "El primer ministro de Samoa", who=TUI, fondo="ws"), sc("lista", "El problema", at("pro2"), who=TUI, titulo="LA SEMANA", filas=[["Viernes en Samoa", .5], ["Sábado en Australia", 1.7], ["Lunes en Australia", 3.0], ["Domingo en Samoa", 3.8]])],
              [L("Samoa vivía casi un día por detrás de Australia y Nueva Zelanda, que son con los que más negocios hace.", ["Samoa", "detrás", "Australia", "Zelanda,", "negocios"], card=title("Casi un día de retraso", "Fuentes: EarthSky · NZ Herald", "SAMOA")),
               L("Cuando en Samoa era viernes, allí ya era fin de semana. Perdían días de trabajo.", ["viernes,", "fin", "semana.", "trabajo."])],
              [who(TUI, at("pro1", "Samoa"), "Tuilaepa Sailele", "Primer ministro de Samoa", "der", "explica", until=at("pro2"))]),
        story("sal", "Apia", [168, -25, 1180], ["ws", "nz", "au"], [pin(API, "APIA")],
              [sc("calendario", "Adiós al 30 de diciembre", text="Samoa, 2011")],
              [L("Así que cambiaron de lado la línea que separa un día del siguiente. Y borraron el viernes.", ["línea", "día", "borraron", "viernes."], card=title("Del jueves 29 al sábado 31", "Fuentes: Al Jazeera · EarthSky", "30 DIC 2011")),
               L("Eso sí, el día que no existió se cobró igual.", ["existió", "cobró"])]),
        story("ano", "Samoa", [166, -26, 1120], ["ws", "nz", "au"], [pin(API, "SAMOA")],
              [sc("calendario", "El Año Nuevo", dias=["31", "1"], text="De los últimos a los primeros")],
              [L("Antes eran de los últimos en celebrar el Año Nuevo. Desde entonces, son de los primeros.", ["últimos", "Año", "Nuevo.", "primeros."], card=title("De los últimos a los primeros", "Fuente: Cooperativa", "AÑO NUEVO"))]),
        story("q", "Samoa", [163, -28, 1000], ["ws", "nz", "au"], [pin(API, "SAMOA")],
              [sc("calendario", "El día borrado")],
              [L("¿Qué día borrarías tú? Te leo en comentarios.", ["día", "borrarías", "comentarios."], card=title("¿Qué día borrarías tú?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "📅 En este país, el 30 de diciembre de 2011 no existió.\n\n• Samoa vivía casi un día por detrás de Australia y Nueva Zelanda, sus grandes socios comerciales\n• Para trabajar los mismos días, cambió de lado la línea de fecha\n• Se acostaron un jueves 29 y se despertaron un sábado 31. El día perdido se cobró igual\n• Pasaron de ser de los últimos en celebrar el Año Nuevo a ser de los primeros\n\n¿Qué día borrarías tú? 👇\n\nFuentes: EarthSky, Al Jazeera, NZ Herald, Cooperativa. Caricaturas y animaciones: G24.\n#samoa #añonuevo #curiosidades #geografia #g24",
}
