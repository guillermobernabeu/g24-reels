# «Por qué el Día de la Madre es en mayo»
# Fuentes (26-12-2026, por el buscador): The Olive Press, Trendencias, El Independiente
#  tras la guerra, 8 de diciembre (Inmaculada); Galerías Preciados copia de Cuba el primer domingo de mayo y El Corte Inglés sigue en diciembre; en 1965 la Iglesia la pasa a mayo
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD, HAB = [-3.7, 40.42], [-82.38, 23.13]
P = "joven_50"
GUION = {
    "name": "extra_diamadre",
    "cover_text": ["ESPAÑA, 1965", "EL DÍA DE LA MADRE", "ERA EN DICIEMBRE"],
    "cover_cast": [{"who": P, "x": 540, "gest": "explica"}],
    "hook": {"cam": [-3, 40, 2000], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "MADRID", 0.3)],
             "media": [sc("hojas89", "Cambio de fecha", a=["DICIEMBRE", "8"], b=["MAYO", "PRIMER DOMINGO"], cambia=1.8)],
             "lines": [L("El Día de la Madre era el ocho de diciembre. Lo cambió de fecha una pelea entre tiendas.", ["Madre", "8", "diciembre.", "pelea", "tiendas."], "El Día de la Madre era el 8 de diciembre. Lo cambió de fecha una pelea entre tiendas.")]},
    "stories": [
        story("que", "España", [-3, 40, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("hojas89", "Después de la guerra", a=["DICIEMBRE", "8"], b=["LA VIRGEN", "INMACULADA"], ta="LAS MADRES", cambia=99)],
              [L("Con Franco se puso el día de la Inmaculada. Madres y Virgen, todo junto.", ["Franco", "Inmaculada.", "Virgen,"], card=title("El día de la Inmaculada", "Fuente: El Independiente", "8 DE DICIEMBRE"))]),
        story("tie", "España", [-3, 40, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("tiendas89", "Dos tiendas, dos fechas", na="GALERÍAS PRECIADOS", nb="EL CORTE INGLÉS", fa="MAYO", fb="DICIEMBRE"), sc("lista", "Buen negocio", at("tie2"), who=P, titulo="EN MAYO", filas=[["No hay Navidad", .2], ["Se vende más", .9]])],
              [L("Galerías Preciados copió la fecha de Cuba, que era en mayo. El Corte Inglés seguía en diciembre.", ["Galerías", "Preciados", "Cuba,", "mayo.", "Corte", "Inglés", "diciembre."], card=title("Galerías contra El Corte Inglés", "Fuente: The Olive Press", "DOS FECHAS")),
               L("Hubo años con dos Días de la Madre.", ["dos", "Madre."])]),
        story("fin", "España", [-3, 40, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("hojas89", "Año 1965", a=["DICIEMBRE", "8"], b=["MAYO", "PRIMER DOMINGO"], tb="LAS MADRES", cambia=.8, text="Y así hasta hoy")],
              [L("En mil novecientos sesenta y cinco la Iglesia dijo basta: las madres, a mayo. Y diciembre, solo para la Virgen.", ["1965", "Iglesia", "mayo.", "Virgen."], "En 1965 la Iglesia dijo basta: las madres, a mayo. Y diciembre, solo para la Virgen.", card=title("Ganó mayo", "Fuentes: The Olive Press · Trendencias", "AÑO 1965"))]),
        story("q", "España", [-3, 40, 2200], ["es"], [pin(MAD, "MADRID")],
              [sc("tiendas89", "¿Tú con cuál ibas?", na="GALERÍAS PRECIADOS", nb="EL CORTE INGLÉS", fa="MAYO", fb="DICIEMBRE")],
              [L("¿Tú eras de Galerías o de El Corte Inglés? Te leo en comentarios.", ["Galerías", "Corte", "Inglés?", "comentarios."], card=title("¿De cuál eras?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "💐 El Día de la Madre era el 8 de diciembre. Lo cambió de fecha una pelea entre tiendas.\n\n• Tras la guerra civil se celebraba el día de la Inmaculada\n• Galerías Preciados copió la costumbre cubana: el primer domingo de mayo. El Corte Inglés siguió en diciembre\n• En 1965 la Iglesia fijó mayo, para que diciembre fuera solo de la Virgen. Otras fuentes hablan de acercarse a Europa o de puro negocio\n\n¿Tú eras de Galerías o de El Corte Inglés? 👇\n\nFuentes: The Olive Press, Trendencias, El Independiente. Caricaturas y animaciones: G24.\n#diadelamadre #galeriaspreciados #historiadeespaña #curiosidades #g24",
}
