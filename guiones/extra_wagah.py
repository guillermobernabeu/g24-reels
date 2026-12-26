# «La frontera de las patadas»
# Fuentes (26-12-2026, por el buscador): Wikipedia, Culture Trip, Dawn, Arab News, India TV
#  desde 1959, cada atardecer; patadas altas, bajan las banderas a la vez; mayo de 2025: vuelve sin apretón de manos y con la verja cerrada; en febrero de 2026 sigue celebrándose (cambio de horario)
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

WAG = [74.57, 31.6]
GUION = {
    "name": "extra_wagah",
    "cover_text": ["INDIA Y PAKISTÁN", "LA FRONTERA", "QUE SE CIERRA A PATADAS"],
    "cover_cast": [{"who": "periodista_75", "x": 540, "gest": "explica"}],
    "hook": {"cam": [74, 28, 2300], "drift": [0, 0, 1.12], "countries": ["in", "pk"], "pins": [pin(WAG, "WAGAH", 0.3)],
             "media": [sc("patada76", "Cada atardecer")],
             "lines": [L("Dos países enemigos cierran su frontera cada tarde a patadas. Al aire, eso sí.", ["enemigos", "frontera", "tarde", "patadas.", "aire,"])]},
    "stories": [
        story("que", "India y Pakistán", [74, 28, 2400], ["in", "pk"], [pin(WAG, "WAGAH")],
              [sc("patada76", "Wagah", text="Desde 1959")],
              [L("Son la India y Pakistán. Desde mil novecientos cincuenta y nueve, sus guardias compiten a ver quién levanta más la pierna.", ["India", "Pakistán.", "1959,", "guardias", "pierna."], "Son la India y Pakistán. Desde 1959, sus guardias compiten a ver quién levanta más la pierna.", card=title("A ver quién más alto", "Fuente: Culture Trip", "DESDE 1959"))]),
        story("ban", "India y Pakistán", [74, 28, 2400], ["in", "pk"], [pin(WAG, "WAGAH")],
              [sc("lista", "Al ponerse el sol", who="periodista_75", titulo="CADA TARDE", filas=[["Gritos y música", .3], ["Patadas al aire", 1.1], ["Banderas abajo", 2.2]])],
              [L("El público anima como en un partido. Y las dos banderas bajan a la vez, para que ninguna quede por encima.", ["público", "partido.", "banderas", "vez,", "encima."], card=title("Las dos a la vez", "Fuente: Wikipedia", "AL PONERSE EL SOL"))]),
        story("ten", "India y Pakistán", [74, 28, 2400], ["in", "pk"], [pin(WAG, "WAGAH")],
              [sc("patada76", "Mayo de 2025", cerrada=1, text="Con la verja cerrada")],
              [L("Antes acababa con un apretón de manos. En dos mil veinticinco, tras los últimos combates, volvió sin saludo y con la verja cerrada.", ["apretón", "manos.", "2025,", "combates,", "cerrada."], "Antes acababa con un apretón de manos. En 2025, tras los últimos combates, volvió sin saludo y con la verja cerrada.", card=title("Sin apretón de manos", "Fuente: Dawn", "MAYO DE 2025"))]),
        story("q", "India y Pakistán", [74, 28, 2300], ["in", "pk"], [pin(WAG, "WAGAH")],
              [sc("patada76", "¿Irías a verlo?")],
              [L("¿Irías a verlo? Te leo en comentarios.", ["verlo?", "comentarios."], card=title("¿Irías a verlo?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🦵 Dos países enemigos cierran su frontera cada tarde a patadas. Al aire, eso sí.\n\n• Es la ceremonia de Attari-Wagah, entre la India y Pakistán\n• Se celebra desde 1959, con marchas y patadas altísimas\n• Las dos banderas bajan a la vez\n• Tradicionalmente acababa con un apretón de manos\n• En mayo de 2025, tras los combates entre los dos países, volvió sin saludo y con la verja cerrada\n\n¿Irías a verlo? 👇\n\nFuentes: Dawn, Arab News, Culture Trip, Wikipedia. Caricaturas y animaciones: G24.\n#india #pakistan #fronteras #curiosidades #g24",
}
