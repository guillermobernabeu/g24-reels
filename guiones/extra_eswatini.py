# «El país que se cambió el nombre porque lo confundían con Suiza»
# Fuentes (26-12-2026, por el buscador): VICE, SBS, Africanews, CBC
#  Mswati III, abril de 2018 (50 años de independencia y su 50 cumpleaños): Suazilandia pasa a Esuatini; «cuando vamos fuera nos llaman Suiza» (Swaziland/Switzerland); significa «tierra de los suazis»; críticas por el coste
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MBA = [31.5, -26.5]
M = "mswati_iii"
GUION = {
    "name": "extra_eswatini",
    "cover_text": ["ESUATINI, 2018", "CAMBIÓ DE NOMBRE", "POR CULPA DE SUIZA"],
    "cover_cast": [{"who": M, "x": 540, "gest": "explica"}],
    "hook": {"cam": [29, -24, 1500], "drift": [0, 0, 1.12], "countries": ["sz"], "pins": [pin(MBA, "ESUATINI", 0.3)],
             "media": [sc("carta87", "Se equivocaban de país")],
             "lines": [L("Este país se cambió el nombre porque lo confundían con Suiza.", ["país", "nombre", "Suiza."])]},
    "stories": [
        story("que", "África", [29, -24, 1800], ["sz"], [pin(MBA, "ESUATINI")],
              [sc("lista", "En inglés", who=M, titulo="SE PARECEN", filas=[["Swaziland", .4], ["Switzerland", 1.3]])],
              [L("Era Suazilandia, un reino pequeñito del sur de África. En inglés suena casi igual que Suiza.", ["Suazilandia,", "reino", "África.", "inglés", "Suiza."], card=title("Swaziland y Switzerland", "Fuente: SBS", "SUR DE ÁFRICA"))]),
        story("rey", "África", [29, -24, 1800], ["sz"], [pin(MBA, "ESUATINI")],
              [sc("atril", "Mswati III", who=M, fondo="sz"), sc("carta87", "Nombre nuevo", at("rey2"), nuevo=True)],
              [L("El rey se quejó. Dijo que cuando salían de viaje, la gente los llamaba suizos.", ["rey", "viaje,", "suizos."], card=title("El rey se hartó", "Fuente: VICE", "ABRIL DE 2018")),
               L("Así que en dos mil dieciocho le puso Esuatini. Significa tierra de los suazis.", ["2018", "Esuatini.", "tierra", "suazis."], "Así que en 2018 le puso Esuatini. Significa tierra de los suazis.")]),
        story("pol", "África", [29, -24, 1800], ["sz"], [pin(MBA, "ESUATINI")],
              [sc("lista", "Todo a la basura", who=M, titulo="A CAMBIAR", filas=[["Leyes", .4], ["Sellos", 1.0], ["Letreros", 1.6]])],
              [L("No todos aplaudieron. Decían que cambiarlo todo iba a salir carísimo. Pero allí el rey manda mucho.", ["todos", "carísimo.", "rey", "manda"], card=title("Y no salió gratis", "Fuentes: CBC · Africanews", "LAS CRÍTICAS"))]),
        story("q", "África", [29, -24, 1500], ["sz"], [pin(MBA, "ESUATINI")],
              [sc("carta87", "¿Y tú?", nuevo=True)],
              [L("¿Qué país confundes tú siempre? Te leo en comentarios.", ["confundes", "siempre?", "comentarios."], card=title("¿Cuál confundes?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🇸🇿 Este país se cambió el nombre porque lo confundían con Suiza.\n\n• Suazilandia pasó a llamarse Esuatini en abril de 2018, al cumplir 50 años de independencia\n• El rey Mswati III dijo que en el extranjero los confundían con Suiza (en inglés, Swaziland y Switzerland)\n• Esuatini significa «tierra de los suazis»\n• Hubo críticas por el coste del cambio\n\n¿Qué país confundes tú siempre? 👇\n\nFuentes: SBS, VICE, Africanews, CBC. Caricaturas y animaciones: G24.\n#esuatini #suazilandia #suiza #curiosidades #g24",
}
