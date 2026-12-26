# «El aeropuerto que es de dos países»
# Fuentes (26-12-2026, por el buscador): EuroAirport (web oficial), Wikipedia, Daily Passport
#  todo en suelo francés; Francia puso el terreno y Basilea el dinero; construido en dos meses, inaugurado el 8-5-1946; convenio de 1949; códigos BSL, MLH y EAP; carretera propia hasta Suiza
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

APT = [7.53, 47.6]
GUION = {
    "name": "extra_basilea",
    "cover_text": ["FRANCIA Y SUIZA", "UN AEROPUERTO", "CON DOS PAÍSES DENTRO"],
    "cover_cast": [{"who": "soldado_suizo", "x": 540, "gest": "brazos"}],
    "hook": {"cam": [8, 46.5, 2000], "drift": [0, 0, 1.12], "countries": ["ch", "fr"], "pins": [pin(APT, "BASILEA", 0.3)],
             "media": [sc("aero79", "Dos salidas, dos países")],
             "lines": [L("En este aeropuerto sales por una puerta y estás en Francia. Sales por la otra, y vas directo a Suiza.", ["aeropuerto", "puerta", "Francia.", "otra,", "Suiza."])]},
    "stories": [
        story("don", "Francia", [8, 46.5, 2500], ["ch", "fr"], [pin(APT, "BASILEA")],
              [sc("aero79", "Basilea-Mulhouse")],
              [L("Es el de Basilea. La ciudad es suiza, pero el aeropuerto está entero en Francia.", ["Basilea.", "suiza,", "entero", "Francia."], card=title("Está entero en Francia", "Fuente: Wikipedia", "EUROAIRPORT"))]),
        story("pac", "Francia", [8, 46.5, 2500], ["ch", "fr"], [pin(APT, "BASILEA")],
              [sc("pergamino", "1946", titulo="EL TRATO", sub="Uno el suelo, otro el dinero", flags=["fr", "ch"], sello="HECHO", sello_t=2.2), sc("linea78", "Dos meses de obra", at("pac2"), hitos=[["Marzo", "Empieza|la obra", .2], ["Mayo", "Aterriza|el primero", 1.1]], marca=1)],
              [L("A los suizos les faltaba sitio. Así que Francia puso el suelo, y ellos el dinero.", ["suizos", "sitio.", "Francia", "suelo,", "dinero."], card=title("El suelo y el dinero", "Fuente: EuroAirport", "1946")),
               L("Y lo montaron en solo dos meses.", ["dos", "meses."])]),
        story("rar", "Francia", [8, 46.5, 2500], ["ch", "fr"], [pin(APT, "BASILEA")],
              [sc("lista", "Tres nombres para uno", who="soldado_suizo", titulo="SUS CÓDIGOS", filas=[["BSL: el suizo", .3], ["MLH: el francés", 1.0], ["EAP: el de los dos", 1.7]])],
              [L("Tiene una carretera propia hasta Suiza, y tres códigos distintos: el suizo, el francés y uno para los dos.", ["carretera", "Suiza,", "tres", "códigos", "dos."], card=title("Tres códigos distintos", "Fuente: Wikipedia", "BSL · MLH · EAP"))]),
        story("q", "Francia", [8, 46.5, 2000], ["ch", "fr"], [pin(APT, "BASILEA")],
              [sc("aero79", "¿Por cuál saldrías?")],
              [L("¿Tú por qué puerta saldrías? Te leo en comentarios.", ["puerta", "saldrías?", "comentarios."], card=title("¿Francia o Suiza?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "✈️ En este aeropuerto sales por una puerta y estás en Francia. Sales por la otra, y vas directo a Suiza.\n\n• Es el de Basilea-Mulhouse, y está entero en suelo francés\n• Francia puso el terreno y Basilea pagó la obra\n• Se montó en dos meses y se inauguró el 8 de mayo de 1946\n• Una carretera propia lo une con Suiza\n• Tiene tres códigos: BSL, MLH y EAP\n\n¿Por qué puerta saldrías? 👇\n\nFuentes: EuroAirport, Wikipedia, Daily Passport. Caricaturas y animaciones: G24.\n#suiza #francia #aeropuerto #curiosidades #g24",
}
