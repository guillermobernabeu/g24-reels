# «El país que no existe»: Transnistria
# Fuentes (25-12-2026, por el buscador): El Orden Mundial, BioBioChile, La Nación, Coin World, Wikipedia
#  se separa en 1990; guerra en 1992; ningún país de la ONU la reconoce; ~1.500 soldados rusos; bandera con hoz y martillo; monedas de plástico desde el 22-8-2014. Población: unas fuentes ~500.000, otras menos: no se da cifra
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

TIR, CHI = [29.63, 46.84], [28.86, 47.01]
GUION = {
    "name": "extra_transnistria",
    "cover_text": ["TIENE EJÉRCITO,", "PERO NO EXISTE", "TRANSNISTRIA"],
    "cover_cast": [{"who": "soldado_azul", "x": 540, "gest": "duda"}],
    "hook": {"cam": [28, 47.5, 3200], "drift": [0, 0, 1.12], "countries": ["md"], "pins": [pin(TIR, "TRANSNISTRIA", 0.3)],
             "media": [sc("fichas", "Las monedas de Transnistria", text="Monedas de plástico")],
             "lines": [L("Este país tiene gobierno, ejército y monedas de plástico. Pero para el resto del mundo, no existe.", ["ejército", "monedas", "plástico.", "existe."])]},
    "stories": [
        story("don", "Transnistria", [28.8, 47.3, 5200], ["md", "ua"], [pin(TIR, "TIRÁSPOL"), pin(CHI, "CHISINÁU", 0.6)],
              [sc("marcha", "Una tierra entre dos países", flag="pmr", fondo="ciudad", text="Tiráspol, la capital")],
              [L("Se llama Transnistria. Es una franja muy estrecha entre Moldavia y Ucrania.", ["Transnistria.", "Moldavia", "Ucrania."], card=title("Una franja entre dos países", "Fuente: El Orden Mundial", "TRANSNISTRIA"))]),
        story("sep", "Tiráspol", [29, 47, 4700], ["md"], [pin(TIR, "TIRÁSPOL")],
              [sc("pergamino", "La separación", titulo="INDEPENDENCIA", sub="Transnistria, 1990", flags=["pmr"], sellos=[{"text": "SIN RECONOCER", "t": 2.2}]), sc("garita", "Los soldados rusos", at("sep2"), a="pmr", b="md", who="soldado_azul", who2="soldado_azul", na="Transnistria", nb="Moldavia")],
              [L("Cuando la Unión Soviética se rompía, se separó de Moldavia. En mil novecientos noventa y dos hubo una guerra corta.", ["Soviética", "separó", "Moldavia.", "1992", "guerra"], "Cuando la Unión Soviética se rompía, se separó de Moldavia. En 1992 hubo una guerra corta.", title("Se separa de Moldavia", "Fuentes: El Orden Mundial · Wikipedia", "1990-1992")),
               L("Desde entonces hay unos mil quinientos soldados rusos allí.", ["1.500", "rusos"], "Desde entonces hay unos 1.500 soldados rusos allí.")]),
        story("raro", "Tiráspol", [29.2, 47, 5000], ["md"], [pin(TIR, "TIRÁSPOL")],
              [sc("pergamino", "Una bandera soviética", titulo="SU BANDERA", sub="Con la hoz y el martillo", flags=["pmr"]), sc("fichas", "Rublos de plástico", at("raro1", "Y"), text="Desde 2014")],
              [L("Su bandera aún lleva la hoz y el martillo. Y sus monedas parecen fichas de un juego de mesa.", ["bandera", "hoz", "martillo.", "fichas"], card=title("Como fichas de un juego", "Fuentes: Coin World · Wikipedia", "TIRÁSPOL")),
               L("Pero ningún país de la ONU la reconoce.", ["ningún", "ONU", "reconoce."])]),
        story("q", "Transnistria", [28, 47.5, 3200], ["md"], [pin(TIR, "TRANSNISTRIA")],
              [sc("fichas", "Las monedas de Transnistria", text="¿Irías?")],
              [L("¿Irías de vacaciones? Te leo en comentarios.", ["vacaciones?", "comentarios."], card=title("¿Irías a Transnistria?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🗺️ Este país tiene gobierno, ejército y monedas de plástico. Pero para el resto del mundo, no existe.\n\n• Transnistria es una franja entre Moldavia y Ucrania\n• Se separó de Moldavia en 1990 y en 1992 hubo una guerra corta\n• Hay unos 1.500 soldados rusos\n• Su bandera conserva la hoz y el martillo\n• Ningún país de la ONU la reconoce\n\n¿Irías? 👇\n\nFuentes: El Orden Mundial, La Nación, Coin World, Wikipedia. Animaciones: G24.\n#transnistria #moldavia #geopolitica #fronteras #g24",
}
