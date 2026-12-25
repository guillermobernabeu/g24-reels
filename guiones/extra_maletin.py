# «El maletín de Huelva que engañó a Hitler»: operación Mincemeat, 1943
# Fuentes (25-12-2026, por el buscador): Wikipedia, BBC (T13), Mental Floss, Hosteltur, Escapada Rural
#  30-4-1943; Glyndwr Michael; papeles falsos: Grecia y Cerdeña; desembarco en Sicilia; enterrado en el cementerio de la Soledad. Sobrio: no se dibuja el cuerpo
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

HUE, SIC, LON, GRE = [-6.95, 37.26], [14.0, 37.5], [-0.13, 51.51], [22.5, 38.5]
HIT = "adolf_hitler"
GUION = {
    "name": "extra_maletin",
    "cover_text": ["EL MALETÍN", "DE HUELVA", "QUE ENGAÑÓ A HITLER"],
    "cover_cast": [{"who": "marino_uk", "x": 310, "gest": "explica"}, {"who": HIT, "x": 770, "gest": "duda"}],
    "hook": {"cam": [0, 41, 2300], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(HUE, "HUELVA", 0.3)],
             "media": [sc("maletin", "La playa", text="Huelva, 1943")],
             "lines": [L("Un maletín encontrado en Huelva engañó a Hitler y cambió la Segunda Guerra Mundial.", ["maletín", "Huelva", "Hitler", "Guerra"])]},
    "stories": [
        story("hal", "Huelva", [-6, 38.8, 3600], ["es"], [pin(HUE, "HUELVA")],
              [sc("maletin", "Costa de Huelva", text="30 de abril de 1943"), sc("maletin", "Los papeles secretos", at("hal2"), abre=0.6)],
              [L("Un pescador encontró en el mar el cuerpo de un militar británico. Llevaba un maletín atado.", ["pescador", "militar", "británico.", "maletín"], card=title("Aparece un oficial británico", "Fuentes: Wikipedia · Hosteltur", "30 ABR 1943")),
               L("Dentro había cartas secretas. Decían que los aliados iban a atacar Grecia y Cerdeña.", ["cartas", "secretas.", "Grecia", "Cerdeña."])]),
        story("men", "Londres", [0, 45, 1900], ["es", "gb"], [pin(LON, "LONDRES"), pin(HUE, "HUELVA")],
              [sc("pergamino", "Una identidad falsa", titulo="WILLIAM MARTIN", sub="Oficial de los Marines Reales", flags=["gb"], sellos=[{"text": "INVENTADO", "t": 1.6}])],
              [L("Pero todo era mentira. Los espías británicos se inventaron a ese oficial, y dejaron el cuerpo allí a propósito.", ["mentira.", "espías", "inventaron", "propósito."], card=title("Todo era un montaje británico", "Fuentes: BBC · Wikipedia", "LONDRES"))],
              [who("marino_uk", at("men1", "británicos"), "La inteligencia británica", "Operación Mincemeat", "der", "explica")]),
        story("pic", "Mediterráneo", [12, 41, 2100], ["it", "gr", "es"], [pin(GRE, "GRECIA"), pin(SIC, "SICILIA", at("pic2"))],
              [sc("atril", "Adolf Hitler", who=HIT, fondo="liso"), sc("barcos", "El desembarco", at("pic2"), flag="gb", tierra="arena")],
              [L("Las cartas llegaron a los alemanes, y Hitler mandó tropas a Grecia.", ["alemanes,", "Hitler", "Grecia."], card=title("Hitler mira al sitio equivocado", "Fuentes: Mental Floss · BBC", "1943")),
               L("Los aliados desembarcaron en Sicilia.", ["aliados", "Sicilia."])],
              [who(HIT, at("pic1", "Hitler"), "Adolf Hitler", "Dictador de Alemania", "der", "duda", at("pic2"))]),
        story("fin", "Huelva", [-6, 38.8, 3900], ["es"], [pin(HUE, "HUELVA")],
              [sc("pergamino", "Su nombre de verdad", titulo="GLYNDWR MICHAEL", sub="Cementerio de la Soledad, Huelva", flags=["gb", "es"], sellos=[])],
              [L("El hombre era en realidad un galés sin hogar, Glyndwr Michael. Sigue enterrado en Huelva, con los dos nombres.", ["galés", "Michael.", "Huelva,"], card=title("Su nombre se supo en 1996", "Fuente: Wikipedia", "HUELVA"))]),
        story("q", "Huelva", [0, 41, 2300], ["es"], [pin(HUE, "HUELVA")],
              [sc("maletin", "El maletín de Huelva", abre=0.4)],
              [L("¿Conocías esta historia? Te leo en comentarios.", ["Conocías", "comentarios."], card=title("¿Conocías esta historia?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "💼 Un maletín encontrado en Huelva engañó a Hitler.\n\n• El 30 de abril de 1943, un pescador encontró el cuerpo de un militar británico con un maletín\n• Las cartas decían que los aliados atacarían Grecia y Cerdeña. Era un montaje de los espías británicos\n• Hitler movió tropas a Grecia y los aliados desembarcaron en Sicilia\n• El hombre era Glyndwr Michael, un galés sin hogar. Está enterrado en Huelva\n\n¿Conocías esta historia? 👇\n\nFuentes: BBC, Wikipedia, Mental Floss, Hosteltur. Caricaturas y animaciones: G24.\n#huelva #historia #segundaguerramundial #espias #g24",
}
