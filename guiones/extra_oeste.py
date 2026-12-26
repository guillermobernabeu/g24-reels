# «Votaron irse de Australia y no les dejaron»: Australia Occidental, 1933-1935
# Fuentes (26-12-2026, por el buscador): Comisión Electoral de Australia Occidental, Parlamento de Australia (PEO), History Today, Wikipedia
#  8-4-1933: 66,23 % a favor de irse; ese mismo día ganó las elecciones el partido contrario; Londres dijo en 1935 que no podía tramitar la petición
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

PE, CA, LO = [115.86, -31.95], [149.13, -35.28], [-0.12, 51.5]
G = "granjero_au"
GUION = {
    "name": "extra_oeste",
    "cover_text": ["AUSTRALIA, 1933", "VOTARON IRSE", "Y AHÍ SIGUEN"],
    "cover_cast": [{"who": G, "x": 540, "gest": "brazos"}],
    "hook": {"cam": [130, -30, 1300], "drift": [0, 0, 1.12], "countries": ["au"], "pins": [pin(PE, "PERTH", 0.3)],
             "media": [sc("separa104", "Australia, partida")],
             "lines": [L("Un trozo enorme de Australia votó para irse del país. Ganó el sí, y no pasó nada.", ["Australia", "votó", "irse", "sí,", "nada."])]},
    "stories": [
        story("que", "Perth", [130, -30, 1350], ["au"], [pin(PE, "PERTH"), pin(CA, "CANBERRA")],
              [sc("lista", "Las quejas", who=G, titulo="EL OESTE", filas=[["Muy lejos", .5], ["Crisis de 1929", 2.2], ["Aranceles caros", 3.2]])],
              [L("Era Australia Occidental. Estaba muy lejos de la capital, y la crisis del veintinueve la había hundido.", ["Occidental.", "lejos", "capital,", "crisis", "29"], "Era Australia Occidental. Estaba muy lejos de la capital, y la crisis del 29 la había hundido.", card=title("Lejos de todo", "Fuente: History Today", "AÑOS TREINTA"))]),
        story("vot", "Perth", [130, -30, 1350], ["au"], [pin(PE, "PERTH")],
              [sc("separa104", "8 de abril de 1933", text="El 66 % dice que sí")],
              [L("En mil novecientos treinta y tres, dos de cada tres votaron irse. Pero el mismo día ganó las elecciones el partido que no quería.", ["1933,", "tres", "irse.", "elecciones", "no"], "En 1933, dos de cada tres votaron irse. Pero el mismo día ganó las elecciones el partido que no quería.", card=title("Dos votos en un día", "Fuente: Comisión Electoral de WA", "8 DE ABRIL DE 1933"))]),
        story("lon", "Londres", [8, 47, 2000], ["gb"], [pin(LO, "LONDRES")],
              [sc("periodico", "Londres, 1935", titulo="NO ES COSA NUESTRA", sello="DEVUELTO", sello_t=1.8, tachar=0)],
              [L("Aun así, mandaron la petición a Londres. Y Londres contestó que eso ya no le tocaba a él.", ["petición", "Londres.", "no"], card=title("Londres se lava las manos", "Fuente: Parlamento de Australia", "AÑO 1935"))]),
        story("q", "Australia", [130, -30, 1300], ["au"], [pin(PE, "PERTH")],
              [sc("separa104", "Y ahí siguen", vuelve=True)],
              [L("Y ahí siguen. ¿Lo sabías? Te leo en comentarios.", ["siguen.", "sabías?", "comentarios."], card=title("¿Lo sabías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🦘 Un trozo enorme de Australia votó para irse del país. Ganó el sí, y no pasó nada.\n\n• El 8 de abril de 1933, el 66 % de los votantes de Australia Occidental pidió la independencia\n• Ese mismo día ganó las elecciones el partido laborista, que estaba en contra\n• Llevaron la petición a Londres. En 1935, una comisión del Parlamento británico dijo que no le correspondía decidir\n\n¿Lo sabías? 👇\n\nFuentes: Comisión Electoral de Australia Occidental, Parlamento de Australia, History Today. Caricaturas y animaciones: G24.\n#australia #fronteras #independencia #historia #g24",
}
