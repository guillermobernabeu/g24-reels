# «El caramelo que firmó Dalí»
# Fuentes (26-12-2026, por el buscador): Artnet, Creative Bloq, Slate
#  Enric Bernat, 1958; primero se llamó Gol; caramelo con palo para que los niños no se mancharan; 1969 Dalí dibuja la margarita en una hora y pide ponerla arriba
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

BCN = [2.17, 41.39]
D, E_ = "salvador_dali", "pastelero"
GUION = {
    "name": "extra_chupa",
    "cover_text": ["ESPAÑA, 1969", "EL CARAMELO", "QUE DIBUJÓ DALÍ"],
    "cover_cast": [{"who": D, "x": 540, "gest": "explica"}],
    "hook": {"cam": [-1, 40, 2000], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(BCN, "BARCELONA", 0.3)],
             "media": [sc("caramelo76", "Lo has visto mil veces", logo=1)],
             "lines": [L("El logotipo del Chupa Chups lo dibujó Dalí. En una hora, y en un bar.", ["logotipo", "Chupa", "Chups", "Dalí.", "hora,"])]},
    "stories": [
        story("que", "España", [-1, 40, 2900], ["es"], [pin(BCN, "BARCELONA")],
              [sc("caramelo76", "España, 1958", mano=1, text="Adiós a las manos pegajosas")],
              [L("En mil novecientos cincuenta y ocho, a Enric Bernat se le ocurrió ponerle un palo al caramelo. Así los niños no se manchaban.", ["1958,", "Enric", "Bernat", "palo", "caramelo."], "En 1958, a Enric Bernat se le ocurrió ponerle un palo al caramelo. Así los niños no se manchaban.", card=title("Un caramelo con palo", "Fuente: Artnet", "ESPAÑA, 1958"))]),
        story("nom", "España", [-1, 40, 2900], ["es"], [pin(BCN, "BARCELONA")],
              [sc("lista", "Buscando nombre", who=E_, titulo="EL NOMBRE", filas=[["Primero, Gol", .4], ["Luego, Chups", 1.6], ["Y Chupa Chups", 2.6]])],
              [L("Primero se llamó Gol, porque era redondo como un balón. Y no vendía nada.", ["Gol,", "balón.", "vendía"], card=title("Primero se llamó Gol", "Fuente: Artnet", "EL NOMBRE"))]),
        story("dal", "España", [-1, 40, 2900], ["es"], [pin(BCN, "BARCELONA")],
              [sc("atril", "Salvador Dalí, 1969", who=D, fondo="liso"), sc("caramelo76", "La margarita", at("dal2"), logo=1, text="Arriba, bien a la vista")],
              [L("Once años después, le pidió ayuda a Dalí. Y Dalí hizo una margarita sobre un papel.", ["Dalí.", "margarita", "papel."], card=title("La margarita de Dalí", "Fuente: Creative Bloq", "1969")),
               L("Y dio un consejo: ponedla arriba del todo, que se vea siempre entera.", ["consejo:", "arriba", "vea", "entera."])]),
        story("q", "España", [-1, 40, 2200], ["es"], [pin(BCN, "BARCELONA")],
              [sc("caramelo76", "¿De qué sabor?", logo=1)],
              [L("¿Cuál es tu sabor favorito? Te leo en comentarios.", ["sabor", "favorito?", "comentarios."], card=title("¿Tu sabor favorito?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🍭 El logotipo del Chupa Chups lo dibujó Dalí. En una hora, y en un bar.\n\n• Enric Bernat lanzó el caramelo con palo en 1958\n• Primero se llamó «Gol», porque era redondo como un balón, y no funcionó\n• En 1969 le pidió el logotipo a Salvador Dalí, que lo dibujó sobre un papel en una cafetería\n• Dalí pidió que fuera en la parte de arriba, para que se viera siempre entero\n\n¿Cuál es tu sabor favorito? 👇\n\nFuentes: Artnet, Creative Bloq, Slate. Caricaturas y animaciones: G24. Vídeo sin relación con la marca.\n#dali #chupachups #curiosidades #historiadeespaña #g24",
}
