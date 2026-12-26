# «La guerra de España echó al Prado de Madrid. Y volvió cuando empezaba otra»
# Fuentes (26-12-2026, por el buscador): Universidad de Berna (BHHD), Universidad de Valladolid (UVaDOC), Artigrama (Zaragoza), vscw.ca
#  1936 a Valencia; 71 camiones cruzan a Francia (4-9 feb 1939); Ginebra 14-feb; exposición 1-jun a 31-ago-1939; vuelta a Madrid 9-sep-1939
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MA, VA, GI, BE = [-3.69, 40.41], [-0.376, 39.47], [6.14, 46.2], [0.42, 40.42]
C = "celador_pr"
GUION = {
    "name": "extra_ginebra39",
    "cover_text": ["1936-1939", "EL PRADO HUYÓ", "EN CAMIÓN"],
    "cover_cast": [{"who": C, "x": 540, "gest": "explica"}],
    "hook": {"cam": [0, 42, 1900], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MA, "MADRID", 0.3)],
             "media": [sc("camion91", "Un museo en la carretera")],
             "lines": [L("Los cuadros del Prado huyeron de una guerra. Y volvieron cuando empezaba otra.", ["Prado", "guerra.", "volvieron", "otra."])]},
    "stories": [
        story("sale", "España", [-1.5, 40.8, 2500], ["es"], [pin(MA, "MADRID"), pin(BE, "BENICARLÓ", 1.4)],
              [sc("camion91", "De Madrid a Valencia", text="Año 1936"), sc("camion91", "En Benicarló", at("sale2"), balcon=1.4, text="Un Goya, roto")],
              [L("En mil novecientos treinta y seis caían bombas en Madrid, y se los llevaron en camión a Valencia.", ["bombas", "Madrid,", "camión", "Valencia."], "En 1936 caían bombas en Madrid, y se los llevaron en camión a Valencia.", card=title("Cuadros en camión", "Fuente: Universidad de Valladolid", "AÑO 1936")),
               L("Por el camino, un balcón de Benicarló rompió un Goya.", ["balcón", "Benicarló", "Goya."])]),
        story("gin", "Ginebra", [4, 44, 2000], ["es", "ch"], [pin(GI, "GINEBRA")],
              [sc("sala91", "Los cuadros, en Suiza", text="Verano de 1939")],
              [L("En febrero de mil novecientos treinta y nueve cruzaron a Francia en setenta y un camiones. Y de allí, en tren a Suiza.", ["1939", "Francia", "71", "tren", "Suiza."], "En febrero de 1939 cruzaron a Francia en 71 camiones. Y de allí, en tren a Suiza.", card=title("Setenta y un camiones", "Fuente: Universidad de Berna", "FEBRERO DE 1939"))]),
        story("cie", "Ginebra", [6, 46, 2000], ["ch"], [pin(GI, "GINEBRA")],
              [sc("sala91", "La exposición", cierra=1.8, fecha="31 de agosto|de 1939"), sc("linea78", "Por los pelos", at("cie2"), hitos=[["31", "Cierra la|exposición", .2], ["1", "Empieza la|guerra mundial", .9], ["9", "Llegan|a Madrid", 2.6]], marca=1)],
              [L("Ginebra los expuso ese verano. Cerraron el treinta y uno de agosto.", ["Ginebra", "verano.", "31", "agosto."], "Ginebra los expuso ese verano. Cerraron el 31 de agosto.", card=title("Al día siguiente, la guerra", "Fuente: Artigrama", "VERANO DE 1939")),
               L("Al día siguiente empezó la Segunda Guerra Mundial. Y los cuadros volvieron en tren, cruzando Francia en guerra.", ["Segunda", "Guerra", "Mundial.", "tren,", "Francia"])]),
        story("q", "España", [-3, 40.5, 2200], ["es"], [pin(MA, "MADRID")],
              [sc("sala91", "¿Lo sabías?")],
              [L("¿Qué cuadro salvarías tú primero? Te leo en comentarios.", ["cuadro", "primero?", "comentarios."], card=title("¿Cuál salvarías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🖼️ Los cuadros del Prado huyeron de una guerra. Y volvieron cuando empezaba otra.\n\n• En 1936 salieron de Madrid hacia Valencia. En Benicarló, un balcón dañó un Goya\n• En febrero de 1939, 71 camiones cruzaron a Francia y un tren los llevó a Ginebra\n• La exposición cerró el 31 de agosto de 1939. Al día siguiente empezó la Segunda Guerra Mundial\n• Volvieron a Madrid en tren en septiembre\n\n¿Qué cuadro salvarías tú primero? 👇\n\nFuentes: Universidad de Berna, Universidad de Valladolid, Artigrama. Caricaturas y animaciones: G24.\n#museodelprado #goya #historiadeespaña #guerracivil #g24",
}
