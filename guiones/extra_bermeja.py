# «La isla que México perdió sin que nadie la tocara»: Bermeja
# Fuentes (25-12-2026, por el buscador): UNAM (informe de 2009, vía Lonely Planet y Banderas News), INEGI (vía El Cronista), Wikipedia
#  mapa de 1539 (Alonso de Santa Cruz); buscada en 1997 y 2009 (buque Justo Sierra, desde Tuxpan, 20-03-2009); importaba para repartir el petróleo del Hoyo de Dona; sin rastro
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

BER, YUC, TUX = [-91.37, 22.55], [-89.6, 20.97], [-97.4, 20.95]
O = "oceanografo_mx"
GUION = {
    "name": "extra_bermeja",
    "cover_text": ["GOLFO DE MÉXICO", "LA ISLA", "QUE DESAPARECIÓ"],
    "cover_cast": [{"who": O, "x": 540, "gest": "duda"}],
    "hook": {"cam": [-93, 20.5, 1700], "drift": [0, 0, 1.12], "countries": ["mx"], "pins": [pin(BER, "BERMEJA", 0.3)],
             "media": [sc("fantasma", "Isla Bermeja", borra=True)],
             "lines": [L("Esta isla salía en los mapas de México. Hasta que fueron a buscarla, y no estaba.", ["isla", "mapas", "México.", "estaba."])]},
    "stories": [
        story("map", "Golfo de México", [-92.5, 21, 2300], ["mx"], [pin(BER, "BERMEJA")],
              [sc("mapa_viejo", "Un mapa de hace 500 años", sub="Año 1539")],
              [L("Se llamaba Bermeja. Estaba dibujada desde mil quinientos treinta y nueve, cerca de Yucatán.", ["Bermeja.", "1539,", "Yucatán."], "Se llamaba Bermeja. Estaba dibujada desde 1539, cerca de Yucatán.", card=title("En los mapas desde 1539", "Fuente: Wikipedia", "1539"))]),
        story("pet", "Golfo de México", [-93, 23.5, 1900], ["mx", "us"], [pin(BER, "BERMEJA")],
              [sc("pergamino", "El reparto del mar", titulo="REPARTO DEL MAR", sub="Y de su petróleo", flags=["mx", "us"], sellos=[{"text": "¿DE QUIÉN?", "t": 2.4}]), sc("fantasma", "La búsqueda, 2009", at("pet2"), barco=True)],
              [L("Nadie se preocupó por ella, hasta que México y Estados Unidos se repartieron el petróleo de esa zona.", ["México", "Estados", "Unidos", "petróleo"], card=title("De repente, importaba", "Fuente: Banderas News", "EL PETRÓLEO")),
               L("Con una isla allí, a México le tocaba más mar. Así que en dos mil nueve mandaron un barco.", ["isla", "más", "mar.", "2009", "barco."], "Con una isla allí, a México le tocaba más mar. Así que en 2009 mandaron un barco.", card=title("Un barco para encontrarla", "Fuente: UNAM", "MARZO 2009"))]),
        story("nad", "Golfo de México", [-92.5, 21.5, 2300], ["mx"], [pin(BER, "BERMEJA")],
              [sc("fantasma", "Agua y nada más", who=O, borra=True, gest="duda"), sc("mapa_viejo", "¿Un error del mapa?", at("nad2"), quita=True)],
              [L("Y allí solo había agua. Ni isla, ni restos de una isla.", ["agua.", "isla."], card=title("Ni rastro de la isla", "Fuente: UNAM", "2009")),
               L("Hay quien dice que la hicieron desaparecer. Pero no hay pruebas. Lo más probable es un error muy antiguo.", ["desaparecer.", "pruebas.", "error", "antiguo."], card=title("Lo más probable: un error", "Fuente: INEGI, vía El Cronista", "SIN PRUEBAS"))]),
        story("q", "Golfo de México", [-93, 20.5, 1700], ["mx"], [pin(BER, "BERMEJA")],
              [sc("fantasma", "Isla Bermeja", borra=True)],
              [L("¿Tú qué crees, se hundió o nunca existió? Te leo en comentarios.", ["hundió", "existió?", "comentarios."], card=title("¿Se hundió o nunca existió?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🏝️ Esta isla salía en los mapas de México. Hasta que fueron a buscarla, y no estaba.\n\n• Bermeja aparece en mapas desde 1539, cerca de Yucatán\n• Empezó a importar cuando México y Estados Unidos se repartieron el petróleo de la zona\n• En 2009 la UNAM mandó un barco: allí solo había agua\n• No hay pruebas de que nadie la hiciera desaparecer. Lo más probable es un error de los mapas, aunque algún experto cree que estuvo en otro sitio\n\n¿Se hundió o nunca existió? 👇\n\nFuentes: UNAM, INEGI (vía El Cronista), Banderas News, Wikipedia. Caricaturas y animaciones: G24.\n#mexico #islabermeja #mapas #misterio #g24",
}
