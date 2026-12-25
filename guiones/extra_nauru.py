# «El país que se comió a sí mismo»: Nauru
# Fuentes (25-12-2026, por el buscador): CIA World Factbook, Te Ara (enciclopedia de Nueva Zelanda), El Orden Mundial, Global Landscapes Forum
#  independencia 1968; compró las minas en 1970; de los más ricos del mundo por habitante; el 80 % de la isla, un páramo de pináculos; casi en bancarrota en 2000
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

NAU, SID = [166.93, -0.53], [151.21, -33.87]
N = "nauruano"
GUION = {
    "name": "extra_nauru",
    "cover_text": ["NAURU, PACÍFICO", "SE HICIERON RICOS", "VENDIENDO SU ISLA"],
    "cover_cast": [{"who": N, "x": 540, "gest": "brazos"}],
    "hook": {"cam": [160, -11, 1700], "drift": [0, 0, 1.12], "countries": ["au", "pg", "nr"], "pins": [pin(NAU, "NAURU", 0.3)],
             "media": [sc("nauru", "Nauru", rica=True)],
             "lines": [L("Este país se hizo riquísimo vendiendo el suelo que pisaba. Literalmente.", ["país", "riquísimo", "suelo", "Literalmente."])]},
    "stories": [
        story("min", "Nauru", [162, -4.5, 1900], ["au", "pg", "nr"], [pin(NAU, "NAURU")],
              [sc("nauru", "La mina", rica=True, text="21 km²"), sc("lista", "Lo que compraron", at("min2"), who=N, titulo="EN QUÉ GASTAR", filas=[["Una aerolínea", .5], ["Edificios", 1.3], ["Un musical", 2.1]])],
              [L("Es Nauru, una isla diminuta del Pacífico. Su suelo estaba lleno de fosfato, que sirve para hacer abono.", ["Nauru,", "Pacífico.", "fosfato,", "abono."], card=title("Una isla de abono", "Fuente: Te Ara", "NAURU")),
               L("En los años setenta eran de los más ricos del mundo. Compraron hasta una aerolínea.", ["70", "ricos", "mundo.", "aerolínea."], "En los años 70 eran de los más ricos del mundo. Compraron hasta una aerolínea.", card=title("De los más ricos del mundo", "Fuente: CIA World Factbook", "AÑOS 70"))]),
        story("rui", "Nauru", [162, -4.5, 2000], ["au", "pg", "nr"], [pin(NAU, "NAURU")],
              [sc("nauru", "Lo que quedó", text="El 80 % de la isla"), sc("periodico", "Año 2000", at("rui2"), titulo="SE ACABÓ EL DINERO", sello="CASI EN QUIEBRA", sello_t=3, tachar=False)],
              [L("Pero excavaron tanto, que ocho de cada diez partes de la isla son hoy un desierto de piedras.", ["8", "10", "desierto", "piedras."], "Pero excavaron tanto, que 8 de cada 10 partes de la isla son hoy un desierto de piedras.", card=title("Una isla vaciada", "Fuente: Te Ara", "EL 80 %")),
               L("El fosfato se fue acabando. Y en el año dos mil, el país estaba casi en la ruina.", ["fosfato", "2000,", "ruina."], "El fosfato se fue acabando. Y en el año 2000, el país estaba casi en la ruina.", card=title("Del lujo a la ruina", "Fuente: CIA World Factbook", "AÑO 2000"))]),
        story("q", "Nauru", [160, -11, 1700], ["au", "pg", "nr"], [pin(NAU, "NAURU")],
              [sc("nauru", "Nauru hoy")],
              [L("¿Tú habrías parado a tiempo? Te leo en comentarios.", ["parado", "tiempo?", "comentarios."], card=title("¿Habrías parado a tiempo?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🏝️ Este país se hizo riquísimo vendiendo el suelo que pisaba. Literalmente.\n\n• Nauru es una isla diminuta del Pacífico, y su suelo estaba lleno de fosfato, que sirve para hacer abono\n• En los años 70 sus vecinos eran de los más ricos del mundo, y el país compró hasta una aerolínea\n• Excavaron tanto que el 80 % de la isla es hoy un desierto de piedras\n• En el año 2000 estaba casi en la ruina\n\n¿Habrías parado a tiempo? 👇\n\nFuentes: CIA World Factbook, Te Ara, El Orden Mundial. Caricaturas y animaciones: G24.\n#nauru #pacifico #geografia #curiosidades #g24",
}
