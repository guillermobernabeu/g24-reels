# «Cuando Franco le cambió el nombre al Athletic»: la guerra a las palabras extranjeras
# Fuentes (25-12-2026, por el buscador): BOE (orden de 16-05-1940), Athletic Club, Atlético de Madrid, RFEF, Wikipedia
#  1940: prohibidas las palabras extranjeras en rótulos y anuncios; 1941: Athletic de Bilbao pasa a Atlético, y Athletic-Aviación (Madrid) a Atlético Aviación; el de Bilbao recupera Athletic Club en 1972
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

BIL, MAD = [-2.93, 43.26], [-3.7, 40.42]
F, J = "franco_1940", "jugador_es"
GUION = {
    "name": "extra_athletic",
    "cover_text": ["ESPAÑA, 1941", "ATHLETIC NO,", "ATLÉTICO SÍ"],
    "cover_cast": [{"who": F, "x": 300, "gest": "explica"}, {"who": J, "x": 780, "gest": "duda"}],
    "hook": {"cam": [-3.5, 40.2, 2400], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(BIL, "BILBAO", 0.3)],
             "media": [sc("escudo", "Cambio de nombre")],
             "lines": [L("Franco obligó al Athletic de Bilbao a cambiarse el nombre. Sonaba demasiado inglés.", ["Franco", "Athletic", "nombre.", "inglés."])]},
    "stories": [
        story("rot", "España", [-3.2, 40, 2800], ["es"], [pin(MAD, "MADRID")],
              [sc("rotulo", "Mayo de 1940", who=F), sc("lista", "Qué se prohibió", at("rot2"), who=F, titulo="SOLO ESPAÑOL", filas=[["Rótulos", .5], ["Anuncios", 1.2], ["Muestras", 1.9]])],
              [L("En mil novecientos cuarenta, el régimen prohibió las palabras extranjeras en la calle.", ["1940,", "prohibió", "extranjeras", "calle."], "En 1940, el régimen prohibió las palabras extranjeras en la calle.", card=title("Fuera palabras extranjeras", "Fuente: BOE", "MAYO 1940")),
               L("Ni en los rótulos de las tiendas, ni en los anuncios. Y después le tocó al fútbol.", ["rótulos", "anuncios.", "fútbol."], card=title("Y luego, el fútbol", "Fuentes: BOE · RFEF", "1940 – 1941"))]),
        story("fut", "Bilbao", [-3.3, 40.6, 2900], ["es"], [pin(BIL, "BILBAO"), pin(MAD, "MADRID", 0.5)],
              [sc("escudo", "Bilbao, 1941", ahora="ATLÉTICO", text="Bilbao"), sc("escudo", "Madrid, 1941", at("fut2"), antes="ATHLETIC AVIACIÓN", ahora="ATLÉTICO AVIACIÓN", text="Madrid")],
              [L("En mil novecientos cuarenta y uno, el Athletic de Bilbao tuvo que llamarse Atlético.", ["1941,", "Bilbao", "Atlético."], "En 1941, el Athletic de Bilbao tuvo que llamarse Atlético.", card=title("De Athletic a Atlético", "Fuente: Athletic Club", "1941")),
               L("Y al de Madrid le pasó lo mismo. Por eso hoy se llama Atlético, y no Athletic.", ["Madrid", "hoy", "Atlético,", "Athletic."], card=title("El de Madrid se lo quedó", "Fuente: Atlético de Madrid", "1941"))]),
        story("vue", "Bilbao", [-3.3, 40.6, 2800], ["es"], [pin(BIL, "BILBAO")],
              [sc("escudo", "Bilbao, 1972", antes="ATLÉTICO", ahora="ATHLETIC", gest="brazos", text="1972")],
              [L("El de Bilbao recuperó su nombre en mil novecientos setenta y dos. Treinta y un años después.", ["Bilbao", "1972.", "31", "después."], "El de Bilbao recuperó su nombre en 1972. 31 años después.", card=title("Bilbao recupera el suyo", "Fuente: Athletic Club", "1972"))]),
        story("q", "España", [-3.5, 40.2, 2400], ["es"], [pin(BIL, "BILBAO")],
              [sc("escudo", "¿Y tu equipo?")],
              [L("¿De qué equipo eres tú? Te leo en comentarios.", ["equipo", "comentarios."], card=title("¿De qué equipo eres?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "⚽ Franco obligó al Athletic de Bilbao a cambiarse el nombre. Sonaba demasiado inglés.\n\n• En mayo de 1940 el régimen prohibió las palabras extranjeras en rótulos y anuncios\n• En 1941 el Athletic de Bilbao tuvo que llamarse Atlético\n• Al de Madrid le pasó lo mismo, y se quedó con el nombre nuevo\n• El de Bilbao recuperó el suyo en 1972\n\n¿De qué equipo eres? 👇\n\nFuentes: BOE, Athletic Club, Atlético de Madrid, RFEF. Caricaturas y animaciones: G24.\n#athletic #atleticodemadrid #futbol #historiadeespaña #g24",
}
