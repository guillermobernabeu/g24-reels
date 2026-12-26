# «Por qué en España se doblan las películas»
# Fuentes (26-12-2026, por el buscador): Público (31-12-1946: vuelve la versión original), Universidad de Valladolid (Sánchez Galán, 2020), Hispania (CSIC, 1999), Espinof
#  orden de 23-4-1941: obligatorio doblar al castellano; el doblaje ya existía antes de la guerra; motivos: censura, idioma y recaudación
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD = [-3.7, 40.4]
F, A, C = "franco_1940", "ava_gardner", "censor"
GUION = {
    "name": "extra_doblaje",
    "cover_text": ["ESPAÑA, 1941", "PROHIBIDO", "OÍR CINE EN INGLÉS"],
    "cover_cast": [{"who": C, "x": 540, "gest": "explica"}],
    "hook": {"cam": [-3.7, 40, 2000], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "MADRID", 0.3)],
             "media": [sc("pantalla83", "En inglés, no", who=A, es=2.4)],
             "lines": [L("¿Por qué en España vemos las películas dobladas? Franco lo hizo obligatorio.", ["España", "dobladas?", "Franco", "obligatorio."])]},
    "stories": [
        story("ley", "España", [-3.7, 40, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("pergamino", "23 de abril de 1941", titulo="TODO EN ESPAÑOL", sub="Orden sobre el cine", flags=["es"], sello="OBLIGATORIO", sello_t=2.2)],
              [L("Fue en mil novecientos cuarenta y uno. Si una película venía de fuera, tenía que hablar en español. Hasta los carteles.", ["1941.", "película", "español.", "carteles."], "Fue en 1941. Si una película venía de fuera, tenía que hablar en español. Hasta los carteles.", card=title("Todo en español", "Fuente: Univ. de Valladolid", "ABRIL DE 1941"))]),
        story("por", "España", [-3.7, 40, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("lista", "Para qué les servía", who=C, titulo="VENTAJAS", filas=[["Proteger el idioma", .3], ["Cobrar licencias", 1.1], ["Cambiar diálogos", 1.9]])],
              [L("El doblaje ya existía. Pero así protegían el idioma, cobraban, y podían cambiar lo que decía el actor.", ["existía.", "idioma,", "cobraban,", "cambiar", "actor."], card=title("Ventajas para el censor", "Fuentes: Hispania, CSIC · Espinof", "¿POR QUÉ?"))]),
        story("hoy", "España", [-3.7, 40, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("pantalla83", "La costumbre se quedó", who=A, es=.6, text="Y nos acostumbramos")],
              [L("La obligación duró pocos años. Pero el público ya se había acostumbrado, y ahí seguimos.", ["pocos", "años.", "acostumbrado,", "seguimos."], card=title("Y nos acostumbramos", "Fuente: Hispania, CSIC", "HASTA HOY"))]),
        story("q", "España", [-3.7, 40, 2200], ["es"], [pin(MAD, "MADRID")],
              [sc("pantalla83", "¿Doblada o en versión original?", who=A)],
              [L("¿Tú las ves dobladas, o en versión original? Te leo en comentarios.", ["dobladas,", "original?", "comentarios."], card=title("¿Doblada o en versión original?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🎬 ¿Por qué en España vemos las películas dobladas? Franco lo hizo obligatorio.\n\n• Una orden del 23 de abril de 1941 obligó a doblar al castellano todo el cine extranjero\n• El doblaje ya existía antes de la guerra\n• Servía para proteger el idioma, para recaudar y para la censura\n• La obligación duró pocos años, pero la costumbre se quedó\n\n¿Doblada o en versión original? 👇\n\nFuentes: Universidad de Valladolid, Hispania (CSIC), Espinof. Caricaturas y animaciones: G24.\n#cine #doblaje #historiadeespaña #franco #g24",
}
