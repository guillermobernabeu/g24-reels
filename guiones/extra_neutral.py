# «El país de los dos y de ninguno»: la zona neutral entre Irak y Arabia Saudí
# Fuentes (25-12-2026, por el buscador): Wikipedia, Departamento de Estado de EE. UU. (1992), Colección de Tratados de la ONU
#  Protocolo de Uqair, 2-12-1922 (Percy Cox e Ibn Saud); 7.044 km²; sin edificios permanentes ni militares; reparto acordado el 26-12-1981; códigos ISO NT hasta 1993
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

ZON, RIA, BAG = [45.5, 29.4], [46.7, 24.7], [44.4, 33.3]
I, C = "ibn_saud", "percy_cox"
GUION = {
    "name": "extra_neutral",
    "cover_text": ["IRAK Y ARABIA SAUDÍ", "UN TROZO", "DE LOS DOS Y DE NADIE"],
    "cover_cast": [{"who": I, "x": 300, "gest": "explica"}, {"who": C, "x": 780, "gest": "duda"}],
    "hook": {"cam": [45, 27, 1900], "drift": [0, 0, 1.12], "countries": ["iq", "sa"], "pins": [pin(ZON, "ZONA NEUTRAL", 0.3)],
             "media": [sc("diamante", "La zona neutral")],
             "lines": [L("Durante casi sesenta años, hubo un trozo de desierto que era de dos países, y de ninguno.", ["60", "desierto", "2", "países,", "ninguno."], "Durante casi 60 años, hubo un trozo de desierto que era de 2 países, y de ninguno.")]},
    "stories": [
        story("ori", "Arabia", [45, 27.5, 2400], ["iq", "sa"], [pin(ZON, "ZONA NEUTRAL"), pin(RIA, "RIAD", 0.5)],
              [sc("duo", "Uqair, 1922", a=I, b=C, na="IBN SAUD", nb="PERCY COX"), sc("pergamino", "El acuerdo", at("ori2"), titulo="FRONTERA", sub="2 de diciembre de 1922", flags=["iq", "sa"], sellos=[{"text": "ZONA NEUTRAL", "t": 2.2}])],
              [L("En mil novecientos veintidós, los británicos se sentaron con el jefe de los saudíes a dibujar la frontera con Irak.", ["1922,", "británicos", "saudíes", "Irak."], "En 1922, los británicos se sentaron con el jefe de los saudíes a dibujar la frontera con Irak.", card=title("Una frontera en el desierto", "Fuente: Wikipedia", "UQAIR, 1922")),
               L("Pero allí vivían pastores que iban de un pozo a otro. Una raya los dejaba sin agua.", ["pastores", "pozo", "raya", "agua."], card=title("Los pozos eran de todos", "Fuente: Wikipedia", "1922"))]),
        story("zon", "Zona neutral", [45.3, 28.5, 2900], ["iq", "sa"], [pin(ZON, "ZONA NEUTRAL")],
              [sc("diamante", "Forma de cometa", text="7.044 km²"), sc("lista", "Las normas", at("zon2"), who=I, titulo="LAS NORMAS", filas=[["Pozos para todos", .5], ["Sin cuarteles", 1.5], ["Sin edificios", 2.4]])],
              [L("La solución fue dejar un trozo para los dos, casi tan grande como el País Vasco.", ["solución", "2,", "País", "Vasco."], "La solución fue dejar un trozo para los 2, casi tan grande como el País Vasco.", card=title("Casi como el País Vasco", "Fuente: Wikipedia", "7.044 KM²")),
               L("Los pastores entraban libremente. Y nadie podía construir, ni meter soldados.", ["pastores", "construir,", "soldados."], card=title("Prohibido construir", "Fuente: Wikipedia", "LAS NORMAS"))]),
        story("fin", "Zona neutral", [45.3, 28.2, 2600], ["iq", "sa"], [pin(ZON, "ZONA NEUTRAL")],
              [sc("diamante", "El reparto", reparte=True)],
              [L("En mil novecientos ochenta y uno la partieron por la mitad, y desapareció del mapa.", ["1981", "mitad,", "mapa."], "En 1981 la partieron por la mitad, y desapareció del mapa.", card=title("Partida por la mitad", "Fuente: Departamento de Estado de EE. UU.", "DICIEMBRE 1981"))]),
        story("q", "Zona neutral", [45, 27, 1900], ["iq", "sa"], [pin(ZON, "ZONA NEUTRAL")],
              [sc("diamante", "La zona neutral")],
              [L("¿Funcionaría algo así hoy? Te leo en comentarios.", ["hoy?", "comentarios."], card=title("¿Funcionaría hoy?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🐪 Durante casi 60 años, hubo un trozo de desierto que era de dos países, y de ninguno.\n\n• En 1922, los británicos y los saudíes dibujaron la frontera con Irak\n• Para que los pastores no se quedaran sin pozos, dejaron una zona neutral de unos 7.000 km²\n• Nadie podía construir allí ni meter soldados\n• En 1981 la partieron por la mitad\n\n¿Funcionaría algo así hoy? 👇\n\nFuentes: Wikipedia, Departamento de Estado de EE. UU., Tratados de la ONU. Caricaturas y animaciones: G24.\n#fronteras #irak #arabiasaudi #geografia #g24",
}
