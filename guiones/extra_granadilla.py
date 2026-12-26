# «El pueblo que vaciaron por un pantano y nunca se inundó»
# Fuentes (26-12-2026, por el buscador): MITECO (Pueblo de Granadilla: Historia), BBC Mundo (vía T13)
#  Granadilla, Cáceres; embalse de Gabriel y Galán; desalojo final 1964; municipio disuelto 1965; por encima de la cota máxima; Conjunto Histórico-Artístico desde 1980
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

GRA = [-6.11, 40.27]
V, G = "pensionista", "guardia_civil"
GUION = {
    "name": "extra_granadilla",
    "cover_text": ["GRANADILLA, CÁCERES", "LO VACIARON POR", "UN AGUA QUE NO LLEGÓ"],
    "cover_cast": [{"who": V, "x": 540, "gest": "brazos"}],
    "hook": {"cam": [-3.7, 40, 2000], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(GRA, "GRANADILLA", 0.3)],
             "media": [sc("villa68", "Granadilla, Cáceres", sube=1)],
             "lines": [L("Echaron a un pueblo entero por un pantano. Y el agua nunca llegó a las casas.", ["pueblo", "entero", "pantano.", "nunca", "casas."])]},
    "stories": [
        story("que", "España", [-3.7, 40, 2900], ["es"], [pin(GRA, "GRANADILLA")],
              [sc("villa68", "Una villa amurallada", seco=1, text="Murallas y castillo")],
              [L("Es Granadilla, en Cáceres. Un pueblo medieval, con su muralla y su castillo.", ["Granadilla,", "Cáceres.", "muralla", "castillo."], card=title("Un pueblo con muralla", "Fuente: Ministerio (MITECO)", "CÁCERES"))]),
        story("fue", "España", [-3.7, 40, 2900], ["es"], [pin(GRA, "GRANADILLA")],
              [sc("periodico", "El pantano", titulo="TODOS FUERA", tachar=0, sello="EXPROPIADO", sello_t=1.2), sc("villa68", "1964", at("fue2"), vacia=1, text="Se van los últimos vecinos")],
              [L("Con Franco se hizo un pantano al lado, y el Estado se quedó con las casas y las tierras.", ["Franco", "pantano", "casas", "tierras."], card=title("El Estado se lo queda", "Fuente: Ministerio (MITECO)", "GABRIEL Y GALÁN")),
               L("Los últimos vecinos se fueron en mil novecientos sesenta y cuatro.", ["últimos", "vecinos", "1964."], "Los últimos vecinos se fueron en 1964.")]),
        story("agu", "España", [-3.7, 40, 2900], ["es"], [pin(GRA, "GRANADILLA")],
              [sc("villa68", "El agua se quedó aquí", sube=1, vacia=1, text="Hasta aquí llegó")],
              [L("El agua tapó campos y caminos, pero el pueblo quedó por encima. Aun así, no les dejaron volver.", ["campos", "caminos,", "encima.", "volver."], card=title("El agua no llegó", "Fuente: BBC Mundo", "UNA PENÍNSULA"))]),
        story("hoy", "España", [-3.7, 40, 2900], ["es"], [pin(GRA, "GRANADILLA")],
              [sc("villa68", "Granadilla, hoy", vacia=1, text="Se visita, pero no se vive")],
              [L("Hoy se puede visitar. Pero allí ya no vive ningún vecino.", ["visitar.", "ningún", "vecino."], card=title("Un pueblo sin vecinos", "Fuente: BBC Mundo", "HOY"))]),
        story("q", "España", [-3.7, 40, 2200], ["es"], [pin(GRA, "GRANADILLA")],
              [sc("atril", "¿Se lo devolverías?", who=V, fondo="liso")],
              [L("¿Se lo devolverías a sus familias? Te leo en comentarios.", ["devolverías", "familias?", "comentarios."], card=title("¿Se lo devolverías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🏰 Echaron a un pueblo entero por un pantano. Y el agua nunca llegó a las casas.\n\n• Granadilla (Cáceres) es una villa medieval con muralla y castillo\n• Para hacer el embalse de Gabriel y Galán se expropió casi todo el municipio, también el casco urbano\n• Los últimos vecinos salieron en 1964, y el municipio se disolvió en 1965\n• El pueblo queda por encima del nivel máximo del embalse: nunca se inundó\n• Hoy se puede visitar\n\n¿Se lo devolverías a sus familias? 👇\n\nFuentes: Ministerio para la Transición Ecológica, BBC Mundo. Caricaturas y animaciones: G24.\n#granadilla #caceres #extremadura #historiadeespaña #g24",
}
