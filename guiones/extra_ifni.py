# «La guerra olvidada de Franco»: Ifni, 1957-1958
# Fuentes (25-12-2026, por el buscador): Wikipedia (Ifni War), Univ. de Sevilla (RiHC, prensa franquista e Ifni), revista Zer (EHU), Lecturalia
#  ataque: noviembre de 1957; repliegue a Sidi Ifni; Gila y Carmen Sevilla actuaron para los soldados; entrega a Marruecos: 1969
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

IFN, MAD, RAB = [-10.17, 29.38], [-3.7, 40.42], [-6.85, 34.02]
FR, SO, GI, CA = "franco_mayor", "soldado_es", "miguel_gila", "carmen_sevilla"
GUION = {
    "name": "extra_ifni",
    "cover_text": ["IFNI, 1957", "LA GUERRA", "QUE FRANCO CALLÓ"],
    "cover_cast": [{"who": FR, "x": 320, "gest": "explica"}, {"who": SO, "x": 760, "gest": "duda"}],
    "hook": {"cam": [-6, 33, 1700], "drift": [0, 0, 1.12], "countries": ["es", "ma"], "pins": [pin(IFN, "IFNI", 0.3)],
             "media": [sc("periodico", "Lo que no se contaba", titulo="TODO TRANQUILO", sello="CENSURADO", sello_t=1.6)],
             "lines": [L("Franco tuvo una guerra en África. Y en España se contó muy poco de lo que pasaba.", ["Franco", "guerra", "África.", "poco"])]},
    "stories": [
        story("ata", "Ifni", [-8, 31, 2600], ["es", "ma"], [pin(IFN, "IFNI"), pin(RAB, "RABAT", 0.5)],
              [sc("cerco", "Ifni, colonia española"), sc("garita", "El ataque", at("ata2"), a="es", b="ma", who=SO, who2="gendarme_ma", na="España", nb="Marruecos"), sc("cerco", "Solo queda la capital", at("ata2", "España"), encoge=.4, text="Noviembre de 1957")],
              [L("Ifni era una colonia española, en la costa de Marruecos.", ["Ifni", "española,", "Marruecos."], card=title("Un ataque en noviembre de 1957", "Fuente: Wikipedia, guerra de Ifni", "NOV 1957")),
               L("En mil novecientos cincuenta y siete la atacaron combatientes marroquíes. España perdió casi todo y se encerró en la capital.", ["1957", "marroquíes.", "casi", "todo", "capital."], "En 1957 la atacaron combatientes marroquíes. España perdió casi todo y se encerró en la capital.")]),
        story("cal", "Madrid", [-6, 34, 1800], ["es", "ma"], [pin(MAD, "MADRID"), pin(IFN, "SIDI IFNI", 0.5)],
              [sc("atril", "Franco controla la noticia", who=FR, fondo="es"), sc("duo", "Risas para los soldados", at("cal2"), a=GI, b=CA, na="Gila", nb="Carmen Sevilla")],
              [L("Franco controló lo que contaban los periódicos.", ["Franco", "controló", "periódicos."], card=title("Pocas noticias y dos famosos", "Fuentes: Universidad de Sevilla · Lecturalia", "1957 – 1958")),
               L("Y hasta allí volaron el humorista Gila y la actriz Carmen Sevilla, para animar a los soldados.", ["Gila", "Carmen", "Sevilla,", "soldados."])],
              [who(FR, at("cal1", "Franco"), "Francisco Franco", "Dictador de España", "der", "senala", until=at("cal2")), who(GI, at("cal2", "Gila"), "Miguel Gila", "Humorista", "der", "brazos")]),
        story("fin", "Sidi Ifni", [-8, 31, 2300], ["es", "ma"], [pin(IFN, "SIDI IFNI"), pin(RAB, "RABAT", 0.5)],
              [sc("pergamino", "El final", titulo="IFNI, PARA MARRUECOS", sub="1969", flags=["es", "ma"], sellos=[{"text": "ENTREGADA", "t": 1.8}]), sc("periodico", "La guerra olvidada", at("fin2"), titulo="IFNI", sello="OLVIDADA", sello_t=.8)],
              [L("La capital aguantó. Pero en mil novecientos sesenta y nueve, España se la entregó a Marruecos.", ["aguantó.", "1969,", "Marruecos."], "La capital aguantó. Pero en 1969, España se la entregó a Marruecos.", card=title("La guerra olvidada", "Fuente: Wikipedia, guerra de Ifni", "1969")),
               L("Hoy la llaman la guerra olvidada.", ["guerra", "olvidada."])]),
        story("q", "Ifni", [-6, 33, 1700], ["es", "ma"], [pin(IFN, "IFNI")],
              [sc("cerco", "Ifni, 1957", encoge=.6)],
              [L("¿Alguien de tu familia estuvo allí? Te leo en comentarios.", ["familia", "comentarios."], card=title("¿Estuvo alguien de tu familia?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "📰 Franco tuvo una guerra en África. Y en España se contó muy poco de lo que pasaba.\n\n• Ifni era una colonia española en la costa de Marruecos\n• En noviembre de 1957 la atacaron combatientes marroquíes y España se replegó a la capital, Sidi Ifni\n• El régimen controló lo que contaba la prensa. Gila y Carmen Sevilla viajaron para animar a los soldados\n• En 1969 España entregó Ifni a Marruecos\n\n¿Alguien de tu familia estuvo allí? 👇\n\nFuentes: Wikipedia, Universidad de Sevilla, revista Zer, Lecturalia. Caricaturas y animaciones: G24.\n#ifni #franco #historiadeespaña #marruecos #g24",
}
