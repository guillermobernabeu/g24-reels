# «El hipo de Churchill»
# Fuentes (26-12-2026, por el buscador): History News Network (Warren Dockter), VinePair, Wikipedia
#  frontera Jordania-Arabia Saudí; leyenda: hipo tras una comida con alcohol, 1921; en la conferencia de El Cairo no se trató esa frontera; tratado de Hadda, 1925, con Ibn Saud; en 1965 se retocó
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

PIC = [37.0, 31.5]
W, I, D = "winston_churchill", "ibn_saud", "embajador_dk"
GUION = {
    "name": "extra_hipo",
    "cover_text": ["JORDANIA Y ARABIA SAUDÍ", "LA FRONTERA", "Y EL HIPO DE CHURCHILL"],
    "cover_cast": [{"who": W, "x": 540, "gest": "duda"}],
    "hook": {"cam": [39, 29, 1700], "drift": [0, 0, 1.12], "countries": ["jo", "sa"], "pins": [pin(PIC, "EL PICO", 0.3)],
             "media": [sc("raya84", "Un pico muy raro")],
             "lines": [L("¿Ves ese pico en la frontera? Dicen que Churchill la dibujó con hipo.", ["pico", "frontera?", "Churchill", "hipo."])]},
    "stories": [
        story("ley", "Jordania", [39, 29, 2000], ["jo", "sa"], [pin(PIC, "EL PICO")],
              [sc("atril", "Winston Churchill", who=W, fondo="gb")],
              [L("La leyenda es que había comido bien, y bebido mejor. Le dio el hipo con la pluma en la mano, y así se quedó.", ["leyenda", "comido", "bebido", "hipo", "pluma"], card=title("Eso cuenta la leyenda", "Fuente: VinePair", "EL HIPO DE WINSTON"))]),
        story("ver", "Arabia Saudí", [39, 29, 2000], ["jo", "sa"], [pin(PIC, "EL PICO")],
              [sc("pergamino", "Tratado de Hadda", titulo="AÑO 1925", sub="Seis líneas rectas", flags=["gb", "sa"], sello="FIRMADO", sello_t=2.2), sc("duo", "Los que negociaron", at("ver2"), a=D, b=I, na="Londres", nb="Ibn Saud")],
              [L("Pero es mentira. Esa raya se firmó en mil novecientos veinticinco, y Churchill ni estaba.", ["mentira.", "1925,", "Churchill"], "Pero es mentira. Esa raya se firmó en 1925, y Churchill ni estaba.", card=title("La verdad", "Fuente: History News Network", "TRATADO DE HADDA")),
               L("Los ingleses negociaron con el rey de los saudíes, y el pico salió de repartirse un oasis.", ["ingleses", "rey", "saudíes,", "oasis."])]),
        story("hoy", "Arabia Saudí", [39, 29, 2000], ["jo", "sa"], [pin(PIC, "EL PICO")],
              [sc("raya84", "Cien años después", text="Ahí sigue")],
              [L("La retocaron en mil novecientos sesenta y cinco. Pero el pico sigue en todos los mapas.", ["1965.", "pico", "mapas."], "La retocaron en 1965. Pero el pico sigue en todos los mapas.", card=title("Sigue en los mapas", "Fuente: Wikipedia", "HOY"))]),
        story("q", "Jordania", [39, 29, 1700], ["jo", "sa"], [pin(PIC, "EL PICO")],
              [sc("raya84", "¿Tú qué historia prefieres?")],
              [L("¿Con cuál te quedas, con el hipo o con la verdad? Te leo en comentarios.", ["hipo", "verdad?", "comentarios."], card=title("¿El hipo o la verdad?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🗺️ ¿Ves ese pico en la frontera? Dicen que Churchill la dibujó con hipo.\n\n• Es la frontera entre Jordania y Arabia Saudí\n• La leyenda habla de una comida con mucho alcohol y un hipo con la pluma en la mano\n• Pero en la conferencia de El Cairo de 1921 no se trató esa frontera\n• La línea viene del tratado de Hadda, de 1925, entre los británicos e Ibn Saud\n• En 1965 los dos países la retocaron\n\n¿El hipo o la verdad? 👇\n\nFuentes: History News Network, VinePair, Wikipedia. Caricaturas y animaciones: G24.\n#churchill #jordania #arabiasaudi #fronteras #g24",
}
