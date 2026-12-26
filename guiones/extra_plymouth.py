# «La capital en la que no vive nadie»
# Fuentes (26-12-2026, por el buscador): Wikipedia, South China Morning Post, Damn Interesting
#  Plymouth, Montserrat (territorio británico); volcán Soufrière Hills, 1995; abandonada en 1997; ~80 % destruida, 1,4 m de ceniza; sigue siendo la capital oficial; gobierno en Brades; nueva capital en Little Bay
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

PLY = [-62.22, 16.71]
V = "vecina_ms"
GUION = {
    "name": "extra_plymouth",
    "cover_text": ["MONTSERRAT, CARIBE", "UNA CAPITAL", "CON CERO HABITANTES"],
    "cover_cast": [{"who": V, "x": 540, "gest": "duda"}],
    "hook": {"cam": [-66, 14, 1500], "drift": [0, 0, 1.12], "countries": ["ms"], "pins": [pin(PLY, "MONTSERRAT", 0.3)],
             "media": [sc("ceniza88", "Bajo la ceniza", cubre=1.0)],
             "lines": [L("Esta capital tiene cero habitantes. Está enterrada bajo la ceniza de un volcán.", ["capital", "cero", "habitantes.", "ceniza", "volcán."])]},
    "stories": [
        story("que", "Caribe", [-66, 14, 1700], ["ms"], [pin(PLY, "PLYMOUTH")],
              [sc("ceniza88", "Antes de 1995", text="Plymouth, antes")],
              [L("Es Plymouth, la capital de Montserrat, una islita británica del Caribe.", ["Plymouth,", "Montserrat,", "británica", "Caribe."], card=title("Una islita británica", "Fuente: Wikipedia", "PLYMOUTH"))]),
        story("vol", "Caribe", [-66, 14, 1700], ["ms"], [pin(PLY, "PLYMOUTH")],
              [sc("ceniza88", "Agosto de 1997", cubre=.5, text="Más de un metro de ceniza")],
              [L("En mil novecientos noventa y cinco despertó el volcán. Dos años después, la ciudad quedó sepultada y vacía para siempre.", ["1995", "volcán.", "sepultada", "vacía", "siempre."], "En 1995 despertó el volcán. Dos años después, la ciudad quedó sepultada y vacía para siempre.", card=title("Sepultada", "Fuente: Wikipedia", "1995 – 1997"))]),
        story("cap", "Caribe", [-66, 14, 1700], ["ms"], [pin(PLY, "PLYMOUTH")],
              [sc("lista", "Un pueblo fantasma", who=V, titulo="PLYMOUTH", filas=[["Capital: sí", .5], ["Vecinos: cero", 1.6]]), sc("linea78", "Lo que pasó después", at("cap2"), hitos=[[1997, "Se|abandona", .1], [1998, "Gobierno,|al norte", .8]], marca=1)],
              [L("Lo raro es que nadie le ha quitado el título. Es el único pueblo fantasma del mundo que sigue siendo capital.", ["título.", "único", "fantasma", "capital."], card=title("Sigue siendo la capital", "Fuente: Wikipedia", "TODAVÍA HOY")),
               L("El Gobierno se mudó al norte de la isla.", ["Gobierno", "norte"])]),
        story("q", "Caribe", [-66, 14, 1500], ["ms"], [pin(PLY, "PLYMOUTH")],
              [sc("ceniza88", "¿Entrarías?", cubre=-3)],
              [L("¿Te atreverías a visitarla? Te leo en comentarios.", ["atreverías", "visitarla?", "comentarios."], card=title("¿Entrarías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🌋 Esta capital tiene cero habitantes. Está enterrada bajo la ceniza de un volcán.\n\n• Es Plymouth, capital de Montserrat, territorio británico en el Caribe\n• El volcán Soufrière Hills despertó en 1995 y la ciudad se abandonó en 1997\n• Quedó destruida en torno a un 80 %, bajo 1,4 metros de ceniza\n• Sigue siendo la capital oficial, aunque el Gobierno está en Brades y se construye otra en Little Bay\n\n¿Te atreverías a visitarla? 👇\n\nFuentes: Wikipedia, South China Morning Post. Caricaturas y animaciones: G24.\n#montserrat #volcan #caribe #curiosidades #g24",
}
