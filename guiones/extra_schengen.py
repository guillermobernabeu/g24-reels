# «El tratado que quitó las fronteras se firmó en un barco»
# Fuentes (26-12-2026, por el buscador): luxembourg.public.lu, Gobierno de Luxemburgo, CVCE
#  14-6-1985, barco Princesse Marie-Astrid en el Mosela, junto a Schengen, donde se juntan Francia, Alemania y Luxemburgo; cinco países; vendido en 1992 a Alemania; recuperado en 2021; de vuelta en 2025
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

SCH = [6.37, 49.47]
P = "marino_fr"
GUION = {
    "name": "extra_schengen",
    "cover_text": ["SCHENGEN, 1985", "EUROPA SIN FRONTERAS", "NACIÓ EN UN BARCO"],
    "cover_cast": [{"who": P, "x": 540, "gest": "explica"}],
    "hook": {"cam": [7, 48, 2100], "drift": [0, 0, 1.12], "countries": ["lu", "fr", "de"], "pins": [pin(SCH, "SCHENGEN", 0.3)],
             "media": [sc("barco89", "Tres países, un río")],
             "lines": [L("¿Por qué puedes ir a Francia sin enseñar el pasaporte? Por un papel que se firmó en un barco.", ["Francia", "pasaporte?", "papel", "barco."])]},
    "stories": [
        story("que", "Luxemburgo", [7, 48, 2600], ["lu", "fr", "de"], [pin(SCH, "SCHENGEN")],
              [sc("barco89", "14 de junio de 1985", firma=True)],
              [L("Es el acuerdo de Schengen, de mil novecientos ochenta y cinco. Schengen es un pueblecito de Luxemburgo.", ["Schengen,", "1985.", "pueblecito", "Luxemburgo."], "Es el acuerdo de Schengen, de 1985. Schengen es un pueblecito de Luxemburgo.", card=title("Schengen es un pueblo", "Fuente: CVCE", "14 DE JUNIO DE 1985"))]),
        story("por", "Luxemburgo", [7, 48, 2600], ["lu", "fr", "de"], [pin(SCH, "SCHENGEN")],
              [sc("barco89", "Donde se juntan los tres", text="El río Mosela"), sc("lista", "Los primeros", at("por2"), who=P, titulo="LOS CINCO", filas=[["Francia, Alemania", .2], ["Bélgica, Holanda", .8], ["Luxemburgo", 1.4]])],
              [L("¿Y por qué ahí? Porque en ese punto del río se juntan Francia, Alemania y Luxemburgo.", ["río", "Francia,", "Alemania", "Luxemburgo."], card=title("Un río, tres países", "Fuente: Gobierno de Luxemburgo", "EL RÍO MOSELA")),
               L("Firmaron cinco países. España entró años después.", ["cinco", "España", "después."])]),
        story("bar", "Luxemburgo", [7, 48, 2600], ["lu", "fr", "de"], [pin(SCH, "SCHENGEN")],
              [sc("linea78", "La vida del barco", hitos=[[1985, "Se firma|a bordo", .2], [1992, "Vendido|a Alemania", 1.2], [2025, "Vuelve|a casa", 2.6]], marca=2)],
              [L("El barco lo vendieron. Pero en dos mil veinticinco volvió al pueblo, y ahora es famoso.", ["vendieron.", "2025", "volvió", "famoso."], "El barco lo vendieron. Pero en 2025 volvió al pueblo, y ahora es famoso.", card=title("El barco volvió", "Fuente: Gobierno de Luxemburgo", "1985 – 2025"))]),
        story("q", "Luxemburgo", [7, 48, 2100], ["lu", "fr", "de"], [pin(SCH, "SCHENGEN")],
              [sc("barco89", "¿Te acuerdas de la aduana?")],
              [L("¿Te acuerdas de cuando había aduana? Te leo en comentarios.", ["acuerdas", "aduana?", "comentarios."], card=title("¿Te acuerdas?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🚢 ¿Por qué puedes ir a Francia sin enseñar el pasaporte? Por un papel que se firmó en un barco.\n\n• El acuerdo de Schengen se firmó el 14 de junio de 1985 a bordo del Princesse Marie-Astrid, en el río Mosela\n• Schengen es un pueblo de Luxemburgo, justo donde se juntan Francia y Alemania\n• Firmaron Alemania Occidental, Bélgica, Francia, Luxemburgo y Países Bajos\n• El barco se vendió en 1992, y volvió restaurado al pueblo en 2025\n\nOjo: aunque no haya control fijo, sigue siendo obligatorio llevar DNI o pasaporte.\n\n¿Te acuerdas de cuando había aduana? 👇\n\nFuentes: Gobierno de Luxemburgo, CVCE. Caricaturas y animaciones: G24.\n#schengen #europa #fronteras #curiosidades #g24",
}
