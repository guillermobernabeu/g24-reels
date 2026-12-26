# «La muñeca que casi ninguna niña podía tener»: Mariquita Pérez, 1940
# Fuentes (26-12-2026, por el buscador): Wikipedia (cita a RTVE y a las historiadoras S. Amores y A. Amigó), 1stDibs, Collectors Weekly
#  A la venta en otoño de 1940; idea de Leonor Coello de Portugal; carísima; canciones, radio, escaparates; hasta 1976
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MA = [-3.7, 40.42]
GUION = {
    "name": "extra_mariquita",
    "cover_text": ["ESPAÑA, 1940", "LA MUÑECA", "DE LAS NIÑAS RICAS"],
    "hook": {"cam": [-3.7, 40, 2100], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MA, "MADRID", 0.3)],
             "media": [sc("muneca101", "Mariquita Pérez")],
             "lines": [L("Todas las niñas querían esta muñeca. Y casi ninguna la tuvo.", ["Todas", "muñeca.", "ninguna"])]},
    "stories": [
        story("que", "Madrid", [-3.7, 40, 2300], ["es"], [pin(MA, "MADRID")],
              [sc("muneca101", "El escaparate", text="Otoño de 1940")],
              [L("Es Mariquita Pérez. Salió en mil novecientos cuarenta, en plena posguerra, con la comida racionada.", ["Mariquita", "Pérez.", "1940,", "posguerra,", "racionada."], "Es Mariquita Pérez. Salió en 1940, en plena posguerra, con la comida racionada.", card=title("Mariquita Pérez", "Fuente: RTVE, vía Wikipedia", "OTOÑO DE 1940"))]),
        story("car", "Madrid", [-3.7, 40, 2300], ["es"], [pin(MA, "MADRID")],
              [sc("lista", "Un capricho", who="elena_francis", titulo="SU MUNDO", filas=[["Vestidos", .6], ["Canciones", 3.0], ["Radio", 3.8]]), sc("muneca101", "Desde la calle", at("car2"), text="Al otro lado del cristal")],
              [L("Tenía vestidos, y hasta canciones y programas de radio.", ["vestidos,", "canciones", "radio."], card=title("La estrella de la posguerra", "Fuente: Wikipedia", "AÑOS CUARENTA")),
               L("Pero era carísima. La mayoría solo la veía en el escaparate.", ["carísima.", "mayoría", "escaparate."])]),
        story("fin", "España", [-3.7, 40, 2300], ["es"], [pin(MA, "MADRID")],
              [sc("linea78", "Una vida larga", hitos=[["1940", "Sale a|la venta", .3], ["1976", "Deja de|fabricarse", 1.6]], marca=1)],
              [L("Se hizo hasta mil novecientos setenta y seis. Y hoy es pieza de coleccionista.", ["1976.", "coleccionista."], "Se hizo hasta 1976. Y hoy es pieza de coleccionista.", card=title("De juguete a tesoro", "Fuente: Wikipedia", "HASTA 1976"))]),
        story("q", "España", [-3.7, 40, 2100], ["es"], [pin(MA, "MADRID")],
              [sc("muneca101", "¿La tuvo tu abuela?")],
              [L("¿La tuvo tu abuela? Te leo en comentarios.", ["abuela?", "comentarios."], card=title("¿La tuvo tu abuela?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🎀 Todas las niñas querían esta muñeca. Y casi ninguna la tuvo.\n\n• Mariquita Pérez, idea de Leonor Coello de Portugal, salió a la venta en 1940, en plena posguerra\n• Tenía su propio vestuario, canciones y programas de radio\n• Su precio la reservaba a las familias con más dinero. Las demás la veían en los escaparates\n• Se fabricó hasta 1976 y hoy es pieza de coleccionista\n\n¿La tuvo tu abuela? 👇\n\nFuentes: RTVE (citada en Wikipedia), Collectors Weekly. Animaciones: G24.\n#mariquitaperez #posguerra #nostalgia #historiadeespaña #g24",
}
