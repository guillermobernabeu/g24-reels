# «Franco daba un premio a quien tuviera más hijos»
# Fuentes (26-12-2026, por el buscador): BOE (Decreto 487/1967 y Orden de 1969, que citan el Decreto de 22-2-1941), Prensa Histórica (1953), CEPC, 3Cat
#  Premios anuales a más hijos habidos y más vivos; 1967: 100.000 pts el primer premio nacional; 1953, matrimonio de Granada con 19 hijos; con Juan Carlos I se seguían entregando (Palacio Real)
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MA, GR = [-3.7, 40.42], [-3.6, 37.18]
GUION = {
    "name": "extra_natalidad",
    "cover_text": ["ESPAÑA, 1941", "UN PREMIO POR TENER", "MÁS HIJOS"],
    "cover_cast": [{"who": "franco_1940", "x": 540, "gest": "explica"}],
    "hook": {"cam": [-3.7, 40, 2100], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MA, "MADRID", 0.3)],
             "media": [sc("prole91", "El concurso", n=19, premio="PREMIO|DE NATALIDAD")],
             "lines": [L("Franco daba un premio en dinero al matrimonio que tuviera más hijos.", ["Franco", "premio", "dinero", "más", "hijos."])]},
    "stories": [
        story("que", "España", [-3.7, 40, 2300], ["es"], [pin(MA, "MADRID")],
              [sc("lista", "Dos premios", who="franco_1940", titulo="CADA AÑO", filas=[["Más hijos tenidos", 1.6], ["Más hijos vivos", 3.0]])],
              [L("Empezó en mil novecientos cuarenta y uno. Había un premio por hijos tenidos, y otro por hijos vivos.", ["1941.", "tenidos,", "vivos."], "Empezó en 1941. Había un premio por hijos tenidos, y otro por hijos vivos.", card=title("Premio a la natalidad", "Fuente: BOE", "DESDE 1941"))]),
        story("gra", "Granada", [-3.7, 38.5, 2700], ["es"], [pin(GR, "GRANADA")],
              [sc("prole91", "Los de Granada", n=19, text="Año 1953")],
              [L("En mil novecientos cincuenta y tres premiaron a un matrimonio de Granada con diecinueve hijos. Y los recibió Franco en El Pardo.", ["1953", "Granada", "19", "hijos.", "Pardo."], "En 1953 premiaron a un matrimonio de Granada con 19 hijos. Y los recibió Franco en El Pardo.", card=title("Diecinueve hijos", "Fuente: Prensa Histórica", "AÑO 1953"))]),
        story("din", "España", [-3.7, 40, 2300], ["es"], [pin(MA, "MADRID")],
              [sc("lista", "El primer premio", who="franco_mayor", titulo="EN 1967", filas=[["Primero: 100.000", .8], ["Segundo: 50.000", 1.8]]), at("din2", sc("prole91", "Y siguió", n=16, premio="PREMIO|DE NATALIDAD"))],
              [L("En los sesenta, el primer premio era de cien mil pesetas.", ["primer", "100.000", "pesetas."], "En los sesenta, el primer premio era de 100.000 pesetas.", card=title("Cien mil pesetas", "Fuente: BOE", "AÑO 1967")),
               L("Franco murió, y el premio siguió un tiempo. Lo entregaban los Reyes.", ["Franco", "murió,", "siguió", "Reyes."])]),
        story("q", "España", [-3.7, 40, 2100], ["es"], [pin(MA, "MADRID")],
              [sc("prole91", "¿Y en tu casa?", n=12)],
              [L("¿Cuántos hermanos eran tus abuelos? Te leo en comentarios.", ["hermanos", "abuelos?", "comentarios."], card=title("¿Cuántos eran?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "👶 Franco daba un premio en dinero al matrimonio que tuviera más hijos.\n\n• Los premios de natalidad nacieron por un decreto de febrero de 1941\n• Había dos listas: más hijos tenidos y más hijos vivos\n• En 1953, entre los premiados había un matrimonio de Granada con 19 hijos\n• En 1967 el primer premio nacional era de 100.000 pesetas\n• Tras la muerte de Franco se siguieron entregando un tiempo\n\n¿Cuántos hermanos eran tus abuelos? 👇\n\nFuentes: BOE, Prensa Histórica, CEPC, 3Cat. Caricaturas y animaciones: G24.\n#franco #historiadeespaña #familianumerosa #curiosidades #g24",
}
