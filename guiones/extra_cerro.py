# «El día que fusilaron a una estatua»
# Fuentes (26-12-2026, por el buscador): ACI Prensa, Diócesis de Getafe, Wikipedia
#  Sagrado Corazón del Cerro de los Ángeles (Getafe): inaugurado en 1919 con Alfonso XIII; milicianos lo «fusilan» el 28-7-1936 y lo dinamitan el 7-8-1936; nuevo monumento desde 1944, abierto en 1965; las ruinas siguen enfrente
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

CER = [-3.68, 40.31]
F, M = "franco_1940", "monja"
GUION = {
    "name": "extra_cerro",
    "cover_text": ["GETAFE, MADRID, 1936", "FUSILARON", "A UNA ESTATUA"],
    "cover_cast": [{"who": M, "x": 540, "gest": "duda"}],
    "hook": {"cam": [-3.7, 40, 2000], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(CER, "GETAFE", 0.3)],
             "media": [sc("cerro81", "Cerro de los Ángeles", modo="balas")],
             "lines": [L("En la Guerra Civil hubo un pelotón que fusiló a una estatua. Y le hicieron la foto.", ["Guerra", "Civil", "fusiló", "estatua.", "foto."])]},
    "stories": [
        story("que", "España", [-3.7, 40, 2900], ["es"], [pin(CER, "CERRO DE LOS ÁNGELES")],
              [sc("cerro81", "Inaugurado en 1919", text="El centro de España")],
              [L("Era el Cristo del Cerro de los Ángeles, al lado de Madrid. Lo había inaugurado el rey.", ["Cristo", "Cerro", "Ángeles,", "rey."], card=title("El Cristo de Getafe", "Fuente: Wikipedia", "1919"))]),
        story("gue", "España", [-3.7, 40, 2900], ["es"], [pin(CER, "CERRO DE LOS ÁNGELES")],
              [sc("cerro81", "28 de julio de 1936", modo="balas"), sc("cerro81", "7 de agosto de 1936", at("gue2"), modo="ruinas", text="Dinamitado")],
              [L("En julio de mil novecientos treinta y seis, unos milicianos le dispararon como a un preso.", ["julio", "1936,", "milicianos", "dispararon"], "En julio de 1936, unos milicianos le dispararon como a un preso.", card=title("Un fusilamiento de piedra", "Fuente: ACI Prensa", "JULIO DE 1936")),
               L("Y diez días después lo volaron con dinamita.", ["diez", "días", "dinamita."])]),
        story("fra", "España", [-3.7, 40, 2900], ["es"], [pin(CER, "CERRO DE LOS ÁNGELES")],
              [sc("atril", "Franco", who=F, fondo="liso"), sc("cerro81", "El de ahora", at("fra2"), modo="nuevo", text="Más grande")],
              [L("Franco mandó hacer otro, más grande.", ["Franco", "otro,", "grande."], card=title("Uno nuevo, y las ruinas", "Fuente: Diócesis de Getafe", "1944 – 1965")),
               L("Y las ruinas del primero siguen allí, justo enfrente.", ["ruinas", "primero", "enfrente."])]),
        story("q", "España", [-3.7, 40, 2200], ["es"], [pin(CER, "GETAFE")],
              [sc("cerro81", "¿Has subido?", modo="nuevo")],
              [L("¿Has subido alguna vez? Te leo en comentarios.", ["subido", "vez?", "comentarios."], card=title("¿Has subido?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "📸 En la Guerra Civil hubo un pelotón que fusiló a una estatua. Y le hicieron la foto.\n\n• Era el Sagrado Corazón del Cerro de los Ángeles, en Getafe, inaugurado en 1919\n• El 28 de julio de 1936 unos milicianos le dispararon como en un fusilamiento\n• El 7 de agosto lo dinamitaron\n• En 1944 se empezó otro más grande, que se abrió en 1965\n• Los restos del primero siguen enfrente\n\n¿Has subido alguna vez? 👇\n\nFuentes: ACI Prensa, Diócesis de Getafe, Wikipedia. Caricaturas y animaciones: G24.\n#getafe #madrid #guerracivil #historiadeespaña #g24",
}
