# «El submarino nazi que compró Franco»: del U-573 al S-01
# Fuentes (26-12-2026, por el buscador): uboat.net, Wikipedia, Los barcos de Eugenio
#  Llega a Cartagena el 2-5-1942, averiado por un avión británico; comprado el 2-8-1942 por 1,5 millones de marcos; en servicio en 1947 como G-7; S-01 desde 1961; baja el 2-5-1970, desguace
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

CA = [-0.98, 37.6]
F = "franco_1940"
GUION = {
    "name": "extra_submarino",
    "cover_text": ["CARTAGENA, 1942", "EL SUBMARINO NAZI", "QUE COMPRÓ FRANCO"],
    "cover_cast": [{"who": F, "x": 540, "gest": "quieto"}],
    "hook": {"cam": [-3, 39.5, 2100], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(CA, "CARTAGENA", 0.3)],
             "media": [sc("submarino105", "De alemán a español", cambia=True)],
             "lines": [L("Franco le compró a Hitler un submarino roto. Y España lo usó hasta mil novecientos setenta.", ["Franco", "Hitler", "submarino", "roto.", "1970."], "Franco le compró a Hitler un submarino roto. Y España lo usó hasta 1970.")]},
    "stories": [
        story("que", "Cartagena", [-3, 39.5, 2300], ["es"], [pin(CA, "CARTAGENA")],
              [sc("submarino105", "Mayo de 1942", text="Averiado")],
              [L("En mayo del cuarenta y dos, un submarino alemán llegó a Cartagena. Lo había reventado un avión inglés.", ["42,", "alemán", "Cartagena.", "avión"], "En mayo del 42, un submarino alemán llegó a Cartagena. Lo había reventado un avión inglés.", card=title("Llegó medio hundido", "Fuente: uboat.net", "SEGUNDA GUERRA MUNDIAL"))]),
        story("com", "Cartagena", [-3, 39.5, 2300], ["es"], [pin(CA, "CARTAGENA")],
              [sc("duo", "El trato", a=F, b="adolf_hitler", na="Franco", nb="Hitler"), sc("submarino105", "El arreglo", at("com2"), cambia=True, text="Cinco años de obras")],
              [L("Alemania no podía sacarlo de allí, y España se lo compró por un millón y medio de marcos.", ["Alemania", "España", "millón", "medio", "marcos."], card=title("Un millón y medio de marcos", "Fuente: uboat.net", "AGOSTO DE 1942")),
               L("Tardaron cinco años en arreglarlo.", ["cinco", "años"])]),
        story("fin", "Cartagena", [-3, 39.5, 2300], ["es"], [pin(CA, "CARTAGENA")],
              [sc("linea78", "Su otra vida", hitos=[["1947", "Vuelve|al mar", .3], ["1961", "Pasa a ser|el S-01", 1.0], ["1970", "Al|desguace", 2.4]], marca=2)],
              [L("Navegó veintitrés años con bandera española. Y en mil novecientos setenta acabó hecho chatarra.", ["23", "años", "española.", "1970", "chatarra."], "Navegó 23 años con bandera española. Y en 1970 acabó hecho chatarra.", card=title("Veintitrés años más", "Fuente: uboat.net", "DE 1947 A 1970"))]),
        story("q", "Cartagena", [-3, 39.5, 2100], ["es"], [pin(CA, "CARTAGENA")],
              [sc("submarino105", "¿Museo o chatarra?", cambia=True)],
              [L("¿Tú lo habrías puesto en un museo? Te leo en comentarios.", ["museo?", "comentarios."], card=title("¿Museo o chatarra?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🚢 Franco le compró a Hitler un submarino roto. Y España lo usó hasta 1970.\n\n• El U-573 llegó a Cartagena en mayo de 1942, dañado por un avión británico\n• España lo compró en agosto por 1,5 millones de marcos y tardó años en repararlo\n• Entró en servicio en 1947 como G-7 y desde 1961 fue el S-01\n• Se dio de baja en 1970 y se desguazó, aunque hubo intentos de conservarlo\n\n¿Museo o chatarra? 👇\n\nFuentes: uboat.net, Wikipedia. Caricaturas y animaciones: G24.\n#submarino #cartagena #franco #historiadeespaña #g24",
}
