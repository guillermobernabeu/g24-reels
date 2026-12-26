# «El pueblo que Franco prohibió arreglar»
# Fuentes (26-12-2026, por el buscador): Público, BBC Mundo (vía El Observador), USC Scalar (Belchite, a living monument)
#  Belchite, Zaragoza; batalla de 1937; prometió reconstruirlo y luego prohibió hacerlo; pueblo nuevo al lado con presos republicanos; últimos vecinos 1964
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

BEL = [-0.75, 41.3]
F, V = "franco_1940", "pensionista"
GUION = {
    "name": "extra_belchite",
    "cover_text": ["BELCHITE, ZARAGOZA", "EL PUEBLO QUE", "FRANCO DEJÓ EN RUINAS"],
    "cover_cast": [{"who": F, "x": 540, "gest": "senala"}],
    "hook": {"cam": [-3.7, 40, 2000], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(BEL, "BELCHITE", 0.3)],
             "media": [sc("belchite70", "Belchite, Zaragoza")],
             "lines": [L("Franco prometió arreglar este pueblo. Y luego prohibió tocarlo.", ["Franco", "prometió", "arreglar", "prohibió", "tocarlo."])]},
    "stories": [
        story("que", "España", [-3.7, 40, 2900], ["es"], [pin(BEL, "BELCHITE")],
              [sc("belchite70", "Después de la batalla", text="Verano de 1937")],
              [L("Es Belchite. En la guerra civil, una batalla lo dejó destrozado.", ["Belchite.", "guerra", "civil,", "batalla", "destrozado."], card=title("La batalla de Belchite", "Fuente: BBC Mundo", "1937"))]),
        story("rui", "España", [-3.7, 40, 2900], ["es"], [pin(BEL, "BELCHITE")],
              [sc("pergamino", "La orden", titulo="NO TOCAR", sub="Ruinas de Belchite", flags=[], sello="PROHIBIDO", sello_t=1.6)],
              [L("Franco quiso dejar las ruinas a la vista, como recuerdo de la guerra contado por él.", ["Franco", "ruinas", "vista,", "recuerdo"], card=title("Ruinas como propaganda", "Fuente: Público", "PROHIBIDO RECONSTRUIR"))]),
        story("nue", "España", [-3.7, 40, 2900], ["es"], [pin(BEL, "BELCHITE")],
              [sc("belchite70", "Dos Belchites", nuevo=1), sc("belchite70", "Vivir entre ruinas", at("nue2"), text="Hasta 1964")],
              [L("Al lado hizo otro pueblo, nuevo. Lo levantaron presos republicanos.", ["lado", "nuevo.", "presos", "republicanos."], card=title("El pueblo de al lado", "Fuente: Público", "BELCHITE NUEVO")),
               L("Mientras tanto, había gente viviendo entre las ruinas. Los últimos se fueron en mil novecientos sesenta y cuatro.", ["gente", "ruinas.", "últimos", "1964."], "Mientras tanto, había gente viviendo entre las ruinas. Los últimos se fueron en 1964.")]),
        story("q", "España", [-3.7, 40, 2200], ["es"], [pin(BEL, "BELCHITE")],
              [sc("belchite70", "Belchite, hoy", text="Se puede visitar")],
              [L("¿Tú lo dejarías así? Te leo en comentarios.", ["dejarías", "así?", "comentarios."], card=title("¿Lo dejarías así?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🏚️ Franco prometió arreglar este pueblo. Y luego prohibió tocarlo.\n\n• Belchite (Zaragoza) quedó destrozado en la batalla de 1937\n• El régimen decidió conservar las ruinas como símbolo de la guerra\n• Al lado se construyó un pueblo nuevo, con mano de obra de presos republicanos\n• Los últimos vecinos dejaron el pueblo viejo en 1964\n\n¿Tú lo dejarías así? 👇\n\nFuentes: Público, BBC Mundo, USC. Caricaturas y animaciones: G24.\n#belchite #zaragoza #guerracivil #historiadeespaña #g24",
}
