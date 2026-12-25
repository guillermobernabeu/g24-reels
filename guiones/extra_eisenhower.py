# «El día que Franco paseó con el presidente de Estados Unidos»
# Fuentes (25-12-2026, por el buscador): Departamento de Estado de EE. UU. (FRUS 1958-60, vol. VII, doc. 317), The American Presidency Project, El Independiente, Wikipedia
#  21 y 22 de diciembre de 1959; primera visita de un presidente de EE. UU.; al principio se había decidido no pasar por España; cerca de un millón de personas (ABC habla de 1,5)
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD, WAS = [-3.7, 40.42], [-77.04, 38.9]
F, E = "franco_mayor", "dwight_eisenhower"
PAR = dict(a=E, b=F, fa="us", fb="es")
GUION = {
    "name": "extra_eisenhower",
    "cover_text": ["MADRID, 1959", "FRANCO Y EL", "PRESIDENTE DE EE. UU."],
    "cover_cast": [{"who": E, "x": 300, "gest": "saluda"}, {"who": F, "x": 780, "gest": "explica"}],
    "hook": {"cam": [-3.4, 39.8, 2400], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "MADRID", 0.3)],
             "media": [sc("desfile", "Madrid, diciembre de 1959", **PAR)],
             "lines": [L("Un presidente de Estados Unidos y un dictador, juntos en un coche por Madrid.", ["Estados", "Unidos", "dictador,", "Madrid."])]},
    "stories": [
        story("no", "España", [-3, 39.8, 2200], ["es"], [pin(MAD, "MADRID")],
              [sc("pergamino", "El primer plan", titulo="GIRA DEL PRESIDENTE", sub="España, fuera de la lista", flags=["us"], sellos=[{"text": "SIN ESPAÑA", "t": 1.6}]), sc("atril", "Eisenhower", at("no2"), who=E, fondo="us")],
              [L("Eisenhower iba a hacer una gran gira, y al principio España no entraba.", ["Eisenhower", "gira,", "no"], card=title("España no estaba en la lista", "Fuente: Departamento de Estado de EE. UU.", "1959")),
               L("Franco había sido amigo de Hitler, y muchos países no querían ni verlo.", ["Franco", "Hitler,", "verlo."])]),
        story("si", "Torrejón", [-3.5, 39.6, 3000], ["es"], [pin([-3.45, 40.48], "TORREJÓN")],
              [sc("garita", "El motivo", a="us", b="es", who=E, who2=F, na="EE. UU.", nb="España"), sc("desfile", "21 de diciembre de 1959", at("si2"), text="Casi un millón de personas", **PAR)],
              [L("Pero Estados Unidos ya tenía bases militares aquí. Y al final, vino.", ["bases", "vino."], card=title("Las bases pesaron más", "Fuente: El Independiente", "21 DIC 1959")),
               L("Casi un millón de personas salió a la calle a verlos pasar.", ["1", "millón", "calle"], "Casi 1 millón de personas salió a la calle a verlos pasar.", card=title("Casi un millón en la calle", "Fuente: Wikipedia", "MADRID"))]),
        story("fin", "Madrid", [-3.4, 39.6, 2700], ["es"], [pin(MAD, "MADRID")],
              [sc("atril", "Franco", who=F, fondo="es"), sc("periodico", "La portada", at("fin2"), titulo="FRANCO YA NO ESTÁ SOLO", sello="1959", tachar=False)],
              [L("Era la primera vez que un presidente de Estados Unidos visitaba España.", ["primera", "presidente", "España."], card=title("La foto que Franco quería", "Fuentes: El Independiente · Wikipedia", "1959")),
               L("Y para Franco fue el mejor regalo: la foto que decía que ya no estaba solo.", ["Franco", "regalo:", "foto", "solo."])]),
        story("q", "España", [-3.4, 39.8, 2400], ["es"], [pin(MAD, "MADRID")],
              [sc("desfile", "Madrid, 1959", **PAR)],
              [L("¿Hizo bien en venir? Te leo en comentarios.", ["venir?", "comentarios."], card=title("¿Hizo bien?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🚗 Un presidente de Estados Unidos y un dictador, juntos en un coche por Madrid.\n\n• Al principio, España no entraba en la gira de Eisenhower\n• Pero Estados Unidos ya tenía bases militares aquí, y el 21 de diciembre de 1959 aterrizó en Torrejón\n• Casi un millón de personas salió a la calle\n• Para Franco era la foto que decía que ya no estaba solo\n\n¿Hizo bien en venir? 👇\n\nFuentes: Departamento de Estado de EE. UU., El Independiente, Wikipedia. Caricaturas y animaciones: G24.\n#franco #eisenhower #historiadeespaña #madrid #g24",
}
