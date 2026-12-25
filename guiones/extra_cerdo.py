# «La guerra del cerdo»: isla San Juan, 1859
# Fuentes (25-12-2026, por el buscador): National Park Service, HistoryLink, Canada's History
#  15-6-1859 Lyman Cutlar mata un cerdo de la Compañía de la Bahía de Hudson; ocupación conjunta 12 años; káiser Guillermo I falla el 21-10-1872; única baja, el cerdo
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

SJ = [-123.05, 48.53]
CUT = "lyman_cutlar"
GUION = {
    "name": "extra_cerdo",
    "cover_text": ["EE. UU. CONTRA", "REINO UNIDO", "POR UN CERDO"],
    "cover_cast": [{"who": CUT, "x": 310, "gest": "brazos"}, {"who": "marino_uk", "x": 770, "gest": "duda"}],
    "hook": {"cam": [-112, 46, 1500], "drift": [0, 0, 1.12], "countries": ["us", "ca"], "pins": [pin(SJ, "ISLA SAN JUAN", 0.4)],
             "media": [sc("cerdo", "El culpable")],
             "lines": [L("Estados Unidos y Reino Unido casi van a la guerra por un cerdo. Y murió uno. El cerdo.", ["Estados", "Unidos", "Reino", "guerra", "cerdo."])]},
    "stories": [
        story("cer", "Isla San Juan", [-122, 48.6, 4300], ["us", "ca"], [pin(SJ, "ISLA SAN JUAN")],
              [sc("duo", "Una isla, dos dueños", a=CUT, b="marino_uk", na="EE. UU.", nb="Reino Unido", fondo="mar"), sc("cerdo", "El huerto", at("cer2"), who=CUT, text="15 de junio de 1859")],
              [L("En esta isla vivían estadounidenses y británicos, y los dos países decían que era suya.", ["isla", "estadounidenses", "británicos,", "suya."], card=title("Una isla con dos dueños", "Fuente: National Park Service", "1859")),
               L("Un día, un cerdo británico se coló en el huerto de un estadounidense y se comió sus patatas. Y él lo mató.", ["cerdo", "huerto", "patatas.", "mató."])],
              [who(CUT, at("cer2", "estadounidense"), "Lyman Cutlar", "Colono estadounidense", "der", "brazos")]),
        story("tro", "Isla San Juan", [-122.5, 48.6, 5200], ["us", "ca"], [pin(SJ, "ISLA SAN JUAN")],
              [sc("velero", "Los barcos británicos", flag="gb"), sc("garita", "Dos ejércitos, una isla", at("tro2"), a="us", b="gb", who=CUT, who2="marino_uk", na="EE. UU.", nb="Reino Unido")],
              [L("La bronca creció tanto que uno mandó soldados y el otro, barcos de guerra.", ["bronca", "soldados", "barcos"], card=title("Soldados y barcos por un cerdo", "Fuentes: National Park Service · HistoryLink", "1859")),
               L("Pero nadie se atrevió a disparar. Se quedaron allí los dos ejércitos, doce años.", ["disparar.", "12", "años."], "Pero nadie se atrevió a disparar. Se quedaron allí los dos ejércitos, 12 años.")]),
        story("fin", "Isla San Juan", [-121, 48, 3600], ["us", "ca"], [pin(SJ, "ISLA SAN JUAN")],
              [sc("pergamino", "La decisión", titulo="LA ISLA, PARA EE. UU.", sub="21 de octubre de 1872", flags=["us", "gb"], sellos=[{"text": "DECIDIDO", "t": 1.6}])],
              [L("Al final le pidieron al emperador alemán que decidiera. Y la isla fue para Estados Unidos.", ["emperador", "alemán", "isla", "Unidos."], card=title("Lo decidió el emperador alemán", "Fuente: National Park Service", "21 OCT 1872"))]),
        story("q", "Isla San Juan", [-112, 46, 1500], ["us", "ca"], [pin(SJ, "ISLA SAN JUAN")],
              [sc("cerdo", "El culpable", come=False)],
              [L("¿Cuál es la pelea más tonta con un vecino que conoces? Te leo en comentarios.", ["pelea", "tonta", "vecino", "comentarios."], card=title("¿Y tu pelea más tonta?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🐷 Estados Unidos y Reino Unido casi van a la guerra por un cerdo.\n\n• En 1859, los dos países decían que la isla San Juan era suya\n• Un cerdo británico se comió las patatas de un estadounidense, y él lo mató\n• Uno mandó soldados y el otro, barcos. Nadie disparó, pero se quedaron allí 12 años\n• En 1872 decidió el emperador alemán: la isla, para Estados Unidos\n\n¿Cuál es la pelea más tonta con un vecino que conoces? 👇\n\nFuentes: National Park Service, HistoryLink. Animaciones: G24.\n#historia #estadosunidos #fronteras #curiosidades #g24",
}
