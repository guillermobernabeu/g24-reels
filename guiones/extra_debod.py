# «Por qué hay un templo egipcio en Madrid»: Debod
# Fuentes (25-12-2026, por el buscador): spain.info, IFEMA, Kiddle, qué.es, Barceló
#  presa de Asuán; llamada de la UNESCO; cuatro países recibieron un templo; donado en 1968; barco Benisa, junio de 1970, a Valencia; abierto el 20-7-1972
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD, ASU, VLC = [-3.7, 40.42], [32.9, 24.09], [-0.38, 39.47]
F, V = "franco_mayor", "conductora"
GUION = {
    "name": "extra_debod",
    "cover_text": ["MADRID", "UN TEMPLO EGIPCIO", "¿QUÉ HACE AQUÍ?"],
    "cover_cast": [{"who": V, "x": 540, "gest": "brazos"}],
    "hook": {"cam": [-3.7, 39.6, 2400], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "MADRID", 0.3)],
             "media": [sc("debod", "Templo de Debod, Madrid")],
             "lines": [L("En Madrid hay un templo egipcio de verdad. Y llegó en la época de Franco.", ["Madrid", "templo", "egipcio", "Franco."])]},
    "stories": [
        story("pre", "Egipto", [30, 24, 1700], ["eg"], [pin(ASU, "ASUÁN")],
              [sc("debod", "Egipto, años sesenta", egipto=True, agua=True)],
              [L("Egipto estaba haciendo una presa enorme. El agua iba a tapar un montón de templos.", ["Egipto", "presa", "agua", "templos."], card=title("La presa de Asuán", "Fuente: spain.info", "AÑOS 60"))]),
        story("ayu", "Egipto", [14, 30, 950], ["eg", "es"], [pin(ASU, "ASUÁN"), pin(MAD, "MADRID", .5)],
              [sc("pergamino", "La llamada de la UNESCO", titulo="¡AYUDA!", sub="Hay que salvar los templos", flags=["eg", "es"], sellos=[{"text": "ESPAÑA VA", "t": 2.2}]), sc("atril", "El regalo, en 1968", at("ayu2"), who=F)],
              [L("Pidieron ayuda a todo el mundo, y España mandó arqueólogos y dinero.", ["ayuda", "mundo,", "España", "dinero."], card=title("España echa una mano", "Fuente: qué.es", "LA UNESCO")),
               L("Como gracias, en mil novecientos sesenta y ocho, Egipto le regaló un templo entero.", ["1968,", "Egipto", "regaló", "templo"], "Como gracias, en 1968, Egipto le regaló un templo entero.")]),
        story("via", "Mediterráneo", [14, 32, 1100], ["eg", "es"], [pin(ASU, "ASUÁN"), pin(VLC, "VALENCIA", .5)],
              [sc("cajas", "Junio de 1970", text="Rumbo a Valencia")],
              [L("Lo desmontaron piedra a piedra, y vino en barco hasta Valencia. Y luego en camión a Madrid.", ["piedra,", "barco", "Valencia.", "Madrid."], card=title("Piedra a piedra", "Fuente: Kiddle", "JUNIO 1970"))]),
        story("abr", "Madrid", [-3.7, 39.4, 3200], ["es"], [pin(MAD, "MADRID")],
              [sc("debod", "Madrid, 1972", text="20 de julio de 1972")],
              [L("Tardaron dos años en montarlo, como un puzle. Tiene más de dos mil años.", ["2", "años", "puzle.", "2.000"], "Tardaron 2 años en montarlo, como un puzle. Tiene más de 2.000 años.", card=title("Un puzle de 2.000 años", "Fuentes: qué.es · IFEMA", "20 JUL 1972"))]),
        story("q", "Madrid", [-3.7, 39.6, 2400], ["es"], [pin(MAD, "MADRID")],
              [sc("debod", "¿Has estado?")],
              [L("¿Has estado allí? Te leo en comentarios.", ["estado", "allí?", "comentarios."], card=title("¿Has estado?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🏛️ En Madrid hay un templo egipcio de verdad. Y llegó en la época de Franco.\n\n• Egipto construía la presa de Asuán, y el agua iba a cubrir muchos templos\n• España ayudó a salvarlos, y en 1968 Egipto le regaló el de Debod\n• Viajó desmontado, en barco hasta Valencia, en junio de 1970\n• Abrió al público en Madrid el 20 de julio de 1972\n\n¿Has estado allí? 👇\n\nFuentes: spain.info, IFEMA, qué.es, Kiddle. Caricaturas y animaciones: G24.\n#debod #madrid #egipto #historia #g24",
}
