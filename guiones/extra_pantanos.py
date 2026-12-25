# «¿Los pantanos los inventó Franco?»
# Fuentes (25-12-2026, por el buscador): Público (artículo de un investigador del CSIC), estudios de la Universitat de València y la revista Millars (UJI) sobre el Plan de 1933, aquimediosdecomunicacion.com
#  Plan de Canales de Riego y Pantanos de 1902; Confederaciones Hidrográficas 1926; Plan Nacional de Obras Hidráulicas de 1933 (Lorenzo Pardo); la guerra lo paró; Plan General de Obras Públicas de 1940
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

GUION = {
    "name": "extra_pantanos",
    "cover_text": ["¿VERDAD O MITO?", "LOS PANTANOS", "DE FRANCO"],
    "cover_cast": [{"who": "franco_mayor", "x": 540, "gest": "duda"}],
    "hook": {"cam": [-3.5, 40.2, 2200], "drift": [0, 0, 1.2], "countries": ["es"], "pins": [],
             "media": [sc("presa", "Una inauguración", who="franco_mayor")],
             "lines": [L("Seguro que lo has oído. Los pantanos los hizo Franco. Pues la idea no fue suya.", ["pantanos", "Franco.", "idea", "suya."])]},
    "stories": [
        story("ori", "España", [-3.7, 40.2, 2600], ["es"], [],
              [sc("planos", "El primer plan", titulo="PLAN DE 1902", sub="Canales de riego y pantanos", n=5)],
              [L("El primer gran plan de pantanos es de mil novecientos dos. Franco tenía nueve años.", ["primer", "1902.", "Franco", "9"], "El primer gran plan de pantanos es de 1902. Franco tenía 9 años.",
                 title("El primer plan ya es de 1902", "Fuente: Público", "1902"))]),
        story("rep", "España", [-2.5, 39.8, 2400], ["es"], [],
              [sc("planos", "El plan de la República", titulo="PLAN DE 1933", sub="Obras hidráulicas", n=8, text="Segunda República"), sc("periodico", "Todo se paró", at("rep2"), titulo="GUERRA CIVIL", sello="OBRAS PARADAS", tachar=False, sello_t=0.6)],
              [L("En mil novecientos treinta y tres, la República hizo otro mucho mayor, para llevar agua a las tierras secas.", ["1933,", "República", "agua", "secas."], "En 1933, la República hizo otro mucho mayor, para llevar agua a las tierras secas.",
                 title("La República diseña el gran plan", "Fuentes: Público · Univ. de València", "1933")),
               L("Pero llegó la guerra y todo se paró.", ["guerra", "paró."])]),
        story("fra", "España", [-4.2, 40.2, 2600], ["es"], [],
              [sc("planos", "El plan de 1940", titulo="PLAN DE 1940", sub="Obras públicas", n=8, who="franco_1940"), sc("presa", "Franco inaugura", at("fra2"), who="franco_mayor")],
              [L("En mil novecientos cuarenta, Franco sacó su propio plan. Y copiaba buena parte de los anteriores.", ["1940,", "Franco", "anteriores."], "En 1940, Franco sacó su propio plan. Y copiaba buena parte de los anteriores.",
                 title("Franco rescata los planes viejos", "Fuente: Público", "1940")),
               L("Eso sí, es verdad que con él se construyeron muchos. Y salía inaugurándolos en el cine y en la tele.", ["verdad", "muchos.", "cine", "tele."])],
              [who("franco_1940", at("fra1", "Franco"), "Francisco Franco", "Dictador de España", "der", "explica", at("fra2"))]),
        story("ver", "¿Verdad o mito?", [-3.7, 40.2, 2600], ["es"], [],
              [sc("pergamino", "El resumen", titulo="LOS PANTANOS", sub="¿Quién los hizo?", flags=["es"], sellos=[{"text": "MEDIO MITO", "t": 1.8}])],
              [L("Así que ni los inventó Franco, ni los hizo todos. Muchos ya estaban dibujados.", ["inventó", "Franco,", "todos.", "dibujados."], card=title("Ni los inventó ni los hizo todos", "G24"))],
              [who("franco_mayor", at("ver1", "Franco"), "Francisco Franco", "Dictador de España", "der", "duda")]),
        story("q", "España", [-3.0, 41, 2200], ["es"], [],
              [sc("presa", "Un embalse")],
              [L("¿A ti también te lo habían contado? Te leo en comentarios.", ["contado?", "comentarios."], card=title("¿Te lo habían contado?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "💧 «Los pantanos los hizo Franco». ¿Verdad o mito? Medio mito.\n\n• 1902: primer gran plan de pantanos de España\n• 1933: la República diseña otro mucho mayor\n• La guerra lo para todo\n• 1940: Franco saca su plan, con buena parte de lo anterior, y construye muchos\n\n¿A ti también te lo habían contado? 👇\n\nFuentes: Público, Universitat de València. Caricaturas y animaciones: G24.\n#franco #pantanos #historia #españa #mitos #g24",
}
