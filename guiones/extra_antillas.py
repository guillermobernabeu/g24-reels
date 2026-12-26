# «Las islas que Dinamarca vendió a Estados Unidos»: las Antillas Danesas, 1917
# Fuentes (26-12-2026, por el buscador): nordics.info (Universidad de Aarhus), Wikipedia (Treaty of the Danish West Indies), Yahoo News/The Conversation
#  25 millones de dólares en oro; tratado 4-8-1916; referéndum danés 14-12-1916; entrega 31-3-1917; Lansing insinuó una ocupación; declaración sobre Groenlandia
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

VI, CO, NU = [-64.8, 18.0], [12.57, 55.68], [-51.7, 64.2]
R = "robert_lansing"
GUION = {
    "name": "extra_antillas",
    "cover_text": ["CARIBE, 1917", "DINAMARCA VENDIÓ", "TRES ISLAS"],
    "cover_cast": [{"who": R, "x": 540, "gest": "explica"}],
    "hook": {"cam": [-66, 14, 1500], "drift": [0, 0, 1.12], "countries": ["vi"], "pins": [pin(VI, "ISLAS VÍRGENES", 0.3)],
             "media": [sc("venta103", "Tres islas del Caribe")],
             "lines": [L("Dinamarca ya le vendió tres islas a Estados Unidos. Y Groenlandia estaba en el trato.", ["Dinamarca", "vendió", "tres", "islas", "Groenlandia"])]},
    "stories": [
        story("que", "Caribe", [-66, 14, 1500], ["vi"], [pin(VI, "ISLAS VÍRGENES")],
              [sc("venta103", "La venta de 1917", text="25 millones de dólares")],
              [L("Eran suyas, en el Caribe, al lado de Puerto Rico. Las vendió por veinticinco millones de dólares en oro.", ["Caribe,", "Puerto", "Rico.", "25", "millones", "oro."], "Eran suyas, en el Caribe, al lado de Puerto Rico. Las vendió por 25 millones de dólares en oro.", card=title("Tres islas danesas", "Fuente: nordics.info", "31 DE MARZO DE 1917"))]),
        story("mie", "Washington", [-72, 27, 1250], ["us"], [pin([-77.04, 38.9], "WASHINGTON")],
              [sc("atril", "Robert Lansing", who=R, fondo="us")],
              [L("Estados Unidos temía que las cogiera Alemania. Y su ministro dejó caer que, sin venta, podían ocuparlas.", ["Alemania.", "ministro", "venta,", "ocuparlas."], card=title("O me las vendes...", "Fuente: Wikipedia", "PRIMERA GUERRA MUNDIAL"))]),
        story("gro", "Groenlandia", [-28, 58, 1100], ["gl", "dk"], [pin(NU, "NUUK"), pin(CO, "COPENHAGUE")],
              [sc("periodico", "Un papel firmado", titulo="GROENLANDIA", sello="SIN OBJECIÓN", sello_t=1.6, tachar=0)],
              [L("Dinamarca pidió algo a cambio: que aceptaran que toda Groenlandia era danesa. Y Estados Unidos firmó.", ["Dinamarca", "cambio:", "Groenlandia", "danesa.", "firmó."], card=title("Lo que firmó Estados Unidos", "Fuente: nordics.info", "DECLARACIÓN DE 1916"))]),
        story("q", "Caribe", [-66, 14, 1500], ["vi"], [pin(VI, "ISLAS VÍRGENES")],
              [sc("venta103", "Hoy, Islas Vírgenes")],
              [L("Hoy son las Islas Vírgenes de Estados Unidos. ¿Lo sabías? Te leo en comentarios.", ["Islas", "Vírgenes", "sabías?", "comentarios."], card=title("¿Lo sabías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🏝️ Dinamarca ya le vendió tres islas a Estados Unidos. Y Groenlandia estaba en el trato.\n\n• Las Antillas Danesas pasaron a Estados Unidos el 31 de marzo de 1917 por 25 millones de dólares en oro. Hoy son las Islas Vírgenes de EE. UU.\n• Washington temía que Alemania se hiciera con ellas\n• A cambio, el secretario de Estado Robert Lansing firmó que no se opondría a que Dinamarca extendiera su control a toda Groenlandia\n\n¿Lo sabías? 👇\n\nFuentes: nordics.info (Universidad de Aarhus), Wikipedia. Caricaturas y animaciones: G24.\n#groenlandia #dinamarca #estadosunidos #fronteras #g24",
}
