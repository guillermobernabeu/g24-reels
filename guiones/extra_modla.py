# «El pueblo de 50 vecinos con su propio Muro de Berlín»
# Fuentes (26-12-2026, por el buscador): La República, Telemetro, deutschland.de, Wikipedia (Mödlareuth)
#  arroyo Tannbach; frontera desde 1810; muro de hormigón de 3,30 m en 1966; paso abierto en diciembre de 1989; derribo 17-6-1990; hoy dos Länder: códigos y prefijos distintos
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MOD = [11.88, 50.42]
G, C = "guardia_ddr", "conductora"
GUION = {
    "name": "extra_modla",
    "cover_text": ["MÖDLAREUTH, ALEMANIA", "50 VECINOS", "Y SU PROPIO MURO"],
    "cover_cast": [{"who": G, "x": 300, "gest": "quieto"}, {"who": "joven_50", "x": 780, "gest": "duda"}],
    "hook": {"cam": [10, 50, 1900], "drift": [0, 0, 1.12], "countries": ["de"], "pins": [pin(MOD, "MÖDLAREUTH", 0.3)],
             "media": [sc("modla66", "Mödlareuth, 1966")],
             "lines": [L("En este pueblo vivían cincuenta personas. Y tenía su propio muro de Berlín.", ["cincuenta", "propio", "muro", "Berlín."])]},
    "stories": [
        story("que", "Alemania", [10, 50, 2200], ["de"], [pin(MOD, "MÖDLAREUTH")],
              [sc("modla66", "Un arroyo en medio", muro=0), sc("modla66", "Media aldea en cada país", at("que2"), text="Hormigón, 1966")],
              [L("Lo cruza un arroyo. Tras la guerra, una orilla quedó en la Alemania del Oeste, y la otra en la del Este.", ["arroyo.", "guerra,", "Oeste,", "Este."], card=title("El arroyo frontera", "Fuente: Wikipedia", "PEQUEÑO BERLÍN")),
               L("Primero hubo una valla. Y luego, un muro de más de tres metros.", ["valla.", "muro", "tres", "metros."])]),
        story("viv", "Alemania", [10, 50, 2200], ["de"], [pin(MOD, "MÖDLAREUTH")],
              [sc("duo", "Vecinos y extranjeros", a="joven_50", b=G, na="Vecina", nb="Guardia")],
              [L("Tenías a tu familia enfrente, a unos metros. Y no podías ir a verla.", ["familia", "metros.", "no", "verla."], card=title("A unos metros", "Fuente: deutschland.de", "MÁS DE 20 AÑOS"))]),
        story("fin", "Alemania", [10, 50, 2200], ["de"], [pin(MOD, "MÖDLAREUTH")],
              [sc("modla66", "17 de junio de 1990", cae=1.2), sc("lista", "Todavía hoy", at("fin2"), who=C, titulo="AÚN HOY", filas=[["Dos códigos postales", .5], ["Dos prefijos", 1.6], ["Dos colegios", 2.6]])],
              [L("El muro cayó en mil novecientos noventa, con una excavadora.", ["muro", "1990,", "excavadora."], "El muro cayó en 1990, con una excavadora.", card=title("Adiós al muro", "Fuente: La República", "1990")),
               L("Pero el pueblo sigue en dos regiones. Votan por separado, y los niños van a colegios distintos.", ["dos", "regiones.", "separado,", "colegios", "distintos."])]),
        story("q", "Alemania", [10, 50, 1900], ["de"], [pin(MOD, "MÖDLAREUTH")],
              [sc("modla66", "¿Te imaginas?")],
              [L("¿Te imaginas un muro en mitad de tu calle? Te leo en comentarios.", ["muro", "calle?", "comentarios."], card=title("¿Te lo imaginas?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🧱 En este pueblo vivían 50 personas. Y tenía su propio Muro de Berlín.\n\n• Mödlareuth está partido por un arroyo. Tras la Segunda Guerra Mundial, una orilla quedó en Alemania del Oeste y la otra en la del Este\n• Primero hubo una valla y, desde 1966, un muro de hormigón de más de tres metros\n• En diciembre de 1989 se abrió un paso, y en junio de 1990 se derribó\n• Hoy sigue entre Baviera y Turingia: dos códigos postales, dos prefijos y dos colegios\n\n¿Te lo imaginas en tu calle? 👇\n\nFuentes: deutschland.de, La República, Wikipedia. Caricaturas y animaciones: G24.\n#alemania #murodeberlin #fronteras #historia #g24",
}
