# «El anuncio que España no dejó quitar»: el Toro de Osborne
# Fuentes (25-12-2026, por el buscador): Escapada Rural, The Objective, Motor16, Vinetur, Qué!
#  encargo de 1956, diseño de Manolo Prieto; el primero en mayo de 1957, en Cabanillas de la Sierra (Madrid), de madera; la ley de 1988 prohíbe la publicidad en carreteras estatales; en 1994 se ordena retirarlos; el Supremo los salva en 1997; quedan unos 90
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

CAB, MAD = [-3.62, 40.83], [-3.7, 40.42]
C, V = "conductora", "pensionista"
GUION = {
    "name": "extra_toro",
    "cover_text": ["EL TORO DE LA CARRETERA", "ERA UN ANUNCIO", "Y LO IBAN A QUITAR"],
    "cover_cast": [{"who": V, "x": 540, "gest": "explica"}],
    "hook": {"cam": [-3.7, 39.6, 2400], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(CAB, "MADRID", 0.3)],
             "media": [sc("toro", "El toro de la carretera")],
             "lines": [L("El toro de las carreteras era un anuncio de brandy, y estuvo a punto de desaparecer.", ["toro", "anuncio", "brandy,", "desaparecer."])]},
    "stories": [
        story("nac", "España", [-3.7, 39.4, 3000], ["es"], [pin(CAB, "CABANILLAS DE LA SIERRA")],
              [sc("toro", "Mayo de 1957", text="El primero era de madera"), sc("toro", "Luego, de chapa", at("nac2"), text="De madera a chapa")],
              [L("El primero lo pusieron en mil novecientos cincuenta y siete, cerca de Madrid. Lo dibujó Manolo Prieto.", ["primero", "1957,", "Manolo", "Prieto."], "El primero lo pusieron en 1957, cerca de Madrid. Lo dibujó Manolo Prieto.", card=title("El primer toro", "Fuentes: Escapada Rural · The Objective", "MAYO 1957")),
               L("Era de madera. Luego los hicieron de chapa, y muy grandes.", ["madera.", "chapa,", "grandes."])]),
        story("ley", "España", [-3.7, 39.4, 2800], ["es"], [pin(MAD, "MADRID")],
              [sc("pergamino", "La ley de 1988", titulo="LEY DE CARRETERAS", sub="Año 1988", flags=["es"], sellos=[{"text": "SIN ANUNCIOS", "t": 1.4}]), sc("toro", "Le quitan las letras", at("ley2"), sin=True)],
              [L("En mil novecientos ochenta y ocho una ley prohibió los anuncios en las carreteras.", ["1988", "prohibió", "anuncios"], "En 1988 una ley prohibió los anuncios en las carreteras.", card=title("Prohibidos los anuncios", "Fuente: Vinetur", "1988")),
               L("¿Qué hicieron? Borrar el nombre. El toro se quedó, sin una sola letra.", ["Borrar", "nombre.", "toro", "letra."])]),
        story("sal", "España", [-3.7, 39.4, 3000], ["es"], [pin(MAD, "MADRID")],
              [sc("toro", "1994: orden de retirada", marca="", grua=True), sc("periodico", "El Supremo, 1997", at("sal2"), titulo="EL TORO SE QUEDA", sello="TRIBUNAL SUPREMO", sello_t=1.8, tachar=False)],
              [L("Aun así, en mil novecientos noventa y cuatro mandaron quitarlos. Y mucha gente protestó.", ["1994", "quitarlos.", "protestó."], "Aun así, en 1994 mandaron quitarlos. Y mucha gente protestó.", card=title("Orden: fuera los toros", "Fuentes: Motor16 · The Objective", "1994")),
               L("Tres años después, el Tribunal Supremo los salvó. Dijo que ya eran parte del paisaje.", ["Supremo", "salvó.", "paisaje."], "3 años después, el Tribunal Supremo los salvó. Dijo que ya eran parte del paisaje.", card=title("El Supremo los salva", "Fuente: Escapada Rural", "1997"))]),
        story("q", "España", [-3.7, 39.6, 2400], ["es"], [pin(MAD, "MADRID")],
              [sc("toro", "Quedan unos 90", marca="", text="Quedan unos 90")],
              [L("Quedan unos noventa. ¿Cuál es el tuyo? Te leo en comentarios.", ["90.", "tuyo?", "comentarios."], "Quedan unos 90. ¿Cuál es el tuyo? Te leo en comentarios.", card=title("¿Cuál es el tuyo?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🐂 El toro de las carreteras era un anuncio de brandy, y estuvo a punto de desaparecer.\n\n• El primero se puso en mayo de 1957 en Cabanillas de la Sierra, y era de madera. Lo diseñó Manolo Prieto\n• En 1988 una ley prohibió la publicidad en las carreteras, y le quitaron las letras\n• En 1994 ordenaron retirarlos, y en 1997 el Tribunal Supremo los salvó por su interés estético y cultural\n• Quedan unos 90\n\n¿Cuál es el tuyo? 👇\n\nFuentes: Escapada Rural, The Objective, Motor16, Vinetur. Caricaturas y animaciones: G24. Sin relación con la marca.\n#torodeosborne #carreteras #españa #curiosidades #g24",
}
