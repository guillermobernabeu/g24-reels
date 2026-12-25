# «Por qué hay bases de Estados Unidos en España»: Pactos de Madrid, 1953
# Fuentes (25-12-2026, por el buscador): UNED, El Orden Mundial, FRUS (Departamento de Estado), Noticias de Navarra, Wikipedia
#  Septiembre de 1953 (día 23 o 26 según la fuente: no se dice). Nota secreta (Viñas). Eisenhower en Madrid 21 y 22-12-1959
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, clip, im, pin, sc, story, title, who

ROT, MOR, TOR, ZAR = [-6.35, 36.64], [-5.61, 37.17], [-3.45, 40.49], [-1.04, 41.66]
GUION = {
    "name": "extra_bases",
    "cover_text": ["EL PACTO DE 1953", "BASES POR DÓLARES", "FRANCO Y ESTADOS UNIDOS"],
    "cover_cast": [{"who": "franco_mayor", "x": 310, "gest": "explica"}, {"who": "dwight_eisenhower", "x": 770, "gest": "saluda"}],
    "hook": {"cam": [-5.5, 38.5, 2700], "drift": [0, 0, 1.2], "countries": ["es"], "pins": [pin(ROT, "ROTA", 0.4), pin(MOR, "MORÓN", 0.6)],
             "media": [clip("rota.mp4", 0, "Base naval de Rota", "MARINA DE EE. UU.")],
             "lines": [L("¿Por qué hay militares de Estados Unidos en España? Por un trato que hizo Franco.", ["Estados", "Unidos", "Franco."])]},
    "stories": [
        story("ais", "España", [-3.7, 40.2, 2400], ["es"], [],
              [sc("puerta", "España, sola", who="franco_mayor")],
              [L("Tras la Segunda Guerra Mundial, España se quedó sola. Muchos países retiraron a sus embajadores.", ["sola.", "embajadores."], card=title("Una España sola y sin dinero", "Fuente: El Orden Mundial", "1946"))]),
        story("pac", "Madrid", [-20, 42, 1100], ["es", "us"], [],
              [sc("atril", "Eisenhower, presidente en 1953", who="dwight_eisenhower", fondo="us"), sc("pase", "El trato de 1953", at("pac2"), a="dwight_eisenhower", b="franco_mayor", na="Estados Unidos", nb="España", obj="dolares", fondo="congreso")],
              [L("Pero en mil novecientos cincuenta y tres, Estados Unidos necesitaba bases cerca de la Unión Soviética.", ["1953,", "bases", "Soviética."],
                 "Pero en 1953, Estados Unidos necesitaba bases cerca de la Unión Soviética.", title("Bases a cambio de dólares y armas", "Fuentes: UNED · El Orden Mundial", "SEP 1953")),
               L("Y Franco necesitaba dinero. Así que hicieron un trato: bases a cambio de dólares y armas.", ["Franco", "bases", "dólares", "armas."])],
              [who("franco_mayor", at("pac2", "Franco"), "Francisco Franco", "Dictador de España", "der", "explica")], arcs=[{"from": [-77.0, 38.9], "to": [-3.7, 40.4], "at": 0.4, "dur": 1.6}]),
        story("bas", "Cuatro bases", [-3.8, 39.2, 3000], ["es"], [pin(ROT, "ROTA", at("bas1", "Rota")), pin(MOR, "MORÓN", at("bas1", "Morón")), pin(TOR, "TORREJÓN", at("bas1", "Torrejón")), pin(ZAR, "ZARAGOZA", at("bas1", "Zaragoza"))],
              [clip("b52_repostaje.mp4", 0, "Avión militar de EE. UU. (hoy)", "FUERZA AÉREA DE EE. UU."), sc("pergamino", "La nota secreta", at("bas2"), titulo="NOTA ADICIONAL", sub="Pactos de Madrid, 1953", flags=["es", "us"], sellos=[{"text": "SECRETO", "t": 1.0}])],
              [L("Salieron cuatro grandes: Rota, Morón, Torrejón y Zaragoza.", ["4", "Rota,", "Morón,", "Torrejón", "Zaragoza."], "Salieron 4 grandes: Rota, Morón, Torrejón y Zaragoza.", title("Cuatro bases y una nota secreta", "Fuentes: UNED · Á. Viñas", "1953")),
               L("Y una nota secreta. En caso de amenaza comunista, Estados Unidos podía usarlas sin consultar a España.", ["secreta.", "sin", "consultar"])]),
        story("eis", "Madrid", [-3.7, 40.4, 3400], ["es"], [pin([-3.7, 40.42], "MADRID")],
              [im("eisenhower_franco.jpg", "Franco y Eisenhower, 1959")],
              [L("En mil novecientos cincuenta y nueve, el presidente Eisenhower visitó Madrid y se despidió de Franco con un abrazo.", ["1959,", "Eisenhower", "abrazo."],
                 "En 1959, el presidente Eisenhower visitó Madrid y se despidió de Franco con un abrazo.", title("El abrazo que Franco necesitaba", "Fuente: SuperStock · Wikipedia", "DIC 1959"))],
              [who("dwight_eisenhower", at("eis1", "Eisenhower"), "Dwight Eisenhower", "Presidente de EE. UU.", "der", "saluda")]),
        story("hoy", "Rota y Morón", [-5.9, 37.2, 5000], ["es"], [pin(ROT, "ROTA"), pin(MOR, "MORÓN")],
              [clip("rota.mp4", 6, "Base naval de Rota", "MARINA DE EE. UU."), sc("duo", "El trato de 1953", at("hoy2"), a="franco_mayor", b="dwight_eisenhower", na="Franco", nb="Eisenhower", fondo="sol")],
              [L("Más de setenta años después, siguen dos: Rota y Morón.", ["70", "Rota", "Morón."], "Más de 70 años después, siguen 2: Rota y Morón.", title("Rota y Morón siguen abiertas", "Fuente: El Español", "HOY")),
               L("¿Las dejarías o las cerrarías? Te leo en comentarios.", ["dejarías", "cerrarías?", "comentarios."])]),
    ],
    "post": "🇪🇸🇺🇸 ¿Por qué hay militares de Estados Unidos en España? Por un trato que hizo Franco.\n\n• 1953: bases a cambio de dólares y armas\n• Rota, Morón, Torrejón y Zaragoza\n• Había una nota secreta para usarlas sin consultar\n• 1959: Eisenhower visita Madrid\n• Hoy siguen Rota y Morón\n\n¿Las dejarías o las cerrarías? 👇\n\nFuentes: UNED, El Orden Mundial, El Español. Caricaturas y animaciones: G24. Fotos y clips (Wikimedia Commons): @CRED@.\n#rota #moron #franco #estadosunidos #historia #g24",
}
