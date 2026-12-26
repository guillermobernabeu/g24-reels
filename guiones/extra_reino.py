# «Veintiocho años de reino sin rey»: la Ley de Sucesión, 1947
# Fuentes (26-12-2026, por el buscador): texto de la ley (Wikisource), Wikipedia (Nohlen y Stöver)
#  «se declara constituido en Reino» (art. 1); referéndum 6-7-1947, 95 % sí (votos válidos), 89 % participación; Franco, jefe del Estado de por vida y elige sucesor
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MA = [-3.7, 40.42]
F = "franco_1940"
GUION = {
    "name": "extra_reino",
    "cover_text": ["ESPAÑA, 1947", "UN REINO", "SIN REY"],
    "cover_cast": [{"who": F, "x": 540, "gest": "quieto"}],
    "hook": {"cam": [-3.7, 40, 2100], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MA, "MADRID", 0.3)],
             "media": [sc("trono103", "El trono vacío", anos=28)],
             "lines": [L("España fue un reino durante veintiocho años sin tener rey.", ["reino", "28", "años", "sin", "rey."], "España fue un reino durante 28 años sin tener rey.")]},
    "stories": [
        story("ley", "Madrid", [-3.7, 40, 2300], ["es"], [pin(MA, "MADRID")],
              [sc("atril", "Franco, 1947", who=F, fondo="liso"), sc("lista", "Lo que decía la ley", at("ley2"), who=F, titulo="LA LEY", filas=[["España, reino", .3], ["Franco, jefe", 1.1], ["De por vida", 1.9], ["Elige sucesor", 3.0]])],
              [L("En mil novecientos cuarenta y siete, una ley de Franco dijo que España era un reino.", ["1947,", "Franco", "reino."], "En 1947, una ley de Franco dijo que España era un reino.", card=title("Reino, pero sin rey", "Fuente: Ley de Sucesión", "AÑO 1947")),
               L("Pero mandaba él, de por vida. Y él elegiría al siguiente rey.", ["mandaba", "vida.", "elegiría", "rey."])]),
        story("vot", "España", [-3.7, 40, 2300], ["es"], [pin(MA, "MADRID")],
              [sc("periodico", "El referéndum", titulo="GANA EL SÍ", sello="95 %", sello_t=1.4, tachar=0)],
              [L("Lo llevaron a votación. Salió que sí con el noventa y cinco por ciento. Eso sí, era una dictadura.", ["votación.", "95%.", "dictadura."], "Lo llevaron a votación. Salió que sí con el 95%. Eso sí, era una dictadura.", card=title("Un referéndum en dictadura", "Fuente: Wikipedia", "6 DE JULIO DE 1947"))]),
        story("fin", "Madrid", [-3.7, 40, 2300], ["es"], [pin(MA, "MADRID")],
              [sc("linea78", "La espera", hitos=[["1947", "España,|un reino", .3], ["1969", "Franco elige|a Juan Carlos", 1.0], ["1975", "Ya hay|rey", 2.6]], marca=2)],
              [L("El trono estuvo vacío hasta mil novecientos setenta y cinco, cuando murió Franco.", ["trono", "vacío", "1975,", "Franco."], "El trono estuvo vacío hasta 1975, cuando murió Franco.", card=title("El rey llegó en 1975", "Fuente: Wikipedia", "28 AÑOS DESPUÉS"))]),
        story("q", "España", [-3.7, 40, 2100], ["es"], [pin(MA, "MADRID")],
              [sc("trono103", "¿Lo sabías?")],
              [L("¿Sabías que fuimos un reino sin rey? Te leo en comentarios.", ["reino", "rey?", "comentarios."], card=title("¿Lo sabías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "👑 España fue un reino durante 28 años sin tener rey.\n\n• La Ley de Sucesión de 1947 declaró a España «constituida en Reino»\n• Franco seguía como jefe del Estado de por vida y se guardaba el derecho a proponer al sucesor\n• Se votó el 6 de julio de 1947: según los datos oficiales ganó el sí con el 95 % de los votos válidos, en plena dictadura\n• No hubo rey hasta noviembre de 1975\n\n¿Lo sabías? 👇\n\nFuentes: texto de la Ley de Sucesión, Wikipedia. Caricaturas y animaciones: G24.\n#franco #monarquia #historiadeespaña #curiosidades #g24",
}
