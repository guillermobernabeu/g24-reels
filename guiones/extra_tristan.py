# «La isla más remota del mundo quiso volver»: Tristán de Acuña
# Fuentes (25-12-2026, por el buscador): TIME (1962), Oregon State University (Volcano World), History Today, Royal Collection Trust
#  erupción del 10-10-1961; 264 habitantes evacuados a Ciudad del Cabo e Inglaterra; votación 148 contra 5 a favor de volver; regreso en 1963
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

TRI, CAP, LON = [-12.28, -37.1], [18.42, -33.92], [-0.13, 51.5]
P = "pescador"
GUION = {
    "name": "extra_tristan",
    "cover_text": ["ATLÁNTICO SUR", "LA ISLA MÁS SOLA", "DEL MUNDO"],
    "cover_cast": [{"who": P, "x": 540, "gest": "saluda"}],
    "hook": {"cam": [0, -22, 760], "drift": [0, 0, 1.12], "countries": ["za"], "pins": [pin(TRI, "TRISTÁN DE ACUÑA", 0.3)],
             "media": [sc("tristan", "Tristán de Acuña")],
             "lines": [L("En la isla más remota del mundo explotó un volcán. Se llevaron a todos, y casi todos quisieron volver.", ["remota", "volcán.", "todos,", "volver."])]},
    "stories": [
        story("isl", "Atlántico Sur", [2, -26, 900], ["za"], [pin(TRI, "TRISTÁN"), pin(CAP, "CIUDAD DEL CABO")],
              [sc("tristan", "En medio del océano", text="264 vecinos"), sc("tristan", "Octubre de 1961", at("isl2"), humo=1, barco="va", text="1961")],
              [L("Es Tristán de Acuña, una isla británica perdida en el Atlántico. Vivían doscientas sesenta y cuatro personas.", ["Tristán", "Acuña,", "Atlántico.", "264"], "Es Tristán de Acuña, una isla británica perdida en el Atlántico. Vivían 264 personas.", card=title("Perdida en el Atlántico", "Fuente: Royal Collection Trust", "TRISTÁN DE ACUÑA")),
               L("En mil novecientos sesenta y uno, el volcán despertó junto al pueblo, y los sacaron a todos en barco.", ["1961,", "volcán", "pueblo,", "barco."], "En 1961, el volcán despertó junto al pueblo, y los sacaron a todos en barco.")]),
        story("ing", "Inglaterra", [-2, 46, 1500], ["gb"], [pin(LON, "LONDRES")],
              [sc("lista", "Su vida nueva", who=P, titulo="EN INGLATERRA", filas=[["Televisión", .3], ["Coches", 1.0], ["Mucho ruido", 1.8]])],
              [L("Los llevaron a Inglaterra. Con tiendas, coches y televisión. Y no les gustó.", ["Inglaterra.", "coches", "televisión.", "no"], card=title("No les gustó", "Fuente: TIME", "INGLATERRA, 1962"))]),
        story("vot", "Tristán", [2, -24, 840], ["za"], [pin(TRI, "TRISTÁN")],
              [sc("lista", "La votación", who=P, titulo="¿VOLVEMOS?", filas=[["Sí: 148 votos", .5], ["No: 5 votos", 1.8]]), sc("tristan", "De vuelta a casa", at("vot2"), barco="vuelve", text="1963")],
              [L("Así que votaron. Volver ganó por ciento cuarenta y ocho a cinco.", ["votaron.", "Volver", "148", "5."], "Así que votaron. Volver ganó por 148 a 5.", card=title("148 contra 5", "Fuente: TIME", "VOTACIÓN SECRETA")),
               L("Y en mil novecientos sesenta y tres, casi todos estaban otra vez en su isla.", ["1963,", "casi", "todos", "isla."], "Y en 1963, casi todos estaban otra vez en su isla.")]),
        story("q", "Tristán", [0, -22, 760], ["za"], [pin(TRI, "TRISTÁN")],
              [sc("tristan", "¿Tú habrías vuelto?")],
              [L("¿Tú habrías vuelto? Te leo en comentarios.", ["vuelto?", "comentarios."], card=title("¿Habrías vuelto?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🌋 En la isla más remota del mundo explotó un volcán. Se llevaron a todos, y casi todos quisieron volver.\n\n• Tristán de Acuña es una isla británica en medio del Atlántico Sur\n• En octubre de 1961, el volcán despertó junto al pueblo y evacuaron a sus 264 vecinos\n• En Inglaterra votaron si volver: 148 a favor y 5 en contra\n• En 1963, la mayoría estaba de vuelta\n\n¿Habrías vuelto? 👇\n\nFuentes: TIME, Oregon State University, Royal Collection Trust. Caricaturas y animaciones: G24.\n#tristandeacuna #islas #volcan #geografia #g24",
}
