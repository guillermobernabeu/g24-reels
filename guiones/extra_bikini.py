# «El alcalde del bikini»: Benidorm, años 50
# Fuentes (25-12-2026, por el buscador): Cátedra Pedro Zaragoza (Universidad de Alicante), The Objective, AFP (La Nación)
#  bikini desde 1951-1953; el «decreto» es un mito según la propia cátedra; amenaza de excomunión (AFP); viaje a El Pardo (The Objective) y la Vespa se cuentan como leyenda
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

BEN, MAD = [-0.13, 38.54], [-3.70, 40.42]
ZAR, FRA = "pedro_zaragoza", "franco_mayor"
GUION = {
    "name": "extra_bikini",
    "cover_text": ["EL ALCALDE QUE", "DEFENDIÓ EL BIKINI", "ANTE FRANCO"],
    "cover_cast": [{"who": ZAR, "x": 310, "gest": "explica"}, {"who": FRA, "x": 770, "gest": "duda"}],
    "hook": {"cam": [-1.5, 39.8, 3400], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(BEN, "BENIDORM", 0.3)],
             "media": [sc("benidorm", "Benidorm, años 50", tendedero=True)],
             "lines": [L("En la España de Franco, un bikini podía costarte una multa. Menos en Benidorm.", ["Franco,", "bikini", "multa.", "Benidorm."])]},
    "stories": [
        story("alc", "Benidorm", [-1, 39.6, 4300], ["es"], [pin(BEN, "BENIDORM")],
              [sc("benidorm", "Un pueblo de pescadores", who=ZAR, text="Benidorm, años 50"), sc("benidorm", "El bikini", at("alc2"), tendedero=True)],
              [L("Benidorm era un pueblo de pescadores. Su alcalde, Pedro Zaragoza, quería llenarlo de turistas.", ["pescadores.", "alcalde,", "Zaragoza,", "turistas."], card=title("Un alcalde con una idea", "Fuente: Universidad de Alicante", "AÑOS 50")),
               L("Y las turistas europeas traían bikini. Así que él lo permitió.", ["turistas", "bikini.", "permitió."])],
              [who(ZAR, at("alc1", "Zaragoza,"), "Pedro Zaragoza", "Alcalde de Benidorm", "der", "saluda", at("alc2"))]),
        story("igl", "Madrid", [-2.5, 40.3, 3600], ["es"], [pin(BEN, "BENIDORM"), pin(MAD, "EL PARDO", at("igl2"))],
              [sc("periodico", "El escándalo", titulo="ESCÁNDALO EN LA PLAYA", sello="¡UN BIKINI!", tachar=False), sc("duo", "La visita a El Pardo", at("igl2"), a=ZAR, b=FRA, na="Zaragoza", nb="Franco", fondo="congreso")],
              [L("A la Iglesia no le hizo gracia. Lo amenazaron con echarlo, con la excomunión.", ["Iglesia", "gracia.", "excomunión."], card=title("La Iglesia, en contra", "Fuente: AFP", "ESCÁNDALO")),
               L("Se cuenta que cogió la Vespa y se plantó en Madrid a hablar con Franco. Y que Franco no le puso pegas.", ["cuenta", "Vespa", "Franco.", "pegas."], card=title("La leyenda de la Vespa", "Fuente: The Objective", "EL PARDO"))],
              [who(FRA, at("igl2", "Franco."), "Francisco Franco", "Dictador de España", "der", "duda")]),
        story("tur", "Benidorm", [-1, 39.6, 4500], ["es"], [pin(BEN, "BENIDORM")],
              [sc("benidorm", "La ciudad de las torres", torres=True, text="Turismo de masas")],
              [L("Lo de la Vespa tiene mucho de leyenda. Lo que vino después, no. Benidorm se llenó de torres y de turistas.", ["leyenda.", "Benidorm", "torres", "turistas."], card=title("Del pueblo a las torres", "Fuentes: Univ. de Alicante · AFP", "BENIDORM"))]),
        story("q", "Benidorm", [-1.5, 39.8, 3400], ["es"], [pin(BEN, "BENIDORM")],
              [sc("benidorm", "Benidorm", torres=True)],
              [L("¿Benidorm, sí o no? Te leo en comentarios.", ["Benidorm,", "sí", "no?", "comentarios."], card=title("¿Benidorm, sí o no?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "👙 En la España de Franco, un bikini podía costarte una multa. Menos en Benidorm.\n\n• Su alcalde, Pedro Zaragoza, quería llenar de turistas un pueblo de pescadores y permitió el bikini\n• La Iglesia lo amenazó con la excomunión\n• Se cuenta que fue en Vespa hasta Madrid para hablar con Franco. Tiene mucho de leyenda\n• Benidorm acabó siendo la ciudad de las torres\n\n¿Benidorm, sí o no? 👇\n\nFuentes: Universidad de Alicante (Cátedra Pedro Zaragoza), AFP, The Objective. Caricaturas y animaciones: G24.\n#benidorm #franco #historia #españa #g24",
}
