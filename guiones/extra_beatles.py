# «Los Beatles en la España de Franco»
# Fuentes (25-12-2026, por el buscador): Wikipedia (gira europea de 1965), The Beatles Bible, ¡Hola!, El Café de la Historia
#  2-07-1965 Las Ventas (~10.000 personas, media entrada, mucha policía); 3-07 Monumental de Barcelona; Gobernación no quería autorizarlo y cedió tras la condecoración británica (MBE)
#  NO-DO: pasaron «sin demasiada pena ni demasiada gloria» (según El Café de la Historia)
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD, BCN, LON = [-3.7, 40.42], [2.17, 41.38], [-0.13, 51.5]
B4 = ["john_lennon", "paul_mccartney", "george_harrison", "ringo_starr"]
F = "franco_mayor"
GUION = {
    "name": "extra_beatles",
    "cover_text": ["ESPAÑA, 1965", "LOS BEATLES", "CONTRA FRANCO"],
    "cover_cast": [{"who": F, "x": 300, "gest": "explica"}, {"who": "paul_mccartney", "x": 780, "gest": "brazos"}],
    "hook": {"cam": [-3, 43, 2000], "drift": [0, 0, 1.12], "countries": ["es", "gb"], "pins": [pin(MAD, "MADRID", 0.3)],
             "media": [sc("concierto", "Madrid, 2 de julio de 1965", cast=B4, lleno=.5)],
             "lines": [L("La dictadura de Franco no quería que los Beatles tocaran en España.", ["dictadura", "Franco", "Beatles", "España."])]},
    "stories": [
        story("per", "Londres", [-3, 45, 1900], ["es", "gb"], [pin(LON, "LONDRES"), pin(MAD, "MADRID", 0.4)],
              [sc("pergamino", "El permiso", titulo="CONCIERTO", sub="Madrid, julio de 1965", flags=["es", "gb"], sellos=[{"text": "DENEGADO", "t": 1.6}]), sc("atril", "La medalla", at("per2"), who="paul_mccartney", fondo="gb")],
              [L("El Ministerio de la Gobernación se negó a dar el permiso.", ["Ministerio", "negó", "permiso."], card=title("El concierto que no querían", "Fuente: Wikipedia, gira europea de 1965", "1965")),
               L("Hasta que se supo que la reina de Inglaterra los iba a condecorar. Y entonces, cedió.", ["reina", "Inglaterra", "condecorar.", "cedió."])],
              [who(F, at("per1"), "Francisco Franco", "Dictador de España", "der", "explica")]),
        story("con", "Madrid", [-3.5, 39.6, 3000], ["es"], [pin(MAD, "LAS VENTAS")],
              [sc("concierto", "Plaza de Las Ventas", cast=B4, lleno=.5, text="Media plaza vacía"), sc("lista", "Aquella noche", at("con2"), who="guardia_civil", titulo="LAS VENTAS", filas=[["Mucha policía", .4], ["Media entrada", 1.7]])],
              [L("El dos de julio de mil novecientos sesenta y cinco tocaron en la plaza de toros de Las Ventas, en Madrid.", ["2", "julio", "1965", "toros", "Ventas,", "Madrid."], "El 2 de julio de 1965 tocaron en la plaza de toros de Las Ventas, en Madrid.", card=title("Los Beatles, en una plaza de toros", "Fuentes: The Beatles Bible · ¡Hola!", "2 JUL 1965")),
               L("Había policía por todas partes y la plaza se quedó a medias.", ["policía", "medias."])]),
        story("nod", "España", [-2, 39.8, 2900], ["es"], [pin(MAD, "MADRID"), pin(BCN, "BARCELONA", 0.5)],
              [sc("cine", "El noticiario del régimen", titulo="NO-DO", sub="1965"), sc("cine", "Lo que se vio en el cine", at("nod1", "sin"), peli={"scene": "concierto", "cast": B4, "lleno": .25}, text="Sin pena ni gloria"), sc("concierto", "Barcelona, 3 de julio", at("nod2"), cast=B4, lleno=1, text="La Monumental")],
              [L("El noticiario del régimen dijo que pasaron sin demasiada pena ni demasiada gloria.", ["noticiario", "régimen", "pena", "gloria."], card=title("Así lo contó el NO-DO", "Fuentes: El Café de la Historia · ¡Hola!", "JUL 1965")),
               L("Al día siguiente tocaron en Barcelona, y allí hubo mucho más público.", ["Barcelona,", "más", "público."])]),
        story("q", "España", [-3, 42, 2200], ["es", "gb"], [pin(MAD, "MADRID"), pin(BCN, "BARCELONA", 0.3)],
              [sc("concierto", "España, 1965", cast=B4, lleno=1)],
              [L("Nunca más volvieron a tocar juntos en España. ¿Conoces a alguien que estuvo allí? Te leo en comentarios.", ["Nunca", "juntos", "España.", "comentarios."], card=title("¿Conoces a alguien que estuvo?", "G24"))], drift=(0, 0, .95)),
    ],
    "post": "🎸 La dictadura de Franco no quería que los Beatles tocaran en España.\n\n• El Ministerio de la Gobernación les negó el permiso y cedió al saberse que la reina de Inglaterra los iba a condecorar\n• 2 de julio de 1965: Las Ventas, con mucha policía y media entrada\n• 3 de julio: Barcelona, con mucho más público\n• Según el NO-DO, pasaron «sin demasiada pena ni demasiada gloria»\n\n¿Conoces a alguien que estuvo allí? 👇\n\nFuentes: Wikipedia, The Beatles Bible, ¡Hola!, El Café de la Historia. Caricaturas y animaciones: G24.\n#beatles #franco #historia #musica #g24",
}
