# «Perejil: 28 militares para una isla vacía»
# Fuentes (25-12-2026, por el buscador): Público, El Faro de Ceuta, El Debate, Wikipedia
#  11-7-2002 desembarco marroquí; 17-7 operación española, 28 militares, seis marroquíes, sin disparos; 20-7 acuerdo con mediación de Powell
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, clip, im, pin, sc, story, title, who

PER, CEU = [-5.418, 35.914], [-5.31, 35.89]
GUION = {
    "name": "extra_perejil",
    "cover_text": ["ESPAÑA Y MARRUECOS, 2002", "28 MILITARES", "PARA UNA ISLA VACÍA"],
    "cover_cast": [{"who": "soldado_es", "x": 310, "gest": "explica"}, {"who": "gendarme_ma", "x": 770, "gest": "duda"}],
    "hook": {"cam": [-5.2, 36.0, 4200], "drift": [0, 0, 1.2], "countries": ["es", "ma"], "pins": [pin(PER, "PEREJIL", 0.4)],
             "media": [sc("islote", "Isla de Perejil", fase="espana")],
             "lines": [L("España mandó helicópteros y soldados para recuperar una isla donde no vive nadie.", ["helicópteros", "isla", "nadie."])]},
    "stories": [
        story("isl", "Estrecho de Gibraltar", [-5.40, 35.95, 9000], ["es", "ma"], [pin(PER, "PEREJIL")],
              [sc("islote", "Isla de Perejil", fase="medida")],
              [L("Se llama Perejil. Está a unos doscientos metros de la costa de Marruecos y muy cerca de Ceuta.", ["Perejil.", "200", "Ceuta."],
                 "Se llama Perejil. Está a unos 200 metros de la costa de Marruecos y muy cerca de Ceuta.", title("Una roca sin agua, sin casas y sin vecinos", "Fuentes: Público · El Faro de Ceuta"))]),
        story("oct", "Isla de Perejil", [-5.41, 35.93, 8000], ["es", "ma"], [pin(PER, "PEREJIL")],
              [sc("islote", "11 de julio de 2002", fase="marruecos")],
              [L("En julio de dos mil dos, un grupo de gendarmes marroquíes desembarcó y puso su bandera.", ["2002,", "marroquíes", "bandera."],
                 "En julio de 2002, un grupo de gendarmes marroquíes desembarcó y puso su bandera.", title("Marruecos planta su bandera", "Fuente: Público", "JUL 2002"))],
              [who("gendarme_ma", at("oct1", "gendarmes"), "Gendarme", "Marruecos", "der", "saluda")]),
        story("ope", "Isla de Perejil", [-5.6, 36.0, 6500], ["es", "ma"], [pin(PER, "PEREJIL")],
              [sc("duo", "La orden", a="jose_maria_aznar", b="soldado_es", na="Aznar", nb="Ejército", fondo="mar"), sc("islote", "17 de julio de 2002", at("ope2"), fase="espana")],
              [L("El presidente José María Aznar ordenó recuperarla.", ["Aznar", "recuperarla."], card=title("La operación empezó al amanecer", "Fuentes: Público · El Debate", "17 JUL 2002")),
               L("Al amanecer, veintiocho militares bajaron de los helicópteros y la tomaron sin disparar un tiro.", ["28", "sin", "tiro."],
                 "Al amanecer, 28 militares bajaron de los helicópteros y la tomaron sin disparar un tiro.")],
              [who("jose_maria_aznar", at("ope1", "José"), "José María Aznar", "Presidente en 2002", "izq", "explica", at("ope2")),
               who("soldado_es", at("ope2", "militares"), "Operaciones Especiales", "Ejército de Tierra", "der", "senala")]),
        story("tri", "Madrid", [-3.7, 40.0, 3000], ["es"], [pin([-3.7, 40.42], "MADRID")],
              [sc("atril", "Federico Trillo", who="federico_trillo", fondo="es")],
              [L("El ministro de Defensa, Federico Trillo, lo contó con una frase que se hizo famosa: al alba.", ["Trillo,", "famosa:", "alba."], card=title("La frase que todos recuerdan", "Fuentes: Público · El Debate", "JUL 2002"))],
              [who("federico_trillo", at("tri1", "Federico"), "Federico Trillo", "Ministro de Defensa en 2002", "der", "explica", bubble={"text": "Al alba…", "at": at("tri1", "alba"), "dur": 2.5})]),
        story("pow", "Washington", [-5.5, 36.4, 4600], ["es", "ma"], [pin(PER, "PEREJIL")],
              [sc("duo", "El acuerdo", a="gendarme_ma", b="soldado_es", na="Marruecos", nb="España", fondo="mar", obj="isla"), sc("islote", "Así quedó", at("pow2"), fase="vacio")],
              [L("Al final medió Estados Unidos. Colin Powell consiguió un trato: todos fuera.", ["Powell", "todos", "fuera."], card=title("El trato: todos fuera", "Fuentes: Público · Wikipedia", "20 JUL 2002")),
               L("Y así sigue la isla. Sin soldados y sin banderas.", ["Sin", "soldados", "banderas."])],
              [who("colin_powell", at("pow1", "Colin"), "Colin Powell", "Secretario de Estado de EE. UU.", "der", "explica")]),
        story("q", "Isla de Perejil", [-5.4, 35.95, 6000], ["es", "ma"], [pin(PER, "PEREJIL")],
              [sc("duo", "¿Tú qué harías?", a="jose_maria_aznar", b="gendarme_ma", na="España", nb="Marruecos", fondo="mar", obj="isla")],
              [L("¿Hizo bien España en mandar soldados? Te leo en comentarios.", ["España", "soldados?", "comentarios."], card=title("¿Mereció la pena?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🏝️ En 2002, España mandó helicópteros y 28 militares para recuperar una isla donde no vive nadie.\n\n• Perejil está a unos 200 metros de Marruecos\n• Gendarmes marroquíes pusieron allí su bandera\n• España la recuperó sin disparar un tiro\n• EE. UU. medió y la isla volvió a quedar vacía\n\n¿Hizo bien España? 👇\n\nFuentes: Público, El Faro de Ceuta, El Debate. Caricaturas y animaciones: G24. Fotos (Wikimedia Commons): @CRED@.\n#perejil #marruecos #españa #ceuta #historia #g24",
}
