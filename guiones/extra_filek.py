# «El timo de la gasolina de Franco»: Albert von Filek, 1940
# Fuentes (25-12-2026, por el buscador): Editorial Polifemo (reseña de «Filek», de Ignacio Martínez de Pisón, 2018), Qué Leer, coches.com
#  austriaco nacido en 1889; «gasolina» de agua, plantas y un ingrediente secreto; nota de prensa del 8-2-1940: 3 millones de litros al día; un análisis químico descubre el engaño y acaba en prisión
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD, JAR, VIE = [-3.70, 40.42], [-3.52, 40.36], [16.37, 48.21]
FIL = "albert_von_filek"
GUION = {
    "name": "extra_filek",
    "cover_text": ["EL HOMBRE QUE", "TIMÓ A FRANCO", "CON GASOLINA DE AGUA"],
    "cover_cast": [{"who": FIL, "x": 310, "gest": "explica"}, {"who": "franco_1940", "x": 770, "gest": "duda"}],
    "hook": {"cam": [-3.7, 41.5, 3000], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "MADRID", 0.4)],
             "media": [sc("laboratorio", "El inventor", who=FIL, text="España, 1940")],
             "lines": [L("Un estafador le vendió a Franco gasolina hecha con agua. Y Franco picó.", ["estafador", "Franco", "gasolina", "agua.", "picó."])]},
    "stories": [
        story("inv", "Madrid", [2, 44, 2300], ["es", "at"], [pin(MAD, "MADRID"), pin(VIE, "VIENA", 0.4)],
              [sc("atril", "Albert von Filek", who=FIL, fondo="at"), sc("laboratorio", "La fórmula", at("inv2"), who=FIL, text="Agua, plantas y un secreto")],
              [L("Se llamaba Albert von Filek y era austriaco.", ["Filek", "austriaco."], card=title("Un químico con mucho cuento", "Fuentes: Qué Leer · coches.com", "1940")),
               L("Decía que sabía hacer gasolina con agua, plantas y un ingrediente secreto. Tan secreto, que solo lo conocía él.", ["gasolina", "agua,", "plantas", "secreto.", "él."])],
              [who(FIL, at("inv1", "Filek"), "Albert von Filek", "Estafador austriaco", "der", "saluda", at("inv2"))]),
        story("pic", "Madrid", [-3.7, 41, 3460], ["es"], [pin(MAD, "MADRID"), pin(JAR, "RÍO JARAMA", at("pic2"))],
              [sc("duo", "El inventor y el dictador", a=FIL, b="franco_1940", na="Filek", nb="Franco", fondo="congreso"), sc("periodico", "Los periódicos", at("pic2"), titulo="GASOLINA ESPAÑOLA", sello="3 MILLONES DE LITROS", tachar=False)],
              [L("La guerra acababa de terminar y en España no había gasolina. Así que Franco le creyó.", ["guerra", "gasolina.", "Franco", "creyó."], card=title("España, sin combustible", "Fuentes: Polifemo · Qué Leer", "1940")),
               L("La prensa anunció tres millones de litros al día. Con agua del río Jarama.", ["prensa", "3 millones", "Jarama."], "La prensa anunció 3 millones de litros al día. Con agua del río Jarama.")],
              [who("franco_1940", at("pic1", "Franco"), "Francisco Franco", "Dictador de España", "der", "explica", at("pic2"))]),
        story("fin", "Madrid", [-3.6, 40.8, 3900], ["es"], [pin(MAD, "MADRID"), pin(JAR, "RÍO JARAMA")],
              [sc("laboratorio", "El análisis", who=FIL, sello="ERA MENTIRA", sello_t=1.6)],
              [L("Hasta que alguien analizó aquella gasolina en un laboratorio. Era mentira, y Filek acabó en la cárcel.", ["analizó", "mentira,", "Filek", "cárcel."], card=title("Un simple análisis lo descubrió", "Fuente: Polifemo", "MADRID"))],
              [who(FIL, at("fin1", "Filek"), "Albert von Filek", "Acabó en prisión", "der", "duda")]),
        story("q", "Madrid", [-3.7, 42, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("duo", "Filek y Franco", a=FIL, b="franco_1940", na="Filek", nb="Franco", fondo="congreso")],
              [L("¿Cuál es el mejor timo que conoces? Te leo en comentarios.", ["timo", "comentarios."], card=title("¿Conocías este timo?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "⛽ Un estafador le vendió a Franco gasolina hecha con agua. Y picó.\n\n• Albert von Filek, austriaco, decía hacer gasolina con agua, plantas y un ingrediente secreto\n• España acababa de salir de la guerra y no tenía combustible\n• En febrero de 1940, la prensa anunció 3 millones de litros al día\n• Un análisis químico descubrió el engaño y Filek acabó en prisión\n\n¿Cuál es el mejor timo que conoces? 👇\n\nFuentes: Polifemo y Qué Leer, sobre el libro «Filek», de Ignacio Martínez de Pisón. Caricaturas y animaciones: G24.\n#franco #historia #españa #curiosidades #g24",
}
