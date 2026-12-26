# «El país que tuvo que cambiarse el nombre, y antes la bandera, por su vecino»
# Fuentes (26-12-2026, por el buscador): The Objective, Emol, N1, Wikipedia (Flag of North Macedonia), Vatican News
#  Independencia 1991; bloqueo griego feb 1994-oct 1995; bandera nueva 5-oct-1995; acuerdo de Prespa jun 2018; Parlamento griego 153 de 300, ene 2019
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

SK, AT = [21.43, 42.0], [23.73, 37.98]
T, Z = "alexis_tsipras", "zoran_zaev"
GUION = {
    "name": "extra_macedonia",
    "cover_text": ["MACEDONIA", "CAMBIÓ DE NOMBRE", "POR SU VECINO"],
    "cover_cast": [{"who": Z, "x": 540, "gest": "duda"}],
    "hook": {"cam": [22, 41, 2000], "drift": [0, 0, 1.12], "countries": ["mk", "gr"], "pins": [pin(SK, "SKOPIE", 0.3)],
             "media": [sc("cartel92", "Un apellido nuevo", nuevo=1.5)],
             "lines": [L("Este país tuvo que cambiarse el nombre porque se enfadó el vecino.", ["país", "nombre", "enfadó", "vecino."])]},
    "stories": [
        story("que", "Los Balcanes", [22, 40.6, 2300], ["mk", "gr"], [pin(SK, "MACEDONIA"), pin([22.95, 40.64], "MACEDONIA GRIEGA", 1.2)],
              [sc("lista", "¿Cuál es la buena?", who=T, titulo="MACEDONIA", filas=[["Un país", .8], ["Y una región griega", 2.2]])],
              [L("Se llamaba Macedonia. Y al lado, en Grecia, hay una región que también se llama Macedonia.", ["Macedonia.", "Grecia,", "región", "Macedonia."], card=title("Dos Macedonias", "Fuente: The Objective", "DESDE 1991"))]),
        story("ban", "Los Balcanes", [22, 40.6, 2300], ["mk", "gr"], [pin(SK, "SKOPIE"), pin(AT, "ATENAS")],
              [sc("sol92", "La bandera también", cambia=5.2)],
              [L("Grecia le cerró la frontera. Decía que le habían copiado hasta el sol de la bandera. Y en mil novecientos noventa y cinco la cambiaron.", ["Grecia", "frontera.", "sol", "bandera.", "1995"], "Grecia le cerró la frontera. Decía que le habían copiado hasta el sol de la bandera. Y en 1995 la cambiaron.", card=title("Primero, la bandera", "Fuente: Wikipedia", "1994 – 1995"))]),
        story("fin", "Los Balcanes", [22, 40.6, 2300], ["mk", "gr"], [pin(SK, "SKOPIE"), pin(AT, "ATENAS")],
              [sc("duo", "El acuerdo de 2018", a=Z, b=T, na="Zaev", nb="Tsipras"), at("fin2", sc("cartel92", "Desde 2019", nuevo=.6, text="Desde 2019"))],
              [L("La pelea por el nombre duró más de veinticinco años.", ["pelea", "nombre", "25", "años."], "La pelea por el nombre duró más de 25 años.", card=title("Veintisiete años después", "Fuentes: Emol · N1", "ACUERDO DE PRESPA")),
               L("La arreglaron con dos palabras: del Norte.", ["dos", "palabras:", "Norte."])]),
        story("q", "Los Balcanes", [22, 41, 2000], ["mk", "gr"], [pin(SK, "SKOPIE")],
              [sc("cartel92", "¿Tú qué harías?", nuevo=.4)],
              [L("¿Tú habrías cedido? Te leo en comentarios.", ["cedido?", "comentarios."], card=title("¿Habrías cedido?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🇲🇰 Este país tuvo que cambiarse el nombre porque se enfadó el vecino.\n\n• En 1991 se independizó como Macedonia, igual que la región griega de al lado\n• Grecia le impuso un bloqueo en 1994, también por el sol de su bandera\n• En octubre de 1995 cambió la bandera\n• En 2018 Zaev y Tsipras firmaron el acuerdo de Prespa. Desde 2019 es Macedonia del Norte\n\n¿Tú habrías cedido? 👇\n\nFuentes: The Objective, Emol, N1, Wikipedia. Caricaturas y animaciones: G24.\n#macedonia #grecia #banderas #geopolitica #g24",
}
