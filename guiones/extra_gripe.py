# «La gripe española no era española»
# Fuentes (26-12-2026, por el buscador): Organización Panamericana de la Salud, Universitat Oberta de Catalunya, La Nación, Dialnet
#  Uno de los primeros casos conocidos: Fort Riley (Kansas), marzo de 1918; censura de guerra; España neutral lo publicó; origen exacto discutido. Sin cifras de víctimas.
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

KS, MA = [-96.8, 39.1], [-3.7, 40.42]
A = "alfonso_xiii"
GUION = {
    "name": "extra_gripe",
    "cover_text": ["AÑO 1918", "LA GRIPE ESPAÑOLA", "NO ERA ESPAÑOLA"],
    "cover_cast": [{"who": A, "x": 540, "gest": "duda"}],
    "hook": {"cam": [-3.7, 41, 1900], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MA, "MADRID", 0.3)],
             "media": [sc("prensa95", "Marzo a mayo de 1918", dice=1.6)],
             "lines": [L("La gripe española no era española. España solo fue la que lo contó.", ["gripe", "española", "no", "contó."])]},
    "stories": [
        story("que", "El mundo en 1918", [-45, 40, 1000], ["es", "us"], [pin(KS, "KANSAS"), pin(MA, "MADRID", 1.6)],
              [sc("linea78", "Los primeros casos", hitos=[["Marzo", "Un cuartel|de Kansas", .5], ["Mayo", "España|lo publica", 3.0]], marca=0)],
              [L("Uno de los primeros casos conocidos salió de un cuartel de Estados Unidos, en marzo de mil novecientos dieciocho.", ["primeros", "cuartel", "Estados", "Unidos,", "1918."], "Uno de los primeros casos conocidos salió de un cuartel de Estados Unidos, en marzo de 1918.", card=title("Empezó en un cuartel", "Fuente: Org. Panamericana de la Salud", "MARZO DE 1918"))]),
        story("cen", "Europa", [0, 46, 1700], ["es", "fr", "gb"], [pin(MA, "MADRID")],
              [sc("prensa95", "La prensa de aquellos días", dice=4.4, text="Censura de guerra")],
              [L("Pero estaban en plena guerra mundial, y la censura no dejaba publicarlo. España era neutral. Y aquí sí salió en los periódicos.", ["guerra", "censura", "España", "neutral.", "periódicos."], card=title("Los demás, callados", "Fuente: Univ. Oberta de Catalunya", "PRIMERA GUERRA MUNDIAL"))]),
        story("rey", "España", [-3.7, 40, 2300], ["es"], [pin(MA, "MADRID")],
              [sc("atril", "Alfonso XIII", who=A, fondo="liso")],
              [L("Encima enfermó hasta el rey, Alfonso Trece. Y el mundo entero pensó que venía de aquí.", ["enfermó", "rey,", "Alfonso", "XIII.", "aquí."], "Encima enfermó hasta el rey, Alfonso XIII. Y el mundo entero pensó que venía de aquí.", card=title("Hasta el rey cayó", "Fuente: El Español", "PRIMAVERA DE 1918"))]),
        story("q", "España", [-3.7, 40, 2100], ["es"], [pin(MA, "MADRID")],
              [sc("prensa95", "¿Lo sabías?", dice=.3)],
              [L("¿Habías oído lo contrario? Te leo en comentarios.", ["contrario?", "comentarios."], card=title("¿Lo sabías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🤧 La gripe española no era española. España solo fue la que lo contó.\n\n• Uno de los primeros casos conocidos se registró en marzo de 1918 en un cuartel de Kansas. El origen exacto sigue en discusión\n• Los países en guerra censuraban la noticia para no dar pistas al enemigo\n• España era neutral y sus periódicos sí lo publicaron. Enfermó hasta Alfonso XIII\n• Y así se quedó con el nombre\n\n¿Habías oído lo contrario? 👇\n\nFuentes: Organización Panamericana de la Salud, UOC, El Español. Caricaturas y animaciones: G24.\n#historia #1918 #gripeespañola #curiosidades #g24",
}
