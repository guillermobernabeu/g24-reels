# «El edificio más grande de España lo hizo Franco para huérfanos»
# Fuentes (26-12-2026, por el buscador): idealista, elDiario.es, Barceló, Guías Viajar
#  Universidad Laboral de Gijón, 1946-1956, Luis Moya; pensada para huérfanos de mineros; 130 m de torre; abandono en los 80; rehabilitada 2001-2007; BIC en 2016
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

GIJ = [-5.61, 43.52]
G, F = "giron_velasco", "franco_1940"
GUION = {
    "name": "extra_laboral",
    "cover_text": ["GIJÓN, 1946 – 1956", "EL EDIFICIO MÁS GRANDE", "DE ESPAÑA"],
    "cover_cast": [{"who": G, "x": 540, "gest": "brazos"}],
    "hook": {"cam": [-3, 42, 2000], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(GIJ, "GIJÓN", 0.3)],
             "media": [sc("laboral87", "La Laboral de Gijón")],
             "lines": [L("El edificio más grande de España no está en Madrid. Y se pensó para niños huérfanos.", ["edificio", "grande", "España", "Madrid.", "huérfanos."])]},
    "stories": [
        story("que", "España", [-3, 41, 2900], ["es"], [pin(GIJ, "GIJÓN")],
              [sc("laboral87", "La torre", mide=True)],
              [L("Es la Laboral de Gijón. Solo la torre mide ciento treinta metros.", ["Laboral", "Gijón.", "torre", "130", "metros."], "Es la Laboral de Gijón. Solo la torre mide 130 metros.", card=title("La Laboral de Gijón", "Fuentes: idealista · Barceló", "EL MÁS GRANDE"))]),
        story("fra", "España", [-3, 41, 2900], ["es"], [pin(GIJ, "GIJÓN")],
              [sc("atril", "Franco", who=F, fondo="liso"), sc("lista", "El ministro Girón", at("fra2"), who=G, titulo="LA IDEA", filas=[["Huérfanos de mina", .3], ["Aprender un oficio", 1.0]])],
              [L("La levantó el régimen de Franco. Tardaron diez años.", ["Franco.", "diez", "años."], card=title("Para los hijos de los mineros", "Fuente: idealista", "1946 – 1956")),
               L("Era para que los hijos de mineros muertos en el trabajo aprendieran un oficio.", ["hijos", "mineros", "trabajo", "oficio."])]),
        story("hoy", "España", [-3, 41, 2900], ["es"], [pin(GIJ, "GIJÓN")],
              [sc("linea78", "Qué fue de ella", hitos=[[1956, "Se|termina", .3], [1980, "Medio|abandonada", 1.3], [2007, "Como|nueva", 2.3]], marca=2)],
              [L("En los ochenta quedó medio abandonada. Luego la arreglaron, y hoy tiene hasta una facultad dentro.", ["ochenta", "abandonada.", "arreglaron,", "facultad"], "En los 80 quedó medio abandonada. Luego la arreglaron, y hoy tiene hasta una facultad dentro.", card=title("De ruina a facultad", "Fuente: Guías Viajar", "HOY"))]),
        story("q", "España", [-3, 42, 2200], ["es"], [pin(GIJ, "GIJÓN")],
              [sc("laboral87", "¿La conocías?")],
              [L("¿La has visto en persona? Te leo en comentarios.", ["visto", "persona?", "comentarios."], card=title("¿La has visto?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🏛️ El edificio más grande de España no está en Madrid. Y se pensó para niños huérfanos.\n\n• Es la Universidad Laboral de Gijón, obra de Luis Moya, construida entre 1946 y 1956\n• Nació para formar a hijos de mineros muertos en accidentes de trabajo\n• Su torre mide 130 metros\n• Quedó medio abandonada en los 80 y se rehabilitó entre 2001 y 2007. Es Bien de Interés Cultural desde 2016\n\n¿La has visto en persona? 👇\n\nFuentes: idealista, elDiario.es, Barceló, Guías Viajar. Caricaturas y animaciones: G24.\n#gijon #asturias #laboral #historiadeespaña #g24",
}
