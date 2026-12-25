# «La roca que interesa a cuatro países»: Rockall
# Fuentes (25-12-2026, por el buscador): Irish Times, Press and Journal, The Spectator, Wikipedia
#  Reino Unido la reclama en 1955 (miedo a espías cerca de las pruebas de misiles); Greenpeace, 42 días en 1997; Nick Hancock, 45 días en 2014 (Press and Journal dice 43); Irlanda no reconoce los derechos británicos; Islandia y Dinamarca reclaman el fondo marino
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

ROC, LON = [-13.69, 57.6], [-0.13, 51.5]
M = "marino_uk"
GUION = {
    "name": "extra_rockall",
    "cover_text": ["ATLÁNTICO NORTE", "UNA ROCA", "PARA CUATRO PAÍSES"],
    "cover_cast": [{"who": M, "x": 540, "gest": "explica"}],
    "hook": {"cam": [-8, 52, 2000], "drift": [0, 0, 1.12], "countries": ["gb", "ie"], "pins": [pin(ROC, "ROCKALL", 0.3)],
             "media": [sc("roca", "Rockall")],
             "lines": [L("Cuatro países discuten por esta roca. Y no cabe ni una casa.", ["4", "países", "roca.", "casa."], "4 países discuten por esta roca. Y no cabe ni una casa.")]},
    "stories": [
        story("esp", "Rockall", [-8, 52.5, 2300], ["gb", "ie"], [pin(ROC, "ROCKALL"), pin(LON, "LONDRES", 0.5)],
              [sc("roca", "En mitad del Atlántico", text="Sin agua ni tierra"), sc("roca", "Septiembre de 1955", at("esp2"), who=M, flag="gb")],
              [L("Se llama Rockall, y está sola en mitad del Atlántico, al oeste de Escocia.", ["Rockall,", "Atlántico,", "Escocia."], card=title("Una roca en mitad del mar", "Fuente: Irish Times", "ROCKALL")),
               L("En mil novecientos cincuenta y cinco, los británicos plantaron allí su bandera. Tenían miedo de que la usaran espías.", ["1955,", "británicos", "bandera.", "espías."], "En 1955, los británicos plantaron allí su bandera. Tenían miedo de que la usaran espías.", card=title("Miedo a los espías", "Fuente: Press and Journal", "1955"))]),
        story("mar", "Rockall", [-10, 55, 1900], ["gb", "ie", "is", "dk"], [pin(ROC, "ROCKALL")],
              [sc("lista", "Quién discute", who=M, titulo="QUIÉN DISCUTE", filas=[["Reino Unido", .4], ["Irlanda", 1.1], ["Islandia", 1.8], ["Dinamarca", 2.5]])],
              [L("Lo que importa no es la roca, sino lo que hay alrededor: pesca, y quizá petróleo.", ["roca,", "pesca,", "petróleo."], card=title("Lo valioso está en el mar", "Fuente: Irish Times", "PESCA Y PETRÓLEO"))]),
        story("viv", "Rockall", [-8, 52.5, 2200], ["gb", "ie"], [pin(ROC, "ROCKALL")],
              [sc("roca", "Vivir en Rockall", capsula=True, text="42 días"), sc("roca", "El récord", at("viv2"), capsula=True, text="45 días, él solo")],
              [L("En mil novecientos noventa y siete, unos ecologistas aguantaron allí cuarenta y dos días, para protestar por el petróleo.", ["1997,", "ecologistas", "42", "días,", "petróleo."], "En 1997, unos ecologistas aguantaron allí 42 días, para protestar por el petróleo.", card=title("42 días en una roca", "Fuente: The Spectator", "1997")),
               L("Y en dos mil catorce, un hombre los superó. Él solo.", ["2014,", "hombre", "solo."], "Y en 2014, un hombre los superó. Él solo.", card=title("El récord es de uno solo", "Fuente: Wikipedia", "2014"))]),
        story("q", "Rockall", [-8, 52, 2000], ["gb", "ie"], [pin(ROC, "ROCKALL")],
              [sc("roca", "Rockall", capsula=True)],
              [L("¿Cuánto aguantarías tú ahí? Te leo en comentarios.", ["aguantarías", "comentarios."], card=title("¿Cuánto aguantarías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🪨 Cuatro países discuten por esta roca. Y no cabe ni una casa.\n\n• Rockall está sola en mitad del Atlántico, al oeste de Escocia\n• Los británicos la reclamaron en 1955 por miedo a que la usaran espías. Irlanda no lo acepta, e Islandia y Dinamarca reclaman el fondo del mar de alrededor\n• En 1997, tres activistas de Greenpeace vivieron allí 42 días\n• En 2014, Nick Hancock los superó en solitario\n\n¿Cuánto aguantarías tú? 👇\n\nFuentes: Irish Times, Press and Journal, The Spectator, Wikipedia. Animaciones: G24.\n#rockall #reinounido #irlanda #fronteras #g24",
}
