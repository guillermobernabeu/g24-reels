# «Un columpio que va de un país a otro»: Valga (Estonia) y Valka (Letonia)
# Fuentes (26-12-2026, por el buscador): Visit Estonia, ERR News, Visit South Estonia, Wikipedia
#  1-jul-1920: el coronel británico Tallents parte la ciudad por un arroyo; Schengen 21-dic-2007; plaza común y columpio en el puente
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

VG = [26.05, 57.777]
C = "coronel_uk"
GUION = {
    "name": "extra_valga",
    "cover_text": ["ESTONIA Y LETONIA", "UN COLUMPIO", "ENTRE DOS PAÍSES"],
    "cover_cast": [{"who": C, "x": 540, "gest": "duda"}],
    "hook": {"cam": [25, 57.5, 2300], "drift": [0, 0, 1.12], "countries": ["ee", "lv"], "pins": [pin(VG, "VALGA Y VALKA", 0.3)],
             "media": [sc("columpio91", "Un columpio, dos países", a="ee", b="lv", na="Estonia", nb="Letonia")],
             "lines": [L("Este columpio te lleva de un país a otro. Y vuelta.", ["columpio", "país", "otro.", "vuelta."])]},
    "stories": [
        story("que", "Valga y Valka", [25, 57.7, 2500], ["ee", "lv"], [pin(VG, "VALGA Y VALKA")],
              [sc("lista", "Una ciudad, dos nombres", who=C, titulo="UNA CIUDAD", filas=[["Valga: Estonia", 1.4], ["Valka: Letonia", 2.6]])],
              [L("Está en una ciudad partida en dos. Un lado es Valga, Estonia. El otro es Valka, Letonia.", ["partida", "Valga,", "Estonia.", "Valka,", "Letonia."], card=title("Una letra de diferencia", "Fuente: Visit Estonia", "FRONTERA BÁLTICA"))]),
        story("uk", "Valga y Valka", [25, 57.7, 2500], ["ee", "lv"], [pin(VG, "VALGA Y VALKA")],
              [sc("atril", "El coronel británico", who=C, fondo="liso"), sc("columpio91", "La frontera es el arroyo", at("uk2"), a="ee", b="lv", na="Estonia", nb="Letonia", text="Un arroyo")],
              [L("En mil novecientos veinte la querían los dos países, y no había manera. Así que llamaron a un coronel británico.", ["1920", "dos", "países,", "coronel", "británico."], "En 1920 la querían los dos países, y no había manera. Así que llamaron a un coronel británico.", card=title("Lo decidió un inglés", "Fuente: ERR News", "JULIO DE 1920")),
               L("Y él la partió por un arroyo.", ["partió", "arroyo."])]),
        story("hoy", "Valga y Valka", [25, 57.7, 2500], ["ee", "lv"], [pin(VG, "VALGA Y VALKA")],
              [sc("columpio91", "Sin aduana desde 2007", a="ee", b="lv", na="Estonia", nb="Letonia", text="Desde 2007, sin controles")],
              [L("Durante años hubo aduana en medio de la ciudad. En dos mil siete la quitaron. Y encima del arroyo pusieron un columpio.", ["aduana", "2007", "quitaron.", "columpio."], "Durante años hubo aduana en medio de la ciudad. En 2007 la quitaron. Y encima del arroyo pusieron un columpio.", card=title("Adiós a la aduana", "Fuente: Visit Estonia", "DICIEMBRE DE 2007"))]),
        story("q", "Valga y Valka", [25, 57.5, 2200], ["ee", "lv"], [pin(VG, "VALGA Y VALKA")],
              [sc("columpio91", "¿Te subirías?", a="ee", b="lv", na="Estonia", nb="Letonia")],
              [L("¿Qué frontera necesita un columpio? Te leo en comentarios.", ["frontera", "columpio?", "comentarios."], card=title("¿Dónde pondrías otro?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🛝 Este columpio te lleva de un país a otro. Y vuelta.\n\n• Valga (Estonia) y Valka (Letonia) eran una sola ciudad\n• En julio de 1920 un coronel británico, Stephen Tallents, la partió por un arroyo\n• En diciembre de 2007 desaparecieron los controles de frontera\n• Hoy comparten plaza, y en el puente hay un columpio\n\n¿Qué frontera necesita un columpio? 👇\n\nFuentes: Visit Estonia, ERR News, Wikipedia. Caricaturas y animaciones: G24.\n#estonia #letonia #fronteras #curiosidades #g24",
}
