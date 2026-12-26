# «Los cuatro millones de kilos de aceite que desaparecieron»
# Fuentes (26-12-2026, por el buscador): Wikipedia/Kiddle (Caso Reace), ABC en el archivo Linz (Fundación Juan March), hemeroteca
#  marzo de 1972; Reace, Guixar (Vigo) y Redondela; más de 4 millones de kilos de aceite de la Comisaría de Abastecimientos; Nicolás Franco, hermano del dictador, en el consejo; no fue a declarar, alegando enfermedad, y no fue procesado; juicio en Pontevedra, octubre de 1974
#  no se mencionan las muertes que rodean el caso (sin datos firmes)
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

RED, PON = [-8.61, 42.28], [-8.65, 42.43]
N, F = "nicolas_franco", "franco_mayor"
GUION = {
    "name": "extra_redondela",
    "cover_text": ["GALICIA, 1972", "4 MILLONES DE KILOS", "DE ACEITE, DESAPARECIDOS"],
    "cover_cast": [{"who": N, "x": 540, "gest": "duda"}],
    "hook": {"cam": [-5.5, 41, 2400], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(RED, "REDONDELA", 0.3)],
             "media": [sc("tanque", "Galicia, marzo de 1972", vacio=1)],
             "lines": [L("Con Franco desaparecieron cuatro millones de kilos de aceite. Y eran del Estado.", ["Franco", "cuatro", "millones", "kilos", "aceite.", "Estado."], "Con Franco desaparecieron 4 millones de kilos de aceite. Y eran del Estado.")]},
    "stories": [
        story("dep", "España", [-5.5, 41, 3000], ["es"], [pin(RED, "REDONDELA")],
              [sc("tanque", "La empresa Reace"), sc("tanque", "Al abrir los depósitos", at("dep2"), vacio=1, text="¿Y el aceite?")],
              [L("Una empresa gallega se lo guardaba al Gobierno en sus depósitos.", ["empresa", "gallega", "Gobierno", "depósitos."], card=title("El aceite del Estado", "Fuente: Wikipedia", "CASO REACE")),
               L("Un día miraron dentro, y no estaba.", ["miraron", "dentro,", "estaba."])]),
        story("her", "España", [-5.5, 41, 3000], ["es"], [pin(RED, "REDONDELA")],
              [sc("tanque", "Nicolás Franco", who=N, text="Consejero de Reace"), sc("duo", "Los hermanos Franco", at("her2"), a=N, b=F, na="Nicolás", nb="Francisco")],
              [L("Y resulta que en el consejo de esa empresa estaba Nicolás Franco.", ["consejo", "empresa", "Nicolás", "Franco."], card=title("Un apellido conocido", "Fuente: Wikipedia", "EL CONSEJO")),
               L("El hermano del dictador.", ["hermano", "dictador."])]),
        story("jui", "España", [-5.5, 41, 3000], ["es"], [pin(PON, "PONTEVEDRA")],
              [sc("periodico", "Octubre de 1974", titulo="EL JUICIO DEL ACEITE", sello="PONTEVEDRA", sello_t=1.6, tachar=False), sc("tanque", "El que faltó", at("jui2"), who=N, vacio=1)],
              [L("Hubo juicio en mil novecientos setenta y cuatro. Él dijo que estaba enfermo, y no fue a declarar.", ["juicio", "1974.", "enfermo,", "declarar."], "Hubo juicio en 1974. Él dijo que estaba enfermo, y no fue a declarar.", card=title("El que no fue", "Fuente: archivo Linz", "PONTEVEDRA, 1974")),
               L("A él no lo juzgaron. Y el caso se cerró lleno de dudas.", ["juzgaron.", "cerró", "dudas."])]),
        story("q", "España", [-3.7, 39.4, 2400], ["es"], [pin(RED, "REDONDELA")],
              [sc("tanque", "¿Dónde acabó?", vacio=1)],
              [L("¿Conocías este caso? Te leo en comentarios.", ["caso?", "comentarios."], card=title("¿Lo conocías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🫒 Con Franco desaparecieron 4 millones de kilos de aceite. Y eran del Estado.\n\n• En marzo de 1972 se descubrió que faltaban más de 4 millones de kilos de aceite de oliva de los depósitos de la empresa Reace, en Galicia. Es el «caso del aceite de Redondela»\n• En el consejo de administración estaba Nicolás Franco, hermano del dictador\n• El juicio fue en Pontevedra en octubre de 1974. Él alegó enfermedad y no declaró. No fue juzgado\n\n¿Lo conocías? 👇\n\nFuentes: Wikipedia, archivo de prensa Linz (Fundación Juan March). Caricaturas y animaciones: G24.\n#franco #redondela #galicia #historiadeespaña #g24",
}
