# «La estación española del oro nazi»: Canfranc
# Fuentes (25-12-2026, por el buscador): CNN, La Nación, elDiario.es, Jot Down, Wikipedia
#  inaugurada en 1928, 241 m; 1942-1944: oro del Reichsbank a cambio de wolframio; unas 86 toneladas según el investigador Campo Fraile (cifra discutida); cierre internacional en 1970 por un accidente en un puente francés; hotel de lujo desde enero de 2023
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

CAN, MAD, BER = [-0.51, 42.75], [-3.7, 40.42], [13.4, 52.52]
F, H, C = "franco_1940", "adolf_hitler", "conductora"
GUION = {
    "name": "extra_canfranc",
    "cover_text": ["CANFRANC, HUESCA", "LA ESTACIÓN", "DEL ORO NAZI"],
    "cover_cast": [{"who": F, "x": 540, "gest": "explica"}],
    "hook": {"cam": [-1.5, 40.6, 2600], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(CAN, "CANFRANC", 0.3)],
             "media": [sc("estacion", "La estación de Canfranc", oro=True)],
             "lines": [L("Por esta estación de tren española pasaron toneladas de oro nazi.", ["estación", "española", "oro", "nazi."])]},
    "stories": [
        story("can", "Canfranc", [-1.5, 41, 3500], ["es", "fr"], [pin(CAN, "CANFRANC")],
              [sc("estacion", "Inaugurada en 1928", text="241 metros de largo"), sc("atril", "Adolf Hitler", at("can2"), who=H, fondo="liso")],
              [L("Es Canfranc, en Huesca, en plena frontera con Francia. Un edificio enorme en mitad del Pirineo.", ["Canfranc,", "Huesca,", "Francia.", "Pirineo."], card=title("Un gigante en el Pirineo", "Fuente: CNN", "1928")),
               L("En la guerra mundial, Hitler necesitaba una cosa que había en España: wolframio.", ["Hitler", "España:", "wolframio."], card=title("Hitler quería wolframio", "Fuente: La Nación", "1942 – 1944"))]),
        story("oro", "Canfranc", [-1.5, 41, 3200], ["es", "fr"], [pin(CAN, "CANFRANC")],
              [sc("lista", "El cambio", who=F, titulo="EL TRATO", filas=[["Sale wolframio", .5], ["Entra oro", 1.8]]), sc("estacion", "De noche y sin ruido", at("oro2"), oro=True, text="Unas 86 toneladas")],
              [L("Es un metal que hace más duras las balas y los cañones. Y Alemania lo pagaba con oro.", ["metal", "balas", "Alemania", "oro."], card=title("Metal a cambio de oro", "Fuente: La Nación", "EL TRATO")),
               L("Un investigador calcula ochenta y seis toneladas. Parte era oro robado en países ocupados.", ["86", "toneladas.", "robado"], "Un investigador calcula 86 toneladas. Parte era oro robado en países ocupados.", card=title("Parte era oro robado", "Fuentes: CNN · La Nación", "86 TONELADAS"))]),
        story("cer", "Canfranc", [-1.5, 41, 3000], ["es", "fr"], [pin(CAN, "CANFRANC")],
              [sc("estacion", "Abandonada", vacia=True), sc("estacion", "Un hotel de lujo", at("cer2"), text="Hotel desde 2023")],
              [L("En mil novecientos setenta, un accidente rompió un puente en Francia, y la estación quedó abandonada.", ["1970,", "puente", "Francia,", "abandonada."], "En 1970, un accidente rompió un puente en Francia, y la estación quedó abandonada.", card=title("Un puente roto la cerró", "Fuente: Wikipedia", "1970")),
               L("Hoy es un hotel de lujo.", ["hotel", "lujo."], card=title("Ahora es un hotel de lujo", "Fuente: elDiario.es", "2023"))]),
        story("q", "Canfranc", [-1.5, 40.6, 2600], ["es"], [pin(CAN, "CANFRANC")],
              [sc("estacion", "Canfranc")],
              [L("¿Has estado en Canfranc? Te leo en comentarios.", ["Canfranc?", "comentarios."], card=title("¿Has estado?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🚂 Por esta estación de tren española pasaron toneladas de oro nazi.\n\n• Canfranc, en Huesca, está en plena frontera con Francia\n• Hitler necesitaba wolframio español para sus balas y cañones, y lo pagaba con oro\n• Un investigador calcula 86 toneladas entre 1942 y 1943. La cifra exacta se discute\n• En 1970 un accidente rompió un puente en Francia y se quedó vacía. Desde 2023 es un hotel de lujo\n\n¿Has estado? 👇\n\nFuentes: CNN, La Nación, elDiario.es, Wikipedia. Caricaturas y animaciones: G24.\n#canfranc #huesca #segundaguerramundial #historiadeespaña #g24",
}
