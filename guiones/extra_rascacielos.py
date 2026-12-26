# «El rascacielos de Franco»
# Fuentes (26-12-2026, por el buscador): esMadrid, Wikipedia, Mirador Madrid
#  Edificio España 1948-1953, hermanos Otamendi, hotel de 360 habitaciones, 184 pisos, 300 oficinas, piscina en la azotea; superado por la Torre de Madrid (1957, 142 m); años cerrado; reabre como hotel Riu en 2019
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD = [-3.71, 40.42]
F = "franco_1940"
GUION = {
    "name": "extra_rascacielos",
    "cover_text": ["MADRID, 1953", "EL RASCACIELOS", "PARA PRESUMIR"],
    "cover_cast": [{"who": F, "x": 540, "gest": "brazos"}],
    "hook": {"cam": [-3.7, 40, 2000], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "MADRID", 0.3)],
             "media": [sc("rasca74", "Edificio España", modo="crece")],
             "lines": [L("España salía del hambre, y Franco levantó un rascacielos para presumir.", ["España", "hambre,", "Franco", "rascacielos", "presumir."])]},
    "stories": [
        story("que", "España", [-3.7, 40, 2900], ["es"], [pin(MAD, "PLAZA DE ESPAÑA")],
              [sc("rasca74", "1948 – 1953", modo="crece", text="El más alto de España")],
              [L("Es el Edificio España, en Madrid. Se acabó en mil novecientos cincuenta y tres, y era el más alto del país.", ["Edificio", "España,", "1953,", "más", "alto"], "Es el Edificio España, en Madrid. Se acabó en 1953, y era el más alto del país.", card=title("El más alto de España", "Fuente: esMadrid", "MADRID, 1953"))]),
        story("den", "España", [-3.7, 40, 2900], ["es"], [pin(MAD, "PLAZA DE ESPAÑA")],
              [sc("lista", "Una ciudad en vertical", who="camarera", titulo="DENTRO HABÍA", filas=[["Un hotel", .3], ["184 pisos", 1.0], ["Piscina arriba", 2.0]])],
              [L("Dentro había un hotel, pisos, oficinas, tiendas, y una piscina en la azotea.", ["hotel,", "pisos,", "oficinas,", "piscina", "azotea."], card=title("Una ciudad en vertical", "Fuente: Wikipedia", "POR DENTRO")),
               ]),
        story("vac", "España", [-3.7, 40, 2900], ["es"], [pin(MAD, "PLAZA DE ESPAÑA")],
              [sc("rasca74", "Años vacío", modo="vacio"), sc("rasca74", "2019", at("vac2"), modo="luz", text="Otra vez hotel")],
              [L("El récord le duró cuatro años. Y mucho después se quedó vacío, con las luces apagadas.", ["récord", "cuatro", "años.", "vacío,", "apagadas."], card=title("Con las luces apagadas", "Fuente: Mirador Madrid", "SIGLO XXI")),
               L("Reabrió en dos mil diecinueve. Hoy vuelve a ser un hotel.", ["2019.", "Hoy", "hotel."], "Reabrió en 2019. Hoy vuelve a ser un hotel.")]),
        story("q", "España", [-3.7, 40, 2200], ["es"], [pin(MAD, "PLAZA DE ESPAÑA")],
              [sc("rasca74", "¿Has subido?", modo="luz")],
              [L("¿Has subido alguna vez? Te leo en comentarios.", ["subido", "vez?", "comentarios."], card=title("¿Has subido?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🏙️ España salía del hambre, y el régimen de Franco levantó un rascacielos para presumir.\n\n• El Edificio España se construyó en Madrid entre 1948 y 1953, obra de los hermanos Otamendi\n• Fue el más alto del país hasta 1957, cuando lo superó su vecina, la Torre de Madrid\n• Tenía hotel, oficinas, 184 pisos, tiendas y piscina en la azotea\n• Pasó años cerrado y reabrió como hotel en 2019\n\n¿Has subido alguna vez? 👇\n\nFuentes: esMadrid, Wikipedia, Mirador Madrid. Caricaturas y animaciones: G24.\n#madrid #edificioespaña #franco #historiadeespaña #g24",
}
