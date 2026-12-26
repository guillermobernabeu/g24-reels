# «El hombre que invadió una isla él solo»
# Fuentes (26-12-2026, por el buscador): Commonplace Facts, Guernsey Donkey, ZME Science, Wikishire (Sark)
#  agosto de 1990; André Gardes, físico francés en paro; carteles anunciando la toma para el mediodía siguiente; detenido en un banco por un policía voluntario. No se cuenta el puñetazo (una sola fuente)
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

SAR = [-2.36, 49.43]
G, P = "andre_gardes", "marinero_is"
GUION = {
    "name": "extra_sark",
    "cover_text": ["ISLA DE SARK, 1990", "INVADIÓ UNA ISLA", "ÉL SOLO"],
    "cover_cast": [{"who": G, "x": 540, "gest": "saluda"}],
    "hook": {"cam": [0, 48.5, 1800], "drift": [0, 0, 1.15], "countries": ["fr", "gb"], "pins": [pin(SAR, "SARK", 0.3)],
             "media": [sc("isla58", "Agosto de 1990", who=G, gest="senala")],
             "lines": [L("En mil novecientos noventa, un hombre intentó invadir una isla. Él solo.", ["1990,", "hombre", "invadir", "isla.", "solo."], "En 1990, un hombre intentó invadir una isla. Él solo.")]},
    "stories": [
        story("isl", "Canal de la Mancha", [0, 48.8, 2000], ["fr", "gb"], [pin(SAR, "SARK")],
              [sc("isla58", "Sark, una isla sin coches", text="Sin coches")],
              [L("La isla es Sark, entre Inglaterra y Francia. No hay coches, y mandaba un señor, como en la Edad Media.", ["Sark,", "coches,", "señor,", "Edad", "Media."], card=title("Una isla con señor", "Fuente: Wikishire", "CANAL DE LA MANCHA"))]),
        story("hom", "Canal de la Mancha", [0, 48.8, 2000], ["fr", "gb"], [pin(SAR, "SARK")],
              [sc("atril", "André Gardes", who=G, fondo="fr"), sc("isla58", "El cartel", at("hom2"), who=G, gest="senala", cartel=["AVISO", "Mañana, a las 12,", "la isla es mía"])],
              [L("Él era André Gardes, un físico francés en paro. Llegó con un fusil.", ["André", "Gardes,", "físico", "francés", "fusil."], card=title("Un físico en paro", "Fuente: Commonplace Facts", "ANDRÉ GARDES")),
               L("Y esa noche colgó carteles: mañana, a mediodía, tomo la isla.", ["colgó", "carteles:", "mediodía,", "isla."])]),
        story("ban", "Canal de la Mancha", [0, 48.8, 2000], ["fr", "gb"], [pin(SAR, "SARK")],
              [sc("isla58", "Esperando la hora", who=G, banco=1), sc("lista", "La invasión", at("ban2"), who=G, titulo="RESULTADO", filas=[["Invasores: 1", .3], ["Tomó: un banco", 1.1], ["Detenido", 1.9]])],
              [L("Por la mañana se sentó en un banco, a esperar las doce.", ["sentó", "banco,", "doce."], card=title("Esperando en un banco", "Fuente: Guernsey Donkey", "AL DÍA SIGUIENTE")),
               L("Un policía voluntario se acercó a charlar con él. Y lo detuvo.", ["policía", "voluntario", "charlar", "detuvo."])]),
        story("q", "Canal de la Mancha", [0, 48.5, 1800], ["fr", "gb"], [pin(SAR, "SARK")],
              [sc("isla58", "¿La peor invasión?", who=G)],
              [L("¿Es la peor invasión de la historia? Te leo en comentarios.", ["peor", "invasión", "comentarios."], card=title("¿La peor invasión?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🏝️ En 1990, un hombre intentó invadir una isla. Él solo.\n\n• Sark es una isla del canal de la Mancha sin coches, donde entonces aún mandaba un señor, como en la Edad Media\n• André Gardes, un físico francés en paro, llegó armado y colgó carteles: al día siguiente, a mediodía, tomaría la isla\n• Por la mañana se sentó en un banco a esperar la hora\n• Un policía voluntario se acercó a hablar con él y lo detuvo\n\n¿La peor invasión de la historia? 👇\n\nFuentes: Commonplace Facts, Guernsey Donkey, ZME Science. Caricaturas y animaciones: G24.\n#sark #islas #historia #curiosidades #g24",
}
