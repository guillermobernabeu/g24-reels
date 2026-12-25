# «El año que hubo dos Gordos»: lotería de Navidad de 1938
# Fuentes (25-12-2026, por el buscador): Loterías y Apuestas del Estado, El Independiente, Público, El Debate
#  Navidad de 1938: sorteo republicano en Barcelona y sorteo franquista en Burgos; dinero para sostener los ejércitos (Público)
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

BCN, BUR, MAD = [2.17, 41.38], [-3.7, 42.34], [-3.7, 40.42]
F, N = "franco_1940", "juan_negrin"
GUION = {
    "name": "extra_gordos",
    "cover_text": ["ESPAÑA, 1938", "DOS GORDOS", "EL MISMO AÑO"],
    "cover_cast": [{"who": N, "x": 300, "gest": "explica"}, {"who": F, "x": 780, "gest": "explica"}],
    "hook": {"cam": [-1.5, 40.4, 2400], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(BCN, "BARCELONA", 0.3), pin(BUR, "BURGOS", 0.6)],
             "media": [sc("bombos", "Navidad de 1938", na="Barcelona", nb="Burgos")],
             "lines": [L("Hubo un año en que la lotería de Navidad tuvo dos Gordos. Porque había dos Españas.", ["lotería", "Navidad", "2", "Gordos.", "Españas."], "Hubo un año en que la lotería de Navidad tuvo 2 Gordos. Porque había 2 Españas.")]},
    "stories": [
        story("gue", "España, 1938", [-1.8, 40, 2900], ["es"], [pin(BCN, "BARCELONA"), pin(BUR, "BURGOS", 0.4)],
              [sc("duo", "Dos bandos", a=N, b=F, na="Negrín", nb="Franco"), sc("bombo", "El sorteo republicano", at("gue2"), bola="GORDO 1", sitio="Barcelona, 1938")],
              [L("Era mil novecientos treinta y ocho, en plena Guerra Civil.", ["1938,", "Guerra", "Civil."], "Era 1938, en plena Guerra Civil.", card=title("Un sorteo en cada bando", "Fuentes: Loterías y Apuestas · El Independiente", "DIC 1938")),
               L("El Gobierno de la República hizo su sorteo en Barcelona.", ["República", "sorteo", "Barcelona."])]),
        story("fra", "Burgos", [-3, 40.6, 3200], ["es"], [pin(BUR, "BURGOS"), pin(BCN, "BARCELONA", 0.4)],
              [sc("bombo", "El sorteo de Franco", bola="GORDO 2", sitio="Burgos, 1938"), sc("lista", "¿Para qué?", at("fra2"), who="crupier", titulo="LA LOTERÍA", filas=[["Ilusión", .6], ["Y mucho dinero", 1.4], ["Para la guerra", 2.4]])],
              [L("Y Franco montó el suyo en Burgos.", ["Franco", "Burgos."], card=title("Franco monta su propia lotería", "Fuentes: El Independiente · Público", "BURGOS")),
               L("No era solo por la ilusión. La lotería daba mucho dinero, y los dos bandos tenían un ejército que pagar.", ["ilusión.", "dinero,", "2", "ejército", "pagar."], "No era solo por la ilusión. La lotería daba mucho dinero, y los 2 bandos tenían un ejército que pagar.")],
              [who(F, at("fra1"), "Francisco Franco", "Jefe del bando sublevado", "der", "explica", until=at("fra2"))]),
        story("fin", "España", [-2.4, 40, 2700], ["es"], [pin(MAD, "MADRID")],
              [sc("bombo", "Un solo Gordo", bola="EL GORDO", sitio="Desde 1939")],
              [L("La guerra acabó en mil novecientos treinta y nueve. Y desde entonces, un solo Gordo.", ["1939.", "solo", "Gordo."], "La guerra acabó en 1939. Y desde entonces, un solo Gordo.", card=title("Vuelve a haber uno", "Fuente: Loterías y Apuestas", "1939"))]),
        story("q", "España", [-1.5, 40.4, 2400], ["es"], [pin(MAD, "ESPAÑA")],
              [sc("bombos", "Navidad de 1938", na="Barcelona", nb="Burgos")],
              [L("¿Te ha tocado algo este año? Te leo en comentarios.", ["tocado", "año?", "comentarios."], card=title("¿Te ha tocado algo?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🎱 Hubo un año en que la lotería de Navidad tuvo dos Gordos. Porque había dos Españas.\n\n• Diciembre de 1938, en plena Guerra Civil\n• La República hizo su sorteo en Barcelona\n• Franco montó el suyo en Burgos\n• La lotería daba mucho dinero, y los dos bandos tenían un ejército que pagar\n\n¿Te ha tocado algo este año? 👇\n\nFuentes: Loterías y Apuestas del Estado, El Independiente, Público. Caricaturas y animaciones: G24.\n#loteriadenavidad #elgordo #historiadeespaña #guerracivil #g24",
}
