# «La isla que Cuba regaló a un país que ya no existe»: Cayo Ernst Thälmann
# Fuentes (25-12-2026, por el buscador): BBC Mundo (24horas.cl), Wikipedia, Big Think, Volksstimme, Berliner Kurier
#  visita de Honecker, junio de 1972; busto en agosto de 1972; el tratado de reunificación no la menciona; en 2001 Cuba dijo que fue «simbólico»; busto caído tras un huracán en los noventa
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

CAY, HAB, BER = [-81.6, 21.95], [-82.37, 23.11], [13.4, 52.52]
C, H = "fidel_castro", "erich_honecker"
GUION = {
    "name": "extra_cayo",
    "cover_text": ["CUBA REGALÓ UNA ISLA", "A UN PAÍS", "QUE YA NO EXISTE"],
    "cover_cast": [{"who": C, "x": 300, "gest": "brazos"}, {"who": H, "x": 780, "gest": "explica"}],
    "hook": {"cam": [-82, 24.5, 1500], "drift": [0, 0, 1.1], "countries": ["cu"], "pins": [pin(CAY, "LA ISLA", 0.3)],
             "media": [sc("regalo", "Un cayo al sur de Cuba", flag="ddr")],
             "lines": [L("Fidel Castro regaló esta isla a un país que ya no existe.", ["Fidel", "Castro", "isla", "no", "existe."])]},
    "stories": [
        story("reg", "Cuba", [-82, 25, 1700], ["cu"], [pin(CAY, "LA ISLA"), pin(HAB, "LA HABANA", .5)],
              [sc("duo", "La Habana, 1972", a=C, b=H, na="Castro", nb="Honecker", fondo="mar"), sc("regalo", "El regalo", at("reg2"), flag="ddr", text="Isla Ernst Thälmann")],
              [L("En mil novecientos setenta y dos fue a verlo Honecker, de la Alemania comunista.", ["1972", "Honecker,", "Alemania", "comunista."], "En 1972 fue a verlo Honecker, de la Alemania comunista.", card=title("Una visita y un regalo", "Fuentes: BBC Mundo · Wikipedia", "JUNIO 1972")),
               L("Y Castro le puso a una isla el nombre de un comunista alemán.", ["Castro", "isla", "nombre", "alemán."])]),
        story("sue", "Alemania", [11, 50, 2300], ["de"], [pin(BER, "BERLÍN ESTE")],
              [sc("tele", "El telediario de la RDA", peli=dict(scene="regalo", flag="ddr")), sc("atril", "Erich Honecker", at("sue2"), who=H, fondo="ddr")],
              [L("En la tele alemana lo contaron como un regalo: una playa en el Caribe.", ["tele", "regalo:", "playa", "Caribe."], card=title("Una playa en el Caribe", "Fuente: BBC Mundo", "AGOSTO 1972")),
               L("Pero casi ningún alemán pudo pisarla.", ["ningún", "alemán", "pisarla."])]),
        story("mur", "Alemania", [11, 50, 2500], ["de"], [pin(BER, "BERLÍN")],
              [sc("pergamino", "1990", titulo="REUNIFICACIÓN", sub="Alemania, un solo país", flags=["de"], sellos=[{"text": "¿Y LA ISLA?", "t": 2.2, "color": "rojo"}])],
              [L("Luego cayó el Muro, y la Alemania comunista desapareció. En el tratado nadie se acordó de la isla.", ["Muro,", "desapareció.", "nadie", "isla."], card=title("Nadie se acordó", "Fuente: Big Think", "1990"))]),
        story("cub", "Cuba", [-82, 25, 1700], ["cu"], [pin(CAY, "LA ISLA")],
              [sc("regalo", "La respuesta de Cuba", flag="ddr", quita=True, text="Fue un gesto simbólico")],
              [L("En dos mil uno un periódico preguntó de quién era. Y Cuba contestó: nuestra. Aquello fue simbólico.", ["2001", "Cuba", "nuestra.", "simbólico."], "En 2001 un periódico preguntó de quién era. Y Cuba contestó: nuestra. Aquello fue simbólico.", card=title("Cuba: fue simbólico", "Fuente: Big Think", "2001"))]),
        story("q", "Cuba", [-82, 24.5, 1500], ["cu"], [pin(CAY, "LA ISLA")],
              [sc("regalo", "¿De quién es?", flag="ddr")],
              [L("¿Un regalo así se puede quitar? Te leo en comentarios.", ["regalo", "quitar?", "comentarios."], card=title("¿Se puede quitar?", "G24"))], drift=(0, 0, 1.05)),
    ],
    "post": "🎁 Fidel Castro regaló esta isla a un país que ya no existe.\n\n• En 1972, durante la visita de Erich Honecker, Cuba le puso a un cayo el nombre del comunista alemán Ernst Thälmann\n• La tele de la Alemania comunista lo contó como un regalo\n• En la reunificación, nadie mencionó la isla\n• En 2001 Cuba dijo que aquello fue solo un gesto simbólico\n\n¿Un regalo se puede quitar? 👇\n\nFuentes: BBC Mundo, Big Think, Wikipedia. Caricaturas y animaciones: G24.\n#cuba #alemania #islas #guerrafria #g24",
}
