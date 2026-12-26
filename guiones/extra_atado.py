# «Atado y bien atado»
# Fuentes (26-12-2026, por el buscador): Noticias de Navarra, Wikipedia (Sociological Francoism), BOE (ley de 1969)
#  mensaje de fin de año, 30-12-1969 a las diez de la noche; Juan Carlos designado el 22-7-1969; elecciones 15-6-1977; Constitución 6-12-1978
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD = [-3.7, 40.4]
F, J, A = "franco_mayor", "juan_carlos_69", "adolfo_suarez"
GUION = {
    "name": "extra_atado",
    "cover_text": ["FRANCO, 1969", "«ATADO", "Y BIEN ATADO»"],
    "cover_cast": [{"who": F, "x": 540, "gest": "explica"}],
    "hook": {"cam": [-3.7, 40, 2000], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "MADRID", 0.3)],
             "media": [sc("lazo69", "Fin de año de 1969", who=F, text="«Atado y bien atado»")],
             "lines": [L("Atado y bien atado. Franco lo dijo en la tele, y se equivocó.", ["Atado", "bien", "atado.", "tele,", "equivocó."])]},
    "stories": [
        story("que", "España", [-3.7, 40, 2900], ["es"], [pin(MAD, "EL PARDO")],
              [sc("atril", "30 de diciembre de 1969", who=F, fondo="es")],
              [L("Fue en su mensaje de fin de año de mil novecientos sesenta y nueve.", ["mensaje", "fin", "año", "1969."], "Fue en su mensaje de fin de año de 1969.", card=title("Mensaje de fin de año", "Fuente: Noticias de Navarra", "30 DE DICIEMBRE DE 1969"))]),
        story("jua", "España", [-3.7, 40, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("duo", "El elegido", a=F, b=J, na="Franco", nb="Juan Carlos")],
              [L("Hablaba de su plan para después de morir. Ese verano había elegido a Juan Carlos, para que todo siguiera igual.", ["plan", "morir.", "Juan", "Carlos,", "igual."], card=title("El sucesor", "Fuente: Noticias de Navarra", "JULIO DE 1969"))]),
        story("des", "España", [-3.7, 40, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("lazo69", "El nudo se suelta", who=J, suelta=1.6), sc("lista", "En tres años", at("des2"), who=A, titulo="ADIÓS AL NUDO", filas=[["1976: Suárez", .2], ["1977: a votar", 1.0], ["1978: Constitución", 1.9]])],
              [L("Franco murió en mil novecientos setenta y cinco. Y el nudo se soltó.", ["1975.", "nudo", "soltó."], "Franco murió en 1975. Y el nudo se soltó.", card=title("El nudo se soltó", "Fuente: BOE", "1975 – 1978")),
               L("Tres años después, España ya había votado una Constitución.", ["Tres", "años", "votado", "Constitución."])]),
        story("q", "España", [-3.7, 40, 2200], ["es"], [pin(MAD, "MADRID")],
              [sc("lazo69", "¿Tú qué crees?", suelta=0)],
              [L("¿Se desató del todo? Te leo en comentarios.", ["desató", "todo?", "comentarios."], card=title("¿Tú qué crees?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🎀 «Atado y bien atado». Franco lo dijo en la tele en diciembre de 1969.\n\n• Fue en su mensaje de fin de año, el 30 de diciembre\n• Hablaba de su sucesión: en julio, las Cortes habían aprobado su propuesta de nombrar sucesor a Juan Carlos\n• Franco murió en noviembre de 1975\n• En junio de 1977 hubo elecciones, y en diciembre de 1978 se votó la Constitución\n\n¿Se desató del todo? 👇\n\nFuentes: Noticias de Navarra, BOE, Wikipedia. Caricaturas y animaciones: G24.\n#franco #transicion #juancarlos #historiadeespaña #g24",
}
