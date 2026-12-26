# «La guerra que ganaron las camionetas»: Chad contra Libia, 1987
# Fuentes (26-12-2026, por el buscador): Wikipedia (Toyota War, Battle of Aouzou), UCDP (Universidad de Uppsala), SOFREP
#  Libia ocupa el norte del Chad; 1987 Fada, Ouadi Doum; pick-ups Toyota Hilux y Land Cruiser; apoyo aéreo de Francia; alto el fuego 11-9-1987; La Haya da Aouzou al Chad, 3-2-1994 (16 a 1)
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

AO, YA = [17.42, 21.8], [15.05, 12.11]
G = "muamar_gadafi"
GUION = {
    "name": "extra_toyota",
    "cover_text": ["CHAD, 1987", "CAMIONETAS", "CONTRA TANQUES"],
    "cover_cast": [{"who": G, "x": 540, "gest": "duda"}],
    "hook": {"cam": [18, 19, 1300], "drift": [0, 0, 1.12], "countries": ["td", "ly"], "pins": [pin(AO, "AOUZOU", 0.3)],
             "media": [sc("toyota101", "Desierto del Sáhara")],
             "lines": [L("Un país pobre ganó una guerra a los tanques. Con camionetas Toyota.", ["pobre", "guerra", "tanques.", "Toyota."])]},
    "stories": [
        story("que", "Chad", [18, 21, 1300], ["td", "ly"], [pin(AO, "AOUZOU"), pin(YA, "YAMENA")],
              [sc("atril", "Muamar el Gadafi", who=G, fondo="liso")],
              [L("Libia, el país de Gadafi, había ocupado el norte del Chad. Tenía tanques y aviones.", ["Libia,", "Gadafi,", "Chad.", "tanques", "aviones."], card=title("Libia contra Chad", "Fuente: UCDP, Uppsala", "AÑOS OCHENTA"))]),
        story("toy", "Chad", [18, 19, 1400], ["td", "ly"], [pin(AO, "AOUZOU")],
              [sc("toyota101", "La guerra de los Toyota", text="Año 1987")],
              [L("En mil novecientos ochenta y siete, los chadianos montaron armas en camionetas. Iban tan rápido que los tanques no les acertaban.", ["1987,", "armas", "camionetas.", "rápido", "tanques"], "En 1987, los chadianos montaron armas en camionetas. Iban tan rápido que los tanques no les acertaban.", card=title("La guerra de los Toyota", "Fuente: Wikipedia", "AÑO 1987"))]),
        story("fin", "Chad", [18, 19, 1400], ["td"], [pin(AO, "AOUZOU")],
              [sc("linea78", "Cómo acabó", hitos=[["1987", "Alto|el fuego", 1.2], ["1994", "La franja,|para Chad", 3.4]], marca=1)],
              [L("Francia les ayudó desde el aire, y Libia acabó cediendo. En mil novecientos noventa y cuatro, La Haya le dio la razón al Chad.", ["Francia", "aire,", "1994,", "Haya", "Chad."], "Francia les ayudó desde el aire, y Libia acabó cediendo. En 1994, La Haya le dio la razón al Chad.", card=title("Los jueces, con Chad", "Fuente: UCDP, Uppsala", "FEBRERO DE 1994"))]),
        story("q", "Chad", [18, 19, 1300], ["td", "ly"], [pin(AO, "AOUZOU")],
              [sc("toyota101", "¿Lo sabías?")],
              [L("¿Conocías la guerra de los Toyota? Te leo en comentarios.", ["guerra", "Toyota?", "comentarios."], card=title("¿La conocías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🛻 Un país pobre ganó una guerra a los tanques. Con camionetas Toyota.\n\n• Libia, gobernada por Gadafi, ocupaba el norte del Chad desde los años setenta y ochenta\n• En 1987 el ejército chadiano usó pick-ups armadas, mucho más ágiles que los blindados libios\n• Contó con apoyo aéreo de Francia. Por eso se la llama «la guerra de los Toyota»\n• En 1994, el tribunal de La Haya decidió que la franja de Aouzou era del Chad\n\n¿La conocías? 👇\n\nFuentes: UCDP (Universidad de Uppsala), Wikipedia, SOFREP. Caricaturas y animaciones: G24.\n#chad #libia #africa #historia #g24",
}
