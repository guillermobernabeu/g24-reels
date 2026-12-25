# «Franco escribió una película con nombre falso»: Raza
# Fuentes (25-12-2026, por el buscador): Patrimonio Nacional (registro de autoridad), Wikipedia, La Izquierda Diario, Universitat de València
#  «Raza», 1942, de José Luis Sáenz de Heredia, sobre un texto de Franco firmado «Jaime de Andrade»; reestreno de 1950 («Espíritu de una raza») con unos 10 minutos menos; «Jakim Boor»: artículos en Arriba, 1946-52
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD = [-3.7, 40.42]
F = "franco_1940"
GUION = {
    "name": "extra_raza",
    "cover_text": ["ESPAÑA, 1942", "LA PELÍCULA", "QUE ESCRIBIÓ FRANCO"],
    "cover_cast": [{"who": F, "x": 540, "gest": "explica"}],
    "hook": {"cam": [-3.4, 39.8, 2400], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "MADRID", 0.3)],
             "media": [sc("maquina", "El guionista secreto", who=F, titulo="RAZA", firma="Jaime de Andrade")],
             "lines": [L("Franco escribió una película, y la firmó con un nombre falso.", ["Franco", "película,", "falso."])]},
    "stories": [
        story("raz", "España", [-3, 39.6, 2700], ["es"], [pin(MAD, "MADRID")],
              [sc("cine", "Estreno en 1942", titulo="RAZA", sub="1942"), sc("atril", "¿Quién es el autor?", at("raz2"), who=F, fondo="es")],
              [L("Se llamaba Raza, se estrenó en mil novecientos cuarenta y dos, y contaba la guerra a su manera.", ["Raza,", "1942,", "guerra"], "Se llamaba Raza, se estrenó en 1942, y contaba la guerra a su manera.", card=title("«Raza», la película", "Fuente: Wikipedia", "1942")),
               L("El autor era un tal Jaime de Andrade. O sea, Franco.", ["Jaime", "Andrade.", "Franco."], card=title("Jaime de Andrade era Franco", "Fuente: Patrimonio Nacional", "SEUDÓNIMO"))]),
        story("fam", "España", [-3.7, 39.6, 3000], ["es"], [pin(MAD, "MADRID")],
              [sc("lista", "La trama", who=F, titulo="EL GUION", filas=[["Familia militar", .6], ["Hijo héroe", 1.6], ["Hermano rival", 2.6]]), sc("cine", "En los cines", at("fam2"), titulo="PAGADA", sub="Con dinero del Estado")],
              [L("Va de una familia de militares, partida en dos por la guerra. Se parecía a la suya, pero en bonito.", ["militares,", "guerra.", "suya,"], card=title("Su familia, pero en bonito", "Fuente: Wikipedia", "EL ARGUMENTO")),
               L("Y la pagó el Estado.", ["pagó", "Estado."])]),
        story("cor", "España", [-3.7, 39.6, 2800], ["es"], [pin(MAD, "MADRID")],
              [sc("pergamino", "La nueva versión", titulo="ESPÍRITU DE UNA RAZA", sub="Versión de 1950", flags=["es"], sellos=[{"text": "RECORTADA", "t": 1.8}]), sc("lista", "Lo que se cortó", at("cor2"), who="censor", titulo="FUERA", filas=[["Símbolos fascistas", .4], ["Críticas a EE. UU.", 1.4]])],
              [L("En mil novecientos cincuenta la estrenaron otra vez, con otro título y diez minutos menos.", ["1950", "título", "10", "menos."], "En 1950 la estrenaron otra vez, con otro título y 10 minutos menos.", card=title("La película, recortada", "Fuente: La Izquierda Diario", "1950")),
               L("Quitaron símbolos fascistas y críticas a Estados Unidos. Ahora tocaba llevarse bien.", ["fascistas", "Estados", "Unidos.", "bien."])]),
        story("boo", "España", [-3.7, 39.6, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("maquina", "Otro nombre falso", who=F, titulo="MASONERÍA", firma="Jakim Boor")],
              [L("Y no fue su único nombre falso. En la prensa firmaba como Jakim Boor, para atacar a los masones.", ["falso.", "Jakim", "Boor,", "masones."], card=title("También era Jakim Boor", "Fuente: Patrimonio Nacional", "1946 – 1952"))]),
        story("q", "España", [-3.4, 39.8, 2400], ["es"], [pin(MAD, "MADRID")],
              [sc("cine", "¿La verías?", titulo="RAZA", sub="De Jaime de Andrade")],
              [L("¿La verías? Te leo en comentarios.", ["verías?", "comentarios."], card=title("¿La verías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🎬 Franco escribió una película, y la firmó con un nombre falso.\n\n• «Raza» se estrenó en 1942, y el autor era un tal Jaime de Andrade: Franco\n• En 1950 la reestrenaron con otro título y unos 10 minutos menos: fuera símbolos fascistas y críticas a Estados Unidos\n• En la prensa usó otro nombre falso, Jakim Boor, para atacar a los masones\n\n¿La verías? 👇\n\nFuentes: Patrimonio Nacional, Wikipedia, La Izquierda Diario. Caricaturas y animaciones: G24.\n#franco #raza #cine #historiadeespaña #g24",
}
