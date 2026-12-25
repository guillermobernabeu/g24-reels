# «La guerra que empezó con un partido de fútbol»: El Salvador y Honduras, 1969
# Fuentes (25-12-2026, por el buscador): The National Archives (UK), BBC Mundo vía Prensa Libre y La Nación, Wikipedia, ADST
#  desempate 26-6-1969 en el Azteca, 3-2 en la prórroga; guerra 14 a 18-7; causa de fondo: tierra y emigrantes salvadoreños en Honduras; muertos: entre unos 2.000 y más de 3.000 según la fuente
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

SS, TG, MX = [-89.2, 13.7], [-87.2, 14.1], [-99.13, 19.43]
GUION = {
    "name": "extra_futbol",
    "cover_text": ["CENTROAMÉRICA, 1969", "LA GUERRA", "DEL FÚTBOL"],
    "cover_cast": [{"who": "jugador_hn", "x": 310, "gest": "duda"}, {"who": "jugador_sv", "x": 770, "gest": "brazos"}],
    "hook": {"cam": [-91, 16, 2570], "drift": [0, 0, 1.12], "countries": ["sv", "hn"], "pins": [pin(SS, "EL SALVADOR", 0.3), pin(TG, "HONDURAS", 0.8)],
             "media": [sc("futbol", "Honduras contra El Salvador", na="Honduras", nb="El Salvador")],
             "lines": [L("Dos países jugaron un partido de fútbol. Y dieciocho días después estaban en guerra.", ["fútbol.", "18", "guerra."], "2 países jugaron un partido de fútbol. Y 18 días después estaban en guerra.")]},
    "stories": [
        story("par", "Ciudad de México", [-94, 17, 2570], ["sv", "hn", "mx"], [pin(MX, "CIUDAD DE MÉXICO", at("par2"))],
              [sc("futbol", "La eliminatoria", na="Honduras", nb="El Salvador", text="Rumbo al Mundial de 1970"), sc("futbol", "El desempate", at("par2"), na="Honduras", nb="El Salvador", marcador=[[0.3, 2, 2], [2.4, 2, 3]])],
              [L("Junio de mil novecientos sesenta y nueve. El Salvador y Honduras se juegan ir al Mundial.", ["1969.", "Salvador", "Honduras", "Mundial."], "Junio de 1969. El Salvador y Honduras se juegan ir al Mundial.", title("Un partido con demasiada tensión", "Fuentes: BBC Mundo · National Archives", "26 JUN 1969")),
               L("Hubo peleas entre aficionados, y el desempate lo ganó El Salvador, tres a dos.", ["peleas", "desempate", "3", "2."], "Hubo peleas entre aficionados, y el desempate lo ganó El Salvador, 3 a 2.")]),
        story("cau", "Honduras", [-88, 14.6, 5000], ["sv", "hn"], [pin(SS, "EL SALVADOR"), pin(TG, "HONDURAS")],
              [sc("periodico", "La causa de verdad", titulo="LA TIERRA", sello="NO EL FÚTBOL", tachar=False, sello_t=1.6), sc("marcha", "Los que cruzaron", at("cau2"), flag="sv", fondo="campo", text="Miles de campesinos")],
              [L("Pero la causa no era el fútbol. Era la tierra.", ["causa", "fútbol.", "tierra."], card=title("El problema era la tierra", "Fuentes: BBC Mundo · Wikipedia", "1969")),
               L("Miles de campesinos salvadoreños vivían en Honduras, y Honduras los estaba echando.", ["campesinos", "Honduras,", "echando."])]),
        story("gue", "Centroamérica", [-88, 14.6, 4290], ["sv", "hn"], [pin(SS, "EL SALVADOR"), pin(TG, "HONDURAS")],
              [sc("tanques", "14 de julio de 1969", text="Cien horas de guerra")],
              [L("El catorce de julio, El Salvador atacó. Fueron unas cien horas, y murieron miles de personas.", ["14", "atacó.", "100", "murieron"], "El 14 de julio, El Salvador atacó. Fueron unas 100 horas, y murieron miles de personas.", title("La guerra de las cien horas", "Fuentes: BBC Mundo · National Archives", "14 – 18 JUL 1969")),
               ]),
        story("fin", "Centroamérica", [-90, 15.5, 3210], ["sv", "hn"], [pin(SS, "EL SALVADOR"), pin(TG, "HONDURAS")],
              [sc("futbol", "Honduras contra El Salvador", na="Honduras", nb="El Salvador")],
              [L("El partido fue la chispa, no el motivo. ¿Conocías esta guerra? Te leo en comentarios.", ["chispa,", "motivo.", "guerra?", "comentarios."], card=title("La chispa, no el motivo", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "⚽ Dos países jugaron un partido de fútbol. 18 días después estaban en guerra.\n\n• El Salvador ganó 3-2 a Honduras el desempate para el Mundial de 1970\n• El problema de fondo era la tierra: Honduras estaba echando a miles de campesinos salvadoreños\n• La guerra duró unas 100 horas y murieron miles de personas\n\n¿Conocías esta historia? 👇\n\nFuentes: BBC Mundo, The National Archives, Wikipedia. Animaciones: G24.\n#futbol #historia #elsalvador #honduras #g24",
}
